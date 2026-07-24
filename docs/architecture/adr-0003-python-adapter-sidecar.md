# ADR 0003: Runtime Adapter Starts as a Python Sidecar

> Date: 2026-07-24
> Status: accepted for V5 MVP
> Owner: ClawPerch maintainers
> Review date: 2026-08-24

## Context

The V4.8 prototype already has a Python Runtime Adapter spike with fixtures, mapping logic, privacy cleaning, and verification scripts. V5 must promote this boundary without rewriting stable spike behavior before the desktop shell and contract package expose real integration pressure.

Adapter work must keep raw OpenClaw, Codex, local scanner, and log payloads inside the adapter process.

## Decision

Keep the Runtime Adapter in Python for V5 MVP and invoke it through a local sidecar CLI:

```bash
clawperch-adapter generate \
  --sources <source-config.json> \
  --output <runtime-snapshot.json> \
  --mode fixture|local-readonly \
  --privacy strict
```

Package layout:

```text
packages/runtime-adapter/
  py/
    clawperch_adapter/
    tests/
  fixtures/
```

The adapter CLI returns structured exit codes:

| Code | Meaning |
| --- | --- |
| `0` | Snapshot generated successfully |
| `10` | One or more sources degraded but snapshot is valid |
| `20` | Snapshot validation failed |
| `30` | Privacy sanitizer blocked output |
| `40` | Source configuration invalid |
| `50` | Unexpected adapter failure |

The Tauri local runtime service may launch the adapter process, read the generated snapshot, validate it, persist accepted output, and delete temporary files unless debug retention is explicitly enabled.

## Alternatives Considered

- **Rewrite adapter in Rust immediately:** reduces sidecar packaging risk later, but discards the validated V4.8 spike too early.
- **Move adapter into frontend TypeScript:** violates source-boundary and privacy goals by pulling source parsing closer to rendering.
- **Keep adapter under `docs/prototypes`:** acceptable for V4.8, but too weak for V5 production boundaries.

## Consequences

- Python packaging and local invocation must be verified during Phase 4 and release packaging.
- Adapter stdout/stderr must be summarized and sanitized; raw provider payloads are never persisted.
- Rust may absorb stable, permission-sensitive, or performance-sensitive adapter logic in a post-MVP migration after real source integration proves the shape.
- The desktop runtime must handle sidecar unavailable, timeout, validation failure, privacy block, degraded source, and unexpected failure paths.

## Verification Required Before Reversal

Revisit this ADR if Python sidecar packaging or runtime invocation blocks a packaged MVP. A reversal must include:

- failing packaged-app evidence;
- parity tests for Rust or alternative adapter implementation;
- proof that privacy cleaning, provider health, and schema validation remain equivalent;
- migration plan preserving fixture mode determinism.
