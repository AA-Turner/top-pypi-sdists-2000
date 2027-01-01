//! Prompt and command matching utilities for detecting nested LLM calls

use serde_json::Value;
use std::collections::{HashMap, HashSet};

use crate::anthropic::common::ToolUseBlock;
use crate::anthropic::request::{
    ContentBlock, Message, MessageContent, MessageRole, PostMessagesRequest, TextBlock,
};

use super::types::{SpawningToolType, extract_tool_output};

/// Check if request messages contain a specific prompt (for nested call detection)
pub fn messages_contain_prompt(messages: &[Message], prompt: &str) -> bool {
    for message in messages {
        match &message.content {
            MessageContent::String(s) => {
                if s.contains(prompt) {
                    return true;
                }
            }
            MessageContent::Blocks(blocks) => {
                for block in blocks {
                    if let ContentBlock::Text(TextBlock { text, .. }) = block {
                        if text.contains(prompt) {
                            return true;
                        }
                    }
                }
            }
        }
    }
    false
}

/// Check if request messages match a Bash command
/// Bash commands may be chained (cmd1 && cmd2 || cmd3), but the internal LLM only sees individual commands
/// So we need to check if any part of the command chain matches
pub fn messages_match_bash_command(messages: &[Message], full_command: &str) -> bool {
    // Split command by &&, ||, ;, and | to get individual commands
    // These are the common shell operators for chaining commands
    let command_parts: Vec<&str> = full_command
        .split("&&")
        .flat_map(|s| s.split("||"))
        .flat_map(|s| s.split(';'))
        .flat_map(|s| s.split('|'))
        .map(|s| s.trim())
        .filter(|s| !s.is_empty())
        .collect();

    for message in messages {
        for text in message_texts(message) {
            // Check if any command part is in the message
            for part in &command_parts {
                if text_has_command(text, part) {
                    return true;
                }
            }
            // Also check if full command is in message (original behavior)
            if text_has_command(text, full_command) {
                return true;
            }
        }
    }
    false
}

/// Extract all tool_use_ids from tool_result blocks in the request
pub fn extract_tool_result_ids(request: &PostMessagesRequest) -> Vec<String> {
    let mut ids = Vec::new();
    for message in &request.messages {
        if let MessageContent::Blocks(blocks) = &message.content {
            for block in blocks {
                if let ContentBlock::ToolResult { tool_use_id, .. } = block {
                    ids.push(tool_use_id.clone());
                }
            }
        }
    }
    ids
}

/// A `<task-notification>` that Claude Code injects into a conversation when one of
/// its background tasks (async agent, background Bash, Monitor) stops.
#[derive(Debug, Clone, PartialEq, Eq)]
pub(super) struct TaskNotification {
    pub(super) task_id: Option<String>,
    pub(super) tool_use_id: Option<String>,
    pub(super) result: Option<String>,
    /// The task stopped but is expected to resume, e.g. an agent that ended its
    /// turn while background work of its own is still running.
    pub(super) is_interim: bool,
}

/// Extract all task notifications from the text content of the request messages
fn extract_task_notifications(messages: &[Message]) -> Vec<TaskNotification> {
    const OPEN: &str = "<task-notification>";
    const CLOSE: &str = "</task-notification>";

    let mut notifications = Vec::new();
    for message in messages {
        for text in message_texts(message) {
            let mut rest = text;
            while let Some(start) = rest.find(OPEN) {
                let after_open = &rest[start + OPEN.len()..];
                let Some(end) = after_open.find(CLOSE) else {
                    break;
                };
                let body = &after_open[..end];
                let summary = tag_value(body, "summary").unwrap_or_default();
                let note = tag_value(body, "note").unwrap_or_default();
                notifications.push(TaskNotification {
                    task_id: tag_value(body, "task-id").map(str::to_string),
                    tool_use_id: tag_value(body, "tool-use-id").map(str::to_string),
                    result: tag_value(body, "result").map(str::to_string),
                    is_interim: note.contains("interim")
                        || note.contains("background work of its own still running")
                        || summary.contains("waiting on its own background work"),
                });
                rest = &after_open[end + CLOSE.len()..];
            }
        }
    }
    notifications
}

/// Task notifications that arrived since the conversation's last assistant turn.
///
/// Earlier notifications stay in the history of every later request and were already
/// handled when they were new. Acting on them again would be wrong: an agent that has
/// resumed since an old notification may look finished by the time it is read again.
pub(super) fn new_task_notifications(messages: &[Message]) -> Vec<TaskNotification> {
    let first_new = messages
        .iter()
        .rposition(|m| m.role == MessageRole::Assistant)
        .map_or(0, |i| i + 1);
    extract_task_notifications(&messages[first_new..])
}

/// A background task an agent started: a tool call with `run_in_background: true`
/// (Bash, Agent) or a Monitor.
#[derive(Debug, Clone, PartialEq, Eq)]
pub(super) struct BackgroundChild {
    pub(super) tool_use_id: String,
    /// A background agent. Its notifications can be interim, so whether it is still
    /// running is decided by the span processor, not by this conversation.
    pub(super) is_agent: bool,
    /// The tool_result of the launch, which names the task id TaskStop refers to.
    launch_result: Option<String>,
    /// A notification with this task's tool-use-id arrived.
    notified: bool,
}

/// The background tasks one agent started, accumulated over all of its requests.
///
/// A single request is not enough: after compaction, or in a side request Claude Code
/// makes for the agent, the history no longer has the launches, so what a request shows
/// is only added, never used to forget a task.
///
/// A task ends when a `<task-notification>` with its `<tool-use-id>` arrives (Monitor
/// events carry none, only the "stream ended" one does), or when the agent stops it with
/// TaskStop (whose task_id appears in the tool_result that launched the task; a stopped
/// task may get no notification).
#[derive(Debug, Clone, Default)]
pub(super) struct BackgroundTasks {
    children: HashMap<String, BackgroundChild>,
    stopped_task_ids: HashSet<String>,
}

impl BackgroundTasks {
    /// Record what the conversation in one of the agent's requests shows.
    pub(super) fn observe(&mut self, messages: &[Message]) {
        const STOP_TOOLS: [&str; 3] = ["TaskStop", "KillShell", "KillBash"];

        for message in messages {
            let MessageContent::Blocks(blocks) = &message.content else {
                continue;
            };
            for block in blocks {
                match block {
                    ContentBlock::ToolUse(ToolUseBlock {
                        id, name, input, ..
                    }) => {
                        if STOP_TOOLS.contains(&name.as_str()) {
                            self.stopped_task_ids.extend(
                                ["task_id", "shell_id"]
                                    .iter()
                                    .filter_map(|key| input.get(*key)?.as_str())
                                    .filter(|task_id| !task_id.is_empty())
                                    .map(str::to_string),
                            );
                        } else if name == "Monitor"
                            || input.get("run_in_background") == Some(&Value::Bool(true))
                        {
                            self.children
                                .entry(id.clone())
                                .or_insert_with(|| BackgroundChild {
                                    tool_use_id: id.clone(),
                                    is_agent: SpawningToolType::from_name(name)
                                        == Some(SpawningToolType::Task),
                                    launch_result: None,
                                    notified: false,
                                });
                        }
                    }
                    ContentBlock::ToolResult {
                        tool_use_id,
                        content,
                        ..
                    } => {
                        if let Some(child) = self.children.get_mut(tool_use_id)
                            && child.launch_result.is_none()
                        {
                            child.launch_result = extract_tool_output(content.as_ref());
                        }
                    }
                    _ => {}
                }
            }
        }

        if self.children.is_empty() {
            return;
        }
        for notification in extract_task_notifications(messages) {
            if let Some(child) = notification
                .tool_use_id
                .and_then(|id| self.children.get_mut(&id))
            {
                child.notified = true;
            }
        }
    }

    /// Tasks that have not ended. A background agent's notifications do not end it
    /// (they can be interim), only a TaskStop does.
    pub(super) fn open(&self) -> impl Iterator<Item = &BackgroundChild> {
        self.children.values().filter(|child| {
            let stopped = child.launch_result.as_ref().is_some_and(|result| {
                self.stopped_task_ids
                    .iter()
                    .any(|task_id| result.contains(task_id.as_str()))
            });
            let notified = child.notified && !child.is_agent;
            !stopped && !notified
        })
    }
}

fn message_texts(message: &Message) -> Vec<&str> {
    match &message.content {
        MessageContent::String(s) => vec![s.as_str()],
        MessageContent::Blocks(blocks) => blocks
            .iter()
            .filter_map(|b| {
                if let ContentBlock::Text(TextBlock { text, .. }) = b {
                    Some(text.as_str())
                } else {
                    None
                }
            })
            .collect(),
    }
}

fn tag_value<'a>(body: &'a str, tag: &str) -> Option<&'a str> {
    let open = format!("<{tag}>");
    let close = format!("</{tag}>");
    let start = body.find(&open)? + open.len();
    let end = body[start..].find(&close)? + start;
    Some(body[start..end].trim())
}

fn text_has_command(text: &str, command_or_part: &str) -> bool {
    text.trim().to_lowercase().contains(&format!(
        "command: {}",
        command_or_part.trim().to_lowercase()
    ))
}

#[cfg(test)]
mod tests {
    use super::*;
    use serde_json::json;

    fn messages(value: serde_json::Value) -> Vec<Message> {
        serde_json::from_value(value).unwrap()
    }

    fn ids(tasks: &BackgroundTasks) -> Vec<String> {
        let mut ids: Vec<String> = tasks
            .open()
            .map(|child| child.tool_use_id.clone())
            .collect();
        ids.sort();
        ids
    }

    fn open_ids(value: serde_json::Value) -> Vec<String> {
        let mut tasks = BackgroundTasks::default();
        tasks.observe(&messages(value));
        ids(&tasks)
    }

    fn launches() -> serde_json::Value {
        json!([
            { "role": "user", "content": "go" },
            { "role": "assistant", "content": [
                { "type": "tool_use", "id": "toolu_monitor", "name": "Monitor",
                  "input": { "command": "tail -f log" } },
                { "type": "tool_use", "id": "toolu_bash", "name": "Bash",
                  "input": { "command": "sleep 300", "run_in_background": true } },
                { "type": "tool_use", "id": "toolu_ls", "name": "Bash",
                  "input": { "command": "ls" } },
            ] },
            { "role": "user", "content": [
                { "type": "tool_result", "tool_use_id": "toolu_monitor",
                  "content": "Monitor started (task bs1zmft5u)" },
                { "type": "tool_result", "tool_use_id": "toolu_bash",
                  "content": "Command running in background with ID: bf8h61amv." },
                { "type": "tool_result", "tool_use_id": "toolu_ls", "content": "a.txt" },
            ] },
        ])
    }

    fn with(mut history: serde_json::Value, message: serde_json::Value) -> serde_json::Value {
        history.as_array_mut().unwrap().push(message);
        history
    }

    #[test]
    fn background_launches_are_open() {
        assert_eq!(open_ids(launches()), vec!["toolu_bash", "toolu_monitor"]);
    }

    #[test]
    fn history_without_the_launches_does_not_forget_open_tasks() {
        let mut tasks = BackgroundTasks::default();
        tasks.observe(&messages(launches()));

        // After compaction, or in a side request, the launches are gone.
        let compacted = json!([{ "role": "user", "content": "Summary of the work so far." }]);
        tasks.observe(&messages(compacted.clone()));
        assert_eq!(ids(&tasks), vec!["toolu_bash", "toolu_monitor"]);

        // Ends seen later still apply: a notification, and a TaskStop whose task id is
        // only in the launch result seen before compaction.
        let ended = with(
            compacted,
            json!({ "role": "user", "content": [{ "type": "text", "text":
                "<task-notification>\n<task-id>bs1zmft5u</task-id>\n\
                 <tool-use-id>toolu_monitor</tool-use-id>\n<status>completed</status>\n\
                 </task-notification>" }] }),
        );
        let stopped = with(
            ended,
            json!({ "role": "assistant", "content": [
                { "type": "tool_use", "id": "toolu_stop", "name": "TaskStop",
                  "input": { "task_id": "bf8h61amv" } },
            ] }),
        );
        tasks.observe(&messages(stopped));
        assert!(ids(&tasks).is_empty());
    }

    #[test]
    fn monitor_events_do_not_end_the_monitor() {
        let event = json!({ "role": "user", "content": [{ "type": "text", "text":
            "<task-notification>\n<task-id>bs1zmft5u</task-id>\n\
             <summary>Monitor event</summary>\n<event>tick 1</event>\n</task-notification>" }] });
        let history = with(launches(), event);
        assert_eq!(
            open_ids(history.clone()),
            vec!["toolu_bash", "toolu_monitor"]
        );

        let ended = json!({ "role": "user", "content": [{ "type": "text", "text":
            "<task-notification>\n<task-id>bs1zmft5u</task-id>\n\
             <tool-use-id>toolu_monitor</tool-use-id>\n<status>completed</status>\n\
             <summary>Monitor stream ended</summary>\n</task-notification>" }] });
        assert_eq!(open_ids(with(history, ended)), vec!["toolu_bash"]);
    }

    #[test]
    fn stopped_task_is_not_open() {
        let stop = json!({ "role": "assistant", "content": [
            { "type": "tool_use", "id": "toolu_stop", "name": "TaskStop",
              "input": { "task_id": "bf8h61amv" } },
        ] });
        assert_eq!(open_ids(with(launches(), stop)), vec!["toolu_monitor"]);
    }
}
