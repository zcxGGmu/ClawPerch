import { useEffect, useMemo, useState } from "react";
import {
  createSettingsService,
  DEFAULT_APP_SETTINGS,
  type AppSettings,
  type SettingsService,
} from "../../services/settingsService";
import { copy } from "../copy";

interface SettingsPanelProps {
  service?: SettingsService;
}

type SaveStatus = "idle" | "loading" | "saved" | "error";

export function SettingsPanel({ service }: SettingsPanelProps) {
  const settingsService = useMemo(() => service ?? createSettingsService(), [service]);
  const [settings, setSettings] = useState<AppSettings>(DEFAULT_APP_SETTINGS);
  const [refreshInterval, setRefreshInterval] = useState(String(DEFAULT_APP_SETTINGS.refreshIntervalSeconds));
  const [saveStatus, setSaveStatus] = useState<SaveStatus>("idle");
  const [message, setMessage] = useState<string>("设置正在加载");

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

  async function handleSave() {
    const nextRefreshInterval = Number(refreshInterval);
    setSaveStatus("loading");
    const result = await settingsService.save({ refreshIntervalSeconds: nextRefreshInterval });

    if (result.ok) {
      setSettings(result.settings);
      setRefreshInterval(String(result.settings.refreshIntervalSeconds));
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
      <p className="settings-panel__status" role="status">
        {message}
      </p>
    </section>
  );
}
