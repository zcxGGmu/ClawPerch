# ClawPerch V5 Desktop MVP Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build the first local desktop ClawPerch MVP from the V4.8 prototype line while preserving compact Agent rows, Runtime Snapshot validation, adapter privacy boundaries, SQLite persistence, and Command Broker safety.

**Architecture:** V5 uses a Tauri desktop shell with a React + TypeScript + Vite frontend. Runtime data enters the app only as validated `clawperch.agent-runtime-state.v2` snapshots produced by a Python adapter sidecar and checked through a shared runtime-contract package. Commands are intent-based and flow through a broker before audit or execution.

**Tech Stack:** Tauri, React, TypeScript, Vite, pnpm workspaces, JSON Schema, Python stdlib/pytest, SQLite, Rust, Playwright.

---

## Source Documents

- `docs/clawperch-v5-desktop-mvp-development-plan.md`
- `docs/superpowers/specs/2026-07-24-clawperch-v5-desktop-shell-runtime-integration-design.md`
- `docs/architecture/adr-0001-desktop-shell-tauri.md`
- `docs/architecture/adr-0002-runtime-snapshot-contract.md`
- `docs/architecture/adr-0003-python-adapter-sidecar.md`
- `docs/architecture/adr-0004-local-sqlite-persistence.md`
- `docs/architecture/adr-0005-command-broker-safety-model.md`
- `tasks/clawperch-v5-development-checklist.md`
- `tasks/lessons.md`

## Global Rules

- Work in an isolated branch or worktree for implementation phases.
- Keep user-facing copy Chinese; keep code identifiers English.
- Do not import app code from `docs/prototypes/`.
- Keep default Agent rows collapsed and compact.
- Start new behavior with a failing test or an explicit verification reason.
- Validate Runtime Snapshot data before rendering or persistence.
- Never persist raw prompts, secrets, full commands, full log bodies, or raw provider payloads.
- Commit each completed task with a Chinese commit message and verification evidence.

## Task 1: Workspace and Desktop Scaffold

**Files:**
- Create: `package.json`
- Create: `pnpm-workspace.yaml`
- Create: `apps/desktop/package.json`
- Create: `apps/desktop/index.html`
- Create: `apps/desktop/vite.config.ts`
- Create: `apps/desktop/tsconfig.json`
- Create: `apps/desktop/src/main.tsx`
- Create: `apps/desktop/src/app/App.tsx`
- Create: `apps/desktop/src/app/AppShell.tsx`
- Create: `apps/desktop/src/styles/global.css`
- Create: `apps/desktop/src-tauri/Cargo.toml`
- Create: `apps/desktop/src-tauri/tauri.conf.json`
- Create: `apps/desktop/src-tauri/src/main.rs`
- Create: `apps/desktop/src-tauri/src/commands/mod.rs`
- Create: `apps/desktop/src-tauri/src/commands/app_info.rs`
- Create: `apps/desktop/src/test/app-shell.test.tsx`
- Modify: `README.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`

- [ ] **Step 1: Create scaffold branch/worktree**

Run:

```bash
git status --short --branch
git switch -c codex/clawperch-v5-desktop-mvp
```

Expected: branch name is `codex/clawperch-v5-desktop-mvp`; unrelated dirty files are reviewed before editing.

- [ ] **Step 2: Write the failing app shell test**

Create `apps/desktop/src/test/app-shell.test.tsx`:

```tsx
import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";
import { App } from "../app/App";

describe("App", () => {
  it("renders the ClawPerch desktop shell in fixture mode", () => {
    render(<App />);

    expect(screen.getByRole("heading", { name: "ClawPerch" })).toBeInTheDocument();
    expect(screen.getByText("Fixture 模式")).toBeInTheDocument();
    expect(screen.getByText("Runtime Snapshot 尚未加载")).toBeInTheDocument();
  });
});
```

- [ ] **Step 3: Run the failing test**

Run:

```bash
pnpm --filter @clawperch/desktop test -- --run app-shell
```

Expected: FAIL because the workspace, package, and `App` component do not exist yet.

- [ ] **Step 4: Add pnpm workspace and desktop package**

Create root `package.json`:

```json
{
  "name": "clawperch",
  "private": true,
  "packageManager": "pnpm@9.15.0",
  "scripts": {
    "lint": "pnpm -r lint",
    "typecheck": "pnpm -r typecheck",
    "test": "pnpm -r test",
    "build": "pnpm -r build",
    "test:e2e": "pnpm --filter @clawperch/desktop test:e2e"
  },
  "devDependencies": {}
}
```

Create `pnpm-workspace.yaml`:

```yaml
packages:
  - "apps/*"
  - "packages/*"
```

Create `apps/desktop/package.json`:

```json
{
  "name": "@clawperch/desktop",
  "private": true,
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "tsc --noEmit && vite build",
    "typecheck": "tsc --noEmit",
    "test": "vitest",
    "lint": "tsc --noEmit",
    "test:e2e": "playwright test"
  },
  "dependencies": {
    "@tauri-apps/api": "^2.0.0",
    "react": "^18.3.1",
    "react-dom": "^18.3.1"
  },
  "devDependencies": {
    "@testing-library/jest-dom": "^6.4.8",
    "@testing-library/react": "^16.0.1",
    "@types/react": "^18.3.3",
    "@types/react-dom": "^18.3.0",
    "@vitejs/plugin-react": "^4.3.1",
    "typescript": "^5.5.4",
    "vite": "^5.4.0",
    "vitest": "^2.0.5"
  }
}
```

- [ ] **Step 5: Add minimal React app shell**

Create `apps/desktop/src/app/App.tsx`:

```tsx
import { AppShell } from "./AppShell";

export function App() {
  return <AppShell />;
}
```

Create `apps/desktop/src/app/AppShell.tsx`:

```tsx
import "../styles/global.css";

export function AppShell() {
  return (
    <main className="app-shell">
      <header className="app-shell__header">
        <div>
          <p className="app-shell__eyebrow">本地 Agent Mission Control</p>
          <h1>ClawPerch</h1>
        </div>
        <span className="mode-badge">Fixture 模式</span>
      </header>
      <section className="runtime-empty" aria-label="Runtime Snapshot">
        <h2>Runtime Snapshot 尚未加载</h2>
        <p>桌面壳已启动，下一步将接入经过验证的运行时快照。</p>
      </section>
    </main>
  );
}
```

Create `apps/desktop/src/main.tsx`:

```tsx
import React from "react";
import ReactDOM from "react-dom/client";
import { App } from "./app/App";

ReactDOM.createRoot(document.getElementById("root") as HTMLElement).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
);
```

- [ ] **Step 6: Add Tauri app info command**

Create `apps/desktop/src-tauri/src/commands/app_info.rs`:

```rust
use serde::Serialize;

#[derive(Serialize)]
pub struct AppInfo {
    pub name: &'static str,
    pub mode: &'static str,
}

#[tauri::command]
pub fn get_app_info() -> AppInfo {
    AppInfo {
        name: "ClawPerch",
        mode: "fixture",
    }
}
```

Create `apps/desktop/src-tauri/src/commands/mod.rs`:

```rust
pub mod app_info;
```

Create `apps/desktop/src-tauri/src/main.rs`:

```rust
mod commands;

fn main() {
    tauri::Builder::default()
        .invoke_handler(tauri::generate_handler![commands::app_info::get_app_info])
        .run(tauri::generate_context!())
        .expect("failed to run ClawPerch desktop app");
}
```

- [ ] **Step 7: Verify scaffold**

Run:

```bash
pnpm install
pnpm --filter @clawperch/desktop test -- --run app-shell
pnpm --filter @clawperch/desktop typecheck
pnpm --filter @clawperch/desktop build
cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml
git diff --check
```

Expected: all commands PASS.

- [ ] **Step 8: Update docs and commit**

Update `README.md` with workspace commands. Mark Phase 1 scaffold tasks in `tasks/clawperch-v5-development-checklist.md` only after verification output is recorded.

Commit:

```bash
git add package.json pnpm-workspace.yaml apps/desktop README.md tasks/clawperch-v5-development-checklist.md
git commit -m "feat: 搭建 ClawPerch V5 桌面壳"
```

## Task 2: Runtime Contract Package

**Files:**
- Create: `packages/runtime-contract/package.json`
- Create: `packages/runtime-contract/schema/runtime-snapshot-v2.schema.json`
- Create: `packages/runtime-contract/src/types.ts`
- Create: `packages/runtime-contract/src/validate.ts`
- Create: `packages/runtime-contract/tests/runtime-snapshot-schema.test.ts`
- Create: `packages/runtime-contract/docs/versioning.md`
- Modify: `apps/desktop/package.json`
- Modify: `tasks/clawperch-v5-development-checklist.md`

- [ ] **Step 1: Write failing contract tests**

Create tests covering:

```ts
import { describe, expect, it } from "vitest";
import { validateRuntimeSnapshot } from "../src/validate";
import v48Snapshot from "../../../docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/agent_runtime_state.json";

describe("Runtime Snapshot v2 schema", () => {
  it("accepts the V4.8 generated snapshot", () => {
    expect(validateRuntimeSnapshot(v48Snapshot).ok).toBe(true);
  });

  it("rejects a missing privacyMode", () => {
    const invalid = { ...v48Snapshot };
    delete (invalid as Record<string, unknown>).privacyMode;
    expect(validateRuntimeSnapshot(invalid).ok).toBe(false);
  });

  it("rejects an unknown Agent status", () => {
    const invalid = structuredClone(v48Snapshot);
    invalid.agents[0].status = "unknown_status";
    expect(validateRuntimeSnapshot(invalid).ok).toBe(false);
  });
});
```

- [ ] **Step 2: Run the failing contract test**

Run:

```bash
pnpm --filter @clawperch/runtime-contract test -- --run runtime-snapshot-schema
```

Expected: FAIL because package and validator do not exist.

- [ ] **Step 3: Implement schema and validator**

Create `packages/runtime-contract/src/types.ts` with exported `RuntimeSnapshot`, `RuntimeMode`, `AgentStatus`, `CommandRiskLevel`, and `RuntimeSnapshotValidationResult` types.

Create `packages/runtime-contract/src/validate.ts`:

```ts
import schema from "../schema/runtime-snapshot-v2.schema.json";
import type { RuntimeSnapshot, RuntimeSnapshotValidationResult } from "./types";

export function validateRuntimeSnapshot(input: unknown): RuntimeSnapshotValidationResult {
  const errors: string[] = [];

  if (!input || typeof input !== "object") {
    return { ok: false, errors: ["snapshot must be an object"] };
  }

  const snapshot = input as Record<string, unknown>;
  for (const key of schema.required) {
    if (!(key in snapshot)) {
      errors.push(`missing required field: ${key}`);
    }
  }

  if (snapshot.schemaVersion !== "clawperch.agent-runtime-state.v2") {
    errors.push("unsupported schemaVersion");
  }

  if (!["fixture", "local-readonly", "local-guarded"].includes(String(snapshot.mode))) {
    errors.push("invalid mode");
  }

  if (snapshot.privacyMode !== "strict") {
    errors.push("privacyMode must be strict for V5 MVP");
  }

  return errors.length === 0
    ? { ok: true, data: input as RuntimeSnapshot }
    : { ok: false, errors };
}
```

The initial helper may combine JSON Schema shape checks with explicit semantic checks. Replace with a full JSON Schema validator only when package dependencies are committed and tests keep passing.

- [ ] **Step 4: Add complete negative tests**

Add cases for malformed command risk level, missing source health provider, non-boolean heartbeat flags, missing event summary, malformed cost summary, and dangerous command enabled in fixture mode.

- [ ] **Step 5: Verify contract package**

Run:

```bash
pnpm --filter @clawperch/runtime-contract test
pnpm --filter @clawperch/runtime-contract typecheck
git diff --check
```

Expected: all contract tests PASS.

- [ ] **Step 6: Update docs and commit**

Commit:

```bash
git add packages/runtime-contract apps/desktop/package.json tasks/clawperch-v5-development-checklist.md
git commit -m "feat: 提升 Runtime Snapshot 共享契约"
```

## Task 3: Runtime Snapshot Store and Fixture Service

**Files:**
- Create: `apps/desktop/src/features/runtime-snapshot/runtimeSnapshotStore.ts`
- Create: `apps/desktop/src/features/runtime-snapshot/runtimeSnapshotSelectors.ts`
- Create: `apps/desktop/src/services/runtimeSnapshotService.ts`
- Create: `apps/desktop/src/features/runtime-snapshot/runtimeSnapshotStore.test.ts`
- Create: `apps/desktop/src/features/runtime-snapshot/runtimeSnapshotSelectors.test.ts`
- Create: `apps/desktop/src/fixtures/runtime/base-runtime-snapshot.json`
- Modify: `apps/desktop/src/app/App.tsx`
- Modify: `tasks/clawperch-v5-development-checklist.md`

- [ ] **Step 1: Copy V4.8 generated snapshot into app fixture**

Copy from:

```text
docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/agent_runtime_state.json
```

To:

```text
apps/desktop/src/fixtures/runtime/base-runtime-snapshot.json
```

Do not import from `docs/prototypes` in app source.

- [ ] **Step 2: Write failing store tests**

Test states:

```ts
idle -> loading -> ready
ready -> loading -> error keeps previous valid snapshot
selectedAgentId remains when filter hides selected Agent
expandedAgentId is undefined on first ready snapshot
```

- [ ] **Step 3: Write failing selector tests**

Test selectors:

```text
selectVisibleAgents
selectAgentDetail
selectFilteredDetailState
selectAvailableCommands
selectRuntimeHealth
selectGovernanceSummary
```

Expected sorting: blocked, failed, offline, stale, high-risk task, name tie-breaker.

- [ ] **Step 4: Implement fixture service and reducer**

`runtimeSnapshotService.refresh()` loads the copied fixture, validates it through `@clawperch/runtime-contract`, and returns typed success or typed error.

`RuntimeSnapshotStore` keeps last valid snapshot during refresh failures and never expands rows by default.

- [ ] **Step 5: Verify store**

Run:

```bash
pnpm --filter @clawperch/desktop test -- --run runtimeSnapshot
pnpm --filter @clawperch/desktop typecheck
git diff --check
```

Expected: all tests PASS.

- [ ] **Step 6: Commit**

```bash
git add apps/desktop/src/features/runtime-snapshot apps/desktop/src/services apps/desktop/src/fixtures tasks/clawperch-v5-development-checklist.md
git commit -m "feat: 接入 fixture Runtime Snapshot store"
```

## Task 4: React Agent Mission Control Migration

**Files:**
- Create: `apps/desktop/src/features/agent-fleet/AgentFleetView.tsx`
- Create: `apps/desktop/src/features/agent-fleet/AgentRow.tsx`
- Create: `apps/desktop/src/features/agent-fleet/AgentRowExpandedContext.tsx`
- Create: `apps/desktop/src/features/agent-fleet/AgentDetailDrawer.tsx`
- Create: `apps/desktop/src/features/runtime-snapshot/RuntimeSnapshotPanel.tsx`
- Create: `apps/desktop/src/features/command-center/CommandDock.tsx`
- Create: `apps/desktop/src/features/settings/SettingsPanel.tsx`
- Create: `apps/desktop/src/features/agent-fleet/AgentRow.test.tsx`
- Create: `apps/desktop/src/features/agent-fleet/AgentDetailDrawer.test.tsx`
- Create: `apps/desktop/src/features/agent-fleet/agentFleetSelectors.test.ts`
- Create: `apps/desktop/src/features/copy.ts`
- Modify: `apps/desktop/src/app/AppShell.tsx`
- Modify: `apps/desktop/src/styles/global.css`
- Modify: `tasks/clawperch-v5-development-checklist.md`

- [ ] **Step 1: Write failing compact row component test**

Assert collapsed row shows only Agent name, status, short task, heartbeat, and expand button. Assert it does not show recent event, token cost, tool-call count, or queue details.

- [ ] **Step 2: Write failing expanded row test**

Assert expanded row shows recent event, token/cost, tool/runtime counts, queue context, and next-step actions.

- [ ] **Step 3: Write failing drawer preservation test**

Assert selected Agent detail remains visible with a warning when current filters hide the selected Agent.

- [ ] **Step 4: Implement components**

Use Chinese copy from `apps/desktop/src/features/copy.ts`. Keep internal props typed in English.

Collapsed row layout contract:

```text
Agent | status label | task short name | heartbeat | expand affordance
```

Expanded row and drawer may show:

```text
recent event
token/cost summary
tool/runtime counts
queue position
safe/guarded action buttons
evidence availability
```

- [ ] **Step 5: Verify UI components**

Run:

```bash
pnpm --filter @clawperch/desktop test -- --run Agent
pnpm --filter @clawperch/desktop typecheck
pnpm --filter @clawperch/desktop build
git diff --check
```

Expected: component tests, typecheck, and build PASS.

- [ ] **Step 6: Commit**

```bash
git add apps/desktop/src/features apps/desktop/src/app apps/desktop/src/styles tasks/clawperch-v5-development-checklist.md
git commit -m "feat: 迁移 Agent Mission Control 前端"
```

## Task 5: Runtime Adapter Package Promotion

**Files:**
- Create: `packages/runtime-adapter/py/pyproject.toml`
- Create: `packages/runtime-adapter/py/clawperch_adapter/__init__.py`
- Create: `packages/runtime-adapter/py/clawperch_adapter/cli.py`
- Create: `packages/runtime-adapter/py/clawperch_adapter/providers.py`
- Create: `packages/runtime-adapter/py/clawperch_adapter/sanitize.py`
- Create: `packages/runtime-adapter/py/clawperch_adapter/map_snapshot.py`
- Create: `packages/runtime-adapter/py/clawperch_adapter/summary.py`
- Create: `packages/runtime-adapter/py/tests/test_runtime_adapter.py`
- Create: `packages/runtime-adapter/fixtures/openclaw_agents.json`
- Create: `packages/runtime-adapter/fixtures/codex_sessions.json`
- Create: `packages/runtime-adapter/fixtures/local_scanner.json`
- Create: `packages/runtime-adapter/fixtures/logs_source.json`
- Modify: `tasks/clawperch-v5-development-checklist.md`

- [ ] **Step 1: Copy V4.8 adapter fixtures**

Copy fixture contents from:

```text
docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/fixtures/
```

To:

```text
packages/runtime-adapter/fixtures/
```

- [ ] **Step 2: Write failing adapter package tests**

Tests must prove:

```text
fixture sources generate schema-valid Runtime Snapshot
one degraded source returns exit code 10 and valid snapshot
missing privacy mode returns exit code 20
privacy probe fields return exit code 30
invalid source config returns exit code 40
unexpected provider error returns exit code 50 with sanitized summary
```

- [ ] **Step 3: Run failing tests**

Run:

```bash
python3 -m pytest packages/runtime-adapter/py/tests -q
```

Expected: FAIL because package implementation does not exist.

- [ ] **Step 4: Implement adapter CLI**

`cli.py` accepts:

```text
generate --sources <path> --output <path> --mode fixture|local-readonly --privacy strict
```

Implementation sequence:

```text
parse args
read source config
load enabled providers
read source
sanitize source
map partial snapshots
compose Runtime Snapshot v2
validate privacy markers
write output
print sanitized AdapterRunSummary
exit with mapped code
```

- [ ] **Step 5: Verify adapter package**

Run:

```bash
python3 -m pytest packages/runtime-adapter/py/tests -q
python3 -m clawperch_adapter.cli generate --sources packages/runtime-adapter/fixtures/source-config.fixture.json --output /tmp/clawperch-runtime-snapshot.json --mode fixture --privacy strict
git diff --check
```

Expected: tests PASS and generated snapshot validates.

- [ ] **Step 6: Commit**

```bash
git add packages/runtime-adapter tasks/clawperch-v5-development-checklist.md
git commit -m "feat: 提升 Runtime Adapter 为本地包"
```

## Task 6: Tauri Local Runtime Service

**Files:**
- Create: `apps/desktop/src-tauri/src/adapter_runner/mod.rs`
- Create: `apps/desktop/src-tauri/src/adapter_runner/runner.rs`
- Create: `apps/desktop/src-tauri/src/commands/runtime_snapshot.rs`
- Create: `apps/desktop/src-tauri/src/runtime_error.rs`
- Create: `apps/desktop/src-tauri/tests/runtime_snapshot_command.rs`
- Modify: `apps/desktop/src/services/runtimeSnapshotService.ts`
- Modify: `apps/desktop/src/features/runtime-snapshot/runtimeSnapshotStore.test.ts`
- Modify: `apps/desktop/src-tauri/src/main.rs`
- Modify: `tasks/clawperch-v5-development-checklist.md`

- [ ] **Step 1: Write failing Tauri command integration test**

Test `refresh_runtime_snapshot` returns `CommandResponse<RuntimeSnapshot>` in fixture mode and maps adapter exit code `20` to `AdapterValidationFailed`.

- [ ] **Step 2: Write failing frontend service test**

Mock Tauri `invoke` and assert:

```text
ok true -> validated snapshot result
ok false AdapterValidationFailed -> typed adapter error
ok false SourceDegraded -> typed degraded result
raw exception -> Unknown retryable runtime error
```

- [ ] **Step 3: Implement command envelope and adapter runner**

Rust structs:

```rust
pub struct CommandResponse<T> {
    pub ok: bool,
    pub data: Option<T>,
    pub error: Option<RuntimeError>,
    pub request_id: String,
    pub completed_at: String,
}
```

Adapter runner behavior:

```text
reject concurrent refresh by returning in-flight requestId
invoke Python sidecar with bounded timeout
read output file
map exit code to RuntimeError
return last valid snapshot on recoverable failure when available
```

- [ ] **Step 4: Verify runtime service**

Run:

```bash
cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml runtime_snapshot
pnpm --filter @clawperch/desktop test -- --run runtimeSnapshotService
pnpm --filter @clawperch/desktop typecheck
git diff --check
```

Expected: all tests PASS.

- [ ] **Step 5: Commit**

```bash
git add apps/desktop/src-tauri apps/desktop/src/services apps/desktop/src/features/runtime-snapshot tasks/clawperch-v5-development-checklist.md
git commit -m "feat: 通过 Tauri 刷新运行时快照"
```

## Task 7: SQLite Settings and Snapshot Persistence

**Files:**
- Create: `apps/desktop/src-tauri/src/storage/mod.rs`
- Create: `apps/desktop/src-tauri/src/storage/migrations.rs`
- Create: `apps/desktop/src-tauri/src/storage/settings.rs`
- Create: `apps/desktop/src-tauri/src/storage/snapshots.rs`
- Create: `apps/desktop/src-tauri/src/commands/settings.rs`
- Create: `apps/desktop/src-tauri/tests/storage_migrations.rs`
- Create: `apps/desktop/src/services/settingsService.ts`
- Create: `apps/desktop/src/features/settings/SettingsPanel.test.tsx`
- Modify: `apps/desktop/src/features/settings/SettingsPanel.tsx`
- Modify: `apps/desktop/src-tauri/src/main.rs`
- Modify: `tasks/clawperch-v5-development-checklist.md`

- [ ] **Step 1: Write failing migration tests**

Tests:

```text
empty database creates schema_migrations, settings, source_configs, runtime_snapshots, adapter_runs, command_audits
invalid settings value is rejected before write
settings round-trip validates after read
snapshot retention keeps latest 25 by default
```

- [ ] **Step 2: Implement migrations and settings commands**

Commands:

```text
get_settings
save_settings
```

Settings schema:

```text
refreshIntervalSeconds: number between 15 and 3600
privacyMode: strict
runtimeMode: fixture | local-readonly | local-guarded
snapshotRetentionCount: number between 1 and 100
debugRetentionEnabled: boolean
```

- [ ] **Step 3: Implement SettingsPanel tests and UI**

Assert:

```text
current mode visible
privacy strict visible
refresh interval persists through service
reset-to-safe-defaults restores fixture mode and strict privacy
```

- [ ] **Step 4: Verify persistence**

Run:

```bash
cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml storage
pnpm --filter @clawperch/desktop test -- --run SettingsPanel
pnpm --filter @clawperch/desktop typecheck
git diff --check
```

Expected: all tests PASS.

- [ ] **Step 5: Commit**

```bash
git add apps/desktop/src-tauri apps/desktop/src/services apps/desktop/src/features/settings tasks/clawperch-v5-development-checklist.md
git commit -m "feat: 添加本地设置和快照持久化"
```

## Task 8: Command Broker MVP

**Files:**
- Create: `apps/desktop/src-tauri/src/command_broker/mod.rs`
- Create: `apps/desktop/src-tauri/src/command_broker/contracts.rs`
- Create: `apps/desktop/src-tauri/src/command_broker/broker.rs`
- Create: `apps/desktop/src-tauri/src/commands/command_broker.rs`
- Create: `apps/desktop/src-tauri/tests/command_broker.rs`
- Create: `apps/desktop/src/services/commandService.ts`
- Create: `apps/desktop/src/features/command-center/CommandPreviewDialog.tsx`
- Create: `apps/desktop/src/features/command-center/CommandPreviewDialog.test.tsx`
- Modify: `apps/desktop/src/features/command-center/CommandDock.tsx`
- Modify: `tasks/clawperch-v5-development-checklist.md`

- [ ] **Step 1: Write failing broker tests**

Tests:

```text
unknown commandId returns CommandBlocked
refresh_runtime_snapshot is safe
open_log_summary is safe
preview_retry_task is guarded and requires approval
guarded command with stale snapshot is blocked
execute_shell_command is dangerous and always blocked
every command attempt creates audit metadata
```

- [ ] **Step 2: Write failing UI command tests**

Assert:

```text
safe command preview is visible
guarded command approval copy is visible
dangerous command blocked state is visible
component output does not contain shell strings
```

- [ ] **Step 3: Implement broker contracts**

Contracts:

```text
CommandRequest
CommandPreview
CommandResult
CommandRiskLevel
CommandStatus
```

Allowed command IDs:

```text
refresh_runtime_snapshot
open_log_summary
focus_agent
preview_retry_task
request_agent_recover
rollback_last_command
execute_shell_command
```

- [ ] **Step 4: Verify Command Broker**

Run:

```bash
cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml command_broker
pnpm --filter @clawperch/desktop test -- --run Command
pnpm --filter @clawperch/desktop typecheck
git diff --check
```

Expected: all tests PASS.

- [ ] **Step 5: Commit**

```bash
git add apps/desktop/src-tauri apps/desktop/src/services apps/desktop/src/features/command-center tasks/clawperch-v5-development-checklist.md
git commit -m "feat: 添加 Command Broker 安全模型"
```

## Task 9: E2E, Sensitive Marker Scan, and Visual Regression

**Files:**
- Create: `apps/desktop/playwright.config.ts`
- Create: `apps/desktop/e2e/fixture-mode.spec.ts`
- Create: `apps/desktop/e2e/agent-density.spec.ts`
- Create: `apps/desktop/e2e/command-preview.spec.ts`
- Create: `scripts/verify_sensitive_markers.py`
- Create: `scripts/verify_v5_local.py`
- Modify: `package.json`
- Modify: `README.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`

- [ ] **Step 1: Write failing Playwright journeys**

Journeys:

```text
launch fixture mode
render base Agent snapshot
render 20-Agent density
render 50-Agent density
filter offline Agents
open failed-command detail
preserve selected detail when filter hides selected Agent
preview safe command
show guarded command block state
open settings and persist refresh interval
```

- [ ] **Step 2: Write sensitive marker scan**

`scripts/verify_sensitive_markers.py` scans:

```text
apps/desktop/e2e/.artifacts
packages/runtime-adapter/fixtures
packages/runtime-adapter/py/tests/.artifacts
```

Forbidden markers:

```text
RAW_PROMPT_SHOULD_NOT_LEAK
SECRET_VALUE_SHOULD_NOT_LEAK
API_KEY_SHOULD_NOT_LEAK
FULL_COMMAND_SHOULD_NOT_LEAK
FULL_LOG_BODY_SHOULD_NOT_LEAK
UNAUTHORIZED_FILE_CONTENT_SHOULD_NOT_LEAK
```

- [ ] **Step 3: Implement app hooks needed by journeys**

Add stable `data-testid` attributes only for dense operational controls where accessible role/name is insufficient:

```text
agent-row
agent-detail-drawer
runtime-mode-badge
source-health-panel
command-preview-dialog
settings-panel
```

- [ ] **Step 4: Verify E2E and scans**

Run:

```bash
pnpm --filter @clawperch/desktop test:e2e
python3 scripts/verify_sensitive_markers.py
pnpm test
pnpm typecheck
pnpm build
git diff --check
```

Expected: all commands PASS.

- [ ] **Step 5: Commit**

```bash
git add apps/desktop/e2e apps/desktop/playwright.config.ts scripts package.json README.md tasks/clawperch-v5-development-checklist.md
git commit -m "test: 添加 V5 端到端和隐私验证"
```

## Task 10: Packaging and Release Candidate Smoke

**Files:**
- Create: `scripts/verify_v5_release_candidate.py`
- Create: `docs/release/clawperch-v5-mvp-qa.md`
- Create: `docs/release/clawperch-v5-mvp-release-notes.md`
- Modify: `apps/desktop/src-tauri/tauri.conf.json`
- Modify: `README.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`
- Modify: `tasks/todo.md`

- [ ] **Step 1: Write release smoke checklist**

`docs/release/clawperch-v5-mvp-qa.md` includes:

```text
launch packaged app
confirm fixture mode badge
manual refresh
switch filters/search
select Agent and expand row
verify selected hidden-detail warning
preview safe command
attempt guarded command and confirm block
change refresh interval and restart app
scan visible UI for forbidden markers
```

- [ ] **Step 2: Add packaged build verification script**

`scripts/verify_v5_release_candidate.py` runs:

```text
pnpm install --frozen-lockfile
pnpm test
pnpm typecheck
pnpm build
pnpm --filter @clawperch/desktop test:e2e
python3 -m pytest packages/runtime-adapter/py/tests -q
python3 scripts/verify_sensitive_markers.py
cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml
```

- [ ] **Step 3: Run release verification**

Run:

```bash
python3 scripts/verify_v5_release_candidate.py
git diff --check
```

Expected: release verification PASS.

- [ ] **Step 4: Update task logs**

Update:

```text
tasks/clawperch-v5-development-checklist.md
tasks/todo.md
```

Record verification commands and any deferred scope.

- [ ] **Step 5: Commit**

```bash
git add scripts docs/release apps/desktop/src-tauri/tauri.conf.json README.md tasks/clawperch-v5-development-checklist.md tasks/todo.md
git commit -m "chore: 准备 ClawPerch V5 MVP 发布候选验证"
```

## Final Verification Before Review

Run:

```bash
pnpm test
pnpm typecheck
pnpm build
pnpm --filter @clawperch/desktop test:e2e
python3 -m pytest packages/runtime-adapter/py/tests -q
python3 scripts/verify_sensitive_markers.py
cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml
git diff --check
```

Expected: every command PASS on the V5 implementation branch.

## Review and Merge Gate

- Confirm `tasks/clawperch-v5-development-checklist.md` has evidence for every completed checkbox.
- Confirm `tasks/todo.md` records the V5 MVP implementation review.
- Confirm compact Agent rows are still collapsed by default.
- Confirm Runtime Snapshot validation runs before render and persistence.
- Confirm UI, SQLite, generated snapshots, logs, and command audits pass sensitive marker scan.
- Confirm dangerous commands remain blocked.
- Confirm release notes state fixture/local-readonly limitations.
