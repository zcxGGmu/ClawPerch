# ClawPerch Next Startup Prompt

Last updated: 2026-07-28.

## Current Status

- Phase 0 through Phase 24 are complete.
- Latest Phase 24 checkpoints:
  - Planning/Red: `9a1a661 docs: 规划 Phase 24 发布决策摘要`.
  - Implementation: `d3ca45f feat: 添加 Phase 24 发布决策摘要`.
  - Red evidence: frontend tests failed because generated decision fields / `发布决策摘要` UI were missing; pytest failed because `scripts/verify_phase24_release_decision_summary.py` did not exist.
  - Green evidence: Phase 24 focused frontend tests, Phase 24 pytest, generator `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --check`, `pnpm verify:phase24-release-decision-summary-gate`, Phase 23/22/21/20/19/18/17/16/15/14 upstream gates through Phase 24, explicit Phase 13/12/11/10/9/8 gates, desktop typecheck, Python compile, `pnpm verify:sensitive`, and `git diff --check` passed.
- Latest Phase 23 checkpoints:
  - Planning/Red: `496cab8 docs: 规划 Phase 23 发布风险登记`.
  - Implementation: `579cfcb feat: 添加 Phase 23 发布风险登记`.
  - Red evidence: frontend tests failed because generated risk fields / `发布风险登记` UI were missing; pytest failed because `scripts/verify_phase23_release_risk_register.py` did not exist.
  - Green evidence: Phase 23 focused frontend tests, Phase 23 pytest, generator `--include-history --include-review --include-boundary --include-handoff --include-risk --check`, `pnpm verify:phase23-release-risk-register-gate`, Phase 22/21/20/19/18/17/16/15/14 upstream gates through Phase 23, explicit Phase 13/12/11/10/9/8 gates, desktop typecheck, Python compile, `pnpm verify:sensitive`, and `git diff --check` passed.
- Phase 24 scope: sanitized checked-in release decision metadata, generated static Settings metadata, and inert `发布决策摘要` rendering only.
- Phase 8-24 boundaries remain unchanged: fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, no logs ingestion, no local-guarded mutations, no dangerous commands, no broad scanner access, no new retention behavior, no raw command output retention, no CI artifact upload, no export/archive behavior, and no raw provider payload persistence.
- Not completed: logs ingestion beyond checked-in fixture summaries, local-guarded mutations, dangerous command execution, broad scanner access, new retention behavior beyond Phase 11, raw command output retention, CI artifact upload, export/archive behavior, and raw provider payload persistence.
- Working habit remains mandatory: after every future stage-level checkpoint, update status docs, refresh this prompt, record completed/unfinished scope and verification evidence, commit the handoff docs in Chinese, and return a directly copyable next-startup prompt.

## Prompt To Use Next Time

```text
继续 ClawPerch V5 Desktop MVP 开发。请先阅读并遵循 AGENTS.md 指令，然后复习：

- `tasks/lessons.md`
- `tasks/todo.md`
- `tasks/clawperch-v5-development-checklist.md`
- `tasks/next-startup-prompt.md`
- Phase 8-24 specs/plans under `docs/superpowers/specs/` and `docs/superpowers/plans/`
- `docs/architecture/adr-0001` through `docs/architecture/adr-0021`

当前状态：Phase 0 through Phase 24 均已完成。最新 Phase 24 checkpoints：
- Planning/Red: `9a1a661 docs: 规划 Phase 24 发布决策摘要`
- Implementation: `d3ca45f feat: 添加 Phase 24 发布决策摘要`
- Red evidence: frontend tests failed because generated decision fields / `发布决策摘要` UI were missing; pytest failed because `scripts/verify_phase24_release_decision_summary.py` did not exist.
- Green evidence: Phase 24 focused frontend tests, Phase 24 pytest, generator `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --check`, `pnpm verify:phase24-release-decision-summary-gate`, Phase 23/22/21/20/19/18/17/16/15/14 upstream gates through Phase 24, explicit Phase 13/12/11/10/9/8 gates, desktop typecheck, Python compile, `pnpm verify:sensitive`, and `git diff --check` passed.
- Scope: sanitized checked-in release decision metadata, generated static Settings metadata, and inert `发布决策摘要` rendering only.

Latest Phase 23 checkpoints：
- Planning/Red: `496cab8 docs: 规划 Phase 23 发布风险登记`
- Implementation: `579cfcb feat: 添加 Phase 23 发布风险登记`
- Red evidence: frontend tests failed because generated risk fields / `发布风险登记` UI were missing; pytest failed because `scripts/verify_phase23_release_risk_register.py` did not exist.
- Green evidence: Phase 23 focused frontend tests, Phase 23 pytest, generator `--include-history --include-review --include-boundary --include-handoff --include-risk --check`, `pnpm verify:phase23-release-risk-register-gate`, Phase 22/21/20/19/18/17/16/15/14 upstream gates through Phase 23, explicit Phase 13/12/11/10/9/8 gates, desktop typecheck, Python compile, `pnpm verify:sensitive`, and `git diff --check` passed.

Phase 8-24 boundaries remain unchanged: fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, no logs ingestion, no local-guarded mutations, no dangerous commands, no broad scanner access, no new retention behavior, no raw command output retention, no CI artifact upload, no export/archive behavior, and no raw provider payload persistence.

请先确认 `git status --short --branch`, `git branch --show-current`, and `git log -1 --oneline`. 下一步请选择新的低风险 post-MVP slice：先写 ADR/spec/implementation plan 和 Red tests，再实现；不要从 Phase 24 直接扩展 runtime/source/command/retention/export 能力。

可用 gates：Phase 24 decision summary `pnpm verify:phase24-release-decision-summary-gate` / `python3 scripts/verify_phase24_release_decision_summary.py`; Phase 23 risk register `pnpm verify:phase23-release-risk-register-gate` / `python3 scripts/verify_phase23_release_risk_register.py`; Phase 22 handoff packet `pnpm verify:phase22-release-handoff-packet-gate` / `python3 scripts/verify_phase22_release_handoff_packet.py`; Phase 21 boundary matrix `pnpm verify:phase21-release-boundary-matrix-gate` / `python3 scripts/verify_phase21_release_readiness_boundary_matrix.py`; Phase 20 review checklist `pnpm verify:phase20-release-readiness-review-gate` / `python3 scripts/verify_phase20_release_readiness_review_checklist.py`; Phase 19 history `pnpm verify:phase19-release-readiness-history-gate`; Phase 18 sync `pnpm verify:phase18-release-readiness-sync-gate`; Phase 17 release readiness `pnpm verify:phase17-release-readiness-gate`; Phase 16 safety index `pnpm verify:phase16-safety-index-gate`; Phase 15 handoff `pnpm verify:phase15-safety-handoff-gate`; Phase 14 chain `pnpm verify:phase14-safety-chain-gate`; Phase 13 CI safety `pnpm verify:phase13-ci-safety-refresh-gate`; Phase 12 manifest `pnpm verify:phase12-safety-manifest-gate`; Phase 11 age retention `pnpm verify:phase11-age-retention-gate`; Phase 10 CI `pnpm verify:phase10-ci-gate`; Phase 9 diagnostics `pnpm verify:phase9-diagnostics-gate`; Phase 8 real-source `pnpm verify:phase8-release-gate`.

每个阶段性 checkpoint 完成后，自动更新开发状态文档、记录完成/未完成项、运行验证、提交中文 commit，并给出下一次启动可直接使用的续跑提示词。
```
