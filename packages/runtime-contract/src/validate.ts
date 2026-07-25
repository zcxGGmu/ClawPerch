import schema from "../schema/runtime-snapshot-v2.schema.json";
import type {
  AgentStatus,
  CommandRiskLevel,
  CostThresholdState,
  RuntimeMode,
  RuntimeSnapshot,
  RuntimeSnapshotValidationResult,
  SourceConfig,
  SourceConfigValidationResult,
  SourceHealthState,
  SourceProvider,
} from "./types";
import { RUNTIME_SNAPSHOT_SCHEMA_VERSION, SOURCE_CONFIG_SCHEMA_VERSION } from "./types";

const RUNTIME_MODES = new Set<RuntimeMode>(["fixture", "local-readonly", "local-guarded"]);
const SOURCE_PROVIDERS: SourceProvider[] = ["openclaw", "codex", "localScanner", "logs"];
const SOURCE_HEALTH_STATES = new Set<SourceHealthState>([
  "healthy",
  "warn",
  "degraded",
  "offline",
  "unknown",
]);
const AGENT_STATUSES = new Set<AgentStatus>([
  "blocked",
  "failed",
  "running",
  "recovering",
  "offline",
  "idle",
]);
const COMMAND_RISK_LEVELS = new Set<CommandRiskLevel>(["safe", "guarded", "dangerous"]);
const COST_THRESHOLD_STATES = new Set<CostThresholdState>([
  "normal",
  "healthy",
  "warn",
  "risk",
  "critical",
]);
const FORBIDDEN_SOURCE_CONFIG_MARKERS = [
  privacyProbeMarker(["RAW", "PROMPT", "SHOULD", "NOT", "LEAK"]),
  privacyProbeMarker(["SECRET", "VALUE", "SHOULD", "NOT", "LEAK"]),
  privacyProbeMarker(["API", "KEY", "SHOULD", "NOT", "LEAK"]),
  privacyProbeMarker(["FULL", "COMMAND", "SHOULD", "NOT", "LEAK"]),
  privacyProbeMarker(["FULL", "LOG", "BODY", "SHOULD", "NOT", "LEAK"]),
  privacyProbeMarker(["UNAUTHORIZED", "FILE", "CONTENT", "SHOULD", "NOT", "LEAK"]),
  "secret=",
  "api_key",
];

type JsonRecord = Record<string, unknown>;

export function validateRuntimeSnapshot(input: unknown): RuntimeSnapshotValidationResult {
  const errors: string[] = [];

  if (!isRecord(input)) {
    return { ok: false, errors: ["snapshot must be an object"] };
  }

  validateRequiredRootFields(input, errors);
  validateRootSemantics(input, errors);
  const statusSet = validateStatusDefinitions(input.statusDefinitions, errors);
  validatePrivacyMode(input.privacyMode, errors);
  validateSourceHealth(input.sourceHealth, errors);
  validateAgents(input.agents, statusSet, errors);
  validateEvents(input.events, errors);
  validateCommandTemplates(input.commandTemplates, input.mode, errors);
  validateCostSummary(input.costSummary, errors);
  validateArrayField(input.tasks, "tasks", errors);
  validateArrayField(input.governanceSignals, "governanceSignals", errors);

  return errors.length === 0
    ? { ok: true, data: input as unknown as RuntimeSnapshot }
    : { ok: false, errors };
}

export function validateSourceConfig(input: unknown): SourceConfigValidationResult {
  const errors: string[] = [];

  if (!isRecord(input)) {
    return { ok: false, errors: ["source config must be an object"] };
  }

  if (input.schemaVersion !== SOURCE_CONFIG_SCHEMA_VERSION) {
    errors.push("unsupported source config schemaVersion");
  }

  if (!RUNTIME_MODES.has(String(input.mode) as RuntimeMode)) {
    errors.push("invalid source config mode");
  }

  if (input.privacy !== "strict") {
    errors.push("source config privacy must be strict");
  }

  if (!isRecord(input.providers)) {
    errors.push("source config providers must be an object");
  } else {
    validateOpenClawConfig(input.providers.openclaw, errors);
    validateCodexConfig(input.providers.codex, errors);
    validateLocalScannerConfig(input.providers.localScanner, errors);
    validateLogsConfig(input.providers.logs, errors);
  }

  validateNoForbiddenSourceConfigMarkers(input, errors);

  return errors.length === 0
    ? { ok: true, data: input as unknown as SourceConfig }
    : { ok: false, errors };
}

function validateOpenClawConfig(input: unknown, errors: string[]) {
  if (!isRecord(input)) {
    errors.push("providers.openclaw must be an object");
    return;
  }

  validateEnabledFlag("providers.openclaw.enabled", input.enabled, errors);
  if (input.kind !== "openclaw-local-state" && input.kind !== "openclaw-fixture") {
    errors.push("providers.openclaw.kind is invalid");
  }
  validateTimeout("providers.openclaw.timeoutMs", input.timeoutMs, errors);

  if (input.enabled === true && input.kind === "openclaw-local-state" && !isNonEmptyString(input.rootPath)) {
    errors.push("enabled OpenClaw provider requires rootPath");
  }
}

function validateCodexConfig(input: unknown, errors: string[]) {
  if (!isRecord(input)) {
    errors.push("providers.codex must be an object");
    return;
  }

  validateEnabledFlag("providers.codex.enabled", input.enabled, errors);
  if (input.kind !== "codex-session-index" && input.kind !== "codex-fixture") {
    errors.push("providers.codex.kind is invalid");
  }
  validateTimeout("providers.codex.timeoutMs", input.timeoutMs, errors);

  if (input.enabled === true && input.kind === "codex-session-index" && !isNonEmptyStringArray(input.sessionRoots)) {
    errors.push("enabled Codex provider requires sessionRoots");
  }
}

function validateLocalScannerConfig(input: unknown, errors: string[]) {
  if (!isRecord(input)) {
    errors.push("providers.localScanner must be an object");
    return;
  }

  validateEnabledFlag("providers.localScanner.enabled", input.enabled, errors);
  if (input.kind !== "local-scanner-readonly" && input.kind !== "local-scanner-fixture") {
    errors.push("providers.localScanner.kind is invalid");
  }
  validateTimeout("providers.localScanner.timeoutMs", input.timeoutMs, errors);

  if (!Number.isInteger(input.maxDepth) || Number(input.maxDepth) < 1 || Number(input.maxDepth) > 8) {
    errors.push("providers.localScanner.maxDepth must be between 1 and 8");
  }

  if (!Number.isInteger(input.maxFiles) || Number(input.maxFiles) < 1 || Number(input.maxFiles) > 5000) {
    errors.push("providers.localScanner.maxFiles must be between 1 and 5000");
  }

  if (!isStringArray(input.includeGlobs)) {
    errors.push("providers.localScanner.includeGlobs must be an array of strings");
  }

  if (!isStringArray(input.excludeGlobs)) {
    errors.push("providers.localScanner.excludeGlobs must be an array of strings");
  }

  if (
    input.enabled === true &&
    input.kind === "local-scanner-readonly" &&
    !isNonEmptyStringArray(input.allowlistedRoots)
  ) {
    errors.push("enabled local scanner provider requires allowlistedRoots");
  }
}

function validateLogsConfig(input: unknown, errors: string[]) {
  if (!isRecord(input)) {
    errors.push("providers.logs must be an object");
    return;
  }

  validateEnabledFlag("providers.logs.enabled", input.enabled, errors);
  if (input.kind !== "sanitized-evidence-log" && input.kind !== "logs-fixture") {
    errors.push("providers.logs.kind is invalid");
  }
  validateTimeout("providers.logs.timeoutMs", input.timeoutMs, errors);

  if (
    input.enabled === true &&
    input.kind === "sanitized-evidence-log" &&
    !isNonEmptyStringArray(input.allowlistedRoots)
  ) {
    errors.push("enabled logs provider requires allowlistedRoots");
  }
}

function validateEnabledFlag(label: string, value: unknown, errors: string[]) {
  if (typeof value !== "boolean") {
    errors.push(`${label} must be boolean`);
  }
}

function validateTimeout(label: string, value: unknown, errors: string[]) {
  if (!Number.isInteger(value) || Number(value) < 100 || Number(value) > 10000) {
    errors.push(`${label} must be between 100 and 10000`);
  }
}

function validateNoForbiddenSourceConfigMarkers(input: unknown, errors: string[]) {
  const serialized = safeStringify(input);
  if (!serialized) {
    errors.push("source config could not be serialized for privacy validation");
    return;
  }

  const normalized = serialized.toLowerCase();
  if (
    FORBIDDEN_SOURCE_CONFIG_MARKERS.some(
      (marker) => serialized.includes(marker) || normalized.includes(marker.toLowerCase()),
    )
  ) {
    errors.push("source config contains forbidden sensitive marker");
  }
}

function privacyProbeMarker(parts: string[]) {
  return parts.join("_");
}

function validateRequiredRootFields(snapshot: JsonRecord, errors: string[]) {
  for (const key of schema.required) {
    if (!(key in snapshot)) {
      errors.push(`missing required field: ${key}`);
    }
  }
}

function validateRootSemantics(snapshot: JsonRecord, errors: string[]) {
  if (snapshot.schemaVersion !== RUNTIME_SNAPSHOT_SCHEMA_VERSION) {
    errors.push("unsupported schemaVersion");
  }

  if ("mode" in snapshot && !RUNTIME_MODES.has(String(snapshot.mode) as RuntimeMode)) {
    errors.push("invalid mode");
  }

  if ("snapshotId" in snapshot && !isNonEmptyString(snapshot.snapshotId)) {
    errors.push("snapshotId must be a non-empty string when present");
  }

  if (!isNonEmptyString(snapshot.updatedAt)) {
    errors.push("updatedAt must be a non-empty string");
  }

  if (!isRecord(snapshot.refreshPolicy)) {
    errors.push("refreshPolicy must be an object");
  }
}

function validateStatusDefinitions(input: unknown, errors: string[]): Set<string> {
  const statusSet = new Set<string>();

  if (!Array.isArray(input) || input.length === 0) {
    errors.push("statusDefinitions must be a non-empty array");
    return new Set(AGENT_STATUSES);
  }

  input.forEach((definition, index) => {
    if (!isRecord(definition)) {
      errors.push(`statusDefinitions[${index}] must be an object`);
      return;
    }

    if (!isNonEmptyString(definition.status)) {
      errors.push(`statusDefinitions[${index}].status must be a non-empty string`);
    } else {
      statusSet.add(definition.status);
      if (!AGENT_STATUSES.has(definition.status as AgentStatus)) {
        errors.push(`statusDefinitions[${index}].status is not a supported Agent status`);
      }
    }

    if (!Number.isFinite(definition.sortRank)) {
      errors.push(`statusDefinitions[${index}].sortRank must be a number`);
    }
  });

  return statusSet;
}

function validatePrivacyMode(input: unknown, errors: string[]) {
  if (!isRecord(input)) {
    errors.push("privacyMode must be an object");
    return;
  }

  for (const key of ["hideRawPrompt", "hideSecrets", "hideFullCommand"] as const) {
    if (input[key] !== true) {
      errors.push(`privacyMode.${key} must be true`);
    }
  }

  if (input.visibleEvidence !== "summaries-only") {
    errors.push("privacyMode.visibleEvidence must be summaries-only");
  }
}

function validateSourceHealth(input: unknown, errors: string[]) {
  if (!isRecord(input)) {
    errors.push("sourceHealth must be an object");
    return;
  }

  for (const provider of SOURCE_PROVIDERS) {
    const health = input[provider];
    if (!isRecord(health)) {
      errors.push(`sourceHealth.${provider} is required`);
      continue;
    }

    if (!SOURCE_HEALTH_STATES.has(String(health.state) as SourceHealthState)) {
      errors.push(`sourceHealth.${provider}.state is invalid`);
    }

    if (!isNonEmptyString(health.label)) {
      errors.push(`sourceHealth.${provider}.label must be a non-empty string`);
    }
  }
}

function validateAgents(input: unknown, statusSet: Set<string>, errors: string[]) {
  if (!Array.isArray(input) || input.length === 0) {
    errors.push("agents must be a non-empty array");
    return;
  }

  input.forEach((agent, index) => {
    if (!isRecord(agent)) {
      errors.push(`agents[${index}] must be an object`);
      return;
    }

    if (!isNonEmptyString(agent.id)) {
      errors.push(`agents[${index}].id must be a non-empty string`);
    }

    if (!isNonEmptyString(agent.name)) {
      errors.push(`agents[${index}].name must be a non-empty string`);
    }

    if (!isNonEmptyString(agent.status) || !statusSet.has(agent.status)) {
      errors.push(`agents[${index}].status is not defined in statusDefinitions`);
    }

    validateHeartbeat(agent.heartbeat, index, errors);
  });
}

function validateHeartbeat(input: unknown, agentIndex: number, errors: string[]) {
  if (!isRecord(input)) {
    errors.push(`agents[${agentIndex}].heartbeat must be an object`);
    return;
  }

  if (!isNonEmptyString(input.lastSeenAt)) {
    errors.push(`agents[${agentIndex}].heartbeat.lastSeenAt must be a non-empty string`);
  }

  if (!Number.isFinite(input.secondsAgo)) {
    errors.push(`agents[${agentIndex}].heartbeat.secondsAgo must be a number`);
  }

  if (typeof input.stale !== "boolean") {
    errors.push(`agents[${agentIndex}].heartbeat.stale must be boolean`);
  }

  if (typeof input.offline !== "boolean") {
    errors.push(`agents[${agentIndex}].heartbeat.offline must be boolean`);
  }
}

function validateEvents(input: unknown, errors: string[]) {
  if (!Array.isArray(input)) {
    errors.push("events must be an array");
    return;
  }

  input.forEach((event, index) => {
    if (!isRecord(event)) {
      errors.push(`events[${index}] must be an object`);
      return;
    }

    if (!isNonEmptyString(event.id)) {
      errors.push(`events[${index}].id must be a non-empty string`);
    }

    if (!isNonEmptyString(event.summary)) {
      errors.push(`events[${index}].summary must be a non-empty string`);
    }
  });
}

function validateCommandTemplates(input: unknown, mode: unknown, errors: string[]) {
  if (!Array.isArray(input)) {
    errors.push("commandTemplates must be an array");
    return;
  }

  input.forEach((command, index) => {
    if (!isRecord(command)) {
      errors.push(`commandTemplates[${index}] must be an object`);
      return;
    }

    if (!isNonEmptyString(command.id)) {
      errors.push(`commandTemplates[${index}].id must be a non-empty string`);
    }

    if (!COMMAND_RISK_LEVELS.has(String(command.riskLevel) as CommandRiskLevel)) {
      errors.push(`commandTemplates[${index}].riskLevel is invalid`);
    }

    if (typeof command.requiresApproval !== "boolean") {
      errors.push(`commandTemplates[${index}].requiresApproval must be boolean`);
    }

    const isDangerous = command.riskLevel === "dangerous";
    const isExecutable =
      command.enabled === true || command.executable === true || command.canExecute === true;

    if ((mode === undefined || mode === "fixture") && isDangerous && isExecutable) {
      errors.push(`commandTemplates[${index}] dangerous command cannot be executable in fixture mode`);
    }
  });
}

function validateCostSummary(input: unknown, errors: string[]) {
  if (!isRecord(input)) {
    errors.push("costSummary must be an object");
    return;
  }

  for (const key of ["tokensToday", "costUsdToday", "thresholdUsd"] as const) {
    if (!Number.isFinite(input[key])) {
      errors.push(`costSummary.${key} must be a number`);
    }
  }

  if (!COST_THRESHOLD_STATES.has(String(input.thresholdState) as CostThresholdState)) {
    errors.push("costSummary.thresholdState is invalid");
  }
}

function validateArrayField(input: unknown, fieldName: string, errors: string[]) {
  if (!Array.isArray(input)) {
    errors.push(`${fieldName} must be an array`);
  }
}

function isRecord(value: unknown): value is JsonRecord {
  return Boolean(value) && typeof value === "object" && !Array.isArray(value);
}

function isNonEmptyString(value: unknown): value is string {
  return typeof value === "string" && value.trim().length > 0;
}

function isStringArray(value: unknown): value is string[] {
  return Array.isArray(value) && value.every((item) => typeof item === "string");
}

function isNonEmptyStringArray(value: unknown): value is string[] {
  return Array.isArray(value) && value.length > 0 && value.every(isNonEmptyString);
}

function safeStringify(value: unknown): string | undefined {
  try {
    return JSON.stringify(value);
  } catch {
    return undefined;
  }
}
