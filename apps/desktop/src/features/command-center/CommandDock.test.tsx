import type { RuntimeSnapshot } from "@clawperch/runtime-contract";
import { cleanup, fireEvent, render, screen, waitFor, within } from "@testing-library/react";
import { afterEach, describe, expect, it, vi } from "vitest";
import baseRuntimeSnapshot from "../../fixtures/runtime/base-runtime-snapshot.json";
import { createMemoryCommandService } from "../../services/commandService";
import type { RuntimeSnapshotState } from "../runtime-snapshot/runtimeSnapshotStore";
import { selectAgentDetail } from "../runtime-snapshot/runtimeSnapshotSelectors";
import { CommandDock } from "./CommandDock";

const runtimeSnapshot = baseRuntimeSnapshot as RuntimeSnapshot;

function readyState(overrides: Partial<RuntimeSnapshotState> = {}): RuntimeSnapshotState {
  return {
    status: "ready",
    snapshot: runtimeSnapshot,
    filter: {},
    searchQuery: "",
    ...overrides,
  };
}

describe("CommandDock", () => {
  afterEach(() => {
    cleanup();
  });

  it("renders command templates as preview chips, not executable buttons", () => {
    const detail = selectAgentDetail(readyState({ selectedAgentId: "router" }));

    if (!detail) {
      throw new Error("router detail is required for CommandDock tests");
    }

    render(<CommandDock detail={detail} />);

    expect(screen.getByText("重试命令")).toBeInTheDocument();
    expect(screen.getByText("查看日志")).toBeInTheDocument();
    expect(screen.getByText("当前为 fixture 模式，仅展示命令预览。")).toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "重试命令 Guarded" })).not.toBeInTheDocument();
  });

  it("shows command availability and approval requirements without shell command text", () => {
    const detail = selectAgentDetail(readyState({ selectedAgentId: "router" }));

    if (!detail) {
      throw new Error("router detail is required for CommandDock tests");
    }

    const { container } = render(<CommandDock detail={detail} />);

    const commandList = within(container).getByRole("list", { name: "可用命令预览" });

    expect(commandList).toHaveTextContent("重试命令");
    expect(commandList).toHaveTextContent("Guarded · 无需审批");
    expect(commandList).toHaveTextContent("查看日志");
    expect(commandList).toHaveTextContent("Safe · 无需审批");
    expect(commandList).toHaveTextContent("撤回命令");
    expect(commandList).toHaveTextContent("Guarded · 需要审批");
    expect(commandList).not.toHaveTextContent("execute_shell_command");
    expect(commandList).not.toHaveTextContent("FULL_COMMAND_SHOULD_NOT_LEAK");
  });

  it("opens a broker-backed preview dialog from a command chip", async () => {
    const detail = selectAgentDetail(readyState({ selectedAgentId: "router" }));
    const onCommandResult = vi.fn();

    if (!detail) {
      throw new Error("router detail is required for CommandDock tests");
    }

    const { container } = render(
      <CommandDock
        commandService={createMemoryCommandService(() => "2026-07-25T08:10:00Z")}
        detail={detail}
        onCommandResult={onCommandResult}
        snapshotId="snapshot-current"
      />,
    );

    fireEvent.click(screen.getByRole("button", { name: "预览 查看日志" }));

    expect(await screen.findByRole("dialog", { name: "命令预览" })).toBeInTheDocument();
    expect(screen.getByText("打开摘要化日志证据")).toBeInTheDocument();
    expect(container).not.toHaveTextContent("execute_shell_command");
    expect(container).not.toHaveTextContent("FULL_COMMAND_SHOULD_NOT_LEAK");
    await waitFor(() => {
      expect(screen.getByRole("button", { name: "执行安全命令" })).toBeEnabled();
    });
    fireEvent.click(screen.getByRole("button", { name: "执行安全命令" }));
    await waitFor(() => {
      expect(onCommandResult).toHaveBeenCalledWith(expect.objectContaining({ status: "sent" }));
    });
  });
});
