export const RUNTIME_SNAPSHOT_SCHEMA_VERSION = "clawperch.agent-runtime-state.v2" as const;

export type RuntimeSnapshotSchemaVersion = typeof RUNTIME_SNAPSHOT_SCHEMA_VERSION;

export type RuntimeMode = "fixture" | "local-readonly" | "local-guarded";

export type AgentStatus =
  | "blocked"
  | "failed"
  | "running"
  | "recovering"
  | "offline"
  | "idle";

export type CommandRiskLevel = "safe" | "guarded" | "dangerous";

export type SourceProvider = "openclaw" | "codex" | "localScanner" | "logs";

export type SourceHealthState = "healthy" | "warn" | "degraded" | "offline" | "unknown";

export type CostThresholdState = "normal" | "healthy" | "warn" | "risk" | "critical";

export interface RuntimeSnapshot {
  schemaVersion: RuntimeSnapshotSchemaVersion;
  snapshotId?: string;
  mode?: RuntimeMode;
  updatedAt: string;
  purpose?: string;
  refreshPolicy: Record<string, unknown>;
  privacyMode: RuntimePrivacyMode;
  sourceHealth: Record<SourceProvider, RuntimeSourceHealth>;
  statusDefinitions: RuntimeStatusDefinition[];
  agents: RuntimeAgent[];
  tasks: RuntimeTask[];
  events: RuntimeEvent[];
  commandTemplates: RuntimeCommandTemplate[];
  costSummary: RuntimeCostSummary;
  governanceSignals: RuntimeGovernanceSignal[];
  scenarioPresets?: RuntimeScenarioPreset[];
  interactionRules?: string[];
}

export interface RuntimePrivacyMode {
  hideRawPrompt: boolean;
  hideSecrets: boolean;
  hideFullCommand: boolean;
  visibleEvidence: "summaries-only" | string;
}

export interface RuntimeSourceHealth {
  state: SourceHealthState;
  label: string;
  latencyMs?: number;
  reason?: string;
}

export interface RuntimeStatusDefinition {
  status: AgentStatus | string;
  label: string;
  sortRank: number;
  colorToken?: string;
  defaultAction?: string;
}

export interface RuntimeAgent {
  id: string;
  name: string;
  provider: string;
  status: AgentStatus | string;
  statusReason?: string;
  currentTaskId?: string;
  heartbeat: RuntimeHeartbeat;
  workspace?: string;
  capabilities?: string[];
  runtime?: Record<string, unknown>;
  spend?: Record<string, unknown>;
  lastEventId?: string;
  allowedActionIds?: string[];
}

export interface RuntimeHeartbeat {
  lastSeenAt: string;
  secondsAgo: number;
  stale: boolean;
  offline: boolean;
}

export interface RuntimeTask {
  id: string;
  title: string;
  state: string;
  priority?: string;
  ownerAgentId?: string;
  queue?: string;
  phase?: string;
  blockedReason?: string;
  requiresApproval?: boolean;
  evidenceEventIds?: string[];
  nextActionId?: string;
}

export interface RuntimeEvent {
  id: string;
  type: string;
  severity: string;
  timestamp: string;
  actorId?: string;
  targetType?: string;
  targetId?: string;
  summary: string;
  evidence?: string;
}

export interface RuntimeCommandTemplate {
  id: string;
  label: string;
  targetKind: string;
  riskLevel: CommandRiskLevel | string;
  requiresApproval: boolean;
  expectedTransition: string;
  rollbackActionId: string | null;
  copy: string;
  enabled?: boolean;
  executable?: boolean;
  canExecute?: boolean;
}

export interface RuntimeCostSummary {
  tokensToday: number;
  costUsdToday: number;
  thresholdUsd: number;
  thresholdState: CostThresholdState | string;
  riskReason?: string;
}

export interface RuntimeGovernanceSignal {
  state: string;
  title: string;
  body: string;
}

export interface RuntimeScenarioPreset {
  id: string;
  label: string;
  agentCount: number;
  intent: string;
}

export type RuntimeSnapshotValidationResult =
  | {
      ok: true;
      data: RuntimeSnapshot;
    }
  | {
      ok: false;
      errors: string[];
    };

export const SOURCE_CONFIG_SCHEMA_VERSION = "clawperch.source-config.v1" as const;

export type SourceConfigSchemaVersion = typeof SOURCE_CONFIG_SCHEMA_VERSION;
export type SourceConfigMode = RuntimeMode;
export type SourceConfigPrivacy = "strict";

export type SourceConfigProviderKind =
  | "openclaw-local-state"
  | "codex-session-index"
  | "local-scanner-readonly"
  | "sanitized-evidence-log"
  | "openclaw-fixture"
  | "codex-fixture"
  | "local-scanner-fixture"
  | "logs-fixture";

export interface SourceConfig {
  schemaVersion: SourceConfigSchemaVersion;
  mode: SourceConfigMode;
  privacy: SourceConfigPrivacy;
  providers: {
    openclaw: OpenClawSourceConfig;
    codex: CodexSourceConfig;
    localScanner: LocalScannerSourceConfig;
    logs: LogsSourceConfig;
  };
}

export interface OpenClawSourceConfig {
  enabled: boolean;
  kind: "openclaw-local-state" | "openclaw-fixture";
  rootPath?: string;
  path?: string;
  timeoutMs: number;
}

export interface CodexSourceConfig {
  enabled: boolean;
  kind: "codex-session-index" | "codex-fixture";
  sessionRoots?: string[];
  path?: string;
  timeoutMs: number;
}

export interface LocalScannerSourceConfig {
  enabled: boolean;
  kind: "local-scanner-readonly" | "local-scanner-fixture";
  allowlistedRoots?: string[];
  path?: string;
  maxDepth: number;
  maxFiles: number;
  includeGlobs: string[];
  excludeGlobs: string[];
  timeoutMs: number;
}

export interface LogsSourceConfig {
  enabled: boolean;
  kind: "sanitized-evidence-log" | "logs-fixture";
  allowlistedRoots?: string[];
  path?: string;
  timeoutMs: number;
}

export type SourceConfigValidationResult =
  | {
      ok: true;
      data: SourceConfig;
    }
  | {
      ok: false;
      errors: string[];
    };
