# ClawPerch Next Startup Prompt

Last updated: 2026-07-31.

## Current Status

- Phase 0 through Phase 37 are complete.
- Phase 37 Release Evidence Glossary Crosswalk is complete.
  - Planning/Red checkpoint: `fcda12f docs: 规划 Phase 37 发布证据术语交叉索引`.
  - Implementation checkpoint: `8b99813 feat: 添加 Phase 37 发布证据术语交叉索引`.
  - Status handoff: this docs refresh commit; confirm with `git log -1 --oneline`.
  - Red evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` failed because `releaseReadiness.evidenceGlossaryCrosswalkSchemaVersion` was `undefined` and Settings did not render `发布证据术语交叉索引`; `python3 -m pytest scripts/tests/test_phase37_release_evidence_glossary_crosswalk.py -q` failed because `scripts/verify_phase37_release_evidence_glossary_crosswalk.py` does not exist.
  - Green/final evidence: Phase 37 pytest, Phase 37 package gate, explicit Phase 13/12/11/10/9/8 gates, desktop typecheck, Phase 37 Python compile, sensitive scan, and `git diff --check` passed.
  - Scope: sanitized checked-in release evidence glossary crosswalk metadata, generated static Settings metadata, and inert `发布证据术语交叉索引` rendering only.
  - Gate command: `pnpm verify:phase37-release-evidence-glossary-crosswalk-gate`.
  - Serial note: run Phase 37 pytest and package gate serially because the verifier temporarily renames the crosswalk JSON while proving Phase 28 independence.
- Phase 36 Release Evidence Gate Reviewer FAQ is complete. Planning/Red checkpoint: `933366c docs: 规划 Phase 36 发布证据门禁评审 FAQ`; implementation checkpoint: `bb64816 feat: 添加 Phase 36 发布证据门禁评审 FAQ`; status handoff: `223270c docs: 记录 Phase 36 发布证据门禁评审 FAQ 状态`.
- Phase 35 Release Evidence Gate Failure Triage is complete. Planning/Red checkpoint: `cd1da4c docs: 规划 Phase 35 发布证据门禁失败分诊`; implementation checkpoint: `52571af feat: 添加 Phase 35 发布证据门禁失败分诊`.
- Phase 34 Release Evidence Gate Dependency Map is complete. Planning/Red checkpoint: `1e23727 docs: 规划 Phase 34 发布证据门禁依赖图`; implementation checkpoint: `db86457 feat: 添加 Phase 34 发布证据门禁依赖图`.
- Phase 8-37 boundaries remain unchanged: fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, no logs ingestion, no local-guarded mutations, no dangerous commands, no broad scanner access, no new retention behavior, no raw command output retention, no CI artifact upload, no export/archive behavior, no external-link behavior, no local file-open behavior, no FAQ-state persistence, no review-state persistence, no drill-progress persistence, no dependency-state persistence, no failure-state persistence, and no raw provider payload persistence.
- Not completed: next post-MVP slice is not selected; logs ingestion beyond checked-in fixture summaries, local-guarded mutations, dangerous command execution, broad scanner access, new retention behavior beyond Phase 11, raw command output retention, CI artifact upload, export/archive behavior, external-link behavior, local file-open behavior, FAQ-state persistence, review-state persistence, drill-progress persistence, dependency-state persistence, failure-state persistence, and raw provider payload persistence remain blocked.
- Working habit remains mandatory: after every future stage-level checkpoint, update status docs, refresh this prompt, record completed/unfinished scope and verification evidence, commit the handoff docs in Chinese, and return a directly copyable next-startup prompt.

## Prompt To Use Next Time

```text
继续 ClawPerch V5 Desktop MVP 开发。请先阅读并遵循 AGENTS.md 指令，然后复习：

- `tasks/lessons.md`
- `tasks/todo.md`
- `tasks/clawperch-v5-development-checklist.md`
- `tasks/next-startup-prompt.md`
- Phase 8-37 specs/plans under `docs/superpowers/specs/` and `docs/superpowers/plans/`
- `docs/architecture/adr-0001` through `docs/architecture/adr-0034`

当前状态：Phase 0 through Phase 37 均已完成。下一步请选择新的低风险 post-MVP slice，并先完成 fresh ADR/spec/implementation plan/Red tests。
- Phase 37 Planning/Red: `fcda12f docs: 规划 Phase 37 发布证据术语交叉索引`
- Phase 37 Implementation: `8b99813 feat: 添加 Phase 37 发布证据术语交叉索引`
- Phase 37 Status handoff: 本次 docs refresh commit；请用 `git log -1 --oneline` 确认最新状态提交。
- Phase 37 Red evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` failed because `releaseReadiness.evidenceGlossaryCrosswalkSchemaVersion` was `undefined` and Settings did not render `发布证据术语交叉索引`; `python3 -m pytest scripts/tests/test_phase37_release_evidence_glossary_crosswalk.py -q` failed because `scripts/verify_phase37_release_evidence_glossary_crosswalk.py` does not exist.
- Phase 37 Green/final evidence: `python3 -m pytest scripts/tests/test_phase37_release_evidence_glossary_crosswalk.py -q`, `pnpm verify:phase37-release-evidence-glossary-crosswalk-gate`, explicit Phase 13/12/11/10/9/8 gates, desktop typecheck, Phase 37 Python compile, `pnpm verify:sensitive`, and `git diff --check` passed.
- Phase 37 Scope: sanitized checked-in release evidence glossary crosswalk metadata, generated static Settings metadata, and inert `发布证据术语交叉索引` rendering only.
- Phase 37 gate command: `pnpm verify:phase37-release-evidence-glossary-crosswalk-gate`.
- Serial note: run Phase 37 pytest and package gate serially because the verifier temporarily renames the crosswalk JSON while proving Phase 28 independence.

最新 Phase 36 checkpoints:
- Planning/Red: `933366c docs: 规划 Phase 36 发布证据门禁评审 FAQ`
- Implementation: `bb64816 feat: 添加 Phase 36 发布证据门禁评审 FAQ`
- Status handoff: `223270c docs: 记录 Phase 36 发布证据门禁评审 FAQ 状态`

Phase 8-37 boundaries remain unchanged: fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, no logs ingestion, no local-guarded mutations, no dangerous commands, no broad scanner access, no new retention behavior, no raw command output retention, no CI artifact upload, no export/archive behavior, no external-link behavior, no local file-open behavior, no FAQ-state persistence, no review-state persistence, no drill-progress persistence, no dependency-state persistence, no failure-state persistence, and no raw provider payload persistence.

请先确认 `git status --short --branch`, `git branch --show-current`, and `git log -1 --oneline`. 下一步选择新的低风险 post-MVP slice；先写 fresh ADR/spec/implementation plan/Red tests，再实现。不要扩展 runtime/source/command/scanner/retention/export/archive/external-link/local-file-open/FAQ-state/review-state/drill-progress/dependency-state/failure-state 能力。

可用 gates：Phase 36 reviewer FAQ `pnpm verify:phase36-release-evidence-gate-reviewer-faq-gate`; Phase 35 failure triage `pnpm verify:phase35-release-evidence-gate-failure-triage-gate`; Phase 34 dependency map `pnpm verify:phase34-release-evidence-gate-dependency-map-gate`; Phase 33 drill script `pnpm verify:phase33-release-evidence-drill-script-gate`; Phase 32 escalation matrix `pnpm verify:phase32-release-evidence-escalation-matrix-gate`; Phase 31 review sequence `pnpm verify:phase31-release-evidence-review-sequence-gate`; Phase 30 acceptance checklist `pnpm verify:phase30-release-evidence-acceptance-checklist-gate`; Phase 29 coverage matrix `pnpm verify:phase29-release-evidence-coverage-matrix-gate`; Phase 28 evidence catalog `pnpm verify:phase28-release-evidence-catalog-gate`; Phase 27 glossary `pnpm verify:phase27-release-readiness-glossary-gate`; Phase 26 troubleshooting index `pnpm verify:phase26-release-troubleshooting-index-gate`; Phase 25 operator runbook `pnpm verify:phase25-release-operator-runbook-gate`; Phase 24 decision summary `pnpm verify:phase24-release-decision-summary-gate`; Phase 23 risk register `pnpm verify:phase23-release-risk-register-gate`; Phase 22 handoff packet `pnpm verify:phase22-release-handoff-packet-gate`; Phase 21 boundary matrix `pnpm verify:phase21-release-boundary-matrix-gate`; Phase 20 review checklist `pnpm verify:phase20-release-readiness-review-gate`; Phase 19 history `pnpm verify:phase19-release-readiness-history-gate`; Phase 18 sync `pnpm verify:phase18-release-readiness-sync-gate`; Phase 17 release readiness `pnpm verify:phase17-release-readiness-gate`; Phase 16 safety index `pnpm verify:phase16-safety-index-gate`; Phase 15 handoff `pnpm verify:phase15-safety-handoff-gate`; Phase 14 chain `pnpm verify:phase14-safety-chain-gate`; Phase 13 CI safety `pnpm verify:phase13-ci-safety-refresh-gate`; Phase 12 manifest `pnpm verify:phase12-safety-manifest-gate`; Phase 11 age retention `pnpm verify:phase11-age-retention-gate`; Phase 10 CI `pnpm verify:phase10-ci-gate`; Phase 9 diagnostics `pnpm verify:phase9-diagnostics-gate`; Phase 8 real-source `pnpm verify:phase8-release-gate`.

每个阶段性 checkpoint 完成后，自动更新开发状态文档、记录完成/未完成项、运行验证、提交中文 commit，并给出下一次启动可直接使用的续跑提示词。
```
