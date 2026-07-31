# ClawPerch V5 Phase 15 Safety Handoff Freshness Gate Design

> Status: Phase 15 post-MVP release hardening spec
> Scope: documentation and startup-handoff freshness only
> Related ADR: `docs/architecture/adr-0012-safety-handoff-freshness-gate.md`
> Startup evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git branch --show-current` returned `codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `b9a76fb docs: 记录 Phase 14 安全门禁证据链状态`.

## 1. Goal

Phase 15 adds a focused safety handoff freshness gate so future ClawPerch work restarts from current status, current safety gates, and current blocked-scope reminders before any higher-risk post-MVP capability starts.

This slice is intentionally low risk:

- fixture mode remains deterministic;
- real providers remain disabled by default;
- Local Scanner remains allowlist-only and metadata/summaries-only;
- privacy probe tests remain required;
- logs ingestion beyond checked-in fixture summaries remains disabled;
- `local-guarded` mutations remain disabled;
- dangerous commands remain blocked by Command Broker;
- new retention behavior beyond Phase 11 count-and-age diagnostics remains disabled;
- `rawPayloadRetention` remains blocked;
- raw command output retention and CI artifact upload remain blocked.

## 2. Non-Goals

Phase 15 does not add:

- runtime adapter behavior;
- new Runtime Snapshot fields;
- real-source provider reads;
- local scanner reach;
- command broker behavior;
- diagnostic retention settings or cleanup behavior;
- logs ingestion;
- raw provider payload persistence;
- release artifact upload.

## 3. Current State

Phase 14 completed the latest local safety evidence alignment:

- Phase 14 implementation checkpoint: `a55581c test: 对齐 Phase 14 安全门禁证据链`;
- latest status checkpoint at startup: `b9a76fb docs: 记录 Phase 14 安全门禁证据链状态`;
- latest safety evidence chain: Phase 13, Phase 12, Phase 11, Phase 10, Phase 9, then Phase 8;
- existing upstream gate: `pnpm verify:phase14-safety-chain-gate`.

The remaining manual handoff surfaces are:

- `README.md`;
- `tasks/todo.md`;
- `tasks/clawperch-v5-development-checklist.md`;
- `tasks/next-startup-prompt.md`.

These documents currently rely on manual review to stay synchronized with the latest phase and startup requirements.

## 4. Freshness Contract

Phase 15 introduces this local command:

```bash
pnpm verify:phase15-safety-handoff-gate
python3 scripts/verify_phase15_safety_handoff_freshness.py
```

The command must verify:

1. `package.json` exposes the Phase 15 gate with the exact script path.
2. ADR 0012, this spec, and the Phase 15 implementation plan exist.
3. README documents the Phase 15 gate command and states that it only checks handoff freshness.
4. `tasks/todo.md`, `tasks/clawperch-v5-development-checklist.md`, and `tasks/next-startup-prompt.md` mention Phase 15.
5. The handoff docs instruct startup to run:
   - `git status --short --branch`;
   - `git branch --show-current`;
   - `git log -1 --oneline`.
6. The handoff docs mention Phase 14 implementation checkpoint `a55581c` and status checkpoint `b9a76fb`.
7. The handoff docs mention all current safety gates:
   - `pnpm verify:phase15-safety-handoff-gate`;
   - `pnpm verify:phase14-safety-chain-gate`;
   - `pnpm verify:phase13-ci-safety-refresh-gate`;
   - `pnpm verify:phase12-safety-manifest-gate`;
   - `pnpm verify:phase11-age-retention-gate`;
   - `pnpm verify:phase10-ci-gate`;
   - `pnpm verify:phase9-diagnostics-gate`;
   - `pnpm verify:phase8-release-gate`.
8. The docs keep blocked-scope language visible:
   - logs ingestion;
   - `local-guarded` mutations;
   - dangerous command execution;
   - broad scanner access;
   - new retention behavior;
   - raw provider payload persistence;
   - raw command output retention;
   - CI artifact upload.
9. The upstream Phase 14 gate still passes.
10. `git diff --check` passes.

The verifier must not check exact current `HEAD`, because the status handoff commit itself will always be newest after completion. It checks that the restart process requires a fresh `git log -1 --oneline` confirmation instead.

## 5. Red Test Requirements

Start Phase 15 with Red tests before implementation:

- add `scripts/tests/test_phase15_safety_handoff_freshness.py`;
- the test runs `python3 scripts/verify_phase15_safety_handoff_freshness.py`;
- before implementation, the test must fail because the verifier file does not exist;
- only after that Red failure should the verifier, package script, README section, and handoff docs be updated.

## 6. Verification Gate

Final Phase 15 verification must include:

```bash
python3 -m pytest scripts/tests/test_phase15_safety_handoff_freshness.py -q
pnpm verify:phase15-safety-handoff-gate
pnpm verify:phase14-safety-chain-gate
pnpm verify:phase13-ci-safety-refresh-gate
pnpm verify:phase12-safety-manifest-gate
pnpm verify:phase11-age-retention-gate
pnpm verify:phase10-ci-gate
pnpm verify:phase9-diagnostics-gate
pnpm verify:phase8-release-gate
python3 -m py_compile scripts/verify_phase15_safety_handoff_freshness.py scripts/tests/test_phase15_safety_handoff_freshness.py
git diff --check
```

## 7. Self-Review

- Scope check: Phase 15 only checks documentation and handoff freshness.
- Boundary check: Phase 15 does not change Tauri, React, Runtime Snapshot, adapter, source provider, command broker, scanner, or retention behavior.
- Privacy check: the gate checks blocked-scope language and runs the upstream Phase 14 safety chain; it does not create raw artifacts.
- Verification check: Red pytest must fail before the verifier exists; Green verification must pass after implementation.
