# ClawPerch V5 Phase 14 Safety Gate Chain Evidence Alignment Design

> Status: Phase 14 post-MVP release hardening spec
> Scope: sanitized safety-gate evidence chain consistency only
> Related ADR: `docs/architecture/adr-0011-safety-gate-chain-evidence-alignment.md`
> Startup evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `9fbbe67 docs: 记录 Phase 13 CI 安全门禁实现状态`.

## 1. Goal

Phase 14 aligns local safety-gate evidence with the latest Phase 13 CI safety chain before any higher-risk post-MVP capability starts.

The expected post-Phase-14 behavior is:

- the default local safety manifest records Phase 13 CI safety refresh evidence first;
- Phase 12, Phase 11, Phase 10, Phase 9, and Phase 8 remain in the local evidence chain;
- the manifest stays sanitized, local-only, and ignored by git;
- CI continues to run Phase 9, then Phase 11, then Phase 12 on pull requests and branch pushes;
- no runtime source, scanner, command, retention, or payload boundary changes.

## 2. Non-Goals

Phase 14 does not add:

- logs ingestion;
- `local-guarded` mutations;
- dangerous command execution;
- broad scanner access;
- new diagnostic retention behavior;
- raw provider payload persistence;
- raw command output retention;
- CI artifact upload;
- new providers or provider config fields.

## 3. Current State

Current local gates:

```bash
pnpm verify:phase13-ci-safety-refresh-gate
pnpm verify:phase12-safety-manifest-gate
pnpm verify:phase11-age-retention-gate
pnpm verify:phase10-ci-gate
pnpm verify:phase9-diagnostics-gate
pnpm verify:phase8-release-gate
```

Current gap:

- `scripts/generate_phase12_safety_gate_manifest.py` defaults to Phase 11, Phase 10, Phase 9, and Phase 8 only;
- README says Phase 12 records Phase 8/9/10/11 gate status metadata;
- Phase 13 CI wiring is verified locally, but not represented in the normalized manifest evidence chain;
- there is no focused Phase 14 gate proving manifest, package scripts, CI workflow, docs, and blocked scopes agree.

## 4. Evidence Chain Contract

The default manifest gate order after Phase 14 is:

| Order | Manifest ID | Command Label |
| ---: | --- | --- |
| 1 | `phase13-ci-safety-refresh` | `pnpm verify:phase13-ci-safety-refresh-gate` |
| 2 | `phase12-safety-manifest` | `pnpm verify:phase12-safety-manifest-gate` |
| 3 | `phase11-age-retention` | `pnpm verify:phase11-age-retention-gate` |
| 4 | `phase10-ci-gate` | `pnpm verify:phase10-ci-gate` |
| 5 | `phase9-diagnostics` | `pnpm verify:phase9-diagnostics-gate` |
| 6 | `phase8-release` | `pnpm verify:phase8-release-gate` |

The schema version remains `clawperch.safety-gate-manifest.v1` because the manifest still contains the same top-level fields: `schemaVersion`, `generatedAt`, `repository`, `gates`, `blockedScopes`, `redaction`, and `artifacts`.

The manifest must still set every blocked scope to `blocked`:

- `logsIngestion`
- `localGuardedMutations`
- `dangerousCommands`
- `broadScannerAccess`
- `newRetentionBehavior`
- `rawProviderPayloadPersistence`

The manifest must still set every redaction flag to `false`:

- `rawCommandOutputRetained`
- `rawProviderPayloadRetained`
- `localPathsRetained`
- `promptsRetained`
- `logsRetained`
- `adapterStdoutStderrRetained`
- `scannerFileContentsRetained`

## 5. Verification Gate

Add a Phase 14 focused verifier:

```bash
pnpm verify:phase14-safety-chain-gate
python3 scripts/verify_phase14_safety_gate_chain.py
```

The verifier must prove:

- `package.json` exposes `verify:phase14-safety-chain-gate`;
- ADR 0011, this spec, the Phase 14 plan, and README mention Phase 13 through Phase 8 gate labels;
- the default dry-run manifest includes Phase 13 first and keeps Phase 12/11/10/9/8 afterward;
- Phase 13 CI workflow still runs Phase 9 before Phase 11 before Phase 12;
- Phase 8 remains limited to `main` and manual workflow runs;
- `actions/upload-artifact`, `pnpm verify:v5-release`, `execute_shell_command`, raw prompt markers, raw provider markers, and absolute local paths are absent from workflow and generated manifest artifacts;
- `git diff --check` passes.

## 6. Red Test Requirements

Start Phase 14 implementation with red tests before changing the manifest generator:

```bash
python3 -m pytest scripts/tests/test_phase14_safety_gate_chain_consistency.py -q
```

Expected Red failure:

- the dry-run manifest starts with `phase11-age-retention`, not `phase13-ci-safety-refresh`;
- the generated Markdown report does not mention `phase13-ci-safety-refresh`.

Only after the Red failure should implementation update the manifest generator, Phase 12 verifier expectations, README, package script wiring, and the Phase 14 verifier.

## 7. Self-Review

- Scope check: this phase changes only local evidence and verification wiring.
- Boundary check: it does not add runtime commands, provider reads, scanner reach, mutations, retention settings, or raw payload persistence.
- Privacy check: manifests remain local ignored artifacts and do not retain stdout/stderr, provider payloads, prompts, logs, scanner file contents, full commands, or local paths.
- CI check: Phase 14 does not upload artifacts or run packaged release smoke in pull-request CI.
