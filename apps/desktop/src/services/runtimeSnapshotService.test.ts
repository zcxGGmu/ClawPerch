import { describe, expect, it } from "vitest";
import baseRuntimeSnapshot from "../fixtures/runtime/base-runtime-snapshot.json";
import { createFixtureRuntimeSnapshotService } from "./runtimeSnapshotService";

describe("runtimeSnapshotService", () => {
  it("loads the copied fixture snapshot through the shared contract validator", async () => {
    const service = createFixtureRuntimeSnapshotService({
      now: () => "2026-07-24T00:00:00.000Z",
    });

    await expect(service.refresh()).resolves.toMatchObject({
      ok: true,
      snapshot: {
        schemaVersion: "clawperch.agent-runtime-state.v2",
        privacyMode: {
          visibleEvidence: "summaries-only",
        },
      },
      completedAt: "2026-07-24T00:00:00.000Z",
    });
  });

  it("returns a typed validation error for an invalid fixture", async () => {
    const invalidFixture = structuredClone(baseRuntimeSnapshot);

    delete (invalidFixture as Record<string, unknown>).privacyMode;

    const service = createFixtureRuntimeSnapshotService({
      fixture: invalidFixture,
      now: () => "2026-07-24T00:00:00.000Z",
    });

    await expect(service.refresh()).resolves.toEqual({
      ok: false,
      error: {
        code: "AdapterValidationFailed",
        message: "Runtime Snapshot fixture validation failed",
        retryable: false,
      },
      completedAt: "2026-07-24T00:00:00.000Z",
    });
  });
});
