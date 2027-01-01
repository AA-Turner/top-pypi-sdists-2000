use serde_json::Value;

use super::matching::BackgroundTasks;

/// Common span hierarchy information shared across different span types
#[derive(Debug, Clone)]
pub struct SpanHierarchy {
    pub trace_id_bytes: Vec<u8>,
    pub span_id_bytes: Vec<u8>,
    pub parent_span_id_bytes: Vec<u8>,
    pub span_ids_path: Vec<String>,
    pub span_path: Vec<String>,
}

/// Context passed to span registration methods
#[derive(Debug, Clone)]
pub struct RegistrationContext {
    pub trace_id_bytes: Vec<u8>,
    pub parent_span_id_bytes: Vec<u8>,
    pub span_ids_path: Vec<String>,
    pub span_path: Vec<String>,
    pub start_time_unix_nano: u64,
}

impl RegistrationContext {
    pub fn new(
        trace_id_bytes: Vec<u8>,
        parent_span_id_bytes: Vec<u8>,
        span_ids_path: Vec<String>,
        span_path: Vec<String>,
        start_time_unix_nano: u64,
    ) -> Self {
        Self {
            trace_id_bytes,
            parent_span_id_bytes,
            span_ids_path,
            span_path,
            start_time_unix_nano,
        }
    }
}

/// Types of tools that spawn nested LLM calls
#[derive(Debug, Clone, PartialEq, Eq)]
pub enum SpawningToolType {
    /// Task tool - spawns subagent with full conversation
    Task,
    /// WebSearch tool - calls LLM to perform web search
    WebSearch,
    /// Bash tool - calls LLM to analyze command prefix for safety
    Bash,
    /// WebFetch tool - calls LLM to extract pieces of information from a page
    WebFetch,
}

impl SpawningToolType {
    /// Get the field name that contains the prompt/query for matching
    pub fn prompt_field(&self) -> &'static str {
        match self {
            Self::Task | Self::WebFetch => "prompt",
            Self::WebSearch => "query",
            Self::Bash => "command",
        }
    }

    /// Check if a tool name is a spawning tool and return its type
    pub fn from_name(name: &str) -> Option<SpawningToolType> {
        match name {
            "Task" | "Agent" => Some(SpawningToolType::Task),
            "WebSearch" => Some(SpawningToolType::WebSearch),
            "Bash" => Some(SpawningToolType::Bash),
            "WebFetch" => Some(SpawningToolType::WebFetch),
            _ => None,
        }
    }

    /// Check if a tool name is a spawning tool
    pub fn is_spawning_tool(name: &str) -> bool {
        Self::from_name(name).is_some()
    }
}

/// A pending spawning tool call waiting for nested LLM call to start
#[derive(Debug, Clone)]
pub struct PendingSpawningTool {
    pub tool_use_id: String,
    pub tool_type: SpawningToolType,
    pub prompt: String, // The prompt/query used to match nested calls
    pub hierarchy: SpanHierarchy,
    pub start_time_unix_nano: u64,
    /// Span of the agent whose conversation called this tool; None for the top level
    pub(super) owner_agent_span_id_bytes: Option<Vec<u8>>,
}

impl PendingSpawningTool {
    /// Create a NestedContext from this pending spawning tool
    pub fn to_nested_context(&self) -> NestedContext {
        NestedContext {
            parent_tool_use_id: self.tool_use_id.clone(),
            parent_tool_type: self.tool_type.clone(),
            prompt: self.prompt.clone(),
            owner_agent_span_id_bytes: self.owner_agent_span_id_bytes.clone(),
            hierarchy: SpanHierarchy {
                trace_id_bytes: self.hierarchy.trace_id_bytes.clone(),
                span_id_bytes: self.hierarchy.span_id_bytes.clone(),
                parent_span_id_bytes: self.hierarchy.parent_span_id_bytes.clone(),
                span_ids_path: self.hierarchy.span_ids_path.clone(),
                span_path: self.hierarchy.span_path.clone(),
            },
        }
    }
}

/// Context for active nested execution (subagent, websearch, etc.)
#[derive(Debug, Clone)]
pub struct NestedContext {
    pub parent_tool_use_id: String,
    pub parent_tool_type: SpawningToolType,
    pub prompt: String,
    pub hierarchy: SpanHierarchy,
    /// Span of the agent whose conversation called the spawning tool; None for the top level
    pub(super) owner_agent_span_id_bytes: Option<Vec<u8>>,
}

impl NestedContext {
    /// The agent whose conversation makes the requests in this context: the spawning
    /// tool itself for a Task, otherwise the agent that called the tool.
    pub(super) fn conversation_agent_span_id_bytes(&self) -> Option<&Vec<u8>> {
        if self.parent_tool_type == SpawningToolType::Task {
            Some(&self.hierarchy.span_id_bytes)
        } else {
            self.owner_agent_span_id_bytes.as_ref()
        }
    }

    /// Get the parent tool span ID bytes (the spawning tool's span ID)
    pub fn parent_tool_span_id_bytes(&self) -> &Vec<u8> {
        &self.hierarchy.span_id_bytes
    }

    /// Convenience accessor for span_ids_path
    pub fn span_ids_path(&self) -> &Vec<String> {
        &self.hierarchy.span_ids_path
    }

    /// Convenience accessor for span_path
    pub fn span_path(&self) -> &Vec<String> {
        &self.hierarchy.span_path
    }
}

/// A tool span waiting for its result
#[derive(Debug, Clone)]
pub struct PendingToolSpan {
    pub start_time_unix_nano: u64,
    pub trace_id_bytes: Vec<u8>,
    pub parent_span_id_bytes: Vec<u8>,
    pub span_ids_path: Vec<String>,
    pub span_path: Vec<String>,
    pub tool_name: String,
    pub tool_input: Value,
    pub nested_prompt: Option<String>,
    pub preset_span_id_bytes: Option<Vec<u8>>,
    pub spawning_tool_use_id: Option<String>,
    pub spawning_span_id_bytes: Option<Vec<u8>>,
    /// Spawning tools: latest end time among the nested spans, used as the span's end
    pub(super) latest_child_end_time_unix_nano: Option<u64>,
    /// Agent/Task tools only
    pub(super) agent: Option<AgentState>,
}

/// What the proxy learns about an agent while its Agent/Task span is pending
#[derive(Debug, Clone, Default)]
pub(super) struct AgentState {
    /// Claude Code acked the launch with "Async agent launched": the agent runs in the
    /// background, and its span completes on its final task notification.
    pub(super) background: bool,
    /// Claude Code's agentId from the ack; task notifications use it as task-id
    pub(super) agent_id: Option<String>,
    /// Text of the agent's latest final (no tool calls) response. The output of a
    /// background agent, whose tool_result is only the ack.
    pub(super) output: Option<String>,
    /// Background tasks the agent started, accumulated over its requests
    pub(super) background_tasks: BackgroundTasks,
}

/// Completed tool span ready to be sent
#[derive(Debug, Clone)]
pub struct CompletedToolSpan {
    pub start_time_unix_nano: u64,
    pub end_time_unix_nano: u64,
    pub trace_id_bytes: Vec<u8>,
    pub parent_span_id_bytes: Vec<u8>,
    pub span_id_bytes: Vec<u8>,
    pub span_ids_path: Vec<String>,
    pub span_path: Vec<String>,
    pub tool_name: String,
    pub tool_input: Value,
    pub tool_output: Option<String>,
    pub is_error: bool,
    pub spawning_tool_use_id: Option<String>,
    pub spawning_span_id_bytes: Option<Vec<u8>>,
}

/// Completed spawning tool span (Task, WebSearch, Bash finished)
#[derive(Debug, Clone)]
pub struct CompletedSpawningToolSpan {
    pub start_time_unix_nano: u64,
    pub end_time_unix_nano: u64,
    pub trace_id_bytes: Vec<u8>,
    pub parent_span_id_bytes: Vec<u8>,
    pub tool_span_id_bytes: Vec<u8>,
    pub span_ids_path: Vec<String>,
    pub span_path: Vec<String>,
    pub tool_name: String,
    pub tool_type: SpawningToolType,
    pub description: Option<String>,
    pub prompt: String,
    pub tool_output: Option<String>,
    pub spawning_tool_use_id: Option<String>,
    pub spawning_span_id_bytes: Option<Vec<u8>>,
}

/// Helper to extract tool output from ToolResultContent
pub fn extract_tool_output(
    content: Option<&crate::anthropic::request::ToolResultContent>,
) -> Option<String> {
    use crate::anthropic::request::ToolResultContent;
    content.map(|c| match c {
        ToolResultContent::String(s) => s.clone(),
        ToolResultContent::Blocks(blocks) => serde_json::to_string(blocks).unwrap_or_default(),
    })
}
