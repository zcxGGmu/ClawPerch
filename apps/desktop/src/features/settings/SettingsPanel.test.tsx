import { cleanup, fireEvent, render, screen, waitFor } from "@testing-library/react";
import { afterEach, describe, expect, it, vi } from "vitest";
import {
  DEFAULT_APP_SETTINGS,
  type AppSettings,
  type SettingsService,
} from "../../services/settingsService";
import { SettingsPanel } from "./SettingsPanel";

function createSettingsService(initialSettings: AppSettings): SettingsService {
  let currentSettings = initialSettings;

  return {
    load: vi.fn(async () => ({
      ok: true as const,
      settings: currentSettings,
      completedAt: "2026-07-25T05:00:00Z",
    })),
    save: vi.fn(async (patch) => {
      currentSettings = {
        ...currentSettings,
        ...patch,
      };
      return {
        ok: true as const,
        settings: currentSettings,
        completedAt: "2026-07-25T05:01:00Z",
      };
    }),
    resetToSafeDefaults: vi.fn(async () => {
      currentSettings = DEFAULT_APP_SETTINGS;
      return {
        ok: true as const,
        settings: currentSettings,
        completedAt: "2026-07-25T05:02:00Z",
      };
    }),
    clearSnapshotCache: vi.fn(async () => ({
      ok: true as const,
      clearedSnapshots: 2,
      completedAt: "2026-07-25T05:03:00Z",
    })),
  };
}

describe("SettingsPanel", () => {
  afterEach(() => {
    cleanup();
  });

  it("loads and displays the persisted runtime mode and strict privacy setting", async () => {
    render(<SettingsPanel service={createSettingsService(DEFAULT_APP_SETTINGS)} />);

    expect(await screen.findByText("fixture")).toBeInTheDocument();
    expect(screen.getByText("strict")).toBeInTheDocument();
    expect(screen.getByRole("spinbutton", { name: "刷新间隔（秒）" })).toHaveValue(60);
    expect(screen.queryByText("设置面板占位")).not.toBeInTheDocument();
  });

  it("persists refresh interval changes through the settings service", async () => {
    const service = createSettingsService(DEFAULT_APP_SETTINGS);
    render(<SettingsPanel service={service} />);

    const input = await screen.findByRole("spinbutton", { name: "刷新间隔（秒）" });
    fireEvent.change(input, { target: { value: "180" } });
    fireEvent.click(screen.getByRole("button", { name: "保存设置" }));

    await waitFor(() => {
      expect(service.save).toHaveBeenCalledWith({ refreshIntervalSeconds: 180 });
    });
    expect(await screen.findByText("设置已保存")).toBeInTheDocument();
  });

  it("restores safe defaults without weakening fixture mode or strict privacy", async () => {
    const service = createSettingsService({
      ...DEFAULT_APP_SETTINGS,
      runtimeMode: "local-readonly",
      refreshIntervalSeconds: 240,
    });
    render(<SettingsPanel service={service} />);

    fireEvent.click(await screen.findByRole("button", { name: "恢复安全默认" }));

    await waitFor(() => {
      expect(service.resetToSafeDefaults).toHaveBeenCalled();
    });
    expect(await screen.findByText("fixture")).toBeInTheDocument();
    expect(screen.getByText("strict")).toBeInTheDocument();
  });

  it("clears persisted Runtime Snapshot cache from the settings panel", async () => {
    const service = createSettingsService(DEFAULT_APP_SETTINGS);
    render(<SettingsPanel service={service} />);

    fireEvent.click(await screen.findByRole("button", { name: "清理快照缓存" }));

    await waitFor(() => {
      expect(service.clearSnapshotCache).toHaveBeenCalled();
    });
    expect(await screen.findByText("已清理 2 个快照")).toBeInTheDocument();
  });
});
