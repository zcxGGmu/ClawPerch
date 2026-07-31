use serde::{Deserialize, Serialize};

#[derive(Clone, Copy, Debug, Deserialize, PartialEq, Eq, Serialize)]
#[serde(rename_all = "snake_case")]
pub enum CommandTargetKind {
    Agent,
    App,
    Command,
    Source,
    Task,
}

impl CommandTargetKind {
    pub fn as_str(&self) -> &'static str {
        match self {
            Self::Agent => "agent",
            Self::App => "app",
            Self::Command => "command",
            Self::Source => "source",
            Self::Task => "task",
        }
    }
}

#[derive(Clone, Debug, Deserialize, PartialEq, Eq, Serialize)]
#[serde(rename_all = "camelCase")]
pub struct CommandRequest {
    pub command_id: String,
    pub target_kind: CommandTargetKind,
    pub target_id: String,
    pub requested_at: String,
    pub snapshot_id: String,
    pub approval_id: Option<String>,
}

#[derive(Clone, Copy, Debug, Deserialize, PartialEq, Eq, Serialize)]
#[serde(rename_all = "lowercase")]
pub enum CommandRiskLevel {
    Safe,
    Guarded,
    Dangerous,
}

impl CommandRiskLevel {
    pub fn as_str(&self) -> &'static str {
        match self {
            Self::Safe => "safe",
            Self::Guarded => "guarded",
            Self::Dangerous => "dangerous",
        }
    }
}

#[derive(Clone, Debug, Deserialize, PartialEq, Eq, Serialize)]
#[serde(rename_all = "snake_case")]
pub enum CommandStatus {
    Approved,
    Blocked,
    Failed,
    Previewed,
    RolledBack,
    Sent,
}

impl CommandStatus {
    pub fn as_str(&self) -> &'static str {
        match self {
            Self::Approved => "approved",
            Self::Blocked => "blocked",
            Self::Failed => "failed",
            Self::Previewed => "previewed",
            Self::RolledBack => "rolled_back",
            Self::Sent => "sent",
        }
    }
}

#[derive(Clone, Debug, PartialEq, Eq, Serialize)]
#[serde(rename_all = "camelCase")]
pub struct CommandPreview {
    pub command_id: String,
    pub target_kind: CommandTargetKind,
    pub target_id: String,
    pub risk_level: CommandRiskLevel,
    pub approval_required: bool,
    pub expected_transition: String,
    pub rollback_action_id: Option<String>,
    pub summary: String,
    pub blocked_reason: Option<String>,
}

#[derive(Clone, Debug, PartialEq, Eq, Serialize)]
#[serde(rename_all = "camelCase")]
pub struct CommandResult {
    pub command_id: String,
    pub target_kind: CommandTargetKind,
    pub target_id: String,
    pub status: CommandStatus,
    pub summary: String,
    pub expected_transition: String,
    pub rollback_action_id: Option<String>,
    pub audit_id: String,
    pub evidence_event_ids: Vec<String>,
    pub error: Option<CommandResultError>,
}

#[derive(Clone, Debug, PartialEq, Eq, Serialize)]
#[serde(rename_all = "camelCase")]
pub struct CommandResultError {
    pub code: String,
    pub message: String,
    pub retryable: bool,
}
