import { copy } from "../copy";

interface SettingsPanelProps {
  mode: string;
  privacyEvidence: string;
}

export function SettingsPanel({ mode, privacyEvidence }: SettingsPanelProps) {
  return (
    <section className="settings-panel" aria-label={copy.settings.title}>
      <div className="panel-heading">
        <h2>{copy.settings.title}</h2>
        <p>{copy.settings.body}</p>
      </div>
      <dl>
        <div>
          <dt>当前模式</dt>
          <dd>{mode}</dd>
        </div>
        <div>
          <dt>隐私证据</dt>
          <dd>{privacyEvidence}</dd>
        </div>
      </dl>
      <span className="settings-panel__placeholder">{copy.settings.placeholder}</span>
    </section>
  );
}
