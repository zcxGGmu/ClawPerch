# ADR 0015: Settings Release Readiness Metadata Is Generated Offline

> Date: 2026-07-27
> Status: proposed for Phase 18 release-readiness hardening
> Owner: ClawPerch maintainers
> Review date: 2026-08-27

## Context

Phase 16 introduced `docs/release/clawperch-v5-safety-gate-index.json` as the checked-in safety gate index. Phase 17 made that release-readiness state visible in Settings through a static frontend module, but the module is currently maintained as a hand-written mirror of the index.

That leaves a low-risk drift point: Settings can display a stale gate list, blocked-scope label, or redaction flag even when the safety gate index is still correct. The next post-MVP slice should improve that review boundary without expanding runtime, source, scanner, command, retention, or payload-persistence behavior.

## Decision

Add an offline metadata sync boundary for Phase 18.

A local generator will read the checked-in safety gate index and rewrite:

```text
apps/desktop/src/features/settings/releaseReadiness.ts
```

The generated file remains a static TypeScript module compiled into the frontend. Settings still imports static literals only. The app runtime must not read `docs/release/clawperch-v5-safety-gate-index.json`, call Tauri IPC for release readiness, run package scripts, upload artifacts, or inspect local sources.

Add a focused Phase 18 verifier that proves:

- the generator exists and has a deterministic `--check` mode;
- the generated metadata is synchronized with the Phase 16 safety gate index;
- Settings renders the generated sync marker;
- the Phase 17 release-readiness gate remains green;
- high-risk scopes remain explicitly blocked;
- raw command output, raw provider payloads, local paths, prompts, logs, adapter stdout/stderr, scanner file contents, and CI artifacts are not introduced.

## Non-Goals

Phase 18 does not add or enable:

- logs ingestion;
- `local-guarded` mutations;
- dangerous command execution;
- broad scanner access;
- new retention behavior;
- raw provider payload persistence;
- raw command output retention;
- CI artifact upload;
- runtime adapter behavior;
- source provider behavior;
- Command Broker behavior;
- SQLite retention behavior;
- Runtime Snapshot schema changes.

## Consequences

- The Settings release-readiness metadata becomes reproducible from the safety gate index.
- The generated file carries an explicit provenance marker so reviewers can distinguish static synced metadata from hand-written runtime logic.
- Phase 18 adds a small local tooling maintenance burden.
- Phase 17 remains upstream and must not depend on Phase 18, avoiding circular gate dependencies.

## Verification Required Before Reversal

Revisit this ADR only if offline generation creates repeated false positives or obscures review of release-readiness copy. A reversal must include:

- fresh evidence from Phase 18 and Phase 17 gates;
- an alternative drift check between Settings metadata and the safety gate index;
- proof that fixture mode remains deterministic, real providers remain disabled by default, Local Scanner remains allowlist-only and metadata/summaries-only, privacy probe tests remain required, Command Broker dangerous commands remain blocked, and raw payload retention remains blocked.
