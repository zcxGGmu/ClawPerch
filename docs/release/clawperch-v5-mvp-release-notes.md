# ClawPerch V5 MVP Release Notes

> Version: `0.1.0`
> Candidate type: local desktop MVP release candidate

## Summary

ClawPerch V5 MVP turns the V4 Agent Mission Control prototype into a Tauri desktop app. The release candidate focuses on validated Runtime Snapshot rendering, compact Agent rows, local settings persistence, Command Broker safety previews, fixture-mode verification, and packaged-app smoke checks.

## Included

- Tauri + React desktop shell with app metadata for `ClawPerch`.
- Shared `@clawperch/runtime-contract` validation for `clawperch.agent-runtime-state.v2`.
- Python Runtime Adapter package for fixture Runtime Snapshot generation and privacy cleaning.
- React Agent Mission Control UI with compact Agent rows, detail drawer, task pipeline, activity stream, governance panel, source health, settings, and command preview surfaces.
- SQLite settings, Runtime Snapshot, adapter run, and command audit persistence through the Tauri boundary.
- Command Broker MVP for safe, guarded, and dangerous command classification. Dangerous commands remain blocked.
- Task 9 E2E, sensitive-marker, and screenshot gate retained in `pnpm verify:v5-local`.
- Release candidate verification through `pnpm verify:v5-release`, including packaged debug app build, packaged app launch smoke, production dependency audit, Cargo verification, adapter pytest, bundled-app marker scan, and release docs checks.

## Runtime Modes

- `fixture`: default and fully verified for this release candidate.
- `local-readonly`: documented V5 mode for first real-source integration, not included as an enabled source workflow in this candidate.
- `local-guarded`: documented V5 mode for future guarded operations, not included as an enabled real-command workflow in this candidate.

## Privacy and Safety

- Runtime Snapshot data is validated before rendering and persistence.
- UI components do not read OpenClaw, Codex, local scanner, logs, filesystem, or process sources directly.
- Sensitive-marker scan covers DOM artifacts, dist output, SQLite/storage artifacts, command audit artifacts, adapter fixtures, adapter artifacts, and packaged-app bundle output.
- Command Broker blocks unknown and dangerous command IDs and records sanitized audit metadata.

## Not Included

- Real OpenClaw or Codex source integration.
- Cloud backend, hosted sync, multi-user permissions, or team administration.
- Dangerous command execution.
- Plugin marketplace or arbitrary connector system.
- Full i18n framework.

## Known Limitations

- The MVP release candidate is optimized for deterministic fixture-mode smoke, not production real-source monitoring.
- Packaged smoke uses a debug Tauri app bundle for local verification.
- `local-readonly` and `local-guarded` remain architecture modes until Phase 8 source integration adds explicit source config and provider UX.
- Manual QA is required before tagging a shareable release candidate.
