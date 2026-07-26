# ClawPerch V5 Phase 16 Safety Gate Index Consistency Design

> Date: 2026-07-26
> Status: Phase 16 post-MVP release hardening spec
> Scope: safety-gate index metadata and drift verification only
> Related ADR: `docs/architecture/adr-0013-safety-gate-index-consistency.md`
> Startup evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git branch --show-current` returned `codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `bb5191c docs: 记录 Phase 15 安全交接新鲜度状态`.

## 1. Goal

Phase 16 adds a release-hardening index that keeps ClawPerch safety-gate labels, package scripts, README documentation, handoff docs, and manifest defaults synchronized before any higher-risk post-MVP capability starts.

This slice is intentionally low risk:

- fixture mode remains deterministic;
- real providers remain disabled by default;
- Local Scanner remains allowlist-only and metadata/summaries-only;
- privacy probe tests remain required;
- Command Broker dangerous commands remain blocked;
- `rawPayloadRetention` remains blocked;
- raw command output retention and CI artifact upload remain blocked.

## 2. Non-Goals

Phase 16 does not add:

- runtime adapter behavior;
- new Runtime Snapshot fields;
- real-source provider reads;
- Local Scanner reach;
- command broker behavior;
- diagnostic retention settings or cleanup behavior;
- logs ingestion;
- raw provider payload persistence;
- CI artifact upload.

## 3. Current State

Phase 15 completed a handoff freshness gate:

- Phase 15 planning/Red checkpoint: `de77e00 docs: 规划 Phase 15 安全交接新鲜度门禁`;
- Phase 15 implementation checkpoint: `e9f9895 test: 添加 Phase 15 安全交接新鲜度门禁`;
- latest handoff status checkpoint at startup: `bb5191c docs: 记录 Phase 15 安全交接新鲜度状态`;
- current upstream gate: `pnpm verify:phase15-safety-handoff-gate`.

The safety-gate chain appears in several places:

- `package.json`;
- `README.md`;
- `tasks/todo.md`;
- `tasks/clawperch-v5-development-checklist.md`;
- `tasks/next-startup-prompt.md`;
- `scripts/generate_phase12_safety_gate_manifest.py`;
- `scripts/verify_phase15_safety_handoff_freshness.py`;
- `.github/workflows/release-gates.yml`.

The gap is not runtime behavior. The gap is index drift across these checked-in surfaces.

## 4. Safety Gate Index Contract

Create:

```text
docs/release/clawperch-v5-safety-gate-index.json
```

The JSON schema is intentionally simple and local to the Phase 16 verifier:

```json
{
  "schemaVersion": "clawperch.safety-gate-index.v1",
  "updatedAt": "2026-07-26",
  "gates": [
    {
      "id": "phase16-safety-index",
      "phase": 16,
      "scriptName": "verify:phase16-safety-index-gate",
      "command": "pnpm verify:phase16-safety-index-gate",
      "scriptPath": "scripts/verify_phase16_safety_gate_index.py",
      "scope": "release-hardening",
      "runsUpstream": "phase15-safety-handoff"
    }
  ],
  "blockedScopes": {
    "logsIngestion": "blocked",
    "localGuardedMutations": "blocked",
    "dangerousCommands": "blocked",
    "broadScannerAccess": "blocked",
    "newRetentionBehavior": "blocked",
    "rawProviderPayloadPersistence": "blocked",
    "rawCommandOutputRetention": "blocked",
    "ciArtifactUpload": "blocked"
  },
  "redaction": {
    "rawCommandOutputRetained": false,
    "rawProviderPayloadRetained": false,
    "localPathsRetained": false,
    "promptsRetained": false,
    "logsRetained": false,
    "adapterStdoutStderrRetained": false,
    "scannerFileContentsRetained": false
  }
}
```

Required gate order:

```text
phase16-safety-index
phase15-safety-handoff
phase14-safety-chain
phase13-ci-safety-refresh
phase12-safety-manifest
phase11-age-retention
phase10-ci-gate
phase9-diagnostics
phase8-release
```

The index records command labels only. It must not record raw command output or local machine paths.

## 5. Verification Gate

Add:

```bash
pnpm verify:phase16-safety-index-gate
python3 scripts/verify_phase16_safety_gate_index.py
```

The verifier must prove:

1. `package.json` exposes `verify:phase16-safety-index-gate`.
2. ADR 0013, this spec, the Phase 16 implementation plan, README, and the safety-gate index exist.
3. The index schema version is `clawperch.safety-gate-index.v1`.
4. The index gate order is exactly Phase 16 through Phase 8.
5. Every index command exists in `package.json` scripts.
6. README and handoff docs mention the Phase 16 gate plus upstream Phase 15/14/13/12/11/10/9/8 gates.
7. The Phase 12 manifest generator still defaults to Phase 13 through Phase 8, avoiding circular Phase 16 or Phase 15 recursion.
8. The Phase 15 verifier still expects Phase 15 through Phase 8, avoiding a circular dependency on Phase 16.
9. The index, docs, and handoff surfaces keep blocked-scope language visible.
10. Index artifacts contain no raw command output, raw provider payloads, absolute local paths, prompts, logs, scanner file contents, adapter stdout/stderr, full commands, or artifact upload configuration.
11. The upstream Phase 15 gate passes.
12. `git diff --check` passes.

## 6. Red Test Requirements

Start Phase 16 with Red tests before implementation:

- add `scripts/tests/test_phase16_safety_gate_index.py`;
- the test runs `python3 scripts/verify_phase16_safety_gate_index.py`;
- before implementation, the test must fail because the verifier file does not exist;
- only after that Red failure should the index, verifier, package script, README section, and handoff docs be updated.

## 7. Final Verification

Final Phase 16 verification must include:

```bash
python3 -m pytest scripts/tests/test_phase16_safety_gate_index.py -q
pnpm verify:phase16-safety-index-gate
pnpm verify:phase15-safety-handoff-gate
pnpm verify:phase14-safety-chain-gate
pnpm verify:phase13-ci-safety-refresh-gate
pnpm verify:phase12-safety-manifest-gate
pnpm verify:phase11-age-retention-gate
pnpm verify:phase10-ci-gate
pnpm verify:phase9-diagnostics-gate
pnpm verify:phase8-release-gate
python3 -m py_compile scripts/verify_phase16_safety_gate_index.py scripts/tests/test_phase16_safety_gate_index.py
git diff --check
```

## 8. Self-Review

- Scope check: Phase 16 only adds metadata and drift verification.
- Boundary check: Phase 16 does not change Tauri, React, Runtime Snapshot, adapter, source provider, scanner, command broker, SQLite retention, or CI artifact upload behavior.
- Circularity check: Phase 16 may call Phase 15, but Phase 15 must not require Phase 16.
- Privacy check: the safety-gate index is command labels and blocked-scope metadata only.
- Verification check: Red pytest must fail before the verifier exists; Green verification must pass after implementation.
