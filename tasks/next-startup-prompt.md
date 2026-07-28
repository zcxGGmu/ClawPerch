# ClawPerch Next Startup Prompt

Last updated: 2026-07-28.

## Current Status

- Phase 0 through Phase 26 are complete.
- Latest Phase 26 checkpoints:
  - Planning/Red: `93e60d4 docs: 规划 Phase 26 发布排障索引`.
  - Implementation: `3ba90c4 feat: 添加 Phase 26 发布排障索引`.
  - Status handoff: this docs refresh commit; confirm with `git log -1 --oneline`.
  - Red evidence: frontend tests failed because generated troubleshooting fields / `发布排障索引` UI were missing; pytest failed because `scripts/verify_phase26_release_troubleshooting_index.py` did not exist.
  - Green evidence: Phase 26 focused frontend tests, Phase 26 pytest, generator `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --check`, upstream generator `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --check`, `pnpm verify:phase26-release-troubleshooting-index-gate`, Phase 25/24/23/22/21/20/19/18/17/16/15/14 upstream gates through Phase 26, explicit Phase 13/12/11/10/9/8 gates, desktop typecheck, Python compile, `pnpm verify:sensitive`, and `git diff --check` passed.
  - Scope: sanitized checked-in release troubleshooting metadata, generated static Settings metadata, and inert `发布排障索引` rendering only.
- Latest Phase 25 checkpoints:
  - Planning/Red: `fa025dc docs: 规划 Phase 25 发布操作手册`.
  - Implementation: `2e3a4d7 feat: 添加 Phase 25 发布操作手册`.
  - Green evidence: Phase 25 focused frontend tests, Phase 25 pytest, generator `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --check`, `pnpm verify:phase25-release-operator-runbook-gate`, Phase 24/23/22/21/20/19/18/17/16/15/14 upstream gates through Phase 25, explicit Phase 13/12/11/10/9/8 gates, desktop typecheck, Python compile, `pnpm verify:sensitive`, and `git diff --check` passed.
- Phase 8-26 boundaries remain unchanged: fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, no logs ingestion, no local-guarded mutations, no dangerous commands, no broad scanner access, no new retention behavior, no raw command output retention, no CI artifact upload, no export/archive behavior, and no raw provider payload persistence.
- Not completed: logs ingestion beyond checked-in fixture summaries, local-guarded mutations, dangerous command execution, broad scanner access, new retention behavior beyond Phase 11, raw command output retention, CI artifact upload, export/archive behavior, and raw provider payload persistence.
- Working habit remains mandatory: after every future stage-level checkpoint, update status docs, refresh this prompt, record completed/unfinished scope and verification evidence, commit the handoff docs in Chinese, and return a directly copyable next-startup prompt.

## Prompt To Use Next Time

```text
继续 ClawPerch V5 Desktop MVP 开发。请先阅读并遵循 AGENTS.md 指令，然后复习：

- `tasks/lessons.md`
- `tasks/todo.md`
- `tasks/clawperch-v5-development-checklist.md`
- `tasks/next-startup-prompt.md`
- Phase 8-26 specs/plans under `docs/superpowers/specs/` and `docs/superpowers/plans/`
- `docs/architecture/adr-0001` through `docs/architecture/adr-0023`

当前状态：Phase 0 through Phase 26 均已完成。最新 Phase 26 checkpoints：
- Planning/Red: `93e60d4 docs: 规划 Phase 26 发布排障索引`
- Implementation: `3ba90c4 feat: 添加 Phase 26 发布排障索引`
- Status handoff: 请用 `git log -1 --oneline` 确认最新状态提交。
- Red evidence: frontend tests failed because generated troubleshooting fields / `发布排障索引` UI were missing; pytest failed because `scripts/verify_phase26_release_troubleshooting_index.py` did not exist.
- Green evidence: Phase 26 focused frontend tests, Phase 26 pytest, generator `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --check`, upstream generator `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --check`, `pnpm verify:phase26-release-troubleshooting-index-gate`, Phase 25/24/23/22/21/20/19/18/17/16/15/14 upstream gates through Phase 26, explicit Phase 13/12/11/10/9/8 gates, desktop typecheck, Python compile, `pnpm verify:sensitive`, and `git diff --check` passed.
- Scope: sanitized checked-in release troubleshooting metadata, generated static Settings metadata, and inert `发布排障索引` rendering only.

Latest Phase 25 checkpoints：
- Planning/Red: `fa025dc docs: 规划 Phase 25 发布操作手册`
- Implementation: `2e3a4d7 feat: 添加 Phase 25 发布操作手册`
- Green evidence: Phase 25 focused frontend tests, Phase 25 pytest, generator `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --check`, `pnpm verify:phase25-release-operator-runbook-gate`, Phase 24/23/22/21/20/19/18/17/16/15/14 upstream gates through Phase 25, explicit Phase 13/12/11/10/9/8 gates, desktop typecheck, Python compile, `pnpm verify:sensitive`, and `git diff --check` passed.

Phase 8-26 boundaries remain unchanged: fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, no logs ingestion, no local-guarded mutations, no dangerous commands, no broad scanner access, no new retention behavior, no raw command output retention, no CI artifact upload, no export/archive behavior, and no raw provider payload persistence.

请先确认 `git status --short --branch`, `git branch --show-current`, and `git log -1 --oneline`. 下一步请选择新的低风险 post-MVP slice：先写 ADR/spec/implementation plan 和 Red tests，再实现；不要从 Phase 26 直接扩展 runtime/source/command/retention/export/archive 能力。

可用 gates：Phase 26 troubleshooting index `pnpm verify:phase26-release-troubleshooting-index-gate` / `python3 scripts/verify_phase26_release_troubleshooting_index.py`; Phase 25 operator runbook `pnpm verify:phase25-release-operator-runbook-gate` / `python3 scripts/verify_phase25_release_operator_runbook.py`; Phase 24 decision summary `pnpm verify:phase24-release-decision-summary-gate` / `python3 scripts/verify_phase24_release_decision_summary.py`; Phase 23 risk register `pnpm verify:phase23-release-risk-register-gate` / `python3 scripts/verify_phase23_release_risk_register.py`; Phase 22 handoff packet `pnpm verify:phase22-release-handoff-packet-gate` / `python3 scripts/verify_phase22_release_handoff_packet.py`; Phase 21 boundary matrix `pnpm verify:phase21-release-boundary-matrix-gate` / `python3 scripts/verify_phase21_release_readiness_boundary_matrix.py`; Phase 20 review checklist `pnpm verify:phase20-release-readiness-review-gate` / `python3 scripts/verify_phase20_release_readiness_review_checklist.py`; Phase 19 history `pnpm verify:phase19-release-readiness-history-gate`; Phase 18 sync `pnpm verify:phase18-release-readiness-sync-gate`; Phase 17 release readiness `pnpm verify:phase17-release-readiness-gate`; Phase 16 safety index `pnpm verify:phase16-safety-index-gate`; Phase 15 handoff `pnpm verify:phase15-safety-handoff-gate`; Phase 14 chain `pnpm verify:phase14-safety-chain-gate`; Phase 13 CI safety `pnpm verify:phase13-ci-safety-refresh-gate`; Phase 12 manifest `pnpm verify:phase12-safety-manifest-gate`; Phase 11 age retention `pnpm verify:phase11-age-retention-gate`; Phase 10 CI `pnpm verify:phase10-ci-gate`; Phase 9 diagnostics `pnpm verify:phase9-diagnostics-gate`; Phase 8 real-source `pnpm verify:phase8-release-gate`.

每个阶段性 checkpoint 完成后，自动更新开发状态文档、记录完成/未完成项、运行验证、提交中文 commit，并给出下一次启动可直接使用的续跑提示词。
```
