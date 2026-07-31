import { cleanup, fireEvent, render, screen } from "@testing-library/react";
import { afterEach, describe, expect, it, vi } from "vitest";
import type { CommandPreview, CommandResult } from "../../services/commandService";
import { CommandPreviewDialog } from "./CommandPreviewDialog";

const safePreview: CommandPreview = {
  commandId: "refresh_runtime_snapshot",
  targetKind: "app",
  targetId: "runtime",
  riskLevel: "safe",
  approvalRequired: false,
  expectedTransition: "Runtime Snapshot refreshes through the adapter boundary.",
  rollbackActionId: null,
  summary: "刷新 Runtime Snapshot",
};

const guardedPreview: CommandPreview = {
  commandId: "preview_retry_task",
  targetKind: "task",
  targetId: "task-recover-router",
  riskLevel: "guarded",
  approvalRequired: true,
  expectedTransition: "重试任务前先生成审批记录。",
  rollbackActionId: "rollback_last_command",
  summary: "预览重试任务",
};

const blockedDangerousResult: CommandResult = {
  commandId: "execute_shell_command",
  targetKind: "app",
  targetId: "terminal",
  status: "blocked",
  summary: "危险命令已阻止",
  expectedTransition: "不会执行本地 shell。",
  rollbackActionId: null,
  auditId: "audit-dangerous",
  evidenceEventIds: [],
  error: {
    code: "CommandBlocked",
    message: "Dangerous command is blocked",
    retryable: false,
  },
};

describe("CommandPreviewDialog", () => {
  afterEach(() => {
    cleanup();
  });

  it("shows a safe command preview with no approval copy", () => {
    const onConfirm = vi.fn();

    render(
      <CommandPreviewDialog
        preview={safePreview}
        onCancel={vi.fn()}
        onConfirm={onConfirm}
      />,
    );

    expect(screen.getByRole("dialog", { name: "命令预览" })).toBeInTheDocument();
    expect(screen.getByText("刷新 Runtime Snapshot")).toBeInTheDocument();
    expect(screen.getByText("Safe · 无需审批")).toBeInTheDocument();
    fireEvent.click(screen.getByRole("button", { name: "执行安全命令" }));
    expect(onConfirm).toHaveBeenCalled();
  });

  it("shows guarded approval copy before confirmation", () => {
    render(
      <CommandPreviewDialog
        preview={guardedPreview}
        onCancel={vi.fn()}
        onConfirm={vi.fn()}
      />,
    );

    expect(screen.getByText("Guarded · 需要审批")).toBeInTheDocument();
    expect(screen.getByText("重试任务前先生成审批记录。")).toBeInTheDocument();
    expect(screen.getByText("回滚动作：rollback_last_command")).toBeInTheDocument();
    expect(screen.getByRole("button", { name: "记录审批并继续" })).toBeInTheDocument();
  });

  it("shows dangerous command blocked state", () => {
    render(
      <CommandPreviewDialog
        result={blockedDangerousResult}
        onCancel={vi.fn()}
        onConfirm={vi.fn()}
      />,
    );

    expect(screen.getByRole("dialog", { name: "命令结果" })).toBeInTheDocument();
    expect(screen.getByText("危险命令已阻止")).toBeInTheDocument();
    expect(screen.getByText("CommandBlocked")).toBeInTheDocument();
    expect(screen.getByRole("button", { name: "关闭" })).toBeInTheDocument();
  });

  it("does not render shell strings or forbidden markers", () => {
    const { container } = render(
      <CommandPreviewDialog
        result={blockedDangerousResult}
        onCancel={vi.fn()}
        onConfirm={vi.fn()}
      />,
    );

    expect(container).not.toHaveTextContent("rm -rf");
    expect(container).not.toHaveTextContent("execute_shell_command");
    expect(container).not.toHaveTextContent("FULL_COMMAND_SHOULD_NOT_LEAK");
  });
});
