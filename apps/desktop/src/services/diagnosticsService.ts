import { invoke } from "@tauri-apps/api/core";

export type RawPayloadRetention = "blocked";

export interface DiagnosticRetentionStatus {
  debugRetentionEnabled: boolean;
  snapshotRetentionCount: number;
  diagnosticRetentionMaxAgeDays: number;
  retainedSnapshots: number;
  retainedAdapterRuns: number;
  adapterRunRetentionCount: number;
  rawPayloadRetention: RawPayloadRetention;
  oldestRetainedSnapshotAt?: string;
  oldestRetainedAdapterRunAt?: string;
}

export type DiagnosticsResult =
  | {
      ok: true;
      status: DiagnosticRetentionStatus;
      completedAt: string;
      requestId?: string;
    }
  | {
      ok: false;
      error: { message: string; retryable: boolean };
      completedAt: string;
      requestId?: string;
    };

export interface DiagnosticsService {
  loadRetentionStatus(): Promise<DiagnosticsResult>;
}

export const DEFAULT_DIAGNOSTIC_RETENTION_STATUS: DiagnosticRetentionStatus = {
  debugRetentionEnabled: false,
  snapshotRetentionCount: 25,
  diagnosticRetentionMaxAgeDays: 30,
  retainedSnapshots: 1,
  retainedAdapterRuns: 1,
  adapterRunRetentionCount: 25,
  rawPayloadRetention: "blocked",
};

export function createIpcDiagnosticsService(
  now: () => string = () => new Date().toISOString(),
): DiagnosticsService {
  return {
    async loadRetentionStatus() {
      try {
        const envelope = await invoke("get_diagnostic_retention_status");
        return parseDiagnosticRetentionEnvelope(envelope, now);
      } catch {
        return diagnosticsError("Diagnostic retention IPC request failed", now(), true);
      }
    },
  };
}

export function createFixtureDiagnosticsService(
  options: { now?: () => string; status?: DiagnosticRetentionStatus } = {},
): DiagnosticsService {
  const now = options.now ?? (() => new Date().toISOString());
  const status = options.status ?? DEFAULT_DIAGNOSTIC_RETENTION_STATUS;

  return {
    async loadRetentionStatus() {
      return {
        ok: true,
        status,
        completedAt: now(),
      };
    },
  };
}

export function createDiagnosticsService(): DiagnosticsService {
  if (typeof window !== "undefined" && "__TAURI_INTERNALS__" in window) {
    return createIpcDiagnosticsService();
  }

  return createFixtureDiagnosticsService();
}

function parseDiagnosticRetentionEnvelope(
  envelope: unknown,
  now: () => string,
): DiagnosticsResult {
  if (!isRecord(envelope)) {
    return diagnosticsError("Diagnostic retention IPC response was malformed", now(), true);
  }

  const completedAt = typeof envelope.completedAt === "string" ? envelope.completedAt : now();
  const requestId = typeof envelope.requestId === "string" ? envelope.requestId : undefined;

  if (envelope.ok === true) {
    const status = parseDiagnosticRetentionStatus(envelope.data);

    if (!status) {
      return {
        ...diagnosticsError(
          "Diagnostic retention IPC response validation failed",
          completedAt,
          false,
        ),
        requestId,
      };
    }

    return { ok: true, status, completedAt, requestId };
  }

  return {
    ...diagnosticsError("Diagnostic retention request failed", completedAt, true),
    requestId,
  };
}

function parseDiagnosticRetentionStatus(input: unknown): DiagnosticRetentionStatus | undefined {
  if (!isRecord(input)) {
    return undefined;
  }

  const status = input as Partial<DiagnosticRetentionStatus>;
  if (
    typeof status.debugRetentionEnabled !== "boolean" ||
    !isCount(status.snapshotRetentionCount) ||
    !isRetentionAge(status.diagnosticRetentionMaxAgeDays) ||
    !isCount(status.retainedSnapshots) ||
    !isCount(status.retainedAdapterRuns) ||
    !isCount(status.adapterRunRetentionCount) ||
    status.rawPayloadRetention !== "blocked" ||
    !isOptionalString(status.oldestRetainedSnapshotAt) ||
    !isOptionalString(status.oldestRetainedAdapterRunAt)
  ) {
    return undefined;
  }

  return status as DiagnosticRetentionStatus;
}

function diagnosticsError(
  message: string,
  completedAt: string,
  retryable: boolean,
): DiagnosticsResult {
  return {
    ok: false,
    error: { message, retryable },
    completedAt,
  };
}

function isCount(value: unknown): value is number {
  return typeof value === "number" && Number.isInteger(value) && value >= 0;
}

function isRetentionAge(value: unknown): value is number {
  return typeof value === "number" && Number.isInteger(value) && value >= 1 && value <= 365;
}

function isOptionalString(value: unknown): value is string | undefined {
  return value === undefined || typeof value === "string";
}

function isRecord(input: unknown): input is Record<string, unknown> {
  return Boolean(input) && typeof input === "object" && !Array.isArray(input);
}
