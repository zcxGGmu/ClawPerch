# ClawPerch V5 Phase 8 Source Config Contract and Persistence Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add the Phase 8 source-config v1 contract, SQLite persistence, allowlist validation, Settings integration, disabled-provider semantics, privacy red tests, fixture deterministic regression, and Command Broker dangerous-block regression without enabling real OpenClaw, Codex, local scanner, log, guarded mutation, or dangerous command execution.

**Architecture:** The shared `@clawperch/runtime-contract` package owns the TypeScript source-config schema, types, and frontend validator. Tauri/Rust owns authoritative SQLite persistence, path normalization, allowlist validation, and typed IPC commands. The Python Runtime Adapter accepts source-config v1 for deterministic local-readonly disabled-provider regression while preserving fixture-mode behavior and keeping raw provider payloads inside the adapter process.

**Tech Stack:** TypeScript + Vitest, React Testing Library, Rust + Tauri + rusqlite + cargo tests, Python + pytest, Playwright fixture journeys, existing sensitive-marker scanner.

---

## File Structure

- Create: `packages/runtime-contract/schema/source-config-v1.schema.json`
  - JSON schema for `clawperch.source-config.v1`.
- Modify: `packages/runtime-contract/src/types.ts`
  - Add source-config constants, provider config types, validation result types.
- Modify: `packages/runtime-contract/src/validate.ts`
  - Add `validateSourceConfig` and helper checks for mode, privacy, provider kinds, path fields, scan budgets, and forbidden marker strings.
- Modify: `packages/runtime-contract/src/index.ts`
  - Export source-config types and validator.
- Create: `packages/runtime-contract/tests/source-config-schema.test.ts`
  - Contract tests for valid disabled defaults, enabled provider path requirements, invalid privacy/mode/kind, scan budgets, and forbidden markers.
- Create: `apps/desktop/src-tauri/src/storage/source_config.rs`
  - Rust source-config model, SQLite row mapping, save/load helpers, path normalization, and allowlist validation.
- Modify: `apps/desktop/src-tauri/src/storage/mod.rs`
  - Export source-config types and `SqliteStorage` methods.
- Modify: `apps/desktop/src-tauri/src/storage/migrations.rs`
  - Keep existing `source_configs` table shape; add indexes only if tests prove lookup order needs them.
- Create: `apps/desktop/src-tauri/tests/source_config_storage.rs`
  - Rust storage tests for default disabled config, round trip, rejected sensitive markers, invalid paths, symlink escape, and failed-write atomicity.
- Create: `apps/desktop/src-tauri/src/commands/source_config.rs`
  - Tauri commands for load, save, and path preview.
- Modify: `apps/desktop/src-tauri/src/commands/mod.rs`
  - Register source-config command module.
- Modify: `apps/desktop/src-tauri/src/lib.rs`
  - Add source-config IPC commands to the Tauri invoke handler.
- Create: `apps/desktop/src-tauri/tests/source_config_command.rs`
  - Command-envelope tests for successful read/write, invalid config, path preview, and sanitized errors.
- Create: `apps/desktop/src/services/sourceConfigService.ts`
  - Frontend IPC/browser-memory service for source config.
- Create: `apps/desktop/src/services/sourceConfigService.test.ts`
  - Frontend service tests for IPC parsing, invalid envelope rejection, save/preview calls, safe defaults reset, and browser fallback.
- Modify: `apps/desktop/src/features/settings/SettingsPanel.tsx`
  - Integrate source-config service with provider toggles, path preview, scan budget controls, disabled-provider copy, and reset behavior.
- Modify: `apps/desktop/src/features/settings/SettingsPanel.test.tsx`
  - Add UI tests for disabled defaults, enable-without-path rejection, previewed canonical paths, scanner budgets, and fixture-safe reset.
- Modify: `packages/runtime-adapter/py/clawperch_adapter/providers.py`
  - Accept source-config v1, keep fixture provider requirements in fixture mode, allow disabled providers in local-readonly mode, and validate allowed provider kinds.
- Modify: `packages/runtime-adapter/py/clawperch_adapter/map_snapshot.py`
  - Render disabled providers as `sourceHealth` state `unknown` without payload contribution while keeping valid snapshots when other enabled sources supply data.
- Modify: `packages/runtime-adapter/py/tests/test_runtime_adapter.py`
  - Add source-config v1 local-readonly disabled-provider, privacy red, allowlist, and fixture determinism tests.
- Modify: `apps/desktop/src-tauri/tests/command_broker.rs`
  - Add local-readonly/local-guarded dangerous command regression tests.
- Modify: `apps/desktop/src/services/commandService.test.ts`
  - Add frontend regression proving `execute_shell_command` remains blocked and no shell string is constructed.
- Modify: `tasks/todo.md`
  - Track the plan checkpoint and future implementation checklist.
- Modify: `tasks/clawperch-v5-development-checklist.md`
  - Mark the implementation-plan checkpoint and keep Phase 8 implementation items open.
- Modify: `tasks/next-startup-prompt.md`
  - Refresh the next-startup handoff prompt after the plan checkpoint.

## Scope Guardrails

- Do not add real OpenClaw, Codex, local scanner, or logs provider readers in this checkpoint.
- Do not add shell command construction in React, Rust, or Python adapter code.
- Do not enable `local-guarded` mutations; it remains a settings value only.
- Do not enable `execute_shell_command`; preview and execute paths must keep returning blocked results.
- Do not persist raw prompts, full commands, full log bodies, API keys, tokens, raw file contents, raw provider payloads, or sensitive local paths.
- Keep fixture mode deterministic; saved real-source config must not alter fixture output.

### Task 1: Shared Source Config v1 Contract

**Files:**
- Create: `packages/runtime-contract/schema/source-config-v1.schema.json`
- Modify: `packages/runtime-contract/src/types.ts`
- Modify: `packages/runtime-contract/src/validate.ts`
- Modify: `packages/runtime-contract/src/index.ts`
- Test: `packages/runtime-contract/tests/source-config-schema.test.ts`

- [ ] **Step 1: Write failing source-config contract tests**

Add `packages/runtime-contract/tests/source-config-schema.test.ts`:

```ts
import { describe, expect, it } from "vitest";
import {
  SOURCE_CONFIG_SCHEMA_VERSION,
  validateSourceConfig,
  type SourceConfig,
} from "../src";

function disabledConfig(): SourceConfig {
  return {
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
}

describe("Source Config v1 contract", () => {
  it("accepts the disabled local-readonly default", () => {
    expect(validateSourceConfig(disabledConfig()).ok).toBe(true);
  });

  it("rejects non-strict privacy", () => {
    const config = disabledConfig();
    config.privacy = "debug" as SourceConfig["privacy"];
    expect(validateSourceConfig(config)).toMatchObject({ ok: false });
  });

  it("rejects enabled OpenClaw without a root path", () => {
    const config = disabledConfig();
    config.providers.openclaw.enabled = true;
    expect(validateSourceConfig(config)).toMatchObject({ ok: false });
  });

  it("rejects local scanner budgets outside Phase 8 bounds", () => {
    const config = disabledConfig();
    config.providers.localScanner.maxDepth = 0;
    config.providers.localScanner.maxFiles = 5001;
    expect(validateSourceConfig(config)).toMatchObject({ ok: false });
  });

  it("rejects forbidden marker strings anywhere in source config", () => {
    const config = disabledConfig();
    config.providers.codex.sessionRoots = ["/tmp/API_KEY_SHOULD_NOT_LEAK"];
    expect(validateSourceConfig(config)).toMatchObject({ ok: false });
  });
});
```

- [ ] **Step 2: Run the contract test and confirm it fails**

Run:

```bash
pnpm --filter @clawperch/runtime-contract test -- --run source-config
```

Expected: FAIL because `validateSourceConfig`, `SOURCE_CONFIG_SCHEMA_VERSION`, and `SourceConfig` are not exported.

- [ ] **Step 3: Add the TypeScript contract types**

Append to `packages/runtime-contract/src/types.ts`:

```ts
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
  | { ok: true; data: SourceConfig }
  | { ok: false; errors: string[] };
```

- [ ] **Step 4: Add the source-config validator**

Append to `packages/runtime-contract/src/validate.ts`:

```ts
import {
  SOURCE_CONFIG_SCHEMA_VERSION,
  type SourceConfig,
  type SourceConfigValidationResult,
} from "./types";

const SOURCE_CONFIG_PROVIDERS = ["openclaw", "codex", "localScanner", "logs"] as const;
const FORBIDDEN_SOURCE_CONFIG_MARKERS = [
  "RAW_PROMPT_SHOULD_NOT_LEAK",
  "SECRET_VALUE_SHOULD_NOT_LEAK",
  "API_KEY_SHOULD_NOT_LEAK",
  "FULL_COMMAND_SHOULD_NOT_LEAK",
  "FULL_LOG_BODY_SHOULD_NOT_LEAK",
  "UNAUTHORIZED_FILE_CONTENT_SHOULD_NOT_LEAK",
  "secret=",
  "api_key",
];

export function validateSourceConfig(input: unknown): SourceConfigValidationResult {
  const errors: string[] = [];

  if (!isRecord(input)) {
    return { ok: false, errors: ["source config must be an object"] };
  }

  if (input.schemaVersion !== SOURCE_CONFIG_SCHEMA_VERSION) {
    errors.push("unsupported source config schemaVersion");
  }
  if (!["fixture", "local-readonly", "local-guarded"].includes(String(input.mode))) {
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

  const serialized = JSON.stringify(input);
  for (const marker of FORBIDDEN_SOURCE_CONFIG_MARKERS) {
    if (serialized.includes(marker)) {
      errors.push("source config contains forbidden sensitive marker");
      break;
    }
  }

  return errors.length === 0
    ? { ok: true, data: input as SourceConfig }
    : { ok: false, errors };
}

function validateOpenClawConfig(input: unknown, errors: string[]) {
  if (!isRecord(input)) {
    errors.push("providers.openclaw must be an object");
    return;
  }
  if (input.kind !== "openclaw-local-state" && input.kind !== "openclaw-fixture") {
    errors.push("providers.openclaw.kind is invalid");
  }
  validateTimeout("providers.openclaw.timeoutMs", input.timeoutMs, errors);
  if (input.enabled === true && input.kind === "openclaw-local-state" && !nonEmptyString(input.rootPath)) {
    errors.push("enabled OpenClaw provider requires rootPath");
  }
}

function validateCodexConfig(input: unknown, errors: string[]) {
  if (!isRecord(input)) {
    errors.push("providers.codex must be an object");
    return;
  }
  if (input.kind !== "codex-session-index" && input.kind !== "codex-fixture") {
    errors.push("providers.codex.kind is invalid");
  }
  validateTimeout("providers.codex.timeoutMs", input.timeoutMs, errors);
  if (input.enabled === true && input.kind === "codex-session-index" && !nonEmptyStringArray(input.sessionRoots)) {
    errors.push("enabled Codex provider requires sessionRoots");
  }
}

function validateLocalScannerConfig(input: unknown, errors: string[]) {
  if (!isRecord(input)) {
    errors.push("providers.localScanner must be an object");
    return;
  }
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
  if (!Array.isArray(input.includeGlobs) || !Array.isArray(input.excludeGlobs)) {
    errors.push("providers.localScanner includeGlobs and excludeGlobs must be arrays");
  }
  if (input.enabled === true && input.kind === "local-scanner-readonly" && !nonEmptyStringArray(input.allowlistedRoots)) {
    errors.push("enabled local scanner provider requires allowlistedRoots");
  }
}

function validateLogsConfig(input: unknown, errors: string[]) {
  if (!isRecord(input)) {
    errors.push("providers.logs must be an object");
    return;
  }
  if (input.kind !== "sanitized-evidence-log" && input.kind !== "logs-fixture") {
    errors.push("providers.logs.kind is invalid");
  }
  validateTimeout("providers.logs.timeoutMs", input.timeoutMs, errors);
}

function validateTimeout(label: string, value: unknown, errors: string[]) {
  if (!Number.isInteger(value) || Number(value) < 100 || Number(value) > 10000) {
    errors.push(`${label} must be between 100 and 10000`);
  }
}

function nonEmptyString(value: unknown): value is string {
  return typeof value === "string" && value.trim().length > 0;
}

function nonEmptyStringArray(value: unknown): value is string[] {
  return Array.isArray(value) && value.length > 0 && value.every(nonEmptyString);
}
```

- [ ] **Step 5: Export the validator and types**

Modify `packages/runtime-contract/src/index.ts`:

```ts
export { validateRuntimeSnapshot, validateSourceConfig } from "./validate";
export {
  RUNTIME_SNAPSHOT_SCHEMA_VERSION,
  SOURCE_CONFIG_SCHEMA_VERSION,
} from "./types";
export type {
  AgentStatus,
  CodexSourceConfig,
  CommandRiskLevel,
  LogsSourceConfig,
  LocalScannerSourceConfig,
  OpenClawSourceConfig,
  RuntimeAgent,
  RuntimeCommandTemplate,
  RuntimeCostSummary,
  RuntimeEvent,
  RuntimeGovernanceSignal,
  RuntimeHeartbeat,
  RuntimeMode,
  RuntimePrivacyMode,
  RuntimeScenarioPreset,
  RuntimeSnapshot,
  RuntimeSnapshotSchemaVersion,
  RuntimeSnapshotValidationResult,
  RuntimeSourceHealth,
  RuntimeStatusDefinition,
  RuntimeTask,
  SourceConfig,
  SourceConfigMode,
  SourceConfigPrivacy,
  SourceConfigProviderKind,
  SourceConfigSchemaVersion,
  SourceConfigValidationResult,
  SourceHealthState,
  SourceProvider,
} from "./types";
```

- [ ] **Step 6: Run focused contract verification**

Run:

```bash
pnpm --filter @clawperch/runtime-contract test -- --run source-config
pnpm --filter @clawperch/runtime-contract typecheck
```

Expected: PASS.

- [ ] **Step 7: Commit Task 1**

Run:

```bash
git add packages/runtime-contract
git commit -m "feat: 添加 source config 共享契约"
```

### Task 2: SQLite Source Config Storage and Allowlist Validation

**Files:**
- Create: `apps/desktop/src-tauri/src/storage/source_config.rs`
- Modify: `apps/desktop/src-tauri/src/storage/mod.rs`
- Test: `apps/desktop/src-tauri/tests/source_config_storage.rs`

- [ ] **Step 1: Write failing storage tests**

Create `apps/desktop/src-tauri/tests/source_config_storage.rs`:

```rust
use clawperch_desktop::storage::{
    RuntimeMode, SourceConfig, SourceProviderName, SqliteStorage, StorageErrorCode,
};
use std::fs;

fn migrated_storage() -> (tempfile::TempDir, SqliteStorage) {
    let temp_dir = tempfile::tempdir().expect("temp dir should be available");
    let storage = SqliteStorage::open(temp_dir.path().join("clawperch-source-config.sqlite3"))
        .expect("SQLite storage should open");
    storage.run_migrations().expect("initial migrations should run");
    (temp_dir, storage)
}

#[test]
fn missing_source_config_loads_disabled_local_readonly_defaults() {
    let (_temp_dir, storage) = migrated_storage();

    let config = storage.load_source_config().expect("default source config should load");

    assert_eq!(config.schema_version, "clawperch.source-config.v1");
    assert_eq!(config.mode, RuntimeMode::LocalReadonly);
    assert_eq!(config.privacy, "strict");
    assert!(!config.providers.openclaw.enabled);
    assert!(!config.providers.codex.enabled);
    assert!(!config.providers.local_scanner.enabled);
    assert!(!config.providers.logs.enabled);
}

#[test]
fn source_config_round_trips_provider_rows() {
    let (temp_dir, storage) = migrated_storage();
    let openclaw_root = temp_dir.path().join("openclaw-state");
    fs::create_dir_all(&openclaw_root).unwrap();
    let mut config = SourceConfig::disabled_default();
    config.providers.openclaw.enabled = true;
    config.providers.openclaw.root_path = openclaw_root.to_string_lossy().to_string();

    storage.save_source_config(&config).expect("valid source config should persist");

    let loaded = storage.load_source_config().expect("persisted source config should load");
    assert!(loaded.providers.openclaw.enabled);
    assert_eq!(loaded.providers.openclaw.root_path, openclaw_root.canonicalize().unwrap().to_string_lossy());
    assert_eq!(loaded.enabled_providers(), vec![SourceProviderName::OpenClaw]);
}

#[test]
fn enabled_provider_rejects_broad_home_or_root_paths() {
    let (_temp_dir, storage) = migrated_storage();
    let mut config = SourceConfig::disabled_default();
    config.providers.local_scanner.enabled = true;
    config.providers.local_scanner.allowlisted_roots = vec!["/".to_string()];

    let error = storage
        .save_source_config(&config)
        .expect_err("root path should be rejected");

    assert_eq!(error.code(), StorageErrorCode::SourceConfigInvalid);
}

#[test]
fn symlink_escape_is_rejected_for_enabled_provider() {
    let (temp_dir, storage) = migrated_storage();
    let allowed = temp_dir.path().join("allowed");
    let outside = temp_dir.path().join("outside");
    fs::create_dir_all(&allowed).unwrap();
    fs::create_dir_all(&outside).unwrap();
    let escape = allowed.join("escape");
    #[cfg(unix)]
    std::os::unix::fs::symlink(&outside, &escape).unwrap();

    let mut config = SourceConfig::disabled_default();
    config.providers.codex.enabled = true;
    config.providers.codex.session_roots = vec![escape.to_string_lossy().to_string()];

    let error = storage
        .save_source_config(&config)
        .expect_err("symlink escape should be rejected");

    assert_eq!(error.code(), StorageErrorCode::SourceConfigInvalid);
}

#[test]
fn forbidden_markers_are_rejected_before_sqlite_write() {
    let (_temp_dir, storage) = migrated_storage();
    let mut config = SourceConfig::disabled_default();
    config.providers.openclaw.enabled = true;
    config.providers.openclaw.root_path = "/tmp/SECRET_VALUE_SHOULD_NOT_LEAK".to_string();

    let error = storage
        .save_source_config(&config)
        .expect_err("sensitive source config should be rejected");

    assert_eq!(error.code(), StorageErrorCode::SensitiveDataBlocked);
    assert!(storage.load_source_config().unwrap().enabled_providers().is_empty());
}
```

- [ ] **Step 2: Run storage tests and confirm failure**

Run:

```bash
cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml source_config_storage
```

Expected: FAIL because `source_config` storage types and methods do not exist.

- [ ] **Step 3: Implement Rust source-config model**

Create `apps/desktop/src-tauri/src/storage/source_config.rs` with these public types and methods:

```rust
use rusqlite::{params, Connection};
use serde::{Deserialize, Serialize};
use std::path::{Path, PathBuf};
use time::format_description::well_known::Rfc3339;
use time::OffsetDateTime;

use super::{
    unavailable, validate_no_forbidden_markers, RuntimeMode, StorageError, StorageErrorCode,
    StorageResult,
};

pub const SOURCE_CONFIG_SCHEMA_VERSION: &str = "clawperch.source-config.v1";

#[derive(Clone, Debug, PartialEq, Eq, Serialize, Deserialize)]
#[serde(rename_all = "camelCase")]
pub struct SourceConfig {
    pub schema_version: String,
    pub mode: RuntimeMode,
    pub privacy: String,
    pub providers: SourceConfigProviders,
}

#[derive(Clone, Debug, PartialEq, Eq, Serialize, Deserialize)]
#[serde(rename_all = "camelCase")]
pub struct SourceConfigProviders {
    pub openclaw: OpenClawSourceConfig,
    pub codex: CodexSourceConfig,
    #[serde(rename = "localScanner")]
    pub local_scanner: LocalScannerSourceConfig,
    pub logs: LogsSourceConfig,
}

#[derive(Clone, Debug, PartialEq, Eq, Serialize, Deserialize)]
#[serde(rename_all = "camelCase")]
pub struct OpenClawSourceConfig {
    pub enabled: bool,
    pub kind: String,
    pub root_path: String,
    pub timeout_ms: u64,
}

#[derive(Clone, Debug, PartialEq, Eq, Serialize, Deserialize)]
#[serde(rename_all = "camelCase")]
pub struct CodexSourceConfig {
    pub enabled: bool,
    pub kind: String,
    pub session_roots: Vec<String>,
    pub timeout_ms: u64,
}

#[derive(Clone, Debug, PartialEq, Eq, Serialize, Deserialize)]
#[serde(rename_all = "camelCase")]
pub struct LocalScannerSourceConfig {
    pub enabled: bool,
    pub kind: String,
    pub allowlisted_roots: Vec<String>,
    pub max_depth: u64,
    pub max_files: u64,
    pub include_globs: Vec<String>,
    pub exclude_globs: Vec<String>,
    pub timeout_ms: u64,
}

#[derive(Clone, Debug, PartialEq, Eq, Serialize, Deserialize)]
#[serde(rename_all = "camelCase")]
pub struct LogsSourceConfig {
    pub enabled: bool,
    pub kind: String,
    pub allowlisted_roots: Vec<String>,
    pub timeout_ms: u64,
}

#[derive(Clone, Debug, PartialEq, Eq)]
pub enum SourceProviderName {
    OpenClaw,
    Codex,
    LocalScanner,
    Logs,
}
```

- [ ] **Step 4: Implement defaults and validation helpers**

Add these methods in the same file:

```rust
impl SourceConfig {
    pub fn disabled_default() -> Self {
        Self {
            schema_version: SOURCE_CONFIG_SCHEMA_VERSION.to_string(),
            mode: RuntimeMode::LocalReadonly,
            privacy: "strict".to_string(),
            providers: SourceConfigProviders {
                openclaw: OpenClawSourceConfig {
                    enabled: false,
                    kind: "openclaw-local-state".to_string(),
                    root_path: String::new(),
                    timeout_ms: 1500,
                },
                codex: CodexSourceConfig {
                    enabled: false,
                    kind: "codex-session-index".to_string(),
                    session_roots: Vec::new(),
                    timeout_ms: 1500,
                },
                local_scanner: LocalScannerSourceConfig {
                    enabled: false,
                    kind: "local-scanner-readonly".to_string(),
                    allowlisted_roots: Vec::new(),
                    max_depth: 4,
                    max_files: 500,
                    include_globs: vec!["**/*".to_string()],
                    exclude_globs: vec![
                        ".git/**".to_string(),
                        "node_modules/**".to_string(),
                        "target/**".to_string(),
                        ".env*".to_string(),
                        "**/*secret*".to_string(),
                    ],
                    timeout_ms: 1500,
                },
                logs: LogsSourceConfig {
                    enabled: false,
                    kind: "sanitized-evidence-log".to_string(),
                    allowlisted_roots: Vec::new(),
                    timeout_ms: 1000,
                },
            },
        }
    }

    pub fn enabled_providers(&self) -> Vec<SourceProviderName> {
        let mut providers = Vec::new();
        if self.providers.openclaw.enabled {
            providers.push(SourceProviderName::OpenClaw);
        }
        if self.providers.codex.enabled {
            providers.push(SourceProviderName::Codex);
        }
        if self.providers.local_scanner.enabled {
            providers.push(SourceProviderName::LocalScanner);
        }
        if self.providers.logs.enabled {
            providers.push(SourceProviderName::Logs);
        }
        providers
    }
}

pub fn validate_source_config(config: &mut SourceConfig) -> StorageResult<()> {
    let serialized = serde_json::to_string(config).map_err(|error| {
        StorageError::new(
            StorageErrorCode::SourceConfigInvalid,
            format!("Source config serialization failed: {error}"),
        )
    })?;
    validate_no_forbidden_markers(&serialized)?;

    if config.schema_version != SOURCE_CONFIG_SCHEMA_VERSION {
        return Err(source_config_invalid("unsupported source config schemaVersion"));
    }
    if config.privacy != "strict" {
        return Err(source_config_invalid("source config privacy must remain strict"));
    }

    validate_timeout(config.providers.openclaw.timeout_ms, "openclaw.timeoutMs")?;
    validate_timeout(config.providers.codex.timeout_ms, "codex.timeoutMs")?;
    validate_timeout(config.providers.local_scanner.timeout_ms, "localScanner.timeoutMs")?;
    validate_timeout(config.providers.logs.timeout_ms, "logs.timeoutMs")?;

    if config.providers.openclaw.enabled {
        config.providers.openclaw.root_path = canonical_allowed_root(&config.providers.openclaw.root_path)?;
    }
    if config.providers.codex.enabled {
        config.providers.codex.session_roots =
            canonical_allowed_roots(&config.providers.codex.session_roots)?;
    }
    if config.providers.local_scanner.enabled {
        validate_scan_budget(config.providers.local_scanner.max_depth, config.providers.local_scanner.max_files)?;
        config.providers.local_scanner.allowlisted_roots =
            canonical_allowed_roots(&config.providers.local_scanner.allowlisted_roots)?;
    }
    if config.providers.logs.enabled {
        config.providers.logs.allowlisted_roots =
            canonical_allowed_roots(&config.providers.logs.allowlisted_roots)?;
    }

    Ok(())
}
```

- [ ] **Step 5: Implement SQLite load/save using existing `source_configs`**

Add these functions in `source_config.rs`:

```rust
pub fn load_source_config(connection: &Connection) -> StorageResult<SourceConfig> {
    let mut config = SourceConfig::disabled_default();
    let mut statement = connection
        .prepare("SELECT provider, enabled, config_json FROM source_configs ORDER BY provider")
        .map_err(unavailable)?;
    let rows = statement
        .query_map([], |row| {
            Ok((
                row.get::<_, String>(0)?,
                row.get::<_, i64>(1)? == 1,
                row.get::<_, String>(2)?,
            ))
        })
        .map_err(unavailable)?;

    for row in rows {
        let (provider, enabled, config_json) = row.map_err(unavailable)?;
        validate_no_forbidden_markers(&config_json)?;
        match provider.as_str() {
            "openclaw" => {
                config.providers.openclaw = serde_json::from_str(&config_json).map_err(json_invalid)?;
                config.providers.openclaw.enabled = enabled;
            }
            "codex" => {
                config.providers.codex = serde_json::from_str(&config_json).map_err(json_invalid)?;
                config.providers.codex.enabled = enabled;
            }
            "localScanner" => {
                config.providers.local_scanner = serde_json::from_str(&config_json).map_err(json_invalid)?;
                config.providers.local_scanner.enabled = enabled;
            }
            "logs" => {
                config.providers.logs = serde_json::from_str(&config_json).map_err(json_invalid)?;
                config.providers.logs.enabled = enabled;
            }
            _ => return Err(source_config_invalid("stored source config has unknown provider")),
        }
    }

    validate_source_config(&mut config)?;
    Ok(config)
}

pub fn save_source_config(connection: &Connection, input: &SourceConfig) -> StorageResult<()> {
    let mut config = input.clone();
    validate_source_config(&mut config)?;
    let updated_at = now();
    let tx = connection.unchecked_transaction().map_err(unavailable)?;
    tx.execute("DELETE FROM source_configs", []).map_err(unavailable)?;
    insert_provider(&tx, "openclaw", config.providers.openclaw.enabled, &config.providers.openclaw, &updated_at)?;
    insert_provider(&tx, "codex", config.providers.codex.enabled, &config.providers.codex, &updated_at)?;
    insert_provider(&tx, "localScanner", config.providers.local_scanner.enabled, &config.providers.local_scanner, &updated_at)?;
    insert_provider(&tx, "logs", config.providers.logs.enabled, &config.providers.logs, &updated_at)?;
    tx.commit().map_err(unavailable)?;
    Ok(())
}
```

- [ ] **Step 6: Export storage methods**

Modify `apps/desktop/src-tauri/src/storage/mod.rs`:

```rust
pub mod source_config;

pub use source_config::{
    CodexSourceConfig, LocalScannerSourceConfig, LogsSourceConfig, OpenClawSourceConfig,
    SourceConfig, SourceConfigProviders, SourceProviderName, SOURCE_CONFIG_SCHEMA_VERSION,
};
```

Add methods to `impl SqliteStorage`:

```rust
pub fn load_source_config(&self) -> StorageResult<SourceConfig> {
    let connection = self.connection()?;
    source_config::load_source_config(&connection)
}

pub fn save_source_config(&self, config: &SourceConfig) -> StorageResult<()> {
    let connection = self.connection()?;
    source_config::save_source_config(&connection, config)
}
```

Add `SourceConfigInvalid` to `StorageErrorCode`:

```rust
SourceConfigInvalid,
```

- [ ] **Step 7: Run storage verification**

Run:

```bash
cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml source_config_storage
cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml storage_migrations
```

Expected: PASS.

- [ ] **Step 8: Commit Task 2**

Run:

```bash
git add apps/desktop/src-tauri/src/storage apps/desktop/src-tauri/tests/source_config_storage.rs
git commit -m "feat: 持久化 source config 并校验 allowlist"
```

### Task 3: Tauri Source Config Commands

**Files:**
- Create: `apps/desktop/src-tauri/src/commands/source_config.rs`
- Modify: `apps/desktop/src-tauri/src/commands/mod.rs`
- Modify: `apps/desktop/src-tauri/src/lib.rs`
- Test: `apps/desktop/src-tauri/tests/source_config_command.rs`

- [ ] **Step 1: Write failing command tests**

Create `apps/desktop/src-tauri/tests/source_config_command.rs`:

```rust
use clawperch_desktop::commands::settings::LocalStorageState;
use clawperch_desktop::commands::source_config::{
    get_source_config_with_storage, preview_source_config_path_with_storage,
    save_source_config_with_storage, SourcePathPreviewRequest,
};
use clawperch_desktop::runtime_error::RuntimeErrorCode;
use clawperch_desktop::storage::{SourceConfig, SqliteStorage};
use std::fs;

fn state_storage() -> (tempfile::TempDir, SqliteStorage) {
    let temp_dir = tempfile::tempdir().expect("temp dir should be available");
    let storage = SqliteStorage::open(temp_dir.path().join("clawperch-source-config-command.sqlite3"))
        .expect("SQLite storage should open");
    storage.run_migrations().unwrap();
    (temp_dir, storage)
}

#[test]
fn get_source_config_returns_disabled_defaults() {
    let (_temp_dir, storage) = state_storage();

    let response = get_source_config_with_storage(&storage);

    assert!(response.ok);
    assert!(!response.data.unwrap().providers.openclaw.enabled);
}

#[test]
fn save_source_config_rejects_invalid_path_without_changing_active_config() {
    let (_temp_dir, storage) = state_storage();
    let mut config = SourceConfig::disabled_default();
    config.providers.local_scanner.enabled = true;
    config.providers.local_scanner.allowlisted_roots = vec!["/".to_string()];

    let response = save_source_config_with_storage(&storage, config);

    assert!(!response.ok);
    assert_eq!(response.error.unwrap().code, RuntimeErrorCode::SourceConfigInvalid);
    assert!(storage.load_source_config().unwrap().enabled_providers().is_empty());
}

#[test]
fn preview_source_config_path_returns_canonical_path() {
    let (temp_dir, storage) = state_storage();
    let root = temp_dir.path().join("codex");
    fs::create_dir_all(&root).unwrap();

    let response = preview_source_config_path_with_storage(
        &storage,
        SourcePathPreviewRequest {
            raw_path: root.to_string_lossy().to_string(),
        },
    );

    assert!(response.ok);
    assert_eq!(response.data.unwrap().canonical_path, root.canonicalize().unwrap().to_string_lossy());
}
```

- [ ] **Step 2: Run command tests and confirm failure**

Run:

```bash
cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml source_config_command
```

Expected: FAIL because source-config commands do not exist.

- [ ] **Step 3: Implement command envelope helpers**

Create `apps/desktop/src-tauri/src/commands/source_config.rs`:

```rust
use serde::{Deserialize, Serialize};
use time::format_description::well_known::Rfc3339;
use time::OffsetDateTime;
use uuid::Uuid;

use crate::commands::settings::LocalStorageState;
use crate::runtime_error::{CommandResponse, RuntimeError, RuntimeErrorCode};
use crate::storage::{SourceConfig, SqliteStorage, StorageError, StorageErrorCode};

#[derive(Clone, Debug, Deserialize)]
#[serde(rename_all = "camelCase")]
pub struct SourcePathPreviewRequest {
    pub raw_path: String,
}

#[derive(Clone, Debug, Serialize)]
#[serde(rename_all = "camelCase")]
pub struct SourcePathPreview {
    pub canonical_path: String,
    pub allowed: bool,
}

#[tauri::command]
pub fn get_source_config(state: tauri::State<'_, LocalStorageState>) -> CommandResponse<SourceConfig> {
    get_source_config_with_storage(state.storage())
}

#[tauri::command]
pub fn save_source_config(
    state: tauri::State<'_, LocalStorageState>,
    config: SourceConfig,
) -> CommandResponse<SourceConfig> {
    save_source_config_with_storage(state.storage(), config)
}

#[tauri::command]
pub fn preview_source_config_path(
    state: tauri::State<'_, LocalStorageState>,
    request: SourcePathPreviewRequest,
) -> CommandResponse<SourcePathPreview> {
    preview_source_config_path_with_storage(state.storage(), request)
}
```

- [ ] **Step 4: Implement command behavior**

Append to `source_config.rs`:

```rust
pub fn get_source_config_with_storage(storage: &SqliteStorage) -> CommandResponse<SourceConfig> {
    let request_id = format!("source-config-load-{}", Uuid::new_v4());
    let completed_at = completed_at();
    match storage.load_source_config() {
        Ok(config) => CommandResponse::ok(config, request_id, completed_at),
        Err(error) => CommandResponse::error(None, runtime_error_from_source_config(error), request_id, completed_at),
    }
}

pub fn save_source_config_with_storage(
    storage: &SqliteStorage,
    config: SourceConfig,
) -> CommandResponse<SourceConfig> {
    let request_id = format!("source-config-save-{}", Uuid::new_v4());
    let completed_at = completed_at();
    match storage.save_source_config(&config).and_then(|_| storage.load_source_config()) {
        Ok(config) => CommandResponse::ok(config, request_id, completed_at),
        Err(error) => CommandResponse::error(None, runtime_error_from_source_config(error), request_id, completed_at),
    }
}

pub fn preview_source_config_path_with_storage(
    _storage: &SqliteStorage,
    request: SourcePathPreviewRequest,
) -> CommandResponse<SourcePathPreview> {
    let request_id = format!("source-config-preview-{}", Uuid::new_v4());
    let completed_at = completed_at();
    match std::fs::canonicalize(&request.raw_path) {
        Ok(path) => CommandResponse::ok(
            SourcePathPreview {
                canonical_path: path.to_string_lossy().to_string(),
                allowed: true,
            },
            request_id,
            completed_at,
        ),
        Err(_) => CommandResponse::error(
            None,
            RuntimeError::new(RuntimeErrorCode::SourceConfigInvalid, "source path could not be canonicalized", false),
            request_id,
            completed_at,
        ),
    }
}

fn runtime_error_from_source_config(error: StorageError) -> RuntimeError {
    let code = match error.code() {
        StorageErrorCode::SourceConfigInvalid | StorageErrorCode::ValidationFailed => RuntimeErrorCode::SourceConfigInvalid,
        StorageErrorCode::SensitiveDataBlocked => RuntimeErrorCode::PrivacyBlocked,
        StorageErrorCode::Unavailable | StorageErrorCode::MigrationFailed => RuntimeErrorCode::StorageUnavailable,
    };
    RuntimeError::new(code, error.message(), matches!(error.code(), StorageErrorCode::Unavailable))
}

fn completed_at() -> String {
    OffsetDateTime::now_utc()
        .format(&Rfc3339)
        .unwrap_or_else(|_| "1970-01-01T00:00:00Z".to_string())
}
```

- [ ] **Step 5: Register Tauri commands**

Modify `apps/desktop/src-tauri/src/commands/mod.rs`:

```rust
pub mod source_config;
```

Modify `apps/desktop/src-tauri/src/lib.rs`:

```rust
commands::source_config::get_source_config,
commands::source_config::preview_source_config_path,
commands::source_config::save_source_config,
```

- [ ] **Step 6: Run command verification**

Run:

```bash
cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml source_config_command
cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml source_config
cargo fmt --manifest-path apps/desktop/src-tauri/Cargo.toml --check
```

Expected: PASS.

- [ ] **Step 7: Commit Task 3**

Run:

```bash
git add apps/desktop/src-tauri/src/commands apps/desktop/src-tauri/src/lib.rs apps/desktop/src-tauri/tests/source_config_command.rs
git commit -m "feat: 暴露 source config 本地命令"
```

### Task 4: Frontend Source Config Service

**Files:**
- Create: `apps/desktop/src/services/sourceConfigService.ts`
- Create: `apps/desktop/src/services/sourceConfigService.test.ts`
- Modify: `apps/desktop/src/services/settingsService.ts`

- [ ] **Step 1: Write failing frontend service tests**

Create `apps/desktop/src/services/sourceConfigService.test.ts`:

```ts
import { invoke } from "@tauri-apps/api/core";
import { beforeEach, describe, expect, it, vi } from "vitest";
import {
  createBrowserSourceConfigService,
  createIpcSourceConfigService,
  DEFAULT_SOURCE_CONFIG,
} from "./sourceConfigService";

vi.mock("@tauri-apps/api/core", () => ({
  invoke: vi.fn(),
}));

const invokeMock = vi.mocked(invoke);

describe("sourceConfigService", () => {
  beforeEach(() => {
    invokeMock.mockReset();
  });

  it("maps get_source_config IPC envelopes into validated source config", async () => {
    invokeMock.mockResolvedValue({
      ok: true,
      data: DEFAULT_SOURCE_CONFIG,
      requestId: "source-config-load-1",
      completedAt: "2026-07-25T08:00:00Z",
    });

    const service = createIpcSourceConfigService();

    await expect(service.load()).resolves.toMatchObject({
      ok: true,
      config: DEFAULT_SOURCE_CONFIG,
      requestId: "source-config-load-1",
    });
    expect(invokeMock).toHaveBeenCalledWith("get_source_config");
  });

  it("rejects malformed source config IPC data before rendering", async () => {
    invokeMock.mockResolvedValue({
      ok: true,
      data: { ...DEFAULT_SOURCE_CONFIG, privacy: "debug" },
      requestId: "source-config-load-2",
      completedAt: "2026-07-25T08:01:00Z",
    });

    const service = createIpcSourceConfigService();

    await expect(service.load()).resolves.toMatchObject({
      ok: false,
      error: { code: "ValidationFailed", retryable: false },
    });
  });

  it("saves source config through save_source_config IPC", async () => {
    invokeMock.mockResolvedValue({
      ok: true,
      data: DEFAULT_SOURCE_CONFIG,
      requestId: "source-config-save-1",
      completedAt: "2026-07-25T08:02:00Z",
    });

    const service = createIpcSourceConfigService();

    await expect(service.save(DEFAULT_SOURCE_CONFIG)).resolves.toMatchObject({ ok: true });
    expect(invokeMock).toHaveBeenCalledWith("save_source_config", { config: DEFAULT_SOURCE_CONFIG });
  });

  it("previews canonical source paths through IPC", async () => {
    invokeMock.mockResolvedValue({
      ok: true,
      data: { canonicalPath: "/tmp/project", allowed: true },
      requestId: "source-config-preview-1",
      completedAt: "2026-07-25T08:03:00Z",
    });

    const service = createIpcSourceConfigService();

    await expect(service.previewPath("/tmp/project")).resolves.toMatchObject({
      ok: true,
      canonicalPath: "/tmp/project",
    });
  });

  it("browser fallback persists source config without touching real providers", async () => {
    const storage = createMemoryStorage();
    const first = createBrowserSourceConfigService(storage, () => "2026-07-25T08:04:00Z");
    const next = {
      ...DEFAULT_SOURCE_CONFIG,
      providers: {
        ...DEFAULT_SOURCE_CONFIG.providers,
        openclaw: {
          ...DEFAULT_SOURCE_CONFIG.providers.openclaw,
          rootPath: "/tmp/openclaw",
        },
      },
    };

    await expect(first.save(next)).resolves.toMatchObject({ ok: true, config: next });

    const second = createBrowserSourceConfigService(storage, () => "2026-07-25T08:05:00Z");
    await expect(second.load()).resolves.toMatchObject({ ok: true, config: next });
  });
});
```

- [ ] **Step 2: Run frontend service tests and confirm failure**

Run:

```bash
pnpm --filter @clawperch/desktop test -- --run sourceConfigService
```

Expected: FAIL because `sourceConfigService.ts` does not exist.

- [ ] **Step 3: Implement source config service**

Create `apps/desktop/src/services/sourceConfigService.ts`:

```ts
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
    openclaw: { enabled: false, kind: "openclaw-local-state", rootPath: "", timeoutMs: 1500 },
    codex: { enabled: false, kind: "codex-session-index", sessionRoots: [], timeoutMs: 1500 },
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
    logs: { enabled: false, kind: "sanitized-evidence-log", allowlistedRoots: [], timeoutMs: 1000 },
  },
};

export type SourceConfigErrorCode =
  | "SourceConfigInvalid"
  | "StorageUnavailable"
  | "ValidationFailed"
  | "PrivacyBlocked"
  | "Unknown";

export interface SourceConfigError {
  code: SourceConfigErrorCode;
  message: string;
  retryable: boolean;
}

export type SourceConfigResult =
  | { ok: true; config: SourceConfig; completedAt: string; requestId?: string }
  | { ok: false; error: SourceConfigError; completedAt: string; requestId?: string };

export type SourcePathPreviewResult =
  | { ok: true; canonicalPath: string; allowed: boolean; completedAt: string; requestId?: string }
  | { ok: false; error: SourceConfigError; completedAt: string; requestId?: string };

export interface SourceConfigService {
  load(): Promise<SourceConfigResult>;
  save(config: SourceConfig): Promise<SourceConfigResult>;
  resetToDisabledDefaults(): Promise<SourceConfigResult>;
  previewPath(rawPath: string): Promise<SourcePathPreviewResult>;
}
```

- [ ] **Step 4: Implement IPC and browser fallback behavior**

Append to `sourceConfigService.ts`:

```ts
const BROWSER_SOURCE_CONFIG_STORAGE_KEY = "clawperch.v5.sourceConfig";

export function createIpcSourceConfigService(now: () => string = () => new Date().toISOString()): SourceConfigService {
  return {
    async load() {
      return parseSourceConfigEnvelope(await invoke("get_source_config"), now);
    },
    async save(config) {
      const validation = validateSourceConfig(config);
      if (!validation.ok) {
        return validationError("Source config validation failed", now());
      }
      return parseSourceConfigEnvelope(await invoke("save_source_config", { config }), now);
    },
    async resetToDisabledDefaults() {
      return parseSourceConfigEnvelope(await invoke("save_source_config", { config: DEFAULT_SOURCE_CONFIG }), now);
    },
    async previewPath(rawPath) {
      const envelope = await invoke("preview_source_config_path", { request: { rawPath } });
      return parsePreviewEnvelope(envelope, now);
    },
  };
}

export function createBrowserSourceConfigService(
  storage: Storage,
  now: () => string = () => new Date().toISOString(),
): SourceConfigService {
  return {
    async load() {
      return { ok: true, config: readBrowserSourceConfig(storage), completedAt: now() };
    },
    async save(config) {
      const validation = validateSourceConfig(config);
      if (!validation.ok) {
        return validationError("Source config validation failed", now());
      }
      storage.setItem(BROWSER_SOURCE_CONFIG_STORAGE_KEY, JSON.stringify(config));
      return { ok: true, config, completedAt: now() };
    },
    async resetToDisabledDefaults() {
      storage.setItem(BROWSER_SOURCE_CONFIG_STORAGE_KEY, JSON.stringify(DEFAULT_SOURCE_CONFIG));
      return { ok: true, config: DEFAULT_SOURCE_CONFIG, completedAt: now() };
    },
    async previewPath(rawPath) {
      return {
        ok: true,
        canonicalPath: rawPath.trim(),
        allowed: rawPath.trim().length > 0,
        completedAt: now(),
      };
    },
  };
}
```

- [ ] **Step 5: Run focused frontend service verification**

Run:

```bash
pnpm --filter @clawperch/desktop test -- --run sourceConfigService settingsService
pnpm --filter @clawperch/desktop typecheck
```

Expected: PASS.

- [ ] **Step 6: Commit Task 4**

Run:

```bash
git add apps/desktop/src/services packages/runtime-contract
git commit -m "feat: 接入 source config 前端服务"
```

### Task 5: Settings Panel Source Config UX

**Files:**
- Modify: `apps/desktop/src/features/settings/SettingsPanel.tsx`
- Modify: `apps/desktop/src/features/settings/SettingsPanel.test.tsx`
- Modify: `apps/desktop/src/features/copy.ts`
- Modify: `apps/desktop/src/styles/global.css`

- [ ] **Step 1: Write failing Settings Panel tests**

Append to `SettingsPanel.test.tsx`:

```tsx
it("shows disabled provider state and does not read real sources by default", async () => {
  render(<SettingsPanel service={createSettingsService(DEFAULT_APP_SETTINGS)} />);

  expect(await screen.findByText("OpenClaw 未启用")).toBeInTheDocument();
  expect(screen.getByText("Codex 未启用")).toBeInTheDocument();
  expect(screen.getByText("Local Scanner 未启用")).toBeInTheDocument();
  expect(screen.getByText("Logs 未启用")).toBeInTheDocument();
});

it("blocks enabling OpenClaw until a canonical path is previewed", async () => {
  render(<SettingsPanel service={createSettingsService(DEFAULT_APP_SETTINGS)} />);

  fireEvent.click(await screen.findByRole("checkbox", { name: "启用 OpenClaw" }));
  fireEvent.click(screen.getByRole("button", { name: "保存来源配置" }));

  expect(await screen.findByText("启用 OpenClaw 前需要先添加并预览路径")).toBeInTheDocument();
});

it("keeps fixture-safe reset visible after source config edits", async () => {
  render(<SettingsPanel service={createSettingsService(DEFAULT_APP_SETTINGS)} />);

  fireEvent.click(await screen.findByRole("button", { name: "恢复来源安全默认" }));

  expect(await screen.findByText("所有真实来源已关闭")).toBeInTheDocument();
  expect(screen.getByText("fixture")).toBeInTheDocument();
});
```

- [ ] **Step 2: Run Settings Panel tests and confirm failure**

Run:

```bash
pnpm --filter @clawperch/desktop test -- --run SettingsPanel
```

Expected: FAIL because Settings Panel does not render source-config controls.

- [ ] **Step 3: Extend SettingsPanel props and state**

Modify `SettingsPanel.tsx` imports:

```ts
import {
  createBrowserSourceConfigService,
  createIpcSourceConfigService,
  DEFAULT_SOURCE_CONFIG,
  type SourceConfigService,
} from "../../services/sourceConfigService";
```

Modify props:

```ts
interface SettingsPanelProps {
  service?: SettingsService;
  sourceConfigService?: SourceConfigService;
}
```

Add state:

```ts
const [sourceConfig, setSourceConfig] = useState(DEFAULT_SOURCE_CONFIG);
const [sourceMessage, setSourceMessage] = useState("来源配置正在加载");
```

- [ ] **Step 4: Render provider controls with Chinese copy**

Add a source section below the app settings actions:

```tsx
<section className="settings-panel__sources" aria-label="来源配置">
  <h3>来源配置</h3>
  <p>真实来源默认关闭；fixture 模式不读取本机 OpenClaw、Codex、文件或日志。</p>
  {[
    ["openclaw", "OpenClaw", sourceConfig.providers.openclaw.enabled],
    ["codex", "Codex", sourceConfig.providers.codex.enabled],
    ["localScanner", "Local Scanner", sourceConfig.providers.localScanner.enabled],
    ["logs", "Logs", sourceConfig.providers.logs.enabled],
  ].map(([key, label, enabled]) => (
    <label className="settings-panel__source-row" key={String(key)}>
      <input
        aria-label={`启用 ${label}`}
        type="checkbox"
        checked={Boolean(enabled)}
        onChange={() => toggleProvider(String(key))}
      />
      <span>{enabled ? `${label} 已启用` : `${label} 未启用`}</span>
    </label>
  ))}
  <label className="settings-panel__field">
    <span>Local Scanner 最大深度</span>
    <input
      aria-label="Local Scanner 最大深度"
      min={1}
      max={8}
      type="number"
      value={sourceConfig.providers.localScanner.maxDepth}
      onChange={(event) => updateScannerBudget("maxDepth", Number(event.target.value))}
    />
  </label>
  <label className="settings-panel__field">
    <span>Local Scanner 最大文件数</span>
    <input
      aria-label="Local Scanner 最大文件数"
      min={1}
      max={5000}
      type="number"
      value={sourceConfig.providers.localScanner.maxFiles}
      onChange={(event) => updateScannerBudget("maxFiles", Number(event.target.value))}
    />
  </label>
  <div className="settings-panel__actions">
    <button type="button" onClick={handleSaveSourceConfig}>保存来源配置</button>
    <button type="button" onClick={handleResetSourceConfig}>恢复来源安全默认</button>
  </div>
  <p className="settings-panel__status" role="status">{sourceMessage}</p>
</section>
```

- [ ] **Step 5: Implement disabled-provider save semantics**

Add helper functions in `SettingsPanel.tsx`:

```ts
function toggleProvider(provider: string) {
  setSourceConfig((current) => ({
    ...current,
    providers: {
      ...current.providers,
      [provider]: {
        ...current.providers[provider as keyof typeof current.providers],
        enabled: !current.providers[provider as keyof typeof current.providers].enabled,
      },
    },
  }));
}

function updateScannerBudget(key: "maxDepth" | "maxFiles", value: number) {
  setSourceConfig((current) => ({
    ...current,
    providers: {
      ...current.providers,
      localScanner: {
        ...current.providers.localScanner,
        [key]: value,
      },
    },
  }));
}

async function handleSaveSourceConfig() {
  if (sourceConfig.providers.openclaw.enabled && !sourceConfig.providers.openclaw.rootPath?.trim()) {
    setSourceMessage("启用 OpenClaw 前需要先添加并预览路径");
    return;
  }
  const result = await activeSourceConfigService.save(sourceConfig);
  if (result.ok) {
    setSourceConfig(result.config);
    setSourceMessage("来源配置已保存");
  } else {
    setSourceMessage(result.error.message);
  }
}

async function handleResetSourceConfig() {
  const result = await activeSourceConfigService.resetToDisabledDefaults();
  if (result.ok) {
    setSourceConfig(result.config);
    setSourceMessage("所有真实来源已关闭");
  } else {
    setSourceMessage(result.error.message);
  }
}
```

- [ ] **Step 6: Run focused UI verification**

Run:

```bash
pnpm --filter @clawperch/desktop test -- --run SettingsPanel sourceConfigService
pnpm --filter @clawperch/desktop typecheck
```

Expected: PASS.

- [ ] **Step 7: Commit Task 5**

Run:

```bash
git add apps/desktop/src/features/settings apps/desktop/src/features/copy.ts apps/desktop/src/styles/global.css
git commit -m "feat: 添加来源配置设置界面"
```

### Task 6: Adapter Disabled-Provider Semantics and Fixture Determinism

**Files:**
- Modify: `packages/runtime-adapter/py/clawperch_adapter/providers.py`
- Modify: `packages/runtime-adapter/py/clawperch_adapter/map_snapshot.py`
- Modify: `packages/runtime-adapter/py/clawperch_adapter/cli.py`
- Modify: `packages/runtime-adapter/py/tests/test_runtime_adapter.py`

- [ ] **Step 1: Write failing adapter tests**

Append to `packages/runtime-adapter/py/tests/test_runtime_adapter.py`:

```python
def test_local_readonly_disabled_codex_reports_unknown_without_codex_payload(tmp_path: Path) -> None:
    config = read_config()
    config["schemaVersion"] = "clawperch.source-config.v1"
    config["mode"] = "local-readonly"
    config["privacy"] = "strict"
    for provider in config["providers"].values():
        provider["path"] = str(FIXTURES / provider["path"])
    config["providers"]["codex"]["enabled"] = False
    config["providers"]["openclaw"]["kind"] = "openclaw-fixture"
    config["providers"]["localScanner"]["kind"] = "local-scanner-fixture"
    config["providers"]["logs"]["kind"] = "logs-fixture"
    config_path = write_config(tmp_path, config)

    result = run_adapter(tmp_path, config_path, "--mode", "local-readonly")

    assert result.returncode == 0
    snapshot = load_output(tmp_path)
    assert_runtime_snapshot_contract(snapshot)
    assert snapshot["mode"] == "local-readonly"
    assert snapshot["sourceHealth"]["codex"]["state"] == "unknown"
    assert all(agent["provider"] != "codex" for agent in snapshot["agents"])


def test_fixture_generation_ignores_saved_real_source_config_shape(tmp_path: Path) -> None:
    fixture_result = run_adapter(tmp_path, SOURCE_CONFIG)
    assert fixture_result.returncode == 0
    fixture_snapshot = load_output(tmp_path)

    config = read_config()
    config["schemaVersion"] = "clawperch.source-config.v1"
    config["mode"] = "fixture"
    config["privacy"] = "strict"
    config_path = write_config(tmp_path, config)
    second_dir = tmp_path / "second"
    second_dir.mkdir()

    second_result = run_adapter(second_dir, config_path)
    assert second_result.returncode == 0
    assert load_output(second_dir) == fixture_snapshot
```

- [ ] **Step 2: Run adapter tests and confirm failure**

Run:

```bash
python3 -m pytest packages/runtime-adapter/py/tests -q
```

Expected: FAIL because disabled providers are rejected and `run_adapter` currently appends a second `--mode` argument incorrectly for this new test; update the helper to accept mode override as part of Step 3.

- [ ] **Step 3: Update test helper to support mode override**

Modify `run_adapter` in `test_runtime_adapter.py`:

```python
def run_adapter(
    tmp_path: Path,
    config_path: Path,
    *extra_args: str,
    mode: str = "fixture",
) -> subprocess.CompletedProcess[str]:
    output_path = tmp_path / "runtime-snapshot.json"
    env = os.environ.copy()
    env["PYTHONPATH"] = str(PY_ROOT)
    return subprocess.run(
        [
            sys.executable,
            "-m",
            "clawperch_adapter.cli",
            "generate",
            "--sources",
            str(config_path),
            "--output",
            str(output_path),
            "--mode",
            mode,
            "--privacy",
            "strict",
            *extra_args,
        ],
        cwd=REPO_ROOT,
        env=env,
        text=True,
        capture_output=True,
        check=False,
    )
```

Update the local-readonly test call:

```python
result = run_adapter(tmp_path, config_path, mode="local-readonly")
```

- [ ] **Step 4: Implement disabled provider loading**

Modify `providers.py`:

```python
@dataclass
class ProviderSource:
    name: str
    payload: Dict[str, Any]
    health_state: str = "healthy"
    health_reason: str = ""
    enabled: bool = True


def load_provider_sources(config_path: Path, mode: str = "fixture") -> Dict[str, ProviderSource]:
    config = load_source_config(config_path)
    providers = config["providers"]
    sources: Dict[str, ProviderSource] = {}

    for provider_name in REQUIRED_PROVIDERS:
        provider_config = providers[provider_name]
        enabled = provider_config.get("enabled", False)
        if not enabled:
            if mode == "fixture":
                raise SourceConfigError(f"provider {provider_name} must be enabled for fixture generation")
            sources[provider_name] = ProviderSource(
                name=provider_name,
                payload={},
                health_state="unknown",
                health_reason="provider disabled by source config",
                enabled=False,
            )
            continue
```

Modify `cli.py` call site:

```python
sources = load_provider_sources(config_path, mode=args.mode)
```

- [ ] **Step 5: Make snapshot mapping tolerate disabled providers**

Modify `map_snapshot.py` loops:

```python
openclaw_source = sources.get("openclaw")
if openclaw_source and openclaw_source.enabled:
    for item in openclaw_source.payload["agents"]:
        agent, task = agent_from_openclaw(item)
        agents.append(agent)
        if task:
            tasks.append(task)

local_source = sources.get("localScanner")
if local_source and local_source.enabled:
    for item in local_source.payload["processes"]:
        agent, task = agent_from_local(item)
        agents.append(agent)
        tasks.append(task)

codex_source = sources.get("codex")
if codex_source and codex_source.enabled:
    for item in codex_source.payload["sessions"]:
        agent, task = agent_from_codex(item)
        agents.append(agent)
        tasks.append(task)

logs_source = sources.get("logs")
events = [event_from_log(item) for item in logs_source.payload["events"]] if logs_source and logs_source.enabled else []
```

Modify `build_source_health`:

```python
if not source.enabled:
    health[provider_name] = {
        "state": "unknown",
        "label": f"{health[provider_name]['label']} disabled",
        "reason": source.health_reason,
    }
```

- [ ] **Step 6: Run adapter and fixture verification**

Run:

```bash
python3 -m pytest packages/runtime-adapter/py/tests -q
pnpm validate:runtime-fixtures
```

Expected: PASS.

- [ ] **Step 7: Commit Task 6**

Run:

```bash
git add packages/runtime-adapter/py
git commit -m "feat: 支持 source config 禁用来源语义"
```

### Task 7: Privacy Probe Red Tests for Source Config Paths and Provider Shapes

**Files:**
- Modify: `packages/runtime-adapter/py/tests/test_runtime_adapter.py`
- Modify: `packages/runtime-adapter/py/clawperch_adapter/providers.py`
- Modify: `apps/desktop/src-tauri/tests/source_config_storage.rs`
- Modify: `apps/desktop/src-tauri/src/storage/source_config.rs`

- [ ] **Step 1: Add failing adapter privacy red tests**

Append to `test_runtime_adapter.py`:

```python
@pytest.mark.parametrize(
    "provider_name,field_name,marker",
    [
        ("openclaw", "rootPath", "RAW_PROMPT_SHOULD_NOT_LEAK"),
        ("codex", "sessionRoots", "FULL_COMMAND_SHOULD_NOT_LEAK"),
        ("localScanner", "allowlistedRoots", "UNAUTHORIZED_FILE_CONTENT_SHOULD_NOT_LEAK"),
        ("logs", "allowlistedRoots", "FULL_LOG_BODY_SHOULD_NOT_LEAK"),
    ],
)
def test_source_config_v1_privacy_markers_return_exit_30(
    tmp_path: Path,
    provider_name: str,
    field_name: str,
    marker: str,
) -> None:
    config = read_config()
    config["schemaVersion"] = "clawperch.source-config.v1"
    config["mode"] = "local-readonly"
    config["privacy"] = "strict"
    for provider in config["providers"].values():
        provider["path"] = str(FIXTURES / provider["path"])
    config["providers"][provider_name]["kind"] = {
        "openclaw": "openclaw-local-state",
        "codex": "codex-session-index",
        "localScanner": "local-scanner-readonly",
        "logs": "sanitized-evidence-log",
    }[provider_name]
    if field_name in {"sessionRoots", "allowlistedRoots"}:
        config["providers"][provider_name][field_name] = [f"/tmp/{marker}"]
    else:
        config["providers"][provider_name][field_name] = f"/tmp/{marker}"
    config_path = write_config(tmp_path, config)

    result = run_adapter(tmp_path, config_path, mode="local-readonly")

    assert result.returncode == 30
    assert "PrivacyBlocked" in result.stdout
    assert not (tmp_path / "runtime-snapshot.json").exists()
    assert_sanitized_text(result.stdout, result.stderr)
```

- [ ] **Step 2: Run privacy tests and confirm failure**

Run:

```bash
python3 -m pytest packages/runtime-adapter/py/tests -q -k privacy
```

Expected: FAIL because source-config path fields are not privacy-scanned before path resolution.

- [ ] **Step 3: Add adapter source-config privacy scan**

Modify `providers.py`:

```python
from .sanitize import PrivacyBlockedError, assert_no_privacy_probe

FORBIDDEN_SOURCE_CONFIG_MARKERS = (
    "RAW_PROMPT_SHOULD_NOT_LEAK",
    "SECRET_VALUE_SHOULD_NOT_LEAK",
    "API_KEY_SHOULD_NOT_LEAK",
    "FULL_COMMAND_SHOULD_NOT_LEAK",
    "FULL_LOG_BODY_SHOULD_NOT_LEAK",
    "UNAUTHORIZED_FILE_CONTENT_SHOULD_NOT_LEAK",
)


def assert_source_config_sanitized(config: Mapping[str, Any]) -> None:
    serialized = json.dumps(config, ensure_ascii=False)
    if any(marker in serialized for marker in FORBIDDEN_SOURCE_CONFIG_MARKERS):
        raise PrivacyBlockedError("source config contains forbidden sensitive marker")
```

Call it in `load_source_config` after parsing JSON:

```python
assert_source_config_sanitized(config)
```

- [ ] **Step 4: Add Rust allowlist privacy regression**

Append to `source_config_storage.rs`:

```rust
#[test]
fn source_config_error_message_sanitizes_token_like_paths() {
    let (_temp_dir, storage) = migrated_storage();
    let mut config = SourceConfig::disabled_default();
    config.providers.openclaw.enabled = true;
    config.providers.openclaw.root_path = "/tmp/token-value".to_string();

    let error = storage.save_source_config(&config).expect_err("token-like path should fail safely");

    assert_eq!(error.message(), "Storage operation failed with sanitized details");
}
```

- [ ] **Step 5: Run privacy and storage verification**

Run:

```bash
python3 -m pytest packages/runtime-adapter/py/tests -q -k privacy
cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml source_config_storage
python3 scripts/verify_sensitive_markers.py
```

Expected: PASS.

- [ ] **Step 6: Commit Task 7**

Run:

```bash
git add packages/runtime-adapter/py apps/desktop/src-tauri/tests/source_config_storage.rs apps/desktop/src-tauri/src/storage/source_config.rs
git commit -m "test: 添加 source config 隐私红线回归"
```

### Task 8: Command Broker Dangerous-Block Regression

**Files:**
- Modify: `apps/desktop/src-tauri/tests/command_broker.rs`
- Modify: `apps/desktop/src/services/commandService.test.ts`

- [ ] **Step 1: Add failing local-readonly/local-guarded broker tests**

Append to `apps/desktop/src-tauri/tests/command_broker.rs`:

```rust
#[test]
fn dangerous_command_remains_blocked_in_local_readonly_mode() {
    let (_temp_dir, storage) = migrated_storage();
    let broker = CommandBroker::new(&storage);
    let result = broker.execute(
        approved_request("execute_shell_command", CommandTargetKind::App, "terminal"),
        CommandSnapshotContext {
            snapshot_id: "snapshot-local-readonly".to_string(),
            mode: RuntimeMode::LocalReadonly,
            stale: false,
        },
    );

    assert!(!result.ok);
    assert_eq!(
        result.error.as_ref().map(|error| &error.code),
        Some(&RuntimeErrorCode::CommandBlocked)
    );
}

#[test]
fn dangerous_command_remains_blocked_in_local_guarded_mode() {
    let (_temp_dir, storage) = migrated_storage();
    let broker = CommandBroker::new(&storage);
    let result = broker.execute(
        approved_request("execute_shell_command", CommandTargetKind::App, "terminal"),
        CommandSnapshotContext {
            snapshot_id: "snapshot-local-guarded".to_string(),
            mode: RuntimeMode::LocalGuarded,
            stale: false,
        },
    );

    assert!(!result.ok);
    assert_eq!(
        result.error.as_ref().map(|error| &error.code),
        Some(&RuntimeErrorCode::CommandBlocked)
    );
}
```

- [ ] **Step 2: Add frontend blocked-command regression**

Append to `apps/desktop/src/services/commandService.test.ts`:

```ts
it("does not construct shell strings when previewing a dangerous command", async () => {
  invokeMock.mockResolvedValue({
    ok: false,
    error: {
      code: "CommandBlocked",
      message: "dangerous command is blocked",
      retryable: false,
    },
    requestId: "command-preview-dangerous-1",
    completedAt: "2026-07-25T09:00:00Z",
  });

  const service = createIpcCommandService();
  await service.preview({
    commandId: "execute_shell_command",
    targetKind: "app",
    targetId: "terminal",
    requestedAt: "2026-07-25T09:00:00Z",
    snapshotId: "snapshot-local-readonly",
  });

  expect(JSON.stringify(invokeMock.mock.calls)).not.toContain("FULL_COMMAND_SHOULD_NOT_LEAK");
  expect(JSON.stringify(invokeMock.mock.calls)).not.toContain("rm ");
});
```

- [ ] **Step 3: Run command tests**

Run:

```bash
cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml command_broker
pnpm --filter @clawperch/desktop test -- --run commandService CommandPreviewDialog CommandDock
```

Expected: PASS if current broker invariants remain intact; if a test fails, fix only the path that allowed dangerous preview or execution.

- [ ] **Step 4: Commit Task 8**

Run:

```bash
git add apps/desktop/src-tauri/tests/command_broker.rs apps/desktop/src/services/commandService.test.ts
git commit -m "test: 固定危险命令阻断回归"
```

### Task 9: Full Source Config Checkpoint Verification and Status Docs

**Files:**
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`
- Modify: `tasks/next-startup-prompt.md`

- [ ] **Step 1: Run the full source-config checkpoint gate**

Run:

```bash
pnpm --filter @clawperch/runtime-contract test -- --run source-config
pnpm --filter @clawperch/runtime-contract typecheck
cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml source_config
cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml command_broker
python3 -m pytest packages/runtime-adapter/py/tests -q
pnpm validate:runtime-fixtures
pnpm --filter @clawperch/desktop test -- --run SettingsPanel sourceConfigService settingsService commandService CommandPreviewDialog CommandDock
pnpm --filter @clawperch/desktop typecheck
python3 scripts/verify_sensitive_markers.py
git diff --check
```

Expected: PASS.

- [ ] **Step 2: Run fixture journey regression before checkpoint close**

Run:

```bash
pnpm --filter @clawperch/desktop test:e2e
```

Expected: PASS; Playwright still uses checked-in fixture data and not local machine source paths.

- [ ] **Step 3: Update status docs**

Update `tasks/todo.md` with:

```markdown
## Phase 8 Source Config Contract and Persistence Checkpoint

Status: complete after implementation. Scope: source-config v1 schema/types, SQLite read/write commands, Settings source-config service/UI, path allowlist validation, disabled-provider semantics, fixture deterministic regression, privacy red tests, and Command Broker dangerous-block regression.

- [x] Implement shared source-config contract and validator.
- [x] Persist source config through SQLite `source_configs` rows.
- [x] Add Tauri/frontend source-config read/write/preview commands and services.
- [x] Validate enabled provider paths with explicit allowlists and canonicalization.
- [x] Preserve disabled-provider semantics without payload contribution.
- [x] Prove fixture mode stays deterministic.
- [x] Add source-config privacy red tests.
- [x] Prove dangerous Command Broker paths remain blocked.
- [x] Run source-config checkpoint verification.
- [ ] Implement first real OpenClaw read-only provider behind source config.
```

Update `tasks/clawperch-v5-development-checklist.md` Phase 8 with evidence for completed source-config contract/persistence items while keeping OpenClaw, Codex, local scanner, source-health history, provider-specific errors, docs, and first real-source integration open.

Update `tasks/next-startup-prompt.md` to say the next action is the first read-only provider checkpoint only after confirming source-config checkpoint SHA with `git log -1 --oneline`.

- [ ] **Step 4: Commit status handoff**

Run:

```bash
git add tasks/todo.md tasks/clawperch-v5-development-checklist.md tasks/next-startup-prompt.md
git commit -m "docs: 记录 ClawPerch V5 Phase 8 source config 状态"
```

## Self-Review Checklist for Implementers

- [ ] The plan has no source-provider implementation bundled with source-config persistence.
- [ ] The Runtime Snapshot schema remains `clawperch.agent-runtime-state.v2`.
- [ ] Fixture mode remains deterministic after saving real-source config.
- [ ] Disabled providers produce `unknown` health and no payload contribution.
- [ ] All source paths are explicit, canonical, and rejected when broad, missing, symlink-escaped, or sensitive.
- [ ] Privacy-blocked adapter runs return exit `30` and write no snapshot output.
- [ ] `execute_shell_command` remains blocked in fixture, local-readonly, and local-guarded contexts.
- [ ] Settings UI copy remains Chinese while code identifiers remain English.
- [ ] Checkpoint status docs list completed and unfinished Phase 8 work with verification evidence.
