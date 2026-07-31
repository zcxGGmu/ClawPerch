import { invoke } from "@tauri-apps/api/core";
import type {
  RuntimeSnapshot,
  RuntimeMode,
  SourceHealthState,
  SourceProvider,
} from "@clawperch/runtime-contract";
import baseRuntimeSnapshot from "../fixtures/runtime/base-runtime-snapshot.json";

export interface SourceHealthHistoryEntry {
  runId: string;
  mode: RuntimeMode | string;
  status: string;
  provider: SourceProvider | string;
  state: SourceHealthState;
  label: string;
  reason?: string;
  errorCode?: string;
  sanitizedMessage?: string;
  startedAt: string;
  completedAt?: string;
}

export type SourceHealthHistoryResult =
  | {
      ok: true;
      history: SourceHealthHistoryEntry[];
      completedAt: string;
      requestId?: string;
    }
  | {
      ok: false;
      error: { message: string; retryable: boolean };
      completedAt: string;
      requestId?: string;
    };

export interface SourceHealthHistoryService {
  load(options?: { limit?: number }): Promise<SourceHealthHistoryResult>;
}

const SOURCE_HEALTH_STATES = new Set<SourceHealthState>([
  "healthy",
  "warn",
  "degraded",
  "offline",
  "unknown",
]);

export function createIpcSourceHealthHistoryService(
  now: () => string = () => new Date().toISOString(),
): SourceHealthHistoryService {
  return {
    async load(options = {}) {
      const limit = options.limit ?? 12;

      try {
        return parseSourceHealthHistoryEnvelope(
          await invoke("get_source_health_history", { limit }),
          now,
        );
      } catch {
        return {
          ok: false,
          error: {
            message: "Source health history IPC request failed",
            retryable: true,
          },
          completedAt: now(),
        };
      }
    },
  };
}

export function createFixtureSourceHealthHistoryService(
  options: { now?: () => string } = {},
): SourceHealthHistoryService {
  const now = options.now ?? (() => new Date().toISOString());

  return {
    async load(options = {}) {
      const snapshot = baseRuntimeSnapshot as RuntimeSnapshot;
      const limit = options.limit ?? 12;
      const completedAt = now();
      const history = Object.entries(snapshot.sourceHealth)
        .map(([provider, health]) => ({
          runId: snapshot.snapshotId ?? "fixture-current",
          mode: snapshot.mode ?? "fixture",
          status: health.state === "degraded" ? "degraded" : "ok",
          provider,
          state: isSourceHealthState(health.state) ? health.state : "unknown",
          label: sanitizeHistoryText(health.label),
          reason: typeof health.reason === "string" ? sanitizeHistoryText(health.reason) : undefined,
          sanitizedMessage: "fixture source health summary",
          startedAt: snapshot.updatedAt,
          completedAt,
        }))
        .slice(0, limit);

      return {
        ok: true,
        history,
        completedAt,
      };
    },
  };
}

export function createSourceHealthHistoryService(): SourceHealthHistoryService {
  if (typeof window !== "undefined" && "__TAURI_INTERNALS__" in window) {
    return createIpcSourceHealthHistoryService();
  }

  return createFixtureSourceHealthHistoryService();
}

export function sanitizeHistoryText(value: string): string {
  let sanitized = value;

  for (const marker of [
    privacyProbeMarker(["RAW", "PROMPT", "SHOULD", "NOT", "LEAK"]),
    privacyProbeMarker(["SECRET", "VALUE", "SHOULD", "NOT", "LEAK"]),
    privacyProbeMarker(["API", "KEY", "SHOULD", "NOT", "LEAK"]),
    privacyProbeMarker(["FULL", "COMMAND", "SHOULD", "NOT", "LEAK"]),
    privacyProbeMarker(["FULL", "LOG", "BODY", "SHOULD", "NOT", "LEAK"]),
    privacyProbeMarker(["UNAUTHORIZED", "FILE", "CONTENT", "SHOULD", "NOT", "LEAK"]),
  ]) {
    sanitized = sanitized.split(marker).join("[redacted]");
  }

  return sanitized.replace(/(?:\/Users|\/home|\/private)\/[^\s,;)]+/g, "[redacted local path]");
}

function privacyProbeMarker(parts: string[]): string {
  return parts.join("_");
}

function parseSourceHealthHistoryEnvelope(
  envelope: unknown,
  now: () => string,
): SourceHealthHistoryResult {
  if (!isRecord(envelope)) {
    return historyError("Source health history IPC response was malformed", now());
  }

  const completedAt = typeof envelope.completedAt === "string" ? envelope.completedAt : now();
  const requestId = typeof envelope.requestId === "string" ? envelope.requestId : undefined;

  if (envelope.ok !== true || !Array.isArray(envelope.data)) {
    return {
      ...historyError("Source health history request failed", completedAt),
      requestId,
    };
  }

  return {
    ok: true,
    history: envelope.data
      .map(parseSourceHealthHistoryEntry)
      .filter((entry): entry is SourceHealthHistoryEntry => Boolean(entry)),
    completedAt,
    requestId,
  };
}

function parseSourceHealthHistoryEntry(input: unknown): SourceHealthHistoryEntry | undefined {
  if (!isRecord(input)) {
    return undefined;
  }

  const runId = stringOrDefault(input.runId, "adapter-run-unknown");
  const provider = stringOrDefault(input.provider, "unknown");
  const state = isSourceHealthState(input.state) ? input.state : "unknown";
  const label = sanitizeHistoryText(stringOrDefault(input.label, provider));
  const startedAt = stringOrDefault(input.startedAt, "unknown");

  return {
    runId: sanitizeHistoryText(runId),
    mode: sanitizeHistoryText(stringOrDefault(input.mode, "fixture")),
    status: sanitizeHistoryText(stringOrDefault(input.status, "unknown")),
    provider: sanitizeHistoryText(provider),
    state,
    label,
    reason: optionalSanitizedText(input.reason),
    errorCode: optionalSanitizedText(input.errorCode),
    sanitizedMessage: optionalSanitizedText(input.sanitizedMessage),
    startedAt: sanitizeHistoryText(startedAt),
    completedAt: optionalSanitizedText(input.completedAt),
  };
}

function historyError(message: string, completedAt: string): SourceHealthHistoryResult {
  return {
    ok: false,
    error: { message, retryable: true },
    completedAt,
  };
}

function optionalSanitizedText(value: unknown): string | undefined {
  return typeof value === "string" && value.trim() ? sanitizeHistoryText(value) : undefined;
}

function stringOrDefault(value: unknown, fallback: string): string {
  return typeof value === "string" && value.trim() ? value : fallback;
}

function isSourceHealthState(value: unknown): value is SourceHealthState {
  return typeof value === "string" && SOURCE_HEALTH_STATES.has(value as SourceHealthState);
}

function isRecord(input: unknown): input is Record<string, unknown> {
  return typeof input === "object" && input !== null;
}
