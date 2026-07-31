import { invoke } from "@tauri-apps/api/core";
import {
  validateRuntimeSnapshot,
  type RuntimeSnapshot,
} from "@clawperch/runtime-contract";
import baseRuntimeSnapshot from "../fixtures/runtime/base-runtime-snapshot.json";

export type RuntimeSnapshotErrorCode =
  | "AdapterUnavailable"
  | "AdapterValidationFailed"
  | "CommandBlocked"
  | "CommandFailed"
  | "FixtureUnavailable"
  | "PrivacyBlocked"
  | "SourceConfigInvalid"
  | "SourceDegraded"
  | "StorageUnavailable"
  | "Unknown";

export interface RuntimeSnapshotError {
  code: RuntimeSnapshotErrorCode;
  message: string;
  source?: string;
  retryable: boolean;
  evidenceEventIds?: string[];
}

export type RuntimeSnapshotResult =
  | {
      ok: true;
      snapshot: RuntimeSnapshot;
      completedAt: string;
      requestId?: string;
    }
  | {
      ok: false;
      error: RuntimeSnapshotError;
      snapshot?: RuntimeSnapshot;
      completedAt: string;
      requestId?: string;
    };

export interface RuntimeSnapshotService {
  refresh(): Promise<RuntimeSnapshotResult>;
  getCached(): Promise<RuntimeSnapshotResult>;
}

export interface FixtureRuntimeSnapshotServiceOptions {
  fixture?: unknown;
  now?: () => string;
}

export interface IpcRuntimeSnapshotServiceOptions {
  now?: () => string;
}

type RuntimeSnapshotCommandName = "refresh_runtime_snapshot" | "get_runtime_snapshot";

const RUNTIME_ERROR_CODES = new Set<RuntimeSnapshotErrorCode>([
  "AdapterUnavailable",
  "AdapterValidationFailed",
  "CommandBlocked",
  "CommandFailed",
  "FixtureUnavailable",
  "PrivacyBlocked",
  "SourceConfigInvalid",
  "SourceDegraded",
  "StorageUnavailable",
  "Unknown",
]);

export function createFixtureRuntimeSnapshotService(
  options: FixtureRuntimeSnapshotServiceOptions = {},
): RuntimeSnapshotService {
  const fixture = options.fixture ?? baseRuntimeSnapshot;
  const now = options.now ?? (() => new Date().toISOString());
  let cachedSnapshot: RuntimeSnapshot | undefined;

  async function loadFixture(): Promise<RuntimeSnapshotResult> {
    const validation = validateRuntimeSnapshot(fixture);
    const completedAt = now();

    if (!validation.ok) {
      return {
        ok: false,
        error: {
          code: "AdapterValidationFailed",
          message: "Runtime Snapshot fixture validation failed",
          retryable: false,
        },
        completedAt,
      };
    }

    cachedSnapshot = validation.data;

    return {
      ok: true,
      snapshot: validation.data,
      completedAt,
    };
  }

  return {
    refresh: loadFixture,
    async getCached() {
      if (!cachedSnapshot) {
        return loadFixture();
      }

      return {
        ok: true,
        snapshot: cachedSnapshot,
        completedAt: now(),
      };
    },
  };
}

export function createIpcRuntimeSnapshotService(
  options: IpcRuntimeSnapshotServiceOptions = {},
): RuntimeSnapshotService {
  const now = options.now ?? (() => new Date().toISOString());

  async function callRuntimeCommand(commandName: RuntimeSnapshotCommandName) {
    try {
      const envelope = await invoke(commandName);
      return parseRuntimeSnapshotEnvelope(envelope, now);
    } catch {
      return {
        ok: false,
        error: {
          code: "Unknown",
          message: "Runtime Snapshot IPC refresh failed",
          retryable: true,
        },
        completedAt: now(),
      } satisfies RuntimeSnapshotResult;
    }
  }

  return {
    refresh: () => callRuntimeCommand("refresh_runtime_snapshot"),
    getCached: () => callRuntimeCommand("get_runtime_snapshot"),
  };
}

export function createRuntimeSnapshotService(): RuntimeSnapshotService {
  if (typeof window !== "undefined" && "__TAURI_INTERNALS__" in window) {
    return createIpcRuntimeSnapshotService();
  }

  return createFixtureRuntimeSnapshotService();
}

function parseRuntimeSnapshotEnvelope(
  envelope: unknown,
  now: () => string,
): RuntimeSnapshotResult {
  if (!isRecord(envelope)) {
    return unknownRuntimeSnapshotResult("Runtime Snapshot IPC response was malformed", now());
  }

  const completedAt = typeof envelope.completedAt === "string" ? envelope.completedAt : now();
  const requestId = typeof envelope.requestId === "string" ? envelope.requestId : undefined;

  if (envelope.ok === true) {
    const validation = validateRuntimeSnapshot(envelope.data);

    if (!validation.ok) {
      return {
        ok: false,
        error: {
          code: "AdapterValidationFailed",
          message: "Runtime Snapshot IPC response validation failed",
          retryable: true,
        },
        completedAt,
        requestId,
      };
    }

    return {
      ok: true,
      snapshot: validation.data,
      completedAt,
      requestId,
    };
  }

  const error = parseRuntimeError(envelope.error);
  const result: RuntimeSnapshotResult = {
    ok: false,
    error,
    completedAt,
    requestId,
  };

  if ("data" in envelope && envelope.data !== undefined && envelope.data !== null) {
    const validation = validateRuntimeSnapshot(envelope.data);

    if (validation.ok) {
      result.snapshot = validation.data;
    } else {
      result.error = {
        code: "AdapterValidationFailed",
        message: "Runtime Snapshot IPC response validation failed",
        retryable: true,
      };
    }
  }

  return result;
}

function parseRuntimeError(input: unknown): RuntimeSnapshotError {
  if (!isRecord(input)) {
    return {
      code: "Unknown",
      message: "Runtime Snapshot refresh failed",
      retryable: true,
    };
  }

  const rawCode = typeof input.code === "string" ? input.code : "Unknown";
  const code = RUNTIME_ERROR_CODES.has(rawCode as RuntimeSnapshotErrorCode)
    ? (rawCode as RuntimeSnapshotErrorCode)
    : "Unknown";
  const message =
    typeof input.message === "string" && input.message.trim()
      ? input.message
      : "Runtime Snapshot refresh failed";
  const source = typeof input.source === "string" ? input.source : undefined;
  const retryable = typeof input.retryable === "boolean" ? input.retryable : true;
  const evidenceEventIds = Array.isArray(input.evidenceEventIds)
    ? input.evidenceEventIds.filter((id): id is string => typeof id === "string")
    : undefined;

  return {
    code,
    message,
    source,
    retryable,
    evidenceEventIds,
  };
}

function unknownRuntimeSnapshotResult(message: string, completedAt: string): RuntimeSnapshotResult {
  return {
    ok: false,
    error: {
      code: "Unknown",
      message,
      retryable: true,
    },
    completedAt,
  };
}

function isRecord(input: unknown): input is Record<string, unknown> {
  return typeof input === "object" && input !== null && !Array.isArray(input);
}
