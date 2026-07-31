# ClawPerch
ClawPerch is a lightweight desktop widget for monitoring and managing OpenClaw and Codex agents.

## V5 Desktop MVP

V5 starts the real local desktop app under `apps/desktop/`. The current scaffold uses Tauri, React, TypeScript, Vite, Vitest, and pnpm workspaces.

### Setup

```bash
pnpm install
```

### Desktop Scaffold Commands

```bash
pnpm --filter @clawperch/desktop test -- --run app-shell
pnpm --filter @clawperch/desktop typecheck
pnpm --filter @clawperch/desktop build
cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml
pnpm --filter @clawperch/desktop tauri build --debug --no-bundle --ci
pnpm verify:scaffold
```

The scaffold renders a minimal ClawPerch shell in `fixture` mode. Runtime Snapshot validation, adapter promotion, SQLite persistence, and Command Broker behavior remain in later V5 phases.

### Runtime Contract Commands

```bash
pnpm --filter @clawperch/runtime-contract test -- --run runtime-snapshot-schema
pnpm --filter @clawperch/runtime-contract typecheck
pnpm validate:runtime-fixtures
```

The shared `@clawperch/runtime-contract` package validates the V4.8 `clawperch.agent-runtime-state.v2` fixture and rejects malformed privacy, status, command risk, source health, heartbeat, event, cost, dangerous-command, and major-version cases.

### Runtime Adapter Package Commands

```bash
python3 -m pytest packages/runtime-adapter/py/tests -q
PYTHONPATH=packages/runtime-adapter/py python3 -m clawperch_adapter.cli generate --sources packages/runtime-adapter/fixtures/source-config.fixture.json --output /tmp/clawperch-runtime-snapshot.json --mode fixture --privacy strict
```

The promoted adapter package reads fixture providers from `packages/runtime-adapter/fixtures/`, generates a schema-valid `clawperch.agent-runtime-state.v2` Runtime Snapshot, maps degraded source runs to exit code `10`, and blocks privacy probe markers before output is written.

### Real Source Provider Guidance

Phase 8 read-only provider setup and error-state guidance is documented at `docs/operations/clawperch-v5-real-source-provider-guidance.md`.

```bash
pnpm verify:source-guidance
```

The guidance keeps real providers disabled by default, Local Scanner roots allowlist-only, provider output metadata/summaries-only, fixture mode deterministic, and Command Broker dangerous commands blocked.

### Phase 8 Real-Source Release Gate

```bash
pnpm verify:phase8-release-gate
```

The Phase 8 gate consolidates provider guidance, adapter privacy probes, fixture determinism, source health history, Playwright fixture journeys, production build marker scanning, Command Broker dangerous-block regression, and raw log/path/prompt leak checks. It does not enable logs ingestion, local-guarded mutations, or dangerous command execution.

### Phase 9 Diagnostic Retention Gate

```bash
pnpm verify:phase9-diagnostics-gate
```

The Phase 9 gate proves diagnostic retention is visible and bounded: Runtime Snapshot and adapter-run summary counts stay under the configured retention limit, raw payload retention remains blocked, Settings renders sanitized diagnostic status, sensitive-marker scanning stays green, and Command Broker dangerous commands remain blocked. It does not enable logs ingestion, local-guarded mutations, dangerous command execution, broad scanner access, or raw provider payload persistence.

### Phase 10 CI Release Gate

```bash
pnpm verify:phase10-ci-gate
```

The Phase 10 gate verifies GitHub Actions release-gate wiring: pull requests and branch pushes run the fast Phase 9 safety gate, while `main` and manual runs also execute the heavier Phase 8 read-only real-source gate after installing Playwright Chromium dependencies. It moves sensitive-marker scanning and dangerous-command blocking into CI without enabling logs ingestion, local-guarded mutations, dangerous command execution, broad scanner access, age-based retention, or raw provider payload persistence.

### Phase 11 Age-Based Diagnostic Retention Gate

```bash
pnpm verify:phase11-age-retention-gate
```

The Phase 11 gate proves sanitized Runtime Snapshots and adapter-run summaries are pruned by both count and age, Settings renders the active age policy without raw payloads, the Phase 9 upstream safety gate remains green, and sensitive-marker scanning still passes. It does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, or raw provider payload persistence.

### Phase 12 Safety Gate Evidence Manifest

```bash
pnpm verify:phase12-safety-manifest-gate
```

The Phase 12 gate proves sanitized release-gate evidence can be generated without retaining raw command output, raw provider payloads, local paths, prompts, logs, scanner file contents, or adapter stdout/stderr. It records Phase 8/9/10/11 gate status metadata and keeps logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, and raw provider payload persistence blocked.

### Phase 13 CI Safety Gate Refresh

```bash
pnpm verify:phase13-ci-safety-refresh-gate
```

The Phase 13 gate proves CI runs the latest Phase 9/11/12 fast safety chain and keeps Phase 8 on main/manual paths without enabling new runtime capabilities or uploading raw artifacts.

### Phase 14 Safety Gate Chain Evidence Alignment

```bash
pnpm verify:phase14-safety-chain-gate
```

The Phase 14 gate proves local safety-gate evidence records the latest `pnpm verify:phase13-ci-safety-refresh-gate`, `pnpm verify:phase12-safety-manifest-gate`, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, and `pnpm verify:phase8-release-gate` chain without retaining raw outputs, uploading artifacts, or enabling logs ingestion, local-guarded mutations, dangerous command execution, broad scanner access, new retention behavior, or raw provider payload persistence.

### Phase 15 Safety Handoff Freshness Gate

```bash
pnpm verify:phase15-safety-handoff-gate
```

The Phase 15 gate proves README, task status, checklist, and next-startup prompt stay synchronized with the latest Phase 14/13/12/11/10/9/8 safety chain and blocked-scope reminders. It does not enable logs ingestion, local-guarded mutations, dangerous command execution, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, or any runtime capability.

### Phase 16 Safety Gate Index Consistency

```bash
pnpm verify:phase16-safety-index-gate
```

The Phase 16 gate proves `docs/release/clawperch-v5-safety-gate-index.json`, package scripts, README, task status, checklist, next-startup prompt, and upstream `pnpm verify:phase15-safety-handoff-gate`, `pnpm verify:phase14-safety-chain-gate`, `pnpm verify:phase13-ci-safety-refresh-gate`, `pnpm verify:phase12-safety-manifest-gate`, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, and `pnpm verify:phase8-release-gate` labels stay synchronized. It does not enable logs ingestion, local-guarded mutations, dangerous command execution, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, or any runtime capability.

### Phase 17 Settings Release Readiness Panel

```bash
pnpm verify:phase17-release-readiness-gate
```

The Phase 17 gate proves Settings renders a read-only release-readiness summary from static checked-in metadata aligned to the Phase 16 safety-gate index. It does not enable logs ingestion, local-guarded mutations, dangerous command execution, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, or any runtime capability.

### Phase 18 Release Readiness Metadata Sync

```bash
pnpm verify:phase18-release-readiness-sync-gate
```

The Phase 18 gate proves the Settings release-readiness static metadata is generated from the checked-in Phase 16 safety-gate index and remains synchronized through an offline `--check` verifier. It does not enable logs ingestion, local-guarded mutations, dangerous command execution, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, or any runtime capability.

### Phase 19 Release Readiness History Snapshot

```bash
pnpm verify:phase19-release-readiness-history-gate
```

The Phase 19 gate proves Settings renders a sanitized release-readiness history generated from checked-in release metadata and the existing safety-gate index. It remains static and read-only: no logs ingestion, local-guarded mutations, dangerous command execution, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, or runtime capability is enabled.

Phase 19 history rendering is explicit: run `python3 scripts/generate_phase18_release_readiness_metadata.py --include-history` or `--include-history --check` for the full Settings metadata. The Phase 18 `--check` path remains base-only so Phase 18 does not depend on the optional Phase 19 history snapshot.

### Phase 20 Release Readiness Review Checklist

```bash
pnpm verify:phase20-release-readiness-review-gate
```

The Phase 20 gate proves Settings renders a static release-readiness review checklist generated from checked-in release metadata, the Phase 16 safety-gate index, and the Phase 19 history snapshot. It remains static and read-only: it does not enable logs ingestion, local-guarded mutations, dangerous command execution, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, or runtime capability.

Phase 20 review rendering is explicit: run `python3 scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review` or `--include-history --include-review --check` for the full Settings metadata. The Phase 18 base `--check` path and Phase 19 `--include-history --check` path remain independent from the optional Phase 20 review checklist.

### Phase 21 Release Readiness Boundary Matrix

```bash
pnpm verify:phase21-release-boundary-matrix-gate
```

The Phase 21 gate proves Settings renders a static release-readiness boundary matrix generated from checked-in release metadata, the Phase 16 safety-gate index, the Phase 19 history snapshot, and the Phase 20 review checklist. It remains static and read-only: it does not enable logs ingestion, local-guarded mutations, dangerous command execution, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, or runtime capability.

Phase 21 boundary rendering is explicit: run `python3 scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary` or `--include-history --include-review --include-boundary --check` for the full Settings metadata. The Phase 18 base `--check` path, Phase 19 `--include-history --check` path, and Phase 20 `--include-history --include-review --check` path remain independent from the optional Phase 21 boundary matrix.

### Phase 22 Release Handoff Packet

```bash
pnpm verify:phase22-release-handoff-packet-gate
```

The Phase 22 gate proves Settings renders a static release handoff packet generated from checked-in release metadata, the Phase 16 safety-gate index, the Phase 19 history snapshot, the Phase 20 review checklist, the Phase 21 boundary matrix, release notes, manual QA checklist, and the next-startup prompt. It remains static and read-only: it does not enable logs ingestion, local-guarded mutations, dangerous command execution, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, file export, archive creation, or runtime capability.

Phase 22 handoff rendering is explicit: run `python3 scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary --include-handoff` or `--include-history --include-review --include-boundary --include-handoff --check` for the full Settings metadata. The Phase 18 base `--check` path, Phase 19 `--include-history --check` path, Phase 20 `--include-history --include-review --check` path, and Phase 21 `--include-history --include-review --include-boundary --check` path remain independent from the optional Phase 22 handoff packet.

### Phase 23 Release Risk Register

```bash
pnpm verify:phase23-release-risk-register-gate
```

The Phase 23 gate proves Settings renders a static release risk register generated from checked-in release metadata, the Phase 16 safety-gate index, the Phase 19 history snapshot, the Phase 20 review checklist, the Phase 21 boundary matrix, the Phase 22 handoff packet, release notes, and manual QA checklist. It remains static and read-only: it does not enable logs ingestion, local-guarded mutations, dangerous command execution, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, file export, archive creation, or runtime capability.

Phase 23 risk rendering is explicit: run `python3 scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary --include-handoff --include-risk` or `--include-history --include-review --include-boundary --include-handoff --include-risk --check` for the full Settings metadata. The Phase 18 base `--check` path, Phase 19 `--include-history --check` path, Phase 20 `--include-history --include-review --check` path, Phase 21 `--include-history --include-review --include-boundary --check` path, and Phase 22 `--include-history --include-review --include-boundary --include-handoff --check` path remain independent from the optional Phase 23 risk register.

### Phase 24 Release Decision Summary

```bash
pnpm verify:phase24-release-decision-summary-gate
```

The Phase 24 gate proves Settings renders a static release decision summary generated from checked-in release metadata, the Phase 16 safety-gate index, the Phase 19 history snapshot, the Phase 20 review checklist, the Phase 21 boundary matrix, the Phase 22 handoff packet, the Phase 23 risk register, release notes, and manual QA checklist. It remains static and read-only: it does not enable logs ingestion, local-guarded mutations, dangerous command execution, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, file export, archive creation, or runtime capability.

Phase 24 decision rendering is explicit: run `python3 scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary --include-handoff --include-risk --include-decision` or `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --check` for the full Settings metadata. The Phase 18 base `--check` path, Phase 19 `--include-history --check` path, Phase 20 `--include-history --include-review --check` path, Phase 21 `--include-history --include-review --include-boundary --check` path, Phase 22 `--include-history --include-review --include-boundary --include-handoff --check` path, and Phase 23 `--include-history --include-review --include-boundary --include-handoff --include-risk --check` path remain independent from the optional Phase 24 decision summary.

### Phase 25 Release Operator Runbook

```bash
pnpm verify:phase25-release-operator-runbook-gate
```

The Phase 25 gate proves Settings renders a static release operator runbook generated from checked-in release metadata, the Phase 16 safety-gate index, the Phase 19 history snapshot, the Phase 20 review checklist, the Phase 21 boundary matrix, the Phase 22 handoff packet, the Phase 23 risk register, the Phase 24 decision summary, release notes, and manual QA checklist. It remains static and read-only: it does not enable logs ingestion, local-guarded mutations, dangerous command execution, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, file export, archive creation, or runtime capability.

Phase 25 runbook rendering is explicit: run `python3 scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook` or `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --check` for the full Settings metadata. The Phase 18 base `--check` path, Phase 19 `--include-history --check` path, Phase 20 `--include-history --include-review --check` path, Phase 21 `--include-history --include-review --include-boundary --check` path, Phase 22 `--include-history --include-review --include-boundary --include-handoff --check` path, Phase 23 `--include-history --include-review --include-boundary --include-handoff --include-risk --check` path, and Phase 24 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --check` path remain independent from the optional Phase 25 operator runbook.

### Phase 26 Release Troubleshooting Index

```bash
pnpm verify:phase26-release-troubleshooting-index-gate
```

The Phase 26 gate proves Settings renders a static release troubleshooting index generated from checked-in release metadata, the Phase 16 safety-gate index, the Phase 19 history snapshot, the Phase 20 review checklist, the Phase 21 boundary matrix, the Phase 22 handoff packet, the Phase 23 risk register, the Phase 24 decision summary, the Phase 25 operator runbook, release notes, and manual QA checklist. It remains static and read-only: it does not enable logs ingestion, local-guarded mutations, dangerous command execution, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, file export, archive creation, or runtime capability.

Phase 26 troubleshooting rendering is explicit: run `python3 scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting` or `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --check` for the full Settings metadata. The Phase 18 base `--check` path, Phase 19 `--include-history --check` path, Phase 20 `--include-history --include-review --check` path, Phase 21 `--include-history --include-review --include-boundary --check` path, Phase 22 `--include-history --include-review --include-boundary --include-handoff --check` path, Phase 23 `--include-history --include-review --include-boundary --include-handoff --include-risk --check` path, Phase 24 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --check` path, and Phase 25 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --check` path remain independent from the optional Phase 26 troubleshooting index.

### Phase 27 Release Readiness Glossary

```bash
pnpm verify:phase27-release-readiness-glossary-gate
```

The Phase 27 gate proves Settings renders a static release readiness glossary generated from checked-in release metadata, the Phase 16 safety-gate index, the Phase 19 history snapshot, the Phase 20 review checklist, the Phase 21 boundary matrix, the Phase 22 handoff packet, the Phase 23 risk register, the Phase 24 decision summary, the Phase 25 operator runbook, and the Phase 26 troubleshooting index. It remains static and read-only: it does not enable logs ingestion, local-guarded mutations, dangerous command execution, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, file export, archive creation, external-link behavior, or runtime capability.

Phase 27 glossary rendering is explicit: run `python3 scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary` or `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --check` for the full Settings metadata. The Phase 18 base `--check` path, Phase 19 `--include-history --check` path, Phase 20 `--include-history --include-review --check` path, Phase 21 `--include-history --include-review --include-boundary --check` path, Phase 22 `--include-history --include-review --include-boundary --include-handoff --check` path, Phase 23 `--include-history --include-review --include-boundary --include-handoff --include-risk --check` path, Phase 24 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --check` path, Phase 25 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --check` path, and Phase 26 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --check` path remain independent from the optional Phase 27 glossary.

### Phase 28 Release Evidence Catalog

```bash
pnpm verify:phase28-release-evidence-catalog-gate
```

The Phase 28 gate proves Settings renders a static release evidence catalog generated from checked-in release metadata, the Phase 16 safety-gate index, the Phase 19 history snapshot, the Phase 20 review checklist, the Phase 21 boundary matrix, the Phase 22 handoff packet, the Phase 23 risk register, the Phase 24 decision summary, the Phase 25 operator runbook, the Phase 26 troubleshooting index, and the Phase 27 glossary. It remains static and read-only: it does not enable logs ingestion, local-guarded mutations, dangerous command execution, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, file export, archive creation, external-link behavior, local file-open behavior, or runtime capability.

Phase 28 evidence catalog rendering is explicit: run `python3 scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog` or `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --check` for the full Settings metadata. The Phase 18 base `--check` path, Phase 19 `--include-history --check` path, Phase 20 `--include-history --include-review --check` path, Phase 21 `--include-history --include-review --include-boundary --check` path, Phase 22 `--include-history --include-review --include-boundary --include-handoff --check` path, Phase 23 `--include-history --include-review --include-boundary --include-handoff --include-risk --check` path, Phase 24 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --check` path, Phase 25 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --check` path, Phase 26 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --check` path, and Phase 27 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --check` path remain independent from the optional Phase 28 evidence catalog.

### Phase 29 Release Evidence Coverage Matrix

```bash
pnpm verify:phase29-release-evidence-coverage-matrix-gate
```

The Phase 29 gate proves Settings renders a static release evidence coverage matrix generated from checked-in release metadata, the Phase 16 safety-gate index, the Phase 21 boundary matrix, the Phase 27 glossary, and the Phase 28 evidence catalog. It remains static and read-only: it does not enable logs ingestion, local-guarded mutations, dangerous command execution, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, file export, archive creation, external-link behavior, local file-open behavior, or runtime capability.

Phase 29 coverage rendering is explicit: run `python3 scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix` or `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --check` for the full Settings metadata. The Phase 18 base `--check` path, Phase 19 `--include-history --check` path, Phase 20 `--include-history --include-review --check` path, Phase 21 `--include-history --include-review --include-boundary --check` path, Phase 22 `--include-history --include-review --include-boundary --include-handoff --check` path, Phase 23 `--include-history --include-review --include-boundary --include-handoff --include-risk --check` path, Phase 24 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --check` path, Phase 25 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --check` path, Phase 26 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --check` path, Phase 27 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --check` path, and Phase 28 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --check` path remain independent from the optional Phase 29 coverage matrix.

### Phase 30 Release Evidence Acceptance Checklist

```bash
pnpm verify:phase30-release-evidence-acceptance-checklist-gate
```

The Phase 30 gate proves Settings renders a static release evidence acceptance checklist generated from checked-in release metadata, the Phase 16 safety-gate index, the Phase 28 evidence catalog, and the Phase 29 coverage matrix. It remains static and read-only: it does not enable logs ingestion, local-guarded mutations, dangerous command execution, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, file export, archive creation, external-link behavior, local file-open behavior, review-state persistence, or runtime capability.

Phase 30 acceptance rendering is explicit: run `python3 scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist` or `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --check` for the full Settings metadata. The Phase 18 base `--check` path, Phase 19 `--include-history --check` path, Phase 20 `--include-history --include-review --check` path, Phase 21 `--include-history --include-review --include-boundary --check` path, Phase 22 `--include-history --include-review --include-boundary --include-handoff --check` path, Phase 23 `--include-history --include-review --include-boundary --include-handoff --include-risk --check` path, Phase 24 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --check` path, Phase 25 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --check` path, Phase 26 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --check` path, Phase 27 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --check` path, Phase 28 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --check` path, and Phase 29 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --check` path remain independent from the optional Phase 30 acceptance checklist.

### Phase 31 Release Evidence Review Sequence

```bash
pnpm verify:phase31-release-evidence-review-sequence-gate
```

The Phase 31 gate proves Settings renders a static release evidence review sequence generated from checked-in release metadata, the Phase 16 safety-gate index, and the Phase 30 acceptance checklist. It remains static and read-only: it does not enable logs ingestion, local-guarded mutations, dangerous command execution, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, file export, archive creation, external-link behavior, local file-open behavior, review-state persistence, or runtime capability.

Phase 31 review sequence rendering is explicit: run `python3 scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --include-evidence-review-sequence` or `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --include-evidence-review-sequence --check` for the full Settings metadata. The Phase 18 base `--check` path, Phase 19 `--include-history --check` path, Phase 20 `--include-history --include-review --check` path, Phase 21 `--include-history --include-review --include-boundary --check` path, Phase 22 `--include-history --include-review --include-boundary --include-handoff --check` path, Phase 23 `--include-history --include-review --include-boundary --include-handoff --include-risk --check` path, Phase 24 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --check` path, Phase 25 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --check` path, Phase 26 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --check` path, Phase 27 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --check` path, Phase 28 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --check` path, Phase 29 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --check` path, and Phase 30 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --check` path remain independent from the optional Phase 31 review sequence.

### Phase 32 Release Evidence Escalation Matrix

```bash
pnpm verify:phase32-release-evidence-escalation-matrix-gate
```

The Phase 32 gate proves Settings renders a static release evidence escalation matrix generated from checked-in release metadata, the Phase 16 safety-gate index, and the Phase 31 review sequence. It remains static and read-only: it does not enable logs ingestion, local-guarded mutations, dangerous command execution, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, file export, archive creation, external-link behavior, local file-open behavior, review-state persistence, or runtime capability.

Phase 32 escalation rendering is explicit: run `python3 scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --include-evidence-review-sequence --include-evidence-escalation-matrix` or `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --include-evidence-review-sequence --include-evidence-escalation-matrix --check` for the full Settings metadata. The Phase 18 base `--check` path, Phase 19 `--include-history --check` path, Phase 20 `--include-history --include-review --check` path, Phase 21 `--include-history --include-review --include-boundary --check` path, Phase 22 `--include-history --include-review --include-boundary --include-handoff --check` path, Phase 23 `--include-history --include-review --include-boundary --include-handoff --include-risk --check` path, Phase 24 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --check` path, Phase 25 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --check` path, Phase 26 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --check` path, Phase 27 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --check` path, Phase 28 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --check` path, Phase 29 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --check` path, Phase 30 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --check` path, and Phase 31 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --include-evidence-review-sequence --check` path remain independent from the optional Phase 32 escalation matrix.

### Phase 33 Release Evidence Drill Script

```bash
pnpm verify:phase33-release-evidence-drill-script-gate
```

The Phase 33 gate proves Settings renders a static release evidence drill script generated from checked-in release metadata, the Phase 16 safety-gate index, and the Phase 32 escalation matrix. It remains static and read-only: it does not enable logs ingestion, local-guarded mutations, dangerous command execution, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, file export, archive creation, external-link behavior, local file-open behavior, review-state persistence, drill-progress persistence, or runtime capability.

Phase 33 drill rendering is explicit: run `python3 scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --include-evidence-review-sequence --include-evidence-escalation-matrix --include-evidence-drill-script` or `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --include-evidence-review-sequence --include-evidence-escalation-matrix --include-evidence-drill-script --check` for the full Settings metadata. The Phase 18 base `--check` path, Phase 19 `--include-history --check` path, Phase 20 `--include-history --include-review --check` path, Phase 21 `--include-history --include-review --include-boundary --check` path, Phase 22 `--include-history --include-review --include-boundary --include-handoff --check` path, Phase 23 `--include-history --include-review --include-boundary --include-handoff --include-risk --check` path, Phase 24 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --check` path, Phase 25 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --check` path, Phase 26 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --check` path, Phase 27 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --check` path, Phase 28 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --check` path, Phase 29 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --check` path, Phase 30 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --check` path, Phase 31 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --include-evidence-review-sequence --check` path, and Phase 32 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --include-evidence-review-sequence --include-evidence-escalation-matrix --check` path remain independent from the optional Phase 33 drill script.

### Phase 37 Release Evidence Glossary Crosswalk

```bash
pnpm verify:phase37-release-evidence-glossary-crosswalk-gate
```

The Phase 37 gate proves Settings renders a static release evidence glossary crosswalk generated from checked-in release metadata, the Phase 27 glossary, and the Phase 28 evidence catalog. The crosswalk stores sanitized glossary term ids, evidence catalog item ids, safe interpretations, evidence surfaces, blocked misreads, crosswalk order numbers, and `pnpm verify:*` labels only. It does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export/archive behavior, external-link behavior, local file-open behavior, FAQ-state persistence, review-state persistence, drill-progress persistence, dependency-state persistence, failure-state persistence, or runtime capability.

### Phase 36 Release Evidence Gate Reviewer FAQ

```bash
pnpm verify:phase36-release-evidence-gate-reviewer-faq-gate
```

The Phase 36 gate proves Settings renders a static release evidence gate reviewer FAQ generated from the checked-in Phase 35 triage guide. The FAQ stores sanitized reviewer questions, bounded answers, safe evidence cues, blocked actions, triage row ids, and `pnpm verify:*` labels only. It does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export/archive behavior, external-link behavior, local file-open behavior, FAQ-state persistence, review-state persistence, drill-progress persistence, dependency-state persistence, failure-state persistence, or runtime capability.

### Phase 35 Release Evidence Gate Failure Triage

```bash
pnpm verify:phase35-release-evidence-gate-failure-triage-gate
```

The Phase 35 gate proves Settings renders a static release evidence gate failure triage guide generated from checked-in release metadata, the Phase 16 safety-gate index, and the Phase 34 dependency map. It remains static and read-only: it does not enable logs ingestion, local-guarded mutations, dangerous command execution, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, file export, archive creation, external-link behavior, local file-open behavior, review-state persistence, drill-progress persistence, dependency-state persistence, failure-state persistence, or runtime capability.

Phase 35 triage rendering is explicit: run `python3 scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --include-evidence-review-sequence --include-evidence-escalation-matrix --include-evidence-drill-script --include-evidence-gate-dependency-map --include-evidence-gate-failure-triage` or `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --include-evidence-review-sequence --include-evidence-escalation-matrix --include-evidence-drill-script --include-evidence-gate-dependency-map --include-evidence-gate-failure-triage --check` for the full Settings metadata. The Phase 18 base `--check` path, Phase 19 `--include-history --check` path, Phase 20 `--include-history --include-review --check` path, Phase 21 `--include-history --include-review --include-boundary --check` path, Phase 22 `--include-history --include-review --include-boundary --include-handoff --check` path, Phase 23 `--include-history --include-review --include-boundary --include-handoff --include-risk --check` path, Phase 24 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --check` path, Phase 25 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --check` path, Phase 26 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --check` path, Phase 27 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --check` path, Phase 28 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --check` path, Phase 29 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --check` path, Phase 30 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --check` path, Phase 31 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --include-evidence-review-sequence --check`, Phase 32 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --include-evidence-review-sequence --include-evidence-escalation-matrix --check`, Phase 33 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --include-evidence-review-sequence --include-evidence-escalation-matrix --include-evidence-drill-script --check`, and Phase 34 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --include-evidence-review-sequence --include-evidence-escalation-matrix --include-evidence-drill-script --include-evidence-gate-dependency-map --check` paths remain independent from the optional Phase 35 failure triage guide.

### Phase 34 Release Evidence Gate Dependency Map

```bash
pnpm verify:phase34-release-evidence-gate-dependency-map-gate
```

The Phase 34 gate proves Settings renders a static release evidence gate dependency map generated from checked-in release metadata, the Phase 16 safety-gate index, and the Phase 33 drill script. It remains static and read-only: it does not enable logs ingestion, local-guarded mutations, dangerous command execution, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, file export, archive creation, external-link behavior, local file-open behavior, review-state persistence, drill-progress persistence, dependency-state persistence, or runtime capability.

Phase 34 dependency rendering is explicit: run `python3 scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --include-evidence-review-sequence --include-evidence-escalation-matrix --include-evidence-drill-script --include-evidence-gate-dependency-map` or `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --include-evidence-review-sequence --include-evidence-escalation-matrix --include-evidence-drill-script --include-evidence-gate-dependency-map --check` for the full Settings metadata. The Phase 18 base `--check` path, Phase 19 `--include-history --check` path, Phase 20 `--include-history --include-review --check` path, Phase 21 `--include-history --include-review --include-boundary --check` path, Phase 22 `--include-history --include-review --include-boundary --include-handoff --check` path, Phase 23 `--include-history --include-review --include-boundary --include-handoff --include-risk --check` path, Phase 24 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --check` path, Phase 25 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --check` path, Phase 26 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --check` path, Phase 27 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --check` path, Phase 28 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --check` path, Phase 29 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --check` path, Phase 30 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --check` path, Phase 31 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --include-evidence-review-sequence --check`, Phase 32 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --include-evidence-review-sequence --include-evidence-escalation-matrix --check`, and Phase 33 `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --include-evidence-review-sequence --include-evidence-escalation-matrix --include-evidence-drill-script --check` paths remain independent from the optional Phase 34 dependency map.

### Frontend Fixture Verification

```bash
pnpm --filter @clawperch/desktop test -- --run controlPlane FeatureErrorBoundary RuntimeSnapshotPanel AgentFleetView CommandDock
pnpm --filter @clawperch/desktop test:e2e
python3 scripts/verify_sensitive_markers.py
pnpm verify:v5-local
```

The Playwright fixture journeys launch the React app in fixture mode, verify base Agent rendering, exercise 20-Agent and 50-Agent density previews, filter offline Agents, preview safe and guarded commands, persist the refresh interval through the browser fixture fallback, and write DOM/screenshots under `apps/desktop/e2e/.artifacts/` for marker scanning and screenshot review. `pnpm verify:v5-local` runs the Task 9 local gate, including E2E, screenshot artifact validation, sensitive-marker scanning, root tests, typecheck, build, and whitespace checks.

### Release Candidate Verification

```bash
pnpm audit:deps
pnpm verify:v5-release
```

`pnpm verify:v5-release` keeps the Task 9 local gate and adds frozen install, production dependency audit, adapter pytest, Cargo test and Clippy, Tauri debug app packaging, packaged app launch smoke, bundled-app sensitive-marker scan, release documentation checks, app metadata checks, and `git diff --check`.
