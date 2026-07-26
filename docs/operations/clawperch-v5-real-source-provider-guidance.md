# ClawPerch V5 Real Source Provider Guidance

> Status: Phase 8 provider-specific source documentation/error-state guidance
> Scope: local-readonly provider configuration and operator-facing error-state guidance

## Scope and Safety Baseline

This guide documents how the Phase 8 read-only providers are configured and how their user-visible source health states should be interpreted. It does not enable a new runtime capability by itself.

Safety invariants:

- `fixture` remains the default install/runtime mode and fixture mode deterministic behavior is the release baseline.
- Phase 8 real providers disabled by default semantics remain required until a user explicitly saves valid `local-readonly` source config.
- The local scanner allowlist-only boundary remains mandatory; scanner roots must come from explicit `allowlistedRoots`.
- Provider output remains metadata/summaries-only; raw prompts, transcripts, logs, file bodies, tokens, full commands, and provider payloads must not appear in Runtime Snapshots, SQLite rows, DOM artifacts, release artifacts, or docs.
- Command Broker dangerous commands remain blocked in `fixture`, `local-readonly`, and `local-guarded` modes.
- Logs ingestion is not enabled by this checkpoint.
- Local-guarded mutations are not enabled by this checkpoint.

The runtime boundary remains:

```text
source config -> Python Runtime Adapter -> validated Runtime Snapshot -> Tauri service -> React UI
```

React components must not read OpenClaw, Codex, Local Scanner, logs, filesystem, process, or shell sources directly.

## OpenClaw Local State Provider

Provider kind: `openclaw-local-state`.

Configuration fields:

```json
{
  "enabled": false,
  "kind": "openclaw-local-state",
  "rootPath": "<explicit-openclaw-export-root>",
  "timeoutMs": 1500
}
```

Read boundary:

- The provider reads only `rootPath` plus the expected `agents.json` export.
- `rootPath` must resolve inside an explicit allowlisted source root.
- Relative paths are resolved against the saved source config directory, then canonicalized and checked.
- Disabled OpenClaw config contributes no Agent/task/event payload and reports source health as `unknown`.

Allowed summaries:

- Agent ID, display label, status, task ID, task title, queue position, timestamps, and sanitized evidence IDs.
- High-level source health fields such as state, label, reason, and last observed timestamp.

Not allowed:

- Raw prompts.
- Full model messages.
- API keys, access tokens, or hidden environment payloads.
- Full shell commands or tool invocation bodies.
- Arbitrary files outside `rootPath`.

Operator guidance:

- Use `unknown` when the provider is intentionally disabled.
- Use `degraded` when the export is partially unreadable or times out but the adapter can still emit a valid snapshot.
- Use `offline` when a previously configured export root disappears after prior success.
- Use `SourceConfigInvalid` when `rootPath` is empty, outside the allowed root, or escapes through relative traversal.
- Use `PrivacyBlocked` when OpenClaw payloads contain raw prompt/tool/token fields that cannot be summarized safely.

## Codex Session Index Provider

Provider kind: `codex-session-index`.

Configuration fields:

```json
{
  "enabled": false,
  "kind": "codex-session-index",
  "sessionRoots": ["<explicit-codex-session-root>"],
  "timeoutMs": 1500
}
```

Read boundary:

- The provider reads only configured `sessionRoots` and expected `sessions.json` files under those roots.
- Every configured root must be explicit, canonicalized, and inside the approved source config boundary.
- Disabled Codex config contributes no Codex Agent/task/event payload and reports source health as `unknown`.

Allowed summaries:

- Session ID, title, state, timestamps, model label, tool-call count, task summary, and sanitized recent-event summary.
- Source health metadata for successful, partial, or failed reads.

Not allowed:

- Full user prompts.
- Full assistant responses.
- Raw tool inputs or outputs.
- Terminal transcripts.
- Repository file contents.

Operator guidance:

- Use `unknown` when Codex is intentionally disabled.
- Use `degraded` with `SourceDegraded` when session reads time out or one root is partially unreadable while a valid snapshot can still be produced.
- Use `offline` when a saved session root is missing after prior successful use.
- Use `SourceConfigInvalid` when any `sessionRoots` entry is empty, outside the approved root, or resolves through an escape.
- Use `PrivacyBlocked` when a session index includes transcript, prompt, terminal, or tool body fields that cannot be summarized safely.

## Local Scanner Read-Only Provider

Provider kind: `local-scanner-readonly`.

Configuration fields:

```json
{
  "enabled": false,
  "kind": "local-scanner-readonly",
  "allowlistedRoots": ["<explicit-project-root>"],
  "maxDepth": 4,
  "maxFiles": 500,
  "includeGlobs": ["**/*"],
  "excludeGlobs": [".git/**", "node_modules/**", "target/**", ".env*", "**/*secret*"],
  "timeoutMs": 1500
}
```

Read boundary:

- The scanner reads bounded metadata only from explicit `allowlistedRoots`.
- It must not follow symlinks outside allowlisted roots.
- It must not scan broad system roots, hidden credential directories, parent workspaces, package caches, or ignored paths by default.
- It must enforce `maxDepth`, `maxFiles`, and `timeoutMs` before producing source health.
- It must not create Local Scanner Agents unless a later spec defines a stable mapping.

Allowed summaries:

- Root label, file count, directory count, language/extension distribution, freshness timestamp, and high-level evidence availability.
- Source health metadata about budget pressure or unreadable paths.

Not allowed:

- Raw file contents.
- Environment files or secret-like key/value pairs.
- Full logs, stack traces, or command output.
- Unauthorized file bodies discovered during traversal.

Operator guidance:

- Use `unknown` when the local scanner is intentionally disabled.
- Use `degraded` with `SourceDegraded` when `maxFiles`, `maxDepth`, or `timeoutMs` prevents a full metadata scan but a valid snapshot can still be emitted.
- Use `offline` when an allowlisted root goes missing after prior successful use.
- Use `SourceConfigInvalid` when `allowlistedRoots` is empty for an enabled provider, includes a symlink root, resolves outside the allowed boundary, or points at a broad root.
- Use `PrivacyBlocked` when scanner samples detect raw file body, credential-like values, or unauthorized content that cannot be summarized safely.

## Source Health and Error States

State guidance:

| State | Meaning | Adapter behavior | UI guidance |
| --- | --- | --- | --- |
| `healthy` | Provider read succeeded and emitted summaries | Exit `0` when all enabled providers are accepted | Show as current and usable |
| `warn` | Config is valid but no usable data was found | Exit `10` if the snapshot remains valid | Show source warning, keep previous context visible when useful |
| `degraded` | Provider timed out, hit budget, or partially failed | Exit `10` with `SourceDegraded` and a valid snapshot when possible | Show degraded banner/history row, keep other providers active |
| `offline` | Previously configured source is now missing or unavailable | Exit `10` when a valid snapshot can still be produced | Show offline provider and last successful timestamp when available |
| `unknown` | Provider is disabled or state cannot be inferred safely | Exit `0` or `10` depending on other providers | Show disabled/unknown source without payload contribution |

Error-code guidance:

- `PrivacyBlocked`: privacy probe or sanitizer blocked provider payload; do not accept a new snapshot and keep previous safe UI state.
- `SourceConfigInvalid`: path, provider kind, mode, privacy, or allowlist validation failed; keep the active config unchanged.
- `SourceDegraded`: source health changed to warn/degraded/offline while the snapshot remains valid.

Source health history is derived from sanitized adapter run summaries. It must not expose raw logs, local paths, prompts, full commands, transcripts, or provider payloads.

## Verification Gate

Run this focused gate for this documentation checkpoint:

```bash
pnpm verify:source-guidance
python3 -m pytest packages/runtime-adapter/py/tests -q
pnpm validate:runtime-fixtures
pnpm --filter @clawperch/desktop test -- --run sourceHealthService controlPlane SettingsPanel sourceConfigService commandService CommandPreviewDialog CommandDock
python3 scripts/verify_sensitive_markers.py
cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml --test command_broker
git diff --check
```

Run this consolidated gate for the full Phase 8 read-only real-source release checkpoint:

```bash
pnpm verify:phase8-release-gate
```

This gate covers:

- OpenClaw, Codex, and Local Scanner provider configuration documentation.
- Common `degraded`, `offline`, and `unknown` state guidance.
- No raw logs, paths, prompts, transcripts, full commands, or file bodies in the provider guidance.
- Provider privacy probe tests required for real-source payloads.
- Fixture deterministic regression through adapter tests and `pnpm validate:runtime-fixtures`.
- Sensitive-marker scan through `python3 scripts/verify_sensitive_markers.py`.
- Command Broker dangerous-block non-regression through `cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml --test command_broker`.

## Deferred Scope

The following remain intentionally out of scope:

- Logs provider real ingestion beyond checked-in sanitized fixture summaries.
- Local-guarded mutations, approvals that mutate runtime state, rollback execution, or guarded command side effects.
- Dangerous command execution.
- Cloud sync, hosted source providers, remote team permissions, plugin marketplace, or broad filesystem discovery.

Any future change that enables logs ingestion, local-guarded mutations, or dangerous command execution requires a new spec or ADR plus Red tests before implementation.
