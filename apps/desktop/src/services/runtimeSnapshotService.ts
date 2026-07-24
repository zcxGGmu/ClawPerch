import {
  validateRuntimeSnapshot,
  type RuntimeSnapshot,
} from "@clawperch/runtime-contract";
import baseRuntimeSnapshot from "../fixtures/runtime/base-runtime-snapshot.json";

export type RuntimeSnapshotErrorCode =
  | "AdapterValidationFailed"
  | "FixtureUnavailable"
  | "SourceDegraded"
  | "Unknown";

export interface RuntimeSnapshotError {
  code: RuntimeSnapshotErrorCode;
  message: string;
  retryable: boolean;
}

export type RuntimeSnapshotResult =
  | {
      ok: true;
      snapshot: RuntimeSnapshot;
      completedAt: string;
    }
  | {
      ok: false;
      error: RuntimeSnapshotError;
      completedAt: string;
    };

export interface RuntimeSnapshotService {
  refresh(): Promise<RuntimeSnapshotResult>;
  getCached(): Promise<RuntimeSnapshotResult>;
}

export interface FixtureRuntimeSnapshotServiceOptions {
  fixture?: unknown;
  now?: () => string;
}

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
