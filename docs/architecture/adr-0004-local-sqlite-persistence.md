# ADR 0004: V5 Local Persistence Uses SQLite

> Date: 2026-07-24
> Status: accepted for V5 MVP
> Owner: ClawPerch maintainers
> Review date: 2026-08-24

## Context

ClawPerch V5 needs durable local state for settings, source configuration, accepted runtime snapshots, adapter run summaries, and command audit metadata. The MVP remains local-first and must not introduce a hosted backend or sync service.

Persistence must not store raw prompts, secrets, full commands, full log bodies, raw provider payloads, or unrestricted debug output.

## Decision

Use local SQLite with versioned migrations from the first persistence milestone.

V5 MVP implements this through Rust `rusqlite` with bundled SQLite so the Tauri runtime owns storage access without adding a frontend database dependency or relying on a system SQLite install.

Initial tables:

```text
schema_migrations
settings
source_configs
runtime_snapshots
adapter_runs
command_audits
```

Persistence rules:

- settings, source config, snapshot JSON, and command result JSON are schema-validated before writes and after reads;
- `runtime_snapshots` are retained by count in the first persistence milestone and by age when the retention setting is added;
- `adapter_runs` store sanitized summaries only;
- `command_audits` are append-oriented and may only update status/result metadata for the same audit ID;
- sensitive marker scans cover persisted rows before release.

## Alternatives Considered

- **Flat JSON files:** simpler initially, but weaker for audit history, retention cleanup, and migrations.
- **Browser localStorage/IndexedDB:** keeps persistence too close to the UI and weakens native storage/control boundaries.
- **Hosted database:** conflicts with local-first V5 scope and privacy requirements.

## Consequences

- Migration tests must exist before user settings ship.
- The app must handle storage unavailable/corrupt data through typed errors.
- SQLite rows are treated as untrusted on read and must be parsed through validation.
- Release verification must include a sensitive marker scan over persisted data.

## Verification Required Before Reversal

Revisit this ADR only if SQLite creates a concrete packaging or runtime blocker. A reversal must include:

- evidence from packaged-app verification;
- migration and retention alternative;
- command audit integrity alternative;
- sensitive-data scanning strategy for the replacement store.
