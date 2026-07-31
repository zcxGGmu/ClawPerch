# ADR 0007: CI Runs Safety Release Gates Before Riskier Post-MVP Work

> Date: 2026-07-26
> Status: proposed for Phase 10 release hardening
> Owner: ClawPerch maintainers
> Review date: 2026-08-26

## Context

Phase 8 completed read-only real-source integration and Phase 9 completed diagnostic retention hardening. Both phases now have local release gates, but the repository still depends on maintainers remembering to run them. The checklist also still records a gap: sensitive marker scanning is present locally and in release scripts, but not in CI.

The next engineering step should increase confidence without changing product permissions. CI hardening must not enable logs ingestion, local-guarded mutations, dangerous command execution, broad scanner access, age-based retention, or raw provider payload persistence.

## Decision

Add a Phase 10 CI release-gate boundary.

CI must run a fast safety job on pull requests and branch pushes:

- install the pinned pnpm workspace;
- run the focused Phase 9 diagnostic retention gate;
- therefore run diagnostic retention tests, Settings diagnostics tests, Command Broker dangerous-block regression, sensitive marker scan, and whitespace checks.

CI must also define a heavier read-only real-source release-gate job for `main` pushes and manual dispatch:

- install Playwright Chromium dependencies;
- run the consolidated Phase 8 real-source release gate;
- therefore prove provider guidance, adapter privacy probes, fixture determinism, source health history, E2E fixture journeys, production build marker scanning, Command Broker dangerous-block regression, and raw leak scanning.

Add a focused Phase 10 verification script that checks CI wiring, root package script wiring, the Phase 8/9 command boundaries, and the absence of newly enabled high-risk scopes.

## Alternatives Considered

- **Run only `pnpm test` in CI:** insufficient because it misses release-specific privacy, marker, raw-leak, E2E, and broker gate aggregation.
- **Run the full packaged release verifier on every pull request:** stronger, but too expensive for the first CI hardening slice because Tauri packaging and app launch smoke are slower and more environment-sensitive.
- **Delay CI until guarded commands or logs ingestion:** rejected because riskier features should start after automated safety gates exist.

## Consequences

- CI becomes the default enforcement point for marker scanning and dangerous-command non-regression.
- Heavy Phase 8 real-source gate remains available in CI without slowing every pull request.
- Future post-MVP capabilities must update this gate if they change source ingestion, scanner reach, command execution, retention, or payload persistence boundaries.
- Local release gates remain the source of truth; CI calls them rather than duplicating their logic in YAML.

## Verification Required Before Reversal

Revisit this ADR only if CI runtime or hosted runner limitations block required verification. A reversal must include:

- exact failing runner evidence;
- an alternative automated gate with equivalent sensitive-marker, privacy, and dangerous-command coverage;
- proof that local release gates remain runnable;
- updated tasks and release documentation.
