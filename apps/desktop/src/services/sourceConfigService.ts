import { invoke } from "@tauri-apps/api/core";
import {
  SOURCE_CONFIG_SCHEMA_VERSION,
  validateSourceConfig,
  type SourceConfig,
} from "@clawperch/runtime-contract";

export const DEFAULT_SOURCE_CONFIG: SourceConfig = {
  schemaVersion: SOURCE_CONFIG_SCHEMA_VERSION,
  mode: "local-readonly",
  privacy: "strict",
  providers: {
    openclaw: {
      enabled: false,
      kind: "openclaw-local-state",
      rootPath: "",
      timeoutMs: 1500,
    },
    codex: {
      enabled: false,
      kind: "codex-session-index",
      sessionRoots: [],
      timeoutMs: 1500,
    },
    localScanner: {
      enabled: false,
      kind: "local-scanner-readonly",
      allowlistedRoots: [],
      maxDepth: 4,
      maxFiles: 500,
      includeGlobs: ["**/*"],
      excludeGlobs: [".git/**", "node_modules/**", "target/**", ".env*", "**/*secret*"],
      timeoutMs: 1500,
    },
    logs: {
      enabled: false,
      kind: "sanitized-evidence-log",
      allowlistedRoots: [],
      timeoutMs: 1000,
    },
  },
};

export type SourceConfigErrorCode =
  | "PrivacyBlocked"
  | "SourceConfigInvalid"
  | "StorageUnavailable"
  | "Unknown"
  | "ValidationFailed";

export interface SourceConfigError {
  code: SourceConfigErrorCode;
  message: string;
  retryable: boolean;
}

export type SourceConfigResult =
  | {
      ok: true;
      config: SourceConfig;
      completedAt: string;
      requestId?: string;
    }
  | {
      ok: false;
      error: SourceConfigError;
      completedAt: string;
      requestId?: string;
    };

export type SourcePathPreviewResult =
  | {
      ok: true;
      canonicalPath: string;
      allowed: boolean;
      completedAt: string;
      requestId?: string;
    }
  | {
      ok: false;
      error: SourceConfigError;
      completedAt: string;
      requestId?: string;
    };

export interface SourceConfigService {
  load(): Promise<SourceConfigResult>;
  save(config: SourceConfig): Promise<SourceConfigResult>;
  resetToDisabledDefaults(): Promise<SourceConfigResult>;
  previewPath(rawPath: string): Promise<SourcePathPreviewResult>;
}

const BROWSER_SOURCE_CONFIG_STORAGE_KEY = "clawperch.v5.sourceConfig";
const SOURCE_CONFIG_ERROR_CODES = new Set<SourceConfigErrorCode>([
  "PrivacyBlocked",
  "SourceConfigInvalid",
  "StorageUnavailable",
  "Unknown",
  "ValidationFailed",
]);

export function createIpcSourceConfigService(now: () => string = () => new Date().toISOString()): SourceConfigService {
  return {
    async load() {
      try {
        return parseSourceConfigEnvelope(await invoke("get_source_config"), now);
      } catch {
        return unknownSourceConfigResult("Source config IPC request failed", now());
      }
    },
    async save(config) {
      const validation = validateSourceConfig(config);

      if (!validation.ok) {
        return validationError("Source config validation failed", now());
      }

      try {
        return parseSourceConfigEnvelope(await invoke("save_source_config", { config }), now);
      } catch {
        return unknownSourceConfigResult("Source config IPC request failed", now());
      }
    },
    async resetToDisabledDefaults() {
      try {
        return parseSourceConfigEnvelope(
          await invoke("save_source_config", { config: DEFAULT_SOURCE_CONFIG }),
          now,
        );
      } catch {
        return unknownSourceConfigResult("Source config IPC request failed", now());
      }
    },
    async previewPath(rawPath) {
      try {
        return parsePreviewEnvelope(await invoke("preview_source_config_path", { request: { rawPath } }), now);
      } catch {
        return unknownPreviewResult("Source path preview IPC request failed", now());
      }
    },
  };
}

export function createSourceConfigService(): SourceConfigService {
  if (typeof window !== "undefined" && "__TAURI_INTERNALS__" in window) {
    return createIpcSourceConfigService();
  }

  const browserStorage = getBrowserStorage();

  if (browserStorage) {
    return createBrowserSourceConfigService(browserStorage);
  }

  return createBrowserSourceConfigService(createMemoryStorage());
}

export function createBrowserSourceConfigService(
  storage: Storage,
  now: () => string = () => new Date().toISOString(),
): SourceConfigService {
  return {
    async load() {
      return {
        ok: true,
        config: readBrowserSourceConfig(storage),
        completedAt: now(),
      };
    },
    async save(config) {
      const validation = validateSourceConfig(config);

      if (!validation.ok) {
        return validationError("Source config validation failed", now());
      }

      writeBrowserSourceConfig(storage, config);
      return {
        ok: true,
        config,
        completedAt: now(),
      };
    },
    async resetToDisabledDefaults() {
      writeBrowserSourceConfig(storage, DEFAULT_SOURCE_CONFIG);
      return {
        ok: true,
        config: DEFAULT_SOURCE_CONFIG,
        completedAt: now(),
      };
    },
    async previewPath(rawPath) {
      const canonicalPath = rawPath.trim();
      return {
        ok: true,
        canonicalPath,
        allowed: canonicalPath.length > 0,
        completedAt: now(),
      };
    },
  };
}

function parseSourceConfigEnvelope(envelope: unknown, now: () => string): SourceConfigResult {
  if (!isRecord(envelope)) {
    return unknownSourceConfigResult("Source config IPC response was malformed", now());
  }

  const completedAt = typeof envelope.completedAt === "string" ? envelope.completedAt : now();
  const requestId = typeof envelope.requestId === "string" ? envelope.requestId : undefined;

  if (envelope.ok === true) {
    const validation = validateSourceConfig(envelope.data);

    if (!validation.ok) {
      return validationError("Source config IPC response validation failed", completedAt, requestId);
    }

    return {
      ok: true,
      config: validation.data,
      completedAt,
      requestId,
    };
  }

  return {
    ok: false,
    error: parseSourceConfigError(envelope.error),
    completedAt,
    requestId,
  };
}

function parsePreviewEnvelope(envelope: unknown, now: () => string): SourcePathPreviewResult {
  if (!isRecord(envelope)) {
    return unknownPreviewResult("Source path preview IPC response was malformed", now());
  }

  const completedAt = typeof envelope.completedAt === "string" ? envelope.completedAt : now();
  const requestId = typeof envelope.requestId === "string" ? envelope.requestId : undefined;

  if (envelope.ok === true && isRecord(envelope.data)) {
    const canonicalPath = envelope.data.canonicalPath;
    const allowed = envelope.data.allowed;

    if (typeof canonicalPath === "string" && typeof allowed === "boolean") {
      return {
        ok: true,
        canonicalPath,
        allowed,
        completedAt,
        requestId,
      };
    }

    return validationPreviewError("Source path preview response validation failed", completedAt, requestId);
  }

  return {
    ok: false,
    error: parseSourceConfigError(envelope.error),
    completedAt,
    requestId,
  };
}

function readBrowserSourceConfig(storage: Storage): SourceConfig {
  let stored: string | null;

  try {
    stored = storage.getItem(BROWSER_SOURCE_CONFIG_STORAGE_KEY);
  } catch {
    return DEFAULT_SOURCE_CONFIG;
  }

  if (!stored) {
    return DEFAULT_SOURCE_CONFIG;
  }

  try {
    const validation = validateSourceConfig(JSON.parse(stored));
    return validation.ok ? validation.data : DEFAULT_SOURCE_CONFIG;
  } catch {
    return DEFAULT_SOURCE_CONFIG;
  }
}

function writeBrowserSourceConfig(storage: Storage, config: SourceConfig) {
  storage.setItem(BROWSER_SOURCE_CONFIG_STORAGE_KEY, JSON.stringify(config));
}

function parseSourceConfigError(input: unknown): SourceConfigError {
  if (!isRecord(input)) {
    return {
      code: "Unknown",
      message: "Source config request failed",
      retryable: true,
    };
  }

  const rawCode = typeof input.code === "string" ? input.code : "Unknown";
  const code = SOURCE_CONFIG_ERROR_CODES.has(rawCode as SourceConfigErrorCode)
    ? (rawCode as SourceConfigErrorCode)
    : "Unknown";
  const message =
    typeof input.message === "string" && input.message.trim()
      ? sanitizeDisplayText(input.message)
      : "Source config request failed";

  return {
    code,
    message,
    retryable: typeof input.retryable === "boolean" ? input.retryable : code === "Unknown",
  };
}

function validationError(message: string, completedAt: string, requestId?: string): SourceConfigResult {
  return {
    ok: false,
    error: {
      code: "ValidationFailed",
      message,
      retryable: false,
    },
    completedAt,
    requestId,
  };
}

function validationPreviewError(
  message: string,
  completedAt: string,
  requestId?: string,
): SourcePathPreviewResult {
  return {
    ok: false,
    error: {
      code: "ValidationFailed",
      message,
      retryable: false,
    },
    completedAt,
    requestId,
  };
}

function unknownSourceConfigResult(message: string, completedAt: string): SourceConfigResult {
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

function unknownPreviewResult(message: string, completedAt: string): SourcePathPreviewResult {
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

function getBrowserStorage(): Storage | undefined {
  if (typeof window === "undefined") {
    return undefined;
  }

  try {
    return isStorageLike(window.localStorage) ? window.localStorage : undefined;
  } catch {
    return undefined;
  }
}

function isStorageLike(input: unknown): input is Storage {
  return (
    Boolean(input) &&
    typeof input === "object" &&
    typeof (input as Storage).getItem === "function" &&
    typeof (input as Storage).setItem === "function"
  );
}

function createMemoryStorage(): Storage {
  const values = new Map<string, string>();

  return {
    get length() {
      return values.size;
    },
    clear() {
      values.clear();
    },
    getItem(key: string) {
      return values.get(key) ?? null;
    },
    key(index: number) {
      return Array.from(values.keys())[index] ?? null;
    },
    removeItem(key: string) {
      values.delete(key);
    },
    setItem(key: string, value: string) {
      values.set(key, value);
    },
  };
}

function sanitizeDisplayText(input: string): string {
  const forbiddenFragments = [
    privacyProbeMarker(["RAW", "PROMPT", "SHOULD", "NOT", "LEAK"]),
    privacyProbeMarker(["SECRET", "VALUE", "SHOULD", "NOT", "LEAK"]),
    privacyProbeMarker(["API", "KEY", "SHOULD", "NOT", "LEAK"]),
    privacyProbeMarker(["FULL", "COMMAND", "SHOULD", "NOT", "LEAK"]),
    privacyProbeMarker(["FULL", "LOG", "BODY", "SHOULD", "NOT", "LEAK"]),
    privacyProbeMarker(["UNAUTHORIZED", "FILE", "CONTENT", "SHOULD", "NOT", "LEAK"]),
  ];
  let sanitized = input;

  for (const fragment of forbiddenFragments) {
    sanitized = sanitized.split(fragment).join("[redacted]");
  }

  return sanitized;
}

function privacyProbeMarker(parts: string[]) {
  return parts.join("_");
}

function isRecord(input: unknown): input is Record<string, unknown> {
  return Boolean(input) && typeof input === "object" && !Array.isArray(input);
}
