# ADR 0014: Settings Shows Release Readiness Without Runtime Expansion

> Status: proposed for Phase 17 release-readiness UX

## Context

Phase 16 added a checked-in safety-gate index and drift verifier so release-hardening evidence stays synchronized across package scripts, README, task status, and startup handoffs. The next low-risk post-MVP slice should not expand runtime, source, scanner, command, retention, or payload-persistence behavior.

The remaining user-visible gap is that Settings shows runtime mode, source configuration, and diagnostic retention, but it does not summarize the current safety gate chain inside the desktop app. Operators can read README or task handoff docs, but the app surface does not make the release readiness boundary obvious.

## Decision

Add a Phase 17 Settings release-readiness panel that renders checked-in static metadata derived from the Phase 16 safety-gate index.

The panel will show:

- the current release-readiness scope;
- the latest indexed safety gate and total gate count;
- safe package-command labels for Phase 16 through Phase 8;
- blocked high-risk scopes;
- redaction flags proving raw command output, raw provider payloads, local paths, prompts, logs, adapter stdout/stderr, and scanner file contents are not retained.

The metadata is compiled with the frontend source. The panel must not read `docs/release/clawperch-v5-safety-gate-index.json` at runtime, call Tauri IPC, read local files, execute package scripts, upload artifacts, or create new diagnostics.

## Non-Goals

Phase 17 does not add:

- runtime adapter behavior;
- real-source provider reads;
- local scanner reach;
- command broker behavior;
- diagnostic retention settings or cleanup behavior;
- logs ingestion;
- local-guarded mutations;
- dangerous command execution;
- raw provider payload persistence;
- raw command output retention;
- CI artifact upload;
- Runtime Snapshot schema changes;
- source provider changes.

## Consequences

- Settings gains a read-only release-readiness section.
- Frontend tests gain a regression proving the section is visible and inert.
- A focused Phase 17 verifier checks docs, tests, static metadata, blocked scopes, and upstream Phase 16 safety-gate consistency.
- The Phase 16 safety-gate index remains the source of truth; Phase 17 consumes its metadata and must not create circular Phase 16 dependencies.

## Verification Required Before Reversal

Revisit this ADR only if the app-level release-readiness panel becomes misleading or too costly to maintain. A reversal must include:

- replacement location for user-visible release-readiness status;
- proof that the Phase 16 safety-gate index remains synchronized;
- proof that fixture mode remains deterministic, real providers remain disabled by default, Local Scanner remains allowlist-only and metadata/summaries-only, privacy probe tests remain required, Command Broker dangerous commands remain blocked, and raw payload retention remains blocked.
