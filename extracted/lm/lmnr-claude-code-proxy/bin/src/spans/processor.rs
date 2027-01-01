//! SpanProcessor - Core logic for tracking and completing spans across requests

use dashmap::DashMap;
use std::collections::HashMap;

use crate::anthropic::common::{ServerToolUseBlock, ToolUseBlock};
use crate::anthropic::request::{ContentBlock, MessageContent, PostMessagesRequest};
use crate::anthropic::response::{MessageResponse, ResponseContentBlock};
use crate::anthropic::tool_result::{
    CodeExecutionToolResultBlock, WebFetchToolResultBlock, WebSearchToolResultBlock,
};

use super::matching::{
    extract_tool_result_ids, messages_contain_prompt, messages_match_bash_command,
    new_task_notifications,
};
use super::types::{
    AgentState, CompletedSpawningToolSpan, CompletedToolSpan, NestedContext, PendingSpawningTool,
    PendingToolSpan, RegistrationContext, SpanHierarchy, SpawningToolType, extract_tool_output,
};
use super::utils::{bytes_to_uuid_like_string, generate_span_id};

const ASYNC_AGENT_ACK: &str = "Async agent launched successfully";
const ASYNC_AGENT_ID_PREFIX: &str = "agentId: ";
const CLAUDE_CLI_USER_AGENT_PREFIX: &str = "claude-cli/";
const FIRST_CLI_RESUMING_AGENTS: (u32, u32, u32) = (2, 1, 225);

/// Processes spans across requests with proper context management
#[derive(Debug, Clone)]
pub struct SpanProcessor {
    /// Pending spawning tool calls waiting for nested LLM call entry
    /// Key: prompt/query (for matching first nested request)
    pending_spawning_tools: DashMap<String, PendingSpawningTool>,

    /// Maps tool_use_ids to their nested context
    /// This is how we track the chain after initial prompt match
    /// Key: tool_use_id from any tool call in a nested context
    tool_to_nested_context: DashMap<String, NestedContext>,

    /// Pending tool spans waiting for results, with what is tracked until they complete
    /// (latest child end time of spawning tools, agent state of Agent/Task tools)
    /// Key: tool_use_id
    pending_tool_spans: DashMap<String, PendingToolSpan>,

    /// Nested context of each agent, by the agentId Claude Code sends in the
    /// x-claude-code-agent-id header of every request the agent makes.
    /// Kept after the agent span completes, so an agent resumed later stays nested.
    /// Key: Claude Code agentId
    agent_contexts: DashMap<String, NestedContext>,
}

impl Default for SpanProcessor {
    fn default() -> Self {
        Self::new()
    }
}

impl SpanProcessor {
    pub fn new() -> Self {
        Self {
            pending_spawning_tools: DashMap::new(),
            tool_to_nested_context: DashMap::new(),
            pending_tool_spans: DashMap::new(),
            agent_contexts: DashMap::new(),
        }
    }

    /// Correct the start time of a spawning tool that was registered mid-stream.
    /// Used at end-of-stream to apply the single-tool timing rule (LLM_end + 1ms).
    pub fn patch_spawning_tool_start_time(&self, tool_use_id: &str, new_start: u64) {
        if let Some(mut entry) = self.pending_tool_spans.get_mut(tool_use_id) {
            entry.start_time_unix_nano = new_start;
        }
        for mut entry in self.pending_spawning_tools.iter_mut() {
            if entry.value().tool_use_id == tool_use_id {
                entry.value_mut().start_time_unix_nano = new_start;
                break;
            }
        }
    }

    /// Update the latest child span end time for a spawning tool
    /// Called when an LLM span completes within a nested context
    pub fn update_child_end_time(&self, parent_tool_use_id: &str, end_time_unix_nano: u64) {
        if let Some(mut pending) = self.pending_tool_spans.get_mut(parent_tool_use_id) {
            let latest = pending.latest_child_end_time_unix_nano.get_or_insert(0);
            *latest = (*latest).max(end_time_unix_nano);
        }
    }

    /// Resolve effective parent context based on nested context
    fn resolve_effective_context(
        &self,
        ctx: &RegistrationContext,
        nested_context: Option<&NestedContext>,
    ) -> RegistrationContext {
        if let Some(nested) = nested_context {
            RegistrationContext::new(
                nested.hierarchy.trace_id_bytes.clone(),
                nested.hierarchy.span_id_bytes.clone(), // Parent is the spawning tool
                nested.hierarchy.span_ids_path.clone(),
                nested.hierarchy.span_path.clone(),
                ctx.start_time_unix_nano,
            )
        } else {
            ctx.clone()
        }
    }

    /// Try to find which nested context this request belongs to
    /// Returns Some(NestedContext) if this is a nested request (subagent, websearch, etc.)
    ///
    /// `agent_id` is the x-claude-code-agent-id header, which Claude Code (2.1.139+) sets
    /// on every request a subagent makes. Request matching stays first, because nested
    /// calls of the agent's own spawning tools (e.g. Bash, WebFetch) carry the agent's id
    /// too but belong under that tool. The header decides which agent a request belongs to
    /// when matching finds no agent, a different one, or a tool another agent called
    /// (prompt matching is by text): after a background agent resumes, its requests may
    /// no longer match the chain it started with.
    pub fn find_nested_context(
        &self,
        request: &PostMessagesRequest,
        agent_id: Option<&str>,
    ) -> Option<NestedContext> {
        let matched = self.match_nested_context(request);
        let Some(agent_id) = agent_id else {
            return matched;
        };
        match matched {
            // A tool is the agent's own if the agent's conversation called it, directly or
            // from one of its tools. Being somewhere below the agent span is not enough: a
            // background agent the agent started is below it too, with its own tools.
            Some(ctx) if ctx.parent_tool_type != SpawningToolType::Task => {
                match self.agent_contexts.get(agent_id) {
                    Some(agent)
                        if ctx.owner_agent_span_id_bytes.as_ref()
                            != Some(&agent.hierarchy.span_id_bytes) =>
                    {
                        Some(agent.clone())
                    }
                    _ => Some(ctx),
                }
            }
            Some(ctx) => {
                let bound = self
                    .agent_contexts
                    .entry(agent_id.to_string())
                    .or_insert_with(|| ctx.clone());
                Some(bound.clone())
            }
            None => self.agent_contexts.get(agent_id).map(|ctx| ctx.clone()),
        }
    }

    fn match_nested_context(&self, request: &PostMessagesRequest) -> Option<NestedContext> {
        // First, check if any tool_result in this request matches a known nested chain
        let tool_result_ids = extract_tool_result_ids(request);
        for id in &tool_result_ids {
            if let Some(ctx) = self.tool_to_nested_context.get(id) {
                return Some(ctx.clone());
            }
        }

        // Second, before prompt-containment matching, check if any tool_result_id is completing
        // a pending spawning tool. If so, this request is returning the result to the caller
        // (not a nested call spawned by that tool) — return None regardless of text matches.
        for id in &tool_result_ids {
            if let Some(pending) = self.pending_tool_spans.get(id) {
                if SpawningToolType::is_spawning_tool(&pending.tool_name) {
                    return None;
                }
            }
        }

        // Third, check if the messages contain a pending spawning tool's prompt (entry point)
        // We don't remove the entry here - cleanup happens when ToolResult arrives
        for entry in self.pending_spawning_tools.iter() {
            let prompt = entry.key();
            let pending_tool = entry.value();

            // Use different matching strategy based on tool type
            let is_match = match pending_tool.tool_type {
                SpawningToolType::Bash => messages_match_bash_command(&request.messages, prompt),
                _ => messages_contain_prompt(&request.messages, prompt),
            };

            if is_match {
                return Some(pending_tool.to_nested_context());
            }
        }

        None
    }

    /// Register spawning tool calls from a response (Task, WebSearch, etc.)
    pub fn register_spawning_tool_calls(
        &self,
        response: &MessageResponse,
        nested_context: Option<&NestedContext>,
        ctx: &RegistrationContext,
    ) {
        let effective_ctx = self.resolve_effective_context(ctx, nested_context);

        for block in &response.content {
            if let ResponseContentBlock::ToolUse(ToolUseBlock {
                id, name, input, ..
            }) = block
            {
                let tool_type = match SpawningToolType::from_name(name) {
                    Some(t) => t,
                    None => continue,
                };

                let prompt_field = tool_type.prompt_field();
                let prompt = input
                    .get(prompt_field)
                    .and_then(|v| v.as_str())
                    .unwrap_or("")
                    .to_string();

                if prompt.is_empty() {
                    continue;
                }

                let Ok(tool_span_id_bytes) = generate_span_id() else {
                    continue;
                };

                let Ok(tool_span_id_string) = bytes_to_uuid_like_string(&tool_span_id_bytes) else {
                    continue;
                };

                // Build the tool's own paths
                let mut tool_span_ids_path = effective_ctx.span_ids_path.clone();
                tool_span_ids_path.push(tool_span_id_string);

                let mut tool_span_path = effective_ctx.span_path.clone();
                tool_span_path.push(name.clone());

                let hierarchy = SpanHierarchy {
                    trace_id_bytes: effective_ctx.trace_id_bytes.clone(),
                    span_id_bytes: tool_span_id_bytes,
                    parent_span_id_bytes: effective_ctx.parent_span_id_bytes.clone(),
                    span_ids_path: tool_span_ids_path,
                    span_path: tool_span_path,
                };

                let pending_tool = PendingSpawningTool {
                    tool_use_id: id.clone(),
                    tool_type,
                    prompt: prompt.clone(),
                    hierarchy,
                    start_time_unix_nano: effective_ctx.start_time_unix_nano,
                    owner_agent_span_id_bytes: nested_context
                        .and_then(|ctx| ctx.conversation_agent_span_id_bytes())
                        .cloned(),
                };

                self.pending_spawning_tools
                    .insert(prompt.clone(), pending_tool);

                // Also add to tool_to_nested_context for chain tracking
                if let Some(nested) = nested_context {
                    self.tool_to_nested_context
                        .insert(id.clone(), nested.clone());
                }
            }
        }
    }

    /// Register spawning tools as pending tool spans for timing purposes
    pub fn register_spawning_tools_as_pending(
        &self,
        response: &MessageResponse,
        nested_context: Option<&NestedContext>,
        ctx: &RegistrationContext,
    ) {
        for block in &response.content {
            if let ResponseContentBlock::ToolUse(ToolUseBlock {
                id, name, input, ..
            }) = block
            {
                if !SpawningToolType::is_spawning_tool(name) {
                    continue;
                }

                let tool_type = SpawningToolType::from_name(name).unwrap();
                let prompt_field = tool_type.prompt_field();
                let prompt = input
                    .get(prompt_field)
                    .and_then(|v| v.as_str())
                    .unwrap_or("")
                    .to_string();

                // Look up the PendingSpawningTool to get the pre-generated span ID and proper paths
                let (preset_span_id, tool_ctx) =
                    if let Some(pending) = self.pending_spawning_tools.get(&prompt) {
                        (
                            Some(pending.hierarchy.span_id_bytes.clone()),
                            RegistrationContext::new(
                                pending.hierarchy.trace_id_bytes.clone(),
                                pending.hierarchy.parent_span_id_bytes.clone(),
                                pending.hierarchy.span_ids_path.clone(),
                                pending.hierarchy.span_path.clone(),
                                pending.start_time_unix_nano,
                            ),
                        )
                    } else {
                        (None, ctx.clone())
                    };

                let input_value = serde_json::to_value(input)
                    .unwrap_or(serde_json::Value::Object(serde_json::Map::new()));

                let pending_tool = PendingToolSpan {
                    start_time_unix_nano: tool_ctx.start_time_unix_nano,
                    trace_id_bytes: tool_ctx.trace_id_bytes,
                    parent_span_id_bytes: tool_ctx.parent_span_id_bytes,
                    span_ids_path: tool_ctx.span_ids_path,
                    span_path: tool_ctx.span_path,
                    tool_name: name.clone(),
                    tool_input: input_value,
                    nested_prompt: None,
                    preset_span_id_bytes: preset_span_id,
                    spawning_tool_use_id: nested_context.map(|ctx| ctx.parent_tool_use_id.clone()),
                    spawning_span_id_bytes: nested_context
                        .map(|ctx| ctx.hierarchy.span_id_bytes.clone()),
                    latest_child_end_time_unix_nano: None,
                    agent: (tool_type == SpawningToolType::Task).then(AgentState::default),
                };

                self.pending_tool_spans.insert(id.clone(), pending_tool);
            }
        }
    }

    /// Register regular tool calls from a response.
    ///
    /// `tool_start_times` maps tool_use_id → the unix_nano when that block's
    /// ContentBlockStop arrived in the stream. When present, this is used as the
    /// span start time instead of the whole-stream end time in `ctx`.
    pub fn register_tool_calls(
        &self,
        response: &MessageResponse,
        nested_context: Option<&NestedContext>,
        ctx: &RegistrationContext,
        tool_start_times: &HashMap<String, u64>,
    ) {
        let effective_ctx = self.resolve_effective_context(ctx, nested_context);

        for block in &response.content {
            let (id, name, input) = match block {
                ResponseContentBlock::ToolUse(ToolUseBlock {
                    id, name, input, ..
                }) => (id, name.to_owned(), input),
                ResponseContentBlock::ServerToolUse(ServerToolUseBlock {
                    id, name, input, ..
                }) => (id, name.to_string(), input),
                _ => continue,
            };

            if SpawningToolType::is_spawning_tool(&name) {
                continue;
            }

            let input_value = serde_json::to_value(input)
                .unwrap_or(serde_json::Value::Object(serde_json::Map::new()));

            let start_time = tool_start_times
                .get(id)
                .copied()
                .unwrap_or(effective_ctx.start_time_unix_nano);

            let pending_tool = PendingToolSpan {
                start_time_unix_nano: start_time,
                trace_id_bytes: effective_ctx.trace_id_bytes.clone(),
                parent_span_id_bytes: effective_ctx.parent_span_id_bytes.clone(),
                span_ids_path: effective_ctx.span_ids_path.clone(),
                span_path: effective_ctx.span_path.clone(),
                tool_name: name.to_string(),
                tool_input: input_value.clone(),
                nested_prompt: nested_context.map(|ctx| ctx.prompt.clone()),
                preset_span_id_bytes: None,
                spawning_tool_use_id: nested_context.map(|ctx| ctx.parent_tool_use_id.clone()),
                spawning_span_id_bytes: nested_context
                    .map(|ctx| ctx.hierarchy.span_id_bytes.clone()),
                latest_child_end_time_unix_nano: None,
                agent: None,
            };

            self.pending_tool_spans.insert(id.clone(), pending_tool);

            if let Some(nested) = nested_context {
                self.tool_to_nested_context
                    .insert(id.clone(), nested.clone());
            }
        }
    }

    /// Extract completed server tool spans from a response
    pub fn extract_server_tool_spans(
        &self,
        response: &MessageResponse,
        nested_context: Option<&NestedContext>,
        ctx: &RegistrationContext,
    ) -> Vec<CompletedToolSpan> {
        use std::collections::HashMap;

        let effective_ctx = self.resolve_effective_context(ctx, nested_context);
        let mut completed = Vec::new();

        // First, collect all server tool uses by their ID
        let mut server_tool_uses: HashMap<String, (String, serde_json::Value)> = HashMap::new();
        for block in &response.content {
            if let ResponseContentBlock::ServerToolUse(ServerToolUseBlock {
                id, name, input, ..
            }) = block
            {
                let input_value = serde_json::to_value(input)
                    .unwrap_or(serde_json::Value::Object(serde_json::Map::new()));
                server_tool_uses.insert(id.clone(), (name.to_string(), input_value));
            }
        }

        // Then, find matching tool results and create completed spans
        for block in &response.content {
            let (tool_use_id, tool_output) = match block {
                ResponseContentBlock::WebSearchToolResult(WebSearchToolResultBlock {
                    tool_use_id,
                    content,
                    ..
                }) => (tool_use_id, serde_json::to_string(content).ok()),
                ResponseContentBlock::WebFetchToolResult(WebFetchToolResultBlock {
                    tool_use_id,
                    content,
                    ..
                }) => (tool_use_id, serde_json::to_string(content).ok()),
                ResponseContentBlock::CodeExecutionToolResult(CodeExecutionToolResultBlock {
                    tool_use_id,
                    content,
                    ..
                }) => (tool_use_id, serde_json::to_string(content).ok()),
                _ => continue,
            };

            if let Some((tool_name, tool_input)) = server_tool_uses.get(tool_use_id) {
                let span_id_bytes = generate_span_id().unwrap_or_default();

                completed.push(CompletedToolSpan {
                    start_time_unix_nano: effective_ctx.start_time_unix_nano,
                    end_time_unix_nano: effective_ctx.start_time_unix_nano,
                    trace_id_bytes: effective_ctx.trace_id_bytes.clone(),
                    parent_span_id_bytes: effective_ctx.parent_span_id_bytes.clone(),
                    span_id_bytes,
                    span_ids_path: effective_ctx.span_ids_path.clone(),
                    span_path: effective_ctx.span_path.clone(),
                    tool_name: tool_name.clone(),
                    tool_input: tool_input.clone(),
                    tool_output,
                    is_error: false,
                    spawning_span_id_bytes: nested_context
                        .map(|ctx| ctx.hierarchy.span_id_bytes.clone()),
                    spawning_tool_use_id: nested_context.map(|ctx| ctx.parent_tool_use_id.clone()),
                });
            }
        }

        completed
    }

    /// Complete tool spans when we receive tool_results
    pub fn complete_tool_spans(
        &self,
        request: &PostMessagesRequest,
        end_time_unix_nano: u64,
    ) -> Vec<CompletedToolSpan> {
        let mut completed = Vec::new();

        for message in &request.messages {
            if let MessageContent::Blocks(blocks) = &message.content {
                for block in blocks {
                    if let ContentBlock::ToolResult {
                        tool_use_id,
                        content,
                        is_error,
                        ..
                    } = block
                    {
                        // Spawning tools are handled by complete_spawning_tool_spans. Leave
                        // them in place: requests of their nested chain may update them
                        // concurrently.
                        if let Some((_, pending)) = self
                            .pending_tool_spans
                            .remove_if(tool_use_id, |_, pending| {
                                !SpawningToolType::is_spawning_tool(&pending.tool_name)
                            })
                        {
                            let span_id_bytes = pending
                                .preset_span_id_bytes
                                .clone()
                                .unwrap_or_else(|| generate_span_id().unwrap_or_default());

                            // Build span_ids_path and span_path
                            let mut span_ids_path = pending.span_ids_path.clone();
                            if let Ok(span_id_str) = bytes_to_uuid_like_string(&span_id_bytes) {
                                span_ids_path.push(span_id_str);
                            }

                            let mut span_path = pending.span_path.clone();
                            span_path.push(pending.tool_name.clone());

                            let tool_output = extract_tool_output(content.as_ref());

                            // Update parent spawning tool's child end time if in nested context
                            if let Some(nested_prompt) = &pending.nested_prompt {
                                if let Some(ctx) = self.tool_to_nested_context.get(tool_use_id) {
                                    self.update_child_end_time(
                                        &ctx.parent_tool_use_id,
                                        end_time_unix_nano,
                                    );
                                } else {
                                    for entry in self.tool_to_nested_context.iter() {
                                        if &entry.prompt == nested_prompt {
                                            self.update_child_end_time(
                                                &entry.parent_tool_use_id,
                                                end_time_unix_nano,
                                            );
                                            break;
                                        }
                                    }
                                }
                            }

                            completed.push(CompletedToolSpan {
                                start_time_unix_nano: pending.start_time_unix_nano,
                                // subtract one millisecond so that in JS this is less than following request span's start time
                                end_time_unix_nano: (end_time_unix_nano - 1_000_000)
                                    .max(pending.start_time_unix_nano),
                                trace_id_bytes: pending.trace_id_bytes,
                                parent_span_id_bytes: pending.parent_span_id_bytes,
                                span_id_bytes,
                                span_ids_path,
                                span_path,
                                tool_name: pending.tool_name,
                                tool_input: pending.tool_input,
                                tool_output,
                                is_error: is_error.unwrap_or(false),
                                spawning_span_id_bytes: pending.spawning_span_id_bytes,
                                spawning_tool_use_id: pending.spawning_tool_use_id,
                            });
                        }
                    }
                }
            }
        }

        completed
    }

    /// Complete spawning tool spans when we receive their tool_results
    pub fn complete_spawning_tool_spans(
        &self,
        request: &PostMessagesRequest,
        end_time_unix_nano: u64,
    ) -> Vec<CompletedSpawningToolSpan> {
        let mut completed = Vec::new();

        for message in &request.messages {
            if let MessageContent::Blocks(blocks) = &message.content {
                for block in blocks {
                    if let ContentBlock::ToolResult {
                        tool_use_id,
                        content,
                        ..
                    } = block
                    {
                        let Some(tool_type) = self
                            .pending_tool_spans
                            .get(tool_use_id)
                            .and_then(|pending| SpawningToolType::from_name(&pending.tool_name))
                        else {
                            continue;
                        };

                        let tool_output = extract_tool_output(content.as_ref());

                        // Claude Code launches background agents with an immediate
                        // "Async agent launched" tool_result. That is not the agent's
                        // completion: keep the span pending until Claude Code notifies
                        // the caller that the agent finished (see
                        // complete_notified_async_agents).
                        if tool_type == SpawningToolType::Task
                            && let Some(ack) = tool_output
                                .as_deref()
                                .filter(|o| o.contains(ASYNC_AGENT_ACK))
                        {
                            self.record_async_launch(tool_use_id, ack);
                            continue;
                        }

                        if let Some((_, pending)) = self.pending_tool_spans.remove(tool_use_id) {
                            completed.push(self.build_completed_spawning(
                                tool_use_id,
                                pending,
                                tool_type,
                                tool_output,
                                end_time_unix_nano,
                            ));
                        }
                    }
                }
            }
        }

        completed
    }

    fn build_completed_spawning(
        &self,
        tool_use_id: &str,
        pending: PendingToolSpan,
        tool_type: SpawningToolType,
        tool_output: Option<String>,
        end_time_unix_nano: u64,
    ) -> CompletedSpawningToolSpan {
        let tool_span_id_bytes = pending
            .preset_span_id_bytes
            .clone()
            .unwrap_or_else(|| generate_span_id().unwrap_or_default());

        let description = pending
            .tool_input
            .get("description")
            // for WebFetch
            .or(pending.tool_input.get("url"))
            .and_then(|v| v.as_str())
            .map(|s| s.to_string());

        let prompt_field = tool_type.prompt_field();
        let prompt = pending
            .tool_input
            .get(prompt_field)
            .and_then(|v| v.as_str())
            .unwrap_or("")
            .to_string();

        // Use the latest child span end time if available
        let actual_end_time = pending
            .latest_child_end_time_unix_nano
            .unwrap_or(end_time_unix_nano);

        let span = CompletedSpawningToolSpan {
            start_time_unix_nano: pending.start_time_unix_nano,
            // subtract one millisecond so that in JS this is less than following request span's start time
            end_time_unix_nano: (actual_end_time - 1_000_000).max(pending.start_time_unix_nano),
            trace_id_bytes: pending.trace_id_bytes,
            parent_span_id_bytes: pending.parent_span_id_bytes,
            tool_span_id_bytes,
            span_ids_path: pending.span_ids_path,
            span_path: pending.span_path,
            tool_name: pending.tool_name,
            tool_type: tool_type.clone(),
            description,
            prompt: prompt.clone(),
            tool_output,
            spawning_span_id_bytes: pending.spawning_span_id_bytes,
            spawning_tool_use_id: pending.spawning_tool_use_id,
        };

        // Clean up nested context entries and pending spawning tools
        self.tool_to_nested_context
            .retain(|call_id, _| call_id != tool_use_id);
        // Fallback, also delete by prompt. TODO: do we need this now that we delete by id?
        self.tool_to_nested_context
            .retain(|_, ctx| ctx.prompt != prompt);
        self.pending_spawning_tools.remove(&prompt);
        span
    }

    /// Mark a pending agent as launched in the background, from its launch ack.
    fn record_async_launch(&self, tool_use_id: &str, ack: &str) {
        let new_agent_id = {
            let Some(mut pending) = self.pending_tool_spans.get_mut(tool_use_id) else {
                return;
            };
            let Some(agent) = pending.agent.as_mut().filter(|agent| !agent.background) else {
                return;
            };
            agent.background = true;
            agent.agent_id = parse_async_agent_id(ack);
            agent.agent_id.clone()
        };
        if let Some(agent_id) = new_agent_id {
            self.bind_agent_id(&agent_id, tool_use_id);
        }
    }

    /// Bind Claude Code's agentId (from the launch ack) to the agent's nested context.
    /// The ack is authoritative, so this replaces a binding made by request matching.
    fn bind_agent_id(&self, agent_id: &str, tool_use_id: &str) {
        let ctx = self
            .pending_spawning_tools
            .iter()
            .find(|entry| entry.value().tool_use_id == tool_use_id)
            .map(|entry| entry.value().to_nested_context());
        if let Some(ctx) = ctx {
            self.agent_contexts.insert(agent_id.to_string(), ctx);
        }
    }

    /// Remember the text of a final (no tool calls) response in an agent's nested chain.
    ///
    /// This does NOT complete a background agent: an agent that started background work
    /// of its own (a background Bash command, a Monitor) ends its turn, and then resumes
    /// with more nested requests when Claude Code notifies it that the work finished.
    pub(crate) fn record_agent_output(&self, parent_tool_use_id: &str, output: String) {
        // An agent resumed after its span was sent has nothing left to write to.
        if let Some(mut pending) = self.pending_tool_spans.get_mut(parent_tool_use_id)
            && let Some(agent) = pending.agent.as_mut()
        {
            agent.output = Some(output);
        }
    }

    /// Record what this request shows about the background tasks of the agent behind it.
    ///
    /// An agent stops each time it ends a turn; it is done only when it stops with no
    /// open background tasks, which is how Claude Code decides whether the caller's
    /// notification is interim. The state accumulates over the agent's requests (see
    /// `BackgroundTasks`), so a request without the launches does not reset it.
    pub(crate) fn track_background_children(
        &self,
        request: &PostMessagesRequest,
        nested_context: Option<&NestedContext>,
    ) {
        let Some(ctx) = nested_context else {
            return;
        };
        if ctx.parent_tool_type != SpawningToolType::Task {
            return;
        }
        if let Some(mut pending) = self.pending_tool_spans.get_mut(&ctx.parent_tool_use_id)
            && let Some(agent) = pending.agent.as_mut()
        {
            agent.background_tasks.observe(&request.messages);
        }
    }

    fn is_background_agent(&self, tool_use_id: &str) -> bool {
        self.pending_tool_spans
            .get(tool_use_id)
            .is_some_and(|pending| pending.agent.as_ref().is_some_and(|agent| agent.background))
    }

    /// Whether the agent still has background tasks of its own running. A background
    /// agent it started counts until that agent's own span completes.
    fn has_open_background_children(&self, tool_use_id: &str) -> bool {
        // Collect first: checking a child agent reads the same map.
        let open: Vec<(String, bool)> = match self.pending_tool_spans.get(tool_use_id) {
            Some(pending) => pending
                .agent
                .iter()
                .flat_map(|agent| agent.background_tasks.open())
                .map(|child| (child.tool_use_id.clone(), child.is_agent))
                .collect(),
            None => return false,
        };
        open.iter()
            .any(|(child_id, is_agent)| !is_agent || self.is_background_agent(child_id))
    }

    /// Complete background agents whose final task notification is new in this request.
    ///
    /// Claude Code notifies the caller each time a background agent stops. If the agent
    /// still has background tasks of its own open, or the notification says it is interim,
    /// the agent will resume, so the span (and the nested chain that routes the agent's
    /// requests to it) stays open. The open tasks are the primary signal; the wording only
    /// covers background tasks the proxy does not recognise.
    ///
    /// `user_agent` is the request's User-Agent. Claude Code before 2.1.225 does not resume
    /// an agent when its background work finishes, so there the first stop is final.
    pub(crate) fn complete_notified_async_agents(
        &self,
        request: &PostMessagesRequest,
        end_time_unix_nano: u64,
        user_agent: Option<&str>,
    ) -> Vec<CompletedSpawningToolSpan> {
        let agents_resume = cli_resumes_agents(user_agent);
        let mut completed = Vec::new();
        for notification in new_task_notifications(&request.messages) {
            if notification.is_interim {
                continue;
            }
            let tool_use_id = self
                .pending_tool_spans
                .iter()
                .find(|entry| {
                    entry.agent.as_ref().is_some_and(|agent| {
                        agent.background
                            && (notification.tool_use_id.as_deref() == Some(entry.key().as_str())
                                || (notification.task_id.is_some()
                                    && agent.agent_id == notification.task_id))
                    })
                })
                .map(|entry| entry.key().clone());
            if let Some(tool_use_id) = tool_use_id
                && !(agents_resume && self.has_open_background_children(&tool_use_id))
            {
                completed.extend(self.finalize_async_agent(
                    &tool_use_id,
                    end_time_unix_nano,
                    notification.result,
                ));
            }
        }
        completed
    }

    /// Complete every background agent that is still open, e.g. when the proxy shuts down
    /// before Claude Code notified the caller. Their nested spans would otherwise
    /// reference a parent span that is never sent.
    pub(crate) fn drain_async_agents(
        &self,
        end_time_unix_nano: u64,
    ) -> Vec<CompletedSpawningToolSpan> {
        let tool_use_ids: Vec<String> = self
            .pending_tool_spans
            .iter()
            .filter(|entry| entry.agent.as_ref().is_some_and(|agent| agent.background))
            .map(|entry| entry.key().clone())
            .collect();
        tool_use_ids
            .iter()
            .filter_map(|id| self.finalize_async_agent(id, end_time_unix_nano, None))
            .collect()
    }

    fn finalize_async_agent(
        &self,
        tool_use_id: &str,
        end_time_unix_nano: u64,
        fallback_output: Option<String>,
    ) -> Option<CompletedSpawningToolSpan> {
        let (_, mut pending) = self
            .pending_tool_spans
            .remove_if(tool_use_id, |_, pending| {
                pending.agent.as_ref().is_some_and(|agent| agent.background)
            })?;
        let tool_output = pending
            .agent
            .take()
            .and_then(|agent| agent.output)
            .or(fallback_output);
        Some(self.build_completed_spawning(
            tool_use_id,
            pending,
            SpawningToolType::Task,
            tool_output,
            end_time_unix_nano,
        ))
    }
}

/// Whether the Claude Code that sent a request resumes a background agent when the
/// agent's own background work finishes (2.1.225+). Unknown clients are assumed to be
/// current. User-Agent example: "claude-cli/2.1.337 (external, sdk-py, agent-sdk/0.2.190)"
fn cli_resumes_agents(user_agent: Option<&str>) -> bool {
    let Some(version) = user_agent
        .and_then(|ua| ua.strip_prefix(CLAUDE_CLI_USER_AGENT_PREFIX))
        .and_then(|rest| rest.split_whitespace().next())
    else {
        return true;
    };
    let parts: Option<Vec<u32>> = version
        .split(['.', '-'])
        .take(3)
        .map(|part| part.parse().ok())
        .collect();
    match parts.as_deref() {
        Some(&[major, minor, patch]) => (major, minor, patch) >= FIRST_CLI_RESUMING_AGENTS,
        _ => true,
    }
}

/// Parse Claude Code's agentId out of the "Async agent launched successfully" ack,
/// e.g. "...\nagentId: a75fa2fedf072ca54 (internal ID - ...)"
fn parse_async_agent_id(ack: &str) -> Option<String> {
    let start = ack.find(ASYNC_AGENT_ID_PREFIX)? + ASYNC_AGENT_ID_PREFIX.len();
    let id: String = ack[start..]
        .chars()
        .take_while(|c| c.is_ascii_alphanumeric() || *c == '-' || *c == '_')
        .collect();
    (!id.is_empty()).then_some(id)
}

#[cfg(test)]
mod tests {
    use super::*;
    use serde_json::json;

    const AGENT_TOOL_USE_ID: &str = "toolu_agent";
    const AGENT_ID: &str = "a75fa2fedf072ca54";
    const AGENT_PROMPT: &str = "Run `sleep 30` in the background and report its output.";

    fn ctx() -> RegistrationContext {
        RegistrationContext::new(vec![1; 16], vec![2; 8], vec![], vec!["root".into()], 1_000)
    }

    fn request(messages: serde_json::Value) -> PostMessagesRequest {
        serde_json::from_value(json!({ "max_tokens": 1024, "messages": messages })).unwrap()
    }

    fn response(content: serde_json::Value) -> MessageResponse {
        serde_json::from_value(json!({
            "id": "msg",
            "type": "message",
            "role": "assistant",
            "content": content,
            "model": "claude",
            "usage": { "input_tokens": 1, "output_tokens": 1 },
        }))
        .unwrap()
    }

    fn user_text(text: &str) -> serde_json::Value {
        json!({ "role": "user", "content": [{ "type": "text", "text": text }] })
    }

    fn tool_result(tool_use_id: &str, content: &str) -> serde_json::Value {
        json!({
            "role": "user",
            "content": [{ "type": "tool_result", "tool_use_id": tool_use_id, "content": content }],
        })
    }

    fn notification(inner: &str) -> String {
        format!(
            "<system-reminder>\n[SYSTEM NOTIFICATION - NOT USER INPUT]\n\n\
             <task-notification>\n{inner}\n</task-notification>\n</system-reminder>"
        )
    }

    fn interim_agent_notification() -> String {
        notification(&format!(
            "<task-id>{AGENT_ID}</task-id>\n<tool-use-id>{AGENT_TOOL_USE_ID}</tool-use-id>\n\
             <status>completed</status>\n\
             <summary>Agent \"Sleep\" is waiting on its own background work</summary>\n\
             <note>This agent stopped with background work of its own still running. It may \
             resume on its own when that work completes or reports, and the same task-id \
             notifies again if it does; the result below may be interim.</note>\n\
             <result>Still waiting.</result>"
        ))
    }

    fn final_agent_notification() -> String {
        notification(&format!(
            "<task-id>{AGENT_ID}</task-id>\n<status>completed</status>\n\
             <summary>Agent \"Sleep\" finished</summary>\n\
             <note>A task-notification fires each time this agent stops with no live \
             background children of its own.</note>\n<result>agent done</result>"
        ))
    }

    fn assistant(content: serde_json::Value) -> serde_json::Value {
        json!({ "role": "assistant", "content": content })
    }

    fn monitor_use() -> serde_json::Value {
        json!({ "type": "tool_use", "id": "toolu_monitor", "name": "Monitor", "input": {} })
    }

    fn background_bash_use() -> serde_json::Value {
        json!({
            "type": "tool_use", "id": "toolu_bash", "name": "Bash",
            "input": { "command": "sleep 20", "run_in_background": true },
        })
    }

    const BASH_LAUNCHED: &str = "Command running in background with ID: bf8h61amv.";

    fn monitor_ended_notification() -> String {
        notification(
            "<task-id>b1ph6fkoe</task-id>\n<tool-use-id>toolu_monitor</tool-use-id>\n\
             <status>completed</status>\n<summary>Monitor stream ended</summary>",
        )
    }

    /// Final-looking notification for the agent that is missing the interim wording,
    /// e.g. from a Claude Code version that words it differently.
    fn unworded_agent_notification() -> String {
        notification(&format!(
            "<task-id>{AGENT_ID}</task-id>\n<tool-use-id>{AGENT_TOOL_USE_ID}</tool-use-id>\n\
             <status>completed</status>\n<result>Still waiting.</result>"
        ))
    }

    /// What forward_request does with a request before forwarding it.
    fn agent_request(
        processor: &SpanProcessor,
        messages: serde_json::Value,
        agent_id: Option<&str>,
    ) -> (PostMessagesRequest, Option<NestedContext>) {
        let req = request(messages);
        let nested = processor.find_nested_context(&req, agent_id);
        processor.track_background_children(&req, nested.as_ref());
        (req, nested)
    }

    /// Parent launches an async agent and receives the immediate ack.
    fn launch_async_agent(processor: &SpanProcessor) {
        let launch = response(json!([{
            "type": "tool_use",
            "id": AGENT_TOOL_USE_ID,
            "name": "Agent",
            "input": { "description": "Sleep", "prompt": AGENT_PROMPT },
        }]));
        processor.register_spawning_tool_calls(&launch, None, &ctx());
        processor.register_spawning_tools_as_pending(&launch, None, &ctx());

        let ack = format!(
            "Async agent launched successfully.\nagentId: {AGENT_ID} (internal ID - do not \
             mention to user.)\nThe agent is working in the background."
        );
        let parent_request = request(json!([
            user_text("launch it"),
            tool_result(AGENT_TOOL_USE_ID, &ack),
        ]));
        assert!(
            processor
                .complete_spawning_tool_spans(&parent_request, 2_000_000)
                .is_empty()
        );
    }

    #[test]
    fn async_agent_waiting_on_own_background_work_keeps_its_spans() {
        let processor = SpanProcessor::new();
        launch_async_agent(&processor);

        // Subagent's first request matches by prompt and starts a Monitor.
        let (_, nested) = agent_request(&processor, json!([user_text(AGENT_PROMPT)]), None);
        let nested = nested.unwrap();
        assert_eq!(nested.parent_tool_use_id, AGENT_TOOL_USE_ID);
        let monitor_call = response(json!([monitor_use()]));
        processor.register_tool_calls(&monitor_call, Some(&nested), &ctx(), &HashMap::new());

        // Monitor result, then the subagent ends its turn while the Monitor is live.
        let (second, nested) = agent_request(
            &processor,
            json!([
                user_text(AGENT_PROMPT),
                assistant(json!([monitor_use()])),
                tool_result("toolu_monitor", "Monitor started (task b1ph6fkoe)"),
            ]),
            None,
        );
        let nested = nested.unwrap();
        assert_eq!(processor.complete_tool_spans(&second, 3_000_000).len(), 1);
        processor.update_child_end_time(&nested.parent_tool_use_id, 4_000_000);
        processor.record_agent_output(&nested.parent_tool_use_id, "Still waiting.".into());

        // The caller is told the agent stopped, but only for now.
        let parent_interim = request(json!([user_text(&interim_agent_notification())]));
        assert!(
            processor
                .complete_notified_async_agents(&parent_interim, 5_000_000, None)
                .is_empty()
        );

        // The Monitor stream ends and the subagent resumes: still nested under the agent.
        let (_, nested) = agent_request(
            &processor,
            json!([
                user_text(AGENT_PROMPT),
                assistant(json!([monitor_use()])),
                tool_result("toolu_monitor", "Monitor started (task b1ph6fkoe)"),
                user_text(&monitor_ended_notification()),
            ]),
            None,
        );
        let nested = nested.unwrap();
        assert_eq!(nested.parent_tool_use_id, AGENT_TOOL_USE_ID);
        processor.update_child_end_time(&nested.parent_tool_use_id, 40_000_000);
        processor.record_agent_output(&nested.parent_tool_use_id, "agent done".into());

        // The final notification has no tool-use-id; it is matched by agentId.
        let parent_final = request(json!([
            user_text(&interim_agent_notification()),
            user_text(&final_agent_notification()),
        ]));
        let completed = processor.complete_notified_async_agents(&parent_final, 41_000_000, None);
        assert_eq!(completed.len(), 1);
        let span = &completed[0];
        assert_eq!(span.tool_name, "Agent");
        assert_eq!(span.tool_output.as_deref(), Some("agent done"));
        assert_eq!(span.end_time_unix_nano, 39_000_000);
        assert_eq!(span.tool_span_id_bytes, nested.hierarchy.span_id_bytes);

        // Completed once: the notification stays in the caller's history.
        assert!(
            processor
                .complete_notified_async_agents(&parent_final, 42_000_000, None)
                .is_empty()
        );
        assert!(processor.drain_async_agents(43_000_000).is_empty());
    }

    #[test]
    fn unnotified_async_agent_is_drained() {
        let processor = SpanProcessor::new();
        launch_async_agent(&processor);
        let (_, nested) = agent_request(&processor, json!([user_text(AGENT_PROMPT)]), None);
        let nested = nested.unwrap();
        processor.update_child_end_time(&nested.parent_tool_use_id, 10_000_000);
        processor.record_agent_output(&nested.parent_tool_use_id, "partial".into());

        let drained = processor.drain_async_agents(20_000_000);
        assert_eq!(drained.len(), 1);
        assert_eq!(drained[0].tool_output.as_deref(), Some("partial"));
        assert_eq!(drained[0].end_time_unix_nano, 9_000_000);
        assert!(processor.drain_async_agents(30_000_000).is_empty());
    }

    #[test]
    fn notification_for_other_task_does_not_complete_agent() {
        let processor = SpanProcessor::new();
        launch_async_agent(&processor);
        let other = request(json!([user_text(&notification(
            "<task-id>bhtdn3ilk</task-id>\n<tool-use-id>toolu_bash</tool-use-id>\n\
             <status>completed</status>"
        ))]));
        assert!(
            processor
                .complete_notified_async_agents(&other, 1_000_000, None)
                .is_empty()
        );
        assert_eq!(processor.drain_async_agents(2_000_000).len(), 1);
    }

    #[test]
    fn open_background_task_keeps_agent_open_without_interim_wording() {
        let processor = SpanProcessor::new();
        launch_async_agent(&processor);
        let history = json!([
            user_text(AGENT_PROMPT),
            assistant(json!([background_bash_use()])),
            tool_result("toolu_bash", BASH_LAUNCHED),
        ]);
        agent_request(&processor, history.clone(), Some(AGENT_ID));
        processor.update_child_end_time(AGENT_TOOL_USE_ID, 4_000_000);

        let parent = request(json!([user_text(&unworded_agent_notification())]));
        assert!(
            processor
                .complete_notified_async_agents(&parent, 5_000_000, None)
                .is_empty()
        );

        // The background command reports to the agent, which then finishes.
        let mut resumed = history.as_array().unwrap().clone();
        resumed.push(user_text(&notification(
            "<task-id>bf8h61amv</task-id>\n<tool-use-id>toolu_bash</tool-use-id>\n\
             <status>completed</status>",
        )));
        agent_request(&processor, json!(resumed), Some(AGENT_ID));
        processor.update_child_end_time(AGENT_TOOL_USE_ID, 30_000_000);

        let parent = request(json!([user_text(&final_agent_notification())]));
        let completed = processor.complete_notified_async_agents(&parent, 31_000_000, None);
        assert_eq!(completed.len(), 1);
        assert_eq!(completed[0].end_time_unix_nano, 29_000_000);
    }

    #[test]
    fn request_without_the_launch_keeps_background_task_open() {
        let processor = SpanProcessor::new();
        launch_async_agent(&processor);
        agent_request(
            &processor,
            json!([
                user_text(AGENT_PROMPT),
                assistant(json!([background_bash_use()])),
                tool_result("toolu_bash", BASH_LAUNCHED),
            ]),
            Some(AGENT_ID),
        );

        // e.g. compaction: routed to the agent by the header, but the launch is gone.
        let compacted = json!([user_text("Summary of the conversation so far.")]);
        let (_, nested) = agent_request(&processor, compacted, Some(AGENT_ID));
        assert_eq!(nested.unwrap().parent_tool_use_id, AGENT_TOOL_USE_ID);

        let parent = request(json!([user_text(&unworded_agent_notification())]));
        assert!(
            processor
                .complete_notified_async_agents(&parent, 5_000_000, None)
                .is_empty()
        );
    }

    #[test]
    fn notification_already_in_history_does_not_complete_resumed_agent() {
        let processor = SpanProcessor::new();
        launch_async_agent(&processor);
        let history = json!([
            user_text(AGENT_PROMPT),
            assistant(json!([background_bash_use()])),
            tool_result("toolu_bash", BASH_LAUNCHED),
        ]);
        agent_request(&processor, history.clone(), Some(AGENT_ID));

        // First stop: the agent has the command open, so this notification is interim.
        let first_stop = user_text(&unworded_agent_notification());
        let parent = request(json!([first_stop]));
        assert!(
            processor
                .complete_notified_async_agents(&parent, 5_000_000, None)
                .is_empty()
        );

        // The command reports and the agent resumes, so it has nothing open now.
        let mut resumed = history.as_array().unwrap().clone();
        resumed.push(user_text(&notification(
            "<task-id>bf8h61amv</task-id>\n<tool-use-id>toolu_bash</tool-use-id>\n\
             <status>completed</status>",
        )));
        agent_request(&processor, json!(resumed), Some(AGENT_ID));

        // The caller's next request still carries the first-stop notification.
        let parent = request(json!([
            first_stop,
            assistant(json!([{ "type": "text", "text": "Waiting for agent." }])),
            user_text("Another agent's update."),
        ]));
        assert!(
            processor
                .complete_notified_async_agents(&parent, 6_000_000, None)
                .is_empty()
        );
        assert_eq!(processor.drain_async_agents(7_000_000).len(), 1);
    }

    #[test]
    fn background_agent_child_keeps_agent_open_until_its_span_completes() {
        let processor = SpanProcessor::new();
        launch_async_agent(&processor);
        let (_, nested) =
            agent_request(&processor, json!([user_text(AGENT_PROMPT)]), Some(AGENT_ID));
        let nested = nested.unwrap();

        // The agent launches a background agent of its own and gets its ack.
        let child_use = json!({
            "type": "tool_use", "id": "toolu_child", "name": "Agent",
            "input": { "prompt": "child work", "run_in_background": true },
        });
        let launch = response(json!([child_use]));
        processor.register_spawning_tool_calls(&launch, Some(&nested), &ctx());
        processor.register_spawning_tools_as_pending(&launch, Some(&nested), &ctx());
        let history = json!([
            user_text(AGENT_PROMPT),
            assistant(json!([child_use])),
            tool_result(
                "toolu_child",
                "Async agent launched successfully.\nagentId: achild (internal ID)",
            ),
        ]);
        let (req, _) = agent_request(&processor, history.clone(), Some(AGENT_ID));
        assert!(
            processor
                .complete_spawning_tool_spans(&req, 3_000_000)
                .is_empty()
        );

        // The child's interim notification names its tool-use-id; it is not its end.
        let mut with_interim = history.as_array().unwrap().clone();
        with_interim.push(user_text(&notification(
            "<task-id>achild</task-id>\n<tool-use-id>toolu_child</tool-use-id>\n\
             <status>completed</status>",
        )));
        agent_request(&processor, json!(with_interim), Some(AGENT_ID));
        let parent = request(json!([user_text(&final_agent_notification())]));
        assert!(
            processor
                .complete_notified_async_agents(&parent, 5_000_000, None)
                .is_empty()
        );

        // The child's final notification reaches the agent and completes the child span.
        let child_final = request(json!([user_text(&notification(
            "<task-id>achild</task-id>\n<status>completed</status>\n<result>child done</result>"
        ))]));
        let completed = processor.complete_notified_async_agents(&child_final, 6_000_000, None);
        assert_eq!(completed.len(), 1);
        assert_eq!(completed[0].prompt, "child work");

        let completed = processor.complete_notified_async_agents(&parent, 7_000_000, None);
        assert_eq!(completed.len(), 1);
        assert_eq!(completed[0].prompt, AGENT_PROMPT);
    }

    #[test]
    fn agent_id_header_routes_requests_the_chain_no_longer_matches() {
        let processor = SpanProcessor::new();
        launch_async_agent(&processor);

        // e.g. after compaction: nothing in the request matches the agent's chain.
        let compacted = json!([user_text("Summary of the conversation so far.")]);
        let (_, nested) = agent_request(&processor, compacted.clone(), None);
        assert!(nested.is_none());
        let (_, nested) = agent_request(&processor, compacted.clone(), Some(AGENT_ID));
        let nested = nested.unwrap();
        assert_eq!(nested.parent_tool_use_id, AGENT_TOOL_USE_ID);

        // Nested calls of the agent's own spawning tools stay under that tool.
        let fetch = response(json!([{
            "type": "tool_use", "id": "toolu_fetch", "name": "WebFetch",
            "input": { "url": "https://example.com", "prompt": "Extract the title" },
        }]));
        processor.register_spawning_tool_calls(&fetch, Some(&nested), &ctx());
        let (_, fetch_nested) = agent_request(
            &processor,
            json!([user_text("Page content...\nExtract the title")]),
            Some(AGENT_ID),
        );
        assert_eq!(fetch_nested.unwrap().parent_tool_use_id, "toolu_fetch");

        // So do calls of a tool further down the agent's own subtree.
        let (_, fetch_nested) = agent_request(
            &processor,
            json!([user_text("Page content...\nExtract the title")]),
            Some(AGENT_ID),
        );
        let search = response(json!([{
            "type": "tool_use", "id": "toolu_search", "name": "WebSearch",
            "input": { "query": "page title lookup" },
        }]));
        processor.register_spawning_tool_calls(&search, fetch_nested.as_ref(), &ctx());
        let (_, search_nested) = agent_request(
            &processor,
            json!([user_text("Search for: page title lookup")]),
            Some(AGENT_ID),
        );
        assert_eq!(search_nested.unwrap().parent_tool_use_id, "toolu_search");

        // A background agent the agent started is below it too, but its tools are its own.
        let child_launch = response(json!([{
            "type": "tool_use", "id": "toolu_child", "name": "Agent",
            "input": { "prompt": "child agent prompt", "run_in_background": true },
        }]));
        processor.register_spawning_tool_calls(&child_launch, Some(&nested), &ctx());
        let (_, child_nested) = agent_request(
            &processor,
            json!([user_text("child agent prompt")]),
            Some("achild"),
        );
        let child_nested = child_nested.unwrap();
        assert_eq!(child_nested.parent_tool_use_id, "toolu_child");
        let child_fetch = response(json!([{
            "type": "tool_use", "id": "toolu_child_fetch", "name": "WebFetch",
            "input": { "url": "https://example.net", "prompt": "Find the date" },
        }]));
        processor.register_spawning_tool_calls(&child_fetch, Some(&child_nested), &ctx());
        let (_, fetch_nested) = agent_request(
            &processor,
            json!([user_text("Page content...\nFind the date")]),
            Some(AGENT_ID),
        );
        assert_eq!(fetch_nested.unwrap().parent_tool_use_id, AGENT_TOOL_USE_ID);
        let (_, fetch_nested) = agent_request(
            &processor,
            json!([user_text("Page content...\nFind the date")]),
            Some("achild"),
        );
        assert_eq!(
            fetch_nested.unwrap().parent_tool_use_id,
            "toolu_child_fetch"
        );

        // A tool someone else called (here the caller) is not the agent's, even though
        // its prompt matches: the request goes to the agent in the header.
        let caller_fetch = response(json!([{
            "type": "tool_use", "id": "toolu_caller_fetch", "name": "WebFetch",
            "input": { "url": "https://example.org", "prompt": "List the authors" },
        }]));
        processor.register_spawning_tool_calls(&caller_fetch, None, &ctx());
        let (_, fetch_nested) = agent_request(
            &processor,
            json!([user_text("Page content...\nList the authors")]),
            Some(AGENT_ID),
        );
        assert_eq!(fetch_nested.unwrap().parent_tool_use_id, AGENT_TOOL_USE_ID);
        let (_, fetch_nested) = agent_request(
            &processor,
            json!([user_text("Page content...\nList the authors")]),
            None,
        );
        assert_eq!(
            fetch_nested.unwrap().parent_tool_use_id,
            "toolu_caller_fetch"
        );

        // A request matched to another agent's chain goes to the agent in the header.
        let other_launch = response(json!([{
            "type": "tool_use", "id": "toolu_other", "name": "Agent",
            "input": { "prompt": "other agent prompt" },
        }]));
        processor.register_spawning_tool_calls(&other_launch, None, &ctx());
        let (_, nested) = agent_request(
            &processor,
            json!([user_text("quoting: other agent prompt")]),
            Some(AGENT_ID),
        );
        assert_eq!(nested.unwrap().parent_tool_use_id, AGENT_TOOL_USE_ID);

        // After the agent span is sent, a resumed agent (SendMessage) stays nested.
        let parent = request(json!([user_text(&final_agent_notification())]));
        let completed = processor.complete_notified_async_agents(&parent, 5_000_000, None);
        assert_eq!(completed.len(), 1);
        let (_, nested) = agent_request(&processor, compacted, Some(AGENT_ID));
        assert_eq!(
            nested.unwrap().hierarchy.span_id_bytes,
            completed[0].tool_span_id_bytes
        );
    }

    #[test]
    fn first_stop_is_final_on_cli_that_does_not_resume_agents() {
        let processor = SpanProcessor::new();
        launch_async_agent(&processor);
        let history = json!([
            user_text(AGENT_PROMPT),
            assistant(json!([background_bash_use()])),
            tool_result("toolu_bash", BASH_LAUNCHED),
        ]);
        agent_request(&processor, history, Some(AGENT_ID));
        let parent = request(json!([user_text(&unworded_agent_notification())]));
        let completed = processor.complete_notified_async_agents(
            &parent,
            5_000_000,
            Some("claude-cli/2.1.224 (external, sdk-py)"),
        );
        assert_eq!(completed.len(), 1);
    }

    #[test]
    fn detects_cli_versions_that_resume_agents() {
        assert!(!cli_resumes_agents(Some(
            "claude-cli/2.1.224 (external, sdk-py)"
        )));
        assert!(!cli_resumes_agents(Some(
            "claude-cli/1.0.128 (external, cli)"
        )));
        assert!(cli_resumes_agents(Some(
            "claude-cli/2.1.225 (external, sdk-ts)"
        )));
        assert!(cli_resumes_agents(Some(
            "claude-cli/2.1.337 (external, sdk-py, agent-sdk/0.2.190)"
        )));
        assert!(cli_resumes_agents(Some("claude-cli/3.0.0-beta.1")));
        assert!(cli_resumes_agents(Some("python-httpx/0.28")));
        assert!(cli_resumes_agents(None));
    }

    #[test]
    fn parses_agent_id_from_ack() {
        assert_eq!(
            parse_async_agent_id("Async agent launched successfully.\nagentId: a1b2 (internal)"),
            Some("a1b2".to_string())
        );
        assert_eq!(
            parse_async_agent_id("Async agent launched successfully."),
            None
        );
    }
}
