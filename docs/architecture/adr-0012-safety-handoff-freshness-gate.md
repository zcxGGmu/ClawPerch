# ADR 0012: Safety Handoff Freshness Is Release-Gated

> Date: 2026-07-26
> Status: proposed for Phase 15 release hardening
> Owner: ClawPerch maintainers
> Review date: 2026-08-26

## Context

Phase 14 aligned the sanitized safety-gate evidence manifest with the latest Phase 13 CI safety chain. The next safe post-MVP step should not expand runtime, source, command, scanner, retention, or payload-persistence behavior.

The remaining low-risk gap is handoff freshness. ClawPerch depends on `tasks/todo.md`, `tasks/clawperch-v5-development-checklist.md`, and `tasks/next-startup-prompt.md` to restart work safely. Those files are updated manually after each checkpoint, and the project lessons already require future sessions to confirm `git status`, the current branch, and `git log -1 --oneline` before proceeding. A stale handoff prompt could point a future worker to an old phase, omit the latest safety chain, or weaken the blocked-scope reminders before a risky post-MVP capability starts.

## Decision

Add a Phase 15 Safety Handoff Freshness Gate.

Phase 15 adds a focused local verifier that checks documentation and task handoff surfaces agree on the current safety posture. The verifier will assert:

- `package.json` exposes `pnpm verify:phase15-safety-handoff-gate`;
- ADR 0012, the Phase 15 design spec, the Phase 15 implementation plan, README, `tasks/todo.md`, `tasks/clawperch-v5-development-checklist.md`, and `tasks/next-startup-prompt.md` exist;
- README documents the Phase 15 gate;
- the task handoff files tell the next startup to run `git status --short --branch`, `git branch --show-current`, and `git log -1 --oneline`;
- the handoff surfaces mention the latest completed Phase 14 code checkpoint `a55581c test: 对齐 Phase 14 安全门禁证据链` and status checkpoint `b9a76fb docs: 记录 Phase 14 安全门禁证据链状态`;
- the handoff surfaces mention `pnpm verify:phase15-safety-handoff-gate` and the upstream Phase 14/13/12/11/10/9/8 gates;
- blocked high-risk scopes remain explicit: logs ingestion, `local-guarded` mutations, dangerous command execution, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, and CI artifact upload.

The verifier may call the existing Phase 14 gate as an upstream evidence check, but it must not run packaged release smoke, upload artifacts, read local source roots, execute commands through the broker, or generate raw diagnostics.

## Non-Goals

Phase 15 does not add or enable:

- logs ingestion;
- `local-guarded` mutations;
- dangerous command execution;
- broad scanner access;
- new retention behavior;
- raw provider payload persistence;
- raw command output retention;
- CI artifact upload;
- new real-source providers;
- runtime snapshot schema changes;
- command broker policy changes.

## Consequences

- Restart prompts and status trackers become part of the release-hardening surface.
- Future post-MVP slices get a cheap guard against stale handoff instructions before any higher-risk capability starts.
- Phase 15 adds documentation and verifier maintenance cost but does not change app runtime behavior.
- Future phases that update the safety chain or checkpointing habit must update the Phase 15 verifier deliberately.

## Verification Required Before Reversal

Revisit this ADR only if handoff freshness checks create repeated false positives. A reversal must include:

- fresh evidence from Phase 15 and Phase 14 gates;
- a replacement mechanism that keeps the next-startup prompt, task checklist, README, and blocked-scope reminders synchronized;
- proof that fixture mode remains deterministic, real providers remain disabled by default, Local Scanner remains allowlist-only and metadata/summaries-only, Command Broker dangerous commands remain blocked, and raw payload retention remains blocked.
