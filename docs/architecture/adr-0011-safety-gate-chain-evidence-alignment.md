# ADR 0011: Safety Gate Evidence Tracks the Latest CI Chain

> Status: proposed for Phase 14 release hardening

## Context

Phase 12 added a sanitized local safety-gate evidence manifest that records Phase 11, Phase 10, Phase 9, and Phase 8 gate outcomes. Phase 13 then refreshed CI so pull requests and branch pushes run the latest fast safety chain: Phase 9 diagnostics, Phase 11 age retention, and Phase 12 manifest verification, while `main` and manual runs keep the Phase 8 read-only real-source gate.

That leaves one review gap before any higher-risk post-MVP work starts: the local safety manifest still describes the pre-Phase-13 gate chain. Maintainers can run `pnpm verify:phase13-ci-safety-refresh-gate`, but the normalized manifest does not yet record that CI wiring proof as first-class evidence.

## Decision

Add a Phase 14 safety-gate chain evidence alignment slice.

The local manifest generator will keep the same schema version and sanitized artifact boundary, but its default evidence chain will include the Phase 13 CI safety refresh gate as the first gate:

1. `pnpm verify:phase13-ci-safety-refresh-gate`
2. `pnpm verify:phase12-safety-manifest-gate`
3. `pnpm verify:phase11-age-retention-gate`
4. `pnpm verify:phase10-ci-gate`
5. `pnpm verify:phase9-diagnostics-gate`
6. `pnpm verify:phase8-release-gate`

Phase 14 will add a focused consistency gate that proves package scripts, the Phase 12 manifest generator, the Phase 13 CI workflow, docs, and blocked-scope assertions agree on the latest chain.

## Non-Goals

Phase 14 does not add or enable:

- logs ingestion;
- `local-guarded` mutations;
- dangerous command execution;
- broad scanner access;
- new diagnostic retention behavior;
- raw provider payload persistence;
- raw command output retention;
- CI artifact upload;
- new real-source providers.

## Consequences

- Local handoff evidence will name the Phase 13 CI wiring proof directly.
- The Phase 12 manifest remains sanitized and local-only under ignored artifact paths.
- CI remains unchanged unless a verifier finds drift.
- Future risky post-MVP capabilities must update the gate chain deliberately instead of leaving manifest evidence stale.

## Verification Required Before Reversal

Revisit this ADR only if adding Phase 13 to the local evidence chain creates unacceptable local runtime cost. A reversal must include:

- fresh evidence from Phase 13, Phase 12, Phase 11, Phase 10, Phase 9, and Phase 8 gates;
- confirmation that raw outputs, local paths, prompts, logs, scanner file contents, adapter stdout/stderr, full commands, and provider payloads are still not retained;
- an alternative way for the next-startup prompt and release handoff to prove CI safety wiring stayed current.
