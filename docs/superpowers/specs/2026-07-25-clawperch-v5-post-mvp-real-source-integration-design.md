# ClawPerch V5 Post-MVP Real Source Integration Design

> Date: 2026-07-25
> Status: Phase 8 source-integration spec
> Scope: first read-only real-source integration after the V5 fixture-mode release candidate
> Prior checkpoints:
> - Phase 7 Task 10 code checkpoint: `466020c chore: 准备 ClawPerch V5 发布候选验证`
> - Phase 7 Task 10 status checkpoint: `9b8e184 docs: 记录 ClawPerch V5 Phase 7 Task 10 状态`
> Related docs:
> - `docs/superpowers/specs/2026-07-24-clawperch-v5-desktop-shell-runtime-integration-design.md`
> - `docs/superpowers/plans/2026-07-24-clawperch-v5-desktop-mvp.md`
> - `docs/architecture/adr-0001-desktop-shell-tauri.md`
> - `docs/architecture/adr-0002-runtime-snapshot-contract.md`
> - `docs/architecture/adr-0003-python-adapter-sidecar.md`
> - `docs/architecture/adr-0004-local-sqlite-persistence.md`
> - `docs/architecture/adr-0005-command-broker-safety-model.md`

## 1. Goal

Phase 8 connects the first real local sources to ClawPerch without weakening the V5 MVP safety model.

The first real-source slice is strictly read-only:

- OpenClaw, Codex, and local scanner data are read behind explicit source config.
- Raw provider payloads stay inside the Runtime Adapter process.
- React continues to render only validated `clawperch.agent-runtime-state.v2` Runtime Snapshots.
- Provider failures degrade source health instead of crashing fixture mode or other enabled providers.
- Command Broker safe/guarded/dangerous classification remains unchanged, and dangerous commands stay blocked.

## 2. Non-Goals

Phase 8 does not add:

- real dangerous command execution;
- shell command construction in React or adapter code;
- automatic home-directory, repository, process, or log scanning without user allowlist;
- cloud sync, hosted APIs, team permissions, or plugin marketplace behavior;
- raw Codex transcripts, raw OpenClaw prompts, complete shell commands, full log bodies, API keys, or file contents in snapshots, SQLite, adapter summaries, DOM artifacts, or release output;
- a new Runtime Snapshot major schema version unless a later ADR proves v2 cannot represent read-only source state.

`local-guarded` remains an architecture mode for future approval/rollback work. The first Phase 8 implementation should target `local-readonly`; guarded commands may still preview and audit through the broker, but they must not mutate runtime state.

## 3. Current Boundary Facts

The current codebase already has the required shell, validation, and persistence boundaries, but real-source config is still fixture-only.

- Runtime Adapter fixture config uses four required providers under `packages/runtime-adapter/fixtures/source-config.fixture.json`: `openclaw`, `codex`, `localScanner`, and `logs`.
- `packages/runtime-adapter/py/clawperch_adapter/providers.py` requires every provider to be enabled for fixture generation and currently resolves provider paths relative to the config file or as absolute paths.
- `apps/desktop/src-tauri/src/storage/migrations.rs` creates `source_configs`, but no production source-config read/write API exists yet.
- `apps/desktop/src-tauri/src/storage/settings.rs` already accepts `fixture`, `local-readonly`, and `local-guarded` runtime modes while keeping privacy mode fixed at `strict`.
- `apps/desktop/src-tauri/src/adapter_runner/runner.rs` invokes the Python adapter through a bounded sidecar command, accepts exit `0` and degraded exit `10`, deletes temporary snapshot output, and retains a last valid snapshot.
- `apps/desktop/src-tauri/src/commands/runtime_snapshot.rs` persists accepted snapshots and adapter run summaries, with degraded runs represented as non-ok responses that still carry a valid snapshot.
- `apps/desktop/src-tauri/src/command_broker/broker.rs` blocks `execute_shell_command` in both preview and execute paths.

Phase 8 should extend these boundaries instead of bypassing them.

## 4. Design Options

### Option A: Source Config First, One Provider at a Time

Add a versioned source-config model, allowlist validation, source-config persistence/service APIs, and provider enable/disable UX first. Then add OpenClaw, Codex, and local scanner providers incrementally behind that boundary.

Tradeoff: slower first real data point, but it prevents real providers from hardcoding paths or bypassing privacy rules.

### Option B: Adapter Provider First

Add real OpenClaw and Codex provider readers directly in the adapter with local test fixtures, then add persistence and UX after provider behavior is proven.

Tradeoff: faster adapter spike, but risks creating provider-specific config rules that later conflict with Settings UI and SQLite validation.

### Option C: UI Source Health First

Build source health inspection, history, and degradation UI using simulated adapter runs before any real source reader exists.

Tradeoff: improves UX confidence, but defers the highest-risk boundary: allowlisted local reads.

### Decision

Use Option A. Phase 8 starts with source config and allowlist semantics, then connects read-only providers one at a time. Provider work must remain adapter-owned, settings/service work must remain Tauri-owned, and UI work must only display source config state, source health, and sanitized summaries.

## 5. Source Config Contract

Phase 8 introduces a versioned source config envelope consumed by the Runtime Adapter and persisted through Tauri/SQLite.

```json
{
  "schemaVersion": "clawperch.source-config.v1",
  "mode": "local-readonly",
  "privacy": "strict",
  "providers": {
    "openclaw": {
      "enabled": false,
      "kind": "openclaw-local-state",
      "rootPath": "/explicit/allowlisted/openclaw",
      "timeoutMs": 1500
    },
    "codex": {
      "enabled": false,
      "kind": "codex-session-index",
      "sessionRoots": ["/explicit/allowlisted/codex"],
      "timeoutMs": 1500
    },
    "localScanner": {
      "enabled": false,
      "kind": "local-scanner-readonly",
      "allowlistedRoots": ["/explicit/project/root"],
      "maxDepth": 4,
      "maxFiles": 500,
      "includeGlobs": ["**/*"],
      "excludeGlobs": [".git/**", "node_modules/**", "target/**", ".env*", "**/*secret*"],
      "timeoutMs": 1500
    },
    "logs": {
      "enabled": false,
      "kind": "sanitized-evidence-log",
      "allowlistedRoots": [],
      "timeoutMs": 1000
    }
  }
}
```

Rules:

- `fixture` mode continues to use checked-in fixture config and fixture providers.
- `local-readonly` source config may enable any subset of providers.
- `local-guarded` is accepted by settings but cannot enable additional command execution in this slice.
- Disabled providers must still produce a Runtime Snapshot `sourceHealth` entry with state `unknown`, label indicating disabled, and no Agent/Task/Event payload contribution.
- Enabled providers must have explicit paths under user-approved allowlist roots.
- Absolute provider paths are rejected unless they are canonical descendants of an allowlisted root.
- Relative provider paths are resolved against the saved source config directory and then checked against the same allowlist.
- Source config records persisted to SQLite must be schema-validated before write and after read.
- Source config must never include API keys, access tokens, raw prompts, full command strings, or raw log bodies.

## 6. Read-Only Provider Boundaries

### 6.1 OpenClaw Provider

The first OpenClaw provider is `OpenClawLocalStateProvider`.

It may read:

- an explicitly configured OpenClaw local state export directory;
- summarized Agent state records;
- task IDs, task summaries, status, owner, timestamps, queue position, and sanitized evidence IDs.

It must not read or persist:

- raw prompts;
- model responses beyond summaries already marked safe;
- API keys or auth material;
- full shell commands;
- arbitrary files outside its allowlisted root.

Provider output maps to Runtime Snapshot agents, tasks, events, command availability, and `sourceHealth.openclaw`.

### 6.2 Codex Provider

The first Codex provider is `CodexSessionIndexProvider`.

It may read:

- explicit Codex session index or task summary files under configured roots;
- task/session IDs, titles, status summaries, timestamps, tool-call counts, model label, and sanitized recent event summaries.

It must not read or persist:

- full prompts;
- full assistant messages;
- raw tool inputs or outputs;
- terminal transcripts;
- repository file contents unless the local scanner separately allowlists the root and summarizes it.

Provider output maps to Codex-related tasks, recent activity events, runtime counts, and `sourceHealth.codex`.

### 6.3 Local Scanner Provider

The first local scanner provider is `LocalScannerReadOnlyProvider`.

It may read:

- metadata for explicitly allowlisted roots;
- bounded directory/file counts;
- extension/language summaries;
- freshness timestamps;
- optional high-level evidence summaries from allowlisted files when the file type is explicitly supported and the scanner can summarize without storing raw content.

It must not:

- scan `$HOME`, `/`, system folders, hidden credential directories, or repository parents by default;
- follow symlinks outside allowlisted roots;
- read ignored paths from the default exclusion list;
- persist raw file contents;
- exceed configured `maxDepth`, `maxFiles`, or `timeoutMs`.

Provider output maps to source health, evidence availability, and local workspace context. It should not create Agents on its own unless later provider specs define a stable mapping.

### 6.4 Logs Provider

Logs remain a dependent evidence source for sanitized summaries only. Real log ingestion is optional in the first implementation slice. If enabled, it follows the same allowlist rules as local scanner and may only emit summary/evidence IDs.

## 7. Allowlist UX

Add a Settings source panel after the source config service exists.

User-visible sections:

- runtime mode selector with `fixture` and `local-readonly` visible; `local-guarded` remains labeled as future guarded mode if shown;
- provider enable/disable toggles for OpenClaw, Codex, local scanner, and logs;
- add/remove allowlisted roots per provider;
- read-only preview of canonical paths after normalization;
- scan budget controls for local scanner: max depth, max files, timeout;
- source health summary with latest state and last successful refresh;
- reset to fixture-safe defaults.

Interaction rules:

- Users must explicitly add a path before enabling a real provider.
- A newly added path is validated and previewed before save.
- Saving source config with invalid paths returns `SourceConfigInvalid` and does not change the active config.
- Fixture mode hides real-source reads and keeps fixture providers deterministic even if saved real-source config exists.
- UI copy must be Chinese; code identifiers remain English.

## 8. Source Health Degradation

Provider health states stay compatible with the existing Runtime Snapshot contract: `healthy`, `warn`, `degraded`, `offline`, and `unknown`.

Mapping:

| Condition | State | Adapter exit | UI behavior |
| --- | --- | --- | --- |
| Provider disabled | `unknown` | `0` or `10` depending enabled providers | Shows disabled source, no payload contribution |
| Config valid but no data found | `warn` | `10` | Shows source warning, snapshot still valid |
| Timeout or partial unreadable data | `degraded` | `10` | Shows degraded banner, persists valid snapshot |
| Root missing after prior success | `offline` | `10` | Shows offline source and last successful timestamp when available |
| Privacy probe blocked | no accepted health update | `30` | Keeps previous snapshot, shows privacy block |
| Invalid allowlist/config | no accepted health update | `40` | Shows source config error |

Source health history should be derived from sanitized `adapter_runs.source_states_json` first. Add a new `source_health_history` table only if the implementation plan proves adapter_runs cannot support the required UX efficiently.

## 9. Privacy Probe Samples

Phase 8 must add real-provider privacy probe coverage without committing sensitive payload fixtures that break the default sensitive-marker scan.

Required pattern:

- Checked-in probe templates describe fields and provider shapes without containing forbidden marker values.
- Tests inject forbidden marker values into temporary provider payloads at runtime.
- The adapter must return exit `30` and avoid writing an output Runtime Snapshot when any provider includes raw prompt, secret, API key, token, full command, full log body, unauthorized file content, or sensitive local stack path.
- Adapter stdout/stderr and `AdapterRunSummary` must remain sanitized for privacy-blocked failures.
- DOM, dist, SQLite, command-audit, adapter artifact, and packaged resource scans remain part of release verification.

Provider-specific samples:

- OpenClaw: raw prompt field, tool invocation detail, token field, hidden environment payload.
- Codex: full session transcript, tool input/output, terminal snippet, model prompt.
- Local scanner: unauthorized file content, `.env`-like key/value pair, symlink escaping root.
- Logs: full log body, stack trace with local sensitive path, embedded token.

## 10. Fixture-Mode Deterministic Regression

Fixture mode is the Phase 8 safety baseline.

Every real-source implementation slice must prove:

- `packages/runtime-adapter/fixtures/source-config.fixture.json` still generates the same deterministic fixture behavior.
- Real provider config and saved settings do not alter fixture-mode output.
- One real provider failure does not break fixture mode.
- One enabled real provider failure does not break other enabled providers when the remaining data can still satisfy schema and privacy rules.
- Playwright fixture journeys still run against checked-in fixture snapshots and not real local machine data.
- Sensitive-marker scans include real-source adapter artifacts but fixture snapshots remain clean.

Minimum regression commands for source-config/provider slices:

```bash
python3 -m pytest packages/runtime-adapter/py/tests -q
pnpm validate:runtime-fixtures
pnpm --filter @clawperch/desktop test -- --run SettingsPanel settingsService runtimeSnapshot
pnpm --filter @clawperch/desktop test:e2e
python3 scripts/verify_sensitive_markers.py
git diff --check
```

When Rust source-config commands are added, also run:

```bash
cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml source_config
cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml command_broker
```

## 11. Command Broker Non-Regression

Phase 8 does not expand the command whitelist for dangerous operations.

Required invariants:

- React still sends intent-only `CommandRequest` objects.
- No component builds shell strings, process args, or source-specific commands.
- `execute_shell_command` remains `dangerous` and blocked in preview and execution.
- `local-readonly` only permits safe command behavior.
- `local-guarded` may remain selectable in settings only if guarded actions still require preview/approval and do not mutate runtime state.
- Every command attempt continues to write sanitized audit metadata.
- Real-source provider failures must not trigger command execution fallbacks.

Any future change that executes guarded commands needs a new spec or ADR covering stale approval, rollback evidence, audit integrity, and failure recovery.

## 12. Implementation Sequence

Phase 8 should be split into small checkpoints:

1. **Source Integration Spec**: this document, checklist updates, and handoff prompt.
2. **Source Config Contract and Persistence**: schema/types/tests, SQLite read/write commands, path allowlist validation, disabled-provider semantics.
3. **Settings Allowlist UX**: provider toggles, path preview, scan budget controls, fixture-safe reset.
4. **Adapter Provider Refactor**: allow disabled providers, preserve fixture providers, add real-provider interface tests, keep exit codes stable.
5. **OpenClaw Read-Only Provider**: local-state provider behind source config, privacy probes, source health degradation.
6. **Codex Read-Only Provider**: session-index provider behind source config, privacy probes, source health degradation.
7. **Local Scanner Provider**: allowlisted metadata scanner with symlink/root escape tests and scan-budget enforcement.
8. **Source Health Inspection**: UI history from adapter_runs, degraded/offline summaries, no raw logs.
9. **Phase 8 Release Gate**: fixture-mode deterministic regression, full privacy scans, command broker dangerous-block verification, docs.

Do not batch OpenClaw, Codex, and local scanner implementation into one commit. Each provider must have its own Red/Green tests and checkpoint.

## 13. Verification Matrix

| Area | Required proof |
| --- | --- |
| Source config | invalid provider kind/path/mode is rejected before persistence |
| Allowlist | paths outside explicit roots, symlink escapes, broad home/root scans, and ignored globs are rejected |
| OpenClaw | read-only local state maps to validated snapshot summaries and degraded health on failure |
| Codex | session metadata maps to summaries without raw prompts/transcripts |
| Local scanner | metadata scan respects max depth/files/time and never stores file bodies |
| Privacy | temporary probe samples trigger exit `30` and no output snapshot |
| Fixture determinism | fixture generation and Playwright fixture journeys remain stable with real config present |
| Degradation | one provider failure returns exit `10` with a valid snapshot when possible |
| UI | source health and allowlist state are inspectable without raw logs |
| Broker | dangerous commands remain blocked; no new shell execution path exists |

## 14. Self-Review

- Placeholder scan: no unresolved placeholder markers are intentionally left in this spec.
- Scope check: this spec defines read-only real-source integration and does not enable dangerous commands, cloud sync, or broad scanner permissions.
- Boundary check: raw providers remain adapter-owned, persistence remains Tauri/SQLite-owned, React only consumes typed service results and validated snapshots.
- Fixture check: fixture mode stays the deterministic release baseline.
- Safety check: allowlist, privacy probes, source degradation, and Command Broker non-regression are required before any provider checkpoint can close.
