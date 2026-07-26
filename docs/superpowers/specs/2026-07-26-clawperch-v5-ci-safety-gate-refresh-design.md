# ClawPerch V5 Phase 13 CI Safety Gate Refresh Design

> Date: 2026-07-26
> Status: Phase 13 post-MVP release hardening spec
> Scope: CI workflow refresh for the latest safety gates
> Related ADR: `docs/architecture/adr-0010-ci-safety-gate-refresh.md`
> Prior checkpoint: `04c1243 docs: 记录 Phase 12 安全门禁证据清单状态`

## 1. Goal

Phase 13 updates the existing GitHub Actions release-gates workflow so CI runs the latest ClawPerch safety chain after Phase 11 and Phase 12.

The slice preserves all runtime boundaries:

- fixture mode remains deterministic;
- real providers remain disabled by default;
- Local Scanner remains allowlist-only and metadata/summaries-only;
- raw provider payloads are never persisted;
- logs ingestion beyond checked-in fixture summaries remains disabled;
- `local-guarded` mutations remain disabled;
- dangerous commands remain blocked by Command Broker;
- new retention behavior beyond Phase 11 count-and-age diagnostics remains disabled;
- Phase 12 manifest artifacts stay local and ignored.

## 2. Non-Goals

Phase 13 does not add:

- logs ingestion;
- new provider kinds;
- local runtime mutation;
- guarded or dangerous command execution;
- broad scanner access;
- new data retention modes;
- raw adapter stdout/stderr retention;
- raw provider payload persistence;
- CI artifact upload for safety manifests;
- packaged release publishing.

## 3. Current State

The repository already exposes local gates:

```bash
pnpm verify:phase12-safety-manifest-gate
pnpm verify:phase11-age-retention-gate
pnpm verify:phase10-ci-gate
pnpm verify:phase9-diagnostics-gate
pnpm verify:phase8-release-gate
```

The current CI workflow still runs only:

```bash
pnpm verify:phase9-diagnostics-gate
pnpm verify:phase8-release-gate
```

The missing CI boundary is:

- Phase 11 age-retention proof is local-only;
- Phase 12 sanitized manifest proof is local-only;
- no focused script verifies that CI stayed current after Phase 12;
- no gate rejects CI artifact upload or raw-log retention if someone adds it later.

## 4. CI Boundary

Update `.github/workflows/release-gates.yml`.

### 4.1 Fast Safety Gate

Runs on pull requests, pushes to `main`, pushes to `codex/**`, and manual dispatch.

Responsibilities:

- check out the repository;
- install Node, pnpm, Python, and Rust stable;
- install Linux desktop dependencies required by the existing gates;
- run `pnpm install --frozen-lockfile`;
- run `pnpm verify:phase9-diagnostics-gate`;
- run `pnpm verify:phase11-age-retention-gate`;
- run `pnpm verify:phase12-safety-manifest-gate`.

Ordering matters:

```text
Phase 9 diagnostics -> Phase 11 age retention -> Phase 12 manifest
```

The Phase 9 command remains explicit so the historical Phase 10 CI gate continues to validate the original safety baseline. Phase 11 may also call Phase 9 internally; that duplication is acceptable for this release-hardening slice.

### 4.2 Read-Only Real-Source Gate

Runs on pushes to `main` and manual dispatch, not every pull request.

Responsibilities stay unchanged:

- repeat toolchain setup;
- install Playwright Chromium dependencies;
- run `pnpm verify:phase8-release-gate`.

The Phase 8 gate remains the source of truth for provider guidance, adapter privacy probes, fixture determinism, source health history, Playwright fixture journeys, production build marker scanning, Command Broker dangerous-block regression, sensitive-marker scan, and raw-leak scan.

## 5. Phase 13 Verification Script

Add:

```bash
pnpm verify:phase13-ci-safety-refresh-gate
python3 scripts/verify_phase13_ci_safety_gate_refresh.py
```

The script must verify:

- root package script wiring;
- ADR/spec/plan files exist and mention the blocked scopes;
- `.github/workflows/release-gates.yml` exists;
- workflow triggers include pull requests, pushes, and manual dispatch;
- workflow includes `pnpm install --frozen-lockfile`;
- workflow includes `pnpm verify:phase9-diagnostics-gate`;
- workflow includes `pnpm verify:phase11-age-retention-gate`;
- workflow includes `pnpm verify:phase12-safety-manifest-gate`;
- workflow includes `pnpm verify:phase8-release-gate`;
- Phase 9 appears before Phase 11, and Phase 11 appears before Phase 12;
- Playwright Chromium dependency installation appears before the Phase 8 gate;
- workflow does not call `pnpm verify:v5-release`;
- workflow does not use `actions/upload-artifact`;
- workflow does not introduce dangerous command execution markers;
- `git diff --check` passes.

## 6. Red Test Requirements

Start implementation with a failing Phase 13 gate:

- create `scripts/verify_phase13_ci_safety_gate_refresh.py`;
- add the root package script;
- run `python3 scripts/verify_phase13_ci_safety_gate_refresh.py`;
- confirm it fails because `.github/workflows/release-gates.yml` does not yet include `pnpm verify:phase11-age-retention-gate` and `pnpm verify:phase12-safety-manifest-gate`.

Only after the Red failure should the workflow be updated.

## 7. Self-Review

- Placeholder scan: no unresolved placeholders are intentionally left.
- Scope check: this spec only refreshes CI safety-gate wiring and does not enable new runtime capabilities.
- Boundary check: CI calls existing local gates instead of duplicating safety logic.
- Privacy check: no raw command output, local paths, prompts, logs, scanner file contents, adapter stdout/stderr, full commands, or provider payloads are uploaded or persisted.
- Cost check: the fast job gets slower, but the added cost is accepted before higher-risk post-MVP work begins.
