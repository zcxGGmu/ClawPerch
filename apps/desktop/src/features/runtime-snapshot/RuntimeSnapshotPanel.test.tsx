import type { RuntimeSnapshot } from "@clawperch/runtime-contract";
import { render, screen } from "@testing-library/react";
import { describe, expect, it, vi } from "vitest";
import baseRuntimeSnapshot from "../../fixtures/runtime/base-runtime-snapshot.json";
import type { RuntimeSnapshotState } from "./runtimeSnapshotStore";
import { RuntimeSnapshotSurface } from "./RuntimeSnapshotPanel";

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

const handlers = {
  onCommandResult: vi.fn(),
  onSearchQueryChange: vi.fn(),
  onSelectAgent: vi.fn(),
  onStatusFilterChange: vi.fn(),
  onToggleExpanded: vi.fn(),
};

describe("RuntimeSnapshotSurface", () => {
  it("keeps rendering the last valid snapshot with a stale warning when refresh degrades", () => {
    render(
      <RuntimeSnapshotSurface
        state={readyState({
          status: "stale",
          adapterError: {
            code: "SourceDegraded",
            message: "Fixture source degraded",
            retryable: true,
          },
          lastRefreshCompletedAt: "2026-07-24T10:00:00.000Z",
        })}
        {...handlers}
      />,
    );

    const status = screen.getByRole("status", { name: "快照状态" });

    expect(status).toHaveTextContent("正在显示上次有效 Runtime Snapshot");
    expect(status).toHaveTextContent("Fixture source degraded");
    expect(status).toHaveTextContent("2026-07-24T10:00:00.000Z");
    expect(screen.getByRole("region", { name: "Agent Fleet" })).toBeInTheDocument();
  });
});
