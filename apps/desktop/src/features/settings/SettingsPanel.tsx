import { useEffect, useMemo, useState } from "react";
import {
  createSettingsService,
  DEFAULT_APP_SETTINGS,
  type AppSettings,
  type SettingsService,
} from "../../services/settingsService";
import {
  createDiagnosticsService,
  DEFAULT_DIAGNOSTIC_RETENTION_STATUS,
  type DiagnosticRetentionStatus,
  type DiagnosticsService,
} from "../../services/diagnosticsService";
import {
  createSourceConfigService,
  DEFAULT_SOURCE_CONFIG,
  type SourceConfigService,
} from "../../services/sourceConfigService";
import type { SourceConfig } from "@clawperch/runtime-contract";
import { copy } from "../copy";
import { releaseReadiness } from "./releaseReadiness";

interface SettingsPanelProps {
  service?: SettingsService;
  sourceConfigService?: SourceConfigService;
  diagnosticsService?: DiagnosticsService;
}

type SaveStatus = "idle" | "loading" | "saved" | "error";
type SourceProviderKey = keyof SourceConfig["providers"];
type SourcePathProviderKey = "openclaw" | "codex" | "localScanner" | "logs";

const SOURCE_PROVIDER_LABELS: Record<SourceProviderKey, string> = {
  openclaw: "OpenClaw",
  codex: "Codex",
  localScanner: "Local Scanner",
  logs: "Logs",
};

const SOURCE_PATH_LABELS: Record<SourcePathProviderKey, string> = {
  openclaw: "OpenClaw 路径",
  codex: "Codex 路径",
  localScanner: "Local Scanner 根目录",
  logs: "Logs 根目录",
};

export function SettingsPanel({ service, sourceConfigService, diagnosticsService }: SettingsPanelProps) {
  const settingsService = useMemo(() => service ?? createSettingsService(), [service]);
  const activeDiagnosticsService = useMemo(
    () => diagnosticsService ?? createDiagnosticsService(),
    [diagnosticsService],
  );
  const activeSourceConfigService = useMemo(
    () => sourceConfigService ?? createSourceConfigService(),
    [sourceConfigService],
  );
  const [settings, setSettings] = useState<AppSettings>(DEFAULT_APP_SETTINGS);
  const [diagnosticRetentionStatus, setDiagnosticRetentionStatus] = useState<DiagnosticRetentionStatus>(
    DEFAULT_DIAGNOSTIC_RETENTION_STATUS,
  );
  const [sourceConfig, setSourceConfig] = useState<SourceConfig>(DEFAULT_SOURCE_CONFIG);
  const [sourcePathInputs, setSourcePathInputs] = useState<Record<SourcePathProviderKey, string>>({
    openclaw: DEFAULT_SOURCE_CONFIG.providers.openclaw.rootPath ?? "",
    codex: DEFAULT_SOURCE_CONFIG.providers.codex.sessionRoots?.[0] ?? "",
    localScanner: DEFAULT_SOURCE_CONFIG.providers.localScanner.allowlistedRoots?.[0] ?? "",
    logs: DEFAULT_SOURCE_CONFIG.providers.logs.allowlistedRoots?.[0] ?? "",
  });
  const [refreshInterval, setRefreshInterval] = useState(String(DEFAULT_APP_SETTINGS.refreshIntervalSeconds));
  const [diagnosticRetentionMaxAgeDays, setDiagnosticRetentionMaxAgeDays] = useState(
    String(DEFAULT_APP_SETTINGS.diagnosticRetentionMaxAgeDays),
  );
  const [saveStatus, setSaveStatus] = useState<SaveStatus>("idle");
  const [message, setMessage] = useState<string>("设置正在加载");
  const [diagnosticsMessage, setDiagnosticsMessage] = useState<string>("诊断保留正在加载");
  const [sourceMessage, setSourceMessage] = useState<string>("来源配置正在加载");

  useEffect(() => {
    let mounted = true;

    async function loadSettings() {
      const result = await settingsService.load();

      if (!mounted) {
        return;
      }

      if (result.ok) {
        setSettings(result.settings);
        setRefreshInterval(String(result.settings.refreshIntervalSeconds));
        setDiagnosticRetentionMaxAgeDays(String(result.settings.diagnosticRetentionMaxAgeDays));
        setMessage("设置已加载");
      } else {
        setSaveStatus("error");
        setMessage(result.error.message);
      }
    }

    void loadSettings();

    return () => {
      mounted = false;
    };
  }, [settingsService]);

  useEffect(() => {
    let mounted = true;

    async function loadDiagnostics() {
      const result = await activeDiagnosticsService.loadRetentionStatus();

      if (!mounted) {
        return;
      }

      if (result.ok) {
        setDiagnosticRetentionStatus(result.status);
        setDiagnosticsMessage("诊断保留已加载");
      } else {
        setDiagnosticsMessage(result.error.message);
      }
    }

    void loadDiagnostics();

    return () => {
      mounted = false;
    };
  }, [activeDiagnosticsService]);

  useEffect(() => {
    let mounted = true;

    async function loadSourceConfig() {
      const result = await activeSourceConfigService.load();

      if (!mounted) {
        return;
      }

      if (result.ok) {
        setSourceConfig(result.config);
        setSourcePathInputs(pathsFromSourceConfig(result.config));
        setSourceMessage("来源配置已加载");
      } else {
        setSourceMessage(result.error.message);
      }
    }

    void loadSourceConfig();

    return () => {
      mounted = false;
    };
  }, [activeSourceConfigService]);

  async function handleSave() {
    const nextRefreshInterval = Number(refreshInterval);
    const nextDiagnosticRetentionMaxAgeDays = Number(diagnosticRetentionMaxAgeDays);
    setSaveStatus("loading");
    const result = await settingsService.save({
      refreshIntervalSeconds: nextRefreshInterval,
      diagnosticRetentionMaxAgeDays: nextDiagnosticRetentionMaxAgeDays,
    });

    if (result.ok) {
      setSettings(result.settings);
      setRefreshInterval(String(result.settings.refreshIntervalSeconds));
      setDiagnosticRetentionMaxAgeDays(String(result.settings.diagnosticRetentionMaxAgeDays));
      setSaveStatus("saved");
      setMessage("设置已保存");
      return;
    }

    setSaveStatus("error");
    setMessage(result.error.message);
  }

  async function handleReset() {
    setSaveStatus("loading");
    const result = await settingsService.resetToSafeDefaults();

    if (result.ok) {
      setSettings(result.settings);
      setRefreshInterval(String(result.settings.refreshIntervalSeconds));
      setDiagnosticRetentionMaxAgeDays(String(result.settings.diagnosticRetentionMaxAgeDays));
      setSaveStatus("saved");
      setMessage("已恢复安全默认");
      return;
    }

    setSaveStatus("error");
    setMessage(result.error.message);
  }

  async function handleClearCache() {
    setSaveStatus("loading");
    const result = await settingsService.clearSnapshotCache();

    if (result.ok) {
      setSaveStatus("saved");
      setMessage(`已清理 ${result.clearedSnapshots} 个快照`);
      return;
    }

    setSaveStatus("error");
    setMessage(result.error.message);
  }

  function toggleProvider(provider: SourceProviderKey) {
    setSourceConfig((current) => ({
      ...current,
      providers: {
        ...current.providers,
        [provider]: {
          ...current.providers[provider],
          enabled: !current.providers[provider].enabled,
        },
      },
    }));
  }

  function updateScannerBudget(key: "maxDepth" | "maxFiles", value: number) {
    setSourceConfig((current) => ({
      ...current,
      providers: {
        ...current.providers,
        localScanner: {
          ...current.providers.localScanner,
          [key]: value,
        },
      },
    }));
  }

  function updatePathInput(provider: SourcePathProviderKey, value: string) {
    setSourcePathInputs((current) => ({
      ...current,
      [provider]: value,
    }));
  }

  async function handlePreviewPath(provider: SourcePathProviderKey) {
    const rawPath = sourcePathInputs[provider];
    const result = await activeSourceConfigService.previewPath(rawPath);

    if (!result.ok) {
      setSourceMessage(result.error.message);
      return;
    }

    if (!result.allowed) {
      setSourceMessage(`${SOURCE_PROVIDER_LABELS[provider]} 路径不在允许范围内`);
      return;
    }

    setSourceConfig((current) => applyPreviewedPath(current, provider, result.canonicalPath));
    setSourcePathInputs((current) => ({
      ...current,
      [provider]: result.canonicalPath,
    }));
    setSourceMessage(`${SOURCE_PROVIDER_LABELS[provider]} 路径已预览`);
  }

  async function handleSaveSourceConfig() {
    const pathMessage = firstMissingEnabledPathMessage(sourceConfig);

    if (pathMessage) {
      setSourceMessage(pathMessage);
      return;
    }

    const result = await activeSourceConfigService.save(sourceConfig);

    if (result.ok) {
      setSourceConfig(result.config);
      setSourcePathInputs(pathsFromSourceConfig(result.config));
      setSourceMessage("来源配置已保存");
      return;
    }

    setSourceMessage(result.error.message);
  }

  async function handleResetSourceConfig() {
    const result = await activeSourceConfigService.resetToDisabledDefaults();

    if (result.ok) {
      setSourceConfig(result.config);
      setSourcePathInputs(pathsFromSourceConfig(result.config));
      setSourceMessage("所有真实来源已关闭");
      return;
    }

    setSourceMessage(result.error.message);
  }

  return (
    <section className="settings-panel" aria-label={copy.settings.title} data-testid="settings-panel">
      <div className="panel-heading">
        <h2>{copy.settings.title}</h2>
        <p>{copy.settings.body}</p>
      </div>
      <dl>
        <div>
          <dt>当前模式</dt>
          <dd>{settings.runtimeMode}</dd>
        </div>
        <div>
          <dt>隐私模式</dt>
          <dd>{settings.privacyMode}</dd>
        </div>
        <div>
          <dt>快照保留</dt>
          <dd>{settings.snapshotRetentionCount}</dd>
        </div>
        <div>
          <dt>调试保留</dt>
          <dd>{settings.debugRetentionEnabled ? "开启" : "关闭"}</dd>
        </div>
      </dl>
      <label className="settings-panel__field">
        <span>刷新间隔（秒）</span>
        <input
          aria-label="刷新间隔（秒）"
          min={15}
          max={3600}
          type="number"
          value={refreshInterval}
          onChange={(event) => setRefreshInterval(event.target.value)}
        />
      </label>
      <label className="settings-panel__field">
        <span>诊断最大保留天数</span>
        <input
          aria-label="诊断最大保留天数"
          min={1}
          max={365}
          type="number"
          value={diagnosticRetentionMaxAgeDays}
          onChange={(event) => setDiagnosticRetentionMaxAgeDays(event.target.value)}
        />
      </label>
      <div className="settings-panel__actions">
        <button type="button" onClick={handleSave} disabled={saveStatus === "loading"}>
          保存设置
        </button>
        <button type="button" onClick={handleReset} disabled={saveStatus === "loading"}>
          恢复安全默认
        </button>
        <button type="button" onClick={handleClearCache} disabled={saveStatus === "loading"}>
          清理快照缓存
        </button>
      </div>
      <p className="settings-panel__status" role="status" aria-label="设置状态">
        {message}
      </p>
      <section className="settings-panel__sources" aria-label="诊断保留">
        <div className="panel-heading">
          <h3>诊断保留</h3>
          <p>仅保留 sanitized summaries</p>
        </div>
        <dl>
          <div>
            <dt>诊断开关</dt>
            <dd>{diagnosticRetentionStatus.debugRetentionEnabled ? "开启" : "关闭"}</dd>
          </div>
          <div>
            <dt>快照</dt>
            <dd>{`快照 ${diagnosticRetentionStatus.retainedSnapshots} / ${diagnosticRetentionStatus.snapshotRetentionCount}`}</dd>
          </div>
          <div>
            <dt>运行摘要</dt>
            <dd>{`运行摘要 ${diagnosticRetentionStatus.retainedAdapterRuns} / ${diagnosticRetentionStatus.adapterRunRetentionCount}`}</dd>
          </div>
          <div>
            <dt>时间保留</dt>
            <dd>{`时间保留 ${diagnosticRetentionStatus.diagnosticRetentionMaxAgeDays} 天`}</dd>
          </div>
          {diagnosticRetentionStatus.oldestRetainedSnapshotAt ? (
            <div>
              <dt>最旧快照</dt>
              <dd>{`最旧快照 ${diagnosticRetentionStatus.oldestRetainedSnapshotAt}`}</dd>
            </div>
          ) : null}
          {diagnosticRetentionStatus.oldestRetainedAdapterRunAt ? (
            <div>
              <dt>最旧运行摘要</dt>
              <dd>{`最旧运行摘要 ${diagnosticRetentionStatus.oldestRetainedAdapterRunAt}`}</dd>
            </div>
          ) : null}
          <div>
            <dt>原始 payload</dt>
            <dd>原始 payload 阻止</dd>
          </div>
        </dl>
        <p className="settings-panel__status" role="status" aria-label="诊断保留状态">
          {diagnosticsMessage}
        </p>
      </section>
      <section className="settings-panel__sources settings-panel__release-readiness" aria-label="发布就绪">
        <div className="panel-heading">
          <h3>{releaseReadiness.title}</h3>
          <p>{releaseReadiness.body}</p>
        </div>
        <dl>
          <div>
            <dt>最新门禁</dt>
            <dd>{releaseReadiness.latestGateLabel}</dd>
          </div>
          <div>
            <dt>门禁数量</dt>
            <dd>{releaseReadiness.gateCountLabel}</dd>
          </div>
          <div>
            <dt>元数据来源</dt>
            <dd>{releaseReadiness.sourceLabel}</dd>
          </div>
          <div>
            <dt>同步状态</dt>
            <dd>{releaseReadiness.syncModeLabel}</dd>
          </div>
        </dl>
        <div className="settings-panel__readiness-grid">
          <section aria-label="发布就绪安全门禁">
            <h4>安全门禁链</h4>
            <ul className="settings-panel__readiness-list">
              {releaseReadiness.gates.map((gate) => (
                <li key={gate.command}>
                  <strong>{gate.label}</strong>
                  <code>{gate.command}</code>
                </li>
              ))}
            </ul>
          </section>
          <section aria-label="发布就绪阻止范围">
            <h4>高风险范围保持阻止</h4>
            <ul className="settings-panel__readiness-list settings-panel__readiness-list--compact">
              {releaseReadiness.blockedScopes.map((scope) => (
                <li key={scope}>{scope}</li>
              ))}
            </ul>
          </section>
          <section aria-label="发布就绪脱敏状态">
            <h4>脱敏状态</h4>
            <ul className="settings-panel__readiness-list settings-panel__readiness-list--compact">
              {releaseReadiness.redactionFlags.map((flag) => (
                <li key={flag}>{flag}</li>
              ))}
            </ul>
          </section>
          <section aria-label="发布就绪历史">
            <h4>发布历史</h4>
            <p>{releaseReadiness.historyCountLabel}</p>
            <ul className="settings-panel__readiness-list">
              {releaseReadiness.historyEntries.map((entry) => (
                <li key={entry.gateCommand}>
                  <strong>{entry.label}</strong>
                  <span>{entry.category}</span>
                  <code>{entry.gateCommand}</code>
                  <span>{entry.checkpoint}</span>
                </li>
              ))}
            </ul>
          </section>
          <section aria-label="发布就绪核对清单">
            <h4>发布核对清单</h4>
            <p>{releaseReadiness.reviewCountLabel}</p>
            <ul className="settings-panel__readiness-list">
              {releaseReadiness.reviewItems.map((item) => (
                <li key={item.id}>
                  <strong>{item.label}</strong>
                  <span>{item.category}</span>
                  <code>{item.evidenceCommand}</code>
                  <span>{`要求状态 ${item.requiredStatus}`}</span>
                </li>
              ))}
            </ul>
          </section>
          <section aria-label="发布就绪边界矩阵">
            <h4>发布边界矩阵</h4>
            <p>{releaseReadiness.boundaryCountLabel}</p>
            <ul className="settings-panel__readiness-list">
              {releaseReadiness.boundaryItems.map((item) => (
                <li key={item.id}>
                  <strong>{item.label}</strong>
                  <span>{item.allowedState}</span>
                  <span>{item.blockedState}</span>
                  <code>{item.evidenceCommand}</code>
                </li>
              ))}
            </ul>
          </section>
          <section aria-label="发布就绪交接包">
            <h4>发布交接包</h4>
            <p>{releaseReadiness.handoffCountLabel}</p>
            <ul className="settings-panel__readiness-list">
              {releaseReadiness.handoffItems.map((item) => (
                <li key={item.id}>
                  <strong>{item.label}</strong>
                  <span>{item.artifactPath}</span>
                  <span>{item.reviewFocus}</span>
                  <code>{item.evidenceCommand}</code>
                </li>
              ))}
            </ul>
          </section>
          <section aria-label="发布就绪风险登记">
            <h4>发布风险登记</h4>
            <p>{releaseReadiness.riskCountLabel}</p>
            <ul className="settings-panel__readiness-list">
              {releaseReadiness.riskItems.map((item) => (
                <li key={item.id}>
                  <strong>{item.label}</strong>
                  <span>{item.category}</span>
                  <span>{`风险等级 ${item.severity}`}</span>
                  <span>{item.riskStatement}</span>
                  <span>{item.mitigation}</span>
                  <code>{item.evidenceCommand}</code>
                </li>
              ))}
            </ul>
          </section>
          <section aria-label="发布就绪决策摘要">
            <h4>发布决策摘要</h4>
            <p>{releaseReadiness.decisionCountLabel}</p>
            <ul className="settings-panel__readiness-list">
              {releaseReadiness.decisionItems.map((item) => (
                <li key={item.id}>
                  <strong>{item.label}</strong>
                  <span>{`决策状态 ${item.status}`}</span>
                  <span>{item.rationale}</span>
                  <code>{item.evidenceCommand}</code>
                </li>
              ))}
            </ul>
          </section>
          <section aria-label="发布就绪操作手册">
            <h4>发布操作手册</h4>
            <p>{releaseReadiness.runbookCountLabel}</p>
            <ul className="settings-panel__readiness-list">
              {releaseReadiness.runbookItems.map((item) => (
                <li key={item.id}>
                  <strong>{item.label}</strong>
                  <span>{item.operatorAction}</span>
                  <span>{item.expectedResult}</span>
                  <code>{item.evidenceCommand}</code>
                </li>
              ))}
            </ul>
          </section>
          <section aria-label="发布就绪排障索引">
            <h4>发布排障索引</h4>
            <p>{releaseReadiness.troubleshootingCountLabel}</p>
            <ul className="settings-panel__readiness-list">
              {releaseReadiness.troubleshootingItems.map((item) => (
                <li key={item.id}>
                  <strong>{item.label}</strong>
                  <span>{item.symptom}</span>
                  <span>{item.safeCheck}</span>
                  <span>{item.recoveryHint}</span>
                  <code>{item.evidenceCommand}</code>
                </li>
              ))}
            </ul>
          </section>
          <section aria-label="发布就绪术语表">
            <h4>发布术语表</h4>
            <p>{releaseReadiness.glossaryCountLabel}</p>
            <ul className="settings-panel__readiness-list">
              {releaseReadiness.glossaryItems.map((item) => (
                <li key={item.id}>
                  <strong>{item.term}</strong>
                  <span>{item.meaning}</span>
                  <span>{item.safeUse}</span>
                  <code>{item.evidenceCommand}</code>
                </li>
              ))}
            </ul>
          </section>
          <section aria-label="发布就绪证据目录">
            <h4>发布证据目录</h4>
            <p>{releaseReadiness.evidenceCatalogCountLabel}</p>
            <ul className="settings-panel__readiness-list">
              {releaseReadiness.evidenceCatalogItems.map((item) => (
                <li key={item.id}>
                  <strong>{item.label}</strong>
                  <span>{item.artifactPath}</span>
                  <span>{item.reviewPurpose}</span>
                  <code>{item.evidenceCommand}</code>
                </li>
              ))}
            </ul>
          </section>
          <section aria-label="发布就绪证据术语交叉索引">
            <h4>发布证据术语交叉索引</h4>
            <p>{releaseReadiness.evidenceGlossaryCrosswalkCountLabel}</p>
            <ul className="settings-panel__readiness-list">
              {releaseReadiness.evidenceGlossaryCrosswalkItems.map((item) => (
                <li key={item.id}>
                  <strong>{item.label}</strong>
                  <span>{`顺序 ${item.crosswalkOrder}`}</span>
                  <span>{`术语 ${item.glossaryTermId}`}</span>
                  <span>{`证据 ${item.evidenceCatalogItemId}`}</span>
                  <span>{item.safeInterpretation}</span>
                  <span>{item.evidenceSurface}</span>
                  <span>{item.blockedMisread}</span>
                  {item.evidenceCommands.map((command) => (
                    <code key={command}>{command}</code>
                  ))}
                </li>
              ))}
            </ul>
          </section>
          <section aria-label="发布就绪证据覆盖矩阵">
            <h4>发布证据覆盖矩阵</h4>
            <p>{releaseReadiness.coverageMatrixCountLabel}</p>
            <ul className="settings-panel__readiness-list">
              {releaseReadiness.coverageMatrixItems.map((item) => (
                <li key={item.id}>
                  <strong>{item.label}</strong>
                  <span>{item.coveredBoundary}</span>
                  <span>{`证据 ${item.evidenceItemIds.join(" / ")}`}</span>
                  <span>{item.reviewerCheck}</span>
                  {item.gateCommands.map((command) => (
                    <code key={command}>{command}</code>
                  ))}
                </li>
              ))}
            </ul>
          </section>
          <section aria-label="发布就绪证据验收清单">
            <h4>发布证据验收清单</h4>
            <p>{releaseReadiness.acceptanceChecklistCountLabel}</p>
            <ul className="settings-panel__readiness-list">
              {releaseReadiness.acceptanceChecklistItems.map((item) => (
                <li key={item.id}>
                  <strong>{item.label}</strong>
                  <span>{`覆盖 ${item.coverageMatrixItemId}`}</span>
                  {item.acceptanceCriteria.map((criterion) => (
                    <span key={criterion}>{criterion}</span>
                  ))}
                  {item.rejectionTriggers.map((trigger) => (
                    <span key={trigger}>{trigger}</span>
                  ))}
                  {item.evidenceCommands.map((command) => (
                    <code key={command}>{command}</code>
                  ))}
                </li>
              ))}
            </ul>
          </section>
          <section aria-label="发布就绪证据评审顺序">
            <h4>发布证据评审顺序</h4>
            <p>{releaseReadiness.reviewSequenceCountLabel}</p>
            <ul className="settings-panel__readiness-list">
              {releaseReadiness.reviewSequenceItems.map((item) => (
                <li key={item.id}>
                  <strong>{item.label}</strong>
                  <span>{`顺序 ${item.reviewOrder}`}</span>
                  <span>{`验收 ${item.acceptanceChecklistItemId}`}</span>
                  <span>{item.reviewAction}</span>
                  <span>{item.stopCondition}</span>
                  {item.evidenceCommands.map((command) => (
                    <code key={command}>{command}</code>
                  ))}
                </li>
              ))}
            </ul>
          </section>
          <section aria-label="发布就绪证据升级矩阵">
            <h4>发布证据升级矩阵</h4>
            <p>{releaseReadiness.escalationMatrixCountLabel}</p>
            <ul className="settings-panel__readiness-list">
              {releaseReadiness.escalationMatrixItems.map((item) => (
                <li key={item.id}>
                  <strong>{item.label}</strong>
                  <span>{`顺序 ${item.escalationOrder}`}</span>
                  <span>{`评审 ${item.reviewSequenceItemId}`}</span>
                  <span>{item.escalationTrigger}</span>
                  <span>{item.safeResponse}</span>
                  {item.evidenceCommands.map((command) => (
                    <code key={command}>{command}</code>
                  ))}
                </li>
              ))}
            </ul>
          </section>
          <section aria-label="发布就绪证据演练脚本">
            <h4>发布证据演练脚本</h4>
            <p>{releaseReadiness.drillScriptCountLabel}</p>
            <ul className="settings-panel__readiness-list">
              {releaseReadiness.drillScriptItems.map((item) => (
                <li key={item.id}>
                  <strong>{item.label}</strong>
                  <span>{`顺序 ${item.drillOrder}`}</span>
                  <span>{`升级 ${item.escalationMatrixItemId}`}</span>
                  <span>{item.drillCue}</span>
                  <span>{item.expectedOutcome}</span>
                  {item.evidenceCommands.map((command) => (
                    <code key={command}>{command}</code>
                  ))}
                </li>
              ))}
            </ul>
          </section>
          <section aria-label="发布就绪证据门禁依赖图">
            <h4>发布证据门禁依赖图</h4>
            <p>{releaseReadiness.gateDependencyMapCountLabel}</p>
            <ul className="settings-panel__readiness-list">
              {releaseReadiness.gateDependencyMapItems.map((item) => (
                <li key={item.id}>
                  <strong>{item.label}</strong>
                  <span>{`顺序 ${item.gateOrder}`}</span>
                  <span>{`演练 ${item.drillScriptItemId}`}</span>
                  <span>{item.dependencyCheck}</span>
                  <span>{item.isolationBoundary}</span>
                  <code>{item.primaryGateCommand}</code>
                  {item.upstreamGateCommands.map((command) => (
                    <code key={command}>{command}</code>
                  ))}
                </li>
              ))}
            </ul>
          </section>
          <section aria-label="发布就绪证据门禁失败分诊">
            <h4>发布证据门禁失败分诊</h4>
            <p>{releaseReadiness.gateFailureTriageCountLabel}</p>
            <ul className="settings-panel__readiness-list">
              {releaseReadiness.gateFailureTriageItems.map((item) => (
                <li key={item.id}>
                  <strong>{item.label}</strong>
                  <span>{`顺序 ${item.triageOrder}`}</span>
                  <span>{`依赖 ${item.gateDependencyMapItemId}`}</span>
                  <span>{item.failureSymptom}</span>
                  <span>{item.firstSafeCheck}</span>
                  <span>{item.escalationCue}</span>
                  <span>{item.blockedResponse}</span>
                  {item.evidenceCommands.map((command) => (
                    <code key={command}>{command}</code>
                  ))}
                </li>
              ))}
            </ul>
          </section>
          <section aria-label="发布就绪证据门禁评审 FAQ">
            <h4>发布证据门禁评审 FAQ</h4>
            <p>{releaseReadiness.gateReviewerFaqCountLabel}</p>
            <ul className="settings-panel__readiness-list">
              {releaseReadiness.gateReviewerFaqItems.map((item) => (
                <li key={item.id}>
                  <strong>{item.label}</strong>
                  <span>{`顺序 ${item.faqOrder}`}</span>
                  <span>{`分诊 ${item.gateFailureTriageItemId}`}</span>
                  <span>{item.reviewerQuestion}</span>
                  <span>{item.reviewerAnswer}</span>
                  <span>{item.safeEvidenceCue}</span>
                  <span>{item.blockedAction}</span>
                  {item.evidenceCommands.map((command) => (
                    <code key={command}>{command}</code>
                  ))}
                </li>
              ))}
            </ul>
          </section>
        </div>
      </section>
      <section className="settings-panel__sources" aria-label={copy.settings.sourcesTitle}>
        <div className="panel-heading">
          <h3>{copy.settings.sourcesTitle}</h3>
          <p>{copy.settings.sourcesBody}</p>
        </div>
        <div className="settings-panel__source-list">
          {(Object.keys(SOURCE_PROVIDER_LABELS) as SourceProviderKey[]).map((provider) => {
            const enabled = sourceConfig.providers[provider].enabled;
            const label = SOURCE_PROVIDER_LABELS[provider];

            return (
              <label className="settings-panel__source-row" key={provider}>
                <input
                  aria-label={`启用 ${label}`}
                  type="checkbox"
                  checked={enabled}
                  onChange={() => toggleProvider(provider)}
                />
                <span>{enabled ? `${label} 已启用` : `${label} 未启用`}</span>
              </label>
            );
          })}
        </div>
        {(Object.keys(SOURCE_PATH_LABELS) as SourcePathProviderKey[]).map((provider) => (
          <div className="settings-panel__path-row" key={provider}>
            <label className="settings-panel__field">
              <span>{SOURCE_PATH_LABELS[provider]}</span>
              <input
                aria-label={SOURCE_PATH_LABELS[provider]}
                type="text"
                value={sourcePathInputs[provider]}
                onChange={(event) => updatePathInput(provider, event.target.value)}
              />
            </label>
            <button type="button" onClick={() => void handlePreviewPath(provider)}>
              预览 {SOURCE_PROVIDER_LABELS[provider]} 路径
            </button>
          </div>
        ))}
        <label className="settings-panel__field">
          <span>Local Scanner 最大深度</span>
          <input
            aria-label="Local Scanner 最大深度"
            min={1}
            max={8}
            type="number"
            value={sourceConfig.providers.localScanner.maxDepth}
            onChange={(event) => updateScannerBudget("maxDepth", Number(event.target.value))}
          />
        </label>
        <label className="settings-panel__field">
          <span>Local Scanner 最大文件数</span>
          <input
            aria-label="Local Scanner 最大文件数"
            min={1}
            max={5000}
            type="number"
            value={sourceConfig.providers.localScanner.maxFiles}
            onChange={(event) => updateScannerBudget("maxFiles", Number(event.target.value))}
          />
        </label>
        <div className="settings-panel__actions">
          <button type="button" onClick={() => void handleSaveSourceConfig()}>
            保存来源配置
          </button>
          <button type="button" onClick={() => void handleResetSourceConfig()}>
            恢复来源安全默认
          </button>
        </div>
        <p className="settings-panel__status" role="status" aria-label="来源配置状态">
          {sourceMessage}
        </p>
      </section>
    </section>
  );
}

function pathsFromSourceConfig(config: SourceConfig): Record<SourcePathProviderKey, string> {
  return {
    openclaw: config.providers.openclaw.rootPath ?? "",
    codex: config.providers.codex.sessionRoots?.[0] ?? "",
    localScanner: config.providers.localScanner.allowlistedRoots?.[0] ?? "",
    logs: config.providers.logs.allowlistedRoots?.[0] ?? "",
  };
}

function applyPreviewedPath(
  config: SourceConfig,
  provider: SourcePathProviderKey,
  canonicalPath: string,
): SourceConfig {
  if (provider === "openclaw") {
    return {
      ...config,
      providers: {
        ...config.providers,
        openclaw: {
          ...config.providers.openclaw,
          rootPath: canonicalPath,
        },
      },
    };
  }

  if (provider === "codex") {
    return {
      ...config,
      providers: {
        ...config.providers,
        codex: {
          ...config.providers.codex,
          sessionRoots: [canonicalPath],
        },
      },
    };
  }

  if (provider === "localScanner") {
    return {
      ...config,
      providers: {
        ...config.providers,
        localScanner: {
          ...config.providers.localScanner,
          allowlistedRoots: [canonicalPath],
        },
      },
    };
  }

  return {
    ...config,
    providers: {
      ...config.providers,
      logs: {
        ...config.providers.logs,
        allowlistedRoots: [canonicalPath],
      },
    },
  };
}

function firstMissingEnabledPathMessage(config: SourceConfig): string | undefined {
  if (config.providers.openclaw.enabled && !config.providers.openclaw.rootPath?.trim()) {
    return "启用 OpenClaw 前需要先添加并预览路径";
  }

  if (config.providers.codex.enabled && !config.providers.codex.sessionRoots?.length) {
    return "启用 Codex 前需要先添加并预览路径";
  }

  if (config.providers.localScanner.enabled && !config.providers.localScanner.allowlistedRoots?.length) {
    return "启用 Local Scanner 前需要先添加并预览路径";
  }

  if (config.providers.logs.enabled && !config.providers.logs.allowlistedRoots?.length) {
    return "启用 Logs 前需要先添加并预览路径";
  }

  return undefined;
}
