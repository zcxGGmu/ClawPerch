# ADR 0001: V5 Desktop Shell Uses Tauri

> Date: 2026-07-24
> Status: accepted for V5 MVP
> Owner: ClawPerch maintainers
> Review date: 2026-08-24

## Context

ClawPerch V5 moves from prototype assets into a local-first desktop MVP. The app needs a lightweight shell, explicit local permissions, narrow native commands, tray/window support, and a web frontend that can preserve the V4 Agent Mission Control interaction model.

The MVP must avoid broad filesystem/process access, cloud dependencies, and direct UI access to OpenClaw, Codex, local scanner, or log sources.

## Decision

Use **Tauri + React + TypeScript + Vite** for the V5 desktop app.

The desktop shell lives under:

```text
apps/desktop/
```

Tauri owns:

- window, tray, and app lifecycle behavior;
- local permission boundaries;
- named IPC commands;
- adapter process invocation;
- SQLite access;
- Command Broker execution and audit entry points.

React owns:

- Agent Mission Control UI;
- runtime snapshot store and selectors;
- compact Agent rows, filters, drawer, pipeline, activity stream, governance panels, and settings;
- service-layer calls to Tauri commands.

Initial Tauri command whitelist:

```text
get_app_info
get_settings
save_settings
get_runtime_snapshot
refresh_runtime_snapshot
preview_command
record_command_approval
execute_safe_command
open_log_summary
```

Any command outside this list requires an implementation-plan update or a new ADR.

## Alternatives Considered

- **Electron:** easier Node integration, but larger footprint and weaker default fit for a small local permission-sensitive widget.
- **Browser-only app:** faster scaffold, but cannot prove desktop lifecycle, local permission, sidecar, storage, or command safety behavior.
- **Native-only Rust UI:** strong local control, but slows UI migration from the existing HTML prototype and raises frontend iteration cost.

## Consequences

- Rust code becomes part of the app boundary and must be tested with `cargo test`, `cargo fmt`, and Clippy.
- Frontend components must not call local sources directly; all local behavior crosses typed Tauri commands.
- Tauri permissions must start narrow and only expand when a verified source integration needs them.
- Package and release verification must cover both web build and desktop shell behavior.

## Verification Required Before Reversal

Revisit this ADR only if Tauri blocks a required V5 capability after a minimal reproduction proves the blocker. A reversal must include:

- the missing capability and reproduction steps;
- an Electron or alternative-shell spike;
- package size, permission, and command-boundary comparison;
- updated Phase 1-7 implementation plan.
