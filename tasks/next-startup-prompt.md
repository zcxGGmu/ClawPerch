# ClawPerch Next Startup Prompt

Last updated: 2026-07-30.

## Current Status

- Phase 0 through Phase 33 are complete.
- Phase 33 Release Evidence Drill Script is complete. Planning/Red checkpoint: `eff523e docs: 规划 Phase 33 发布证据演练脚本`; implementation checkpoint: `cfa990b feat: 添加 Phase 33 发布证据演练脚本`; status handoff: this docs refresh commit, confirm with `git log -1 --oneline`.
  - Red evidence: frontend tests failed because generated drill script fields / `发布证据演练脚本` UI were missing; pytest failed because `scripts/verify_phase33_release_evidence_drill_script.py` did not exist.
  - Green evidence: Phase 33 focused frontend tests, Phase 33 pytest, generator `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --include-evidence-review-sequence --include-evidence-escalation-matrix --include-evidence-drill-script --check`, `pnpm verify:phase33-release-evidence-drill-script-gate`, Phase 32/31/30/29/28/27/26/25/24/23/22/21/20/19/18/17/16/15/14 upstream gates through Phase 33, explicit Phase 13/12/11/10/9/8 gates, desktop typecheck, Python compile, `pnpm verify:sensitive`, and `git diff --check` passed. Run Phase 33 pytest and package gate serially because the verifier temporarily renames the drill script JSON while proving Phase 32 independence.
  - Scope: sanitized checked-in release evidence drill script metadata, generated static Settings metadata, and inert `发布证据演练脚本` rendering only.
- Phase 32 Release Evidence Escalation Matrix is complete. Planning/Red checkpoint: `33bdeb5 docs: 规划 Phase 32 发布证据升级矩阵`; implementation checkpoint: `37d9497 feat: 添加 Phase 32 发布证据升级矩阵`; status handoff: `edb1354 docs: 记录 Phase 32 发布证据升级矩阵状态`.
- Phase 31 Release Evidence Review Sequence is complete. Planning/Red checkpoint: `ba9ce32 docs: 规划 Phase 31 发布证据评审顺序`; implementation checkpoint: `e112742 feat: 添加 Phase 31 发布证据评审顺序`; status handoff: `035996c docs: 记录 Phase 31 发布证据评审顺序状态`.
- Phase 30 Release Evidence Acceptance Checklist is complete. Planning/Red checkpoint: `5553632 docs: 规划 Phase 30 发布证据验收清单`; implementation checkpoint: `3222e03 feat: 添加 Phase 30 发布证据验收清单`; status handoff: `438020d docs: 记录 Phase 30 发布证据验收清单状态`.
- Phase 8-33 boundaries remain unchanged: fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, no logs ingestion, no local-guarded mutations, no dangerous commands, no broad scanner access, no new retention behavior, no raw command output retention, no CI artifact upload, no export/archive behavior, no external-link behavior, no local file-open behavior, no review-state persistence, no drill-progress persistence, and no raw provider payload persistence.
- Not completed: logs ingestion beyond checked-in fixture summaries, local-guarded mutations, dangerous command execution, broad scanner access, new retention behavior beyond Phase 11, raw command output retention, CI artifact upload, export/archive behavior, external-link behavior, local file-open behavior, review-state persistence, drill-progress persistence, and raw provider payload persistence.
- Working habit remains mandatory: after every future stage-level checkpoint, update status docs, refresh this prompt, record completed/unfinished scope and verification evidence, commit the handoff docs in Chinese, and return a directly copyable next-startup prompt.

## Prompt To Use Next Time

```text
继续 ClawPerch V5 Desktop MVP 开发。请先阅读并遵循 AGENTS.md 指令，然后复习：

- `tasks/lessons.md`
- `tasks/todo.md`
- `tasks/clawperch-v5-development-checklist.md`
- `tasks/next-startup-prompt.md`
- Phase 8-33 specs/plans under `docs/superpowers/specs/` and `docs/superpowers/plans/`
- `docs/architecture/adr-0001` through `docs/architecture/adr-0030`

当前状态：Phase 0 through Phase 33 均已完成。最新 Phase 33 checkpoints：
- Planning/Red: `eff523e docs: 规划 Phase 33 发布证据演练脚本`
- Implementation: `cfa990b feat: 添加 Phase 33 发布证据演练脚本`
- Status handoff: 本次 docs refresh commit；请用 `git log -1 --oneline` 确认最新状态提交。
- Red evidence: frontend tests failed because generated drill script fields / `发布证据演练脚本` UI were missing; pytest failed because `scripts/verify_phase33_release_evidence_drill_script.py` did not exist.
- Green evidence: Phase 33 focused frontend tests, Phase 33 pytest, generator `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --include-evidence-review-sequence --include-evidence-escalation-matrix --include-evidence-drill-script --check`, `pnpm verify:phase33-release-evidence-drill-script-gate`, Phase 32/31/30/29/28/27/26/25/24/23/22/21/20/19/18/17/16/15/14 upstream gates through Phase 33, explicit Phase 13/12/11/10/9/8 gates, desktop typecheck, Python compile, `pnpm verify:sensitive`, and `git diff --check` passed. Run Phase 33 pytest and package gate serially because the verifier temporarily renames the drill script JSON while proving Phase 32 independence.
- Scope: sanitized checked-in release evidence drill script metadata, generated static Settings metadata, and inert `发布证据演练脚本` rendering only.

最新 Phase 32 checkpoints：
- Planning/Red: `33bdeb5 docs: 规划 Phase 32 发布证据升级矩阵`
- Implementation: `37d9497 feat: 添加 Phase 32 发布证据升级矩阵`
- Status handoff: `edb1354 docs: 记录 Phase 32 发布证据升级矩阵状态`
- Scope: sanitized checked-in release evidence escalation matrix metadata, generated static Settings metadata, and inert `发布证据升级矩阵` rendering only.

最新 Phase 31 checkpoints：
- Planning/Red: `ba9ce32 docs: 规划 Phase 31 发布证据评审顺序`
- Implementation: `e112742 feat: 添加 Phase 31 发布证据评审顺序`
- Status handoff: `035996c docs: 记录 Phase 31 发布证据评审顺序状态`
- Scope: sanitized checked-in release evidence review sequence metadata, generated static Settings metadata, and inert `发布证据评审顺序` rendering only.

最新 Phase 30 checkpoints：
- Planning/Red: `5553632 docs: 规划 Phase 30 发布证据验收清单`
- Implementation: `3222e03 feat: 添加 Phase 30 发布证据验收清单`
- Status handoff: `438020d docs: 记录 Phase 30 发布证据验收清单状态`
- Scope: sanitized checked-in release evidence acceptance checklist metadata, generated static Settings metadata, and inert `发布证据验收清单` rendering only.

Phase 8-33 boundaries remain unchanged: fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, no logs ingestion, no local-guarded mutations, no dangerous commands, no broad scanner access, no new retention behavior, no raw command output retention, no CI artifact upload, no export/archive behavior, no external-link behavior, no local file-open behavior, no review-state persistence, no drill-progress persistence, and no raw provider payload persistence.

请先确认 `git status --short --branch`, `git branch --show-current`, and `git log -1 --oneline`. 下一步请选择新的低风险 post-MVP slice：先写 ADR/spec/implementation plan 和 Red tests，再实现；不要从 Phase 33 直接扩展 runtime/source/command/scanner/retention/export/archive/external-link/local-file-open/review-state/drill-progress 能力。

可用 gates：Phase 33 drill script `pnpm verify:phase33-release-evidence-drill-script-gate`; Phase 32 escalation matrix `pnpm verify:phase32-release-evidence-escalation-matrix-gate`; Phase 31 review sequence `pnpm verify:phase31-release-evidence-review-sequence-gate`; Phase 30 acceptance checklist `pnpm verify:phase30-release-evidence-acceptance-checklist-gate`; Phase 29 coverage matrix `pnpm verify:phase29-release-evidence-coverage-matrix-gate`; Phase 28 evidence catalog `pnpm verify:phase28-release-evidence-catalog-gate`; Phase 27 glossary `pnpm verify:phase27-release-readiness-glossary-gate`; Phase 26 troubleshooting index `pnpm verify:phase26-release-troubleshooting-index-gate`; Phase 25 operator runbook `pnpm verify:phase25-release-operator-runbook-gate`; Phase 24 decision summary `pnpm verify:phase24-release-decision-summary-gate`; Phase 23 risk register `pnpm verify:phase23-release-risk-register-gate`; Phase 22 handoff packet `pnpm verify:phase22-release-handoff-packet-gate`; Phase 21 boundary matrix `pnpm verify:phase21-release-boundary-matrix-gate`; Phase 20 review checklist `pnpm verify:phase20-release-readiness-review-gate`; Phase 19 history `pnpm verify:phase19-release-readiness-history-gate`; Phase 18 sync `pnpm verify:phase18-release-readiness-sync-gate`; Phase 17 release readiness `pnpm verify:phase17-release-readiness-gate`; Phase 16 safety index `pnpm verify:phase16-safety-index-gate`; Phase 15 handoff `pnpm verify:phase15-safety-handoff-gate`; Phase 14 chain `pnpm verify:phase14-safety-chain-gate`; Phase 13 CI safety `pnpm verify:phase13-ci-safety-refresh-gate`; Phase 12 manifest `pnpm verify:phase12-safety-manifest-gate`; Phase 11 age retention `pnpm verify:phase11-age-retention-gate`; Phase 10 CI `pnpm verify:phase10-ci-gate`; Phase 9 diagnostics `pnpm verify:phase9-diagnostics-gate`; Phase 8 real-source `pnpm verify:phase8-release-gate`.

每个阶段性 checkpoint 完成后，自动更新开发状态文档、记录完成/未完成项、运行验证、提交中文 commit，并给出下一次启动可直接使用的续跑提示词。
```
