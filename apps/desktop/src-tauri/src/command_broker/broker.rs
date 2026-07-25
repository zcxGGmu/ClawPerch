use serde_json::{json, Value};
use time::format_description::well_known::Rfc3339;
use time::OffsetDateTime;
use uuid::Uuid;

use crate::runtime_error::{CommandResponse, RuntimeError, RuntimeErrorCode};
use crate::storage::{CommandAuditInsert, RuntimeMode, SqliteStorage};

use super::contracts::{
    CommandPreview, CommandRequest, CommandResult, CommandResultError, CommandRiskLevel,
    CommandStatus, CommandTargetKind,
};

#[derive(Clone, Debug)]
pub struct CommandSnapshotContext {
    pub snapshot_id: String,
    pub mode: RuntimeMode,
    pub stale: bool,
}

pub struct CommandBroker<'storage> {
    storage: &'storage SqliteStorage,
}

impl<'storage> CommandBroker<'storage> {
    pub fn new(storage: &'storage SqliteStorage) -> Self {
        Self { storage }
    }

    pub fn preview(&self, request: CommandRequest) -> CommandResponse<CommandPreview> {
        let request_id = format!("command-preview-{}", Uuid::new_v4());
        let completed_at = now();

        let Some(definition) = command_definition(&request.command_id) else {
            self.audit_blocked(&request, "unknown", "Unknown commandId", &completed_at);
            return command_error(
                "Unknown commandId is not in the broker whitelist",
                request_id,
                completed_at,
            );
        };

        if definition.target_kind != request.target_kind {
            self.audit_blocked(
                &request,
                definition.risk_level.as_str(),
                "Command target kind does not match whitelist",
                &completed_at,
            );
            return command_error(
                "Command target kind does not match whitelist",
                request_id,
                completed_at,
            );
        }

        if definition.risk_level == CommandRiskLevel::Dangerous {
            self.audit_blocked(
                &request,
                definition.risk_level.as_str(),
                "Dangerous commands are blocked in V5 MVP",
                &completed_at,
            );
            return command_error(
                "Dangerous command is blocked",
                request_id,
                completed_at,
            );
        }

        let preview = definition.preview_for(&request);
        self.audit(
            &request,
            definition,
            CommandStatus::Previewed,
            None,
            json!({
                "summary": preview.summary,
                "expectedTransition": preview.expected_transition,
                "rollbackActionId": preview.rollback_action_id,
            }),
            &completed_at,
        );

        CommandResponse::ok(preview, request_id, completed_at)
    }

    pub fn execute(
        &self,
        request: CommandRequest,
        snapshot_context: CommandSnapshotContext,
    ) -> CommandResponse<CommandResult> {
        let request_id = format!("command-execute-{}", Uuid::new_v4());
        let completed_at = now();

        let Some(definition) = command_definition(&request.command_id) else {
            self.audit_blocked(&request, "unknown", "Unknown commandId", &completed_at);
            return command_result_error(
                &request,
                "Unknown commandId is not in the broker whitelist",
                request_id,
                completed_at,
            );
        };

        if definition.target_kind != request.target_kind {
            self.audit_blocked(
                &request,
                definition.risk_level.as_str(),
                "Command target kind does not match whitelist",
                &completed_at,
            );
            return command_result_error(
                &request,
                "Command target kind does not match whitelist",
                request_id,
                completed_at,
            );
        }

        if definition.risk_level == CommandRiskLevel::Dangerous {
            let result = blocked_result(
                &request,
                definition,
                "Dangerous command is blocked",
                "Dangerous commands are never executed by the V5 MVP broker.",
            );
            self.audit(
                &request,
                definition,
                CommandStatus::Blocked,
                None,
                result_to_json(&result),
                &completed_at,
            );
            return CommandResponse::error(
                Some(result),
                RuntimeError::new(
                    RuntimeErrorCode::CommandBlocked,
                    "Dangerous command is blocked",
                    false,
                ),
                request_id,
                completed_at,
            );
        }

        if definition.risk_level == CommandRiskLevel::Guarded {
            if snapshot_context.stale {
                let result = blocked_result(
                    &request,
                    definition,
                    "Guarded command blocked because snapshot is stale",
                    "Refresh Runtime Snapshot before guarded commands.",
                );
                self.audit(
                    &request,
                    definition,
                    CommandStatus::Blocked,
                    request.approval_id.as_deref(),
                    result_to_json(&result),
                    &completed_at,
                );
                return CommandResponse::error(
                    Some(result),
                    RuntimeError::new(
                        RuntimeErrorCode::CommandBlocked,
                        "Guarded command blocked because snapshot is stale",
                        true,
                    ),
                    request_id,
                    completed_at,
                );
            }

            if request.approval_id.is_none() {
                let result = blocked_result(
                    &request,
                    definition,
                    "Guarded command requires approval",
                    "Record approval before continuing.",
                );
                self.audit(
                    &request,
                    definition,
                    CommandStatus::Blocked,
                    None,
                    result_to_json(&result),
                    &completed_at,
                );
                return CommandResponse::error(
                    Some(result),
                    RuntimeError::new(
                        RuntimeErrorCode::CommandBlocked,
                        "Guarded command requires approval",
                        false,
                    ),
                    request_id,
                    completed_at,
                );
            }
        }

        let status = if definition.risk_level == CommandRiskLevel::Guarded {
            CommandStatus::Approved
        } else {
            CommandStatus::Sent
        };
        let audit_id = new_audit_id();
        let result = CommandResult {
            command_id: request.command_id.clone(),
            target_kind: request.target_kind,
            target_id: request.target_id.clone(),
            status: status.clone(),
            summary: definition.execution_summary.to_string(),
            expected_transition: definition.expected_transition.to_string(),
            rollback_action_id: definition.rollback_action_id.map(str::to_string),
            audit_id: audit_id.clone(),
            evidence_event_ids: definition.evidence_event_ids(),
            error: None,
        };

        self.persist_audit(CommandAuditInsert {
            id: audit_id,
            command_id: request.command_id,
            target_kind: request.target_kind.as_str().to_string(),
            target_id: request.target_id,
            risk_level: definition.risk_level.as_str().to_string(),
            status: status.as_str().to_string(),
            approval_required: definition.approval_required,
            approved_at: request.approval_id.as_ref().map(|_| completed_at.clone()),
            result_json: result_to_json(&result),
            created_at: completed_at.clone(),
        });

        let _ = snapshot_context.snapshot_id;
        let _ = snapshot_context.mode;

        CommandResponse::ok(result, request_id, completed_at)
    }

    fn audit(
        &self,
        request: &CommandRequest,
        definition: CommandDefinition,
        status: CommandStatus,
        approved_at: Option<&str>,
        result_json: Value,
        created_at: &str,
    ) {
        self.persist_audit(CommandAuditInsert {
            id: new_audit_id(),
            command_id: request.command_id.clone(),
            target_kind: request.target_kind.as_str().to_string(),
            target_id: request.target_id.clone(),
            risk_level: definition.risk_level.as_str().to_string(),
            status: status.as_str().to_string(),
            approval_required: definition.approval_required,
            approved_at: approved_at.map(str::to_string),
            result_json,
            created_at: created_at.to_string(),
        });
    }

    fn audit_blocked(
        &self,
        request: &CommandRequest,
        risk_level: &str,
        summary: &str,
        created_at: &str,
    ) {
        self.persist_audit(CommandAuditInsert {
            id: new_audit_id(),
            command_id: request.command_id.clone(),
            target_kind: request.target_kind.as_str().to_string(),
            target_id: request.target_id.clone(),
            risk_level: risk_level.to_string(),
            status: CommandStatus::Blocked.as_str().to_string(),
            approval_required: false,
            approved_at: None,
            result_json: json!({ "summary": summary }),
            created_at: created_at.to_string(),
        });
    }

    fn persist_audit(&self, audit: CommandAuditInsert) {
        let _ = self.storage.persist_command_audit(audit);
    }
}

#[derive(Clone, Copy)]
struct CommandDefinition {
    command_id: &'static str,
    target_kind: CommandTargetKind,
    risk_level: CommandRiskLevel,
    approval_required: bool,
    summary: &'static str,
    execution_summary: &'static str,
    expected_transition: &'static str,
    rollback_action_id: Option<&'static str>,
}

impl CommandDefinition {
    fn preview_for(self, request: &CommandRequest) -> CommandPreview {
        CommandPreview {
            command_id: self.command_id.to_string(),
            target_kind: request.target_kind,
            target_id: request.target_id.clone(),
            risk_level: self.risk_level,
            approval_required: self.approval_required,
            expected_transition: self.expected_transition.to_string(),
            rollback_action_id: self.rollback_action_id.map(str::to_string),
            summary: self.summary.to_string(),
            blocked_reason: None,
        }
    }

    fn evidence_event_ids(self) -> Vec<String> {
        if self.command_id == "open_log_summary" {
            vec!["evt-command-failed".to_string()]
        } else {
            Vec::new()
        }
    }
}

fn command_definition(command_id: &str) -> Option<CommandDefinition> {
    let definition = match command_id {
        "refresh_runtime_snapshot" => CommandDefinition {
            command_id: "refresh_runtime_snapshot",
            target_kind: CommandTargetKind::App,
            risk_level: CommandRiskLevel::Safe,
            approval_required: false,
            summary: "刷新 Runtime Snapshot",
            execution_summary: "Runtime Snapshot refresh requested through the broker",
            expected_transition: "Runtime Snapshot refreshes through the adapter boundary.",
            rollback_action_id: None,
        },
        "open_log_summary" => CommandDefinition {
            command_id: "open_log_summary",
            target_kind: CommandTargetKind::Agent,
            risk_level: CommandRiskLevel::Safe,
            approval_required: false,
            summary: "打开摘要化日志证据",
            execution_summary: "打开摘要化日志证据",
            expected_transition: "Sanitized evidence summary opens.",
            rollback_action_id: None,
        },
        "focus_agent" => CommandDefinition {
            command_id: "focus_agent",
            target_kind: CommandTargetKind::Agent,
            risk_level: CommandRiskLevel::Safe,
            approval_required: false,
            summary: "聚焦选中的 Agent",
            execution_summary: "Agent selection intent recorded",
            expected_transition: "UI focuses the selected Agent without runtime mutation.",
            rollback_action_id: None,
        },
        "preview_retry_task" => CommandDefinition {
            command_id: "preview_retry_task",
            target_kind: CommandTargetKind::Task,
            risk_level: CommandRiskLevel::Guarded,
            approval_required: true,
            summary: "预览重试任务",
            execution_summary: "Guarded retry approval recorded",
            expected_transition: "重试任务前先生成审批记录。",
            rollback_action_id: Some("rollback_last_command"),
        },
        "request_agent_recover" => CommandDefinition {
            command_id: "request_agent_recover",
            target_kind: CommandTargetKind::Agent,
            risk_level: CommandRiskLevel::Guarded,
            approval_required: true,
            summary: "请求 Agent 恢复",
            execution_summary: "Agent recovery approval recorded",
            expected_transition: "Recovery request remains guarded until approval is verified.",
            rollback_action_id: Some("rollback_last_command"),
        },
        "rollback_last_command" => CommandDefinition {
            command_id: "rollback_last_command",
            target_kind: CommandTargetKind::Command,
            risk_level: CommandRiskLevel::Guarded,
            approval_required: true,
            summary: "预览撤回上一条命令",
            execution_summary: "Rollback approval recorded",
            expected_transition: "Command rollback is simulated and audited.",
            rollback_action_id: None,
        },
        "execute_shell_command" => CommandDefinition {
            command_id: "execute_shell_command",
            target_kind: CommandTargetKind::App,
            risk_level: CommandRiskLevel::Dangerous,
            approval_required: true,
            summary: "危险命令已阻止",
            execution_summary: "Dangerous command blocked",
            expected_transition: "No local shell command is executed.",
            rollback_action_id: None,
        },
        _ => return None,
    };

    Some(definition)
}

fn blocked_result(
    request: &CommandRequest,
    definition: CommandDefinition,
    summary: &str,
    expected_transition: &str,
) -> CommandResult {
    CommandResult {
        command_id: request.command_id.clone(),
        target_kind: request.target_kind,
        target_id: request.target_id.clone(),
        status: CommandStatus::Blocked,
        summary: summary.to_string(),
        expected_transition: expected_transition.to_string(),
        rollback_action_id: definition.rollback_action_id.map(str::to_string),
        audit_id: new_audit_id(),
        evidence_event_ids: Vec::new(),
        error: Some(CommandResultError {
            code: "CommandBlocked".to_string(),
            message: summary.to_string(),
            retryable: definition.risk_level != CommandRiskLevel::Dangerous,
        }),
    }
}

fn command_error(
    message: &str,
    request_id: String,
    completed_at: String,
) -> CommandResponse<CommandPreview> {
    CommandResponse::error(
        None,
        RuntimeError::new(RuntimeErrorCode::CommandBlocked, message, false),
        request_id,
        completed_at,
    )
}

fn command_result_error(
    request: &CommandRequest,
    message: &str,
    request_id: String,
    completed_at: String,
) -> CommandResponse<CommandResult> {
    CommandResponse::error(
        Some(CommandResult {
            command_id: request.command_id.clone(),
            target_kind: request.target_kind,
            target_id: request.target_id.clone(),
            status: CommandStatus::Blocked,
            summary: message.to_string(),
            expected_transition: "Command is blocked by the broker.".to_string(),
            rollback_action_id: None,
            audit_id: new_audit_id(),
            evidence_event_ids: Vec::new(),
            error: Some(CommandResultError {
                code: "CommandBlocked".to_string(),
                message: message.to_string(),
                retryable: false,
            }),
        }),
        RuntimeError::new(RuntimeErrorCode::CommandBlocked, message, false),
        request_id,
        completed_at,
    )
}

fn result_to_json(result: &CommandResult) -> Value {
    serde_json::to_value(result).unwrap_or_else(|_| json!({ "summary": "Command result" }))
}

fn new_audit_id() -> String {
    format!("audit-{}", Uuid::new_v4())
}

fn now() -> String {
    OffsetDateTime::now_utc()
        .format(&Rfc3339)
        .unwrap_or_else(|_| "1970-01-01T00:00:00Z".to_string())
}
