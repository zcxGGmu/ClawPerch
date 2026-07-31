# ClawPerch V5 Phase 12 Safety Gate Evidence Manifest Design

> Date: 2026-07-26
> Status: Phase 12 post-MVP release hardening spec
> Scope: sanitized release-gate evidence reporting
> Related ADR: `docs/architecture/adr-0009-safety-gate-evidence-manifest.md`
> Prior checkpoint: `e4bdd32 docs: 记录 Phase 11 诊断年龄保留状态`

## 1. Goal

Phase 12 adds a sanitized safety gate evidence manifest so maintainers can review one local report before starting higher-risk post-MVP capabilities.

The slice preserves all current runtime boundaries:

- fixture mode remains deterministic;
- real providers remain disabled by default;
- Local Scanner remains allowlist-only and metadata/summaries-only;
- raw provider payloads are never persisted;
- logs ingestion beyond checked-in fixture summaries remains disabled;
- `local-guarded` mutations remain disabled;
- dangerous commands remain blocked by Command Broker;
- new retention behavior beyond Phase 11 count-and-age diagnostics remains disabled.

## 2. Non-Goals

Phase 12 does not add:

- logs ingestion;
- new provider kinds;
- local runtime mutation;
- guarded or dangerous command execution;
- broad scanner access;
- new data retention modes;
- raw adapter stdout/stderr retention;
- raw provider payload persistence;
- release publishing.

## 3. Current State

The repository already exposes local gates:

```bash
pnpm verify:phase11-age-retention-gate
pnpm verify:phase10-ci-gate
pnpm verify:phase9-diagnostics-gate
pnpm verify:phase8-release-gate
pnpm verify:v5-release
```

The missing evidence boundary is:

- no normalized machine-readable safety-gate manifest exists;
- command outcomes are recorded in handoff notes but not in a consistent schema;
- CI wiring proves gates exist, but local release reviews still need to correlate multiple files;
- there is no focused check proving high-risk scopes stay listed as blocked in a release evidence artifact.

## 4. Manifest Contract

The generator writes JSON and Markdown reports under:

```text
apps/desktop/e2e/.artifacts/safety-gates/
```

That directory is already ignored by `.gitignore`, matching existing E2E artifact handling.

The JSON manifest schema version is:

```json
{
  "schemaVersion": "clawperch.safety-gate-manifest.v1",
  "generatedAt": "2026-07-26T00:00:00Z",
  "repository": {
    "branch": "codex/phase4-runtime-adapter",
    "commit": "e4bdd32"
  },
  "gates": [
    {
      "id": "phase11-age-retention",
      "command": "pnpm verify:phase11-age-retention-gate",
      "status": "passed",
      "durationMs": 1234
    }
  ],
  "blockedScopes": {
    "logsIngestion": "blocked",
    "localGuardedMutations": "blocked",
    "dangerousCommands": "blocked",
    "broadScannerAccess": "blocked",
    "newRetentionBehavior": "blocked",
    "rawProviderPayloadPersistence": "blocked"
  },
  "redaction": {
    "rawCommandOutputRetained": false,
    "rawProviderPayloadRetained": false,
    "localPathsRetained": false
  }
}
```

The report may include safe command labels, exit codes, durations, and relative artifact names. It must not include raw stdout/stderr, raw provider payloads, absolute local paths, prompts, full commands from audited Agents, full log bodies, scanner file contents, or adapter raw output.

## 5. CLI Boundary

Add:

```bash
python3 scripts/generate_phase12_safety_gate_manifest.py --gates phase11,phase10,phase9,phase8
pnpm verify:phase12-safety-manifest-gate
```

The generator supports:

- `--gates`: comma-separated allowlisted gate IDs;
- `--output-dir`: optional path, defaulting to `apps/desktop/e2e/.artifacts/safety-gates`;
- `--dry-run`: writes a manifest with `skipped` gate statuses without running heavy commands, for quick schema checks;
- `--fail-fast`: stops on the first failed gate.

The generator calls existing gate scripts instead of duplicating their logic.

## 6. Phase 12 Verification Gate

Add:

```bash
python3 scripts/verify_phase12_safety_manifest_gate.py
```

The verification gate must check:

- ADR/spec/plan files exist and mention the blocked scopes;
- `package.json` exposes `verify:phase12-safety-manifest-gate`;
- the generator exists;
- a dry-run manifest validates against the expected schema;
- generated JSON and Markdown do not contain forbidden raw-output markers or absolute local paths;
- the output directory is ignored by `.gitignore`;
- Phase 8/9/10/11 gate commands remain referenced;
- `git diff --check` passes.

## 7. Red Test Requirements

Start implementation with Red checks:

- add the Phase 12 verification script and root script wiring;
- run `python3 scripts/verify_phase12_safety_manifest_gate.py`;
- confirm it fails because `scripts/generate_phase12_safety_gate_manifest.py` does not exist;
- add Python tests for manifest schema/redaction behavior;
- run the focused tests and confirm they fail before the generator exists.

Only after the Red failures should the generator be implemented.

## 8. Self-Review

- Placeholder scan: no unresolved placeholder markers are intentionally left.
- Scope check: this spec only adds sanitized evidence reporting and does not enable runtime capabilities.
- Boundary check: existing Phase 8/9/10/11 gates remain the source of truth.
- Privacy check: raw command output, raw provider payloads, logs, prompts, full commands, adapter stdout/stderr, scanner file contents, and absolute local paths are excluded from artifacts.
- Cost check: `--dry-run` supports fast schema validation; full gate execution remains explicit.
