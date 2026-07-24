# ADR 0005: Commands Flow Through a Typed Safety Broker

> Date: 2026-07-24
> Status: accepted for V5 MVP
> Owner: ClawPerch maintainers
> Review date: 2026-08-24

## Context

ClawPerch will present actions for Agents, tasks, logs, refreshes, retries, approvals, rollback, and recovery. The UI must not build shell strings or directly mutate local runtime state. V5 should prove the safety model before enabling real guarded or dangerous operations.

## Decision

All user actions that affect runtime state flow through a **Command Broker** behind Tauri commands.

The broker owns:

- command whitelist;
- target-kind validation;
- risk classification: `safe`, `guarded`, `dangerous`;
- preview generation;
- approval requirement and stale-snapshot checks;
- audit metadata;
- rollback metadata;
- execution or block result.

V5 MVP behavior:

- `safe` commands may preview, audit, execute or simulate through the broker;
- `guarded` commands may preview and record approval metadata but remain blocked or simulated until stale approval and rollback behavior is verified;
- `dangerous` commands always return a blocked result.

The frontend sends command intent, target IDs, and approval metadata only. It never constructs shell text, process arguments, or source-specific commands.

## Alternatives Considered

- **Component-level command handlers:** faster UI wiring, but impossible to prove one safety boundary.
- **Adapter-level command execution:** mixes observation, mapping, and mutation responsibilities.
- **Enable guarded commands immediately:** too much safety risk before audit, stale approval, and rollback evidence are proven.

## Consequences

- Command UI components must be tested to prove they do not build shell strings.
- Every command attempt writes audit metadata.
- Unknown command IDs are rejected.
- Guarded commands require explicit preview and approval records.
- Dangerous command execution is deferred beyond V5 MVP.

## Verification Required Before Reversal

Revisit this ADR only if a real command workflow cannot fit intent-based broker APIs. A reversal must include:

- exact command workflow that fails the model;
- updated threat model;
- tests proving injection, stale approval, and audit controls remain intact;
- explicit user-visible safety implications.
