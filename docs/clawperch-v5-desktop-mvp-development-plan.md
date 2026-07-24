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

## 5. Technology Decisions

### 5.1 Desktop Shell: Tauri

Tauri is recommended for V5 because ClawPerch is local-first, permission-sensitive, and should be lightweight. Tauri also fits a future where local scanning and source integration need explicit native permissions.

Use Tauri if:

- Small app footprint matters.
- Local filesystem/process access must be explicit and narrow.
- Rust can eventually host stable adapter and command-broker functions.
- The UI can remain standard web technology.

Do not choose Electron for V5 unless Tauri blocks a required capability. Electron would be easier for Node-heavy integrations, but it increases package size and makes the local security boundary less attractive for a small desktop widget.

### 5.2 Frontend: React + TypeScript + Vite

React and TypeScript are recommended because the existing interactive prototype is already a stateful UI with repeated rows, filters, drawers, commands, and derived runtime state. TypeScript should own the Runtime Snapshot types and make UI regressions visible earlier.

Frontend should use:

- React function components.
- TypeScript strict mode.
- Vite for development and build.
- CSS modules or scoped CSS files first; avoid adopting a full component library until repeated UI primitives justify it.
- Playwright for visual and interaction checks.

### 5.3 Local Adapter: Python First, Rust Later

The existing adapter and verifiers are Python stdlib scripts. V5 should preserve that momentum:

- Keep Python adapter as the first local sidecar/generator.
- Wrap it behind a local runtime service interface.
- Validate its output using JSON Schema and the existing adapter tests.
- Migrate stable, performance-sensitive, or permission-sensitive logic to Rust only after real source integration proves the shape.

This avoids rewriting working adapter logic before the desktop UI has proven its integration requirements.

### 5.4 Persistence: SQLite

Use SQLite for local persistence because settings, source health history, snapshots, and command audit records are relational enough to benefit from a small durable store.

Initial tables:

- `settings`
- `source_configs`
- `runtime_snapshots`
- `command_audits`
- `adapter_runs`

No cloud persistence should be introduced in V5.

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

### 7.4 Frontend Testing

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

### 8.3 Adapter Rules

Adapter output rules:

- Output schema remains `clawperch.agent-runtime-state.v2`.
- Missing source data becomes source health warnings, not silent empty arrays.
- Stale and offline are derived from `refreshPolicy.staleAfterSeconds` and `refreshPolicy.offlineAfterSeconds`.
- Logs with unavailable evidence produce explicit `log` events with empty evidence and a user-visible warning.
- All source-specific statuses must map into the known status definitions.
- Unknown statuses must fail validation in tests before they reach UI.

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

### Phase 2: Runtime Contract Package

Deliverables:

- Runtime Snapshot JSON Schema.
- TypeScript types.
- Validator used in frontend tests.
- Python adapter test validates against schema.

Exit criteria:

- Existing V4.8 generated snapshot validates against schema.
- Schema rejects missing privacy fields, unknown statuses, and malformed commands.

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

### Phase 4: Adapter Packaging and Local Runtime Service

Deliverables:

- Runtime Adapter package moved out of `docs/prototypes`.
- Tauri command invokes adapter and returns validated Runtime Snapshot.
- Snapshot refresh, error handling, and source health are wired to UI.

Exit criteria:

- Desktop UI can refresh from adapter-generated data.
- Adapter failure produces visible error state.
- Privacy probe tests pass.

### Phase 5: Settings and Persistence

Deliverables:

- Local SQLite settings store.
- Settings UI for refresh interval, source toggles, privacy mode, retention.
- Snapshot cache and adapter run audit.

Exit criteria:

- Settings persist across app restarts.
- Invalid settings are rejected before persistence.
- Snapshot cache can be cleared.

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
