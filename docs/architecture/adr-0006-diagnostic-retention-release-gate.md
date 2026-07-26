# ADR 0006: Diagnostic Retention Is Explicit and Release-Gated

> Date: 2026-07-26
> Status: proposed for Phase 9 post-MVP hardening
> Owner: ClawPerch maintainers
> Review date: 2026-08-26

## Context

Phase 8 completed read-only real-source integration with provider guidance, privacy probes, source health history, and a consolidated release gate. The next safe post-MVP step is not to ingest logs, mutate local runtimes, expand scanner reach, or execute dangerous commands. The remaining safety gap is diagnostic retention: `debugRetentionEnabled` is persisted and visible, but the app does not yet expose a bounded diagnostic retention status or enforce adapter-run history retention as explicitly as Runtime Snapshot retention.

ClawPerch needs enough local diagnostic evidence to debug source health and refresh issues, while keeping raw provider payloads, raw paths, prompts, full commands, and full logs out of persisted storage and release artifacts.

## Decision

Add a Phase 9 diagnostic-retention boundary owned by Tauri/SQLite and rendered through Settings.

The boundary exposes sanitized counts and policy state only:

- whether debug retention is enabled;
- configured snapshot retention count;
- retained Runtime Snapshot count;
- retained adapter-run summary count;
- adapter-run summary retention limit;
- raw payload retention state, always `blocked`.

Adapter-run summaries are retained by count using the same bounded setting as Runtime Snapshots in this phase. Phase 9 does not introduce age-based retention; that remains deferred until an age setting exists.

Add a focused Phase 9 verification gate that proves:

- diagnostic retention defaults are disabled and bounded;
- adapter-run summaries are pruned to the configured count;
- Settings renders the diagnostic state without raw payloads or local paths;
- the Phase 8 real-source release gate remains available;
- fixture mode stays deterministic and dangerous commands remain blocked.

## Command Boundary

Add one Tauri read command:

```text
get_diagnostic_retention_status
```

The command returns a typed envelope and never returns raw adapter stdout, stderr, source payloads, local paths, prompts, full commands, or log bodies.

## Alternatives Considered

- **Enable debug artifact retention:** rejected for this phase because it risks persisting raw adapter output before retention and privacy controls are visible.
- **Add a new diagnostic logs table:** unnecessary; current sanitized `adapter_runs` already supports source health history and counts.
- **Only document the behavior:** insufficient because the app currently lacks executable checks proving adapter-run summary retention is bounded.

## Consequences

- Storage gains an adapter-run retention cleanup path.
- Settings gains a diagnostic retention read-only status block.
- Release verification gains a Phase 9 gate script and root package command.
- No new source ingestion, mutation, shell execution, broad scanner access, or raw payload persistence is enabled.

## Verification Required Before Reversal

Revisit this ADR only if adapter-run retention interferes with required source-health debugging. A reversal must include:

- the exact source-health workflow that needs more history;
- a proposed bounded retention setting;
- privacy tests proving raw payloads and local paths remain blocked;
- release-gate updates showing fixture determinism and Command Broker dangerous-block regressions still pass.
