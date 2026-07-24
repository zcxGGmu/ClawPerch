import schema from "../schema/runtime-snapshot-v2.schema.json";
import type {
  AgentStatus,
  CommandRiskLevel,
  CostThresholdState,
  RuntimeMode,
  RuntimeSnapshot,
  RuntimeSnapshotValidationResult,
  SourceHealthState,
  SourceProvider,
} from "./types";
import { RUNTIME_SNAPSHOT_SCHEMA_VERSION } from "./types";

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
