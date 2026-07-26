# ADR 0008: Diagnostic Retention Adds a Count-and-Age Policy

> Date: 2026-07-26
> Status: proposed for Phase 11 post-MVP hardening
> Owner: ClawPerch maintainers
> Review date: 2026-08-26

## Context

Phase 9 made diagnostic retention explicit and bounded by count. Runtime Snapshots and adapter-run summaries are pruned by `snapshotRetentionCount`, and Settings renders sanitized diagnostic counts with `rawPayloadRetention = blocked`.

The remaining retention gap is time. A count-only policy can keep stale diagnostic rows indefinitely when refresh activity is low. ClawPerch needs a simple age-based guardrail that removes old sanitized diagnostic rows without enabling raw logs, raw adapter output, broad scanner access, local-guarded mutations, or dangerous command execution.

## Decision

Add a Phase 11 age-based diagnostic-retention policy.

The policy is stored in existing app settings as:

```text
diagnosticRetentionMaxAgeDays
```

Rules:

- valid range is `1` through `365`;
- default is `30`;
- the setting applies to Runtime Snapshots and adapter-run summaries;
- count retention remains active, so rows are retained only when they satisfy both count and age limits;
- raw payload retention remains permanently `blocked`;
- `debugRetentionEnabled` remains a visibility flag and does not permit raw payload retention.

The diagnostic retention status returned by Tauri adds:

```text
diagnosticRetentionMaxAgeDays
oldestRetainedSnapshotAt
oldestRetainedAdapterRunAt
```

The timestamp fields are optional sanitized timestamps. They must not include local paths, provider labels, prompts, commands, logs, stdout/stderr, or payload samples.

## Alternatives Considered

- **Keep count-only retention:** simple but permits stale rows to live forever under low refresh volume.
- **Add raw debug artifact retention:** rejected because raw provider payload retention is still outside the safety model.
- **Use separate snapshot and adapter-run age settings:** more flexible but unnecessary for the first age-based guardrail.
- **Add age retention directly to the adapter:** rejected because Tauri/SQLite owns persistence and retention decisions.

## Consequences

- Settings gains one numeric retention input and diagnostic status copy showing the active age limit.
- SQLite retention gains timestamp-based pruning for both `runtime_snapshots.created_at` and `adapter_runs.started_at`.
- Release gates must prove old sanitized rows are pruned while raw payload retention remains blocked.
- Future logs ingestion or guarded mutations still require separate ADR/spec/plan work.

## Verification Required Before Reversal

Revisit this ADR only if the age policy removes required diagnostic evidence. A reversal must include:

- a concrete debugging workflow that needs older retained summaries;
- a bounded alternative retention policy;
- tests proving raw payloads, local paths, prompts, full commands, and log bodies remain blocked;
- release-gate updates proving Phase 8/9/10 safety gates still pass.
