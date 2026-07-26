import { invoke } from "@tauri-apps/api/core";

export type RuntimeMode = "fixture" | "local-readonly" | "local-guarded";
export type PrivacyMode = "strict";

export interface AppSettings {
  refreshIntervalSeconds: number;
  privacyMode: PrivacyMode;
  runtimeMode: RuntimeMode;
  snapshotRetentionCount: number;
  debugRetentionEnabled: boolean;
  diagnosticRetentionMaxAgeDays: number;
}

export type SettingsPatch = Partial<AppSettings>;

export type SettingsErrorCode =
  | "StorageUnavailable"
  | "ValidationFailed"
  | "PrivacyBlocked"
  | "Unknown";

export interface SettingsError {
  code: SettingsErrorCode;
  message: string;
  retryable: boolean;
}

export type SettingsResult =
  | {
      ok: true;
      settings: AppSettings;
      completedAt: string;
      requestId?: string;
    }
  | {
      ok: false;
      error: SettingsError;
      completedAt: string;
      requestId?: string;
    };

export type ClearSnapshotCacheResult =
  | {
      ok: true;
      clearedSnapshots: number;
      completedAt: string;
      requestId?: string;
    }
  | {
      ok: false;
      error: SettingsError;
      completedAt: string;
      requestId?: string;
    };

export interface SettingsService {
  load(): Promise<SettingsResult>;
  save(patch: SettingsPatch): Promise<SettingsResult>;
  resetToSafeDefaults(): Promise<SettingsResult>;
  clearSnapshotCache(): Promise<ClearSnapshotCacheResult>;
}

export const DEFAULT_APP_SETTINGS: AppSettings = {
  refreshIntervalSeconds: 60,
  privacyMode: "strict",
  runtimeMode: "fixture",
  snapshotRetentionCount: 25,
  debugRetentionEnabled: false,
  diagnosticRetentionMaxAgeDays: 30,
};

const SETTINGS_ERROR_CODES = new Set<SettingsErrorCode>([
  "StorageUnavailable",
  "ValidationFailed",
  "PrivacyBlocked",
  "Unknown",
]);
const BROWSER_SETTINGS_STORAGE_KEY = "clawperch.v5.fixture.settings";

export function createIpcSettingsService(now: () => string = () => new Date().toISOString()): SettingsService {
  return {
    async load() {
      return callSettingsCommand("get_settings", undefined, now);
    },
    async save(patch) {
      const validation = validateSettingsPatch(patch);

      if (!validation.ok) {
        return {
          ok: false,
          error: {
            code: "ValidationFailed",
            message: validation.message,
            retryable: false,
          },
          completedAt: now(),
        };
      }

      return callSettingsCommand("save_settings", { patch }, now);
    },
    async resetToSafeDefaults() {
      return callSettingsCommand("save_settings", { patch: DEFAULT_APP_SETTINGS }, now);
    },
    async clearSnapshotCache() {
      try {
        const envelope = await invoke("clear_snapshot_cache");
        return parseClearSnapshotCacheEnvelope(envelope, now);
      } catch {
        return unknownClearResult("Snapshot cache clear IPC failed", now());
      }
    },
  };
}

export function createSettingsService(): SettingsService {
  if (typeof window !== "undefined" && "__TAURI_INTERNALS__" in window) {
    return createIpcSettingsService();
  }

  const browserStorage = getBrowserStorage();

  if (browserStorage) {
    return createBrowserSettingsService(browserStorage);
  }

  return createMemorySettingsService();
}

export function createBrowserSettingsService(
  storage: Storage,
  now: () => string = () => new Date().toISOString(),
): SettingsService {
  return {
    async load() {
      return {
        ok: true,
        settings: readBrowserSettings(storage),
        completedAt: now(),
      };
    },
    async save(patch) {
      const validation = validateSettingsPatch(patch);

      if (!validation.ok) {
        return {
          ok: false,
          error: {
            code: "ValidationFailed",
            message: validation.message,
            retryable: false,
          },
          completedAt: now(),
        };
      }

      const settings = { ...readBrowserSettings(storage), ...patch };
      writeBrowserSettings(storage, settings);

      return {
        ok: true,
        settings,
        completedAt: now(),
      };
    },
    async resetToSafeDefaults() {
      writeBrowserSettings(storage, DEFAULT_APP_SETTINGS);
      return {
        ok: true,
        settings: DEFAULT_APP_SETTINGS,
        completedAt: now(),
      };
    },
    async clearSnapshotCache() {
      return {
        ok: true,
        clearedSnapshots: 0,
        completedAt: now(),
      };
    },
  };
}

export function createMemorySettingsService(initialSettings: AppSettings = DEFAULT_APP_SETTINGS): SettingsService {
  let settings = initialSettings;

  return {
    async load() {
      return {
        ok: true,
        settings,
        completedAt: new Date().toISOString(),
      };
    },
    async save(patch) {
      const validation = validateSettingsPatch(patch);

      if (!validation.ok) {
        return {
          ok: false,
          error: {
            code: "ValidationFailed",
            message: validation.message,
            retryable: false,
          },
          completedAt: new Date().toISOString(),
        };
      }

      settings = { ...settings, ...patch };

      return {
        ok: true,
        settings,
        completedAt: new Date().toISOString(),
      };
    },
    async resetToSafeDefaults() {
      settings = DEFAULT_APP_SETTINGS;
      return {
        ok: true,
        settings,
        completedAt: new Date().toISOString(),
      };
    },
    async clearSnapshotCache() {
      return {
        ok: true,
        clearedSnapshots: 0,
        completedAt: new Date().toISOString(),
      };
    },
  };
}

function readBrowserSettings(storage: Storage): AppSettings {
  let stored: string | null;

  try {
    stored = storage.getItem(BROWSER_SETTINGS_STORAGE_KEY);
  } catch {
    return DEFAULT_APP_SETTINGS;
  }

  if (!stored) {
    return DEFAULT_APP_SETTINGS;
  }

  try {
    const validation = validateAppSettings(JSON.parse(stored));
    return validation.ok ? validation.settings : DEFAULT_APP_SETTINGS;
  } catch {
    return DEFAULT_APP_SETTINGS;
  }
}

function writeBrowserSettings(storage: Storage, settings: AppSettings) {
  storage.setItem(BROWSER_SETTINGS_STORAGE_KEY, JSON.stringify(settings));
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

async function callSettingsCommand(
  commandName: "get_settings" | "save_settings",
  args: Record<string, unknown> | undefined,
  now: () => string,
): Promise<SettingsResult> {
  try {
    const envelope = args ? await invoke(commandName, args) : await invoke(commandName);
    return parseSettingsEnvelope(envelope, now);
  } catch {
    return {
      ok: false,
      error: {
        code: "Unknown",
        message: "Settings IPC request failed",
        retryable: true,
      },
      completedAt: now(),
    };
  }
}

function parseSettingsEnvelope(envelope: unknown, now: () => string): SettingsResult {
  if (!isRecord(envelope)) {
    return unknownSettingsResult("Settings IPC response was malformed", now());
  }

  const completedAt = typeof envelope.completedAt === "string" ? envelope.completedAt : now();
  const requestId = typeof envelope.requestId === "string" ? envelope.requestId : undefined;

  if (envelope.ok === true) {
    const validation = validateAppSettings(envelope.data);

    if (!validation.ok) {
      return {
        ok: false,
        error: {
          code: "ValidationFailed",
          message: "Settings IPC response validation failed",
          retryable: false,
        },
        completedAt,
        requestId,
      };
    }

    return {
      ok: true,
      settings: validation.settings,
      completedAt,
      requestId,
    };
  }

  return {
    ok: false,
    error: parseSettingsError(envelope.error),
    completedAt,
    requestId,
  };
}

function parseClearSnapshotCacheEnvelope(
  envelope: unknown,
  now: () => string,
): ClearSnapshotCacheResult {
  if (!isRecord(envelope)) {
    return unknownClearResult("Snapshot cache IPC response was malformed", now());
  }

  const completedAt = typeof envelope.completedAt === "string" ? envelope.completedAt : now();
  const requestId = typeof envelope.requestId === "string" ? envelope.requestId : undefined;

  if (envelope.ok === true && isRecord(envelope.data)) {
    return {
      ok: true,
      clearedSnapshots:
        typeof envelope.data.clearedSnapshots === "number" ? envelope.data.clearedSnapshots : 0,
      completedAt,
      requestId,
    };
  }

  return {
    ok: false,
    error: parseSettingsError(envelope.error),
    completedAt,
    requestId,
  };
}

function validateAppSettings(input: unknown):
  | { ok: true; settings: AppSettings }
  | { ok: false; message: string } {
  if (!isRecord(input)) {
    return { ok: false, message: "settings must be an object" };
  }

  const settings = input as Partial<AppSettings>;
  const patchValidation = validateSettingsPatch(settings);

  if (!patchValidation.ok) {
    return patchValidation;
  }

  if (
    typeof settings.refreshIntervalSeconds !== "number" ||
    settings.privacyMode !== "strict" ||
    !isRuntimeMode(settings.runtimeMode) ||
    typeof settings.snapshotRetentionCount !== "number" ||
    typeof settings.debugRetentionEnabled !== "boolean" ||
    typeof settings.diagnosticRetentionMaxAgeDays !== "number"
  ) {
    return { ok: false, message: "settings shape is invalid" };
  }

  return { ok: true, settings: settings as AppSettings };
}

function validateSettingsPatch(input: SettingsPatch): { ok: true } | { ok: false; message: string } {
  if (
    input.refreshIntervalSeconds !== undefined &&
    (!Number.isFinite(input.refreshIntervalSeconds) ||
      input.refreshIntervalSeconds < 15 ||
      input.refreshIntervalSeconds > 3600)
  ) {
    return { ok: false, message: "刷新间隔必须介于 15 到 3600 秒" };
  }

  if (input.privacyMode !== undefined && input.privacyMode !== "strict") {
    return { ok: false, message: "隐私模式必须保持 strict" };
  }

  if (input.runtimeMode !== undefined && !isRuntimeMode(input.runtimeMode)) {
    return { ok: false, message: "运行模式无效" };
  }

  if (
    input.snapshotRetentionCount !== undefined &&
    (!Number.isFinite(input.snapshotRetentionCount) ||
      input.snapshotRetentionCount < 1 ||
      input.snapshotRetentionCount > 100)
  ) {
    return { ok: false, message: "快照保留数量必须介于 1 到 100" };
  }

  if (
    input.diagnosticRetentionMaxAgeDays !== undefined &&
    (!Number.isInteger(input.diagnosticRetentionMaxAgeDays) ||
      input.diagnosticRetentionMaxAgeDays < 1 ||
      input.diagnosticRetentionMaxAgeDays > 365)
  ) {
    return { ok: false, message: "诊断最大保留天数必须介于 1 到 365" };
  }

  return { ok: true };
}

function parseSettingsError(input: unknown): SettingsError {
  if (!isRecord(input)) {
    return {
      code: "Unknown",
      message: "Settings request failed",
      retryable: true,
    };
  }

  const rawCode = typeof input.code === "string" ? input.code : "Unknown";
  const code = SETTINGS_ERROR_CODES.has(rawCode as SettingsErrorCode)
    ? (rawCode as SettingsErrorCode)
    : "Unknown";
  const message =
    typeof input.message === "string" && input.message.trim()
      ? input.message
      : "Settings request failed";

  return {
    code,
    message,
    retryable: typeof input.retryable === "boolean" ? input.retryable : true,
  };
}

function unknownSettingsResult(message: string, completedAt: string): SettingsResult {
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

function unknownClearResult(message: string, completedAt: string): ClearSnapshotCacheResult {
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

function isRuntimeMode(input: unknown): input is RuntimeMode {
  return input === "fixture" || input === "local-readonly" || input === "local-guarded";
}

function isRecord(input: unknown): input is Record<string, unknown> {
  return Boolean(input) && typeof input === "object" && !Array.isArray(input);
}
