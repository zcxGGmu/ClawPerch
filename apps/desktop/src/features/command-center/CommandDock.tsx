import type { RuntimeCommandTemplate } from "@clawperch/runtime-contract";
import { useMemo, useState } from "react";
import {
  createCommandService,
  type CommandPreview,
  type CommandRequest,
  type CommandResult,
  type CommandService,
  type CommandTargetKind,
} from "../../services/commandService";
import { copy } from "../copy";
import type { RuntimeAgentDetail } from "../runtime-snapshot/runtimeSnapshotSelectors";
import { CommandPreviewDialog } from "./CommandPreviewDialog";

interface CommandDockProps {
  commandService?: CommandService;
  detail?: RuntimeAgentDetail;
  onCommandResult?(result: CommandResult): void;
  snapshotId?: string;
}

export function CommandDock({
  commandService,
  detail,
  onCommandResult,
  snapshotId = "fixture-snapshot",
}: CommandDockProps) {
  const service = useMemo(() => commandService ?? createCommandService(), [commandService]);
  const commands = detail?.commands ?? [];
  const [activePreview, setActivePreview] = useState<CommandPreview>();
  const [activeRequest, setActiveRequest] = useState<CommandRequest>();
  const [activeResult, setActiveResult] = useState<CommandResult>();

  async function handlePreview(command: RuntimeCommandTemplate) {
    if (!detail) {
      return;
    }

    const request = buildCommandRequest(command, detail, snapshotId);
    const result = await service.preview(request);

    setActiveResult(undefined);
    setActiveRequest(request);

    if (result.ok) {
      setActivePreview(result.preview);
    } else {
      setActivePreview(undefined);
      setActiveResult(blockedResultFromError(request, result.error.message));
    }
  }

  async function handleConfirm() {
    if (!activeRequest) {
      return;
    }

    const request = activePreview?.approvalRequired
      ? { ...activeRequest, approvalId: `approval-${Date.now()}` }
      : activeRequest;
    const result = await service.executeSafe(request);

    const commandResult = result.ok
      ? result.result
      : result.result ?? blockedResultFromError(request, result.error.message);

    setActivePreview(undefined);
    setActiveResult(commandResult);
    onCommandResult?.(commandResult);
  }

  function handleCloseDialog() {
    setActivePreview(undefined);
    setActiveResult(undefined);
  }

  return (
    <section className="command-dock" aria-label={copy.commandDock.title}>
      <div className="panel-heading">
        <h2>{copy.commandDock.title}</h2>
        <p>{copy.commandDock.previewOnly}</p>
      </div>
      {commands.length === 0 ? (
        <p>{copy.commandDock.empty}</p>
      ) : (
        <CommandButtons commands={commands} onPreview={handlePreview} />
      )}
      <CommandPreviewDialog
        preview={activePreview}
        result={activeResult}
        onCancel={handleCloseDialog}
        onConfirm={handleConfirm}
      />
    </section>
  );
}

function CommandButtons({
  commands,
  onPreview,
}: {
  commands: RuntimeCommandTemplate[];
  onPreview(command: RuntimeCommandTemplate): void;
}) {
  return (
    <ul className="command-dock__buttons" aria-label={copy.commandDock.commandListAriaLabel}>
      {commands.map((command) => (
        <li
          key={command.id}
          className={`command-preview-chip command-preview-chip--${command.riskLevel}`}
        >
          <span>{command.label}</span>
          <small>
            {formatRiskLabel(command.riskLevel)} · {command.requiresApproval ? "需要审批" : "无需审批"}
          </small>
          <button type="button" onClick={() => onPreview(command)}>
            预览 {command.label}
          </button>
        </li>
      ))}
    </ul>
  );
}

function formatRiskLabel(riskLevel: RuntimeCommandTemplate["riskLevel"]): string {
  if (riskLevel === "safe") {
    return "Safe";
  }

  return riskLevel === "dangerous" ? "Dangerous" : "Guarded";
}

function buildCommandRequest(
  command: RuntimeCommandTemplate,
  detail: RuntimeAgentDetail,
  snapshotId: string,
): CommandRequest {
  const brokerCommandId = toBrokerCommandId(command.id);
  const targetKind = toBrokerTargetKind(command.targetKind, brokerCommandId);

  return {
    commandId: brokerCommandId,
    targetKind,
    targetId: targetIdFor(targetKind, command, detail),
    requestedAt: new Date().toISOString(),
    snapshotId,
  };
}

function toBrokerCommandId(commandId: string): string {
  const commandMap: Record<string, string> = {
    "approve-resume": "request_agent_recover",
    "open-logs": "open_log_summary",
    "open-task": "focus_agent",
    "pause-cost-risk": "request_agent_recover",
    "reconnect-agent": "request_agent_recover",
    "retry-command": "preview_retry_task",
    "rollback-command": "rollback_last_command",
    "sync-status": "refresh_runtime_snapshot",
  };

  return commandMap[commandId] ?? commandId;
}

function toBrokerTargetKind(commandTargetKind: string, brokerCommandId: string): CommandTargetKind {
  if (brokerCommandId === "refresh_runtime_snapshot") {
    return "app";
  }

  if (brokerCommandId === "rollback_last_command") {
    return "command";
  }

  if (brokerCommandId === "preview_retry_task") {
    return "task";
  }

  if (commandTargetKind === "task" || commandTargetKind === "source") {
    return commandTargetKind;
  }

  return "agent";
}

function targetIdFor(
  targetKind: CommandTargetKind,
  command: RuntimeCommandTemplate,
  detail: RuntimeAgentDetail,
): string {
  if (targetKind === "app") {
    return "runtime";
  }

  if (targetKind === "task") {
    return detail.currentTask?.id ?? detail.agent.currentTaskId ?? detail.agent.id;
  }

  if (targetKind === "command") {
    return command.id;
  }

  return detail.agent.id;
}

function blockedResultFromError(request: CommandRequest, message: string): CommandResult {
  return {
    commandId: request.commandId,
    targetKind: request.targetKind,
    targetId: request.targetId,
    status: "blocked",
    summary: message,
    expectedTransition: "Command is blocked by the broker.",
    rollbackActionId: null,
    auditId: "unavailable",
    evidenceEventIds: [],
    error: {
      code: "CommandBlocked",
      message,
      retryable: false,
    },
  };
}
