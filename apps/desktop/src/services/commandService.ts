import { invoke } from "@tauri-apps/api/core";

export type CommandTargetKind = "agent" | "app" | "command" | "source" | "task";
export type CommandRiskLevel = "safe" | "guarded" | "dangerous";
export type CommandStatus = "approved" | "blocked" | "failed" | "previewed" | "rolled_back" | "sent";

export interface CommandRequest {
  commandId: string;
  targetKind: CommandTargetKind;
  targetId: string;
  snapshotId: string;
  requestedAt?: string;
  approvalId?: string | null;
}

export interface CommandPreview {
  commandId: string;
  targetKind: CommandTargetKind;
  targetId: string;
  riskLevel: CommandRiskLevel;
  approvalRequired: boolean;
  expectedTransition: string;
  rollbackActionId: string | null;
  summary: string;
  blockedReason?: string | null;
}

export interface CommandResultError {
  code: CommandErrorCode;
  message: string;
  retryable: boolean;
}

export interface CommandResult {
  commandId: string;
  targetKind: CommandTargetKind;
  targetId: string;
  status: CommandStatus;
  summary: string;
  expectedTransition: string;
  rollbackActionId: string | null;
  auditId: string;
  evidenceEventIds: string[];
  error?: CommandResultError | null;
}

export type CommandErrorCode = "CommandBlocked" | "CommandFailed" | "StorageUnavailable" | "Unknown";

export interface CommandError {
  code: CommandErrorCode;
  message: string;
  retryable: boolean;
  evidenceEventIds?: string[];
}

export type CommandPreviewResult =
  | { ok: true; preview: CommandPreview; completedAt: string; requestId?: string }
  | { ok: false; error: CommandError; completedAt: string; requestId?: string };

export type CommandResultEnvelope =
  | { ok: true; result: CommandResult; completedAt: string; requestId?: string }
  | { ok: false; error: CommandError; result?: CommandResult; completedAt: string; requestId?: string };

export interface CommandService {
  preview(request: CommandRequest): Promise<CommandPreviewResult>;
  executeSafe(request: CommandRequest): Promise<CommandResultEnvelope>;
}

const COMMAND_ERROR_CODES = new Set<CommandErrorCode>([
  "CommandBlocked",
  "CommandFailed",
  "StorageUnavailable",
  "Unknown",
]);

export function createIpcCommandService(now: () => string = () => new Date().toISOString()): CommandService {
  return {
    async preview(request) {
      return callCommandPreview("preview_command", request, now);
    },
    async executeSafe(request) {
      return callCommandResult("execute_command", request, now);
    },
  };
}

export function createCommandService(): CommandService {
  if (typeof window !== "undefined" && "__TAURI_INTERNALS__" in window) {
    return createIpcCommandService();
  }

  return createMemoryCommandService();
}

export function createMemoryCommandService(now: () => string = () => new Date().toISOString()): CommandService {
  return {
    async preview(request) {
      const definition = localCommandDefinition(request.commandId);
      const completedAt = now();

      if (!definition || definition.targetKind !== request.targetKind || definition.riskLevel === "dangerous") {
        return blockedPreview("Command is blocked by the local broker", completedAt);
      }

      return {
        ok: true,
        preview: {
          commandId: definition.commandId,
          targetKind: request.targetKind,
          targetId: request.targetId,
          riskLevel: definition.riskLevel,
          approvalRequired: definition.approvalRequired,
          expectedTransition: definition.expectedTransition,
          rollbackActionId: definition.rollbackActionId,
          summary: definition.summary,
        },
        completedAt,
      };
    },
    async executeSafe(request) {
      const definition = localCommandDefinition(request.commandId);
      const completedAt = now();

      if (!definition || definition.targetKind !== request.targetKind || definition.riskLevel !== "safe") {
        return blockedResult(request, "Command is blocked by the local broker", completedAt);
      }

      return {
        ok: true,
        result: {
          commandId: definition.commandId,
          targetKind: request.targetKind,
          targetId: request.targetId,
          status: "sent",
          summary: definition.summary,
          expectedTransition: definition.expectedTransition,
          rollbackActionId: definition.rollbackActionId,
          auditId: `local-audit-${completedAt}`,
          evidenceEventIds: [],
        },
        completedAt,
      };
    },
  };
}

async function callCommandPreview(
  commandName: "preview_command",
  request: CommandRequest,
  now: () => string,
): Promise<CommandPreviewResult> {
  try {
    const envelope = await invoke(commandName, { request: prepareRequest(request) });
    return parseCommandPreviewEnvelope(envelope, now);
  } catch {
    return blockedPreview("Command IPC request failed", now(), true);
  }
}

async function callCommandResult(
  commandName: "execute_command",
  request: CommandRequest,
  now: () => string,
): Promise<CommandResultEnvelope> {
  try {
    const envelope = await invoke(commandName, { request: prepareRequest(request) });
    return parseCommandResultEnvelope(envelope, now);
  } catch {
    return {
      ok: false,
      error: {
        code: "Unknown",
        message: "Command IPC request failed",
        retryable: true,
      },
      completedAt: now(),
    };
  }
}

function prepareRequest(request: CommandRequest): Record<string, unknown> {
  return Object.fromEntries(
    Object.entries({
      commandId: request.commandId,
      targetKind: request.targetKind,
      targetId: request.targetId,
      requestedAt: request.requestedAt,
      snapshotId: request.snapshotId,
      approvalId: request.approvalId ?? undefined,
    }).filter(([, value]) => value !== undefined),
  );
}

function parseCommandPreviewEnvelope(envelope: unknown, now: () => string): CommandPreviewResult {
  if (!isRecord(envelope)) {
    return blockedPreview("Command IPC response was malformed", now(), true);
  }

  const completedAt = typeof envelope.completedAt === "string" ? envelope.completedAt : now();
  const requestId = typeof envelope.requestId === "string" ? envelope.requestId : undefined;

  if (envelope.ok === true) {
    const preview = parseCommandPreview(envelope.data);

    if (!preview) {
      return blockedPreview("Command preview response validation failed", completedAt, true, requestId);
    }

    return { ok: true, preview, completedAt, requestId };
  }

  return { ok: false, error: parseCommandError(envelope.error), completedAt, requestId };
}

function parseCommandResultEnvelope(envelope: unknown, now: () => string): CommandResultEnvelope {
  if (!isRecord(envelope)) {
    return unknownResult("Command IPC response was malformed", now());
  }

  const completedAt = typeof envelope.completedAt === "string" ? envelope.completedAt : now();
  const requestId = typeof envelope.requestId === "string" ? envelope.requestId : undefined;
  const parsedResult = parseCommandResult(envelope.data);

  if (envelope.ok === true && parsedResult) {
    return { ok: true, result: parsedResult, completedAt, requestId };
  }

  const result: CommandResultEnvelope = {
    ok: false,
    error: parseCommandError(envelope.error),
    completedAt,
    requestId,
  };

  if (parsedResult) {
    result.result = parsedResult;
  }

  return result;
}

function parseCommandPreview(input: unknown): CommandPreview | undefined {
  if (!isRecord(input) || !isCommandTargetKind(input.targetKind) || !isCommandRiskLevel(input.riskLevel)) {
    return undefined;
  }

  if (
    typeof input.commandId !== "string" ||
    typeof input.targetId !== "string" ||
    typeof input.approvalRequired !== "boolean" ||
    typeof input.expectedTransition !== "string" ||
    typeof input.summary !== "string"
  ) {
    return undefined;
  }

  const preview: CommandPreview = {
    commandId: input.commandId,
    targetKind: input.targetKind,
    targetId: input.targetId,
    riskLevel: input.riskLevel,
    approvalRequired: input.approvalRequired,
    expectedTransition: input.expectedTransition,
    rollbackActionId: typeof input.rollbackActionId === "string" ? input.rollbackActionId : null,
    summary: sanitizeDisplayText(input.summary),
  };

  if (typeof input.blockedReason === "string") {
    preview.blockedReason = sanitizeDisplayText(input.blockedReason);
  }

  return preview;
}

function parseCommandResult(input: unknown): CommandResult | undefined {
  if (!isRecord(input) || !isCommandTargetKind(input.targetKind) || !isCommandStatus(input.status)) {
    return undefined;
  }

  if (
    typeof input.commandId !== "string" ||
    typeof input.targetId !== "string" ||
    typeof input.summary !== "string" ||
    typeof input.expectedTransition !== "string" ||
    typeof input.auditId !== "string" ||
    !Array.isArray(input.evidenceEventIds)
  ) {
    return undefined;
  }

  return {
    commandId: input.commandId,
    targetKind: input.targetKind,
    targetId: input.targetId,
    status: input.status,
    summary: sanitizeDisplayText(input.summary),
    expectedTransition: sanitizeDisplayText(input.expectedTransition),
    rollbackActionId: typeof input.rollbackActionId === "string" ? input.rollbackActionId : null,
    auditId: input.auditId,
    evidenceEventIds: input.evidenceEventIds.filter((value): value is string => typeof value === "string"),
    error: input.error ? parseCommandError(input.error) : null,
  };
}

function parseCommandError(input: unknown): CommandError {
  if (!isRecord(input)) {
    return {
      code: "Unknown",
      message: "Command request failed",
      retryable: true,
    };
  }

  const code = COMMAND_ERROR_CODES.has(input.code as CommandErrorCode)
    ? (input.code as CommandErrorCode)
    : "Unknown";

  return {
    code,
    message: typeof input.message === "string" ? sanitizeDisplayText(input.message) : "Command request failed",
    retryable: typeof input.retryable === "boolean" ? input.retryable : code === "Unknown",
    evidenceEventIds: Array.isArray(input.evidenceEventIds)
      ? input.evidenceEventIds.filter((value): value is string => typeof value === "string")
      : undefined,
  };
}

function blockedPreview(
  message: string,
  completedAt: string,
  retryable = false,
  requestId?: string,
): CommandPreviewResult {
  return {
    ok: false,
    error: {
      code: retryable ? "Unknown" : "CommandBlocked",
      message: sanitizeDisplayText(message),
      retryable,
    },
    completedAt,
    requestId,
  };
}

function blockedResult(request: CommandRequest, message: string, completedAt: string): CommandResultEnvelope {
  return {
    ok: false,
    error: {
      code: "CommandBlocked",
      message: sanitizeDisplayText(message),
      retryable: false,
    },
    result: {
      commandId: request.commandId,
      targetKind: request.targetKind,
      targetId: request.targetId,
      status: "blocked",
      summary: sanitizeDisplayText(message),
      expectedTransition: "Command is blocked by the broker.",
      rollbackActionId: null,
      auditId: `local-audit-${completedAt}`,
      evidenceEventIds: [],
      error: {
        code: "CommandBlocked",
        message: sanitizeDisplayText(message),
        retryable: false,
      },
    },
    completedAt,
  };
}

function unknownResult(message: string, completedAt: string): CommandResultEnvelope {
  return {
    ok: false,
    error: {
      code: "Unknown",
      message: sanitizeDisplayText(message),
      retryable: true,
    },
    completedAt,
  };
}

function localCommandDefinition(commandId: string):
  | {
      commandId: string;
      targetKind: CommandTargetKind;
      riskLevel: CommandRiskLevel;
      approvalRequired: boolean;
      summary: string;
      expectedTransition: string;
      rollbackActionId: string | null;
    }
  | undefined {
  const definitions = new Map([
    [
      "refresh_runtime_snapshot",
      {
        commandId: "refresh_runtime_snapshot",
        targetKind: "app" as const,
        riskLevel: "safe" as const,
        approvalRequired: false,
        summary: "刷新 Runtime Snapshot",
        expectedTransition: "Runtime Snapshot refreshes through the adapter boundary.",
        rollbackActionId: null,
      },
    ],
    [
      "open_log_summary",
      {
        commandId: "open_log_summary",
        targetKind: "agent" as const,
        riskLevel: "safe" as const,
        approvalRequired: false,
        summary: "打开摘要化日志证据",
        expectedTransition: "Sanitized evidence summary opens.",
        rollbackActionId: null,
      },
    ],
    [
      "preview_retry_task",
      {
        commandId: "preview_retry_task",
        targetKind: "task" as const,
        riskLevel: "guarded" as const,
        approvalRequired: true,
        summary: "预览重试任务",
        expectedTransition: "重试任务前先生成审批记录。",
        rollbackActionId: "rollback_last_command",
      },
    ],
  ]);

  return definitions.get(commandId);
}

function sanitizeDisplayText(value: string): string {
  if (value.includes("_SHOULD_NOT_LEAK")) {
    return "Command details were sanitized";
  }

  return value;
}

function isCommandTargetKind(value: unknown): value is CommandTargetKind {
  return value === "agent" || value === "app" || value === "command" || value === "source" || value === "task";
}

function isCommandRiskLevel(value: unknown): value is CommandRiskLevel {
  return value === "safe" || value === "guarded" || value === "dangerous";
}

function isCommandStatus(value: unknown): value is CommandStatus {
  return (
    value === "approved" ||
    value === "blocked" ||
    value === "failed" ||
    value === "previewed" ||
    value === "rolled_back" ||
    value === "sent"
  );
}

function isRecord(value: unknown): value is Record<string, unknown> {
  return Boolean(value) && typeof value === "object" && !Array.isArray(value);
}
