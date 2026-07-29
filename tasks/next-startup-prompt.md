# ClawPerch Next Startup Prompt

Last updated: 2026-07-29.

## Current Status

- Phase 0 through Phase 27 are complete.
- Phase 28 Release Evidence Catalog planning/Red is complete; implementation has not started.
- Latest Phase 28 checkpoints:
  - Planning/Red: pending commit; confirm with `git log -1 --oneline` after the planning checkpoint is committed.
  - Red evidence: frontend tests failed because generated evidence catalog fields / `发布证据目录` UI were missing; pytest failed because `scripts/verify_phase28_release_evidence_catalog.py` did not exist.
  - Scope: sanitized checked-in release evidence catalog metadata, generated static Settings metadata, and inert future `发布证据目录` rendering only.
- Latest Phase 27 checkpoints:
  - Planning/Red: `c3037f6 docs: 规划 Phase 27 发布术语表`.
  - Implementation: `671b5d1 feat: 添加 Phase 27 发布术语表`.
  - Status handoff: `e5ff128 docs: 记录 Phase 27 发布术语表状态` confirmed at Phase 28 startup.
  - Green evidence: Phase 27 focused frontend tests, Phase 27 pytest, generator `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --check`, upstream generator `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --check`, `pnpm verify:phase27-release-readiness-glossary-gate`, Phase 26/25/24/23/22/21/20/19/18/17/16/15/14 upstream gates through Phase 27, explicit Phase 13/12/11/10/9/8 gates, desktop typecheck, Python compile, `pnpm verify:sensitive`, and `git diff --check` passed.
  - Scope: sanitized checked-in release glossary metadata, generated static Settings metadata, and inert `发布术语表` rendering only.
- Phase 8-28 boundaries remain unchanged: fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, no logs ingestion, no local-guarded mutations, no dangerous commands, no broad scanner access, no new retention behavior, no raw command output retention, no CI artifact upload, no export/archive behavior, no external-link behavior, no local file-open behavior, and no raw provider payload persistence.
- Not completed: Phase 28 implementation, logs ingestion beyond checked-in fixture summaries, local-guarded mutations, dangerous command execution, broad scanner access, new retention behavior beyond Phase 11, raw command output retention, CI artifact upload, export/archive behavior, external-link behavior, local file-open behavior, and raw provider payload persistence.
- Working habit remains mandatory: after every future stage-level checkpoint, update status docs, refresh this prompt, record completed/unfinished scope and verification evidence, commit the handoff docs in Chinese, and return a directly copyable next-startup prompt.

## Prompt To Use Next Time

```text
继续 ClawPerch V5 Desktop MVP 开发。请先阅读并遵循 AGENTS.md 指令，然后复习：

- `tasks/lessons.md`
- `tasks/todo.md`
- `tasks/clawperch-v5-development-checklist.md`
- `tasks/next-startup-prompt.md`
- Phase 8-28 specs/plans under `docs/superpowers/specs/` and `docs/superpowers/plans/`
- `docs/architecture/adr-0001` through `docs/architecture/adr-0025`

当前状态：Phase 0 through Phase 27 均已完成；Phase 28 Release Evidence Catalog planning/Red 已完成，implementation 尚未开始。最新 Phase 28 checkpoints：
- Planning/Red: 请用 `git log -1 --oneline` 确认最新规划提交。
- Red evidence: frontend tests failed because generated evidence catalog fields / `发布证据目录` UI were missing; pytest failed because `scripts/verify_phase28_release_evidence_catalog.py` did not exist.
- Scope: sanitized checked-in release evidence catalog metadata, generated static Settings metadata, and inert future `发布证据目录` rendering only.

最新 Phase 27 checkpoints：
- Planning/Red: `c3037f6 docs: 规划 Phase 27 发布术语表`
- Implementation: `671b5d1 feat: 添加 Phase 27 发布术语表`
- Status handoff: `e5ff128 docs: 记录 Phase 27 发布术语表状态`
- Green evidence: Phase 27 focused frontend tests, Phase 27 pytest, generator `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --check`, upstream generator `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --check`, `pnpm verify:phase27-release-readiness-glossary-gate`, Phase 26/25/24/23/22/21/20/19/18/17/16/15/14 upstream gates through Phase 27, explicit Phase 13/12/11/10/9/8 gates, desktop typecheck, Python compile, `pnpm verify:sensitive`, and `git diff --check` passed.
- Scope: sanitized checked-in release glossary metadata, generated static Settings metadata, and inert `发布术语表` rendering only.

Phase 8-28 boundaries remain unchanged: fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, no logs ingestion, no local-guarded mutations, no dangerous commands, no broad scanner access, no new retention behavior, no raw command output retention, no CI artifact upload, no export/archive behavior, no external-link behavior, no local file-open behavior, and no raw provider payload persistence.

请先确认 `git status --short --branch`, `git branch --show-current`, and `git log -1 --oneline`. 下一步继续 Phase 28 implementation：实现 `docs/release/clawperch-v5-release-evidence-catalog.json`、扩展 `scripts/generate_phase18_release_readiness_metadata.py --include-evidence-catalog`、生成 `releaseReadiness.ts`、在 Settings 渲染只读 `发布证据目录`、添加 `scripts/verify_phase28_release_evidence_catalog.py` 和 `pnpm verify:phase28-release-evidence-catalog-gate`，然后运行完整验证。不要扩展 runtime/source/command/retention/export/archive/external-link/local-file-open 能力。

可用 gates：Phase 28 evidence catalog `pnpm verify:phase28-release-evidence-catalog-gate` / `python3 scripts/verify_phase28_release_evidence_catalog.py` once implemented; Phase 27 glossary `pnpm verify:phase27-release-readiness-glossary-gate` / `python3 scripts/verify_phase27_release_readiness_glossary.py`; Phase 26 troubleshooting index `pnpm verify:phase26-release-troubleshooting-index-gate` / `python3 scripts/verify_phase26_release_troubleshooting_index.py`; Phase 25 operator runbook `pnpm verify:phase25-release-operator-runbook-gate` / `python3 scripts/verify_phase25_release_operator_runbook.py`; Phase 24 decision summary `pnpm verify:phase24-release-decision-summary-gate` / `python3 scripts/verify_phase24_release_decision_summary.py`; Phase 23 risk register `pnpm verify:phase23-release-risk-register-gate` / `python3 scripts/verify_phase23_release_risk_register.py`; Phase 22 handoff packet `pnpm verify:phase22-release-handoff-packet-gate` / `python3 scripts/verify_phase22_release_handoff_packet.py`; Phase 21 boundary matrix `pnpm verify:phase21-release-boundary-matrix-gate` / `python3 scripts/verify_phase21_release_readiness_boundary_matrix.py`; Phase 20 review checklist `pnpm verify:phase20-release-readiness-review-gate` / `python3 scripts/verify_phase20_release_readiness_review_checklist.py`; Phase 19 history `pnpm verify:phase19-release-readiness-history-gate`; Phase 18 sync `pnpm verify:phase18-release-readiness-sync-gate`; Phase 17 release readiness `pnpm verify:phase17-release-readiness-gate`; Phase 16 safety index `pnpm verify:phase16-safety-index-gate`; Phase 15 handoff `pnpm verify:phase15-safety-handoff-gate`; Phase 14 chain `pnpm verify:phase14-safety-chain-gate`; Phase 13 CI safety `pnpm verify:phase13-ci-safety-refresh-gate`; Phase 12 manifest `pnpm verify:phase12-safety-manifest-gate`; Phase 11 age retention `pnpm verify:phase11-age-retention-gate`; Phase 10 CI `pnpm verify:phase10-ci-gate`; Phase 9 diagnostics `pnpm verify:phase9-diagnostics-gate`; Phase 8 real-source `pnpm verify:phase8-release-gate`.

每个阶段性 checkpoint 完成后，自动更新开发状态文档、记录完成/未完成项、运行验证、提交中文 commit，并给出下一次启动可直接使用的续跑提示词。
```
