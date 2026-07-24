import type { RuntimeSnapshot } from "@clawperch/runtime-contract";
import { render, screen } from "@testing-library/react";
import { describe, expect, it, vi } from "vitest";
import baseRuntimeSnapshot from "../../fixtures/runtime/base-runtime-snapshot.json";
import type { RuntimeSnapshotState } from "../runtime-snapshot/runtimeSnapshotStore";
import { selectAgentDetail } from "../runtime-snapshot/runtimeSnapshotSelectors";
import { AgentRow } from "./AgentRow";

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

function selectedRouterDetail() {
  const detail = selectAgentDetail(readyState({ selectedAgentId: "router" }));

  if (!detail) {
    throw new Error("router fixture detail is required for AgentRow tests");
  }

  return detail;
}

describe("AgentRow", () => {
  it("renders a compact collapsed row without expanded context details", () => {
    const detail = selectedRouterDetail();

    render(
      <AgentRow
        agent={detail.agent}
        commands={detail.commands}
        currentTask={detail.currentTask}
        isExpanded={false}
        isSelected={false}
        lastEvent={detail.lastEvent}
        onSelect={vi.fn()}
        onToggleExpanded={vi.fn()}
        statusDefinition={detail.statusDefinition}
      />,
    );

    expect(
      screen.getByRole("button", {
        name: "选择 ROUTER，状态 失败，任务 恢复 ROUTER 连接器，心跳 39 秒前",
      }),
    ).toBeInTheDocument();
    expect(screen.getByText("ROUTER")).toBeInTheDocument();
    expect(screen.getByText("失败")).toBeInTheDocument();
    expect(screen.getByText("恢复 ROUTER 连接器")).toBeInTheDocument();
    expect(screen.getByText("39 秒前")).toBeInTheDocument();
    expect(screen.getByRole("button", { name: "展开 ROUTER 运行上下文" })).toBeInTheDocument();

    expect(screen.queryByText("命令发送失败，ROUTER 保持 failed 状态。")).not.toBeInTheDocument();
    expect(screen.queryByText("63,000 tokens")).not.toBeInTheDocument();
    expect(screen.queryByText("9 次工具调用")).not.toBeInTheDocument();
    expect(screen.queryByText("队列 gateway")).not.toBeInTheDocument();
  });

  it("renders expanded runtime context below the selected row", () => {
    const detail = selectedRouterDetail();

    render(
      <AgentRow
        agent={detail.agent}
        commands={detail.commands}
        currentTask={detail.currentTask}
        isExpanded
        isSelected
        lastEvent={detail.lastEvent}
        onSelect={vi.fn()}
        onToggleExpanded={vi.fn()}
        statusDefinition={detail.statusDefinition}
      />,
    );

    expect(screen.getByText("命令发送失败，ROUTER 保持 failed 状态。")).toBeInTheDocument();
    expect(screen.getByText("63,000 tokens · $1.41")).toBeInTheDocument();
    expect(
      screen.getByText("9 次工具调用 · 成功 6 / 失败 3 · 运行 24 分钟"),
    ).toBeInTheDocument();
    expect(screen.getByText("队列 gateway")).toBeInTheDocument();
    expect(screen.getByText("重试命令")).toBeInTheDocument();
    expect(screen.getByText("查看日志")).toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "重试命令" })).not.toBeInTheDocument();
  });
});
