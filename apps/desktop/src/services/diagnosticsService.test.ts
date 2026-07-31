import { invoke } from "@tauri-apps/api/core";
import { beforeEach, describe, expect, it, vi } from "vitest";
import {
  createFixtureDiagnosticsService,
  createIpcDiagnosticsService,
} from "./diagnosticsService";

vi.mock("@tauri-apps/api/core", () => ({
  invoke: vi.fn(),
}));

const invokeMock = vi.mocked(invoke);

describe("diagnosticsService", () => {
  beforeEach(() => {
    invokeMock.mockReset();
  });

  it("loads diagnostic retention status through the IPC boundary", async () => {
    invokeMock.mockResolvedValue({
      ok: true,
      data: {
        debugRetentionEnabled: false,
        snapshotRetentionCount: 25,
        diagnosticRetentionMaxAgeDays: 30,
        retainedSnapshots: 2,
        retainedAdapterRuns: 3,
        adapterRunRetentionCount: 25,
        rawPayloadRetention: "blocked",
        oldestRetainedSnapshotAt: "2026-07-20T00:00:00Z",
        oldestRetainedAdapterRunAt: "2026-07-20T00:00:01Z",
      },
      requestId: "diagnostic-retention-1",
      completedAt: "2026-07-26T04:00:00Z",
    });

    const service = createIpcDiagnosticsService();

    await expect(service.loadRetentionStatus()).resolves.toEqual({
      ok: true,
      status: {
        debugRetentionEnabled: false,
        snapshotRetentionCount: 25,
        diagnosticRetentionMaxAgeDays: 30,
        retainedSnapshots: 2,
        retainedAdapterRuns: 3,
        adapterRunRetentionCount: 25,
        rawPayloadRetention: "blocked",
        oldestRetainedSnapshotAt: "2026-07-20T00:00:00Z",
        oldestRetainedAdapterRunAt: "2026-07-20T00:00:01Z",
      },
      requestId: "diagnostic-retention-1",
      completedAt: "2026-07-26T04:00:00Z",
    });
    expect(invokeMock).toHaveBeenCalledWith("get_diagnostic_retention_status");
  });

  it("rejects malformed diagnostic status before Settings renders it", async () => {
    invokeMock.mockResolvedValue({
      ok: true,
      data: {
        debugRetentionEnabled: true,
        snapshotRetentionCount: 25,
        diagnosticRetentionMaxAgeDays: 30,
        retainedSnapshots: 2,
        retainedAdapterRuns: 3,
        adapterRunRetentionCount: 25,
        rawPayloadRetention: "raw-payloads-enabled",
      },
      requestId: "diagnostic-retention-2",
      completedAt: "2026-07-26T04:01:00Z",
    });

    const service = createIpcDiagnosticsService();

    await expect(service.loadRetentionStatus()).resolves.toMatchObject({
      ok: false,
      error: {
        message: "Diagnostic retention IPC response validation failed",
        retryable: false,
      },
      requestId: "diagnostic-retention-2",
    });
  });

  it("rejects malformed diagnostic age retention status before Settings renders it", async () => {
    invokeMock.mockResolvedValue({
      ok: true,
      data: {
        debugRetentionEnabled: false,
        snapshotRetentionCount: 25,
        diagnosticRetentionMaxAgeDays: 0,
        retainedSnapshots: 2,
        retainedAdapterRuns: 3,
        adapterRunRetentionCount: 25,
        rawPayloadRetention: "blocked",
      },
      requestId: "diagnostic-retention-age-1",
      completedAt: "2026-07-26T04:01:30Z",
    });

    const service = createIpcDiagnosticsService();

    await expect(service.loadRetentionStatus()).resolves.toMatchObject({
      ok: false,
      error: {
        message: "Diagnostic retention IPC response validation failed",
        retryable: false,
      },
      requestId: "diagnostic-retention-age-1",
    });
  });

  it("provides deterministic fixture diagnostic status outside Tauri", async () => {
    const service = createFixtureDiagnosticsService({
      now: () => "2026-07-26T04:02:00Z",
    });

    await expect(service.loadRetentionStatus()).resolves.toEqual({
      ok: true,
      status: {
        debugRetentionEnabled: false,
        snapshotRetentionCount: 25,
        diagnosticRetentionMaxAgeDays: 30,
        retainedSnapshots: 1,
        retainedAdapterRuns: 1,
        adapterRunRetentionCount: 25,
        rawPayloadRetention: "blocked",
      },
      completedAt: "2026-07-26T04:02:00Z",
    });
  });
});
