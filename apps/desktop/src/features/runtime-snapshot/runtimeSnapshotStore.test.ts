import type { RuntimeSnapshot } from "@clawperch/runtime-contract";
import { describe, expect, it } from "vitest";
import baseRuntimeSnapshot from "../../fixtures/runtime/base-runtime-snapshot.json";
import type { RuntimeSnapshotService } from "../../services/runtimeSnapshotService";
import { RuntimeSnapshotStore } from "./runtimeSnapshotStore";

const runtimeSnapshot = baseRuntimeSnapshot as RuntimeSnapshot;

function createService(
  results: Awaited<ReturnType<RuntimeSnapshotService["refresh"]>>[],
): RuntimeSnapshotService {
  const queue = [...results];

  return {
    async refresh() {
      const result = queue.shift();

      if (!result) {
        throw new Error("test service queue exhausted");
      }

      return result;
    },
    async getCached() {
      return (
        queue[0] ?? {
          ok: true,
          snapshot: runtimeSnapshot,
          completedAt: "2026-07-24T00:00:00.000Z",
        }
      );
    },
  };
}

describe("RuntimeSnapshotStore", () => {
  it("transitions from idle to loading to ready when the fixture snapshot loads", async () => {
    const store = new RuntimeSnapshotStore({
      service: createService([
        { ok: true, snapshot: runtimeSnapshot, completedAt: "2026-07-24T00:00:01.000Z" },
      ]),
      now: () => "2026-07-24T00:00:00.000Z",
    });

    expect(store.getState().status).toBe("idle");

    const refresh = store.refresh();

    expect(store.getState().status).toBe("loading");

    await refresh;

    expect(store.getState()).toMatchObject({
      status: "ready",
      snapshot: runtimeSnapshot,
      lastRefreshStartedAt: "2026-07-24T00:00:00.000Z",
      lastRefreshCompletedAt: "2026-07-24T00:00:01.000Z",
    });
  });

  it("keeps the previous valid snapshot when a later refresh fails", async () => {
    const store = new RuntimeSnapshotStore({
      service: createService([
        { ok: true, snapshot: runtimeSnapshot, completedAt: "2026-07-24T00:00:01.000Z" },
        {
          ok: false,
          error: {
            code: "AdapterValidationFailed",
            message: "Runtime Snapshot validation failed",
            retryable: true,
          },
          completedAt: "2026-07-24T00:00:02.000Z",
        },
      ]),
      now: () => "2026-07-24T00:00:00.000Z",
    });

    await store.refresh();
    await store.refresh();

    expect(store.getState()).toMatchObject({
      status: "error",
      snapshot: runtimeSnapshot,
      adapterError: {
        code: "AdapterValidationFailed",
        message: "Runtime Snapshot validation failed",
        retryable: true,
      },
      lastRefreshCompletedAt: "2026-07-24T00:00:02.000Z",
    });
  });

  it("marks the state stale while accepting a degraded valid snapshot", async () => {
    const store = new RuntimeSnapshotStore({
      service: createService([
        {
          ok: false,
          snapshot: runtimeSnapshot,
          error: {
            code: "SourceDegraded",
            message: "Logs source degraded",
            retryable: true,
          },
          completedAt: "2026-07-24T00:00:03.000Z",
        },
      ]),
      now: () => "2026-07-24T00:00:00.000Z",
    });

    await store.refresh();

    expect(store.getState()).toMatchObject({
      status: "stale",
      snapshot: runtimeSnapshot,
      adapterError: {
        code: "SourceDegraded",
        message: "Logs source degraded",
        retryable: true,
      },
      lastRefreshCompletedAt: "2026-07-24T00:00:03.000Z",
    });
  });

  it("keeps selectedAgentId when the active filter hides the selected Agent", async () => {
    const store = new RuntimeSnapshotStore({
      service: createService([
        { ok: true, snapshot: runtimeSnapshot, completedAt: "2026-07-24T00:00:01.000Z" },
      ]),
    });

    await store.refresh();
    store.selectAgent("router");
    store.setFilter({ statuses: ["running"] });

    expect(store.getState().selectedAgentId).toBe("router");
    expect(store.getState().filter.statuses).toEqual(["running"]);
  });

  it("does not expand any Agent row after the first ready snapshot", async () => {
    const store = new RuntimeSnapshotStore({
      service: createService([
        { ok: true, snapshot: runtimeSnapshot, completedAt: "2026-07-24T00:00:01.000Z" },
      ]),
    });

    await store.refresh();

    expect(store.getState().expandedAgentId).toBeUndefined();
  });
});
