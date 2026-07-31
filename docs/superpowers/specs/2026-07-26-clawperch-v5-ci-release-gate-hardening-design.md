# ClawPerch V5 Phase 10 CI Release Gate Hardening Design

> Date: 2026-07-26
> Status: Phase 10 post-MVP release hardening spec
> Scope: CI workflow wiring for existing safety and release gates
> Related ADR: `docs/architecture/adr-0007-ci-release-gate-hardening.md`
> Prior checkpoint: `6a1089c docs: 记录 ClawPerch V5 Phase 9 诊断保留状态`

## 1. Goal

Phase 10 moves the existing local safety gates into CI so future post-MVP work starts from automated release protection.

The slice intentionally preserves current runtime behavior:

- fixture mode remains deterministic;
- real providers remain disabled by default;
- Local Scanner remains allowlist-only and metadata/summaries-only;
- raw provider payloads are never persisted;
- logs ingestion beyond checked-in fixture summaries remains disabled;
- `local-guarded` mutations remain disabled;
- dangerous commands remain blocked by Command Broker.

## 2. Non-Goals

Phase 10 does not add:

- real logs ingestion;
- new provider kinds;
- guarded or dangerous command execution;
- broad scanner access;
- age-based diagnostic retention;
- raw adapter stdout/stderr retention;
- raw provider payload persistence;
- packaged app release publishing.

## 3. Current State

The repository already exposes local gates:

```bash
pnpm verify:phase8-release-gate
pnpm verify:phase9-diagnostics-gate
pnpm verify:v5-local
pnpm verify:v5-release
```

The missing CI boundary is:

- no `.github/workflows` release-gate workflow exists;
- sensitive marker scanning is not enforced by CI;
- Phase 8/9 safety gates rely on manual execution only;
- there is no focused script that proves CI wiring contains the right gate commands and blocked-scope language.

## 4. CI Boundary

Create `.github/workflows/release-gates.yml` with two jobs.

### 4.1 Fast Safety Gate

Runs on pull requests, pushes to `main`, pushes to `codex/**`, and manual dispatch.

Responsibilities:

- check out the repository;
- install Node and pnpm;
- install Python;
- install Rust stable;
- run `pnpm install --frozen-lockfile`;
- run `pnpm verify:phase9-diagnostics-gate`.

This job gives every change CI coverage for:

- focused Rust diagnostic retention tests;
- focused frontend diagnostics/settings tests;
- Command Broker dangerous-block regression;
- sensitive marker scan;
- whitespace checks.

### 4.2 Read-Only Real-Source Gate

Runs on pushes to `main` and manual dispatch, not every pull request.

Responsibilities:

- repeat the same toolchain setup;
- install Playwright Chromium dependencies;
- run `pnpm verify:phase8-release-gate`.

This job gives main/release verification for:

- provider guidance;
- adapter privacy probes and fixture determinism;
- runtime fixture contract validation;
- source health history;
- frontend source/command surfaces;
- Playwright fixture journeys;
- desktop production build marker scanning;
- Command Broker dangerous-block regression;
- sensitive marker scan;
- raw leak scan.

## 5. Phase 10 Verification Script

Add:

```bash
pnpm verify:phase10-ci-gate
python3 scripts/verify_phase10_ci_release_gate.py
```

The script must verify:

- root package script wiring;
- ADR/spec/plan files exist and mention the blocked scopes;
- `.github/workflows/release-gates.yml` exists;
- workflow triggers include pull requests, pushes, and manual dispatch;
- workflow includes `pnpm install --frozen-lockfile`;
- workflow includes `pnpm verify:phase9-diagnostics-gate`;
- workflow includes `pnpm verify:phase8-release-gate`;
- workflow includes Playwright Chromium dependency installation before the Phase 8 gate;
- workflow does not call `pnpm verify:v5-release` on every pull request;
- `git diff --check` passes.

## 6. Red Test Requirements

Start implementation with a failing Phase 10 gate:

- create `scripts/verify_phase10_ci_release_gate.py`;
- add the root package script;
- run `python3 scripts/verify_phase10_ci_release_gate.py`;
- confirm it fails because `.github/workflows/release-gates.yml` does not exist.

Only after the Red failure should the workflow file be added.

## 7. Self-Review

- Placeholder scan: no unresolved placeholders are intentionally left.
- Scope check: this spec only adds CI automation and does not enable new runtime capabilities.
- Boundary check: CI calls existing local gates instead of duplicating safety logic.
- Cost check: fast Phase 9 gate runs on PRs; heavier Phase 8 gate runs on `main` and manual dispatch.
- Privacy check: sensitive marker scanning moves into CI through the Phase 9 gate and remains in Phase 8.
