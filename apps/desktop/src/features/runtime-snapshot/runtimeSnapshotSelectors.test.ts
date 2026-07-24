import type { RuntimeSnapshot } from "@clawperch/runtime-contract";
import { describe, expect, it } from "vitest";
import baseRuntimeSnapshot from "../../fixtures/runtime/base-runtime-snapshot.json";
import type { RuntimeSnapshotState } from "./runtimeSnapshotStore";
import {
  selectAgentDetail,
  selectAvailableCommands,
  selectFilteredDetailState,
  selectGovernanceSummary,
  selectRuntimeHealth,
  selectVisibleAgentRows,
  selectVisibleAgents,
} from "./runtimeSnapshotSelectors";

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

describe("Runtime Snapshot selectors", () => {
  it("sorts visible Agents by operational risk and then name", () => {
    const visibleAgents = selectVisibleAgents(readyState());

    expect(visibleAgents.map((agent) => agent.id)).toEqual([
      "scout",
      "router",
      "ops-1",
      "codex-1",
      "critic",
      "writer",
      "planner",
      "idle-1",
    ]);
  });

  it("filters by status and search query without mutating the snapshot", () => {
    const state = readyState({
      filter: { statuses: ["running"] },
      searchQuery: "pytest",
    });

    expect(selectVisibleAgents(state).map((agent) => agent.id)).toEqual(["codex-1"]);
    expect(runtimeSnapshot.agents).toHaveLength(8);
  });

  it("keeps selected Agent detail available and warns when filters hide it", () => {
    const state = readyState({
      selectedAgentId: "router",
      filter: { statuses: ["running"] },
    });

    expect(selectFilteredDetailState(state)).toMatchObject({
      selectedAgentId: "router",
      isHiddenByFilter: true,
    });
    expect(selectAgentDetail(state)).toMatchObject({
      agent: { id: "router" },
      currentTask: { id: "task-router-recover" },
      isHiddenByFilter: true,
    });
  });

  it("returns available commands from the selected Agent allowlist", () => {
    const commands = selectAvailableCommands(readyState({ selectedAgentId: "router" }));

    expect(commands.map((command) => command.id)).toEqual([
      "retry-command",
      "open-logs",
      "rollback-command",
    ]);
    expect(commands.map((command) => command.riskLevel)).toEqual(["guarded", "safe", "guarded"]);
  });

  it("derives visible Agent row details in one selector pass", () => {
    const rows = selectVisibleAgentRows(readyState());

    expect(rows.map((row) => row.agent.id)).toEqual([
      "scout",
      "router",
      "ops-1",
      "codex-1",
      "critic",
      "writer",
      "planner",
      "idle-1",
    ]);
    expect(rows[1]).toMatchObject({
      agent: { id: "router" },
      currentTask: { id: "task-router-recover" },
      lastEvent: { id: "evt-command-failed" },
      statusDefinition: { label: "失败" },
      commands: [{ id: "retry-command" }, { id: "open-logs" }, { id: "rollback-command" }],
    });
  });

  it("summarizes runtime health from source health and heartbeat flags", () => {
    expect(selectRuntimeHealth(readyState())).toMatchObject({
      mode: "fixture",
      privacyEvidence: "summaries-only",
      sourceCounts: {
        healthy: 2,
        warn: 1,
        degraded: 1,
        offline: 0,
        unknown: 0,
      },
      staleAgentCount: 2,
      offlineAgentCount: 1,
    });
  });

  it("summarizes governance signals by state and preserves titles", () => {
    expect(selectGovernanceSummary(readyState())).toEqual({
      countsByState: {
        warn: 2,
        risk: 2,
      },
      titles: ["审批未处理", "运行时离线", "成本风险", "日志证据缺失"],
    });
  });
});
