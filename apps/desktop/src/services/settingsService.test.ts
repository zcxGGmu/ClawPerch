import { invoke } from "@tauri-apps/api/core";
import { beforeEach, describe, expect, it, vi } from "vitest";
import {
  createBrowserSettingsService,
  createIpcSettingsService,
  DEFAULT_APP_SETTINGS,
} from "./settingsService";

vi.mock("@tauri-apps/api/core", () => ({
  invoke: vi.fn(),
}));

const invokeMock = vi.mocked(invoke);

describe("settingsService", () => {
  beforeEach(() => {
    invokeMock.mockReset();
  });

  it("maps get_settings IPC envelopes into validated app settings", async () => {
    invokeMock.mockResolvedValue({
      ok: true,
      data: {
        refreshIntervalSeconds: 90,
        privacyMode: "strict",
        runtimeMode: "fixture",
        snapshotRetentionCount: 25,
        debugRetentionEnabled: false,
        diagnosticRetentionMaxAgeDays: 30,
      },
      requestId: "settings-load-1",
      completedAt: "2026-07-25T04:00:00Z",
    });

    const service = createIpcSettingsService();

    await expect(service.load()).resolves.toEqual({
      ok: true,
      settings: {
        refreshIntervalSeconds: 90,
        privacyMode: "strict",
        runtimeMode: "fixture",
        snapshotRetentionCount: 25,
        debugRetentionEnabled: false,
        diagnosticRetentionMaxAgeDays: 30,
      },
      requestId: "settings-load-1",
      completedAt: "2026-07-25T04:00:00Z",
    });
    expect(invokeMock).toHaveBeenCalledWith("get_settings");
  });

  it("rejects malformed settings returned from IPC before rendering", async () => {
    invokeMock.mockResolvedValue({
      ok: true,
      data: {
        ...DEFAULT_APP_SETTINGS,
        privacyMode: "debug",
      },
      requestId: "settings-load-2",
      completedAt: "2026-07-25T04:01:00Z",
    });

    const service = createIpcSettingsService();

    await expect(service.load()).resolves.toMatchObject({
      ok: false,
      error: {
        code: "ValidationFailed",
        message: "Settings IPC response validation failed",
        retryable: false,
      },
      requestId: "settings-load-2",
      completedAt: "2026-07-25T04:01:00Z",
    });
  });

  it("saves settings patches through save_settings IPC", async () => {
    invokeMock.mockResolvedValue({
      ok: true,
      data: {
        ...DEFAULT_APP_SETTINGS,
        refreshIntervalSeconds: 180,
      },
      requestId: "settings-save-1",
      completedAt: "2026-07-25T04:02:00Z",
    });

    const service = createIpcSettingsService();

    await expect(service.save({ refreshIntervalSeconds: 180 })).resolves.toMatchObject({
      ok: true,
      settings: {
        refreshIntervalSeconds: 180,
      },
      requestId: "settings-save-1",
    });
    expect(invokeMock).toHaveBeenCalledWith("save_settings", {
      patch: { refreshIntervalSeconds: 180 },
    });
  });

  it("saves diagnostic age retention through save_settings IPC", async () => {
    invokeMock.mockResolvedValue({
      ok: true,
      data: {
        ...DEFAULT_APP_SETTINGS,
        diagnosticRetentionMaxAgeDays: 14,
      },
      requestId: "settings-save-age-1",
      completedAt: "2026-07-26T06:00:00Z",
    });

    const service = createIpcSettingsService();

    await expect(service.save({ diagnosticRetentionMaxAgeDays: 14 })).resolves.toMatchObject({
      ok: true,
      settings: {
        diagnosticRetentionMaxAgeDays: 14,
      },
      requestId: "settings-save-age-1",
    });
    expect(invokeMock).toHaveBeenCalledWith("save_settings", {
      patch: { diagnosticRetentionMaxAgeDays: 14 },
    });
  });

  it("rejects invalid diagnostic age retention patches before IPC", async () => {
    const service = createIpcSettingsService(() => "2026-07-26T06:01:00Z");

    await expect(service.save({ diagnosticRetentionMaxAgeDays: 0 })).resolves.toMatchObject({
      ok: false,
      error: {
        code: "ValidationFailed",
        message: "诊断最大保留天数必须介于 1 到 365",
        retryable: false,
      },
      completedAt: "2026-07-26T06:01:00Z",
    });
    expect(invokeMock).not.toHaveBeenCalled();
  });

  it("resets settings to safe defaults through save_settings IPC", async () => {
    invokeMock.mockResolvedValue({
      ok: true,
      data: DEFAULT_APP_SETTINGS,
      requestId: "settings-reset-1",
      completedAt: "2026-07-25T04:03:00Z",
    });

    const service = createIpcSettingsService();

    await expect(service.resetToSafeDefaults()).resolves.toMatchObject({
      ok: true,
      settings: DEFAULT_APP_SETTINGS,
    });
    expect(invokeMock).toHaveBeenCalledWith("save_settings", {
      patch: DEFAULT_APP_SETTINGS,
    });
  });

  it("clears persisted Runtime Snapshot cache through storage IPC", async () => {
    invokeMock.mockResolvedValue({
      ok: true,
      data: {
        clearedSnapshots: 3,
      },
      requestId: "settings-clear-cache-1",
      completedAt: "2026-07-25T04:04:00Z",
    });

    const service = createIpcSettingsService();

    await expect(service.clearSnapshotCache()).resolves.toEqual({
      ok: true,
      clearedSnapshots: 3,
      requestId: "settings-clear-cache-1",
      completedAt: "2026-07-25T04:04:00Z",
    });
    expect(invokeMock).toHaveBeenCalledWith("clear_snapshot_cache");
  });

  it("persists browser fallback settings across service instances", async () => {
    const storage = createMemoryStorage();
    const firstService = createBrowserSettingsService(storage, () => "2026-07-25T05:00:00Z");

    await expect(
      firstService.save({
        refreshIntervalSeconds: 180,
        diagnosticRetentionMaxAgeDays: 14,
      }),
    ).resolves.toMatchObject({
      ok: true,
      settings: {
        refreshIntervalSeconds: 180,
        diagnosticRetentionMaxAgeDays: 14,
      },
    });

    const secondService = createBrowserSettingsService(storage, () => "2026-07-25T05:01:00Z");

    await expect(secondService.load()).resolves.toEqual({
      ok: true,
      settings: {
        ...DEFAULT_APP_SETTINGS,
        refreshIntervalSeconds: 180,
        diagnosticRetentionMaxAgeDays: 14,
      },
      completedAt: "2026-07-25T05:01:00Z",
    });
  });
});

function createMemoryStorage(): Storage {
  const values = new Map<string, string>();

  return {
    get length() {
      return values.size;
    },
    clear() {
      values.clear();
    },
    getItem(key: string) {
      return values.get(key) ?? null;
    },
    key(index: number) {
      return Array.from(values.keys())[index] ?? null;
    },
    removeItem(key: string) {
      values.delete(key);
    },
    setItem(key: string, value: string) {
      values.set(key, value);
    },
  };
}
