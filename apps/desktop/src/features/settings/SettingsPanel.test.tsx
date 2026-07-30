import { cleanup, fireEvent, render, screen, waitFor } from "@testing-library/react";
import { afterEach, describe, expect, it, vi } from "vitest";
import {
  DEFAULT_APP_SETTINGS,
  type AppSettings,
  type SettingsService,
} from "../../services/settingsService";
import {
  DEFAULT_SOURCE_CONFIG,
  type SourceConfigService,
} from "../../services/sourceConfigService";
import type { DiagnosticsService } from "../../services/diagnosticsService";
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

function createSourceConfigTestService(
  initialConfig = DEFAULT_SOURCE_CONFIG,
): SourceConfigService {
  let currentConfig = initialConfig;

  return {
    load: vi.fn(async () => ({
      ok: true as const,
      config: currentConfig,
      completedAt: "2026-07-25T06:00:00Z",
    })),
    save: vi.fn(async (config) => {
      currentConfig = config;
      return {
        ok: true as const,
        config: currentConfig,
        completedAt: "2026-07-25T06:01:00Z",
      };
    }),
    resetToDisabledDefaults: vi.fn(async () => {
      currentConfig = DEFAULT_SOURCE_CONFIG;
      return {
        ok: true as const,
        config: currentConfig,
        completedAt: "2026-07-25T06:02:00Z",
      };
    }),
    previewPath: vi.fn(async (rawPath) => ({
      ok: true as const,
      canonicalPath: rawPath.trim(),
      allowed: rawPath.trim().length > 0,
      completedAt: "2026-07-25T06:03:00Z",
    })),
  };
}

function createDiagnosticsTestService(): DiagnosticsService {
  return {
    loadRetentionStatus: vi.fn(async () => ({
      ok: true as const,
      status: {
        debugRetentionEnabled: false,
        snapshotRetentionCount: 25,
        diagnosticRetentionMaxAgeDays: 30,
        retainedSnapshots: 2,
        retainedAdapterRuns: 3,
        adapterRunRetentionCount: 25,
        rawPayloadRetention: "blocked" as const,
        oldestRetainedSnapshotAt: "2026-07-20T00:00:00Z",
        oldestRetainedAdapterRunAt: "2026-07-20T00:00:01Z",
      },
      completedAt: "2026-07-26T04:03:00Z",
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
      expect(service.save).toHaveBeenCalledWith({
        refreshIntervalSeconds: 180,
        diagnosticRetentionMaxAgeDays: 30,
      });
    });
    expect(await screen.findByRole("status", { name: "设置状态" })).toHaveTextContent("设置已保存");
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

  it("shows disabled provider state and does not read real sources by default", async () => {
    render(
      <SettingsPanel
        service={createSettingsService(DEFAULT_APP_SETTINGS)}
        sourceConfigService={createSourceConfigTestService()}
      />,
    );

    expect(await screen.findByText("OpenClaw 未启用")).toBeInTheDocument();
    expect(screen.getByText("Codex 未启用")).toBeInTheDocument();
    expect(screen.getByText("Local Scanner 未启用")).toBeInTheDocument();
    expect(screen.getByText("Logs 未启用")).toBeInTheDocument();
  });

  it("blocks enabling OpenClaw until a canonical path is previewed", async () => {
    const sourceConfigService = createSourceConfigTestService();
    render(
      <SettingsPanel
        service={createSettingsService(DEFAULT_APP_SETTINGS)}
        sourceConfigService={sourceConfigService}
      />,
    );

    fireEvent.click(await screen.findByRole("checkbox", { name: "启用 OpenClaw" }));
    fireEvent.click(screen.getByRole("button", { name: "保存来源配置" }));

    expect(await screen.findByText("启用 OpenClaw 前需要先添加并预览路径")).toBeInTheDocument();
    expect(sourceConfigService.save).not.toHaveBeenCalled();
  });

  it("persists Local Scanner scan budgets through the source config service", async () => {
    const sourceConfigService = createSourceConfigTestService();
    render(
      <SettingsPanel
        service={createSettingsService(DEFAULT_APP_SETTINGS)}
        sourceConfigService={sourceConfigService}
      />,
    );

    fireEvent.change(await screen.findByRole("spinbutton", { name: "Local Scanner 最大深度" }), {
      target: { value: "6" },
    });
    fireEvent.change(screen.getByRole("spinbutton", { name: "Local Scanner 最大文件数" }), {
      target: { value: "1200" },
    });
    fireEvent.click(screen.getByRole("button", { name: "保存来源配置" }));

    await waitFor(() => {
      expect(sourceConfigService.save).toHaveBeenCalledWith(
        expect.objectContaining({
          providers: expect.objectContaining({
            localScanner: expect.objectContaining({
              maxDepth: 6,
              maxFiles: 1200,
            }),
          }),
        }),
      );
    });
  });

  it("keeps fixture-safe reset visible after source config edits", async () => {
    const sourceConfigService = createSourceConfigTestService();
    render(
      <SettingsPanel
        service={createSettingsService(DEFAULT_APP_SETTINGS)}
        sourceConfigService={sourceConfigService}
      />,
    );

    fireEvent.click(await screen.findByRole("button", { name: "恢复来源安全默认" }));

    expect(await screen.findByText("所有真实来源已关闭")).toBeInTheDocument();
    expect(screen.getByText("fixture")).toBeInTheDocument();
  });

  it("shows bounded diagnostic retention without raw payload access", async () => {
    render(
      <SettingsPanel
        service={createSettingsService(DEFAULT_APP_SETTINGS)}
        diagnosticsService={createDiagnosticsTestService()}
      />,
    );

    expect(await screen.findByText("诊断保留")).toBeInTheDocument();
    expect(screen.getByText("运行摘要 3 / 25")).toBeInTheDocument();
    expect(screen.getByText("快照 2 / 25")).toBeInTheDocument();
    expect(screen.getByText("时间保留 30 天")).toBeInTheDocument();
    expect(screen.getByText("最旧快照 2026-07-20T00:00:00Z")).toBeInTheDocument();
    expect(screen.getByText("最旧运行摘要 2026-07-20T00:00:01Z")).toBeInTheDocument();
    expect(screen.getByText("原始 payload 阻止")).toBeInTheDocument();
    expect(screen.getByText("仅保留 sanitized summaries")).toBeInTheDocument();
    const rawWorkspacePath = "/Users" + "/zq/private/raw-workspace";
    expect(screen.queryByText(rawWorkspacePath)).not.toBeInTheDocument();
  });

  it("persists diagnostic max age through the settings panel", async () => {
    const service = createSettingsService(DEFAULT_APP_SETTINGS);
    render(<SettingsPanel service={service} diagnosticsService={createDiagnosticsTestService()} />);

    fireEvent.change(await screen.findByRole("spinbutton", { name: "诊断最大保留天数" }), {
      target: { value: "14" },
    });
    fireEvent.click(screen.getByRole("button", { name: "保存设置" }));

    await waitFor(() => {
      expect(service.save).toHaveBeenCalledWith({
        refreshIntervalSeconds: 60,
        diagnosticRetentionMaxAgeDays: 14,
      });
    });
  });

  it("shows release readiness metadata without runtime gate actions", async () => {
    render(
      <SettingsPanel
        service={createSettingsService(DEFAULT_APP_SETTINGS)}
        diagnosticsService={createDiagnosticsTestService()}
        sourceConfigService={createSourceConfigTestService()}
      />,
    );

    expect(await screen.findByText("发布就绪")).toBeInTheDocument();
    expect(screen.getByText("安全门禁 9 项")).toBeInTheDocument();
    expect(screen.getByText("最新门禁 Phase 16")).toBeInTheDocument();
    expect(screen.getAllByText("pnpm verify:phase16-safety-index-gate").length).toBeGreaterThan(0);
    expect(screen.getByText("Phase 8 / Read-only real-source")).toBeInTheDocument();
    expect(screen.getByText("logs ingestion 阻止")).toBeInTheDocument();
    expect(screen.getByText("raw command output 未保留")).toBeInTheDocument();
    expect(screen.getByText("静态同步版本 clawperch.release-readiness.generated.v1")).toBeInTheDocument();
    expect(screen.getByText("发布历史")).toBeInTheDocument();
    expect(screen.getByText("发布历史 11 项")).toBeInTheDocument();
    expect(screen.getByText("Phase 18 / Release readiness metadata sync")).toBeInTheDocument();
    expect(screen.getByText("Phase 8 / Read-only real-source release gate")).toBeInTheDocument();
    expect(screen.getByText("222c145 feat: 同步 Phase 18 发布就绪元数据")).toBeInTheDocument();
    expect(screen.getByText("发布核对清单")).toBeInTheDocument();
    expect(screen.getByText("发布核对 5 项")).toBeInTheDocument();
    expect(screen.getByText("确认当前安全门禁链仍然同步")).toBeInTheDocument();
    expect(screen.getByText("确认状态交接和启动提示保持最新")).toBeInTheDocument();
    expect(screen.getByText("发布边界矩阵")).toBeInTheDocument();
    expect(screen.getByText("边界矩阵 6 项")).toBeInTheDocument();
    expect(screen.getByText("Fixture mode deterministic")).toBeInTheDocument();
    expect(screen.getByText("Command Broker dangerous commands blocked")).toBeInTheDocument();
    expect(screen.getByText("发布交接包")).toBeInTheDocument();
    expect(screen.getByText("交接包 7 项")).toBeInTheDocument();
    expect(screen.getByText("Release notes")).toBeInTheDocument();
    expect(screen.getByText("Next startup prompt")).toBeInTheDocument();
    expect(screen.getByText("发布风险登记")).toBeInTheDocument();
    expect(screen.getByText("风险登记 6 项")).toBeInTheDocument();
    expect(screen.getByText("Fixture mode remains release default")).toBeInTheDocument();
    expect(screen.getByText("Export/archive behavior remains blocked")).toBeInTheDocument();
    expect(screen.getByText("发布决策摘要")).toBeInTheDocument();
    expect(screen.getByText("决策摘要 5 项")).toBeInTheDocument();
    expect(screen.getByText("Safety gate chain remains green")).toBeInTheDocument();
    expect(screen.getByText("Manual QA remains bounded")).toBeInTheDocument();
    expect(screen.getByText("发布操作手册")).toBeInTheDocument();
    expect(screen.getByText("操作手册 6 项")).toBeInTheDocument();
    expect(screen.getByText("Confirm startup state")).toBeInTheDocument();
    expect(screen.getByText("Confirm sensitive boundary")).toBeInTheDocument();
    expect(screen.getByText("发布排障索引")).toBeInTheDocument();
    expect(screen.getByText("排障索引 6 项")).toBeInTheDocument();
    expect(screen.getByText("Gate chain failure")).toBeInTheDocument();
    expect(screen.getByText("Operator sequence gap")).toBeInTheDocument();
    expect(screen.getByText("发布术语表")).toBeInTheDocument();
    expect(screen.getByText("术语表 7 项")).toBeInTheDocument();
    expect(screen.getByText("Fixture mode")).toBeInTheDocument();
    expect(screen.getByText("Raw payload redaction")).toBeInTheDocument();
    expect(screen.getByText("发布证据目录")).toBeInTheDocument();
    expect(screen.getByText("证据目录 6 项")).toBeInTheDocument();
    expect(screen.getByText("Gate chain evidence")).toBeInTheDocument();
    expect(screen.getByText("Sensitive boundary evidence")).toBeInTheDocument();
    expect(screen.getByText("发布证据覆盖矩阵")).toBeInTheDocument();
    expect(screen.getByText("覆盖矩阵 6 项")).toBeInTheDocument();
    expect(screen.getByText("Runtime boundary coverage")).toBeInTheDocument();
    expect(screen.getByText("Privacy redaction coverage")).toBeInTheDocument();
    expect(screen.getByText("发布证据验收清单")).toBeInTheDocument();
    expect(screen.getByText("验收清单 6 项")).toBeInTheDocument();
    expect(screen.getByText("Runtime evidence acceptance")).toBeInTheDocument();
    expect(screen.getByText("Privacy evidence acceptance")).toBeInTheDocument();
    expect(screen.getByText("发布证据评审顺序")).toBeInTheDocument();
    expect(screen.getByText("评审顺序 6 项")).toBeInTheDocument();
    expect(screen.getByText("Runtime evidence review")).toBeInTheDocument();
    expect(screen.getByText("Privacy evidence review")).toBeInTheDocument();
    expect(screen.getByText("发布证据升级矩阵")).toBeInTheDocument();
    expect(screen.getByText("升级矩阵 6 项")).toBeInTheDocument();
    expect(screen.getByText("Runtime evidence escalation")).toBeInTheDocument();
    expect(screen.getByText("Privacy evidence escalation")).toBeInTheDocument();
    expect(screen.getByText("发布证据演练脚本")).toBeInTheDocument();
    expect(screen.getByText("演练脚本 6 项")).toBeInTheDocument();
    expect(screen.getByText("Runtime evidence drill")).toBeInTheDocument();
    expect(screen.getByText("Privacy evidence drill")).toBeInTheDocument();
    expect(screen.getByText("发布证据门禁依赖图")).toBeInTheDocument();
    expect(screen.getByText("门禁依赖 6 项")).toBeInTheDocument();
    expect(screen.getByText("Runtime gate dependency")).toBeInTheDocument();
    expect(screen.getByText("Privacy gate dependency")).toBeInTheDocument();
    expect(screen.getByText("发布证据门禁失败分诊")).toBeInTheDocument();
    expect(screen.getByText("失败分诊 6 项")).toBeInTheDocument();
    expect(screen.getByText("Runtime gate triage")).toBeInTheDocument();
    expect(screen.getByText("Privacy gate triage")).toBeInTheDocument();
    expect(screen.getByText("发布证据门禁评审 FAQ")).toBeInTheDocument();
    expect(screen.getByText("评审 FAQ 6 项")).toBeInTheDocument();
    expect(screen.getByText("Runtime gate reviewer FAQ")).toBeInTheDocument();
    expect(screen.getByText("Privacy gate reviewer FAQ")).toBeInTheDocument();
    expect(screen.getByText("发布证据术语交叉索引")).toBeInTheDocument();
    expect(screen.getByText("术语交叉索引 6 项")).toBeInTheDocument();
    expect(screen.getByText("Runtime evidence term crosswalk")).toBeInTheDocument();
    expect(screen.getByText("Privacy evidence term crosswalk")).toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "运行安全门禁" })).not.toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "运行历史门禁" })).not.toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "运行核对门禁" })).not.toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "运行边界门禁" })).not.toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "导出交接包" })).not.toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "导出风险登记" })).not.toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "运行风险门禁" })).not.toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "导出决策摘要" })).not.toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "运行决策门禁" })).not.toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "导出操作手册" })).not.toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "运行操作手册门禁" })).not.toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "导出排障索引" })).not.toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "运行排障门禁" })).not.toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "导出术语表" })).not.toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "运行术语门禁" })).not.toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "导出证据目录" })).not.toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "运行证据目录门禁" })).not.toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "导出覆盖矩阵" })).not.toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "运行覆盖矩阵门禁" })).not.toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "导出验收清单" })).not.toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "运行验收门禁" })).not.toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "记录验收结果" })).not.toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "导出评审顺序" })).not.toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "运行评审顺序门禁" })).not.toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "记录评审进度" })).not.toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "导出升级矩阵" })).not.toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "运行升级矩阵门禁" })).not.toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "记录升级状态" })).not.toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "导出演练脚本" })).not.toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "运行演练门禁" })).not.toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "记录演练进度" })).not.toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "导出依赖图" })).not.toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "运行依赖门禁" })).not.toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "记录依赖状态" })).not.toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "导出失败分诊" })).not.toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "运行失败分诊门禁" })).not.toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "记录失败状态" })).not.toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "导出评审 FAQ" })).not.toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "运行评审 FAQ 门禁" })).not.toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "记录 FAQ 状态" })).not.toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "导出术语交叉索引" })).not.toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "运行术语交叉索引门禁" })).not.toBeInTheDocument();
    expect(screen.queryByRole("button", { name: "记录术语交叉索引状态" })).not.toBeInTheDocument();
  });
});
