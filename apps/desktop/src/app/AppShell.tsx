import "../styles/global.css";

export function AppShell() {
  return (
    <main className="app-shell">
      <header className="app-shell__header">
        <div>
          <p className="app-shell__eyebrow">本地 Agent Mission Control</p>
          <h1>ClawPerch</h1>
        </div>
        <span className="mode-badge">Fixture 模式</span>
      </header>
      <section className="runtime-empty" aria-label="Runtime Snapshot">
        <h2>Runtime Snapshot 尚未加载</h2>
        <p>桌面壳已启动，下一步将接入经过验证的运行时快照。</p>
      </section>
    </main>
  );
}
