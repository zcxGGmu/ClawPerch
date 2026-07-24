import type { RuntimeSnapshot } from "@clawperch/runtime-contract";
import { fireEvent, render, screen } from "@testing-library/react";
import { describe, expect, it, vi } from "vitest";
import baseRuntimeSnapshot from "../../fixtures/runtime/base-runtime-snapshot.json";
import type { RuntimeSnapshotState } from "../runtime-snapshot/runtimeSnapshotStore";
import { AgentFleetView } from "./AgentFleetView";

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

describe("AgentFleetView keyboard navigation", () => {
  it("moves visible Agent selection with arrow keys and toggles the selected row with Enter", () => {
    const onSelectAgent = vi.fn();
    const onToggleExpanded = vi.fn();

    render(
      <AgentFleetView
        state={readyState({ selectedAgentId: "router" })}
        onSearchQueryChange={vi.fn()}
        onSelectAgent={onSelectAgent}
        onStatusFilterChange={vi.fn()}
        onToggleExpanded={onToggleExpanded}
      />,
    );

    const rowList = screen.getByRole("listbox", { name: "Agent 行列表" });

    fireEvent.keyDown(rowList, { key: "ArrowDown" });
    expect(onSelectAgent).toHaveBeenLastCalledWith("ops-1");

    fireEvent.keyDown(rowList, { key: "ArrowUp" });
    expect(onSelectAgent).toHaveBeenLastCalledWith("scout");

    fireEvent.keyDown(rowList, { key: "Enter" });
    expect(onToggleExpanded).toHaveBeenCalledWith("router");
  });
});
