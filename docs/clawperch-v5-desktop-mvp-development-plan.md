# ClawPerch V5 Desktop MVP Development Plan

> Date: 2026-07-24  
> Status: proposed engineering plan  
> Scope: turn the V4.8 prototype and Runtime Adapter spike into a real local desktop MVP.

## 1. Executive Summary

ClawPerch should move from prototype validation into a local-first desktop MVP. The next phase should not build a cloud backend or a large team dashboard. The product has been shaped as a lightweight desktop mission-control surface for OpenClaw and Codex agents, so the first working software should prove three things:

1. A desktop shell can host the Agent Mission Control experience with good window, tray, and refresh behavior.
2. The UI can consume `clawperch.agent-runtime-state.v2` through a stable contract instead of reading runtime sources directly.
3. Runtime data, logs, commands, and privacy cleaning stay behind a Runtime Adapter boundary.

Recommended stack:

- **Desktop shell:** Tauri.
- **Frontend:** React, TypeScript, Vite.
- **Local adapter:** keep the existing Python adapter first, launched or invoked by the desktop layer as a local sidecar/process; migrate selected pieces to Rust only when the boundary is stable.
- **Contract:** JSON Schema for `clawperch.agent-runtime-state.v2`, shared by frontend tests, adapter tests, and desktop integration tests.
- **Persistence:** local SQLite for settings, source configuration, snapshots, and command audit metadata.
- **Backend scope:** local runtime services only. No remote server for V5 MVP.

The core engineering strategy is to migrate the static prototype into a componentized desktop app without weakening the compact Agent-row interaction model, while hardening the adapter and command boundaries before connecting real runtime sources.

### 1.1 Engineering Principles

V5 implementation should optimize for correctness and boundary clarity over speed of visible UI scaffolding:

- **Contract-first:** Runtime Snapshot schema and validation must exist before production UI relies on new fields.
- **Local-first:** all MVP features must work without a remote backend or hosted service.
- **Read-only by default:** real source integrations begin as observation only; mutation requires an explicit Command Broker path.
- **Privacy by construction:** sensitive data is removed before persistence, UI rendering, logging, or command audit storage.
- **Small vertical slices:** each milestone should produce a running app or verified package, not a broad half-built layer.
- **Prototype parity:** the V4 compact-row interaction rules are treated as regression requirements, not inspiration.
- **No hidden magic:** adapter source paths, refresh cadence, command risk, and source health must be visible to the user.

### 1.2 Success Metrics

The MVP is successful when these observable metrics are true on a clean checkout:

- Desktop cold start to first rendered fixture snapshot is under 3 seconds on a developer laptop.
- Manual refresh returns either a valid Runtime Snapshot or a typed adapter error within 5 seconds.
- 50-Agent fixture remains scannable without row-height jumps or detail drawer resets.
- Snapshot validation catches malformed provider output before the frontend renders it.
- Sensitive marker scan passes across generated snapshots, rendered DOM, logs, and SQLite rows.
- A safe command can be previewed, audited, executed or blocked, and reflected in the next snapshot.

## 2. Current Baseline

The repository currently contains a validated V4 prototype line:

- Static SVG/PNG prototype assets under `docs/prototypes/clawperch-sci-fi-v4/`.
- Interactive Agent Mission Control prototype under `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/`.
- Adapter-generated Runtime Snapshot at `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/agent_runtime_state.json`.
- Runtime Adapter fixtures and generator under `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/`.
- Verifiers for prototype assets, interactive HTML, adapter output, privacy markers, and JavaScript syntax.

The important product and engineering constraints already learned:

- Chinese should remain the default language for ClawPerch-facing copy, specs, and plans.
- Default Agent list entries must remain compact single-line horizontal bars.
- Queue, cost, recent events, tool-call counts, and explanatory context belong in expanded rows or the detail drawer.
- Mission Control patterns should be used at the information-architecture level only: command/search, task pipeline, activity stream, governance gates, and operational controls.
- Raw prompt, secrets, full shell commands, and unauthorized log bodies must not be displayed in UI output.

## 3. Product Scope

### 3.1 V5 MVP Goals

V5 MVP should deliver a usable local desktop app that can run on a developer workstation and demonstrate the full loop:

1. Launch ClawPerch as a desktop app.
2. Load Runtime Snapshot data from a local adapter source.
3. Render Agent Mission Control with compact Agent rows, filters, search, detail drawer, runtime summary, governance signals, and source health.
4. Refresh runtime state on a predictable interval and show loading, stale, offline, and adapter-error states.
5. Persist local settings such as refresh interval, privacy mode, source enablement, and window preference.
6. Route user actions through a Command Broker that distinguishes safe, guarded, and dangerous commands.
7. Keep all sensitive runtime data behind adapter-side privacy cleaning.

### 3.2 Non-Goals

V5 MVP should explicitly avoid:

- Cloud backend, hosted synchronization, multi-user permissions, billing, or org administration.
- Direct UI calls to OpenClaw, Codex session stores, filesystem scanners, or logs.
- Real dangerous command execution.
- Full plugin marketplace or arbitrary source connectors.
- Rebuilding the visual design from scratch.
- Replacing the Runtime Adapter contract before it has real integration pressure.

## 4. Recommended Architecture

```text
┌────────────────────────────────────────────────────────────────────┐
│                          Tauri Desktop App                          │
│                                                                    │
│  ┌──────────────────────── React Frontend ───────────────────────┐  │
│  │ App Shell                                                     │  │
│  │ Agent Mission Control                                         │  │
│  │ Runtime Snapshot Store                                        │  │
│  │ Command UI                                                    │  │
│  │ Settings UI                                                   │  │
│  └──────────────────────────────┬────────────────────────────────┘  │
│                                 │ Tauri commands / local IPC        │
│  ┌──────────────────────────────▼────────────────────────────────┐  │
│  │ Local Runtime Service                                          │  │
│  │ - Adapter runner                                               │  │
│  │ - Snapshot cache                                               │  │
│  │ - Command Broker                                               │  │
│  │ - Settings store                                               │  │
│  └──────────────────────────────┬────────────────────────────────┘  │
└─────────────────────────────────┼───────────────────────────────────┘
                                  │ sanitized local source reads
             ┌────────────────────┼────────────────────┐
             │                    │                    │
     OpenClaw source       Codex source          Local scanner
             │                    │                    │
             └────────────────────┴──────────── Logs source
                                  │
                         Runtime Snapshot v2
```

### 4.1 Architectural Rules

- Frontend consumes Runtime Snapshots only.
- Runtime Adapter owns source-specific parsing, mapping, privacy cleaning, and source health.
- Command Broker owns command classification, approval requirement, rollback metadata, and audit metadata.
- Desktop shell owns process lifecycle, filesystem permission prompts, tray/window behavior, and local persistence.
- Schema validation happens at every boundary: adapter output, desktop command response, frontend fixture tests, and integration tests.

### 4.2 Architecture Decision Records

Create explicit ADR files when implementation begins:

```text
docs/architecture/adr-0001-desktop-shell-tauri.md
docs/architecture/adr-0002-runtime-snapshot-contract.md
docs/architecture/adr-0003-python-adapter-sidecar.md
docs/architecture/adr-0004-local-sqlite-persistence.md
docs/architecture/adr-0005-command-broker-safety-model.md
```

Each ADR should include:

- context and constraints,
- decision,
- alternatives considered,
- consequences,
- verification required before reversal,
- owner and review date.

ADR decisions should be short and durable. Detailed implementation steps belong in `docs/superpowers/plans/`, not ADRs.

### 4.3 Runtime Modes

V5 should support three explicit runtime modes:

| Mode | Purpose | Data source | Command behavior |
| --- | --- | --- | --- |
| `fixture` | deterministic development and screenshots | checked-in fixtures | commands simulated only |
| `local-readonly` | first real workstation integration | explicitly configured local sources | safe commands only |
| `local-guarded` | post-MVP controlled mutation | configured local sources with approval rules | safe + guarded commands through broker |

The app must show the current mode in the Runtime Snapshot panel. Hidden mode switches are not acceptable because they make source trust and command risk unclear.

### 4.4 Trust Boundaries

Trust boundary rules:

- OpenClaw, Codex, local process scans, and logs are untrusted input.
- Runtime Adapter output is trusted only after schema validation and privacy scan.
- Tauri command responses are trusted only after TypeScript validation in the frontend service layer.
- SQLite rows are not trusted when read back; they must be parsed through the same settings/audit schemas.
- UI event handlers are not authority boundaries. They only submit intents.

### 4.5 End-to-End Data Flow

Normal refresh flow:

```text
Frontend requests refresh
  -> Tauri command: refresh_runtime_snapshot
  -> Local Runtime Service creates adapter run record
  -> Adapter reads enabled providers
  -> Providers return source snapshots and source health
  -> Sanitizer removes sensitive data
  -> Mapper builds Runtime Snapshot v2
  -> Schema validator accepts or rejects snapshot
  -> Snapshot cache stores accepted snapshot
  -> Frontend receives typed snapshot or typed error
  -> UI updates runtime panels, Agent rows, drawer, and governance signals
```

Failure flow:

```text
Provider fails or emits malformed data
  -> Adapter records source-level error
  -> If partial snapshot is safe, sourceHealth marks degraded
  -> If snapshot contract is invalid, adapter returns AdapterValidationError
  -> Frontend preserves previous valid snapshot when available
  -> UI shows stale/error banner and degraded source details
```

The UI should never render a partially validated snapshot unless the adapter explicitly marks it as safe and schema-valid.

## 5. Technology Decisions

### 5.1 Desktop Shell: Tauri

Tauri is recommended for V5 because ClawPerch is local-first, permission-sensitive, and should be lightweight. Tauri also fits a future where local scanning and source integration need explicit native permissions.

Use Tauri if:

- Small app footprint matters.
- Local filesystem/process access must be explicit and narrow.
- Rust can eventually host stable adapter and command-broker functions.
- The UI can remain standard web technology.

Do not choose Electron for V5 unless Tauri blocks a required capability. Electron would be easier for Node-heavy integrations, but it increases package size and makes the local security boundary less attractive for a small desktop widget.

Tauri implementation requirements:

- Disable broad filesystem access by default.
- Expose only named commands required by the frontend service layer.
- Keep sidecar invocation paths deterministic and configured through app settings.
- Treat command arguments as untrusted even though they originate from the local UI.
- Return typed errors instead of stringly-typed failures.
- Keep tray/menu behavior thin; operational state belongs in React, not native menus.

Initial Tauri commands should be limited to:

```text
get_app_info
get_settings
save_settings
get_runtime_snapshot
refresh_runtime_snapshot
preview_command
record_command_approval
execute_safe_command
open_log_summary
```

Commands outside this list require an ADR or an implementation-plan change.

### 5.2 Frontend: React + TypeScript + Vite

React and TypeScript are recommended because the existing interactive prototype is already a stateful UI with repeated rows, filters, drawers, commands, and derived runtime state. TypeScript should own the Runtime Snapshot types and make UI regressions visible earlier.

Frontend should use:

- React function components.
- TypeScript strict mode.
- Vite for development and build.
- CSS modules or scoped CSS files first; avoid adopting a full component library until repeated UI primitives justify it.
- Playwright for visual and interaction checks.

Frontend dependency rules:

- Prefer platform APIs and small libraries over heavy UI kits.
- Use `@tanstack/react-virtual` only when real row counts or Playwright density tests show it is needed.
- Use a schema validation library such as Zod or generated JSON Schema validators at service boundaries.
- Avoid global CSS resets that could destabilize prototype-derived spacing.
- Avoid animation libraries in V5 unless they solve a concrete state transition; density and clarity matter more than motion.

State management decision:

- Start with React context + reducer or a small store such as Zustand for runtime UI state.
- Do not introduce Redux unless cross-window synchronization, time-travel debugging, or plugin state makes it necessary.
- Keep server/local-runtime calls in a typed service layer; components should not invoke Tauri commands directly.

### 5.3 Local Adapter: Python First, Rust Later

The existing adapter and verifiers are Python stdlib scripts. V5 should preserve that momentum:

- Keep Python adapter as the first local sidecar/generator.
- Wrap it behind a local runtime service interface.
- Validate its output using JSON Schema and the existing adapter tests.
- Migrate stable, performance-sensitive, or permission-sensitive logic to Rust only after real source integration proves the shape.

This avoids rewriting working adapter logic before the desktop UI has proven its integration requirements.

Sidecar invocation strategy:

1. Desktop runtime calls a stable adapter CLI command with explicit input and output paths.
2. Adapter writes a temporary snapshot file and exits with a structured status code.
3. Desktop runtime reads, validates, and stores the snapshot.
4. The temporary file is deleted after successful persistence unless debug mode keeps it.

The adapter CLI should support:

```bash
clawperch-adapter generate \
  --sources <source-config.json> \
  --output <runtime-snapshot.json> \
  --mode fixture|local-readonly \
  --privacy strict
```

Exit codes:

| Code | Meaning | UI behavior |
| --- | --- | --- |
| `0` | snapshot generated | update UI |
| `10` | one or more sources degraded but snapshot valid | update UI with warning |
| `20` | snapshot validation failed | keep previous snapshot, show error |
| `30` | privacy sanitizer blocked output | keep previous snapshot, show privacy error |
| `40` | source configuration invalid | show settings error |
| `50` | unexpected adapter failure | keep previous snapshot, show adapter failure |

### 5.4 Persistence: SQLite

Use SQLite for local persistence because settings, source health history, snapshots, and command audit records are relational enough to benefit from a small durable store.

Initial tables:

- `settings`
- `source_configs`
- `runtime_snapshots`
- `command_audits`
- `adapter_runs`

No cloud persistence should be introduced in V5.

SQLite rules:

- Use append-only audit records for command attempts.
- Store only the latest N Runtime Snapshots, with N configurable and defaulting to a small number such as 25.
- Store settings as typed JSON only if schema validation runs before writes and after reads.
- Use migrations from the first persistence commit; do not rely on implicit schema creation hidden inside app startup.
- Avoid storing full adapter stdout/stderr; store summarized error codes and sanitized messages.

### 5.5 Package Manager and Tooling

Recommended tooling:

- `pnpm` for workspace package management.
- `npm` only if the repo prefers zero additional tooling; choose one and document it in the first app scaffold commit.
- `ruff` and `pytest` for Python adapter once it moves into `packages/runtime-adapter`.
- Rustfmt and Clippy for Tauri backend code.
- Playwright for end-to-end and visual checks.

Initial root commands should converge toward:

```bash
pnpm install
pnpm lint
pnpm typecheck
pnpm test
pnpm build
pnpm test:e2e
python3 -m pytest packages/runtime-adapter/py/tests
cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml
cargo clippy --manifest-path apps/desktop/src-tauri/Cargo.toml -- -D warnings
```

### 5.6 Dependency Policy

- Commit lock files.
- Prefer actively maintained libraries with small transitive dependency trees.
- Add dependencies in the same commit as the code that proves they are necessary.
- Document any native dependency needed for Tauri builds.
- Run dependency audit before release candidate milestones.

## 6. Target Repository Structure

The implementation should introduce a real app directory while preserving the prototype as reference material.

```text
apps/
  desktop/
    package.json
    src/
      main.tsx
      app/
      components/
      features/
        agent-fleet/
        runtime-snapshot/
        command-center/
        settings/
      stores/
      styles/
      test/
    src-tauri/
      Cargo.toml
      src/
        main.rs
        commands/
        storage/
        adapter_runner/
        command_broker/
packages/
  runtime-contract/
    schema/
      runtime-snapshot-v2.schema.json
    src/
      types.ts
      validate.ts
    tests/
packages/
  runtime-adapter/
    py/
      clawperch_adapter/
      tests/
    fixtures/
docs/
  clawperch-v5-desktop-mvp-development-plan.md
  prototypes/
  superpowers/
```

Migration rule:

- Existing `docs/prototypes/...` remains the design and regression reference.
- New app code should not import from `docs/prototypes/...`.
- Fixture data may be copied or promoted into `packages/runtime-adapter/fixtures/` when implementation begins.

## 7. Frontend Development Plan

### 7.1 Frontend Responsibilities

The frontend is responsible for:

- Rendering Agent Mission Control.
- Providing filtering, search, selection, expanded row state, drawer state, scenario/fixture switching in development mode, and settings UI.
- Displaying adapter errors, source health, loading, stale, offline, and no-data states.
- Presenting command choices and approval prompts.
- Never executing commands directly.
- Never parsing raw provider logs or secrets.

### 7.2 Component Boundaries

Recommended feature/component split:

- `AppShell`
  - top-level desktop layout, navigation, status strip, window-safe spacing.
- `RuntimeSnapshotPanel`
  - refresh policy, updated-at, source health, privacy mode, cost summary.
- `AgentFleetView`
  - filters, search, row list, empty states.
- `AgentRow`
  - compact default row and expanded row content.
- `AgentDetailDrawer`
  - selected Agent details, latest events, task context, evidence availability.
- `TaskPipeline`
  - task stage summary and queue health.
- `ActivityStream`
  - normalized event list.
- `GovernancePanel`
  - approvals, cost risk, offline runtime, log evidence gaps.
- `CommandDock`
  - safe/guarded/dangerous command presentation; no execution logic.
- `SettingsPanel`
  - refresh interval, source toggles, privacy mode, storage retention.

Component design rules:

- Components receive typed props and callbacks; they do not import stores unless they are route/page-level containers.
- Feature containers perform data selection and command dispatch.
- Presentational components render deterministic states and can be tested with fixtures.
- Compound components are acceptable for dense controls such as filter bars or tabs.
- Repeated row components must use stable dimensions so expanded content does not resize collapsed rows.
- Drawer components must preserve focus and restore focus to the originating row on close.

Suggested component files:

```text
apps/desktop/src/features/agent-fleet/AgentFleetView.tsx
apps/desktop/src/features/agent-fleet/AgentRow.tsx
apps/desktop/src/features/agent-fleet/AgentRowExpandedContext.tsx
apps/desktop/src/features/agent-fleet/AgentDetailDrawer.tsx
apps/desktop/src/features/agent-fleet/agentFleetSelectors.ts
apps/desktop/src/features/runtime-snapshot/RuntimeSnapshotPanel.tsx
apps/desktop/src/features/runtime-snapshot/runtimeSnapshotService.ts
apps/desktop/src/features/command-center/CommandDock.tsx
apps/desktop/src/features/command-center/CommandPreviewDialog.tsx
apps/desktop/src/features/settings/SettingsPanel.tsx
```

### 7.3 Frontend State Model

Use one explicit runtime store:

```text
RuntimeSnapshotStore
- snapshot
- status: idle | loading | ready | stale | error
- selectedAgentId
- expandedAgentId
- filter
- searchQuery
- lastRefreshStartedAt
- lastRefreshCompletedAt
- adapterError
```

State invariants:

- `selectedAgentId` may refer to an Agent hidden by current filter.
- Detail drawer must not clear when the active Agent is filtered out; it must show the filtered-detail warning.
- `expandedAgentId` controls inline expansion; no row is expanded by default.
- Filters and search derive visible rows from the latest snapshot; they do not mutate snapshot data.
- Commands are presented based on `allowedActionIds` and command templates.

Derived selectors should be explicit and tested:

```text
selectAgentsByStatus(snapshot)
selectVisibleAgents(snapshot, filter, searchQuery)
selectAgentDetail(snapshot, selectedAgentId)
selectFilteredDetailState(snapshot, selectedAgentId, visibleAgents)
selectAvailableCommands(snapshot, agentId)
selectRuntimeHealth(snapshot)
selectGovernanceSummary(snapshot)
```

Sorting rule:

```text
statusDefinitions.sortRank ASC
heartbeat.offline DESC within same risk group
heartbeat.stale DESC within same risk group
priority/risk signal DESC when task exists
name ASC as deterministic tie-breaker
```

The selector tests should prove blocked, failed, offline, and stale Agents remain discoverable near the top without hardcoding individual fixture names in component logic.

### 7.4 Frontend Service Layer

The frontend should isolate Tauri calls behind services:

```text
runtimeSnapshotService.refresh(): Promise<RuntimeSnapshotResult>
settingsService.load(): Promise<Settings>
settingsService.save(patch: SettingsPatch): Promise<Settings>
commandService.preview(request: CommandRequest): Promise<CommandPreview>
commandService.executeSafe(request: CommandRequest): Promise<CommandResult>
```

Service-layer rules:

- Validate every Tauri response before updating stores.
- Convert backend error codes into typed UI states.
- Never let components inspect raw exception objects.
- Keep retry logic inside services or stores, not inside presentational components.
- Use exponential backoff only for manual refresh retries triggered by the runtime store; do not silently hammer local sources.

### 7.5 Frontend Error Boundaries

Use error boundaries at feature level:

- `AppErrorBoundary` for unrecoverable app shell failures.
- `RuntimePanelErrorBoundary` for rendering failures in status panels.
- `AgentFleetErrorBoundary` for row/drawer rendering failures.

Error boundaries must display sanitized summaries only. They should offer a retry or reload action and should never show raw adapter stderr, stack traces, raw prompts, file contents, or full commands.

### 7.6 Frontend Performance Budget

Initial performance budget:

| Area | Budget | Verification |
| --- | --- | --- |
| First fixture render | under 3 seconds cold start | Playwright app launch timing |
| Manual refresh UI response | loading state visible within 150 ms | component/e2e test |
| 50-Agent filter update | under 100 ms after debounce | selector benchmark or UI timing test |
| Row height stability | collapsed rows do not jump | screenshot comparison |
| Bundle growth | reviewed per milestone | build output diff |

If 50-Agent UI becomes sluggish, first optimize selectors and memoization. Add virtualization only after tests prove row rendering is the bottleneck.

### 7.7 Accessibility Requirements

Minimum requirements:

- All buttons and icon-only controls have accessible names.
- Agent rows support keyboard selection with arrow keys, Enter, Space, and Escape where appropriate.
- Detail drawer traps focus when modal-like and restores focus when closed.
- Status colors have text labels; color is not the only signal.
- Loading, error, and source-degraded states are announced through appropriate live regions when disruptive.
- Compact rows remain readable at expected desktop zoom levels.

### 7.8 Frontend Testing

Required frontend tests:

- Unit tests for filtering, search, sorting, selected Agent preservation, and command availability.
- Component tests for compact row rendering and expanded row rendering.
- Accessibility checks for keyboard focus and button labels.
- Playwright tests for:
  - default 6/8 Agent render,
  - 20 and 50 Agent density,
  - offline filter,
  - failed command detail,
  - filtered-out selected detail warning,
  - settings persistence.
- Visual screenshot checks against the V4 prototype interaction rules.

Definition of done for frontend migration:

- The default Agent row remains compact.
- The first viewport reads as an operational desktop tool, not a landing page.
- Loading, empty, error, stale, offline, and filtered-detail states are visible and testable.
- No raw prompt, secret, or full shell command appears in rendered DOM or snapshots.

### 7.9 UI Copy and Localization

V5 should keep user-facing copy in Chinese by default. Prepare for localization without overbuilding:

- Put high-traffic copy in a simple `copy.ts` module per feature.
- Keep internal identifiers in English and user-facing labels in Chinese.
- Avoid building a full i18n framework until a second locale is real.
- Tests should assert stable labels only where the label is part of a workflow or accessibility contract.

## 8. Backend and Adapter Development Plan

### 8.1 Local Runtime Service Responsibilities

The local runtime service should provide the frontend with narrow commands:

```text
get_runtime_snapshot() -> RuntimeSnapshot
refresh_runtime_snapshot() -> RuntimeSnapshot
get_settings() -> Settings
save_settings(SettingsPatch) -> Settings
preview_command(CommandRequest) -> CommandPreview
request_command_approval(CommandRequest) -> ApprovalRecord
execute_safe_command(CommandRequest) -> CommandResult
```

For V5 MVP, only safe commands should execute. Guarded commands may produce approval records and previews, but real runtime mutation can stay disabled until the safety model is proven.

Tauri command response envelope:

```text
CommandResponse<T>
- ok: boolean
- data?: T
- error?: RuntimeError
- requestId: string
- completedAt: string
```

Typed runtime errors:

```text
RuntimeError
- code: AdapterUnavailable | AdapterValidationFailed | PrivacyBlocked | SourceConfigInvalid | SourceDegraded | StorageUnavailable | CommandBlocked | CommandFailed | Unknown
- message: sanitized user-facing message
- source?: openclaw | codex | localScanner | logs | storage | commandBroker
- retryable: boolean
- evidenceEventIds?: string[]
```

Frontend should branch on error `code`, not parse `message`.

### 8.2 Runtime Adapter Provider Interface

Each source provider should implement the same conceptual interface:

```text
Provider.read_source() -> SourceSnapshot
Provider.health() -> SourceHealth
Provider.sanitize(SourceSnapshot) -> SanitizedSourceSnapshot
Provider.map(SanitizedSourceSnapshot) -> PartialRuntimeSnapshot
```

Initial providers:

- `OpenClawFixtureProvider`
- `CodexFixtureProvider`
- `LocalScannerFixtureProvider`
- `LogsFixtureProvider`

Later providers:

- `OpenClawLocalProvider`
- `CodexSessionProvider`
- `LocalProcessScannerProvider`
- `LocalEvidenceLogProvider`

Provider implementation rules:

- Providers return raw source snapshots only inside the adapter process.
- Raw snapshots are not logged or persisted.
- Each provider emits a source health record even when it returns no Agent/Task/Event data.
- Provider timeouts should be bounded and configurable; default source timeout should be short enough to keep refresh under 5 seconds.
- A single degraded provider should not block the entire snapshot if the remaining data can still satisfy schema and privacy rules.

### 8.3 Adapter Rules

Adapter output rules:

- Output schema remains `clawperch.agent-runtime-state.v2`.
- Missing source data becomes source health warnings, not silent empty arrays.
- Stale and offline are derived from `refreshPolicy.staleAfterSeconds` and `refreshPolicy.offlineAfterSeconds`.
- Logs with unavailable evidence produce explicit `log` events with empty evidence and a user-visible warning.
- All source-specific statuses must map into the known status definitions.
- Unknown statuses must fail validation in tests before they reach UI.

Adapter run lifecycle:

```text
created
  -> sources_read
  -> sanitized
  -> mapped
  -> schema_validated
  -> privacy_validated
  -> persisted
  -> returned_to_ui
```

Every adapter run should produce one sanitized summary record:

```text
AdapterRunSummary
- runId
- mode
- startedAt
- completedAt
- status: success | degraded | failed | privacy_blocked
- sourceStates
- agentCount
- taskCount
- eventCount
- errorCode
- sanitizedMessage
```

The summary may be stored. Raw provider payloads should not be stored.

### 8.4 Privacy Sanitizer

Privacy sanitizer belongs in the adapter/local runtime boundary, not in the React component layer.

It must remove or summarize:

- raw prompts,
- secret values,
- API keys,
- tokens,
- complete shell commands,
- unauthorized file contents,
- full log bodies,
- stack traces containing local sensitive paths when privacy mode is on.

Testing requirement:

- Tests must inject privacy probe fields and prove they do not appear in final Runtime Snapshot JSON.
- UI tests must scan rendered HTML for known forbidden markers.

### 8.5 Command Broker

Command Broker should classify commands:

- `safe`: read-only, UI navigation, open logs summary, refresh status.
- `guarded`: retry command, approve resume, rollback, reconnect; requires confirmation or approval record.
- `dangerous`: destructive file/process operations; not executable in V5 MVP.

Command result shape:

```text
CommandResult
- commandId
- targetKind
- targetId
- status: previewed | approved | sent | failed | rolled_back | blocked
- summary
- expectedTransition
- rollbackActionId
- auditId
- evidenceEventIds
- error
```

The UI should never build shell strings. It sends command intent, target IDs, and approval metadata only.

### 8.6 SQLite Schema Draft

Initial schema should be versioned from the first persistence milestone:

```sql
CREATE TABLE schema_migrations (
  version INTEGER PRIMARY KEY,
  applied_at TEXT NOT NULL
);

CREATE TABLE settings (
  key TEXT PRIMARY KEY,
  value_json TEXT NOT NULL,
  updated_at TEXT NOT NULL
);

CREATE TABLE source_configs (
  id TEXT PRIMARY KEY,
  provider TEXT NOT NULL,
  enabled INTEGER NOT NULL CHECK (enabled IN (0, 1)),
  config_json TEXT NOT NULL,
  created_at TEXT NOT NULL,
  updated_at TEXT NOT NULL
);

CREATE TABLE runtime_snapshots (
  id TEXT PRIMARY KEY,
  schema_version TEXT NOT NULL,
  mode TEXT NOT NULL,
  snapshot_json TEXT NOT NULL,
  agent_count INTEGER NOT NULL,
  task_count INTEGER NOT NULL,
  event_count INTEGER NOT NULL,
  created_at TEXT NOT NULL
);

CREATE TABLE adapter_runs (
  id TEXT PRIMARY KEY,
  mode TEXT NOT NULL,
  status TEXT NOT NULL,
  source_states_json TEXT NOT NULL,
  agent_count INTEGER NOT NULL,
  task_count INTEGER NOT NULL,
  event_count INTEGER NOT NULL,
  error_code TEXT,
  sanitized_message TEXT,
  started_at TEXT NOT NULL,
  completed_at TEXT
);

CREATE TABLE command_audits (
  id TEXT PRIMARY KEY,
  command_id TEXT NOT NULL,
  target_kind TEXT NOT NULL,
  target_id TEXT NOT NULL,
  risk_level TEXT NOT NULL,
  status TEXT NOT NULL,
  approval_required INTEGER NOT NULL CHECK (approval_required IN (0, 1)),
  approved_at TEXT,
  result_json TEXT,
  created_at TEXT NOT NULL
);
```

Storage rules:

- `snapshot_json`, `config_json`, and `result_json` must be schema-validated before insert.
- `runtime_snapshots` should have retention cleanup by count and age.
- `command_audits` is append-only except for status transition updates on the same audit ID.
- No raw secrets, full commands, raw prompts, or full logs may be inserted into any table.

### 8.7 Concurrency and Refresh Control

Runtime refresh rules:

- Only one adapter refresh may run at a time.
- If a refresh is already running, a second manual refresh should return the in-flight request ID.
- Auto refresh should skip a tick when the previous refresh is still running.
- User-initiated refresh takes priority over scheduled refresh.
- The UI should preserve the last valid snapshot during refresh failures.

Command execution rules:

- Commands should be serialized per target Agent/Task.
- A guarded command should not run if the snapshot used for approval is older than the configured stale threshold.
- Every command result should trigger or schedule a snapshot refresh.

### 8.8 Observability and Local Logs

Use structured, sanitized logs for local debugging:

```text
timestamp
level
requestId
component: frontend | tauri | adapter | storage | commandBroker
event
sanitizedMessage
durationMs
errorCode
```

Logging rules:

- No raw prompts.
- No full commands.
- No tokens or API keys.
- No full log bodies.
- No unrestricted local file paths unless the user explicitly enables debug mode.
- Debug mode must be visible in settings and should have retention limits.

## 9. Contract and Schema Plan

Promote the Runtime Snapshot contract from implicit Python/JSON tests into a shared package:

```text
packages/runtime-contract/schema/runtime-snapshot-v2.schema.json
packages/runtime-contract/src/types.ts
packages/runtime-contract/src/validate.ts
```

The schema must validate:

- required root fields,
- status definitions,
- Agent fields,
- Task fields,
- Event fields,
- Command templates,
- source health,
- privacy mode,
- scenario presets in development fixtures,
- governance signals,
- cost summary.

Every producer and consumer must use the same schema:

- Python adapter tests validate generated JSON.
- Tauri local runtime validates before returning data.
- React app validates fixture snapshots in tests.
- Playwright tests use validated fixtures only.

### 9.1 Versioning Rules

Contract versioning rules:

- Additive optional fields may stay on `v2` if old consumers remain valid.
- New required fields require a migration note and test updates.
- Breaking semantic changes require `clawperch.agent-runtime-state.v3`.
- Snapshot producers must include `schemaVersion` and `updatedAt`.
- Consumers must reject unknown major versions.
- Consumers may ignore unknown additive fields in the same major version.

### 9.2 Schema Test Cases

Schema package should include negative tests for:

- missing `privacyMode`,
- unknown Agent status,
- missing command risk level,
- non-boolean heartbeat flags,
- missing source health provider,
- event without `summary`,
- command with unknown `targetKind`,
- malformed cost summary,
- unexpected dangerous command enabled in fixture mode.

### 9.3 Fixture Governance

Fixture snapshots are product contract examples. They should be reviewed like code:

- Keep a base fixture, density fixtures, and edge-case fixture.
- Avoid duplicating huge snapshots when small source fixtures can generate them.
- Every fixture must state what behavior it proves.
- Fixture names should be stable because tests and visual reviews will refer to them.
- Fixture changes should include a short note in commit body explaining why the behavioral surface changed.

## 10. Security and Safety Plan

### 10.1 Local Permission Model

Default V5 mode should be read-only:

- Read fixture snapshots.
- Read explicitly configured local paths only.
- Read summary logs only.
- No process mutation by default.
- No shell command execution by default.

When real local scanner support begins, the app should ask for explicit source configuration rather than scanning broad home directories.

### 10.2 Sensitive Data Handling

Rules:

- Never persist raw prompts, secrets, or full command strings.
- Persist adapter summaries and audit metadata only.
- Keep retention configurable.
- Make privacy mode visible in the Runtime Snapshot panel.
- Treat failed sanitization as a blocking adapter error.

### 10.3 Command Approval

Guarded command flow:

1. Frontend requests command preview.
2. Command Broker returns risk level, target, expected transition, required approval, and rollback action.
3. User approves.
4. Broker records audit metadata.
5. Broker either sends the command or blocks execution if V5 has not enabled that command class.
6. Runtime Snapshot refresh shows the result state.

Dangerous commands should remain blocked in V5 MVP.

### 10.4 Threat Model

Primary assets:

- local source configuration,
- summarized logs and evidence,
- command audit metadata,
- runtime snapshots,
- user approval decisions,
- local filesystem and process visibility.

Primary threats:

| Threat | Example | Control |
| --- | --- | --- |
| Sensitive data leak | raw prompt appears in drawer | adapter sanitizer, DOM scan, SQLite scan |
| Command injection | UI input becomes shell text | intent-only commands, broker whitelist |
| Overbroad local scanning | app reads home directory by default | explicit source config, narrow permissions |
| Malformed provider output | unknown status breaks UI | schema validation before render |
| Stale approval | user approves based on old snapshot | stale threshold check before guarded command |
| Audit tampering | command result overwritten | append-only audit rows and status transitions |
| Debug log leak | adapter stderr includes secret | sanitized structured logs only |

### 10.5 Secure Defaults

Default install should have:

- fixture mode enabled,
- real source scanning disabled,
- dangerous commands disabled,
- privacy strict mode enabled,
- snapshot retention limited,
- debug logging disabled,
- no broad filesystem permissions,
- no network dependency for core UI.

### 10.6 Security Verification Checklist

Before release candidate:

- Search generated snapshots for forbidden markers.
- Search rendered DOM snapshots for forbidden markers.
- Search SQLite rows for forbidden markers.
- Verify command broker rejects unknown `commandId`.
- Verify guarded command cannot run without approval.
- Verify dangerous command returns blocked status.
- Verify adapter rejects source config paths outside configured allowlist.
- Verify malformed source data cannot crash Agent rows.
- Verify errors shown to the user are sanitized.

## 11. Development Phases

### Phase 0: V5 Specification and Implementation Plan

Deliverables:

- Final V5 MVP design spec.
- Implementation plan with TDD steps and file paths.
- Decision record for Tauri + React + TypeScript + Python adapter sidecar.

Exit criteria:

- Spec reviewed.
- Implementation plan reviewed.
- No open architecture ambiguity about UI/runtime/command boundaries.

### Phase 1: Project Scaffold

Deliverables:

- `apps/desktop` Tauri + React + TypeScript scaffold.
- Basic app window rendering a minimal mission-control shell.
- Shared lint/test/build commands.
- Initial CI or local verification script.

Exit criteria:

- `npm test` or equivalent passes.
- Tauri dev build starts.
- No prototype files are imported from `docs/`.

Implementation notes:

- Add scaffold in a feature branch or worktree, not directly on an unverified main checkout.
- Commit dependency and lockfile changes separately from application logic.
- Add a minimal smoke test immediately after scaffold creation.
- Keep the first visible screen intentionally simple: app shell, title, empty Runtime Snapshot panel, and fixture mode indicator.

### Phase 2: Runtime Contract Package

Deliverables:

- Runtime Snapshot JSON Schema.
- TypeScript types.
- Validator used in frontend tests.
- Python adapter test validates against schema.

Exit criteria:

- Existing V4.8 generated snapshot validates against schema.
- Schema rejects missing privacy fields, unknown statuses, and malformed commands.

Implementation notes:

- Generate TypeScript types from schema or keep schema and types manually paired with a test that prevents drift.
- Add a fixture validation command before moving UI code.
- Make contract package importable by frontend tests without depending on Tauri.

### Phase 3: Frontend Prototype Migration

Deliverables:

- React implementation of Agent Mission Control.
- Compact Agent rows.
- Filters/search/detail drawer.
- Runtime summary/source health/governance panels.
- Fixture snapshot loading.

Exit criteria:

- Playwright covers 6/8, 20, 50, and edge scenarios.
- Visual regression confirms compact row behavior.
- Accessibility checks pass for primary controls.

Implementation notes:

- Migrate one visible region at a time: shell, runtime strip, Agent rows, detail drawer, command dock, settings.
- Keep the old HTML prototype available as visual reference but do not import it.
- Freeze compact row dimensions early and write screenshot tests before adding richer interactions.
- Add error/loading/empty states before real adapter integration, not after.

### Phase 4: Adapter Packaging and Local Runtime Service

Deliverables:

- Runtime Adapter package moved out of `docs/prototypes`.
- Tauri command invokes adapter and returns validated Runtime Snapshot.
- Snapshot refresh, error handling, and source health are wired to UI.

Exit criteria:

- Desktop UI can refresh from adapter-generated data.
- Adapter failure produces visible error state.
- Privacy probe tests pass.

Implementation notes:

- Promote adapter fixtures into `packages/runtime-adapter/fixtures`.
- Preserve the existing V4.8 adapter tests until the new package has equivalent or stronger coverage.
- Add one integration test that runs the adapter through the same command path used by the desktop app.

### Phase 5: Settings and Persistence

Deliverables:

- Local SQLite settings store.
- Settings UI for refresh interval, source toggles, privacy mode, retention.
- Snapshot cache and adapter run audit.

Exit criteria:

- Settings persist across app restarts.
- Invalid settings are rejected before persistence.
- Snapshot cache can be cleared.

Implementation notes:

- Introduce SQLite migrations before any persisted settings UI ships.
- Treat settings forms as untrusted input and validate them before Tauri command invocation and before storage.
- Add a reset-to-safe-defaults action.

### Phase 6: Command Broker MVP

Deliverables:

- Safe command preview and execution path.
- Guarded command approval preview path.
- Command audit records.
- Dangerous command blocked state.

Exit criteria:

- UI cannot execute commands directly.
- Every command result has audit metadata.
- Guarded and dangerous commands are visibly distinguished.

Implementation notes:

- Start with preview-only commands and an audit record.
- Add safe command execution only after preview and audit tests pass.
- Keep guarded commands blocked or simulated until stale approval and rollback behavior are tested.

### Phase 7: Packaging and Release Candidate

Deliverables:

- Local packaged build.
- Smoke-test script.
- Manual QA checklist.
- Release notes.

Exit criteria:

- Fresh install launches.
- Fixture mode works offline.
- No sensitive marker leaks in app-rendered output.
- All required verification commands pass on a clean checkout.

Implementation notes:

- Package from a clean clone or clean worktree.
- Run smoke tests against the packaged app, not only the dev server.
- Write release notes that explicitly state real source integration limitations.

### Phase 8: Post-MVP Real Source Integration

Deliverables:

- First read-only OpenClaw provider.
- First read-only Codex session provider.
- Local scanner allowlist UX.
- Provider health history and degraded-source display.

Exit criteria:

- Real providers can be disabled independently.
- One provider failure does not break fixture mode or other providers.
- Privacy sanitizer blocks injected sensitive fields from real provider samples.
- User can inspect source health without seeing raw logs.

## 12. Verification Strategy

V5 should use layered verification:

### Adapter Verification

- Python unit tests for source mapping.
- Privacy probe tests.
- Schema validation tests.
- Stable generated snapshot test.

### Frontend Verification

- TypeScript type checks.
- Unit tests for selectors and derived state.
- Component tests for Agent rows and drawer states.
- Playwright interaction and screenshot tests.
- DOM scan for forbidden sensitive markers.

### Desktop Verification

- Tauri command tests where feasible.
- Local runtime command integration tests.
- Build smoke test.
- Settings persistence test.
- Adapter process failure test.

### Release Verification

Required commands should eventually be wrapped in one script:

```bash
npm test
npm run typecheck
npm run lint
npm run build
npm run test:e2e
python3 -m pytest packages/runtime-adapter/py/tests
python3 scripts/verify_sensitive_markers.py
```

Until the app scaffold exists, keep the current prototype verification chain as baseline:

```bash
python3 docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/test_runtime_adapter.py
python3 docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/generate_runtime_state.py
python3 docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/verify_interactive_agent_fleet.py
python3 docs/prototypes/clawperch-sci-fi-v4/verify_sci_fi_v4.py
```

### 12.1 Test Matrix

| Layer | Test type | Required coverage |
| --- | --- | --- |
| Contract | schema tests | valid V4.8 snapshot, missing fields, unknown statuses, malformed commands |
| Adapter | unit tests | provider mapping, degraded source, privacy probe, stable output |
| Storage | integration tests | migrations, settings validation, snapshot retention, audit append/update |
| Frontend store | unit tests | sorting, filtering, selected hidden detail, command availability |
| Components | component tests | compact row, expanded row, drawer, error panel, settings form |
| Desktop IPC | integration tests | refresh snapshot, adapter failure, settings round trip, safe command preview |
| E2E | Playwright | launch, refresh, 50-Agent density, offline filter, command preview, settings persistence |
| Security | scans/tests | forbidden markers, command whitelist, path allowlist, dangerous command block |

### 12.2 CI Pipeline Shape

CI should run in increasing cost order:

1. Markdown/document checks.
2. Python adapter unit tests.
3. Runtime contract schema tests.
4. TypeScript typecheck and unit tests.
5. Rust format, Clippy, and tests.
6. Frontend build.
7. Playwright smoke/e2e.
8. Sensitive marker scan.
9. Packaged app smoke test for release branches.

Fast checks should complete locally before every commit. E2E and packaging can run on release candidate branches if full CI time becomes too high.

### 12.3 Manual QA Checklist

Before tagging an MVP release candidate:

- Launch app from packaged build.
- Confirm fixture mode banner is visible.
- Trigger manual refresh.
- Switch filters and search.
- Select an Agent, expand row, close/open drawer.
- Verify selected hidden detail warning.
- Preview a safe command.
- Attempt a guarded command and confirm approval/block behavior.
- Open settings, change refresh interval, restart app, confirm persistence.
- Confirm no raw prompt/secret/full command in visible UI.

## 13. Engineering Standards

### 13.1 Code Quality

- Keep files small and responsibility-focused.
- Use explicit interfaces between UI, runtime store, adapter runner, storage, and command broker.
- Avoid global mutable state outside stores/services.
- Avoid duplicating contract definitions.
- Favor deterministic tests over sleeps or time-based polling.
- Treat generated snapshots as build artifacts with source fixtures and tests.

### 13.2 TDD Expectations

New behavior should follow red/green/refactor:

- Write failing test for contract, adapter, store, command, or component behavior.
- Run it and confirm it fails for the expected reason.
- Implement the smallest working change.
- Run the targeted test.
- Run the relevant suite.
- Commit the checkpoint.

### 13.3 Documentation Expectations

Every major phase should update:

- architecture or implementation plan when boundaries change,
- README commands when verification changes,
- `tasks/todo.md` review notes after completion,
- lessons when user correction reveals a repeatable rule.

## 14. Risks and Mitigations

| Risk | Impact | Mitigation |
| --- | --- | --- |
| UI couples directly to runtime sources | Hard to test and unsafe for privacy | Only expose Runtime Snapshot through local runtime service |
| Desktop shell work delays data correctness | Product looks real before behavior is reliable | Contract package and adapter tests before real source integrations |
| Compact rows regress during React migration | Agent Fleet no longer scales | Component and screenshot tests for collapsed rows |
| Python sidecar packaging is fragile | Desktop build instability | Keep sidecar small; isolate runner; migrate stable pieces to Rust later |
| Command execution becomes unsafe | User trust and local machine safety risk | Safe-only V5 execution; guarded preview; dangerous commands blocked |
| Sensitive data leaks into UI or storage | Critical privacy failure | Adapter sanitizer, schema tests, DOM marker scan, persistence restrictions |
| SQLite schema churn | Migration pain | Keep initial schema minimal; add versioned migrations from first persistence phase |

## 15. Milestone Acceptance Gates

Do not advance from one milestone to the next unless:

- Current milestone has tests proving its core behavior.
- Verification commands are documented.
- Sensitive marker scan passes.
- `tasks/todo.md` records what changed and what was verified.
- The app still preserves V4 interaction principles:
  - compact default Agent rows,
  - expanded row/detail drawer for richer context,
  - filtered-out detail warning,
  - explicit source health and privacy mode,
  - no raw prompt/secret/full command display.

## 16. Recommended Immediate Next Step

The next concrete task should be:

```text
ClawPerch V5 Desktop Shell & Runtime Integration Spec
```

That spec should make final decisions on:

- exact Tauri scaffold location,
- package manager,
- Runtime Snapshot schema package shape,
- adapter sidecar invocation strategy,
- initial SQLite schema,
- first safe commands,
- first Playwright journeys.

After that spec is reviewed, write a detailed implementation plan under:

```text
docs/superpowers/plans/YYYY-MM-DD-clawperch-v5-desktop-mvp.md
```

Then implement in small checkpoints:

1. Scaffold desktop app.
2. Promote runtime contract.
3. Migrate frontend shell and Agent rows.
4. Wire adapter-generated snapshots.
5. Add settings persistence.
6. Add safe command broker.
7. Package and smoke-test.

## 17. Definition of Done for V5 MVP

V5 MVP is done when:

- A user can launch ClawPerch as a local desktop app.
- The app renders Agent Mission Control from a validated Runtime Snapshot.
- The app can refresh adapter-generated data.
- The app preserves compact Agent-row behavior at multiple fleet densities.
- The app shows source health, privacy mode, governance signals, cost risk, stale/offline state, and missing evidence.
- Settings persist locally.
- Safe commands route through Command Broker.
- Guarded/dangerous commands cannot bypass approval or blocking rules.
- All verification commands pass on a clean checkout.
- No sensitive marker appears in generated snapshots, rendered DOM, logs, or persisted settings.
