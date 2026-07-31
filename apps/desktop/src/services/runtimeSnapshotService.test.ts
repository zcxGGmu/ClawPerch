import { invoke } from "@tauri-apps/api/core";
import { beforeEach, describe, expect, it, vi } from "vitest";
import baseRuntimeSnapshot from "../fixtures/runtime/base-runtime-snapshot.json";
import {
  createFixtureRuntimeSnapshotService,
  createIpcRuntimeSnapshotService,
} from "./runtimeSnapshotService";

vi.mock("@tauri-apps/api/core", () => ({
  invoke: vi.fn(),
}));

const invokeMock = vi.mocked(invoke);

describe("runtimeSnapshotService", () => {
  beforeEach(() => {
    invokeMock.mockReset();
  });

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

  it("maps an ok IPC command envelope into a validated snapshot result", async () => {
    invokeMock.mockResolvedValue({
      ok: true,
      data: baseRuntimeSnapshot,
      requestId: "runtime-refresh-1",
      completedAt: "2026-07-25T01:00:00.000Z",
    });

    const service = createIpcRuntimeSnapshotService();

    await expect(service.refresh()).resolves.toMatchObject({
      ok: true,
      snapshot: {
        schemaVersion: "clawperch.agent-runtime-state.v2",
      },
      completedAt: "2026-07-25T01:00:00.000Z",
      requestId: "runtime-refresh-1",
    });
    expect(invokeMock).toHaveBeenCalledWith("refresh_runtime_snapshot");
  });

  it("requests the cached Runtime Snapshot through the IPC cache command", async () => {
    invokeMock.mockResolvedValue({
      ok: true,
      data: baseRuntimeSnapshot,
      requestId: "runtime-cache-1",
      completedAt: "2026-07-25T01:00:30.000Z",
    });

    const service = createIpcRuntimeSnapshotService();

    await expect(service.getCached()).resolves.toMatchObject({
      ok: true,
      requestId: "runtime-cache-1",
    });
    expect(invokeMock).toHaveBeenCalledWith("get_runtime_snapshot");
  });

  it("maps AdapterValidationFailed IPC envelopes into typed adapter errors", async () => {
    invokeMock.mockResolvedValue({
      ok: false,
      error: {
        code: "AdapterValidationFailed",
        message: "Runtime Snapshot validation failed",
        retryable: true,
      },
      requestId: "runtime-refresh-2",
      completedAt: "2026-07-25T01:01:00.000Z",
    });

    const service = createIpcRuntimeSnapshotService();

    await expect(service.refresh()).resolves.toEqual({
      ok: false,
      error: {
        code: "AdapterValidationFailed",
        message: "Runtime Snapshot validation failed",
        retryable: true,
      },
      completedAt: "2026-07-25T01:01:00.000Z",
      requestId: "runtime-refresh-2",
    });
  });

  it("keeps the degraded snapshot when IPC returns SourceDegraded", async () => {
    invokeMock.mockResolvedValue({
      ok: false,
      data: baseRuntimeSnapshot,
      error: {
        code: "SourceDegraded",
        message: "Logs source degraded",
        retryable: true,
      },
      requestId: "runtime-refresh-3",
      completedAt: "2026-07-25T01:02:00.000Z",
    });

    const service = createIpcRuntimeSnapshotService();

    await expect(service.refresh()).resolves.toMatchObject({
      ok: false,
      snapshot: {
        schemaVersion: "clawperch.agent-runtime-state.v2",
      },
      error: {
        code: "SourceDegraded",
        message: "Logs source degraded",
        retryable: true,
      },
      completedAt: "2026-07-25T01:02:00.000Z",
      requestId: "runtime-refresh-3",
    });
  });

  it("maps raw IPC exceptions into sanitized retryable Unknown errors", async () => {
    invokeMock.mockRejectedValue(new Error("raw adapter stderr with secret token"));

    const service = createIpcRuntimeSnapshotService({
      now: () => "2026-07-25T01:03:00.000Z",
    });

    await expect(service.refresh()).resolves.toEqual({
      ok: false,
      error: {
        code: "Unknown",
        message: "Runtime Snapshot IPC refresh failed",
        retryable: true,
      },
      completedAt: "2026-07-25T01:03:00.000Z",
    });
  });
});
