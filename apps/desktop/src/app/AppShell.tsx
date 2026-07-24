import "../styles/global.css";
import { RuntimeSnapshotPanel } from "../features/runtime-snapshot/RuntimeSnapshotPanel";

export function AppShell() {
  return (
    <main className="app-shell">
      <header className="app-shell__header">
        <div>
          <p className="app-shell__eyebrow">本地 Agent Mission Control</p>
          <h1>ClawPerch</h1>
        </div>
        <span className="mode-badge" data-testid="runtime-mode-badge">Fixture 模式</span>
      </header>
      <RuntimeSnapshotPanel />
    </main>
  );
}
