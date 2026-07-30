# ClawPerch Next Startup Prompt

Last updated: 2026-07-31.

## Current Status

- Phase 0 through Phase 36 are complete.
- Phase 36 Release Evidence Gate Reviewer FAQ is complete. Planning/Red checkpoint: `933366c docs: 规划 Phase 36 发布证据门禁评审 FAQ`; implementation checkpoint: `bb64816 feat: 添加 Phase 36 发布证据门禁评审 FAQ`; status handoff: this docs refresh commit, confirm with `git log -1 --oneline`.
  - Red evidence: frontend tests failed because generated gate reviewer FAQ fields / `发布证据门禁评审 FAQ` UI were missing; pytest failed because `scripts/verify_phase36_release_evidence_gate_reviewer_faq.py` did not exist.
  - Green evidence: `python3 -m pytest scripts/tests/test_phase36_release_evidence_gate_reviewer_faq.py -q`, `pnpm verify:phase36-release-evidence-gate-reviewer-faq-gate`, explicit `pnpm verify:phase13-ci-safety-refresh-gate`, `pnpm verify:phase12-safety-manifest-gate`, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, `pnpm --filter @clawperch/desktop typecheck`, Phase 36 Python compile, `pnpm verify:sensitive`, and `git diff --check` passed. Phase 36 gate also ran Phase 35/34/33/32/31/30/29/28/27/26/25/24/23/22/21/20/19/18/17/16/15/14 upstream gates.
  - Scope: sanitized checked-in release evidence gate reviewer FAQ metadata, generated static Settings metadata, and inert `发布证据门禁评审 FAQ` rendering only.
  - Gate command: `pnpm verify:phase36-release-evidence-gate-reviewer-faq-gate`.
  - Serial note: run Phase 36 pytest and package gate serially because the verifier temporarily renames the FAQ JSON while proving Phase 35 independence.
- Phase 35 Release Evidence Gate Failure Triage is complete. Planning/Red checkpoint: `cd1da4c docs: 规划 Phase 35 发布证据门禁失败分诊`; implementation checkpoint: `52571af feat: 添加 Phase 35 发布证据门禁失败分诊`; status handoff: this docs refresh commit, confirm with `git log -1 --oneline`.
  - Red evidence: frontend tests failed because generated gate failure triage fields / `发布证据门禁失败分诊` UI were missing; pytest failed because `scripts/verify_phase35_release_evidence_gate_failure_triage.py` did not exist.
  - Green evidence: `python3 -m pytest scripts/tests/test_phase35_release_evidence_gate_failure_triage.py -q`, `pnpm verify:phase35-release-evidence-gate-failure-triage-gate`, explicit `pnpm verify:phase13-ci-safety-refresh-gate`, `pnpm verify:phase12-safety-manifest-gate`, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, `pnpm --filter @clawperch/desktop typecheck`, Phase 35 Python compile, `pnpm verify:sensitive`, and `git diff --check` passed. Phase 35 gate also ran Phase 34/33/32/31/30/29/28/27/26/25/24/23/22/21/20/19/18/17/16/15/14 upstream gates.
  - Scope: sanitized checked-in release evidence gate failure triage metadata, generated static Settings metadata, and inert `发布证据门禁失败分诊` rendering only.
  - Serial note: run Phase 35 pytest and package gate serially because the verifier temporarily renames the triage JSON while proving Phase 34 independence.
- Phase 34 Release Evidence Gate Dependency Map is complete. Planning/Red checkpoint: `1e23727 docs: 规划 Phase 34 发布证据门禁依赖图`; planning status checkpoint: `612248f docs: 记录 Phase 34 规划状态`; implementation checkpoint: `db86457 feat: 添加 Phase 34 发布证据门禁依赖图`; status handoff: `a9fdaf6 docs: 记录 Phase 34 发布证据门禁依赖图状态`.
  - Red evidence: frontend tests failed because generated gate dependency map fields / `发布证据门禁依赖图` UI were missing; pytest failed because `scripts/verify_phase34_release_evidence_gate_dependency_map.py` did not exist.
  - Green evidence: `python3 -m pytest scripts/tests/test_phase34_release_evidence_gate_dependency_map.py -q`, `pnpm verify:phase34-release-evidence-gate-dependency-map-gate`, explicit `pnpm verify:phase13-ci-safety-refresh-gate`, `pnpm verify:phase12-safety-manifest-gate`, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, `pnpm --filter @clawperch/desktop typecheck`, Phase 34 Python compile, `pnpm verify:sensitive`, and `git diff --check` passed. Phase 34 gate also ran Phase 33/32/31/30/29/28/27/26/25/24/23/22/21/20/19/18/17/16/15/14 upstream gates.
  - Scope: sanitized checked-in release evidence gate dependency map metadata, generated static Settings metadata, and inert `发布证据门禁依赖图` rendering only.
  - Serial note: run Phase 34 pytest and package gate serially because the verifier temporarily renames the dependency map JSON while proving Phase 33 independence.
- Phase 33 Release Evidence Drill Script is complete. Planning/Red checkpoint: `eff523e docs: 规划 Phase 33 发布证据演练脚本`; implementation checkpoint: `cfa990b feat: 添加 Phase 33 发布证据演练脚本`; status handoff: `14da05a docs: 记录 Phase 33 发布证据演练脚本状态`.
- Phase 32 Release Evidence Escalation Matrix is complete. Planning/Red checkpoint: `33bdeb5 docs: 规划 Phase 32 发布证据升级矩阵`; implementation checkpoint: `37d9497 feat: 添加 Phase 32 发布证据升级矩阵`; status handoff: `edb1354 docs: 记录 Phase 32 发布证据升级矩阵状态`.
- Phase 31 Release Evidence Review Sequence is complete. Planning/Red checkpoint: `ba9ce32 docs: 规划 Phase 31 发布证据评审顺序`; implementation checkpoint: `e112742 feat: 添加 Phase 31 发布证据评审顺序`; status handoff: `035996c docs: 记录 Phase 31 发布证据评审顺序状态`.
- Phase 30 Release Evidence Acceptance Checklist is complete. Planning/Red checkpoint: `5553632 docs: 规划 Phase 30 发布证据验收清单`; implementation checkpoint: `3222e03 feat: 添加 Phase 30 发布证据验收清单`; status handoff: `438020d docs: 记录 Phase 30 发布证据验收清单状态`.
- Phase 8-36 boundaries remain unchanged: fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, no logs ingestion, no local-guarded mutations, no dangerous commands, no broad scanner access, no new retention behavior, no raw command output retention, no CI artifact upload, no export/archive behavior, no external-link behavior, no local file-open behavior, no FAQ-state persistence, no review-state persistence, no drill-progress persistence, no dependency-state persistence, no failure-state persistence, and no raw provider payload persistence.
- Not completed: logs ingestion beyond checked-in fixture summaries, local-guarded mutations, dangerous command execution, broad scanner access, new retention behavior beyond Phase 11, raw command output retention, CI artifact upload, export/archive behavior, external-link behavior, local file-open behavior, review-state persistence, drill-progress persistence, dependency-state persistence, failure-state persistence, and raw provider payload persistence.
- Working habit remains mandatory: after every future stage-level checkpoint, update status docs, refresh this prompt, record completed/unfinished scope and verification evidence, commit the handoff docs in Chinese, and return a directly copyable next-startup prompt.

## Prompt To Use Next Time

```text
继续 ClawPerch V5 Desktop MVP 开发。请先阅读并遵循 AGENTS.md 指令，然后复习：

- `tasks/lessons.md`
- `tasks/todo.md`
- `tasks/clawperch-v5-development-checklist.md`
- `tasks/next-startup-prompt.md`
- Phase 8-36 specs/plans under `docs/superpowers/specs/` and `docs/superpowers/plans/`
- `docs/architecture/adr-0001` through `docs/architecture/adr-0033`

当前状态：Phase 0 through Phase 36 均已完成。最新 Phase 36 checkpoints：
- Planning/Red: `933366c docs: 规划 Phase 36 发布证据门禁评审 FAQ`
- Implementation: `bb64816 feat: 添加 Phase 36 发布证据门禁评审 FAQ`
- Status handoff: 本次 docs refresh commit；请用 `git log -1 --oneline` 确认最新状态提交。
- Red evidence: frontend tests failed because generated gate reviewer FAQ fields / `发布证据门禁评审 FAQ` UI were missing; pytest failed because `scripts/verify_phase36_release_evidence_gate_reviewer_faq.py` did not exist.
- Green evidence: `python3 -m pytest scripts/tests/test_phase36_release_evidence_gate_reviewer_faq.py -q`, `pnpm verify:phase36-release-evidence-gate-reviewer-faq-gate`, explicit `pnpm verify:phase13-ci-safety-refresh-gate`, `pnpm verify:phase12-safety-manifest-gate`, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, `pnpm --filter @clawperch/desktop typecheck`, Phase 36 Python compile, `pnpm verify:sensitive`, and `git diff --check` passed. Phase 36 gate also ran Phase 35/34/33/32/31/30/29/28/27/26/25/24/23/22/21/20/19/18/17/16/15/14 upstream gates.
- Scope: sanitized checked-in release evidence gate reviewer FAQ metadata, generated static Settings metadata, and inert `发布证据门禁评审 FAQ` rendering only.
- Gate command: `pnpm verify:phase36-release-evidence-gate-reviewer-faq-gate`.
- Serial note: run Phase 36 pytest and package gate serially because the verifier temporarily renames the FAQ JSON while proving Phase 35 independence.

最新 Phase 35 checkpoints：
- Planning/Red: `cd1da4c docs: 规划 Phase 35 发布证据门禁失败分诊`
- Implementation: `52571af feat: 添加 Phase 35 发布证据门禁失败分诊`
- Status handoff: 本次 docs refresh commit；请用 `git log -1 --oneline` 确认最新状态提交。
- Red evidence: frontend tests failed because generated gate failure triage fields / `发布证据门禁失败分诊` UI were missing; pytest failed because `scripts/verify_phase35_release_evidence_gate_failure_triage.py` did not exist.
- Green evidence: `python3 -m pytest scripts/tests/test_phase35_release_evidence_gate_failure_triage.py -q`, `pnpm verify:phase35-release-evidence-gate-failure-triage-gate`, explicit `pnpm verify:phase13-ci-safety-refresh-gate`, `pnpm verify:phase12-safety-manifest-gate`, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, `pnpm --filter @clawperch/desktop typecheck`, Phase 35 Python compile, `pnpm verify:sensitive`, and `git diff --check` passed. Phase 35 gate also ran Phase 34/33/32/31/30/29/28/27/26/25/24/23/22/21/20/19/18/17/16/15/14 upstream gates.
- Scope: sanitized checked-in release evidence gate failure triage metadata, generated static Settings metadata, and inert `发布证据门禁失败分诊` rendering only.
- Serial note: run Phase 35 pytest and package gate serially because the verifier temporarily renames the triage JSON while proving Phase 34 independence.

最新 Phase 34 checkpoints：
- Planning/Red: `1e23727 docs: 规划 Phase 34 发布证据门禁依赖图`
- Planning status: `612248f docs: 记录 Phase 34 规划状态`
- Implementation: `db86457 feat: 添加 Phase 34 发布证据门禁依赖图`
- Status handoff: `a9fdaf6 docs: 记录 Phase 34 发布证据门禁依赖图状态`
- Red evidence: frontend tests failed because generated gate dependency map fields / `发布证据门禁依赖图` UI were missing; pytest failed because `scripts/verify_phase34_release_evidence_gate_dependency_map.py` did not exist.
- Green evidence: `python3 -m pytest scripts/tests/test_phase34_release_evidence_gate_dependency_map.py -q`, `pnpm verify:phase34-release-evidence-gate-dependency-map-gate`, explicit `pnpm verify:phase13-ci-safety-refresh-gate`, `pnpm verify:phase12-safety-manifest-gate`, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, `pnpm --filter @clawperch/desktop typecheck`, Phase 34 Python compile, `pnpm verify:sensitive`, and `git diff --check` passed. Phase 34 gate also ran Phase 33/32/31/30/29/28/27/26/25/24/23/22/21/20/19/18/17/16/15/14 upstream gates.
- Scope: sanitized checked-in release evidence gate dependency map metadata, generated static Settings metadata, and inert `发布证据门禁依赖图` rendering only.
- Serial note: run Phase 34 pytest and package gate serially because the verifier temporarily renames the dependency map JSON while proving Phase 33 independence.

最新 Phase 33 checkpoints：
- Planning/Red: `eff523e docs: 规划 Phase 33 发布证据演练脚本`
- Implementation: `cfa990b feat: 添加 Phase 33 发布证据演练脚本`
- Status handoff: `14da05a docs: 记录 Phase 33 发布证据演练脚本状态`
- Scope: sanitized checked-in release evidence drill script metadata, generated static Settings metadata, and inert `发布证据演练脚本` rendering only.

最新 Phase 32 checkpoints：
- Planning/Red: `33bdeb5 docs: 规划 Phase 32 发布证据升级矩阵`
- Implementation: `37d9497 feat: 添加 Phase 32 发布证据升级矩阵`
- Status handoff: `edb1354 docs: 记录 Phase 32 发布证据升级矩阵状态`
- Scope: sanitized checked-in release evidence escalation matrix metadata, generated static Settings metadata, and inert `发布证据升级矩阵` rendering only.

Phase 8-36 boundaries remain unchanged: fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, no logs ingestion, no local-guarded mutations, no dangerous commands, no broad scanner access, no new retention behavior, no raw command output retention, no CI artifact upload, no export/archive behavior, no external-link behavior, no local file-open behavior, no FAQ-state persistence, no review-state persistence, no drill-progress persistence, no dependency-state persistence, no failure-state persistence, and no raw provider payload persistence.

请先确认 `git status --short --branch`, `git branch --show-current`, and `git log -1 --oneline`. 下一步请选择新的低风险 post-MVP slice：先写 ADR/spec/implementation plan 和 Red tests；不要从 Phase 36 直接扩展 runtime/source/command/scanner/retention/export/archive/external-link/local-file-open/FAQ-state/review-state/drill-progress/dependency-state/failure-state 能力。

可用 gates：Phase 36 reviewer FAQ `pnpm verify:phase36-release-evidence-gate-reviewer-faq-gate`; Phase 35 failure triage `pnpm verify:phase35-release-evidence-gate-failure-triage-gate`; Phase 34 dependency map `pnpm verify:phase34-release-evidence-gate-dependency-map-gate`; Phase 33 drill script `pnpm verify:phase33-release-evidence-drill-script-gate`; Phase 32 escalation matrix `pnpm verify:phase32-release-evidence-escalation-matrix-gate`; Phase 31 review sequence `pnpm verify:phase31-release-evidence-review-sequence-gate`; Phase 30 acceptance checklist `pnpm verify:phase30-release-evidence-acceptance-checklist-gate`; Phase 29 coverage matrix `pnpm verify:phase29-release-evidence-coverage-matrix-gate`; Phase 28 evidence catalog `pnpm verify:phase28-release-evidence-catalog-gate`; Phase 27 glossary `pnpm verify:phase27-release-readiness-glossary-gate`; Phase 26 troubleshooting index `pnpm verify:phase26-release-troubleshooting-index-gate`; Phase 25 operator runbook `pnpm verify:phase25-release-operator-runbook-gate`; Phase 24 decision summary `pnpm verify:phase24-release-decision-summary-gate`; Phase 23 risk register `pnpm verify:phase23-release-risk-register-gate`; Phase 22 handoff packet `pnpm verify:phase22-release-handoff-packet-gate`; Phase 21 boundary matrix `pnpm verify:phase21-release-boundary-matrix-gate`; Phase 20 review checklist `pnpm verify:phase20-release-readiness-review-gate`; Phase 19 history `pnpm verify:phase19-release-readiness-history-gate`; Phase 18 sync `pnpm verify:phase18-release-readiness-sync-gate`; Phase 17 release readiness `pnpm verify:phase17-release-readiness-gate`; Phase 16 safety index `pnpm verify:phase16-safety-index-gate`; Phase 15 handoff `pnpm verify:phase15-safety-handoff-gate`; Phase 14 chain `pnpm verify:phase14-safety-chain-gate`; Phase 13 CI safety `pnpm verify:phase13-ci-safety-refresh-gate`; Phase 12 manifest `pnpm verify:phase12-safety-manifest-gate`; Phase 11 age retention `pnpm verify:phase11-age-retention-gate`; Phase 10 CI `pnpm verify:phase10-ci-gate`; Phase 9 diagnostics `pnpm verify:phase9-diagnostics-gate`; Phase 8 real-source `pnpm verify:phase8-release-gate`.

每个阶段性 checkpoint 完成后，自动更新开发状态文档、记录完成/未完成项、运行验证、提交中文 commit，并给出下一次启动可直接使用的续跑提示词。
```
