import type { RuntimeSnapshot } from "@clawperch/runtime-contract";
import { render, screen, within } from "@testing-library/react";
import { describe, expect, it } from "vitest";
import baseRuntimeSnapshot from "../../fixtures/runtime/base-runtime-snapshot.json";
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
});
