import { invoke } from "@tauri-apps/api/core";
import { describe, expect, it, vi, beforeEach } from "vitest";
import {
  createIpcCommandService,
  type CommandPreview,
  type CommandResult,
} from "./commandService";

vi.mock("@tauri-apps/api/core", () => ({
  invoke: vi.fn(),
}));

const invokeMock = vi.mocked(invoke);

const preview: CommandPreview = {
  commandId: "refresh_runtime_snapshot",
  targetKind: "app",
  targetId: "runtime",
  riskLevel: "safe",
  approvalRequired: false,
  expectedTransition: "Runtime Snapshot refreshes through the adapter boundary.",
  rollbackActionId: null,
  summary: "刷新 Runtime Snapshot",
};

const sentResult: CommandResult = {
  commandId: "open_log_summary",
  targetKind: "agent",
  targetId: "router",
  status: "sent",
  summary: "打开摘要化日志证据",
  expectedTransition: "Sanitized evidence summary opens.",
  rollbackActionId: null,
  auditId: "audit-1",
  evidenceEventIds: ["evt-command-failed"],
};

describe("commandService", () => {
  beforeEach(() => {
    invokeMock.mockReset();
  });

  it("parses a safe command preview envelope", async () => {
    invokeMock.mockResolvedValue({
      ok: true,
      data: preview,
      requestId: "command-preview-1",
      completedAt: "2026-07-25T08:00:00Z",
    });

    const service = createIpcCommandService(() => "2026-07-25T08:00:01Z");
    const result = await service.preview({
      commandId: "refresh_runtime_snapshot",
      targetKind: "app",
      targetId: "runtime",
      snapshotId: "snapshot-current",
    });

    expect(invokeMock).toHaveBeenCalledWith("preview_command", {
      request: {
        commandId: "refresh_runtime_snapshot",
        targetKind: "app",
        targetId: "runtime",
        snapshotId: "snapshot-current",
      },
    });
    expect(result).toEqual({
      ok: true,
      preview,
      completedAt: "2026-07-25T08:00:00Z",
      requestId: "command-preview-1",
    });
  });

  it("parses a safe command execution envelope", async () => {
    invokeMock.mockResolvedValue({
      ok: true,
      data: sentResult,
      requestId: "command-execute-1",
      completedAt: "2026-07-25T08:02:00Z",
    });

    const service = createIpcCommandService(() => "2026-07-25T08:02:01Z");
    const result = await service.executeSafe({
      commandId: "open_log_summary",
      targetKind: "agent",
      targetId: "router",
      snapshotId: "snapshot-current",
    });

    expect(invokeMock).toHaveBeenCalledWith("execute_command", {
      request: {
        commandId: "open_log_summary",
        targetKind: "agent",
        targetId: "router",
        snapshotId: "snapshot-current",
      },
    });
    expect(result.ok).toBe(true);
    expect(result.ok ? result.result.status : undefined).toBe("sent");
  });

  it("maps blocked command envelopes without exposing shell strings", async () => {
    invokeMock.mockResolvedValue({
      ok: false,
      error: {
        code: "CommandBlocked",
        message: "Dangerous command is blocked",
        retryable: false,
      },
      requestId: "command-block-1",
      completedAt: "2026-07-25T08:03:00Z",
    });

    const service = createIpcCommandService(() => "2026-07-25T08:03:01Z");
    const result = await service.executeSafe({
      commandId: "execute_shell_command",
      targetKind: "app",
      targetId: "terminal",
      snapshotId: "snapshot-current",
    });

    expect(result.ok).toBe(false);
    expect(result.ok ? undefined : result.error.code).toBe("CommandBlocked");
    expect(JSON.stringify(result)).not.toContain("FULL_COMMAND_SHOULD_NOT_LEAK");
    expect(JSON.stringify(result)).not.toContain("rm -rf");
  });

  it("does not construct shell strings when previewing a dangerous command", async () => {
    invokeMock.mockResolvedValue({
      ok: false,
      error: {
        code: "CommandBlocked",
        message: "Dangerous command is blocked",
        retryable: false,
      },
      requestId: "command-preview-dangerous-1",
      completedAt: "2026-07-25T09:00:00Z",
    });

    const service = createIpcCommandService(() => "2026-07-25T09:00:01Z");
    const result = await service.preview({
      commandId: "execute_shell_command",
      targetKind: "app",
      targetId: "terminal",
      requestedAt: "2026-07-25T09:00:00Z",
      snapshotId: "snapshot-local-readonly",
    });

    expect(result.ok).toBe(false);
    expect(result.ok ? undefined : result.error.code).toBe("CommandBlocked");
    expect(invokeMock).toHaveBeenCalledWith("preview_command", {
      request: {
        commandId: "execute_shell_command",
        targetKind: "app",
        targetId: "terminal",
        requestedAt: "2026-07-25T09:00:00Z",
        snapshotId: "snapshot-local-readonly",
      },
    });
    expect(JSON.stringify(invokeMock.mock.calls)).not.toContain("FULL_COMMAND_SHOULD_NOT_LEAK");
    expect(JSON.stringify(invokeMock.mock.calls)).not.toContain("rm ");
    expect(JSON.stringify(result)).not.toContain("FULL_COMMAND_SHOULD_NOT_LEAK");
    expect(JSON.stringify(result)).not.toContain("rm ");
  });

  it("sanitizes raw IPC exceptions", async () => {
    invokeMock.mockRejectedValue(new Error("raw stderr leaked SECRET_VALUE_SHOULD_NOT_LEAK"));

    const service = createIpcCommandService(() => "2026-07-25T08:04:00Z");
    const result = await service.preview({
      commandId: "refresh_runtime_snapshot",
      targetKind: "app",
      targetId: "runtime",
      snapshotId: "snapshot-current",
    });

    expect(result.ok).toBe(false);
    expect(JSON.stringify(result)).not.toContain("SECRET_VALUE_SHOULD_NOT_LEAK");
  });
});
