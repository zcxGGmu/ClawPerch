# ADR 0002: Runtime Snapshot Contract Is a Shared Validated Package

> Date: 2026-07-24
> Status: accepted for V5 MVP
> Owner: ClawPerch maintainers
> Review date: 2026-08-24

## Context

V4.8 introduced an adapter-generated `clawperch.agent-runtime-state.v2` snapshot for the interactive prototype. V5 needs the same contract to become an executable boundary shared by producers and consumers, not an implicit JSON convention.

The frontend must never render unvalidated source data. The adapter and desktop runtime must never persist or return snapshots that fail schema or privacy checks.

## Decision

Create a shared contract package:

```text
packages/runtime-contract/
  schema/runtime-snapshot-v2.schema.json
  src/types.ts
  src/validate.ts
  tests/
```

The package owns:

- JSON Schema for `clawperch.agent-runtime-state.v2`;
- TypeScript runtime snapshot types;
- validation helper used by frontend tests and service boundaries;
- negative contract tests for malformed snapshots;
- versioning documentation.

Validation must run at these boundaries:

- adapter output before desktop runtime acceptance;
- Tauri command response before frontend store update;
- fixture snapshots before component and Playwright tests;
- persisted snapshot reads before rendering.

The contract must reject unknown major schema versions, unknown Agent statuses, malformed command risk levels, missing source health providers, missing privacy mode, and malformed heartbeat flags.

## Alternatives Considered

- **Keep JSON fixtures as the contract:** too easy for producers and consumers to drift.
- **TypeScript-only interfaces:** useful for UI, but cannot validate Python adapter output or persisted JSON.
- **Python-only validation:** covers adapter output, but leaves frontend and desktop response boundaries weaker.

## Consequences

- Contract changes require tests in the shared package.
- Producers and consumers must import the contract package instead of duplicating schema definitions.
- Fixture changes are product contract changes and need review notes.
- Breaking semantic changes require a future `clawperch.agent-runtime-state.v3`.

## Verification Required Before Reversal

Revisit this ADR only if the shared schema package becomes a proven integration bottleneck. A reversal must include:

- failing example caused by schema/package design rather than implementation;
- replacement validation strategy for Python, Rust, TypeScript, fixtures, and persisted snapshots;
- migration plan for existing fixtures and tests.
