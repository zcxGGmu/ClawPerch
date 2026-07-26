export interface ReleaseReadinessGate {
  phase: number;
  label: string;
  command: string;
}

export interface ReleaseReadinessStatus {
  title: string;
  body: string;
  sourceLabel: string;
  latestGateLabel: string;
  gateCountLabel: string;
  gates: ReleaseReadinessGate[];
  blockedScopes: string[];
  redactionFlags: string[];
}

export const releaseReadiness: ReleaseReadinessStatus = {
  title: "发布就绪",
  body: "基于 Phase 16 安全门禁索引的只读摘要；仅展示静态 checked-in metadata。",
  sourceLabel: "来源 docs/release/clawperch-v5-safety-gate-index.json",
  latestGateLabel: "最新门禁 Phase 16",
  gateCountLabel: "安全门禁 9 项",
  gates: [
    {
      phase: 16,
      label: "Phase 16 / Safety gate index",
      command: "pnpm verify:phase16-safety-index-gate",
    },
    {
      phase: 15,
      label: "Phase 15 / Safety handoff freshness",
      command: "pnpm verify:phase15-safety-handoff-gate",
    },
    {
      phase: 14,
      label: "Phase 14 / Safety evidence chain",
      command: "pnpm verify:phase14-safety-chain-gate",
    },
    {
      phase: 13,
      label: "Phase 13 / CI safety refresh",
      command: "pnpm verify:phase13-ci-safety-refresh-gate",
    },
    {
      phase: 12,
      label: "Phase 12 / Safety manifest",
      command: "pnpm verify:phase12-safety-manifest-gate",
    },
    {
      phase: 11,
      label: "Phase 11 / Age retention",
      command: "pnpm verify:phase11-age-retention-gate",
    },
    {
      phase: 10,
      label: "Phase 10 / CI gate",
      command: "pnpm verify:phase10-ci-gate",
    },
    {
      phase: 9,
      label: "Phase 9 / Diagnostic retention",
      command: "pnpm verify:phase9-diagnostics-gate",
    },
    {
      phase: 8,
      label: "Phase 8 / Read-only real-source",
      command: "pnpm verify:phase8-release-gate",
    },
  ],
  blockedScopes: [
    "logs ingestion 阻止",
    "local-guarded mutations 阻止",
    "dangerous commands 阻止",
    "broad scanner access 阻止",
    "new retention behavior 阻止",
    "raw provider payload persistence 阻止",
    "raw command output retention 阻止",
    "CI artifact upload 阻止",
  ],
  redactionFlags: [
    "raw command output 未保留",
    "raw provider payload 未保留",
    "local paths 未保留",
    "prompts 未保留",
    "logs 未保留",
    "adapter stdout/stderr 未保留",
    "scanner file contents 未保留",
  ],
};
