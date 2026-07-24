import type { RuntimeSnapshot } from "@clawperch/runtime-contract";
import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";
import baseRuntimeSnapshot from "../../fixtures/runtime/base-runtime-snapshot.json";
import type { RuntimeSnapshotState } from "../runtime-snapshot/runtimeSnapshotStore";
import {
  selectAgentDetail,
  selectGovernanceSummary,
  selectRuntimeHealth,
} from "../runtime-snapshot/runtimeSnapshotSelectors";
import { AgentDetailDrawer } from "./AgentDetailDrawer";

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

describe("AgentDetailDrawer", () => {
  it("preserves selected Agent detail and warns when filters hide the row", () => {
    const state = readyState({
      selectedAgentId: "router",
      filter: { statuses: ["running"] },
    });
    const detail = selectAgentDetail(state);

    if (!detail) {
      throw new Error("router detail should stay available while hidden by filters");
    }

    render(
      <AgentDetailDrawer
        detail={detail}
        governanceSummary={selectGovernanceSummary(state)}
        runtimeHealth={selectRuntimeHealth(state)}
      />,
    );

    expect(screen.getByRole("complementary", { name: "Agent 详情" })).toBeInTheDocument();
    expect(screen.getByRole("heading", { name: "ROUTER" })).toBeInTheDocument();
    expect(screen.getByText("当前筛选隐藏了此 Agent，详情仍保留。")).toBeInTheDocument();
    expect(screen.getByText("恢复 ROUTER 连接器")).toBeInTheDocument();
    expect(screen.getByText("Gateway 502，命令发送失败")).toBeInTheDocument();
    expect(screen.getAllByText("Gateway 返回 502 摘要。")).toHaveLength(2);
    expect(screen.getByText("日志证据缺失")).toBeInTheDocument();
  });
});
