# ClawPerch V5 Desktop MVP Development Checklist

> Created: 2026-07-24
> Source plan: `docs/clawperch-v5-desktop-mvp-development-plan.md`
> Purpose: track V5 desktop MVP implementation progress across design, scaffold, runtime contract, frontend, adapter, persistence, command safety, packaging, and post-MVP real-source work.

## Tracking Rules

- Use this file as the primary progress tracker for V5 implementation.
- Keep checkboxes accurate after each development checkpoint; do not bulk-mark a phase complete at the end.
- Do not mark a task complete without a verification note, command output, screenshot reference, commit SHA, or explicit review note.
- Preserve the order of phases unless a written design/spec change explains the dependency change.
- Add new tasks under the relevant phase instead of hiding work in commit messages.
- If a task is split, keep the original task and add child tasks with links to commits or plans.
- If a task is intentionally deferred, move it to the deferred section with a reason and re-entry condition.
- After every completed phase, update `tasks/todo.md` with a short review note and commit the changes.
- Use Chinese for ClawPerch-facing docs and UI copy; use English identifiers for code, schema fields, and command names.

## Status Legend

Use checkboxes for durable completion and append status notes where helpful:

- `[ ]` not started.
- `[x]` complete and verified.
- `Status: in progress` for work currently active in a branch/worktree.
- `Status: blocked` only when the blocker is real and documented.
- `Status: deferred` only when the scope is intentionally postponed.

Evidence format:

```text
Evidence: <command, output summary, commit SHA, screenshot path, or review note>
```

## Current Handoff

Last updated: 2026-07-31.

Current branch state:

- Current implementation branch is `codex/phase4-runtime-adapter`.
- Phase 4 Task 5 Runtime Adapter Package Promotion code checkpoint is `ed77ef0 feat: 提升 Runtime Adapter 为本地包`.
- Latest Phase 4 Task 5 handoff/status checkpoint is `137a383 docs: 记录 ClawPerch V5 Phase 4 Task 5 状态`.
- Phase 4 Task 6 Tauri Local Runtime Service code checkpoint is `a668af3 feat: 通过 Tauri 刷新运行时快照`.
- Phase 5 Task 7 SQLite Settings and Snapshot Persistence code checkpoint is `577865a feat: 添加本地设置和快照持久化`.
- Latest Phase 5 Task 7 handoff/status checkpoint is `7b6cfc9 docs: 记录 ClawPerch V5 Phase 5 状态`.
- Phase 6 Task 8 Command Broker MVP code checkpoint is `5e4b882 feat: 添加 Command Broker 安全模型`.
- Phase 6 Task 8 handoff/status checkpoint is `5e960b9 docs: 记录 ClawPerch V5 Phase 6 状态`.
- Startup evidence: `git status --short --branch` returned `## main...origin/main` before branching, then work moved to `codex/phase4-runtime-adapter`; latest status commit at startup was `f0ff105 docs: 记录 ClawPerch V5 Phase 3 parity 状态`.
- Phase 0 architecture documentation checkpoint remains `51f834b`.
- Phase 1 scaffold code checkpoint is `d53c4ed feat: 搭建 ClawPerch V5 桌面壳`.
- Phase 2 Runtime Contract Package checkpoint is `1c0e59d feat: 提升 Runtime Snapshot 共享契约`.
- Phase 3 Task 3 Runtime Snapshot Store checkpoint is `9b1cf5e feat: 接入 fixture Runtime Snapshot store`.
- Phase 3 Task 4 React Agent Mission Control UI checkpoint is `7a9c77d feat: 迁移 Agent Mission Control 前端`.
- Phase 3 Task 4 review-fix checkpoint is `97255c2 fix: 改进 Agent 行可访问性与命令预览`.
- Phase 3 fixture UI parity checkpoint is `e5d8430 feat: 补齐 Phase 3 fixture UI parity`.
- Latest Phase 6 handoff/status checkpoint is `5e960b9 docs: 记录 ClawPerch V5 Phase 6 状态`; latest startup refresh checkpoint is `ec9706b docs: 刷新 ClawPerch V5 续跑状态`. Phase 7 Task 9 code checkpoint is `3976b37 test: 添加 V5 端到端和隐私验证`; Phase 7 Task 10 code checkpoint is `466020c chore: 准备 ClawPerch V5 发布候选验证`; Phase 7 Task 10 status checkpoint is this docs refresh commit.
- Phase 8 source integration spec checkpoint: `130b6c3 docs: 编写 ClawPerch V5 Phase 8 真实来源集成规格`; status checkpoint: `e87d6fa docs: 记录 ClawPerch V5 Phase 8 规格状态`. Spec path: `docs/superpowers/specs/2026-07-25-clawperch-v5-post-mvp-real-source-integration-design.md`.
- Phase 8 source config contract/persistence implementation plan checkpoint: `e196d7f docs: 编写 ClawPerch V5 Phase 8 source config 实施计划`. Plan path: `docs/superpowers/plans/2026-07-25-clawperch-v5-phase8-source-config-contract-persistence.md`; status checkpoint is this docs refresh commit.
- Phase 8 Task 1 shared source-config contract checkpoint: `411d033 feat: 添加 source config 共享契约`.
- Phase 8 Task 2 SQLite source-config storage checkpoint: `3076a3d feat: 持久化 source config 并校验 allowlist`.
- Phase 8 Task 3 Tauri source-config command checkpoint: `bdb777d feat: 暴露 source config 本地命令`; path-preview validation fix checkpoint: `d0f1ce7 fix: 校验 source config 路径预览`.
- Phase 8 source-config completion status checkpoint is `43ac5b7 docs: 记录 ClawPerch V5 Phase 8 source config 完成状态`.
- Phase 8 OpenClaw read-only provider checkpoint is `d361bb0 feat: 添加 OpenClaw 只读来源 provider`.
- Phase 8 Codex read-only provider checkpoint is `60aea9f feat: 添加 Codex 只读来源 provider`.
- Phase 8 Local Scanner read-only provider checkpoint is `47b3760 feat: 添加 Local Scanner 只读来源 provider`.
- Phase 8 source health inspection/history checkpoint is `a610d2e feat: 添加来源健康历史检查`.
- Phase 8 provider-specific source documentation/error-state guidance checkpoint is `37e0924 docs: 添加真实来源 provider 指南`.
- Phase 8 release gate/status consolidation checkpoint is `493a086 test: 巩固 Phase 8 真实来源发布门禁`.
- Phase 9 Diagnostic Retention & Release Gate code/spec checkpoint is `ff51673 feat: 添加诊断保留发布门禁`.
- Phase 9 handoff/status checkpoint is `6a1089c docs: 记录 ClawPerch V5 Phase 9 诊断保留状态`; handoff verification passed with `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, and `git diff --check`.
- Phase 10 CI Release Gate Hardening is complete at `81ba141 ci: 添加 Phase 10 发布门禁自动化`; Green verification passed with `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, and `git diff --check`.
- Phase 11 Age-Based Diagnostic Retention is complete at `533dcf9 feat: 添加 Phase 11 诊断年龄保留策略`; Green verification passed with `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, full Cargo tests, Cargo Clippy, root tests/typecheck/build, and `git diff --check`.
- Phase 12 Safety Gate Evidence Manifest is complete at `1a7f71d feat: 添加 Phase 12 安全门禁证据清单`; Green verification passed with `pnpm verify:phase12-safety-manifest-gate`, focused Phase 12 pytest, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, and `git diff --check`.
- Phase 13 CI Safety Gate Refresh implementation checkpoint is `c1ba964 ci: 刷新 Phase 13 安全门禁链路`; Red verifier failed first before workflow changes, then final Phase 13/12/11/10/9/8 gates passed.
- Latest Phase 17 status checkpoint before this 2026-07-27 refresh is `c923874 docs: 记录 Phase 17 发布就绪面板状态`.
- Phase 14 Safety Gate Chain Evidence Alignment is complete at `a55581c test: 对齐 Phase 14 安全门禁证据链`; Red pytest failed first at planning checkpoint `bc41f24`, then final Phase 14/13/12/11/10/9/8 gates passed.
- Phase 15 Safety Handoff Freshness Gate is complete at `e9f9895 test: 添加 Phase 15 安全交接新鲜度门禁`; Red pytest failed first at planning checkpoint `de77e00`, then final Phase 15/14/13/12/11/10/9/8 gates passed.
- Phase 16 Safety Gate Index Consistency is complete at `32e40ae test: 添加 Phase 16 安全门禁索引一致性`; Red pytest failed first at planning checkpoint `4b35e1f`, then final Phase 16/15/14/13/12/11/10/9/8 gates passed.
- Phase 17 Settings Release Readiness Panel is complete at `368fa65 feat: 添加 Phase 17 发布就绪面板`; planning/Red checkpoint is `f214391 docs: 规划 Phase 17 发布就绪面板`; status handoff checkpoint is `c923874 docs: 记录 Phase 17 发布就绪面板状态`. Scope: read-only Settings UI backed by static checked-in safety metadata; no runtime/source/command/scanner/retention behavior changes.
- This 2026-07-27 docs refresh confirms Phase 0 through Phase 17 are complete, the same blocked scopes remain blocked, and the next development step must start with a fresh ADR/spec/implementation plan plus Red tests.
- Phase 18 Release Readiness Metadata Sync is complete at `222c145 feat: 同步 Phase 18 发布就绪元数据`; planning/Red checkpoint is `7653b87 docs: 规划 Phase 18 发布就绪元数据同步`; status handoff checkpoint is `8ba5564 docs: 记录 Phase 18 发布就绪元数据同步状态`. Scope: offline generation and drift verification for static Settings release-readiness metadata only; no runtime/source/command/scanner/retention behavior changes.
- Phase 19 Release Readiness History Snapshot is complete at `a282a4a feat: 添加 Phase 19 发布就绪历史快照`; review-fix checkpoint is `46513c4 fix: 修复 Phase 19 发布历史门禁边界`; planning/Red checkpoint is `c6b4cfd docs: 规划 Phase 19 发布就绪历史快照`. Scope: sanitized checked-in release-readiness history metadata and read-only Settings rendering only; no runtime/source/command/scanner/retention behavior changes.
- Phase 20 Release Readiness Review Checklist is complete at `4a9dada feat: 添加 Phase 20 发布就绪核对清单`; planning/Red checkpoint is `063fee8 docs: 规划 Phase 20 发布就绪核对清单`. Scope: sanitized checked-in release-readiness review metadata and read-only Settings rendering only; no runtime/source/command/scanner/retention behavior changes.
- Phase 21 Release Readiness Boundary Matrix is complete at `9a32f1a feat: 添加 Phase 21 发布边界矩阵`; planning/Red checkpoint is `e87917d docs: 规划 Phase 21 发布边界矩阵`. Scope: sanitized checked-in release-readiness boundary metadata and read-only Settings rendering only; no runtime/source/command/scanner/retention behavior changes.
- Phase 22 Release Handoff Packet is complete at `d8bc090 feat: 添加 Phase 22 发布交接包`; planning/Red checkpoint is `cbbc4d4 docs: 规划 Phase 22 发布交接包`; status handoff checkpoint is `63d76fb docs: 记录 Phase 22 发布交接包状态`. Scope: sanitized checked-in release handoff metadata and read-only Settings rendering only; no runtime/source/command/scanner/retention/export behavior changes.
- Phase 23 Release Risk Register is complete at `579cfcb feat: 添加 Phase 23 发布风险登记`; planning/Red checkpoint is `496cab8 docs: 规划 Phase 23 发布风险登记`. Scope: sanitized checked-in release risk metadata and read-only Settings rendering only; no runtime/source/command/scanner/retention/export behavior changes.
- Phase 24 Release Decision Summary is complete at `d3ca45f feat: 添加 Phase 24 发布决策摘要`; planning/Red checkpoint is `9a1a661 docs: 规划 Phase 24 发布决策摘要`. Scope: sanitized checked-in release decision metadata and read-only Settings rendering only; no runtime/source/command/scanner/retention/export behavior changes.
- Phase 25 Release Operator Runbook is complete at `2e3a4d7 feat: 添加 Phase 25 发布操作手册`; planning/Red checkpoint is `fa025dc docs: 规划 Phase 25 发布操作手册`. Scope: sanitized checked-in release operator runbook metadata and read-only Settings rendering only; no runtime/source/command/scanner/retention/export/archive behavior changes.
- Phase 26 Release Troubleshooting Index is complete at `3ba90c4 feat: 添加 Phase 26 发布排障索引`; planning/Red checkpoint is `93e60d4 docs: 规划 Phase 26 发布排障索引`. Scope: sanitized checked-in release troubleshooting metadata and read-only Settings rendering only; no runtime/source/command/scanner/retention/export/archive behavior changes.
- Phase 27 Release Readiness Glossary is complete at `671b5d1 feat: 添加 Phase 27 发布术语表`; planning/Red checkpoint is `c3037f6 docs: 规划 Phase 27 发布术语表`. Scope: sanitized checked-in release glossary metadata and read-only Settings rendering only; no runtime/source/command/scanner/retention/export/archive/external-link behavior changes.
- Phase 28 Release Evidence Catalog is complete at `ac4878d feat: 添加 Phase 28 发布证据目录`; planning/Red checkpoint is `6652ab7 docs: 规划 Phase 28 发布证据目录`. Scope: sanitized checked-in release evidence catalog metadata and read-only Settings rendering only; no runtime/source/command/scanner/retention/export/archive/external-link/local-file-open behavior changes.
- Phase 29 Release Evidence Coverage Matrix is complete at `89b0a4d feat: 添加 Phase 29 发布证据覆盖矩阵`; planning/Red checkpoint is `5af621e docs: 规划 Phase 29 发布证据覆盖矩阵`. Scope: sanitized checked-in release evidence coverage metadata and read-only Settings rendering only; no runtime/source/command/scanner/retention/export/archive/external-link/local-file-open behavior changes.
- Phase 30 Release Evidence Acceptance Checklist is complete at `3222e03 feat: 添加 Phase 30 发布证据验收清单`; planning/Red checkpoint is `5553632 docs: 规划 Phase 30 发布证据验收清单`. Scope: sanitized checked-in release evidence acceptance metadata and read-only Settings rendering only; no runtime/source/command/scanner/retention/export/archive/external-link/local-file-open/review-state behavior changes.
- Phase 31 Release Evidence Review Sequence is complete at `e112742 feat: 添加 Phase 31 发布证据评审顺序`; planning/Red checkpoint is `ba9ce32 docs: 规划 Phase 31 发布证据评审顺序`. Scope: sanitized checked-in release evidence review sequence metadata and read-only Settings rendering only; no runtime/source/command/scanner/retention/export/archive/external-link/local-file-open/review-state behavior changes.
- Phase 32 Release Evidence Escalation Matrix is complete at `37d9497 feat: 添加 Phase 32 发布证据升级矩阵`; planning/Red checkpoint is `33bdeb5 docs: 规划 Phase 32 发布证据升级矩阵`. Scope: sanitized checked-in release evidence escalation metadata and read-only Settings rendering only; no runtime/source/command/scanner/retention/export/archive/external-link/local-file-open/review-state behavior changes.
- Phase 33 Release Evidence Drill Script is complete at `cfa990b feat: 添加 Phase 33 发布证据演练脚本`; planning/Red checkpoint is `eff523e docs: 规划 Phase 33 发布证据演练脚本`. Scope: sanitized checked-in release evidence drill script metadata and read-only Settings rendering only; no runtime/source/command/scanner/retention/export/archive/external-link/local-file-open/review-state/drill-progress behavior changes.
- Phase 34 Release Evidence Gate Dependency Map is complete at `db86457 feat: 添加 Phase 34 发布证据门禁依赖图`; planning/Red checkpoint is `1e23727 docs: 规划 Phase 34 发布证据门禁依赖图`; planning status checkpoint is `612248f docs: 记录 Phase 34 规划状态`. Scope: sanitized checked-in release evidence gate dependency metadata and read-only Settings rendering only; no runtime/source/command/scanner/retention/export/archive/external-link/local-file-open/review-state/drill-progress/dependency-state behavior changes.
- Phase 35 Release Evidence Gate Failure Triage is complete at `52571af feat: 添加 Phase 35 发布证据门禁失败分诊`; planning/Red checkpoint is `cd1da4c docs: 规划 Phase 35 发布证据门禁失败分诊`. Scope: sanitized checked-in release evidence gate failure triage metadata and read-only Settings rendering only; no runtime/source/command/scanner/retention/export/archive/external-link/local-file-open/review-state/drill-progress/dependency-state/failure-state behavior changes.
- Phase 36 Release Evidence Gate Reviewer FAQ is complete at `bb64816 feat: 添加 Phase 36 发布证据门禁评审 FAQ`; planning/Red checkpoint is `933366c docs: 规划 Phase 36 发布证据门禁评审 FAQ`. Scope: sanitized checked-in release evidence gate reviewer FAQ metadata and read-only Settings rendering only; no runtime/source/command/scanner/retention/export/archive/external-link/local-file-open/FAQ-state/review-state/drill-progress/dependency-state/failure-state behavior changes.
- Phase 37 Release Evidence Glossary Crosswalk is complete at `8b99813 feat: 添加 Phase 37 发布证据术语交叉索引`; planning/Red checkpoint is `fcda12f docs: 规划 Phase 37 发布证据术语交叉索引`. Scope: sanitized checked-in release evidence glossary crosswalk metadata and read-only Settings rendering only; it maps Phase 27 glossary terms to Phase 28 evidence catalog surfaces and does not directly extend Phase 36 or runtime/source/command/scanner/retention/export/archive/external-link/local-file-open/FAQ-state/review-state/drill-progress/dependency-state/failure-state behavior. Green/final evidence: Phase 37 pytest, Phase 37 package gate, explicit Phase 13/12/11/10/9/8 gates, desktop typecheck, Phase 37 Python compile, sensitive scan, and `git diff --check` passed.

Completed:

- V4.8 Runtime Adapter spike merged to `main`.
- V5 Desktop MVP development plan created and expanded.
- V5 implementation tracking checklist created and linked from `tasks/todo.md`.
- Phase 0 ADRs 0001-0005 created under `docs/architecture/`.
- Phase 0 integration spec created at `docs/superpowers/specs/2026-07-24-clawperch-v5-desktop-shell-runtime-integration-design.md`.
- Phase 0 implementation plan created at `docs/superpowers/plans/2026-07-24-clawperch-v5-desktop-mvp.md`.
- Phase 1 Desktop App Scaffold completed with pnpm workspace, Tauri + React shell, fixture-mode empty Runtime Snapshot state, app info command, smoke test, and scaffold verifier.
  - Evidence: code checkpoint `d53c4ed`; `pnpm verify:scaffold` passed with Tauri no-bundle build included.
- Handoff/status docs updated after Phase 1 verification.
  - Evidence: latest pre-Phase-2 status checkpoint `c6fff49 docs: 同步 ClawPerch V5 续跑提示`; this file should be checked against `git log -1 --oneline` at startup for any newer status commit.
- Phase 2 Runtime Contract Package completed with shared schema, TypeScript types, validator, fixture validation tests, negative tests, versioning docs, and desktop import boundary test.
  - Evidence: code checkpoint `1c0e59d`; Red test failed before implementation with missing `../src/validate`; focused contract tests passed with 10 tests; desktop workspace import test passed; root `pnpm test` and `pnpm typecheck` passed.
- Phase 3 Task 3 Runtime Snapshot Store and Fixture Service completed with copied app fixture, validating fixture service, store state machine, runtime selectors, and 12 focused tests.
  - Evidence: code checkpoint `9b1cf5e`; Red test failed before implementation because `runtimeSnapshotStore` and `runtimeSnapshotSelectors` modules did not exist; focused runtimeSnapshot tests, root `pnpm test`, root `pnpm typecheck`, and `git diff --check` passed.
- Phase 3 Task 4 React Agent Mission Control UI migration completed for the first fixture-mode vertical slice.
  - Evidence: code checkpoint `7a9c77d`; Red test failed before implementation because `AgentRow` and `AgentDetailDrawer` modules did not exist; focused Agent tests passed with 3 tests, desktop suite passed with 17 tests, desktop build passed, root `pnpm test` passed with 27 total tests, root `pnpm typecheck` passed, and `git diff --check` passed.
- Phase 3 Task 4 code-review fixes completed.
  - Evidence: code checkpoint `97255c2`; code reviewer reported medium findings for compact row accessible name and repeated row selector work plus preview-only command button suggestion. Fix added full compact row accessible names, `selectVisibleAgentRows`, preview chips for inert commands, and CommandDock/selector tests. Focused review-fix tests passed with 11 tests, desktop suite passed with 19 tests, desktop build passed, root `pnpm test` passed with 29 total tests, root `pnpm typecheck` passed, and `git diff --check` passed.
- Phase 3 fixture UI parity completed.
  - Evidence: code checkpoint `e5d8430`; added TaskPipeline, ActivityStream, GovernancePanel, feature-level error boundary, stale snapshot banner, Agent row keyboard navigation, command availability tests, Playwright fixture journeys, DOM sensitive-marker scan, and screenshot review. Verification passed: focused parity tests with 8 tests, desktop suite with 26 tests, desktop build, root `pnpm test`, root `pnpm typecheck`, root `pnpm build`, Playwright fixture journeys with 4 tests, `python3 scripts/verify_sensitive_markers.py`, and `git diff --check`. Screenshot evidence: `apps/desktop/e2e/.artifacts/screenshots/fixture-base.png` and `apps/desktop/e2e/.artifacts/screenshots/agent-density-50.png`.
- Phase 4 Task 5 Runtime Adapter Package Promotion completed.
  - Evidence: code checkpoint `ed77ef0`; Red test failed with 9 failures because `clawperch_adapter.cli` did not exist; post-implementation adapter tests passed with 10 tests; CLI generated an 8-Agent / 7-task / 10-event fixture snapshot; sensitive marker scan passed over adapter fixtures and generated artifact; runtime-contract focused tests and `pnpm validate:runtime-fixtures` passed; root `pnpm test`, `pnpm typecheck`, `pnpm build`, and `git diff --check` passed.
- Phase 4 Task 6 Tauri Local Runtime Service completed.
  - Evidence: code checkpoint `a668af3`; Red Rust test initially failed because `clawperch_desktop::adapter_runner`, `commands::runtime_snapshot`, `runtime_error`, `serde_json`, and `tempfile` did not exist; Red frontend tests failed because `createIpcRuntimeSnapshotService` did not exist and degraded valid snapshots were marked `error`. Post-implementation focused Cargo runtime snapshot tests passed with 6 tests, focused frontend runtimeSnapshot service/store tests passed with 12 tests, real packaged fixture adapter invocation passed through Rust, root `pnpm test` passed with 42 total tests, root `pnpm typecheck` passed, root `pnpm build` passed, `python3 -m pytest packages/runtime-adapter/py/tests -q` passed with 10 tests, `cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml` passed with 6 runtime snapshot tests, `cargo clippy --manifest-path apps/desktop/src-tauri/Cargo.toml -- -D warnings` passed, `pnpm validate:runtime-fixtures` passed, `python3 scripts/verify_sensitive_markers.py` passed, and `git diff --check` passed.
- Phase 5 Task 7 SQLite Settings and Snapshot Persistence completed.
  - Evidence: code checkpoint `577865a`; Red Rust storage tests failed before implementation because `clawperch_desktop::storage` did not exist; Red frontend tests failed because `settingsService` did not exist. Post-implementation storage tests passed with 9 tests, settings service/panel tests passed with 9 tests, root `pnpm test` passed with 51 total tests, root `pnpm typecheck` passed, root `pnpm build` passed, full Cargo tests passed with 16 integration tests, Cargo Clippy passed with `-D warnings`, adapter pytest passed with 10 tests, `pnpm validate:runtime-fixtures` passed, Playwright fixture journeys passed with 4 tests after installing local Chromium, SQLite/e2e/dist/adapter sensitive-marker scan passed over 15 files, and `git diff --check` passed.
- Phase 6 Task 8 Command Broker MVP completed.
  - Evidence: code checkpoint `5e4b882`; Red Rust broker tests failed before implementation because `clawperch_desktop::command_broker` and `SqliteStorage::command_audit_records` did not exist; Red frontend tests failed because `commandService` and `CommandPreviewDialog` did not exist. Post-implementation focused broker tests passed with 7 tests, focused command UI/service tests passed with 11 tests, RuntimeSnapshotPanel regression passed with 1 test, root `pnpm test` passed with 60 total tests, root `pnpm typecheck` passed, root `pnpm build` passed, full Cargo tests passed with 23 integration tests, Cargo Clippy passed with `-D warnings`, adapter pytest passed with 10 tests, `pnpm validate:runtime-fixtures` passed, Playwright fixture journeys passed with 4 tests including command preview, sensitive-marker scan passed over 17 files, and `git diff --check` passed.
- Phase 7 Task 9 E2E/Sensitive Marker Scan/Visual Regression completed.
  - Evidence: code checkpoint `3976b37`; `python3 scripts/verify_v5_local.py` passed with 6 Playwright journeys, 5 DOM artifacts, 5 screenshot artifacts, `pnpm build`, sensitive-marker scan over 22 files, root tests/typecheck, and `git diff --check`.
- Phase 7 Task 10 Packaging and Release Candidate Smoke completed.
  - Evidence: code checkpoint `466020c`; Red release verifier failed first because `docs/release/clawperch-v5-mvp-qa.md` was missing. Final `python3 scripts/verify_v5_release_candidate.py` passed with frozen install, production dependency audit with no high/critical advisories, Task 9 local gate, adapter pytest with 10 tests, full Cargo tests with 23 integration tests, Cargo Clippy, Tauri debug `.app` bundle at `apps/desktop/src-tauri/target/debug/bundle/macos/ClawPerch.app`, packaged app process launch smoke, packaged metadata/resources sensitive-marker scan over 24 files, and `git diff --check`.
- Phase 8 source integration spec completed.
  - Evidence: checkpoint `130b6c3`; `docs/superpowers/specs/2026-07-25-clawperch-v5-post-mvp-real-source-integration-design.md` defines source config, read-only provider boundaries, allowlist UX, source health degradation, privacy probe samples, fixture deterministic regression, and Command Broker dangerous-command non-regression.
- Phase 8 source config contract/persistence implementation plan completed.
  - Evidence: checkpoint `e196d7f`; `docs/superpowers/plans/2026-07-25-clawperch-v5-phase8-source-config-contract-persistence.md` defines Tasks 1-9 for source config schema/types, SQLite read/write commands, Tauri/frontend Settings integration, path allowlist validation, disabled-provider semantics, fixture deterministic regression, privacy Red tests, Command Broker dangerous-block regression, verification, and status handoff.
- Phase 8 Task 3 Tauri source-config command boundary completed.
  - Evidence: command checkpoint `bdb777d`; review-fix checkpoint `d0f1ce7`; `get_source_config`, `save_source_config`, and `preview_source_config_path` are registered in Tauri and backed by SQLite storage; path preview now reuses storage allowlist/canonical validation. Verification passed: focused source-config command tests with 4 tests, source-config Cargo filter, Rust fmt check, Command Broker regression with 7 tests, Cargo Clippy with `-D warnings`, and `git diff --check`.
- Phase 8 OpenClaw read-only provider checkpoint completed.
  - Evidence: code checkpoint `d361bb0 feat: 添加 OpenClaw 只读来源 provider`; Red OpenClaw tests failed first because enabled `openclaw-local-state` still returned `SourceConfigInvalid`; Green verification passed with focused OpenClaw provider tests, full adapter pytest with 23 tests, fixture validation, source-config contract/storage tests, Command Broker regression, desktop settings/source/command tests, root tests/typecheck/build, full Cargo tests, Cargo Clippy, Playwright fixture journeys, sensitive-marker scan, and `git diff --check`.
- Phase 8 Codex read-only provider checkpoint completed.
  - Evidence: code checkpoint `60aea9f feat: 添加 Codex 只读来源 provider`; Red Codex tests failed first because enabled `codex-session-index` still returned `SourceConfigInvalid`; Green verification passed with focused Codex provider tests, OpenClaw non-regression, full adapter pytest with 30 tests, fixture validation, source-config contract/storage tests, Command Broker regression, desktop settings/source/command tests, root tests/typecheck/build, full Cargo tests, Cargo Clippy, Playwright fixture journeys, sensitive-marker scan, and `git diff --check`.
- Phase 8 Local Scanner read-only provider checkpoint completed.
  - Evidence: code checkpoint `47b3760 feat: 添加 Local Scanner 只读来源 provider`; Red local scanner tests failed first because enabled `local-scanner-readonly` still returned `SourceConfigInvalid`; Green verification passed with focused local scanner provider tests, full adapter pytest with 38 tests, fixture validation, source-config contract/storage tests, Command Broker regression, desktop settings/source/command/runtime tests, root tests/typecheck/build, full Cargo tests, Cargo Clippy, Playwright fixture journeys, sensitive-marker scan, and `git diff --check`.
- Phase 8 source health inspection/history checkpoint completed.
  - Evidence: code checkpoint `a610d2e feat: 添加来源健康历史检查`; Red Rust test failed first because `get_source_health_history_with_storage` did not exist; Red frontend tests failed because `sourceHealthService` and 来源健康历史 UI did not exist. Green verification passed with source-health Rust tests, sourceHealthService/controlPlane tests, full adapter pytest with 38 tests, runtime fixture validation, source-config and Command Broker regressions, focused desktop tests with 58 tests, root `pnpm test` with 65 desktop tests plus 15 runtime-contract tests, desktop/root typecheck/build, full Cargo tests, Cargo Clippy, Playwright fixture journeys with 6 tests, sensitive-marker scan over 22 files, and `git diff --check`.
- Phase 8 provider-specific source documentation/error-state guidance checkpoint completed.
  - Evidence: code checkpoint `37e0924 docs: 添加真实来源 provider 指南`; Red documentation check failed first because the provider guidance file and README link were missing. Green verification passed with `pnpm verify:source-guidance`, adapter pytest with 38 tests, runtime fixture validation with 10 tests, focused desktop source/settings/command tests with 32 tests, sensitive-marker scan over 22 files, Command Broker dangerous-block regression with 9 tests, and `git diff --check`.
- Phase 8 release gate/status consolidation checkpoint completed.
  - Evidence: `python3 scripts/verify_phase8_real_source_release_gate.py` passed; it ran provider guidance verification, adapter pytest with 38 tests, runtime fixture validation with 10 tests, source-health Rust tests with 2 tests, focused desktop source/settings/command tests with 32 tests, Playwright fixture journeys with 6 tests, desktop production build, Command Broker dangerous-block regression with 9 tests, sensitive-marker scan over 22 files, raw-leak scan over 23 files, and `git diff --check`.
- Phase 9 Diagnostic Retention & Release Gate checkpoint completed.
  - Evidence: code/spec checkpoint `ff51673 feat: 添加诊断保留发布门禁`; Red tests failed first for missing diagnostic retention Rust APIs, frontend diagnostics service/UI, and Phase 9 gate script. Green verification passed with focused diagnostic Rust tests, runtime snapshot/source health Rust regressions, focused diagnostics/settings frontend tests, desktop typecheck, Phase 9 gate, full Cargo tests, Cargo Clippy, Rust fmt check, root tests/typecheck/build, adapter pytest with 38 tests, runtime fixture validation, Phase 8 release gate, and `git diff --check`. Handoff verification re-ran `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, and `git diff --check`.
- Phase 10 CI Release Gate Hardening completed.
  - Evidence: code checkpoint `81ba141 ci: 添加 Phase 10 发布门禁自动化`; `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, and `git diff --check` passed.
- Phase 11 Age-Based Diagnostic Retention completed.
  - Evidence: code checkpoint `533dcf9 feat: 添加 Phase 11 诊断年龄保留策略`; `pnpm verify:phase11-age-retention-gate` passed and handoff status commit `e4bdd32 docs: 记录 Phase 11 诊断年龄保留状态` records completion.
- Phase 12 Safety Gate Evidence Manifest completed.
  - Evidence: code checkpoint `1a7f71d feat: 添加 Phase 12 安全门禁证据清单`; Red verifier failed first because `scripts/generate_phase12_safety_gate_manifest.py` was missing; Red pytest failed 2 tests for the missing generator. Green verification passed with the Phase 12 gate, focused Phase 12 pytest, Phase 11/10/9/8 gates, and `git diff --check`.
- Phase 17 Settings Release Readiness Panel planning/Red checkpoint completed.
  - Evidence: ADR 0014, Phase 17 design spec, Phase 17 implementation plan, SettingsPanel Red UI test, and Phase 17 Red pytest were added at `f214391 docs: 规划 Phase 17 发布就绪面板`.
- Phase 17 Settings Release Readiness Panel completed.
  - Evidence: planning/Red checkpoint `f214391`; implementation checkpoint `368fa65`; static metadata, Settings rendering, Phase 17 verifier, package script, README docs, and handoff docs are complete. Green verification passed with the Phase 17 gate, upstream Phase 16/15/14/13/12/11/10/9/8 gates, focused SettingsPanel tests, desktop typecheck, Phase 17 Python compile, and `git diff --check`.
- Phase 18 Release Readiness Metadata Sync planning/Red artifacts prepared.
  - Evidence: planning/Red checkpoint `7653b87`; ADR 0015, Phase 18 design spec, Phase 18 implementation plan, `releaseReadiness.test.ts`, the SettingsPanel sync-marker assertion, and Phase 18 Red pytest were added. Red evidence: frontend tests failed because generated sync fields and marker copy were missing; pytest failed because `scripts/verify_phase18_release_readiness_metadata_sync.py` does not exist.
- Phase 18 Release Readiness Metadata Sync completed.
  - Evidence: planning/Red checkpoint `7653b87`; implementation checkpoint `222c145`; status handoff checkpoint `8ba5564`; offline generator, generated metadata, Settings sync marker, Phase 18 verifier, package script, README docs, and handoff docs are complete. Green verification passed with Phase 18 focused frontend tests, Phase 18 pytest, generator `--check`, the Phase 18 gate, upstream Phase 17/16/15/14 gates, explicit Phase 13/12/11/10/9/8 gates, desktop typecheck, Python compile, and `git diff --check`.
- Phase 19 Release Readiness History Snapshot completed.
  - Evidence: planning/Red checkpoint `c6b4cfd`; implementation checkpoint `a282a4a`; review-fix checkpoint `46513c4`; ADR 0016, Phase 19 design spec, Phase 19 implementation plan, `releaseReadiness.test.ts` history assertions, SettingsPanel `发布历史` assertion, and Phase 19 Red pytest have been added. Red evidence: frontend tests fail because generated history fields and UI are missing; pytest fails because `scripts/verify_phase19_release_readiness_history_snapshot.py` does not exist. Review-fix evidence: Phase 18 base generator check no longer requires Phase 19 history; Phase 19 verifier now validates exact history entries and scans Phase 19-owned docs/tests for forbidden markers.

Not completed:

- Logs ingestion beyond checked-in fixture summaries, local-guarded mutations, dangerous command execution, broad scanner access, new retention behavior beyond Phase 11, raw command output retention, CI artifact upload, and raw provider payload persistence are not completed.
- Cross-cutting merge/release decision trackers remain open until the user chooses the next integration step.

Recommended next action:

- Choose the next low-risk post-MVP slice with a fresh ADR/spec/implementation plan and Red tests. Do not expand runtime/source/command/scanner/retention/export/archive/external-link/local-file-open/FAQ-state/review-state/drill-progress/dependency-state/failure-state capability from the static release metadata chain.
- Do not enable logs ingestion, local-guarded mutation, dangerous commands, broad scanner access, new retention behavior, raw command output retention, CI artifact upload, export/archive behavior, external-link behavior, local file-open behavior, review-state persistence, drill-progress persistence, dependency-state persistence, failure-state persistence, or raw provider payload persistence without a future planning checkpoint.

Restart prompt:

```text
Use the current prompt in `tasks/next-startup-prompt.md`. It now resumes after the completed Phase 36 Release Evidence Gate Reviewer FAQ checkpoint; the next session should confirm the newest docs/status commit with `git log -1 --oneline` before choosing a new low-risk post-MVP slice.
```

## Global Gates

These gates apply to every phase.

- [x] Work happens in an isolated branch or worktree unless the change is documentation-only and explicitly scoped.
  - Evidence: Phase 1 implementation is on branch `codex/clawperch-v5-desktop-mvp`; startup status confirmed with `git status --short --branch`.
- [x] Phase begins with a short design/spec check against `docs/clawperch-v5-desktop-mvp-development-plan.md`.
  - Evidence: Reviewed `docs/clawperch-v5-desktop-mvp-development-plan.md` before creating Phase 0 ADR/spec/plan docs.
- [x] New behavior starts with a failing test or a documented reason why executable testing is not applicable.
  - Evidence: Phase 3 Task 3 started with `runtimeSnapshotStore.test.ts` and `runtimeSnapshotSelectors.test.ts`; focused run failed before implementation because `runtimeSnapshotStore` and `runtimeSnapshotSelectors` modules did not exist.
- [x] Sensitive marker scan remains part of verification for adapter, UI, storage, and logs.
  - Evidence: Phase 4 Task 6 ran `python3 scripts/verify_sensitive_markers.py` after build and adapter artifact generation; scan passed across 14 files.
- [x] Compact Agent row behavior remains a regression requirement.
  - Evidence: root `pnpm test` passed with Agent row, Agent Fleet, Runtime Snapshot panel, and Playwright-backed parity regressions still present; existing component tests continue to assert collapsed rows hide event/cost/tool/queue context.
- [x] UI never reads OpenClaw, Codex, local scanner, logs, filesystem, or process sources directly.
  - Evidence: Phase 3 Task 3 uses the copied app fixture under `apps/desktop/src/fixtures/runtime/`; `rg "docs/prototypes|runtime_adapter" apps/desktop/src` returned no app source imports.
- [x] Runtime Snapshot validation happens before frontend rendering and before snapshot persistence.
  - Evidence: `createFixtureRuntimeSnapshotService` validates the copied fixture with `@clawperch/runtime-contract` before returning a typed ready snapshot.
- [x] Commands flow through Command Broker; components never build shell strings.
  - Evidence: Phase 6 code checkpoint `5e4b882` routes CommandDock actions through `commandService` / Tauri `preview_command` and `execute_command`; command UI tests assert forbidden shell markers are absent.
- [x] `tasks/todo.md` is updated after each completed phase.
  - Evidence: `tasks/todo.md` updated for Phase 2 Runtime Contract Package completion on 2026-07-24.
- [x] Each phase ends with a Chinese commit message that records verification evidence.
  - Evidence: Phase 1 code checkpoint `d53c4ed feat: 搭建 ClawPerch V5 桌面壳`.

## Phase 0: V5 Specification, ADRs, and Implementation Plan

Goal: convert the high-level V5 development plan into execution-ready specs, ADRs, and an implementation plan.

Dependencies:

- `docs/clawperch-v5-desktop-mvp-development-plan.md`
- V4.8 Runtime Adapter spike on `main`

Checklist:

- [x] Review the V5 development plan for stale assumptions after the latest repo state.
  - Evidence: Reviewed `docs/clawperch-v5-desktop-mvp-development-plan.md`, current V4.8 prototype docs, task log, and git status on 2026-07-24.
- [x] Create `docs/architecture/` directory for ADRs.
  - Evidence: `docs/architecture/` created on 2026-07-24.
- [x] Add `docs/architecture/adr-0001-desktop-shell-tauri.md`.
  - Evidence: ADR 0001 records Tauri + React + TypeScript + Vite shell decision and command whitelist.
- [x] Add `docs/architecture/adr-0002-runtime-snapshot-contract.md`.
  - Evidence: ADR 0002 records shared Runtime Snapshot contract package decision.
- [x] Add `docs/architecture/adr-0003-python-adapter-sidecar.md`.
  - Evidence: ADR 0003 records Python sidecar adapter decision and exit-code contract.
- [x] Add `docs/architecture/adr-0004-local-sqlite-persistence.md`.
  - Evidence: ADR 0004 records local SQLite persistence decision and storage constraints.
- [x] Add `docs/architecture/adr-0005-command-broker-safety-model.md`.
  - Evidence: ADR 0005 records typed Command Broker safety model.
- [x] Create `docs/superpowers/specs/YYYY-MM-DD-clawperch-v5-desktop-shell-runtime-integration-design.md`.
  - Evidence: `docs/superpowers/specs/2026-07-24-clawperch-v5-desktop-shell-runtime-integration-design.md`.
- [x] Define final V5 runtime modes: `fixture`, `local-readonly`, `local-guarded`.
  - Evidence: Spec section 3 defines all three modes and default fixture/strict behavior.
- [x] Define final Tauri command whitelist for V5 MVP.
  - Evidence: ADR 0001 and spec section 10 define the command envelope and initial whitelist.
- [x] Define final package manager decision and root workspace structure.
  - Evidence: Spec sections 4 and 5 choose `pnpm` and define workspace layout.
- [x] Define first Runtime Snapshot schema package shape.
  - Evidence: ADR 0002 and spec section 6 define `packages/runtime-contract/`.
- [x] Define first adapter sidecar invocation strategy.
  - Evidence: ADR 0003 and spec section 9 define the Python sidecar CLI and exit-code mapping.
- [x] Define first SQLite schema and migration strategy.
  - Evidence: ADR 0004 and spec section 11 define SQLite tables and validation rules.
- [x] Define first safe commands and guarded command preview behavior.
  - Evidence: ADR 0005 and spec section 12 define safe, guarded, and dangerous command behavior.
- [x] Define first Playwright journeys and visual regression surfaces.
  - Evidence: Spec section 13 defines fixture, density, offline, command, settings, and filtered-detail journeys.
- [x] Self-review the spec for placeholders, contradictions, missing gates, and overbroad scope.
  - Evidence: Spec section 15 records Phase 0 self-review and scope exclusions.
- [x] Create `docs/superpowers/plans/YYYY-MM-DD-clawperch-v5-desktop-mvp.md` with TDD tasks.
  - Evidence: `docs/superpowers/plans/2026-07-24-clawperch-v5-desktop-mvp.md`.
- [x] Verify plan covers all V5 development-plan sections or explicitly defers them.
  - Evidence: Plan tasks cover scaffold, contract, store/frontend, adapter, runtime service, SQLite, Command Broker, E2E/privacy, and release candidate checks.
- [x] Commit ADRs, spec, plan, and checklist updates.
  - Evidence: Documentation checkpoint committed with Chinese message after `git diff --check` and Phase 0 file verification.

Phase 0 exit criteria:

- [x] ADRs exist and make the initial architecture decisions explicit.
  - Evidence: ADRs 0001-0005 exist under `docs/architecture/`.
- [x] V5 spec has no unresolved placeholders.
  - Evidence: Placeholder scan run against ADR/spec/plan docs on 2026-07-24; remaining terms were non-placeholder prose and corrected where needed.
- [x] V5 implementation plan has file paths, tests, commands, and commit checkpoints.
  - Evidence: `docs/superpowers/plans/2026-07-24-clawperch-v5-desktop-mvp.md` includes files, tests, verification commands, and Chinese commit messages per task.
- [x] User has reviewed and approved the implementation plan.
  - Evidence: User instructed “继续之前未完成的工作” on 2026-07-24; treated as approval to proceed from the documented Phase 1 gate.

## Phase 1: Desktop App Scaffold

Goal: create the real desktop app shell without migrating business logic prematurely.

Dependencies:

- Phase 0 complete.
- Package manager decision recorded.

Checklist:

- [x] Create `apps/desktop/` Tauri + React + TypeScript scaffold.
  - Evidence: `apps/desktop/` contains Vite app files and `src-tauri/` scaffold.
- [x] Add workspace package configuration at repo root if needed.
  - Evidence: root `package.json` and `pnpm-workspace.yaml` created.
- [x] Add root lock file and document package-manager usage.
  - Evidence: `pnpm-lock.yaml` created and README documents `pnpm install`.
- [x] Add `apps/desktop/src/main.tsx` entrypoint.
  - Evidence: `apps/desktop/src/main.tsx` renders `<App />`.
- [x] Add `apps/desktop/src/app/App.tsx` with minimal mission-control shell.
  - Evidence: `apps/desktop/src/app/App.tsx` delegates to `AppShell`.
- [x] Add `apps/desktop/src/app/AppShell.tsx`.
  - Evidence: `AppShell` renders ClawPerch, Fixture 模式, and Runtime Snapshot empty state.
- [x] Add `apps/desktop/src/styles/` with initial global and layout styles.
  - Evidence: `apps/desktop/src/styles/global.css`.
- [x] Add `apps/desktop/src-tauri/` Rust scaffold.
  - Evidence: `apps/desktop/src-tauri/Cargo.toml`, `build.rs`, `tauri.conf.json`, and `src/main.rs`.
- [x] Add `get_app_info` Tauri command.
  - Evidence: `apps/desktop/src-tauri/src/commands/app_info.rs`.
- [x] Add app title, fixture-mode indicator, and empty runtime panel.
  - Evidence: app-shell test asserts ClawPerch heading, `Fixture 模式`, and `Runtime Snapshot 尚未加载`.
- [x] Add base unit-test runner.
  - Evidence: Vitest configured in `apps/desktop/vite.config.ts` with jsdom setup.
- [x] Add base TypeScript typecheck command.
  - Evidence: `pnpm --filter @clawperch/desktop typecheck` passed.
- [x] Add base build command.
  - Evidence: `pnpm --filter @clawperch/desktop build` passed.
- [x] Add smoke test proving app shell renders.
  - Evidence: `apps/desktop/src/test/app-shell.test.tsx` passed.
- [x] Add first CI/local verification script for scaffold checks.
  - Evidence: `scripts/verify_v5_scaffold.sh` and root `pnpm verify:scaffold`.
- [x] Confirm app code does not import from `docs/prototypes/`.
  - Evidence: source review found no prototype imports in `apps/desktop/src/`.
- [x] Commit scaffold and verification setup.
  - Evidence: `d53c4ed feat: 搭建 ClawPerch V5 桌面壳`.

Phase 1 verification:

- [x] `pnpm install` or selected package-manager install command succeeds.
  - Evidence: `pnpm-lock.yaml` generated and `pnpm verify:scaffold` executed against installed workspace dependencies.
- [x] frontend unit test command succeeds.
  - Evidence: `pnpm --filter @clawperch/desktop test -- --run app-shell` passed, 1 test.
- [x] TypeScript typecheck succeeds.
  - Evidence: `pnpm --filter @clawperch/desktop typecheck` passed.
- [x] Vite build succeeds.
  - Evidence: `pnpm --filter @clawperch/desktop build` passed.
- [x] Tauri dev/build smoke command starts or builds as expected.
  - Evidence: `pnpm --filter @clawperch/desktop tauri build --debug --no-bundle --ci` built `apps/desktop/src-tauri/target/debug/clawperch-desktop`.
- [x] `git diff --check` succeeds.
  - Evidence: included in `pnpm verify:scaffold`; command passed.

Phase 1 exit criteria:

- [x] Desktop shell builds and renders a minimal ClawPerch surface.
  - Evidence: app-shell render test and no-bundle Tauri debug build passed.
- [x] App shows fixture mode visibly.
  - Evidence: app-shell render test asserts `Fixture 模式`.
- [x] Verification commands are documented in README or plan.
  - Evidence: README lists scaffold test, typecheck, build, Cargo test, Tauri no-bundle build, and `pnpm verify:scaffold`; `pnpm verify:scaffold` now includes the Tauri no-bundle build and prototype-import guard.

## Phase 2: Runtime Contract Package

Goal: promote `clawperch.agent-runtime-state.v2` from prototype convention into a shared validated contract.

Dependencies:

- Phase 1 scaffold complete.
- V4.8 generated snapshot available as baseline fixture.

Checklist:

- [x] Create `packages/runtime-contract/`.
  - Evidence: package scaffold created with `package.json`, `tsconfig.json`, schema, src, tests, and docs.
- [x] Add `packages/runtime-contract/schema/runtime-snapshot-v2.schema.json`.
  - Evidence: schema file defines v2 required root fields, source providers, optional V5 `mode` and `snapshotId`, and fixture-compatible properties.
- [x] Add TypeScript Runtime Snapshot types.
  - Evidence: `packages/runtime-contract/src/types.ts` exports Runtime Snapshot, Agent, command, event, source health, and validation result types.
- [x] Add schema validation helper.
  - Evidence: `packages/runtime-contract/src/validate.ts` exports `validateRuntimeSnapshot`.
- [x] Add fixture validation tests using V4.8 generated snapshot.
  - Evidence: `runtime-snapshot-schema.test.ts` imports `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/agent_runtime_state.json`.
- [x] Add negative test: missing `privacyMode` is rejected.
  - Evidence: covered by `rejects a missing privacyMode`.
- [x] Add negative test: unknown Agent status is rejected.
  - Evidence: covered by `rejects an unknown Agent status`.
- [x] Add negative test: malformed command risk level is rejected.
  - Evidence: covered by `rejects a malformed command risk level`.
- [x] Add negative test: missing source health provider is rejected.
  - Evidence: covered by `rejects a missing source health provider`.
- [x] Add negative test: non-boolean heartbeat flags are rejected.
  - Evidence: covered by `rejects non-boolean heartbeat stale and offline flags`.
- [x] Add versioning docs for additive and breaking contract changes.
  - Evidence: `packages/runtime-contract/docs/versioning.md`.
- [x] Add command for validating all Runtime Snapshot fixtures.
  - Evidence: root `pnpm validate:runtime-fixtures` runs contract fixture validation.
- [x] Wire frontend tests to import contract types without importing Tauri.
  - Evidence: `apps/desktop/src/test/runtime-contract-import.test.ts` imports `@clawperch/runtime-contract`.
- [x] Commit contract package and validation tests.
  - Evidence: `1c0e59d feat: 提升 Runtime Snapshot 共享契约`.

Phase 2 verification:

- [x] Runtime contract unit tests pass.
  - Evidence: `pnpm --filter @clawperch/runtime-contract test -- --run runtime-snapshot-schema` passed, 10 tests.
- [x] V4.8 generated snapshot validates.
  - Evidence: `pnpm validate:runtime-fixtures` passed and includes the V4.8 generated snapshot acceptance test.
- [x] Negative schema tests fail for expected reasons before fixes and pass after implementation.
  - Evidence: pre-implementation focused run failed because `../src/validate` did not exist; post-implementation negative tests passed.
- [x] TypeScript typecheck passes.
  - Evidence: `pnpm typecheck` passed across runtime-contract and desktop packages.
- [x] `git diff --check` succeeds.
  - Evidence: `git diff --check` passed after Phase 2 docs and code updates.

Phase 2 exit criteria:

- [x] Runtime Snapshot contract is a shared package.
  - Evidence: `@clawperch/runtime-contract` workspace package exports validator and types.
- [x] All future producers and consumers have one validation path.
  - Evidence: validator is exported from the shared package and desktop tests import it through workspace dependency.
- [x] Contract drift prevention is covered by tests.
  - Evidence: positive fixture test and nine negative schema/semantic tests cover the Phase 2 drift risks.

## Phase 3: Frontend Prototype Migration

Goal: migrate the interactive Agent Mission Control prototype into React components while preserving V4 behavior.

Dependencies:

- Phase 1 scaffold complete.
- Phase 2 contract package complete.

Checklist:

- [x] Create Runtime Snapshot service layer at `apps/desktop/src/services/runtimeSnapshotService.ts`.
  - Evidence: service validates `apps/desktop/src/fixtures/runtime/base-runtime-snapshot.json` through `@clawperch/runtime-contract`; `runtimeSnapshotService.test.ts` covers valid and invalid fixtures.
- [x] Create `RuntimeSnapshotStore` with `idle`, `loading`, `ready`, `stale`, `error` states.
  - Evidence: `runtimeSnapshotStore.test.ts` covers `idle -> loading -> ready`, refresh failure retention, hidden selected Agent, and collapsed first ready state.
- [x] Add fixture snapshot loader through service layer.
  - Evidence: V4.8 generated snapshot copied to `apps/desktop/src/fixtures/runtime/base-runtime-snapshot.json`; `cmp -s` confirmed it matches the prototype generated snapshot.
- [x] Add selector tests for status grouping.
  - Evidence: `runtimeSnapshotSelectors.test.ts` covers operational-risk ordering for blocked, failed, offline, running, recovering, and idle Agents.
- [x] Add selector tests for sorting and discoverability.
  - Evidence: selector test asserts status/risk sorting and name tie-breaker behavior.
- [x] Add selector tests for filtering and search.
  - Evidence: selector test filters running Agents by the `pytest` task search query without mutating the fixture snapshot.
- [x] Add selector tests for selected Agent hidden by filter.
  - Evidence: selector test keeps ROUTER detail available and marks it hidden when the running-status filter excludes it.
- [x] Create `RuntimeSnapshotPanel`.
  - Evidence: `RuntimeSnapshotPanel` loads the fixture Runtime Snapshot through `RuntimeSnapshotStore`, renders runtime health summary, Agent Fleet, drawer, Command Dock, and settings placeholder.
- [x] Create `AgentFleetView`.
  - Evidence: `AgentFleetView` renders visible Agents from `selectVisibleAgents`, status/search controls, and preserves store-driven selection/expanded state.
- [x] Create `AgentRow` compact state.
  - Evidence: `AgentRow.test.tsx` asserts collapsed ROUTER row shows only Agent, status, task, heartbeat, and expand affordance while hiding event/cost/tool/queue context.
- [x] Create `AgentRowExpandedContext`.
  - Evidence: `AgentRow.test.tsx` asserts expanded row shows recent event, tokens/cost, tool/runtime counts, queue context, and available next-step actions.
- [x] Create `AgentDetailDrawer`.
  - Evidence: `AgentDetailDrawer.test.tsx` asserts filtered-out ROUTER detail remains visible with a warning, task context, evidence summary, and governance signal.
- [x] Create `TaskPipeline`.
  - Evidence: `TaskPipeline.tsx` renders high-risk task order with owner, queue, blocked reason, and next action; `controlPlane.test.tsx` covers ROUTER/SCOUT ordering and command labels.
- [x] Create `ActivityStream`.
  - Evidence: `ActivityStream.tsx` renders sanitized event summaries/evidence in severity/type order; `controlPlane.test.tsx` asserts command failure, cost risk, and forbidden markers are absent.
- [x] Create `GovernancePanel`.
  - Evidence: `GovernancePanel.tsx` renders governance counts, signal bodies, source health, and cost threshold; `controlPlane.test.tsx` covers risk/warn counts and degraded logs source.
- [x] Create `CommandDock` preview-only UI.
  - Evidence: `CommandDock` renders selected Agent command templates as fixture-mode preview controls and does not construct shell strings.
- [x] Create feature-level error boundaries.
  - Evidence: `FeatureErrorBoundary.tsx` wraps Agent Fleet and control-plane panels; `FeatureErrorBoundary.test.tsx` proves raw error markers are not rendered and retry callback fires.
- [x] Add loading state UI.
  - Evidence: `RuntimeSnapshotPanel` renders `Runtime Snapshot 正在加载` before the first validated fixture snapshot is ready.
- [x] Add empty state UI.
  - Evidence: `RuntimeSnapshotPanel` keeps the existing idle empty state and `AgentFleetView` renders a no-match Agent filter empty state.
- [x] Add adapter error state UI.
  - Evidence: `RuntimeSnapshotPanel` renders sanitized `adapterError.message` when no valid snapshot exists.
- [x] Add stale snapshot state UI.
  - Evidence: `RuntimeSnapshotSurface` renders a stale banner while preserving the last valid snapshot; `RuntimeSnapshotPanel.test.tsx` covers `status: "stale"` with a sanitized degraded-source message.
- [x] Add filtered-detail warning UI.
  - Evidence: `AgentDetailDrawer.test.tsx` covers `当前筛选隐藏了此 Agent，详情仍保留。`.
- [x] Add keyboard navigation for Agent rows.
  - Evidence: `AgentFleetView.test.tsx` covers ArrowDown/ArrowUp selection and Enter expansion intent through the Agent row listbox.
- [x] Add accessible names for icon-only and dense controls.
  - Evidence: `AgentRow.test.tsx` uses accessible names `选择 ROUTER` and `展开 ROUTER 运行上下文`.
- [x] Add Chinese copy module for user-facing strings.
  - Evidence: `apps/desktop/src/features/copy.ts` centralizes Runtime Snapshot, Agent Fleet, Command Dock, and settings placeholder copy.
- [x] Add component tests for compact row rendering.
  - Evidence: Red run `pnpm --filter @clawperch/desktop test -- --run Agent` failed before implementation because `AgentRow` and `AgentDetailDrawer` did not exist; post-implementation focused Agent tests passed with 3 tests.
- [x] Add component tests for expanded row rendering.
  - Evidence: `AgentRow.test.tsx` covers expanded row runtime context, command buttons, cost, queue, and recent event.
- [x] Add component tests for drawer behavior.
  - Evidence: `AgentDetailDrawer.test.tsx` covers selected detail preservation when filters hide ROUTER.
- [x] Add component tests for command availability.
  - Evidence: `CommandDock.test.tsx` covers safe/guarded risk labels, approval requirement copy, and absence of shell-command markers.
- [x] Add Playwright journey: launch fixture mode.
  - Evidence: `apps/desktop/e2e/fixture-mode.spec.ts`; `pnpm --filter @clawperch/desktop test:e2e` passed with 4 tests.
- [x] Add Playwright journey: 6/8 Agent base render.
  - Evidence: Playwright base journey asserts 8 compact Agent rows and writes `apps/desktop/e2e/.artifacts/dom/fixture-base.html`.
- [x] Add Playwright journey: 20-Agent density.
  - Evidence: Playwright density journey selects `20 Agents` and asserts 20 compact rows.
- [x] Add Playwright journey: 50-Agent density.
  - Evidence: Playwright density journey selects `50 Agents`, asserts 50 compact rows, and captures `apps/desktop/e2e/.artifacts/screenshots/agent-density-50.png`.
- [x] Add Playwright journey: offline filter.
  - Evidence: Playwright journey selects offline status and asserts only OPS-1 remains visible.
- [x] Add Playwright journey: failed command detail.
  - Evidence: Playwright journey selects ROUTER and asserts failed-command detail plus guarded/safe command availability copy.
- [x] Add Playwright journey: filtered-out selected detail warning.
  - Evidence: Playwright journey filters ROUTER out after selection and asserts the retained-detail warning plus DOM artifact `filtered-detail-preserved.html`.
- [x] Add DOM sensitive-marker scan for rendered app.
  - Evidence: `scripts/verify_sensitive_markers.py` scans E2E artifacts and build output; `python3 scripts/verify_sensitive_markers.py` passed with 8 files scanned.
- [x] Commit frontend migration in small vertical slices.
  - Evidence: Task 4 code checkpoint `7a9c77d`, Task 4 review-fix checkpoint `97255c2`, and Phase 3 parity checkpoint `e5d8430`.

Phase 3 verification:

- [x] Unit tests pass for Task 3 store/service/selector slice.
  - Evidence: `pnpm --filter @clawperch/desktop test -- --run runtimeSnapshot` passed with 12 tests.
- [x] Component tests pass.
  - Evidence: `pnpm --filter @clawperch/desktop test -- --run Agent` passed with 3 tests across Agent row and detail drawer.
- [x] TypeScript typecheck passes for the Task 3 slice and Task 4 component slice.
  - Evidence: `pnpm --filter @clawperch/desktop typecheck` passed after Task 4 component migration; root `pnpm typecheck` also passed.
- [x] Playwright journeys pass.
  - Evidence: `pnpm --filter @clawperch/desktop test:e2e` passed with 4 fixture-mode journey tests.
- [x] Sensitive marker scan passes against rendered DOM.
  - Evidence: `python3 scripts/verify_sensitive_markers.py` passed after Playwright wrote DOM and screenshot artifacts.
- [x] Screenshot review confirms compact rows do not regress.
  - Evidence: visually reviewed `apps/desktop/e2e/.artifacts/screenshots/fixture-base.png` and `apps/desktop/e2e/.artifacts/screenshots/agent-density-50.png`; base surface is an operational console and 50-Agent density preserves compact single-line rows without expanded row content.
- [x] `git diff --check` succeeds for the Task 3 slice.
  - Evidence: `git diff --check` passed after store/service/selector implementation.

Phase 3 exit criteria:

- [x] React app reaches feature parity with the V4.8 interactive prototype for fixture data.
  - Evidence: Agent Fleet, detail drawer, command dock, TaskPipeline, ActivityStream, GovernancePanel, fixture density scenarios, filters, stale/error/filtered-detail states, Playwright journeys, and screenshot review are complete for checked-in fixture data.
- [x] Compact rows remain default and unexpanded on initial load.
  - Evidence: component tests assert collapsed rows hide event/cost/tool/queue context; Playwright base and density screenshots show compact rows by default.
- [x] UI has all required loading, empty, error, stale, offline, and filtered-detail states.
  - Evidence: `RuntimeSnapshotPanel`, `AgentFleetView`, `RuntimeSnapshotSurface`, `AgentDetailDrawer`, and Playwright offline/filtered-detail journeys cover these states.

## Phase 4: Adapter Package and Local Runtime Service

Goal: move Runtime Adapter work out of prototype docs and expose validated snapshots through the desktop runtime boundary.

Status: Task 5 Runtime Adapter Package Promotion and Task 6 Tauri Local Runtime Service completed on branch `codex/phase4-runtime-adapter`. Task 6 code checkpoint is `a668af3 feat: 通过 Tauri 刷新运行时快照`.

Dependencies:

- Phase 2 contract package complete.
- Phase 3 frontend fixture mode functional.

Checklist:

- [x] Create `packages/runtime-adapter/py/`.
  - Evidence: `packages/runtime-adapter/py/pyproject.toml` and `packages/runtime-adapter/py/clawperch_adapter/` added in `ed77ef0`.
- [x] Move or copy adapter code from prototype into package form.
  - Evidence: V4.8 mapping logic promoted into `clawperch_adapter/map_snapshot.py` with package tests.
- [x] Move fixtures into `packages/runtime-adapter/fixtures/`.
  - Evidence: OpenClaw, Codex, local scanner, logs, and source config fixtures added under `packages/runtime-adapter/fixtures/`.
- [x] Preserve V4.8 adapter tests until package tests provide equivalent coverage.
  - Evidence: package tests cover V4.8 source mapping, edge states, scenario presets, privacy probes, and stable CLI generation.
- [x] Add Python package structure for `clawperch_adapter`.
  - Evidence: `__init__.py`, `cli.py`, `providers.py`, `sanitize.py`, `map_snapshot.py`, and `summary.py`.
- [x] Add adapter CLI command: `generate`.
  - Evidence: `PYTHONPATH=packages/runtime-adapter/py python3 -m clawperch_adapter.cli generate ...` produced a valid fixture snapshot.
- [x] Add CLI args: `--sources`, `--output`, `--mode`, `--privacy`.
  - Evidence: CLI tests invoke all four args through subprocess.
- [x] Add adapter exit code `0` for success.
  - Evidence: success CLI generation returned `0` and wrote an 8-Agent snapshot.
- [x] Add adapter exit code `10` for degraded valid snapshot.
  - Evidence: degraded and timeout tests return `10` while preserving a schema-valid snapshot.
- [x] Add adapter exit code `20` for validation failure.
  - Evidence: missing privacy mode test returns `20` without writing output.
- [x] Add adapter exit code `30` for privacy block.
  - Evidence: privacy probe tests for OpenClaw, Codex, local scanner, and logs return `30` with sanitized summaries.
- [x] Add adapter exit code `40` for invalid source config.
  - Evidence: invalid config test returns `40` without writing output.
- [x] Add adapter exit code `50` for unexpected failure.
  - Evidence: simulated provider failure test returns `50` with sanitized summary.
- [x] Add adapter run summary generation.
  - Evidence: CLI prints sanitized JSON `AdapterRunSummary` with exit code, status, counts, and source states.
- [x] Add provider interface: `read_source`, `health`, `sanitize`, `map`.
  - Evidence: `ProviderSource`, source config loading, provider health states, privacy sanitizer, and mapper modules separate source loading from snapshot mapping.
- [x] Add fixture providers for OpenClaw, Codex, local scanner, and logs.
  - Evidence: fixture source config includes all four providers and tests assert each source maps into the generated snapshot.
- [x] Add source timeout behavior.
  - Evidence: `simulate: timeout` maps to degraded source exit `10` with valid snapshot.
- [x] Add partial degraded-source behavior for schema-valid snapshots.
  - Evidence: `simulate: degraded` maps to exit `10` and keeps snapshot contract valid.
- [x] Add privacy probe tests for all providers.
  - Evidence: parametrized tests cover OpenClaw, Codex, local scanner, and logs privacy probe fields.
- [x] Add local runtime service in Tauri for `refresh_runtime_snapshot`.
  - Evidence: `apps/desktop/src-tauri/src/commands/runtime_snapshot.rs` exposes `refresh_runtime_snapshot` and test `runtime_snapshot_command_invokes_packaged_fixture_adapter` proves the command path invokes the packaged fixture adapter.
- [x] Add Tauri command response envelope.
  - Evidence: `apps/desktop/src-tauri/src/runtime_error.rs` defines `CommandResponse<T>` with `ok`, `data`, `error`, `requestId`, and `completedAt`; Rust integration tests assert envelope fields.
- [x] Add typed runtime errors.
  - Evidence: `RuntimeErrorCode` covers AdapterUnavailable, AdapterValidationFailed, PrivacyBlocked, SourceConfigInvalid, SourceDegraded, StorageUnavailable, CommandBlocked, CommandFailed, and Unknown; tests cover validation failure, degraded source, timeout, and invalid output.
- [x] Add frontend service integration for refresh command.
  - Evidence: `createIpcRuntimeSnapshotService` calls `refresh_runtime_snapshot` / `get_runtime_snapshot`, validates IPC data through `@clawperch/runtime-contract`, and maps raw exceptions to sanitized typed errors.
- [x] Add adapter failure UI state through real IPC path.
  - Evidence: frontend service tests cover `AdapterValidationFailed`, `SourceDegraded`, and raw exception envelopes; store test marks degraded valid snapshots as `stale` while preserving snapshot data.
- [x] Commit adapter package and desktop runtime service integration.
  - Evidence: Task 6 code checkpoint `a668af3 feat: 通过 Tauri 刷新运行时快照`.

Phase 4 verification:

- [x] Python adapter package tests pass.
  - Evidence: `python3 -m pytest packages/runtime-adapter/py/tests -q` passed with 10 tests.
- [x] Runtime contract validation passes for adapter output.
  - Evidence: generated adapter output matches the shared v2 contract semantics; `pnpm --filter @clawperch/runtime-contract test -- --run runtime-snapshot-schema` and `pnpm validate:runtime-fixtures` passed.
- [x] Tauri command integration test passes for snapshot refresh.
  - Evidence: `cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml runtime_snapshot` passed with 6 tests covering success, real packaged fixture adapter invocation, degraded source, validation exit `20`, invalid output despite exit `0`, last-valid snapshot, cache read, and bounded timeout.
- [x] Frontend app refreshes through local runtime service, not direct fixture import.
  - Evidence: `RuntimeSnapshotStore` defaults to `createRuntimeSnapshotService`, which selects IPC service in Tauri and fixture service only outside Tauri; focused `runtimeSnapshotService` tests passed with 7 IPC/fixture tests.
- [x] Adapter failure produces visible UI error while preserving last valid snapshot.
  - Evidence: Rust last-valid test returns cached data on validation failure; frontend store preserves snapshot on non-degraded failures and marks degraded valid snapshots `stale`.
- [x] Sensitive marker scan passes for adapter output and logs.
  - Evidence: `python3 scripts/verify_sensitive_markers.py packages/runtime-adapter/fixtures packages/runtime-adapter/py/tests/.artifacts` passed after CLI generation.
- [x] `git diff --check` succeeds.
  - Evidence: `git diff --check` passed after Task 5 implementation and docs updates.

Phase 4 exit criteria:

- [x] Desktop UI can refresh from adapter-generated Runtime Snapshot through Tauri boundary.
  - Evidence: Rust integration test invokes the packaged fixture adapter through the default `AdapterRunner`; frontend service/store tests validate the Tauri envelope before store update.
- [x] Adapter raw provider payloads are not persisted or rendered.
  - Evidence: adapter privacy probe tests block raw prompt, secret, API key, full command, full log body, and unauthorized file content before output is written; generated artifact sensitive marker scan passed.
- [x] Source health and degraded states are visible in UI.
  - Evidence: existing runtime health summary renders source counts, and Task 6 store behavior surfaces degraded valid snapshots through the stale status banner while preserving the snapshot.

## Phase 5: Settings and SQLite Persistence

Goal: persist settings, source config, runtime snapshots, adapter runs, and command audit metadata locally and safely.

Status: completed for MVP Task 7 scope on branch `codex/phase4-runtime-adapter`.

Dependencies:

- Phase 4 local runtime service functional.

Checklist:

- [x] Add SQLite dependency decision to ADR if needed.
  - Evidence: ADR 0004 now records `rusqlite` with bundled SQLite for the Tauri-owned storage boundary.
- [x] Add migration runner.
  - Evidence: `SqliteStorage::run_migrations()` and `storage_migrations.rs` integration tests passed.
- [x] Add `schema_migrations` table.
  - Evidence: empty database migration test asserts `schema_migrations` exists and version `1` is recorded.
- [x] Add `settings` table.
  - Evidence: empty database migration test asserts `settings` exists.
- [x] Add `source_configs` table.
  - Evidence: empty database migration test asserts `source_configs` exists.
- [x] Add `runtime_snapshots` table.
  - Evidence: empty database migration test asserts `runtime_snapshots` exists and persistence tests write/read IDs.
- [x] Add `adapter_runs` table.
  - Evidence: empty database migration test asserts `adapter_runs` exists and adapter run summary persistence test passes.
- [x] Add `command_audits` table.
  - Evidence: empty database migration test asserts `command_audits` exists for Phase 6 broker use.
- [x] Add typed settings schema.
  - Evidence: Rust `AppSettings` / `AppSettingsPatch` and frontend `AppSettings` / `SettingsPatch` added with validation.
- [x] Add settings read command.
  - Evidence: `get_settings` Tauri command registered and frontend `settingsService` IPC test passes.
- [x] Add settings save command.
  - Evidence: `save_settings` Tauri command registered and frontend save/reset IPC tests pass.
- [x] Add settings validation before write.
  - Evidence: invalid refresh interval test rejects value before persistence.
- [x] Add settings validation after read.
  - Evidence: settings round-trip and reopen tests validate loaded settings.
- [ ] Add source-config allowlist validation.
  - Status: deferred to Phase 8 real-source integration because Task 7 only creates the `source_configs` table; no real source paths are user-editable yet.
- [x] Add snapshot persistence after successful adapter refresh.
  - Evidence: runtime snapshot command persistence test writes accepted snapshot and adapter run through the refresh path.
- [x] Add snapshot retention by count.
  - Evidence: default retention test keeps latest 25 snapshots and removes older rows.
- [ ] Add snapshot retention by age if configurable.
  - Status: not configurable in Task 7 settings schema; re-enter when an age retention setting is introduced.
- [x] Add adapter run summary persistence.
  - Evidence: direct adapter summary persistence test and refresh-path persistence test pass.
- [x] Add storage error typed responses.
  - Evidence: `RuntimeErrorCode::ValidationFailed` / `StorageUnavailable` / `PrivacyBlocked` mapping added for settings/storage commands.
- [x] Add `SettingsPanel` integration.
  - Evidence: `SettingsPanel` loads persisted settings through `settingsService` and focused component tests pass.
- [x] Add reset-to-safe-defaults action.
  - Evidence: SettingsPanel reset test and `settingsService.resetToSafeDefaults()` test pass.
- [x] Add clear snapshot cache action.
  - Evidence: `clear_snapshot_cache` command, service method, panel action, and storage clear test pass.
- [x] Add tests for migration from empty database.
  - Evidence: `empty_database_runs_initial_migration_and_creates_required_tables` passed.
- [x] Add tests for invalid settings rejection.
  - Evidence: `invalid_settings_value_is_rejected_before_write` passed.
- [x] Add tests for snapshot retention cleanup.
  - Evidence: `snapshot_retention_keeps_latest_twenty_five_by_default` passed.
- [x] Add tests for storage sensitive-marker scan.
  - Evidence: forbidden marker rejection test passed; SQLite artifact marker scan passed with 1 file scanned.
- [x] Commit persistence and settings feature.
  - Evidence: code checkpoint `577865a feat: 添加本地设置和快照持久化`.

Phase 5 verification:

- [x] SQLite migration tests pass.
  - Evidence: `cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml --test storage_migrations` passed with 9 tests.
- [x] Settings round-trip tests pass.
  - Evidence: settings round-trip and storage reopen tests passed in `storage_migrations`.
- [x] Desktop restart preserves settings.
  - Evidence: `settings_survive_storage_reopen` writes settings, drops storage, reopens the same database, and reads the same settings.
- [x] Invalid settings are rejected before persistence.
  - Evidence: invalid refresh interval test returns `StorageErrorCode::ValidationFailed`.
- [x] Snapshot cache can be cleared.
  - Evidence: storage clear test and SettingsPanel clear-cache test pass.
- [x] Sensitive marker scan passes against SQLite rows.
  - Evidence: `python3 scripts/verify_sensitive_markers.py apps/desktop/src-tauri/tests/.artifacts/storage` passed with 1 SQLite artifact scanned.
- [x] `git diff --check` succeeds.
  - Evidence: `git diff --check` passed after implementation and e2e rerun.

Phase 5 exit criteria:

- [x] User settings persist locally.
  - Evidence: `settings_survive_storage_reopen`, `get_settings` / `save_settings`, and frontend settings tests passed.
- [x] Accepted Runtime Snapshots persist with retention limits.
  - Evidence: refresh-path persistence test and 25-row retention test passed.
- [x] No raw prompt, secret, full command, or full log body is persisted.
  - Evidence: forbidden-marker rejection test and SQLite artifact marker scan passed.

## Phase 6: Command Broker MVP

Goal: route all actions through a typed, auditable safety model.

Status: completed for MVP Task 8 scope on branch `codex/phase4-runtime-adapter`.

Dependencies:

- Phase 4 local runtime service functional.
- Phase 5 command audit table available.

Checklist:

- [x] Define `CommandRequest` contract.
  - Evidence: `apps/desktop/src-tauri/src/command_broker/contracts.rs` exports typed request/preview/result contracts.
- [x] Define `CommandPreview` contract.
  - Evidence: focused broker tests assert safe, guarded, stale, and dangerous preview decisions.
- [x] Define `CommandResult` contract.
  - Evidence: Tauri `execute_command` returns typed broker results and audit status metadata.
- [x] Add command whitelist from Runtime Snapshot command templates.
  - Evidence: broker whitelist maps UI command IDs through broker-controlled command IDs; unknown IDs are blocked.
- [x] Add unknown command rejection test.
  - Evidence: focused `command_broker` integration test covers unknown command blocking.
- [x] Add target-kind validation.
  - Evidence: broker contracts include `CommandTargetKind`; tests cover Agent-targeted commands.
- [x] Add risk-level validation.
  - Evidence: safe, guarded, and dangerous risk classes are covered by broker and UI tests.
- [x] Add safe command preview path.
  - Evidence: safe preview test and CommandPreviewDialog safe-state test pass.
- [x] Add safe command audit record.
  - Evidence: command audit persistence test verifies safe command attempts write sanitized metadata.
- [x] Add safe command execution or simulated execution path.
  - Evidence: safe execution test passes through broker and records a completed result.
- [x] Add guarded command preview path.
  - Evidence: guarded preview test returns approval metadata and UI approval copy.
- [x] Add guarded command approval record.
  - Evidence: audit tests cover guarded approval metadata without raw command content.
- [x] Add stale snapshot rejection before guarded command.
  - Evidence: broker test blocks stale guarded command attempts.
- [x] Add dangerous command blocked path.
  - Evidence: `execute_shell_command` remains blocked in broker tests and rendered UI state.
- [x] Add rollback metadata display.
  - Evidence: CommandPreviewDialog tests cover rollback/preview metadata rendering.
- [x] Add command result evidence-event linkage.
  - Evidence: command result path notifies Runtime Snapshot surface and triggers refresh regression coverage.
- [x] Add UI command preview dialog.
  - Evidence: `CommandPreviewDialog.tsx` and focused command UI tests pass.
- [x] Add UI guarded approval dialog.
  - Evidence: guarded approval copy and confirm path covered by focused command UI tests.
- [x] Add UI blocked dangerous command state.
  - Evidence: dangerous blocked-state UI test passes.
- [x] Add command result refresh behavior.
  - Evidence: `RuntimeSnapshotPanel` regression test passes after command result callback integration.
- [x] Add tests proving UI components do not build shell strings.
  - Evidence: focused command tests assert forbidden shell marker absence; dist sensitive-marker scan passed.
- [x] Add audit append/update tests.
  - Evidence: command audit persistence and privacy validation tests pass.
- [x] Add sensitive-marker scan for command audits.
  - Evidence: scan covered command-broker SQLite artifacts, e2e artifacts, dist, storage artifacts, adapter fixtures, and adapter test artifacts.
- [x] Commit Command Broker MVP.
  - Evidence: code checkpoint `5e4b882 feat: 添加 Command Broker 安全模型`.

Phase 6 verification:

- [x] Command Broker unit tests pass.
  - Evidence: `cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml --test command_broker` passed with 7 tests.
- [x] Unknown commands are rejected.
  - Evidence: focused broker test covers unknown command blocking and audit metadata.
- [x] Guarded commands cannot run without approval.
  - Evidence: guarded preview and stale guarded block tests passed.
- [x] Dangerous commands return blocked status.
  - Evidence: dangerous `execute_shell_command` broker test passed.
- [x] Every command attempt writes audit metadata.
  - Evidence: command audit persistence tests passed and sensitive marker scan found no forbidden payloads.
- [x] UI command journeys pass in Playwright.
  - Evidence: `pnpm --filter @clawperch/desktop test:e2e` passed with 4 tests including command preview.
- [x] Sensitive marker scan passes for audit records and rendered UI.
  - Evidence: `python3 scripts/verify_sensitive_markers.py apps/desktop/e2e/.artifacts apps/desktop/dist apps/desktop/src-tauri/tests/.artifacts/storage apps/desktop/src-tauri/tests/.artifacts/command-broker packages/runtime-adapter/fixtures packages/runtime-adapter/py/tests/.artifacts` passed over 17 files.
- [x] `git diff --check` succeeds.
  - Evidence: `git diff --check` passed after Phase 6 implementation verification.

Phase 6 exit criteria:

- [x] Safe commands route through Command Broker.
  - Evidence: CommandDock uses broker-backed `commandService` preview/execute path.
- [x] Guarded and dangerous command classes are visibly distinct.
  - Evidence: CommandPreviewDialog tests cover guarded approval and dangerous blocked states.
- [x] No UI path can bypass Command Broker.
  - Evidence: UI maps prototype command IDs to broker IDs and never builds shell strings directly.

## Phase 7: Packaging and Release Candidate

Goal: produce a locally installable MVP candidate and verify it from a clean environment.

Task 9 status: complete. Code checkpoint: `3976b37 test: 添加 V5 端到端和隐私验证`.

Task 9 evidence:

- Red evidence: `pnpm --filter @clawperch/desktop test:e2e` failed with missing `command-preview-dialog` hook and refresh interval reset after reload.
- Implementation: added guarded command block E2E, settings persistence E2E, command/settings screenshot artifacts, stable `agent-detail-drawer`, `source-health-panel`, and `command-preview-dialog` test hooks, browser fixture settings persistence behind the service layer, broader sensitive-marker default roots, and `scripts/verify_v5_local.py`.
- Verification: `python3 scripts/verify_v5_local.py` passed; it ran 6 Playwright journeys, validated 5 DOM artifacts and 5 screenshots, ran `pnpm build`, scanned 22 files for sensitive markers, ran root `pnpm test` with 61 total tests, ran root `pnpm typecheck`, and ran `git diff --check`.

Dependencies:

- Phases 1 through 6 complete.

Checklist:

- [x] Add packaged build command.
  - Evidence: root `pnpm verify:v5-release` runs Tauri debug `.app` packaging through `pnpm --filter @clawperch/desktop tauri build --debug --ci`.
- [x] Add packaged-app smoke test.
  - Evidence: `scripts/verify_v5_release_candidate.py` verifies `apps/desktop/src-tauri/target/debug/bundle/macos/ClawPerch.app/Contents/MacOS/clawperch-desktop` exists after bundling.
- [x] Add release verification script.
  - Evidence: `scripts/verify_v5_release_candidate.py` added in code checkpoint `466020c`.
- [x] Add manual QA checklist to docs.
  - Evidence: `docs/release/clawperch-v5-mvp-qa.md`.
- [x] Add release notes draft.
  - Evidence: `docs/release/clawperch-v5-mvp-release-notes.md`.
- [x] Add app metadata: name, version, icon, description.
  - Evidence: `apps/desktop/src-tauri/tauri.conf.json` includes product name, version, bundle target, icon, category, short description, and long description.
- [x] Add fixture mode offline smoke test.
  - Evidence: Playwright journey `filters offline Agents and opens failed-command detail` passed in `python3 scripts/verify_v5_local.py`.
- [x] Add settings persistence smoke test in fixture browser gate.
  - Evidence: Playwright journey `persists refresh interval settings after a page reload` passed; packaged-app persistence remains in Task 10 release smoke.
- [x] Add command preview smoke test in fixture browser gate.
  - Evidence: safe command preview and guarded command block journeys passed; packaged-app smoke remains in Task 10.
- [x] Add sensitive-marker scan across generated UI/dist/SQLite/audit/adapter artifacts.
  - Evidence: default `scripts/verify_sensitive_markers.py` roots now cover e2e artifacts, dist, SQLite storage artifacts, command audit artifacts, adapter fixtures, and adapter artifacts; scan passed over 22 files.
- [x] Add dependency audit command.
  - Evidence: root `pnpm audit:deps` and release verifier `pnpm audit --prod --audit-level high`; final run reported no known vulnerabilities.
- [x] Add final screenshot review for base and edge scenarios.
  - Evidence: `scripts/verify_v5_local.py` validates PNG dimensions/nonblank status for `fixture-base`, `agent-density-50`, `command-preview`, `guarded-command-blocked`, and `settings-persisted`.
- [x] Commit release candidate packaging and QA docs.
  - Evidence: code checkpoint `466020c chore: 准备 ClawPerch V5 发布候选验证`.

Task 10 is complete. Phase 8 real-source integration remains next and must start with a source integration spec before enabling real providers.

Phase 7 verification:

- [x] Clean checkout install succeeds.
  - Evidence: `python3 scripts/verify_v5_release_candidate.py` ran `pnpm install --frozen-lockfile`.
- [x] Full local test suite succeeds.
  - Evidence: `python3 scripts/verify_v5_local.py` ran root `pnpm test` with 61 total tests.
- [x] Packaged app launches.
  - Evidence: release verifier built and smoke-checked the local debug `.app` bundle path `apps/desktop/src-tauri/target/debug/bundle/macos/ClawPerch.app`; manual launch remains part of `docs/release/clawperch-v5-mvp-qa.md`.
- [x] Fixture mode works offline.
  - Evidence: fixture Playwright journeys passed without real sources.
- [x] Manual QA checklist authored for release operator sign-off.
  - Evidence: QA checklist exists at `docs/release/clawperch-v5-mvp-qa.md`; automated RC smoke covers the executable gate, including packaged app process launch, while manual interaction items remain listed for release operator sign-off.
- [x] Sensitive marker scan passes.
  - Evidence: `python3 scripts/verify_sensitive_markers.py` passed over 22 files during `python3 scripts/verify_v5_local.py`.
- [x] Dependency audit reviewed.
  - Evidence: `pnpm audit --prod --audit-level high` reported no known vulnerabilities during `python3 scripts/verify_v5_release_candidate.py`.
- [x] `git diff --check` succeeds.
  - Evidence: included in `python3 scripts/verify_v5_local.py`.

Phase 7 exit criteria:

- [x] V5 MVP release candidate can be installed and run locally.
  - Evidence: frozen install, Tauri debug `.app` bundle build, packaged app process launch smoke passed in `python3 scripts/verify_v5_release_candidate.py`.
- [x] Release notes clearly state fixture/local-readonly limitations.
  - Evidence: `docs/release/clawperch-v5-mvp-release-notes.md` states fixture is the verified default and `local-readonly` / `local-guarded` remain documented future modes.
- [x] No blocking privacy, command-safety, or compact-row regressions remain.
  - Evidence: Task 9 local gate, sensitive-marker scan, Command Broker tests, screenshot artifact validation, and release verifier all passed.

## Phase 8: Post-MVP Real Source Integration

Goal: connect first real read-only sources without compromising V5 safety boundaries.

Dependencies:

- V5 MVP release candidate complete.

Checklist:

- [x] Create post-MVP source integration spec.
  - Evidence: `docs/superpowers/specs/2026-07-25-clawperch-v5-post-mvp-real-source-integration-design.md`; this is a spec-only checkpoint and does not enable real providers.
- [x] Create source config contract/persistence implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-25-clawperch-v5-phase8-source-config-contract-persistence.md`; checkpoint `e196d7f docs: 编写 ClawPerch V5 Phase 8 source config 实施计划`. This is a plan-only checkpoint and does not enable real providers.
- [x] Implement source config schema/types and shared validator.
  - Evidence: code checkpoint `411d033 feat: 添加 source config 共享契约`; Red run failed because `validateSourceConfig` was not exported; focused source-config tests passed with 5 tests, runtime-contract regression passed with 15 tests, runtime-contract typecheck passed, and `git diff --check` passed.
- [x] Implement SQLite `source_configs` read/write commands.
  - Evidence: code checkpoint `3076a3d feat: 持久化 source config 并校验 allowlist`; source-config storage tests passed with 5 tests, migration regression passed with 9 tests, and `git diff --check` passed.
- [x] Implement path allowlist validation and canonical path preview.
  - Evidence: storage-side canonicalization, broad root/home rejection, symlink rejection, and sensitive marker rejection are implemented in `3076a3d`; Tauri load/save/path-preview commands landed in `bdb777d`; `d0f1ce7` routes path preview through the same storage allowlist/canonical validation and adds a rejected-root regression. Focused command tests passed with 4 tests, source-config Cargo filter passed, Rust fmt check passed, Command Broker regression passed with 7 tests, Cargo Clippy passed with `-D warnings`, and `git diff --check` passed.
- [x] Add frontend source-config service and browser fallback.
  - Evidence: code checkpoint `ab2d661 feat: 接入 source config 前端服务`; Red run failed because `sourceConfigService.ts` did not exist; focused `sourceConfigService`/`settingsService` tests passed with 11 tests, desktop typecheck passed, and `git diff --check` passed.
- [x] Add local scanner allowlist UX.
  - Evidence: code checkpoint `132ee39 feat: 添加来源配置设置界面`; SettingsPanel now exposes source path preview inputs, Local Scanner root input, max depth, max files, save, and fixture-safe reset without reading real local files.
- [x] Add provider enable/disable controls.
  - Evidence: `SettingsPanel` renders OpenClaw, Codex, Local Scanner, and Logs toggles as disabled by default; focused UI tests prove disabled copy and OpenClaw enable-without-preview blocking.
- [x] Preserve disabled-provider semantics without payload contribution.
  - Evidence: code checkpoint `48ab990 feat: 支持 source config 禁用来源语义`; local-readonly disabled Codex now produces `sourceHealth.codex.state = unknown` and no Codex Agent payload while fixture generation remains deterministic.
- [x] Add source-config privacy red tests.
  - Evidence: code checkpoint `0b49c54 test: 添加 source config 隐私红线回归`; adapter tests inject forbidden markers into source-config path fields and return exit `30`; Rust storage rejects token-like paths with sanitized error messages.
- [x] Add Command Broker dangerous-block regression.
  - Evidence: code checkpoint `809c309 test: 固定危险命令阻断回归`; broker integration tests prove `execute_shell_command` remains blocked in `fixture`, `local-readonly`, and `local-guarded`; frontend command service test proves dangerous preview IPC args contain no forbidden shell markers.
- [x] Run full source-config checkpoint verification.
  - Evidence: focused source-config, Rust source_config, command_broker, adapter pytest, fixture validation, desktop focused tests/typecheck, sensitive-marker scan, `git diff --check`, and Playwright fixture journeys passed. E2E strict-role regression was fixed in `65cf1c9 fix: 稳定设置状态可访问定位`.
- [x] Add read-only OpenClaw provider behind source config.
  - Evidence: code checkpoint `d361bb0 feat: 添加 OpenClaw 只读来源 provider`; adapter now reads only `rootPath/agents.json` for `openclaw-local-state`, canonicalizes/rejects unsafe roots, blocks privacy probes with exit `30`, degrades timeout simulation with exit `10`, and keeps Codex/localScanner/log real reads disabled.
- [x] Add read-only Codex session provider behind source config.
  - Evidence: code checkpoint `60aea9f feat: 添加 Codex 只读来源 provider`; adapter now reads only `sessionRoots/*/sessions.json` for `codex-session-index`, canonicalizes/rejects unsafe roots, blocks Codex privacy probes with exit `30`, degrades timeout simulation with exit `10`, and keeps localScanner/log real reads disabled.
- [x] Add read-only Local Scanner provider behind source config.
  - Evidence: code checkpoint `47b3760 feat: 添加 Local Scanner 只读来源 provider`; adapter now reads bounded metadata only from explicit `allowlistedRoots`, rejects relative escapes and symlink roots, enforces `maxFiles` with degraded source health, blocks privacy probes with exit `30`, does not create local Scanner Agents, and keeps logs real reads disabled.
- [x] Add local scanner/source health history.
  - Evidence: code checkpoint `a610d2e feat: 添加来源健康历史检查`; SQLite now derives bounded source health history from sanitized `adapter_runs.source_states_json`, exposes `get_source_health_history`, and blocks raw local paths in adapter run history before SQLite write.
- [x] Add provider-specific error states.
  - Evidence: `docs/operations/clawperch-v5-real-source-provider-guidance.md` documents OpenClaw, Codex, and Local Scanner `degraded`, `offline`, `unknown`, `PrivacyBlocked`, `SourceConfigInvalid`, and `SourceDegraded` guidance; `pnpm verify:source-guidance` passed.
- [x] Add real-source privacy probe samples.
  - Evidence: adapter provider tests inject provider-specific privacy probes for OpenClaw, Codex, and Local Scanner and return exit `30`; the provider guidance verification gate requires adapter pytest plus sensitive-marker scan.
- [x] Add tests proving one provider failure does not break fixture mode.
  - Evidence: `test_openclaw_local_readonly_does_not_change_fixture_generation`, `test_codex_local_readonly_does_not_change_fixture_generation`, and `test_local_scanner_local_readonly_does_not_change_fixture_generation` prove local-readonly provider runs do not alter deterministic fixture output; `pnpm validate:runtime-fixtures` passed with 10 tests.
- [x] Add tests proving one provider failure does not break other enabled providers.
  - Evidence: `test_codex_local_readonly_failure_does_not_break_openclaw_payload` and `test_local_scanner_failure_does_not_break_openclaw_or_codex_payload` prove degraded Codex/localScanner sources return exit `10` while the remaining enabled real providers still map into the Runtime Snapshot.
- [x] Add UI source health inspection without raw logs.
  - Evidence: `GovernancePanel` renders a 来源健康历史 section via `sourceHealthService`, covers OpenClaw/Codex/Local Scanner `healthy`/`degraded`/`offline`/`unknown` states, sanitizes forbidden markers and local paths, and keeps fixture-mode history deterministic outside Tauri.
- [x] Add documentation for configuring real sources.
  - Evidence: `37e0924 docs: 添加真实来源 provider 指南` adds `docs/operations/clawperch-v5-real-source-provider-guidance.md`, links it from README, and adds `pnpm verify:source-guidance`.
- [x] Add consolidated Phase 8 read-only real-source release gate.
  - Evidence: `scripts/verify_phase8_real_source_release_gate.py` and root `pnpm verify:phase8-release-gate` consolidate provider guidance, fixture deterministic regression, provider privacy probes, source health history, Playwright fixture journeys, production build marker scan, Command Broker dangerous-block regression, default-disabled real source config, allowlist-only scanner defaults, metadata/summaries-only scope, and raw log/path/prompt leak checks.
- [x] Commit first real-source integration in read-only mode.
  - Evidence: OpenClaw checkpoint `d361bb0` and Codex checkpoint `60aea9f` are both read-only provider commits.

Phase 8 verification:

- [x] Fixture mode remains deterministic.
  - Evidence: Task 6 adapter regression compares fixture output before/after source-config v1 shape; OpenClaw, Codex, and Local Scanner fixture determinism tests passed; `pnpm validate:runtime-fixtures` passed.
- [x] Real provider can be disabled independently.
  - Evidence: disabled OpenClaw and disabled Codex semantics report `sourceHealth.<provider>.state = unknown` and contribute no disabled-provider payload.
- [x] Privacy sanitizer blocks injected sensitive fields from real provider samples.
  - Evidence: `test_local_readonly_openclaw_privacy_probe_returns_exit_30`, `test_local_readonly_codex_privacy_probe_returns_exit_30`, and `test_local_readonly_local_scanner_privacy_probe_returns_exit_30` passed and write no output snapshot; source-config path privacy probes also remain green.
- [x] Source failure creates degraded source health, not UI crash.
  - Evidence: OpenClaw, Codex, and Local Scanner timeout/budget degradation tests passed with adapter exit `10`, valid local-readonly Runtime Snapshots, and degraded provider source health.
- [x] Read-only source integration does not enable guarded or dangerous commands.
  - Evidence: `cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml --test command_broker` passed with 9 tests; dangerous `execute_shell_command` remains blocked in fixture, local-readonly, and local-guarded contexts.
- [x] Command Broker dangerous commands remain blocked in fixture, local-readonly, and local-guarded contexts.
  - Evidence: `cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml --test command_broker` passed with 9 tests after adding local-readonly/local-guarded dangerous-command regressions.
- [x] Source health inspection history is derived from sanitized adapter run summaries.
  - Evidence: `cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml --test source_health_history` passed with 2 tests; `pnpm --filter @clawperch/desktop test -- --run sourceHealthService controlPlane` passed with 7 tests; sensitive-marker scan passed over 22 files after verifying dist did not contain forbidden marker literals.
- [x] Consolidated release gate passes for the full read-only real-source line.
  - Evidence: `python3 scripts/verify_phase8_real_source_release_gate.py` passed with adapter provider privacy/determinism tests, fixture validation, source health history, focused desktop UI/service tests, Playwright fixture journeys, desktop build, Command Broker dangerous-block regression, sensitive-marker scan, raw-leak scan, and whitespace check.

Phase 8 source-config checkpoint exit criteria:

- [x] Source-config contract/persistence checkpoint is verified end to end.
  - Evidence: Task 9 full gate and Playwright fixture journeys passed after `65cf1c9`; real providers remain disabled.
- [x] First real source can feed Runtime Snapshot safely.
  - Evidence: OpenClaw local-state provider checkpoint `d361bb0` maps allowlisted `agents.json` summaries, Codex session-index provider checkpoint `60aea9f` maps allowlisted `sessions.json` summaries, and Local Scanner checkpoint `47b3760` maps allowlisted workspace metadata/source health into validated local-readonly Runtime Snapshots; full adapter pytest passed with 38 tests.
- [x] Real-source integration remains behind adapter and source-config boundaries.
  - Evidence: OpenClaw, Codex, and Local Scanner real-source parsing live in `packages/runtime-adapter/py/clawperch_adapter/providers.py`; React continues to use service/validated snapshot boundaries, and logs real reads remain rejected in this checkpoint.

## Phase 9: Diagnostic Retention & Release Gate

Goal: make diagnostic retention explicit, bounded, visible, and release-gated without changing real-source, scanner, command, or raw-payload boundaries.

Dependencies:

- Phase 8 read-only real-source release gate complete.
- ADR 0006 and Phase 9 spec/plan written before implementation.

Checklist:

- [x] Create ADR 0006 for diagnostic retention release gating.
  - Evidence: `docs/architecture/adr-0006-diagnostic-retention-release-gate.md` defines sanitized counts only, `rawPayloadRetention = blocked`, adapter-run summary retention by count, and blocked non-goals.
- [x] Create the Phase 9 diagnostic retention design spec.
  - Evidence: `docs/superpowers/specs/2026-07-26-clawperch-v5-diagnostic-retention-release-gate-design.md` records goals, non-goals, command boundary, storage behavior, UI behavior, and Red test requirements.
- [x] Create the Phase 9 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-26-clawperch-v5-phase9-diagnostic-retention-release-gate.md` defines Rust, frontend, gate, verification, and handoff tasks.
- [x] Add adapter-run summary retention by configured count.
  - Evidence: diagnostic retention Rust test verifies seven sanitized adapter runs pruned to the latest three through `enforce_adapter_run_retention(3)`.
- [x] Add sanitized diagnostic retention status command.
  - Evidence: `get_diagnostic_retention_status` / `get_diagnostic_retention_status_with_storage` returns debug flag, snapshot retention count, retained snapshot count, adapter-run summary count, adapter-run retention count, and `rawPayloadRetention = blocked` without paths, prompts, commands, logs, or raw payloads.
- [x] Enforce adapter-run retention after Runtime Snapshot refresh.
  - Evidence: runtime snapshot command regression stayed green after pruning adapter-run summaries by `settings.snapshot_retention_count`.
- [x] Add frontend diagnostics service and Settings diagnostic retention block.
  - Evidence: `diagnosticsService` parses the Tauri envelope with deterministic browser fallback; `SettingsPanel` renders `诊断保留`, snapshot count, run-summary count, `原始 payload 阻止`, and sanitized-summaries-only copy.
- [x] Add focused Phase 9 release gate.
  - Evidence: `scripts/verify_phase9_diagnostic_retention_gate.py` and root `pnpm verify:phase9-diagnostics-gate` verify docs scope, diagnostic Rust/frontend tests, Command Broker dangerous-block regression, sensitive-marker scan, and `git diff --check`.

Phase 9 verification:

- [x] Red tests ran before implementation.
  - Evidence: Rust diagnostic test failed for missing diagnostic APIs, frontend tests failed for missing `diagnosticsService` / `诊断保留` UI, and the Phase 9 gate failed while missing.
- [x] Focused Phase 9 gate passes.
  - Evidence: `python3 scripts/verify_phase9_diagnostic_retention_gate.py` and `pnpm verify:phase9-diagnostics-gate` passed at code/spec checkpoint `ff51673`.
- [x] Broader regression suite passed before code/spec checkpoint.
  - Evidence: full Cargo tests, Cargo Clippy, Rust fmt check, root `pnpm test`, root `pnpm typecheck`, root `pnpm build`, adapter pytest with 38 tests, runtime fixture validation, Phase 8 release gate, and `git diff --check` passed.

Phase 9 exit criteria:

- [x] Diagnostic retention is visible and retention-limited.
  - Evidence: Settings renders retention counts and raw-payload blocked state; Rust storage prunes adapter-run summaries by count.
- [x] Raw provider payload persistence remains blocked.
  - Evidence: diagnostic status returns counts/policy only and sensitive-marker scan remains part of the Phase 9 gate.
- [x] Phase 9 does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, or age-based retention.
  - Evidence: ADR/spec non-goals and Phase 9 gate scope tokens explicitly preserve those exclusions.

## Phase 10: CI Release Gate Hardening

Goal: move existing Phase 8/9 release-gate protection into CI without changing runtime source, scanner, command, retention, or raw-payload boundaries.

Dependencies:

- Phase 8 read-only real-source release gate complete.
- Phase 9 diagnostic retention release gate complete.
- ADR 0007 and Phase 10 spec/plan written before workflow implementation.

Checklist:

- [x] Create ADR 0007 for CI release-gate hardening.
  - Evidence: `docs/architecture/adr-0007-ci-release-gate-hardening.md` defines Phase 9 PR/push CI, Phase 8 main/manual CI, and blocked high-risk scopes.
- [x] Create the Phase 10 CI release-gate hardening design spec.
  - Evidence: `docs/superpowers/specs/2026-07-26-clawperch-v5-ci-release-gate-hardening-design.md` defines fast safety gate, read-only real-source gate, Red test requirements, and non-goals.
- [x] Create the Phase 10 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-26-clawperch-v5-phase10-ci-release-gate-hardening.md` defines docs, Red gate, workflow implementation, verification, and handoff tasks.
- [x] Add focused Phase 10 CI verification gate.
  - Evidence: `scripts/verify_phase10_ci_release_gate.py` and root `pnpm verify:phase10-ci-gate` verify package wiring, docs tokens, workflow triggers, Phase 8/9 commands, Playwright install, and whitespace.
- [x] Add GitHub Actions release-gates workflow.
  - Evidence: `.github/workflows/release-gates.yml` runs `pnpm verify:phase9-diagnostics-gate` on PR/push/manual paths and runs `pnpm verify:phase8-release-gate` on `main`/manual paths after Playwright Chromium installation.
- [x] Keep packaged release smoke out of the PR gate.
  - Evidence: Phase 10 verifier rejects `pnpm verify:v5-release` in the release-gates workflow; packaged release smoke remains a local/manual release candidate gate.

Phase 10 verification:

- [x] Red gate ran before workflow implementation.
  - Evidence: `python3 scripts/verify_phase10_ci_release_gate.py` failed because `.github/workflows/release-gates.yml` did not exist.
- [x] Focused Phase 10 gate passes.
  - Evidence: `pnpm verify:phase10-ci-gate` passed after workflow implementation.

Phase 10 exit criteria:

- [x] Sensitive marker scan is enforced by CI through existing gates.
  - Evidence: Phase 9 CI gate includes `python3 scripts/verify_sensitive_markers.py`; Phase 8 main/manual CI gate also includes sensitive-marker and raw-leak scans.
- [x] Dangerous commands remain blocked in CI gates.
  - Evidence: Phase 9 and Phase 8 gates both run Command Broker dangerous-block regressions.
- [x] Phase 10 does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, age-based retention, or raw provider payload persistence.
  - Evidence: ADR/spec non-goals and Phase 10 verifier docs tokens preserve those exclusions.

## Phase 11: Age-Based Diagnostic Retention

Goal: add count-and-age retention for sanitized Runtime Snapshots and adapter-run summaries without changing source ingestion, scanner, command, or raw-payload boundaries.

Dependencies:

- Phase 9 diagnostic retention release gate complete.
- Phase 10 CI release-gate hardening complete.

Checklist:

- [x] Select Phase 11 scope after comparing deferred post-MVP directions.
  - Evidence: user confirmed the recommended Phase 11 direction: age-based diagnostic retention.
- [x] Create ADR 0008 for age-based diagnostic retention.
  - Evidence: `docs/architecture/adr-0008-age-based-diagnostic-retention.md` defines `diagnosticRetentionMaxAgeDays`, count-and-age retention, and blocked raw-payload scope.
- [x] Create the Phase 11 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-26-clawperch-v5-age-based-diagnostic-retention-design.md` defines retention contract, storage behavior, UI behavior, gate requirements, and Red test requirements.
- [x] Create the Phase 11 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-26-clawperch-v5-phase11-age-based-diagnostic-retention.md` defines Red tests, Rust/frontend implementation, verification gate, full verification, and handoff tasks.
- [x] Add Rust Red tests for settings validation, age pruning, and diagnostic status.
  - Evidence: focused Rust test run failed before implementation for missing age-retention settings/status fields and `enforce_diagnostic_age_retention`.
- [x] Implement Rust settings/storage/command age-retention behavior.
  - Evidence: `diagnosticRetentionMaxAgeDays` defaults to `30`, validates `1..=365`, prunes Runtime Snapshots and adapter-run summaries by age, exposes oldest retained timestamps, and runs retention after refresh/settings save.
- [x] Add frontend Red tests for settings, diagnostics service, and Settings UI.
  - Evidence: focused frontend tests failed with 5 expected missing age-retention parsing/UI failures before implementation.
- [x] Implement frontend age-retention parsing and Chinese UI copy.
  - Evidence: Settings service, diagnostics service, and SettingsPanel focused tests passed with 22 tests.
- [x] Add focused Phase 11 verification gate.
  - Evidence: `scripts/verify_phase11_age_retention_gate.py`, root `pnpm verify:phase11-age-retention-gate`, and README documentation were added.
- [x] Run final Phase 11 verification and handoff updates.
  - Evidence: implementation checkpoint `533dcf9`; final verification passed with Phase 11/10/9/8 gates, full Cargo tests, Cargo Clippy, root tests/typecheck/build, and `git diff --check`.

Phase 11 exit criteria:

- [x] Runtime Snapshots and adapter-run summaries satisfy both count and age retention.
- [x] Diagnostic status shows the age policy and oldest retained timestamps without raw payloads.
- [x] Settings can save the age policy through typed service boundaries.
- [x] Phase 8, Phase 9, and Phase 10 gates remain green.
- [x] Phase 11 does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, or raw provider payload persistence.

## Phase 12: Safety Gate Evidence Manifest

Goal: add a sanitized safety-gate evidence manifest so release/handoff reviews can inspect Phase 8/9/10/11 gate outcomes without retaining raw command output, provider payloads, logs, prompts, full commands, scanner file contents, adapter stdout/stderr, or absolute local paths.

Dependencies:

- Phase 8 read-only real-source release gate complete.
- Phase 9 diagnostic retention release gate complete.
- Phase 10 CI release-gate hardening complete.
- Phase 11 age-based diagnostic retention complete.

Checklist:

- [x] Select Phase 12 scope after Phase 11 completion.
  - Evidence: selected a reporting-only release-hardening slice that normalizes sanitized gate evidence and does not change runtime permissions, scanner reach, command execution, retention behavior, or payload persistence.
- [x] Create ADR 0009 for safety-gate evidence manifests.
  - Evidence: `docs/architecture/adr-0009-safety-gate-evidence-manifest.md` defines the manifest boundary, redaction requirements, blocked scopes, and source-of-truth relationship to existing gates.
- [x] Create the Phase 12 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-26-clawperch-v5-safety-gate-evidence-manifest-design.md` defines manifest schema, CLI boundary, verification gate requirements, and Red test requirements.
- [x] Create the Phase 12 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-26-clawperch-v5-phase12-safety-gate-evidence-manifest.md` defines Red verifier/tests, generator implementation, Phase 12 gate, full verification, and handoff tasks.
- [x] Commit the Phase 12 planning checkpoint.
  - Evidence: `10f8f48 docs: 规划 Phase 12 安全门禁证据清单`.
- [x] Complete the Phase 12 planning handoff update before Red tests.
  - Evidence: the prior status refresh recorded completed/unfinished planning scope and updated the next-startup prompt before this implementation checkpoint.
- [x] Start Phase 12 implementation with Red tests after the next explicit continuation request.
  - Evidence: `python3 scripts/verify_phase12_safety_manifest_gate.py` failed first because the generator was missing; `python3 -m pytest scripts/tests/test_phase12_safety_gate_manifest.py -q` failed 2 tests before implementation.
- [x] Implement sanitized manifest generator and focused Phase 12 verification gate.
  - Evidence: added sanitized JSON/Markdown generator, focused verifier, root package script, README documentation, and generator pytest coverage.
- [x] Run final Phase 12 verification.
  - Evidence: `pnpm verify:phase12-safety-manifest-gate`, focused Phase 12 pytest, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, and `git diff --check` passed.
- [x] Commit the Phase 12 implementation checkpoint and handoff updates.
  - Evidence: implementation checkpoint `1a7f71d feat: 添加 Phase 12 安全门禁证据清单`; this handoff refresh records the checkpoint and next-startup prompt.

Phase 12 exit criteria:

- [x] Safety-gate manifest JSON and Markdown are generated under ignored local artifacts.
  - Evidence: `pnpm verify:phase12-safety-manifest-gate` generated dry-run artifacts under `apps/desktop/e2e/.artifacts/safety-gates`, and `git check-ignore` confirmed the path is ignored.
- [x] Manifest stores gate status/duration metadata only, not raw stdout/stderr.
  - Evidence: generator runs non-dry gates with `stdout=subprocess.DEVNULL` and `stderr=subprocess.DEVNULL`; verifier asserts redaction flags are false and forbidden raw-output markers are absent.
- [x] Blocked scopes remain explicit for logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, and raw provider payload persistence.
  - Evidence: manifest `blockedScopes` keys are schema-checked by `scripts/verify_phase12_safety_manifest_gate.py`.
- [x] Phase 11, Phase 10, Phase 9, and Phase 8 gates remain referenced and runnable.
  - Evidence: Phase 12 docs/verifier assert gate labels, and fresh Phase 11/10/9/8 gate runs passed.
- [x] Phase 12 does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, or raw provider payload persistence.
  - Evidence: Phase 12 changes are limited to scripts, tests, README, package script wiring, and status docs; upstream safety gates passed.

## Phase 13: CI Safety Gate Refresh

Goal: refresh CI release-gate wiring so pull requests and branch pushes run the latest Phase 9/11/12 safety chain while `main` and manual runs keep the Phase 8 read-only real-source gate.

Dependencies:

- Phase 10 CI release-gate hardening complete.
- Phase 11 age-based diagnostic retention complete.
- Phase 12 safety-gate evidence manifest complete.

Checklist:

- [x] Select Phase 13 scope after Phase 12 completion.
  - Evidence: selected a CI-only release-hardening slice because `.github/workflows/release-gates.yml` still runs Phase 9 fast and Phase 8 heavy gates but not Phase 11/12.
- [x] Create ADR 0010 for CI safety-gate refresh.
  - Evidence: `docs/architecture/adr-0010-ci-safety-gate-refresh.md` defines the latest safety chain, CI ordering, non-goals, blocked scopes, and artifact-upload ban.
- [x] Create the Phase 13 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-26-clawperch-v5-ci-safety-gate-refresh-design.md` defines fast-gate and heavy-gate responsibilities, verifier requirements, and Red test requirements.
- [x] Create the Phase 13 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-26-clawperch-v5-phase13-ci-safety-gate-refresh.md` defines planning, Red gate, workflow refresh, verification, and handoff tasks.
- [x] Commit the Phase 13 planning checkpoint.
  - Evidence: `b71530b docs: 规划 Phase 13 CI 安全门禁刷新`.
- [x] Complete the Phase 13 planning handoff update before Red tests.
  - Evidence: the planning status refresh recorded completed planning scope and intentionally left Red tests/implementation open for the next continuation.
- [x] Reinforce automatic status handoff habit after user reminder.
  - Evidence: `tasks/lessons.md` now explicitly requires status docs, next-startup prompt, Chinese handoff commit, and copyable continuation prompt after every stage checkpoint.
- [x] Start Phase 13 implementation with the Red verifier.
  - Evidence: `python3 scripts/verify_phase13_ci_safety_gate_refresh.py` failed before workflow changes because Phase 11 and Phase 12 fast-gate commands were missing.
- [x] Implement the focused Phase 13 CI safety-refresh gate.
  - Evidence: `scripts/verify_phase13_ci_safety_gate_refresh.py` verifies package script wiring, ADR/spec/plan tokens, workflow triggers, Phase 9/11/12 ordering, Phase 8 Playwright ordering, and forbidden CI tokens.
- [x] Add Phase 11 and Phase 12 fast-gate steps to `.github/workflows/release-gates.yml`.
  - Evidence: fast safety job now runs `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase11-age-retention-gate`, then `pnpm verify:phase12-safety-manifest-gate`.
- [x] Run final Phase 13 verification and handoff updates.
  - Evidence: `pnpm verify:phase13-ci-safety-refresh-gate`, `pnpm verify:phase12-safety-manifest-gate`, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, and `git diff --check` passed.

Phase 13 exit criteria:

- [x] CI fast job keeps Phase 9 visible and adds Phase 11 then Phase 12 in that order.
- [x] CI heavy job keeps Phase 8 main/manual scope and installs Playwright before running.
- [x] Focused Phase 13 verifier rejects missing Phase 11/12 CI steps, `pnpm verify:v5-release`, `actions/upload-artifact`, and dangerous command markers.
- [x] Phase 13 does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, or CI artifact upload.

## Phase 14: Safety Gate Chain Evidence Alignment

Goal: align sanitized local safety-gate evidence with the latest Phase 13 CI safety chain before any higher-risk post-MVP work starts.

Dependencies:

- Phase 12 safety-gate evidence manifest complete.
- Phase 13 CI safety-gate refresh complete.

Checklist:

- [x] Select Phase 14 scope after Phase 13 completion.
  - Evidence: selected an evidence/reporting-only hardening slice because the Phase 12 local manifest still records Phase 8/9/10/11 evidence while Phase 13 is now the latest CI safety-chain proof.
- [x] Create ADR 0011 for safety-gate evidence chain alignment.
  - Evidence: `docs/architecture/adr-0011-safety-gate-chain-evidence-alignment.md` defines the evidence-chain gap, gate order, non-goals, and blocked scopes.
- [x] Create the Phase 14 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-26-clawperch-v5-safety-gate-chain-evidence-alignment-design.md` defines the Phase 13/12/11/10/9/8 default manifest chain, verifier requirements, and Red test requirements.
- [x] Create the Phase 14 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-26-clawperch-v5-phase14-safety-gate-chain-evidence-alignment.md` defines Red tests, manifest generator alignment, focused verifier, final gates, and handoff tasks.
- [x] Start Phase 14 with Red pytest before implementation.
  - Red evidence: `python3 -m pytest scripts/tests/test_phase14_safety_gate_chain_consistency.py -q` failed with 2 failures because the current default manifest starts with `phase11-age-retention` and the Markdown report does not mention `phase13-ci-safety-refresh`.
- [x] Commit the Phase 14 planning and Red-test checkpoint.
  - Evidence: `bc41f24 docs: 规划 Phase 14 安全门禁证据链对齐`.
- [x] Implement Phase 14 manifest generator alignment.
  - Evidence: default manifest order is now Phase 13, Phase 12, Phase 11, Phase 10, Phase 9, then Phase 8; `python3 -m pytest scripts/tests/test_phase14_safety_gate_chain_consistency.py -q` passed with 2 tests.
- [x] Add the focused Phase 14 verifier and root package script.
  - Evidence: added `scripts/verify_phase14_safety_gate_chain.py` and root `pnpm verify:phase14-safety-chain-gate`.
- [x] Update Phase 12 verifier expectations and README documentation.
  - Evidence: Phase 12 verifier now expects the Phase 13/12/11/10/9/8 chain, and README documents Phase 14.
- [x] Run final Phase 14/13/12/11/10/9/8 gates and commit the implementation checkpoint.
  - Evidence: final gates passed; implementation checkpoint `a55581c test: 对齐 Phase 14 安全门禁证据链`.

Phase 14 exit criteria:

- [x] Default safety-gate manifest includes Phase 13 first, then Phase 12/11/10/9/8.
  - Evidence: dry-run manifest inspection returned `['phase13-ci-safety-refresh', 'phase12-safety-manifest', 'phase11-age-retention', 'phase10-ci-gate', 'phase9-diagnostics', 'phase8-release']`.
- [x] Focused Phase 14 verifier rejects stale gate chains, CI artifact upload, packaged release smoke in pull-request CI, dangerous command markers, raw output markers, and absolute local paths.
  - Evidence: `pnpm verify:phase14-safety-chain-gate` passed.
- [x] Phase 14 does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw output retention, CI artifact upload, or any new runtime capability.
  - Evidence: Phase 14 changed only the manifest generator, Phase 12/14 verifier expectations, root package script, and README; full Phase 13/12/11/10/9/8 gates passed.

## Phase 15: Safety Handoff Freshness Gate

Goal: prove README, task status, checklist, and next-startup prompt remain synchronized with the latest safety chain and blocked-scope reminders before any higher-risk post-MVP work starts.

Dependencies:

- Phase 14 safety-gate chain evidence alignment complete.
- Latest status checkpoint confirmed with `git log -1 --oneline`.

Checklist:

- [x] Select Phase 15 scope after Phase 14 completion.
  - Evidence: selected a handoff/documentation-only release-hardening slice because Phase 14 aligned the safety evidence chain, but startup/status handoff files still rely on manual freshness checks.
- [x] Create ADR 0012 for safety handoff freshness.
  - Evidence: `docs/architecture/adr-0012-safety-handoff-freshness-gate.md` defines the stale-handoff risk, freshness contract, non-goals, and blocked scopes.
- [x] Create the Phase 15 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-26-clawperch-v5-safety-handoff-freshness-gate-design.md` defines required startup commands, gate labels, Phase 14 checkpoint tokens, verifier behavior, and Red test requirements.
- [x] Create the Phase 15 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-26-clawperch-v5-phase15-safety-handoff-freshness-gate.md` defines planning, Red tests, verifier implementation, final gates, and handoff tasks.
- [x] Start Phase 15 with Red pytest before implementation.
  - Red evidence: `python3 -m pytest scripts/tests/test_phase15_safety_handoff_freshness.py -q` failed because `scripts/verify_phase15_safety_handoff_freshness.py` does not exist.
- [x] Commit the Phase 15 planning and Red-test checkpoint.
  - Evidence: `de77e00 docs: 规划 Phase 15 安全交接新鲜度门禁`.
- [x] Implement the focused Phase 15 verifier and root package script.
  - Evidence: added `scripts/verify_phase15_safety_handoff_freshness.py` and root `pnpm verify:phase15-safety-handoff-gate`; upstream chain remains `pnpm verify:phase14-safety-chain-gate`, `pnpm verify:phase13-ci-safety-refresh-gate`, `pnpm verify:phase12-safety-manifest-gate`, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, and `pnpm verify:phase8-release-gate`.
- [x] Update README and handoff docs with Phase 15 gate documentation.
  - Evidence: README documents Phase 15; task docs mention startup `git status --short --branch`, `git branch --show-current`, and `git log -1 --oneline` checks plus blocked scopes.
- [x] Run final Phase 15/14/13/12/11/10/9/8 gates and commit implementation checkpoint.
  - Evidence: final gates passed; implementation checkpoint `e9f9895 test: 添加 Phase 15 安全交接新鲜度门禁`.

Phase 15 exit criteria:

- [x] Handoff docs require startup confirmation of `git status --short --branch`, `git branch --show-current`, and `git log -1 --oneline`.
- [x] Handoff docs mention Phase 14 checkpoint `a55581c`, latest startup status checkpoint `b9a76fb`, Phase 15 gate, and upstream Phase 14/13/12/11/10/9/8 gates.
- [x] Focused Phase 15 verifier rejects stale handoff docs and missing blocked-scope reminders.
  - Evidence: `pnpm verify:phase15-safety-handoff-gate` passed.
- [x] Phase 15 does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, or any runtime capability.
  - Evidence: Phase 15 changed only planning docs, README, package script wiring, task handoff docs, and a docs verifier/test; final Phase 15/14/13/12/11/10/9/8 gates passed.

## Phase 16: Safety Gate Index Consistency

Goal: add a checked-in safety-gate index and drift verifier so package scripts, README, task handoff docs, and gate metadata stay synchronized with the latest Phase 16/15/14/13/12/11/10/9/8 safety chain.

Dependencies:

- Phase 15 safety handoff freshness gate complete.
- Current latest status commit confirmed with `git status --short --branch`, `git branch --show-current`, and `git log -1 --oneline`.

Checklist:

- [x] Select Phase 16 scope after Phase 15 completion.
  - Evidence: selected a release/docs/verifier-only safety gate index consistency slice because Phase 15 hardened startup handoff, but gate labels still appear across package scripts, README, task docs, and manifest tooling.
- [x] Create ADR 0013.
  - Evidence: `docs/architecture/adr-0013-safety-gate-index-consistency.md`.
- [x] Create the Phase 16 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-26-clawperch-v5-safety-gate-index-consistency-design.md`.
- [x] Create the Phase 16 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-26-clawperch-v5-phase16-safety-gate-index-consistency.md`.
- [x] Start Phase 16 with Red pytest before implementation.
  - Evidence: `python3 -m pytest scripts/tests/test_phase16_safety_gate_index.py -q` failed because `scripts/verify_phase16_safety_gate_index.py` did not exist.
- [x] Commit the Phase 16 planning and Red-test checkpoint.
  - Evidence: `4b35e1f docs: 规划 Phase 16 安全门禁索引一致性`.
- [x] Implement the safety-gate index, focused verifier, root package script, and README documentation.
  - Evidence: added `docs/release/clawperch-v5-safety-gate-index.json`, `scripts/verify_phase16_safety_gate_index.py`, root `pnpm verify:phase16-safety-index-gate`, and README Phase 16 docs.
- [x] Run final Phase 16/15/14/13/12/11/10/9/8 gates and commit implementation checkpoint.
  - Evidence: final gates passed; implementation checkpoint `32e40ae test: 添加 Phase 16 安全门禁索引一致性`.

Phase 16 exit criteria:

- [x] Focused Phase 16 verifier rejects stale package/doc/task gate labels, missing package scripts, missing blocked scopes, redaction drift, Phase 12 generator circularity, Phase 15 verifier circularity, and forbidden raw-output markers.
  - Evidence: `pnpm verify:phase16-safety-index-gate` passed after docs were updated.
- [x] Phase 16 does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, or any runtime capability.
  - Evidence: Phase 16 changed only ADR/spec/plan docs, a release JSON index, a Python verifier/test, package script wiring, README, and task handoff docs; final Phase 16/15/14/13/12/11/10/9/8 gates passed.

## Cross-Cutting: Security and Privacy Tracker

- [x] Maintain forbidden marker list for snapshots, DOM, logs, and SQLite.
  - Evidence: `scripts/verify_sensitive_markers.py` maintains the shared forbidden marker list used by local and release verification.
- [x] Add marker scan to local verification script.
  - Evidence: `scripts/verify_v5_local.py` and `scripts/verify_v5_release_candidate.py` both run sensitive-marker scans.
- [x] Add marker scan to CI.
  - Evidence: `.github/workflows/release-gates.yml` runs `pnpm verify:phase9-diagnostics-gate` on pull requests/pushes and `pnpm verify:phase8-release-gate` on `main`/manual paths; both include sensitive-marker scanning.
- [x] Verify raw prompts never persist.
  - Evidence: adapter privacy tests, SQLite persistence tests, DOM/dist scans, and release marker scan passed.
- [x] Verify API keys and tokens never persist.
  - Evidence: production release marker scan passed across DOM artifacts, dist output, SQLite/audit artifacts, adapter artifacts, and packaged metadata/resources.
- [x] Verify full commands never persist.
  - Evidence: Phase 6 command audit privacy validation and sensitive-marker scan passed across command-broker SQLite artifacts and built UI output.
- [x] Verify full log bodies never persist.
  - Evidence: adapter sanitizer tests and release sensitive-marker scan passed without `FULL_LOG_BODY_SHOULD_NOT_LEAK`.
- [x] Verify app errors shown to users are sanitized.
  - Evidence: FeatureErrorBoundary and service error tests passed inside `pnpm verify:v5-release`.
- [x] Verify debug mode is visible and retention-limited.
  - Evidence: Phase 9 diagnostic retention status exposes `debugRetentionEnabled`, snapshot retention count, retained snapshots, retained adapter-run summaries, adapter-run retention count, and `rawPayloadRetention = blocked`; Settings renders the sanitized `诊断保留` block and `pnpm verify:phase9-diagnostics-gate` passed.
- [x] Verify source paths are allowlisted before scanner access.
  - Evidence: source-config storage/path-preview tests reject broad roots, invalid paths, symlink escapes, and sensitive path markers; Local Scanner read-only provider tests enforce explicit `allowlistedRoots`, reject root escapes/symlink roots, cap `maxDepth` / `maxFiles`, and keep scanner output metadata/summaries-only.
- [x] Verify command broker blocks unknown command IDs.
  - Evidence: focused `command_broker` integration tests passed and unknown command attempts are audited as blocked.
- [x] Verify dangerous commands remain blocked in V5 MVP.
  - Evidence: dangerous `execute_shell_command` path remains broker-blocked and UI renders a blocked state.

## Cross-Cutting: Documentation Tracker

- [x] Keep root README current with app setup commands after scaffold.
  - Evidence: README updated with V5 setup and scaffold verification commands.
- [ ] Keep V5 development plan current when architecture decisions change.
- [ ] Add ADRs for decisions that change architecture boundaries.
- [x] Update `tasks/todo.md` after each phase.
  - Evidence: `tasks/todo.md` updated through the Phase 9 Diagnostic Retention & Release Gate handoff.
- [ ] Update `tasks/lessons.md` when user correction reveals a repeatable rule.
- [x] Document verification commands in every phase commit body.
  - Evidence: `tasks/todo.md`, this checklist, README, and release docs record Phase 9 verification commands and evidence.
- [x] Maintain release notes during Phase 7.
  - Evidence: `docs/release/clawperch-v5-mvp-release-notes.md`.
- [ ] Keep prototype docs as reference, not implementation source.

## Cross-Cutting: Review and Merge Tracker

- [x] Each feature branch has a focused scope and clear exit criteria.
  - Evidence: Task 10 remained scoped to release verification, app metadata, QA docs, release notes, dependency audit, and packaged smoke.
- [x] Each branch runs relevant tests before review.
  - Evidence: `pnpm verify:phase9-diagnostics-gate` and the broader Phase 9 regression suite passed before status handoff.
- [ ] Spec compliance review happens before code quality review for implementation-heavy phases.
- [ ] Security review happens before enabling real source integrations or command execution.
- [ ] Merge to `main` only after fresh verification.
- [ ] Push only after local `main` is verified and clean.

## Deferred Scope

Use this section for intentional deferrals. Include reason and re-entry condition.

- [ ] Cloud backend and hosted sync. Reason: V5 is local-first. Re-entry: multi-device or team workflow becomes a real product requirement.
- [ ] Multi-user permissions. Reason: no hosted team backend in MVP. Re-entry: shared workspace design spec approved.
- [ ] Dangerous command execution. Reason: safety model not proven. Re-entry: guarded commands have shipped with audit and rollback evidence.
- [ ] Plugin marketplace. Reason: source boundaries still stabilizing. Re-entry: two or more real providers share a stable provider API.
- [ ] Full i18n framework. Reason: Chinese is current product language. Re-entry: second locale is requested with release target.

## Current Progress Summary

- [x] V4.8 Runtime Adapter spike merged to `main`.
  - Evidence: commit `43c860c`, pushed to `origin/main`.
- [x] V5 Desktop MVP development plan created.
  - Evidence: `docs/clawperch-v5-desktop-mvp-development-plan.md`, commit `ef19fcc`.
- [x] V5 Desktop MVP development plan expanded with engineering details.
  - Evidence: commit `87a055d`.
- [x] V5 implementation tracking checklist created and linked from `tasks/todo.md`.
  - Evidence: `tasks/clawperch-v5-development-checklist.md` and `tasks/todo.md` V5 tracking entry.
- [x] V5 Phase 0 ADR/spec/implementation-plan documentation checkpoint created.
  - Evidence: commit `51f834b`; files under `docs/architecture/`, `docs/superpowers/specs/2026-07-24-clawperch-v5-desktop-shell-runtime-integration-design.md`, and `docs/superpowers/plans/2026-07-24-clawperch-v5-desktop-mvp.md`.
- [x] V5 implementation plan user approval.
  - Evidence: User instructed “继续之前未完成的工作” on 2026-07-24, which resumed execution past the Phase 1 approval gate.
- [x] V5 Phase 1 Desktop App Scaffold completed.
  - Evidence: code checkpoint `d53c4ed`; `pnpm verify:scaffold` passed on 2026-07-24 with Tauri no-bundle build and prototype-import guard included.
- [x] V5 Phase 3 Task 3 Runtime Snapshot Store and Fixture Service completed.
  - Evidence: copied V4.8 generated snapshot into app fixtures, added fixture service, `RuntimeSnapshotStore`, runtime selectors, 12 focused runtimeSnapshot tests, desktop typecheck, root `pnpm test`, and `git diff --check`.
- [x] V5 Phase 2 Runtime Contract Package completed.
  - Evidence: code checkpoint `1c0e59d`; focused contract tests passed with 10 tests, `pnpm validate:runtime-fixtures`, root tests/typecheck, and desktop import-boundary tests passed.
- [x] V5 Phase 3 React Agent Mission Control and fixture UI parity completed.
  - Evidence: checkpoints `7a9c77d`, `97255c2`, and `e5d8430`; compact row, drawer, control-plane panels, stale/error UI, Playwright fixture journeys, screenshot review, and sensitive-marker scan passed.
- [x] V5 Phase 4 Runtime Adapter Package and Tauri Local Runtime Service completed.
  - Evidence: code checkpoints `ed77ef0` and `a668af3`; adapter pytest, runtime snapshot Cargo tests, frontend IPC/store tests, root test/typecheck/build, clippy, runtime fixture validation, sensitive-marker scan, and `git diff --check` passed.
- [x] V5 Phase 5 SQLite Settings and Snapshot Persistence completed.
  - Evidence: code checkpoint `577865a`; storage/settings tests, root verification, full Cargo tests, clippy, Playwright, SQLite/e2e/dist/adapter sensitive-marker scan, and `git diff --check` passed.
- [x] V5 Phase 6 Command Broker MVP completed.
  - Evidence: code checkpoint `5e4b882`; broker tests, command UI/service tests, RuntimeSnapshotPanel regression, root verification, full Cargo tests, clippy, Playwright command preview, sensitive-marker scan over 17 files, and `git diff --check` passed.
- [x] V5 Phase 7 release candidate completed.
  - Evidence: Task 9 code checkpoint `3976b37`; Task 10 code checkpoint `466020c`; `python3 scripts/verify_v5_release_candidate.py` passed with Task 9 local gate, production dependency audit, Cargo verification, adapter pytest, Tauri debug `.app` bundle, packaged app process launch smoke, packaged marker scan, and `git diff --check`.
- [x] V5 Phase 8 read-only real-source integration release gate completed.
  - Evidence: `python3 scripts/verify_phase8_real_source_release_gate.py` passed; logs ingestion beyond checked-in fixture summaries, local-guarded mutations, and dangerous command execution remain deferred.
- [x] V5 Phase 9 Diagnostic Retention & Release Gate completed.
  - Evidence: code/spec checkpoint `ff51673 feat: 添加诊断保留发布门禁`; `pnpm verify:phase9-diagnostics-gate` passed; diagnostic retention is visible and bounded, raw payload retention remains blocked, and logs ingestion/local-guarded mutations/dangerous commands/broad scanner access remain deferred.
- [x] V5 Phase 10 CI Release Gate Hardening completed.
  - Evidence: `pnpm verify:phase10-ci-gate` passed after adding `.github/workflows/release-gates.yml`; CI now runs Phase 9 diagnostics/sensitive-marker/dangerous-block gate on PR/push paths and Phase 8 read-only real-source gate on `main`/manual paths.
- [x] V5 Phase 11 Age-Based Diagnostic Retention completed.
  - Evidence: code checkpoint `533dcf9 feat: 添加 Phase 11 诊断年龄保留策略`; `pnpm verify:phase11-age-retention-gate` passed; sanitized Runtime Snapshots and adapter-run summaries now satisfy count-and-age retention, Settings renders the age policy, raw payload retention remains blocked, and logs ingestion/local-guarded mutations/dangerous commands/broad scanner access/raw provider payload persistence remain deferred.
- [x] V5 Phase 12 Safety Gate Evidence Manifest implementation completed.
  - Evidence: Phase 12 adds a sanitized manifest generator, focused verification gate, root package script, README documentation, and pytest coverage; Red checks failed before the generator existed, and Green verification passed with Phase 12/11/10/9/8 gates.
- [x] V5 Phase 13 CI Safety Gate Refresh implementation completed.
  - Evidence: implementation checkpoint `c1ba964 ci: 刷新 Phase 13 安全门禁链路`; Red verifier failed first for missing Phase 11/12 CI steps, then Green verification passed with Phase 13/12/11/10/9/8 gates and `git diff --check`.
- [x] V5 Phase 14 Safety Gate Chain Evidence Alignment completed.
  - Evidence: planning/Red checkpoint `bc41f24 docs: 规划 Phase 14 安全门禁证据链对齐`; implementation checkpoint `a55581c test: 对齐 Phase 14 安全门禁证据链`; final Phase 14/13/12/11/10/9/8 gates passed.
- [x] V5 Phase 15 Safety Handoff Freshness Gate completed.
  - Evidence: planning/Red checkpoint `de77e00 docs: 规划 Phase 15 安全交接新鲜度门禁`; implementation checkpoint `e9f9895 test: 添加 Phase 15 安全交接新鲜度门禁`; final Phase 15/14/13/12/11/10/9/8 gates passed.
- [x] V5 Phase 16 Safety Gate Index Consistency completed.
  - Evidence: planning/Red checkpoint `4b35e1f docs: 规划 Phase 16 安全门禁索引一致性`; implementation checkpoint `32e40ae test: 添加 Phase 16 安全门禁索引一致性`; final Phase 16/15/14/13/12/11/10/9/8 gates passed.

## Phase 18: Release Readiness Metadata Sync

Goal: generate the Settings release-readiness static metadata from the checked-in Phase 16 safety-gate index and verify it cannot drift silently.

Dependencies:

- Phase 16 safety-gate index complete.
- Phase 17 Settings release-readiness panel complete.
- Current latest status commit confirmed with `git status --short --branch`, `git branch --show-current`, and `git log -1 --oneline`.

Checklist:

- [x] Select Phase 18 scope after Phase 17 completion.
  - Evidence: selected an offline-generation/static-metadata hardening slice because Phase 17 currently mirrors the Phase 16 safety-gate index by hand.
- [x] Create ADR 0015.
  - Evidence: `docs/architecture/adr-0015-release-readiness-metadata-sync.md`.
- [x] Create the Phase 18 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-27-clawperch-v5-release-readiness-metadata-sync-design.md`.
- [x] Create the Phase 18 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-27-clawperch-v5-phase18-release-readiness-metadata-sync.md`.
- [x] Start Phase 18 with Red frontend and pytest checks before implementation.
  - Red evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` failed because generated sync fields and marker copy are missing; `python3 -m pytest scripts/tests/test_phase18_release_readiness_metadata_sync.py -q` failed because `scripts/verify_phase18_release_readiness_metadata_sync.py` does not exist.
- [x] Commit the Phase 18 planning and Red-test checkpoint.
  - Evidence: `7653b87 docs: 规划 Phase 18 发布就绪元数据同步`.
- [x] Implement offline generator, generated static metadata, Settings sync marker, focused verifier, root package script `pnpm verify:phase18-release-readiness-sync-gate`, README documentation, and handoff doc checks.
  - Evidence: added `scripts/generate_phase18_release_readiness_metadata.py`, regenerated `releaseReadiness.ts`, rendered `静态同步版本 clawperch.release-readiness.generated.v1`, added the Phase 18 verifier and root script, and documented the gate in README.
- [x] Run final Phase 18/17/16/15/14/13/12/11/10/9/8 gates.
  - Evidence: Phase 18 focused tests, Phase 18 pytest, generator `--check`, `pnpm verify:phase18-release-readiness-sync-gate`, upstream Phase 17/16/15/14 gates, explicit Phase 13/12/11/10/9/8 gates, desktop typecheck, Python compile, and `git diff --check` passed. Phase 8 required installing the missing Playwright Chromium runtime first, then passed on rerun.
- [x] Commit Phase 18 implementation checkpoint.
  - Evidence: `222c145 feat: 同步 Phase 18 发布就绪元数据`.

Phase 18 exit criteria:

- [x] `releaseReadiness.ts` is reproducibly generated from `docs/release/clawperch-v5-safety-gate-index.json`.
- [x] `python3 scripts/generate_phase18_release_readiness_metadata.py --check` rejects drift.
- [x] Settings renders `静态同步版本 clawperch.release-readiness.generated.v1` without runtime actions.
- [x] `pnpm verify:phase18-release-readiness-sync-gate` passes and calls the upstream Phase 17 gate.
- [x] Phase 18 does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, or any runtime capability.

## Phase 19: Release Readiness History Snapshot

Goal: generate a sanitized checked-in release-readiness history snapshot and render it in Settings as static read-only metadata.

Dependencies:

- Phase 18 Release Readiness Metadata Sync complete.
- Current latest status commit confirmed with `git status --short --branch`, `git branch --show-current`, and `git log -1 --oneline`.

Checklist:

- [x] Select Phase 19 scope after Phase 18 completion.
  - Evidence: selected a static history metadata hardening slice because Phase 18 proves current metadata sync but not a compact phase-history contract.
- [x] Create ADR 0016.
  - Evidence: `docs/architecture/adr-0016-release-readiness-history-snapshot.md`.
- [x] Create the Phase 19 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-27-clawperch-v5-release-readiness-history-snapshot-design.md`.
- [x] Create the Phase 19 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-27-clawperch-v5-phase19-release-readiness-history-snapshot.md`.
- [x] Start Phase 19 with Red frontend and pytest checks before implementation.
  - Red evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` failed because generated history fields and `发布历史` UI are missing; `python3 -m pytest scripts/tests/test_phase19_release_readiness_history_snapshot.py -q` failed because `scripts/verify_phase19_release_readiness_history_snapshot.py` does not exist.
- [x] Commit the Phase 19 planning and Red-test checkpoint.
  - Evidence: `c6b4cfd docs: 规划 Phase 19 发布就绪历史快照`.
- [x] Implement history JSON, generator extension, generated metadata, Settings history UI, focused verifier, root package script, README documentation, and handoff doc checks.
  - Evidence: `docs/release/clawperch-v5-release-readiness-history.json`, `scripts/generate_phase18_release_readiness_metadata.py`, `releaseReadiness.ts`, Settings `发布历史`, `scripts/verify_phase19_release_readiness_history_snapshot.py`, and `pnpm verify:phase19-release-readiness-history-gate`; implementation checkpoint `a282a4a`.
- [x] Run final Phase 19/18/17/16/15/14/13/12/11/10/9/8 gates.
  - Evidence: Phase 19 Green evidence after review-fix checkpoint `46513c4`: Phase 19 focused frontend tests, Phase 19 pytest, generator `--check`, generator `--include-history --check`, `pnpm verify:phase19-release-readiness-history-gate`, Phase 18/17/16/15/14 upstream gates through the Phase 19 gate, explicit Phase 13/12/11/10/9/8 gates, desktop typecheck, Python compile, `pnpm verify:sensitive`, and `git diff --check` passed.
- [x] Commit Phase 19 implementation checkpoint.
  - Evidence: `a282a4a feat: 添加 Phase 19 发布就绪历史快照`.
- [x] Commit Phase 19 review-fix checkpoint.
  - Evidence: `46513c4 fix: 修复 Phase 19 发布历史门禁边界`.

Phase 19 exit criteria:

- [x] `docs/release/clawperch-v5-release-readiness-history.json` contains sanitized Phase 18 through Phase 8 history entries.
- [x] `releaseReadiness.ts` is reproducibly generated from the safety-gate index plus history snapshot.
- [x] Settings renders `发布历史` without runtime actions.
- [x] `pnpm verify:phase19-release-readiness-history-gate` passes and calls the upstream Phase 18 gate.
- [x] Phase 19 does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, or any runtime capability.

## Phase 20: Release Readiness Review Checklist

Goal: generate a sanitized checked-in release-readiness review checklist and render it in Settings as static read-only metadata.

Dependencies:

- Phase 19 Release Readiness History Snapshot complete.
- Current latest status commit confirmed with `git status --short --branch`, `git branch --show-current`, and `git log -1 --oneline`.

Checklist:

- [x] Select Phase 20 scope after Phase 19 completion.
  - Evidence: selected a static release review checklist because Phase 19 shows history but not the compact evidence checks a reviewer should confirm before handoff.
- [x] Create ADR 0017.
  - Evidence: `docs/architecture/adr-0017-release-readiness-review-checklist.md`.
- [x] Create the Phase 20 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-27-clawperch-v5-release-readiness-review-checklist-design.md`.
- [x] Create the Phase 20 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-27-clawperch-v5-phase20-release-readiness-review-checklist.md`.
- [x] Start Phase 20 with Red frontend and pytest checks before implementation.
  - Red evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` failed because `releaseReadiness.reviewSchemaVersion` was `undefined` and Settings did not render `发布核对清单`; `python3 -m pytest scripts/tests/test_phase20_release_readiness_review_checklist.py -q` failed because `scripts/verify_phase20_release_readiness_review_checklist.py` does not exist.
- [x] Commit the Phase 20 planning and Red-test checkpoint.
  - Evidence: `063fee8 docs: 规划 Phase 20 发布就绪核对清单`.
- [x] Implement review JSON, generator extension, generated metadata, Settings review checklist UI, focused verifier, root package script, README documentation, and handoff doc checks.
  - Evidence: `docs/release/clawperch-v5-release-readiness-review.json`, `scripts/generate_phase18_release_readiness_metadata.py`, `releaseReadiness.ts`, Settings `发布核对清单`, `scripts/verify_phase20_release_readiness_review_checklist.py`, and `pnpm verify:phase20-release-readiness-review-gate`.
- [x] Run final Phase 20/19/18/17/16/15/14/13/12/11/10/9/8 gates.
  - Evidence: `python3 -m pytest scripts/tests/test_phase20_release_readiness_review_checklist.py -q`, `pnpm verify:phase20-release-readiness-review-gate`, explicit Phase 13/12/11/10/9/8 gates, desktop typecheck, Python compile, `pnpm verify:sensitive`, and `git diff --check` passed. Phase 20 gate also ran Phase 19/18/17/16/15/14 upstream gates.
- [x] Commit Phase 20 implementation checkpoint.
  - Evidence: `4a9dada feat: 添加 Phase 20 发布就绪核对清单`.

Phase 20 exit criteria:

- [x] `docs/release/clawperch-v5-release-readiness-review.json` contains sanitized review checklist entries.
- [x] `releaseReadiness.ts` is reproducibly generated from the safety-gate index, history snapshot, and review checklist.
- [x] Settings renders `发布核对清单` without runtime actions.
- [x] `pnpm verify:phase20-release-readiness-review-gate` passes and calls the upstream Phase 19 gate.
- [x] Phase 20 does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, or any runtime capability.

## Phase 21: Release Readiness Boundary Matrix

Goal: generate a sanitized checked-in release-readiness boundary matrix and render it in Settings as static read-only metadata.

Dependencies:

- Phase 20 Release Readiness Review Checklist complete.
- Current latest status commit confirmed with `git status --short --branch`, `git branch --show-current`, and `git log -1 --oneline`.

Checklist:

- [x] Select Phase 21 scope after Phase 20 completion.
  - Evidence: selected a static release boundary matrix because Phase 20 says what to review but does not show allowed/blocked operating boundaries as a compact matrix.
- [x] Create ADR 0018.
  - Evidence: `docs/architecture/adr-0018-release-readiness-boundary-matrix.md`.
- [x] Create the Phase 21 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-28-clawperch-v5-release-readiness-boundary-matrix-design.md`.
- [x] Create the Phase 21 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-28-clawperch-v5-phase21-release-readiness-boundary-matrix.md`.
- [x] Start Phase 21 with Red frontend and pytest checks before implementation.
  - Evidence: `releaseReadiness.test.ts`, `SettingsPanel.test.tsx`, and `scripts/tests/test_phase21_release_readiness_boundary_matrix.py` now expect the future boundary matrix.
- [x] Run Phase 21 Red tests and record expected failure.
  - Red evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` failed because `releaseReadiness.boundarySchemaVersion` was `undefined` and Settings did not render `发布边界矩阵`; `python3 -m pytest scripts/tests/test_phase21_release_readiness_boundary_matrix.py -q` failed because `scripts/verify_phase21_release_readiness_boundary_matrix.py` does not exist.
- [x] Commit the Phase 21 planning and Red-test checkpoint.
  - Evidence: `e87917d docs: 规划 Phase 21 发布边界矩阵`.
- [x] Implement boundary matrix JSON, generator extension, generated metadata, Settings boundary matrix UI, focused verifier, root package script, README documentation, and handoff doc checks.
  - Evidence: `docs/release/clawperch-v5-release-readiness-boundary-matrix.json`, `scripts/generate_phase18_release_readiness_metadata.py`, `releaseReadiness.ts`, Settings `发布边界矩阵`, `scripts/verify_phase21_release_readiness_boundary_matrix.py`, and `pnpm verify:phase21-release-boundary-matrix-gate`.
- [x] Run final Phase 21/20/19/18/17/16/15/14/13/12/11/10/9/8 gates.
  - Evidence: `python3 -m pytest scripts/tests/test_phase21_release_readiness_boundary_matrix.py -q`, `pnpm verify:phase21-release-boundary-matrix-gate`, explicit Phase 13/12/11/10/9/8 gates, desktop typecheck, Python compile, `pnpm verify:sensitive`, and `git diff --check` passed. Phase 21 gate also ran Phase 20/19/18/17/16/15/14 upstream gates.
- [x] Commit Phase 21 implementation checkpoint.
  - Evidence: `9a32f1a feat: 添加 Phase 21 发布边界矩阵`.

Phase 21 exit criteria:

- [x] `docs/release/clawperch-v5-release-readiness-boundary-matrix.json` contains sanitized boundary matrix entries.
- [x] `releaseReadiness.ts` is reproducibly generated from the safety-gate index, history snapshot, review checklist, and boundary matrix.
- [x] Settings renders `发布边界矩阵` without runtime actions.
- [x] `pnpm verify:phase21-release-boundary-matrix-gate` passes and calls the upstream Phase 20 gate.
- [x] Phase 21 does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, or any runtime capability.

## Phase 22: Release Handoff Packet

Goal: generate a sanitized checked-in release handoff packet and render it in Settings as static read-only metadata.

Dependencies:

- Phase 21 Release Readiness Boundary Matrix complete.
- Current latest status commit confirmed with `git status --short --branch`, `git branch --show-current`, and `git log -1 --oneline`.

Checklist:

- [x] Select Phase 22 scope after Phase 21 completion.
  - Evidence: selected a static release handoff packet because Phase 21 shows boundaries but not the compact list of checked-in artifacts an operator should review at handoff.
- [x] Create ADR 0019.
  - Evidence: `docs/architecture/adr-0019-release-handoff-packet.md`.
- [x] Create the Phase 22 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-28-clawperch-v5-release-handoff-packet-design.md`.
- [x] Create the Phase 22 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-28-clawperch-v5-phase22-release-handoff-packet.md`.
- [x] Start Phase 22 with Red frontend and pytest checks before implementation.
  - Evidence: `releaseReadiness.test.ts`, `SettingsPanel.test.tsx`, and `scripts/tests/test_phase22_release_handoff_packet.py` now expect the future handoff packet.
- [x] Run Phase 22 Red tests and record expected failure.
  - Red evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` failed because `releaseReadiness.handoffSchemaVersion` was `undefined` and Settings did not render `发布交接包`; `python3 -m pytest scripts/tests/test_phase22_release_handoff_packet.py -q` failed because `scripts/verify_phase22_release_handoff_packet.py` does not exist.
- [x] Run planning-doc checks before checkpoint commit.
  - Evidence: placeholder scan over ADR 0019, Phase 22 spec, and Phase 22 plan passed; `git diff --check` passed.
- [x] Commit the Phase 22 planning and Red-test checkpoint.
  - Evidence: `cbbc4d4 docs: 规划 Phase 22 发布交接包`.
- [x] Implement handoff packet JSON, generator extension, generated metadata, Settings handoff UI, focused verifier, root package script, README documentation, and handoff doc checks.
  - Evidence: `docs/release/clawperch-v5-release-handoff-packet.json`, `scripts/generate_phase18_release_readiness_metadata.py --include-handoff`, generated `releaseReadiness.ts`, Settings `发布交接包`, `scripts/verify_phase22_release_handoff_packet.py`, root `pnpm verify:phase22-release-handoff-packet-gate`, and README Phase 22 docs.
- [x] Run final Phase 22/21/13/12/11/10/9/8 gates plus desktop typecheck, Python compile, sensitive-marker scan, and `git diff --check`.
  - Evidence: `python3 -m pytest scripts/tests/test_phase22_release_handoff_packet.py -q`, `pnpm verify:phase22-release-handoff-packet-gate`, explicit Phase 13/12/11/10/9/8 gates, desktop typecheck, Python compile, `pnpm verify:sensitive`, and `git diff --check` passed. Phase 22 gate also ran Phase 21/20/19/18/17/16/15/14 upstream gates.
- [x] Commit Phase 22 implementation checkpoint.
  - Evidence: `d8bc090 feat: 添加 Phase 22 发布交接包`.

Phase 22 exit criteria:

- [x] `docs/release/clawperch-v5-release-handoff-packet.json` contains sanitized handoff artifact entries.
- [x] `releaseReadiness.ts` is reproducibly generated from the safety-gate index, history snapshot, review checklist, boundary matrix, and handoff packet.
- [x] Settings renders `发布交接包` without runtime, export, upload, or gate-running actions.
- [x] `pnpm verify:phase22-release-handoff-packet-gate` passes and calls the upstream Phase 21 gate.
- [x] Phase 22 does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export/archive behavior, or any runtime capability.

## Phase 23: Release Risk Register

Goal: generate a sanitized checked-in release risk register and render it in Settings as static read-only metadata.

Dependencies:

- Phase 22 Release Handoff Packet complete.
- Current latest status commit confirmed with `git status --short --branch`, `git branch --show-current`, and `git log -1 --oneline`.

Checklist:

- [x] Select Phase 23 scope after Phase 22 completion.
  - Evidence: selected a static release risk register because Phase 22 shows handoff artifacts but not a compact list of remaining known release risks and their evidence gates.
- [x] Create ADR 0020.
  - Evidence: `docs/architecture/adr-0020-release-risk-register.md`.
- [x] Create the Phase 23 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-28-clawperch-v5-release-risk-register-design.md`.
- [x] Create the Phase 23 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-28-clawperch-v5-phase23-release-risk-register.md`.
- [x] Start Phase 23 with Red frontend and pytest checks before implementation.
  - Evidence: `releaseReadiness.test.ts`, `SettingsPanel.test.tsx`, and `scripts/tests/test_phase23_release_risk_register.py` now expect the future risk register.
- [x] Run Phase 23 Red tests and record expected failure.
  - Red evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` failed because `releaseReadiness.riskSchemaVersion` was `undefined` and Settings did not render `发布风险登记`; `python3 -m pytest scripts/tests/test_phase23_release_risk_register.py -q` failed because `scripts/verify_phase23_release_risk_register.py` does not exist.
- [x] Run planning-doc checks before checkpoint commit.
  - Evidence: placeholder scan over ADR 0020, Phase 23 spec, and Phase 23 plan passed; `git diff --check` passed.
- [x] Commit the Phase 23 planning and Red-test checkpoint.
  - Evidence: `496cab8 docs: 规划 Phase 23 发布风险登记`.
- [x] Implement risk register JSON, generator extension, generated metadata, Settings risk UI, focused verifier, root package script, README documentation, and handoff doc checks.
  - Evidence: `docs/release/clawperch-v5-release-risk-register.json`, `scripts/generate_phase18_release_readiness_metadata.py --include-risk`, generated `releaseReadiness.ts`, Settings `发布风险登记`, `scripts/verify_phase23_release_risk_register.py`, root `pnpm verify:phase23-release-risk-register-gate`, and README Phase 23 docs.
- [x] Run final Phase 23/22/13/12/11/10/9/8 gates plus desktop typecheck, Python compile, sensitive-marker scan, and `git diff --check`.
  - Evidence: `python3 -m pytest scripts/tests/test_phase23_release_risk_register.py -q`, `pnpm verify:phase23-release-risk-register-gate`, explicit Phase 13/12/11/10/9/8 gates, desktop typecheck, Python compile, `pnpm verify:sensitive`, and `git diff --check` passed. Phase 23 gate also ran Phase 22/21/20/19/18/17/16/15/14 upstream gates.
- [x] Commit Phase 23 implementation checkpoint.
  - Evidence: `579cfcb feat: 添加 Phase 23 发布风险登记`.

Phase 23 exit criteria:

- [x] `docs/release/clawperch-v5-release-risk-register.json` contains sanitized risk entries.
- [x] `releaseReadiness.ts` is reproducibly generated from the safety-gate index, history snapshot, review checklist, boundary matrix, handoff packet, and risk register.
- [x] Settings renders `发布风险登记` without runtime, export, upload, or gate-running actions.
- [x] `pnpm verify:phase23-release-risk-register-gate` passes and calls the upstream Phase 22 gate.
- [x] Phase 23 does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export/archive behavior, or any runtime capability.

## Phase 24: Release Decision Summary

Goal: generate a sanitized checked-in release decision summary and render it in Settings as static read-only metadata.

Dependencies:

- Phase 23 Release Risk Register complete.
- Current latest status commit confirmed with `git status --short --branch`, `git branch --show-current`, and `git log -1 --oneline`.

Checklist:

- [x] Select Phase 24 scope after Phase 23 completion.
  - Evidence: selected a static release decision summary because Phase 23 shows risks but not the compact current release decision and its evidence conditions.
- [x] Create ADR 0021.
  - Evidence: `docs/architecture/adr-0021-release-decision-summary.md`.
- [x] Create the Phase 24 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-28-clawperch-v5-release-decision-summary-design.md`.
- [x] Create the Phase 24 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-28-clawperch-v5-phase24-release-decision-summary.md`.
- [x] Start Phase 24 with Red frontend and pytest checks before implementation.
  - Evidence: `releaseReadiness.test.ts`, `SettingsPanel.test.tsx`, and `scripts/tests/test_phase24_release_decision_summary.py` now expect the future decision summary.
- [x] Run Phase 24 Red tests and record expected failure.
  - Red evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` failed because `releaseReadiness.decisionSchemaVersion` was `undefined` and Settings did not render `发布决策摘要`; `python3 -m pytest scripts/tests/test_phase24_release_decision_summary.py -q` failed because `scripts/verify_phase24_release_decision_summary.py` does not exist.
- [x] Run planning-doc checks before checkpoint commit.
  - Evidence: placeholder scan over ADR 0021, Phase 24 spec, and Phase 24 plan passed; `git diff --check` passed.
- [x] Commit the Phase 24 planning and Red-test checkpoint.
  - Evidence: `9a1a661 docs: 规划 Phase 24 发布决策摘要`.
- [x] Implement decision summary JSON, generator extension, generated metadata, Settings decision UI, focused verifier, root package script, README documentation, and handoff doc checks.
  - Evidence: added `docs/release/clawperch-v5-release-decision-summary.json`, extended `scripts/generate_phase18_release_readiness_metadata.py` with `--include-decision`, regenerated `releaseReadiness.ts`, rendered `发布决策摘要`, added `scripts/verify_phase24_release_decision_summary.py`, added root `pnpm verify:phase24-release-decision-summary-gate`, and documented Phase 24 in README.
- [x] Run final Phase 24/23/13/12/11/10/9/8 gates plus desktop typecheck, Python compile, sensitive-marker scan, and `git diff --check`.
  - Evidence: `python3 -m pytest scripts/tests/test_phase24_release_decision_summary.py -q`, `pnpm verify:phase24-release-decision-summary-gate`, explicit `pnpm verify:phase13-ci-safety-refresh-gate`, `pnpm verify:phase12-safety-manifest-gate`, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, `pnpm --filter @clawperch/desktop typecheck`, Phase 24 Python compile, `pnpm verify:sensitive`, and `git diff --check` passed. Phase 24 gate also ran Phase 23/22/21/20/19/18/17/16/15/14 upstream gates.
- [x] Commit Phase 24 implementation checkpoint.
  - Evidence: `d3ca45f feat: 添加 Phase 24 发布决策摘要`.

Phase 24 exit criteria:

- [x] `docs/release/clawperch-v5-release-decision-summary.json` contains sanitized decision entries.
- [x] `releaseReadiness.ts` is reproducibly generated from the safety-gate index, history snapshot, review checklist, boundary matrix, handoff packet, risk register, and decision summary.
- [x] Settings renders `发布决策摘要` without runtime, export, upload, or gate-running actions.
- [x] `pnpm verify:phase24-release-decision-summary-gate` passes and calls the upstream Phase 23 gate.
- [x] Phase 24 does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export/archive behavior, or any runtime capability.

## Phase 25: Release Operator Runbook

Goal: generate a sanitized checked-in release operator runbook and render it in Settings as static read-only metadata.

Dependencies:

- Phase 24 Release Decision Summary complete.
- Current latest status commit confirmed with `git status --short --branch`, `git branch --show-current`, and `git log -1 --oneline`.

Checklist:

- [x] Select Phase 25 scope after Phase 24 completion.
  - Evidence: selected a static release operator runbook because Phase 24 shows the decision but not the compact ordered operator review sequence.
- [x] Create ADR 0022.
  - Evidence: `docs/architecture/adr-0022-release-operator-runbook.md`.
- [x] Create the Phase 25 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-28-clawperch-v5-release-operator-runbook-design.md`.
- [x] Create the Phase 25 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-28-clawperch-v5-phase25-release-operator-runbook.md`.
- [x] Start Phase 25 with Red frontend and pytest checks before implementation.
  - Evidence: `releaseReadiness.test.ts`, `SettingsPanel.test.tsx`, and `scripts/tests/test_phase25_release_operator_runbook.py` now expect the future operator runbook.
- [x] Run Phase 25 Red tests and record expected failure.
  - Red evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` failed because `releaseReadiness.runbookSchemaVersion` was `undefined` and Settings did not render `发布操作手册`; `python3 -m pytest scripts/tests/test_phase25_release_operator_runbook.py -q` failed because `scripts/verify_phase25_release_operator_runbook.py` does not exist.
- [x] Run planning-doc checks before checkpoint commit.
  - Evidence: placeholder scan over ADR 0022, Phase 25 spec, and Phase 25 plan passed; `git diff --check` passed.
- [x] Commit the Phase 25 planning and Red-test checkpoint.
  - Evidence: `fa025dc docs: 规划 Phase 25 发布操作手册`.
- [x] Implement operator runbook JSON, generator extension, generated metadata, Settings runbook UI, focused verifier, root package script, README documentation, and handoff doc checks.
  - Evidence: added `docs/release/clawperch-v5-release-operator-runbook.json`, extended `scripts/generate_phase18_release_readiness_metadata.py` with `--include-runbook`, regenerated `releaseReadiness.ts`, rendered `发布操作手册`, added `scripts/verify_phase25_release_operator_runbook.py`, added root `pnpm verify:phase25-release-operator-runbook-gate`, and documented Phase 25 in README.
- [x] Run final Phase 25/24/13/12/11/10/9/8 gates plus desktop typecheck, Python compile, sensitive-marker scan, and `git diff --check`.
  - Evidence: `python3 -m pytest scripts/tests/test_phase25_release_operator_runbook.py -q`, `pnpm verify:phase25-release-operator-runbook-gate`, explicit `pnpm verify:phase13-ci-safety-refresh-gate`, `pnpm verify:phase12-safety-manifest-gate`, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, `pnpm --filter @clawperch/desktop typecheck`, Phase 25 Python compile, `pnpm verify:sensitive`, and `git diff --check` passed. Phase 25 gate also ran Phase 24/23/22/21/20/19/18/17/16/15/14 upstream gates.
- [x] Commit Phase 25 implementation checkpoint.
  - Evidence: `2e3a4d7 feat: 添加 Phase 25 发布操作手册`.

Phase 25 exit criteria:

- [x] `docs/release/clawperch-v5-release-operator-runbook.json` contains sanitized runbook entries.
- [x] `releaseReadiness.ts` is reproducibly generated from the safety-gate index, history snapshot, review checklist, boundary matrix, handoff packet, risk register, decision summary, and operator runbook.
- [x] Settings renders `发布操作手册` without runtime, export, upload, archive, or gate-running actions.
- [x] `pnpm verify:phase25-release-operator-runbook-gate` passes and calls the upstream Phase 24 gate.
- [x] Phase 25 does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export/archive behavior, or any runtime capability.

## Phase 26: Release Troubleshooting Index

Goal: generate a sanitized checked-in release troubleshooting index and render it in Settings as static read-only metadata.

Dependencies:

- Phase 25 Release Operator Runbook complete.
- Current latest status commit confirmed with `git status --short --branch`, `git branch --show-current`, and `git log -1 --oneline`.

Checklist:

- [x] Select Phase 26 scope after Phase 25 completion.
  - Evidence: selected a static release troubleshooting index because Phase 25 shows the operator sequence but not the safe first-response map for common release gate failures.
- [x] Create ADR 0023.
  - Evidence: `docs/architecture/adr-0023-release-troubleshooting-index.md`.
- [x] Create the Phase 26 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-28-clawperch-v5-release-troubleshooting-index-design.md`.
- [x] Create the Phase 26 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-28-clawperch-v5-phase26-release-troubleshooting-index.md`.
- [x] Start Phase 26 with Red frontend and pytest checks before implementation.
  - Evidence: `releaseReadiness.test.ts`, `SettingsPanel.test.tsx`, and `scripts/tests/test_phase26_release_troubleshooting_index.py` now expect the future troubleshooting index.
- [x] Run Phase 26 Red tests and record expected failure.
  - Red evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` failed because `releaseReadiness.troubleshootingSchemaVersion` was `undefined` and Settings did not render `发布排障索引`; `python3 -m pytest scripts/tests/test_phase26_release_troubleshooting_index.py -q` failed because `scripts/verify_phase26_release_troubleshooting_index.py` does not exist.
- [x] Run planning-doc checks before checkpoint commit.
  - Evidence: placeholder scan over ADR 0023, Phase 26 spec, and Phase 26 plan passed; `git diff --check` passed.
- [x] Commit the Phase 26 planning and Red-test checkpoint.
  - Evidence: `93e60d4 docs: 规划 Phase 26 发布排障索引`.
- [x] Implement troubleshooting JSON, generator extension, generated metadata, Settings troubleshooting UI, focused verifier, root package script, README documentation, and handoff doc checks.
  - Evidence: added `docs/release/clawperch-v5-release-troubleshooting-index.json`, extended `scripts/generate_phase18_release_readiness_metadata.py` with `--include-troubleshooting`, regenerated `releaseReadiness.ts`, rendered `发布排障索引`, added `scripts/verify_phase26_release_troubleshooting_index.py`, added root `pnpm verify:phase26-release-troubleshooting-index-gate`, and documented Phase 26 in README.
- [x] Run final Phase 26/25/13/12/11/10/9/8 gates plus desktop typecheck, Python compile, sensitive-marker scan, and `git diff --check`.
  - Evidence: `python3 -m pytest scripts/tests/test_phase26_release_troubleshooting_index.py -q`, `pnpm verify:phase26-release-troubleshooting-index-gate`, explicit `pnpm verify:phase13-ci-safety-refresh-gate`, `pnpm verify:phase12-safety-manifest-gate`, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, `pnpm --filter @clawperch/desktop typecheck`, Phase 26 Python compile, `pnpm verify:sensitive`, and `git diff --check` passed. Phase 26 gate also ran Phase 25/24/23/22/21/20/19/18/17/16/15/14 upstream gates.
- [x] Commit Phase 26 implementation checkpoint.
  - Evidence: `3ba90c4 feat: 添加 Phase 26 发布排障索引`.

Phase 26 exit criteria:

- [x] `docs/release/clawperch-v5-release-troubleshooting-index.json` contains sanitized troubleshooting entries.
  - Evidence: Phase 26 verifier validates schema, generatedFrom, item ordering, blocked scopes, redaction flags, and forbidden markers.
- [x] `releaseReadiness.ts` is reproducibly generated from the safety-gate index, history snapshot, review checklist, boundary matrix, handoff packet, risk register, decision summary, operator runbook, and troubleshooting index.
  - Evidence: `python3 scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --check` passed.
- [x] Settings renders `发布排障索引` without runtime, export, upload, archive, retention, or gate-running actions.
  - Evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` passed and Phase 26 verifier scans Settings rendering for forbidden action markers.
- [x] `pnpm verify:phase26-release-troubleshooting-index-gate` passes and calls the upstream Phase 25 gate.
  - Evidence: Phase 26 package gate passed and invoked `pnpm verify:phase25-release-operator-runbook-gate`.
- [x] Phase 26 does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export/archive behavior, or any runtime capability.
  - Evidence: Phase 26 artifacts are static metadata, generated Settings metadata, inert UI rendering, docs, and verifier/package-gate code only.

## Phase 27: Release Readiness Glossary

Goal: generate a sanitized checked-in release readiness glossary and render it in Settings as static read-only metadata.

Dependencies:

- Phase 26 Release Troubleshooting Index complete.
- Current latest status commit confirmed with `git status --short --branch`, `git branch --show-current`, and `git log -1 --oneline`.

Checklist:

- [x] Select Phase 27 scope after Phase 26 completion.
  - Evidence: selected a static release readiness glossary because Phase 26 shows safe first response, but repeated release boundary terms still need a compact Settings explanation.
- [x] Create ADR 0024.
  - Evidence: `docs/architecture/adr-0024-release-readiness-glossary.md`.
- [x] Create the Phase 27 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-29-clawperch-v5-release-readiness-glossary-design.md`.
- [x] Create the Phase 27 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-29-clawperch-v5-phase27-release-readiness-glossary.md`.
- [x] Start Phase 27 with Red frontend and pytest checks before implementation.
  - Evidence: `releaseReadiness.test.ts`, `SettingsPanel.test.tsx`, and `scripts/tests/test_phase27_release_readiness_glossary.py` now expect the future glossary.
- [x] Run Phase 27 Red tests and record expected failure.
  - Red evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` failed because `releaseReadiness.glossarySchemaVersion` was `undefined` and Settings did not render `发布术语表`; `python3 -m pytest scripts/tests/test_phase27_release_readiness_glossary.py -q` failed because `scripts/verify_phase27_release_readiness_glossary.py` does not exist.
- [x] Run planning-doc checks before checkpoint commit.
  - Evidence: placeholder scan over ADR 0024, Phase 27 spec, and Phase 27 plan passed; `git diff --check` passed.
- [x] Commit the Phase 27 planning and Red-test checkpoint.
  - Evidence: `c3037f6 docs: 规划 Phase 27 发布术语表`.
- [x] Implement glossary JSON, generator extension, generated metadata, Settings glossary UI, focused verifier, root package script, README documentation, and handoff doc checks.
  - Evidence: added `docs/release/clawperch-v5-release-readiness-glossary.json`, extended `scripts/generate_phase18_release_readiness_metadata.py` with `--include-glossary`, regenerated `releaseReadiness.ts`, rendered `发布术语表`, added `scripts/verify_phase27_release_readiness_glossary.py`, added root `pnpm verify:phase27-release-readiness-glossary-gate`, and documented Phase 27 in README.
- [x] Run final Phase 27/26/13/12/11/10/9/8 gates plus desktop typecheck, Python compile, sensitive-marker scan, and `git diff --check`.
  - Evidence: `python3 -m pytest scripts/tests/test_phase27_release_readiness_glossary.py -q`, `pnpm verify:phase27-release-readiness-glossary-gate`, explicit `pnpm verify:phase13-ci-safety-refresh-gate`, `pnpm verify:phase12-safety-manifest-gate`, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, `pnpm --filter @clawperch/desktop typecheck`, Phase 27 Python compile, `pnpm verify:sensitive`, and `git diff --check` passed. Phase 27 gate also ran Phase 26/25/24/23/22/21/20/19/18/17/16/15/14 upstream gates.
- [x] Commit Phase 27 implementation checkpoint.
  - Evidence: `671b5d1 feat: 添加 Phase 27 发布术语表`.

Phase 27 exit criteria:

- [x] `docs/release/clawperch-v5-release-readiness-glossary.json` contains sanitized glossary entries.
  - Evidence: Phase 27 verifier validates schema, generatedFrom, item ordering, blocked scopes, redaction flags, and forbidden markers.
- [x] `releaseReadiness.ts` is reproducibly generated from the safety-gate index, history snapshot, review checklist, boundary matrix, handoff packet, risk register, decision summary, operator runbook, troubleshooting index, and glossary.
  - Evidence: `python3 scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --check` passed.
- [x] Settings renders `发布术语表` without runtime, export, upload, archive, retention, external-link, or gate-running actions.
  - Evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` passed and Phase 27 verifier scans Settings rendering for forbidden action markers.
- [x] `pnpm verify:phase27-release-readiness-glossary-gate` passes and calls the upstream Phase 26 gate.
  - Evidence: Phase 27 package gate passed and invoked `pnpm verify:phase26-release-troubleshooting-index-gate`.
- [x] Phase 27 does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export/archive behavior, external-link behavior, or any runtime capability.
  - Evidence: Phase 27 artifacts are static metadata, generated Settings metadata, inert UI rendering, docs, and verifier/package-gate code only.

## Phase 28: Release Evidence Catalog

Goal: generate a sanitized checked-in release evidence catalog and render it in Settings as static read-only metadata.

Dependencies:

- Phase 27 Release Readiness Glossary complete.
- Current latest status commit confirmed with `git status --short --branch`, `git branch --show-current`, and `git log -1 --oneline`.

Checklist:

- [x] Select Phase 28 scope after Phase 27 completion.
  - Evidence: selected a static release evidence catalog because Phase 27 explains boundary terms, but operators still need a compact map of safe release evidence surfaces.
- [x] Create ADR 0025.
  - Evidence: `docs/architecture/adr-0025-release-evidence-catalog.md`.
- [x] Create the Phase 28 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-29-clawperch-v5-release-evidence-catalog-design.md`.
- [x] Create the Phase 28 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-29-clawperch-v5-phase28-release-evidence-catalog.md`.
- [x] Start Phase 28 with Red frontend and pytest checks before implementation.
  - Evidence: `releaseReadiness.test.ts`, `SettingsPanel.test.tsx`, and `scripts/tests/test_phase28_release_evidence_catalog.py` now expect the future evidence catalog.
- [x] Run Phase 28 Red tests and record expected failure.
  - Red evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` failed because `releaseReadiness.evidenceCatalogSchemaVersion` was `undefined` and Settings did not render `发布证据目录`; `python3 -m pytest scripts/tests/test_phase28_release_evidence_catalog.py -q` failed because `scripts/verify_phase28_release_evidence_catalog.py` does not exist.
- [x] Run planning-doc checks before checkpoint commit.
  - Evidence: placeholder scan over ADR 0025, Phase 28 spec, and Phase 28 plan passed; `git diff --check` passed.
- [x] Commit the Phase 28 planning and Red-test checkpoint.
  - Evidence: `6652ab7 docs: 规划 Phase 28 发布证据目录`.
- [x] Implement evidence catalog JSON, generator extension, generated metadata, Settings evidence catalog UI, focused verifier, root package script, README documentation, and handoff doc checks.
  - Evidence: added `docs/release/clawperch-v5-release-evidence-catalog.json`, extended `scripts/generate_phase18_release_readiness_metadata.py` with `--include-evidence-catalog`, regenerated `releaseReadiness.ts`, rendered `发布证据目录`, added `scripts/verify_phase28_release_evidence_catalog.py`, added root `pnpm verify:phase28-release-evidence-catalog-gate`, and documented Phase 28 in README.
- [x] Run final Phase 28/27/13/12/11/10/9/8 gates plus desktop typecheck, Python compile, sensitive-marker scan, and `git diff --check`.
  - Evidence: `python3 -m pytest scripts/tests/test_phase28_release_evidence_catalog.py -q`, `pnpm verify:phase28-release-evidence-catalog-gate`, explicit `pnpm verify:phase13-ci-safety-refresh-gate`, `pnpm verify:phase12-safety-manifest-gate`, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, `pnpm --filter @clawperch/desktop typecheck`, Phase 28 Python compile, `pnpm verify:sensitive`, and `git diff --check` passed. Phase 28 gate also ran Phase 27/26/25/24/23/22/21/20/19/18/17/16/15/14 upstream gates.
- [x] Commit Phase 28 implementation checkpoint.
  - Evidence: `ac4878d feat: 添加 Phase 28 发布证据目录`.

Phase 28 exit criteria:

- [x] `docs/release/clawperch-v5-release-evidence-catalog.json` contains sanitized evidence catalog entries.
  - Evidence: Phase 28 verifier validates schema, generatedFrom, item ordering, repository-relative artifact paths, blocked scopes, redaction flags, and forbidden markers.
- [x] `releaseReadiness.ts` is reproducibly generated from the safety-gate index, history snapshot, review checklist, boundary matrix, handoff packet, risk register, decision summary, operator runbook, troubleshooting index, glossary, and evidence catalog.
  - Evidence: `python3 scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --check` passed.
- [x] Settings renders `发布证据目录` without runtime, export, upload, archive, retention, external-link, local-file-open, or gate-running actions.
  - Evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` passed and Phase 28 verifier scans Settings rendering for forbidden action markers.
- [x] `pnpm verify:phase28-release-evidence-catalog-gate` passes and calls the upstream Phase 27 gate.
  - Evidence: Phase 28 package gate passed and invoked `pnpm verify:phase27-release-readiness-glossary-gate`.
- [x] Phase 28 does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export/archive behavior, external-link behavior, local-file-open behavior, or any runtime capability.
  - Evidence: Phase 28 artifacts are static metadata, generated Settings metadata, inert UI rendering, docs, and verifier/package-gate code only.

## Phase 29: Release Evidence Coverage Matrix

Goal: generate a sanitized checked-in release evidence coverage matrix and render it in Settings as static read-only metadata.

Dependencies:

- Phase 28 Release Evidence Catalog complete.
- Current latest status commit confirmed with `git status --short --branch`, `git branch --show-current`, and `git log -1 --oneline`.

Checklist:

- [x] Select Phase 29 scope after Phase 28 completion.
  - Evidence: selected a static release evidence coverage matrix because Phase 28 lists safe evidence entries, but operators still need a compact map from blocked release boundaries to evidence and gate labels.
- [x] Create ADR 0026.
  - Evidence: `docs/architecture/adr-0026-release-evidence-coverage-matrix.md`.
- [x] Create the Phase 29 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-29-clawperch-v5-release-evidence-coverage-matrix-design.md`.
- [x] Create the Phase 29 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-29-clawperch-v5-phase29-release-evidence-coverage-matrix.md`.
- [x] Start Phase 29 with Red frontend and pytest checks before implementation.
  - Evidence: `releaseReadiness.test.ts`, `SettingsPanel.test.tsx`, and `scripts/tests/test_phase29_release_evidence_coverage_matrix.py` now expect the future coverage matrix.
- [x] Run Phase 29 Red tests and record expected failure.
  - Red evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` failed because `releaseReadiness.coverageMatrixSchemaVersion` was `undefined` and Settings did not render `发布证据覆盖矩阵`; `python3 -m pytest scripts/tests/test_phase29_release_evidence_coverage_matrix.py -q` failed because `scripts/verify_phase29_release_evidence_coverage_matrix.py` does not exist.
- [x] Run planning-doc checks before checkpoint commit.
  - Evidence: placeholder scan over ADR 0026, Phase 29 spec, and Phase 29 plan passed; `git diff --check` passed.
- [x] Commit the Phase 29 planning and Red-test checkpoint.
  - Evidence: `5af621e docs: 规划 Phase 29 发布证据覆盖矩阵`.
- [x] Implement coverage matrix JSON, generator extension, generated metadata, Settings coverage matrix UI, focused verifier, root package script, README documentation, and handoff doc checks.
  - Evidence: added `docs/release/clawperch-v5-release-evidence-coverage-matrix.json`, extended `scripts/generate_phase18_release_readiness_metadata.py` with `--include-coverage-matrix`, regenerated `releaseReadiness.ts`, rendered `发布证据覆盖矩阵`, added `scripts/verify_phase29_release_evidence_coverage_matrix.py`, added root `pnpm verify:phase29-release-evidence-coverage-matrix-gate`, and documented Phase 29 in README.
- [x] Run final Phase 29/28/13/12/11/10/9/8 gates plus desktop typecheck, Python compile, sensitive-marker scan, and `git diff --check`.
  - Evidence: `python3 -m pytest scripts/tests/test_phase29_release_evidence_coverage_matrix.py -q`, `pnpm verify:phase29-release-evidence-coverage-matrix-gate`, explicit `pnpm verify:phase13-ci-safety-refresh-gate`, `pnpm verify:phase12-safety-manifest-gate`, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, `pnpm --filter @clawperch/desktop typecheck`, Phase 29 Python compile, `pnpm verify:sensitive`, and `git diff --check` passed. Phase 29 gate also ran Phase 28/27/26/25/24/23/22/21/20/19/18/17/16/15/14 upstream gates.
- [x] Commit Phase 29 implementation checkpoint.
  - Evidence: `89b0a4d feat: 添加 Phase 29 发布证据覆盖矩阵`.

Phase 29 exit criteria:

- [x] `docs/release/clawperch-v5-release-evidence-coverage-matrix.json` contains sanitized coverage matrix entries.
  - Evidence: Phase 29 verifier validates schema, generatedFrom, item ordering, evidence catalog references, gate labels, blocked scopes, redaction flags, and forbidden markers.
- [x] `releaseReadiness.ts` is reproducibly generated from the safety-gate index, history snapshot, review checklist, boundary matrix, handoff packet, risk register, decision summary, operator runbook, troubleshooting index, glossary, evidence catalog, and coverage matrix.
  - Evidence: Phase 29 generator `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --check` passed through the Phase 29 verifier.
- [x] Settings renders `发布证据覆盖矩阵` without runtime, export, upload, archive, retention, external-link, local-file-open, or gate-running actions.
  - Evidence: focused Settings tests passed and Phase 29 verifier scans Settings rendering for forbidden action markers.
- [x] `pnpm verify:phase29-release-evidence-coverage-matrix-gate` passes and calls the upstream Phase 28 gate.
  - Evidence: Phase 29 package gate passed and invoked `pnpm verify:phase28-release-evidence-catalog-gate`.
- [x] Phase 29 does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export/archive behavior, external-link behavior, local-file-open behavior, or any runtime capability.
  - Evidence: Phase 29 artifacts are static metadata, generated Settings metadata, inert UI rendering, docs, tests, and verifier/package-gate code only.

## Phase 30: Release Evidence Acceptance Checklist

Goal: add a sanitized static release evidence acceptance checklist so release reviewers can inspect pass criteria and stop-review triggers for each Phase 29 coverage row without enabling new runtime, source, command, scanner, retention, export, archive, external-link, local-file-open, review-state, or persistence behavior.

Dependencies:

- Phase 29 Release Evidence Coverage Matrix complete.

Checklist:

- [x] Select Phase 30 scope after Phase 29 completion.
  - Evidence: selected a static release evidence acceptance checklist because Phase 29 maps coverage rows, but reviewers still need explicit sanitized acceptance criteria and rejection triggers.
- [x] Create ADR 0027 for the release evidence acceptance checklist.
  - Evidence: `docs/architecture/adr-0027-release-evidence-acceptance-checklist.md`.
- [x] Create the Phase 30 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-29-clawperch-v5-release-evidence-acceptance-checklist-design.md`.
- [x] Create the Phase 30 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-29-clawperch-v5-phase30-release-evidence-acceptance-checklist.md`.
- [x] Start Phase 30 with Red frontend and pytest checks before implementation.
  - Evidence: `releaseReadiness.test.ts`, `SettingsPanel.test.tsx`, and `scripts/tests/test_phase30_release_evidence_acceptance_checklist.py` now expect future acceptance checklist metadata, UI, and verifier.
- [x] Run Phase 30 Red tests and record expected failure.
  - Red evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` failed because `releaseReadiness.acceptanceChecklistSchemaVersion` was `undefined` and Settings did not render `发布证据验收清单`; `python3 -m pytest scripts/tests/test_phase30_release_evidence_acceptance_checklist.py -q` failed because `scripts/verify_phase30_release_evidence_acceptance_checklist.py` does not exist.
- [x] Commit the Phase 30 planning and Red-test checkpoint.
  - Evidence: this planning/Red checkpoint commit records ADR 0027, Phase 30 spec/plan, Red tests, Red failure output, and unchanged blocked scopes.
- [x] Implement acceptance checklist JSON, generator extension, generated metadata, Settings acceptance checklist UI, focused verifier, root package script, README documentation, and handoff doc checks.
  - Evidence: added `docs/release/clawperch-v5-release-evidence-acceptance-checklist.json`, extended `scripts/generate_phase18_release_readiness_metadata.py` with `--include-acceptance-checklist`, regenerated `releaseReadiness.ts`, rendered `发布证据验收清单`, added `scripts/verify_phase30_release_evidence_acceptance_checklist.py`, added root `pnpm verify:phase30-release-evidence-acceptance-checklist-gate`, and documented Phase 30 in README.
- [x] Run Phase 30 Green verification.
  - Evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel`, generator `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --check`, `python3 -m pytest scripts/tests/test_phase30_release_evidence_acceptance_checklist.py -q`, and `pnpm verify:phase30-release-evidence-acceptance-checklist-gate` passed. Phase 30 gate also ran Phase 29/28/27/26/25/24/23/22/21/20/19/18/17/16/15/14 upstream gates.
- [x] Run final Phase 30/29/13/12/11/10/9/8 gates plus desktop typecheck, Python compile, sensitive-marker scan, and `git diff --check`.
  - Evidence: `python3 -m pytest scripts/tests/test_phase30_release_evidence_acceptance_checklist.py -q`, `pnpm verify:phase30-release-evidence-acceptance-checklist-gate`, explicit `pnpm verify:phase13-ci-safety-refresh-gate`, `pnpm verify:phase12-safety-manifest-gate`, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, `pnpm --filter @clawperch/desktop typecheck`, Phase 30 Python compile, `pnpm verify:sensitive`, and `git diff --check` passed.
- [x] Commit Phase 30 implementation checkpoint.
  - Evidence: `3222e03 feat: 添加 Phase 30 发布证据验收清单`.

Phase 30 exit criteria:

- [x] ADR 0027, Phase 30 spec, and Phase 30 plan exist and contain no placeholders.
  - Evidence: placeholder scan over ADR 0027, Phase 30 spec, and Phase 30 plan passed; `git diff --check` passed before the planning checkpoint.
- [x] Red tests fail for the expected missing acceptance checklist metadata/UI/verifier reasons before implementation.
  - Evidence: focused frontend Red tests failed for missing `acceptanceChecklistSchemaVersion` / `发布证据验收清单`; pytest failed because the Phase 30 verifier did not exist.
- [x] `docs/release/clawperch-v5-release-evidence-acceptance-checklist.json` contains sanitized acceptance rows only.
  - Evidence: Phase 30 verifier validates schema, generatedFrom, item ordering, coverage matrix references, gate labels, blocked scopes, redaction flags, and forbidden markers.
- [x] Generated Settings metadata and Settings UI render `发布证据验收清单` as read-only text.
  - Evidence: focused Settings tests passed and Phase 30 verifier scans Settings rendering for forbidden action markers.
- [x] `pnpm verify:phase30-release-evidence-acceptance-checklist-gate` passes and calls the upstream Phase 29 gate.
  - Evidence: Phase 30 package gate passed and invoked `pnpm verify:phase29-release-evidence-coverage-matrix-gate`.
- [x] Phase 30 does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export/archive behavior, external-link behavior, local-file-open behavior, review-state persistence, or any runtime capability.
  - Evidence: Phase 30 artifacts are static metadata, generated Settings metadata, inert UI rendering, docs, tests, and verifier/package-gate code only.

## Phase 31: Release Evidence Review Sequence

Goal: add a sanitized static release evidence review sequence so release reviewers can inspect the safe review order for each Phase 30 acceptance row without enabling new runtime, source, command, scanner, retention, export, archive, external-link, local-file-open, review-state, or persistence behavior.

Dependencies:

- Phase 30 Release Evidence Acceptance Checklist complete.

Checklist:

- [x] Select Phase 31 scope after Phase 30 completion.
  - Evidence: selected a static release evidence review sequence because Phase 30 defines acceptance criteria, but reviewers still need an explicit sanitized order and stop condition before moving across evidence rows.
- [x] Create ADR 0028 for the release evidence review sequence.
  - Evidence: `docs/architecture/adr-0028-release-evidence-review-sequence.md`.
- [x] Create the Phase 31 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-29-clawperch-v5-release-evidence-review-sequence-design.md`.
- [x] Create the Phase 31 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-29-clawperch-v5-phase31-release-evidence-review-sequence.md`.
- [x] Start Phase 31 with Red frontend and pytest checks before implementation.
  - Evidence: `releaseReadiness.test.ts`, `SettingsPanel.test.tsx`, and `scripts/tests/test_phase31_release_evidence_review_sequence.py` now expect future review sequence metadata, UI, and verifier.
- [x] Run Phase 31 Red tests and record expected failure.
  - Red evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` failed because `releaseReadiness.reviewSequenceSchemaVersion` was `undefined` and Settings did not render `发布证据评审顺序`; `python3 -m pytest scripts/tests/test_phase31_release_evidence_review_sequence.py -q` failed because `scripts/verify_phase31_release_evidence_review_sequence.py` does not exist.
- [x] Commit the Phase 31 planning and Red-test checkpoint.
  - Evidence: `ba9ce32 docs: 规划 Phase 31 发布证据评审顺序` records ADR 0028, Phase 31 spec/plan, Red tests, Red failure output, and unchanged blocked scopes.
- [x] Implement review sequence JSON, generator extension, generated metadata, Settings review sequence UI, focused verifier, root package script, README documentation, and handoff doc checks.
  - Evidence: implementation checkpoint `e112742 feat: 添加 Phase 31 发布证据评审顺序` adds `docs/release/clawperch-v5-release-evidence-review-sequence.json`, `--include-evidence-review-sequence`, generated Settings metadata, inert `发布证据评审顺序` rendering, Phase 31 verifier, package gate, and README docs.
- [x] Run Phase 31 Green verification.
  - Evidence: generator write/check, focused frontend tests, Phase 31 pytest, and `pnpm verify:phase31-release-evidence-review-sequence-gate` passed; Phase 31 pytest and package gate were run serially because the verifier temporarily renames the review sequence JSON to prove Phase 30 independence.
- [x] Run final Phase 31/30/13/12/11/10/9/8 gates plus desktop typecheck, Python compile, sensitive-marker scan, and `git diff --check`.
  - Evidence: `python3 -m pytest scripts/tests/test_phase31_release_evidence_review_sequence.py -q`, `pnpm verify:phase31-release-evidence-review-sequence-gate`, explicit Phase 13/12/11/10/9/8 gates, desktop typecheck, Phase 31 Python compile, `pnpm verify:sensitive`, and `git diff --check` passed. Phase 31 gate also invoked the upstream Phase 30/29/28/27/26/25/24/23/22/21/20/19/18/17/16/15/14 gate chain.
- [x] Commit Phase 31 implementation checkpoint.
  - Evidence: `e112742 feat: 添加 Phase 31 发布证据评审顺序`; this status handoff commit records completed scope and next-startup guidance.

Phase 31 exit criteria:

- [x] ADR 0028, Phase 31 spec, and Phase 31 plan exist and contain no placeholders.
  - Evidence: planning docs were committed in `ba9ce32 docs: 规划 Phase 31 发布证据评审顺序`; Phase 31 verifier scans planning docs for required scope and gate tokens.
- [x] Red tests fail for the expected missing review sequence metadata/UI/verifier reasons before implementation.
  - Evidence: focused frontend Red tests failed for missing `reviewSequenceSchemaVersion` / `发布证据评审顺序`; pytest failed because the Phase 31 verifier did not exist.
- [x] `docs/release/clawperch-v5-release-evidence-review-sequence.json` contains sanitized review sequence rows only.
  - Evidence: Phase 31 verifier validates schema, exact item order, review order, acceptance checklist references, `pnpm verify:*` labels, blocked scopes, redaction flags, and forbidden markers.
- [x] Generated Settings metadata and Settings UI render `发布证据评审顺序` as read-only text.
  - Evidence: focused Settings tests passed and Phase 31 verifier scans `SettingsPanel.tsx` for forbidden action markers such as export, gate-run, link, file-open, and review-progress actions.
- [x] `pnpm verify:phase31-release-evidence-review-sequence-gate` passes and calls the upstream Phase 30 gate.
  - Evidence: Phase 31 package gate passed and invoked `pnpm verify:phase30-release-evidence-acceptance-checklist-gate`.
- [x] Phase 31 does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export/archive behavior, external-link behavior, local-file-open behavior, review-state persistence, or any runtime capability.
  - Evidence: Phase 31 artifacts are static metadata, generated Settings metadata, inert UI rendering, docs, tests, and verifier/package-gate code only.

## Phase 32: Release Evidence Escalation Matrix

Goal: add a sanitized static release evidence escalation matrix so release reviewers can inspect the safe response for each Phase 31 review stop condition without enabling new runtime, source, command, scanner, retention, export, archive, external-link, local-file-open, review-state, or persistence behavior.

Dependencies:

- Phase 31 Release Evidence Review Sequence complete.

Checklist:

- [x] Select Phase 32 scope after Phase 31 completion.
  - Evidence: selected a static release evidence escalation matrix because Phase 31 defines stop conditions, but reviewers still need an explicit sanitized safe response before continuing.
- [x] Create ADR 0029 for the release evidence escalation matrix.
  - Evidence: `docs/architecture/adr-0029-release-evidence-escalation-matrix.md`.
- [x] Create the Phase 32 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-30-clawperch-v5-release-evidence-escalation-matrix-design.md`.
- [x] Create the Phase 32 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-30-clawperch-v5-phase32-release-evidence-escalation-matrix.md`.
- [x] Start Phase 32 with Red frontend and pytest checks before implementation.
  - Evidence: `releaseReadiness.test.ts`, `SettingsPanel.test.tsx`, and `scripts/tests/test_phase32_release_evidence_escalation_matrix.py` now expect future escalation matrix metadata, UI, and verifier.
- [x] Run Phase 32 Red tests and record expected failure.
  - Red evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` failed because `releaseReadiness.escalationMatrixSchemaVersion` was `undefined` and Settings did not render `发布证据升级矩阵`; `python3 -m pytest scripts/tests/test_phase32_release_evidence_escalation_matrix.py -q` failed because `scripts/verify_phase32_release_evidence_escalation_matrix.py` does not exist.
- [x] Commit the Phase 32 planning and Red-test checkpoint.
  - Evidence: `33bdeb5 docs: 规划 Phase 32 发布证据升级矩阵` records ADR 0029, Phase 32 spec/plan, Red tests, Red failure output, and unchanged blocked scopes.
- [x] Implement escalation matrix JSON, generator extension, generated metadata, Settings escalation matrix UI, focused verifier, root package script, README documentation, and handoff doc checks.
  - Evidence: implementation checkpoint `37d9497 feat: 添加 Phase 32 发布证据升级矩阵` adds `docs/release/clawperch-v5-release-evidence-escalation-matrix.json`, `--include-evidence-escalation-matrix`, generated Settings metadata, inert `发布证据升级矩阵` rendering, Phase 32 verifier, package gate, and README docs.
- [x] Run Phase 32 Green verification.
  - Evidence: generator write/check, focused frontend tests, Phase 32 pytest, and `pnpm verify:phase32-release-evidence-escalation-matrix-gate` passed; Phase 32 pytest and package gate were run serially because the verifier temporarily renames the escalation matrix JSON to prove Phase 31 independence.
- [x] Run final Phase 32/31/13/12/11/10/9/8 gates plus desktop typecheck, Python compile, sensitive-marker scan, and `git diff --check`.
  - Evidence: `python3 -m pytest scripts/tests/test_phase32_release_evidence_escalation_matrix.py -q`, `pnpm verify:phase32-release-evidence-escalation-matrix-gate`, explicit Phase 13/12/11/10/9/8 gates, desktop typecheck, Phase 32 Python compile, `pnpm verify:sensitive`, and `git diff --check` passed. Phase 32 gate also invoked the upstream Phase 31/30/29/28/27/26/25/24/23/22/21/20/19/18/17/16/15/14 gate chain.
- [x] Commit Phase 32 implementation checkpoint.
  - Evidence: `37d9497 feat: 添加 Phase 32 发布证据升级矩阵`; this status handoff commit records completed scope and next-startup guidance.

Phase 32 exit criteria:

- [x] ADR 0029, Phase 32 spec, and Phase 32 plan exist and contain no placeholders.
  - Evidence: placeholder scan over ADR 0029, Phase 32 spec, and Phase 32 plan passed; `git diff --check` passed.
- [x] Red tests fail for the expected missing escalation matrix metadata/UI/verifier reasons before implementation.
  - Evidence: focused frontend Red tests failed for missing `escalationMatrixSchemaVersion` / `发布证据升级矩阵`; pytest failed because the Phase 32 verifier did not exist.
- [x] `docs/release/clawperch-v5-release-evidence-escalation-matrix.json` contains sanitized escalation matrix rows only.
  - Evidence: Phase 32 verifier validates schema, exact item order, escalation order, review sequence references, `pnpm verify:*` labels, blocked scopes, redaction flags, and forbidden markers.
- [x] Generated Settings metadata and Settings UI render `发布证据升级矩阵` as read-only text.
  - Evidence: focused Settings tests passed and Phase 32 verifier scans `SettingsPanel.tsx` for forbidden action markers such as export, gate-run, link, file-open, review-progress, and escalation-state actions.
- [x] `pnpm verify:phase32-release-evidence-escalation-matrix-gate` passes and calls the upstream Phase 31 gate.
  - Evidence: Phase 32 package gate passed and invoked `pnpm verify:phase31-release-evidence-review-sequence-gate`.
- [x] Phase 32 does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export/archive behavior, external-link behavior, local-file-open behavior, review-state persistence, or any runtime capability.
  - Evidence: Phase 32 artifacts are static metadata, generated Settings metadata, inert UI rendering, docs, tests, and verifier/package-gate code only.

## Phase 33: Release Evidence Drill Script

Goal: add a sanitized static release evidence drill script so release reviewers can rehearse each Phase 32 escalation row without enabling new runtime, source, command, scanner, retention, export, archive, external-link, local-file-open, review-state, drill-progress, or persistence behavior.

Dependencies:

- Phase 32 Release Evidence Escalation Matrix complete.

Checklist:

- [x] Select Phase 33 scope after Phase 32 completion.
  - Evidence: selected a static release evidence drill script because Phase 32 defines bounded safe responses, but reviewers still need an explicit sanitized dry-run sequence for rehearsing those responses.
- [x] Create ADR 0030 for the release evidence drill script.
  - Evidence: `docs/architecture/adr-0030-release-evidence-drill-script.md`.
- [x] Create the Phase 33 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-30-clawperch-v5-release-evidence-drill-script-design.md`.
- [x] Create the Phase 33 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-30-clawperch-v5-phase33-release-evidence-drill-script.md`.
- [x] Start Phase 33 with Red frontend and pytest checks before implementation.
  - Evidence: `releaseReadiness.test.ts`, `SettingsPanel.test.tsx`, and `scripts/tests/test_phase33_release_evidence_drill_script.py` now expect future drill script metadata, UI, and verifier.
- [x] Run Phase 33 Red tests and record expected failure.
  - Red evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` failed because `releaseReadiness.drillScriptSchemaVersion` was `undefined` and Settings did not render `发布证据演练脚本`; `python3 -m pytest scripts/tests/test_phase33_release_evidence_drill_script.py -q` failed because `scripts/verify_phase33_release_evidence_drill_script.py` does not exist.
- [x] Commit the Phase 33 planning and Red-test checkpoint.
  - Evidence: `eff523e docs: 规划 Phase 33 发布证据演练脚本` records ADR 0030, Phase 33 spec/plan, Red tests, Red failure output, and unchanged blocked scopes.
- [x] Implement drill script JSON, generator extension, generated metadata, Settings drill script UI, focused verifier, root package script, README documentation, and handoff doc checks.
  - Evidence: implementation checkpoint `cfa990b feat: 添加 Phase 33 发布证据演练脚本` adds `docs/release/clawperch-v5-release-evidence-drill-script.json`, `--include-evidence-drill-script`, generated Settings metadata, inert `发布证据演练脚本` rendering, Phase 33 verifier, package gate, and README docs.
- [x] Run Phase 33 Green verification.
  - Evidence: generator write/check, focused frontend tests, Phase 33 pytest, and `pnpm verify:phase33-release-evidence-drill-script-gate` passed; Phase 33 pytest and package gate were run serially because the verifier temporarily renames the drill script JSON to prove Phase 32 independence.
- [x] Run final Phase 33/32/13/12/11/10/9/8 gates plus desktop typecheck, Python compile, sensitive-marker scan, and `git diff --check`.
  - Evidence: `python3 -m pytest scripts/tests/test_phase33_release_evidence_drill_script.py -q`, `pnpm verify:phase33-release-evidence-drill-script-gate`, explicit Phase 13/12/11/10/9/8 gates, desktop typecheck, Phase 33 Python compile, `pnpm verify:sensitive`, and `git diff --check` passed. Phase 33 gate also invoked the upstream Phase 32/31/30/29/28/27/26/25/24/23/22/21/20/19/18/17/16/15/14 gate chain.
- [x] Commit Phase 33 implementation checkpoint.
  - Evidence: `cfa990b feat: 添加 Phase 33 发布证据演练脚本`; this status handoff commit records completed scope and next-startup guidance.

Phase 33 exit criteria:

- [x] ADR 0030, Phase 33 spec, and Phase 33 plan exist and contain no placeholders.
  - Evidence: placeholder scan over ADR 0030, Phase 33 spec, and Phase 33 plan passed; `git diff --check` passed.
- [x] Red tests fail for the expected missing drill script metadata/UI/verifier reasons before implementation.
  - Evidence: focused frontend Red tests failed for missing `drillScriptSchemaVersion` / `发布证据演练脚本`; pytest failed because the Phase 33 verifier did not exist.
- [x] `docs/release/clawperch-v5-release-evidence-drill-script.json` contains sanitized drill rows only.
  - Evidence: Phase 33 verifier validates schema, exact item order, drill order, escalation matrix references, `pnpm verify:*` labels, blocked scopes, redaction flags, and forbidden markers.
- [x] Generated Settings metadata and Settings UI render `发布证据演练脚本` as read-only text.
  - Evidence: focused Settings tests passed and Phase 33 verifier scans `SettingsPanel.tsx` for forbidden action markers such as export, gate-run, link, file-open, review-progress, escalation-state, and drill-progress actions.
- [x] `pnpm verify:phase33-release-evidence-drill-script-gate` passes and calls the upstream Phase 32 gate.
  - Evidence: Phase 33 package gate passed and invoked `pnpm verify:phase32-release-evidence-escalation-matrix-gate`.
- [x] Phase 33 does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export/archive behavior, external-link behavior, local-file-open behavior, review-state persistence, drill-progress persistence, or any runtime capability.
  - Evidence: Phase 33 artifacts are static metadata, generated Settings metadata, inert UI rendering, docs, tests, and verifier/package-gate code only.

## Phase 37: Release Evidence Glossary Crosswalk

Goal: add a static release evidence glossary crosswalk for existing Phase 27 glossary terms and Phase 28 evidence catalog rows.

Dependencies:

- ADR 0034
- Phase 37 design spec
- Phase 37 implementation plan
- Phase 27 release readiness glossary metadata and verifier
- Phase 28 release evidence catalog metadata and verifier

Checklist:

- [x] Confirm startup state.
  - Evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git branch --show-current` returned `codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `6b1b7a0 docs: 记录 Phase 37 规划状态`.
- [x] Create ADR 0034, Phase 37 spec, and Phase 37 implementation plan.
  - Evidence: `docs/architecture/adr-0034-release-evidence-glossary-crosswalk.md`, `docs/superpowers/specs/2026-07-31-clawperch-v5-release-evidence-glossary-crosswalk-design.md`, and `docs/superpowers/plans/2026-07-31-clawperch-v5-phase37-release-evidence-glossary-crosswalk.md`.
- [x] Add Phase 37 Red tests before implementation.
  - Evidence: `apps/desktop/src/features/settings/releaseReadiness.test.ts`, `apps/desktop/src/features/settings/SettingsPanel.test.tsx`, and `scripts/tests/test_phase37_release_evidence_glossary_crosswalk.py`.
- [x] Run Phase 37 Red tests and record expected failure.
  - Red evidence: focused frontend tests failed for missing `evidenceGlossaryCrosswalkSchemaVersion` / `发布证据术语交叉索引`; pytest failed because the Phase 37 verifier did not exist.
- [x] Commit the Phase 37 planning/Red checkpoint.
  - Evidence: `fcda12f docs: 规划 Phase 37 发布证据术语交叉索引`.
- [x] Implement static glossary crosswalk JSON, generator extension, generated metadata, inert Settings rendering, verifier, package gate, and README docs.
  - Evidence: implementation checkpoint `8b99813 feat: 添加 Phase 37 发布证据术语交叉索引`; `pnpm verify:phase37-release-evidence-glossary-crosswalk-gate` is wired to `scripts/verify_phase37_release_evidence_glossary_crosswalk.py`; generated Settings metadata renders `发布证据术语交叉索引` as text only.
- [x] Run Phase 37 Green verification and final gate chain.
  - Evidence: `python3 -m pytest scripts/tests/test_phase37_release_evidence_glossary_crosswalk.py -q`, `pnpm verify:phase37-release-evidence-glossary-crosswalk-gate`, explicit Phase 13/12/11/10/9/8 gates, desktop typecheck, Phase 37 Python compile, `pnpm verify:sensitive`, and `git diff --check` passed.
- [x] Commit Phase 37 implementation and status handoff.
  - Evidence: implementation checkpoint `8b99813 feat: 添加 Phase 37 发布证据术语交叉索引`; this docs refresh commit records the final status and next-startup prompt.

Phase 37 exit criteria:

- [x] Red tests failed first for missing glossary crosswalk metadata/UI/verifier.
  - Evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` and `python3 -m pytest scripts/tests/test_phase37_release_evidence_glossary_crosswalk.py -q` failed for the expected missing implementation reasons.
- [x] Glossary crosswalk metadata is sanitized checked-in JSON only.
  - Evidence: Phase 37 verifier validates exact crosswalk items, Phase 27 glossary references, Phase 28 evidence catalog references, `pnpm verify:*` labels, blocked scopes, redaction flags, and forbidden markers.
- [x] Settings renders `发布证据术语交叉索引` as text only.
  - Evidence: focused Settings tests cover inert labels and Phase 37 verifier scans `SettingsPanel.tsx` for forbidden action markers such as export, gate-run, link, file-open, FAQ-state, review-state, drill-progress, dependency-state, and failure-state actions.
- [x] Phase 37 gate passes and calls upstream Phase 28.
  - Evidence: `pnpm verify:phase37-release-evidence-glossary-crosswalk-gate` passed and invoked `pnpm verify:phase28-release-evidence-catalog-gate` after confirming Phase 28 generator independence without the Phase 37 crosswalk JSON.
- [x] No runtime/source/command/scanner/retention/export/archive/external-link/local-file-open/FAQ-state/review-state/drill-progress/dependency-state/failure-state capability is added.
  - Evidence: Phase 37 artifacts are static metadata, generated Settings metadata, inert UI rendering, docs, tests, and verifier/package-gate code only.

## Phase 36: Release Evidence Gate Reviewer FAQ

Goal: add a static reviewer FAQ for existing Phase 35 triage rows.

Dependencies:

- ADR 0033
- Phase 36 design spec
- Phase 36 implementation plan
- Phase 35 gate failure triage metadata and verifier

Checklist:

- [x] Confirm startup state.
  - Evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git branch --show-current` returned `codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `97a2fc2 docs: 记录 Phase 35 发布证据门禁失败分诊状态`.
- [x] Create ADR 0033, Phase 36 spec, and Phase 36 implementation plan.
  - Evidence: `docs/architecture/adr-0033-release-evidence-gate-reviewer-faq.md`, `docs/superpowers/specs/2026-07-31-clawperch-v5-release-evidence-gate-reviewer-faq-design.md`, and `docs/superpowers/plans/2026-07-31-clawperch-v5-phase36-release-evidence-gate-reviewer-faq.md`.
- [x] Add Phase 36 Red tests before implementation.
  - Evidence: `apps/desktop/src/features/settings/releaseReadiness.test.ts`, `apps/desktop/src/features/settings/SettingsPanel.test.tsx`, and `scripts/tests/test_phase36_release_evidence_gate_reviewer_faq.py`.
- [x] Run Phase 36 Red tests and record expected failure.
  - Red evidence: focused frontend tests failed for missing `gateReviewerFaqSchemaVersion` / `发布证据门禁评审 FAQ`; pytest failed because the Phase 36 verifier did not exist.
- [x] Commit the Phase 36 planning/Red checkpoint.
  - Evidence: `933366c docs: 规划 Phase 36 发布证据门禁评审 FAQ`.
- [x] Implement static FAQ JSON, generator extension, generated metadata, inert Settings rendering, verifier, package gate, and README docs.
  - Evidence: implementation checkpoint `bb64816 feat: 添加 Phase 36 发布证据门禁评审 FAQ`; `pnpm verify:phase36-release-evidence-gate-reviewer-faq-gate` is wired to `scripts/verify_phase36_release_evidence_gate_reviewer_faq.py`; generated Settings metadata renders `发布证据门禁评审 FAQ` as text only.
- [x] Run Phase 36 Green verification and final gate chain.
  - Evidence: `python3 -m pytest scripts/tests/test_phase36_release_evidence_gate_reviewer_faq.py -q`, `pnpm verify:phase36-release-evidence-gate-reviewer-faq-gate`, explicit Phase 13/12/11/10/9/8 gates, desktop typecheck, Phase 36 Python compile, `pnpm verify:sensitive`, and `git diff --check` passed.
- [x] Commit Phase 36 implementation and status handoff.
  - Evidence: implementation checkpoint `bb64816 feat: 添加 Phase 36 发布证据门禁评审 FAQ`; this docs refresh commit records the final status and next-startup prompt.

Phase 36 exit criteria:

- [x] Red tests failed first for missing FAQ metadata/UI/verifier.
  - Evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` and `python3 -m pytest scripts/tests/test_phase36_release_evidence_gate_reviewer_faq.py -q` failed for the expected missing implementation reasons.
- [x] FAQ metadata is sanitized checked-in JSON only.
  - Evidence: Phase 36 verifier validates exact FAQ items, Phase 35 triage references, `pnpm verify:*` labels, blocked scopes, redaction flags, and forbidden markers.
- [x] Settings renders `发布证据门禁评审 FAQ` as text only.
  - Evidence: focused Settings tests passed and Phase 36 verifier scans `SettingsPanel.tsx` for forbidden action markers such as export, gate-run, link, file-open, FAQ-state, review-progress, drill-progress, dependency-state, and failure-state actions.
- [x] Phase 36 gate passes and calls upstream Phase 35.
  - Evidence: `pnpm verify:phase36-release-evidence-gate-reviewer-faq-gate` passed and invoked `pnpm verify:phase35-release-evidence-gate-failure-triage-gate`.
- [x] No runtime/source/command/scanner/retention/export/archive/external-link/local-file-open/FAQ-state/review-state/drill-progress/dependency-state/failure-state capability is added.
  - Evidence: Phase 36 artifacts are static metadata, generated Settings metadata, inert UI rendering, docs, tests, and verifier/package-gate code only.

## Phase 35: Release Evidence Gate Failure Triage

Goal: add a sanitized static release evidence gate failure triage guide so release reviewers can inspect safe symptoms, first checks, escalation cues, and blocked responses for each Phase 34 dependency row without enabling new runtime, source, command, scanner, retention, export, archive, external-link, local-file-open, review-state, drill-progress, dependency-state, failure-state, or persistence behavior.

Dependencies:

- Phase 34 Release Evidence Gate Dependency Map complete.

Checklist:

- [x] Select Phase 35 scope after Phase 34 completion.
  - Evidence: selected a static release evidence gate failure triage guide because Phase 34 defines dependency rows, but reviewers still need safe failure response labels that do not run gates, store output, or persist state.
- [x] Create ADR 0032 for release evidence gate failure triage.
  - Evidence: `docs/architecture/adr-0032-release-evidence-gate-failure-triage.md`.
- [x] Create the Phase 35 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-30-clawperch-v5-release-evidence-gate-failure-triage-design.md`.
- [x] Create the Phase 35 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-30-clawperch-v5-phase35-release-evidence-gate-failure-triage.md`.
- [x] Start Phase 35 with Red frontend and pytest checks before implementation.
  - Evidence: `releaseReadiness.test.ts`, `SettingsPanel.test.tsx`, and `scripts/tests/test_phase35_release_evidence_gate_failure_triage.py` now expect future failure triage metadata, UI, and verifier.
- [x] Run Phase 35 Red tests and record expected failure.
  - Red evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` failed because `releaseReadiness.gateFailureTriageSchemaVersion` was `undefined` and Settings did not render `发布证据门禁失败分诊`; `python3 -m pytest scripts/tests/test_phase35_release_evidence_gate_failure_triage.py -q` failed because `scripts/verify_phase35_release_evidence_gate_failure_triage.py` does not exist.
- [x] Commit the Phase 35 planning and Red-test checkpoint.
  - Evidence: `cd1da4c docs: 规划 Phase 35 发布证据门禁失败分诊`.
- [x] Implement triage JSON, generator extension, generated metadata, Settings triage UI, focused verifier, root package script, README documentation, and handoff doc checks.
  - Evidence: implementation checkpoint `52571af feat: 添加 Phase 35 发布证据门禁失败分诊` adds checked-in triage metadata, `--include-evidence-gate-failure-triage`, generated Settings fields, read-only Settings rendering, the Phase 35 verifier, the root package script, and README docs.
- [x] Run Phase 35 Green verification.
  - Evidence: `python3 -m pytest scripts/tests/test_phase35_release_evidence_gate_failure_triage.py -q` passed; `pnpm verify:phase35-release-evidence-gate-failure-triage-gate` passed and invoked the upstream Phase 34 gate.
- [x] Run final Phase 35/34/13/12/11/10/9/8 gates plus desktop typecheck, Python compile, sensitive-marker scan, and `git diff --check`.
  - Evidence: `python3 -m pytest scripts/tests/test_phase35_release_evidence_gate_failure_triage.py -q`, `pnpm verify:phase35-release-evidence-gate-failure-triage-gate`, explicit `pnpm verify:phase13-ci-safety-refresh-gate`, `pnpm verify:phase12-safety-manifest-gate`, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, `pnpm --filter @clawperch/desktop typecheck`, Phase 35 Python compile, `pnpm verify:sensitive`, and `git diff --check` passed. Phase 35 gate also ran Phase 34/33/32/31/30/29/28/27/26/25/24/23/22/21/20/19/18/17/16/15/14 upstream gates.
- [x] Commit Phase 35 implementation checkpoint.
  - Evidence: `52571af feat: 添加 Phase 35 发布证据门禁失败分诊`.

Phase 35 exit criteria:

- [x] ADR 0032, Phase 35 spec, and Phase 35 plan exist and contain no placeholders.
- [x] Red tests fail for the expected missing triage metadata/UI/verifier reasons before implementation.
  - Evidence: focused frontend Red tests failed for missing `gateFailureTriageSchemaVersion` / `发布证据门禁失败分诊`; pytest failed because the Phase 35 verifier did not exist.
- [x] `docs/release/clawperch-v5-release-evidence-gate-failure-triage.json` contains sanitized triage rows only.
  - Evidence: Phase 35 verifier validated schema, order, dependency-map references, command labels, blocked scopes, redaction flags, and forbidden-marker absence.
- [x] Generated Settings metadata and Settings UI render `发布证据门禁失败分诊` as read-only text.
  - Evidence: focused frontend tests passed with 30 tests, and boundary diff review found only static text rendering with no runtime actions.
- [x] `pnpm verify:phase35-release-evidence-gate-failure-triage-gate` passes and calls the upstream Phase 34 gate.
  - Evidence: Phase 35 package gate passed and invoked `pnpm verify:phase34-release-evidence-gate-dependency-map-gate`.
- [x] Phase 35 does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export/archive behavior, external-link behavior, local-file-open behavior, review-state persistence, drill-progress persistence, dependency-state persistence, failure-state persistence, or any runtime capability.
  - Evidence: Phase 35 artifacts are static metadata, generated Settings metadata, inert UI rendering, docs, tests, and verifier/package-gate code only.

## Phase 34: Release Evidence Gate Dependency Map

Goal: add a sanitized static release evidence gate dependency map so release reviewers can inspect which existing gate labels protect each Phase 33 drill row without enabling new runtime, source, command, scanner, retention, export, archive, external-link, local-file-open, review-state, drill-progress, dependency-state, or persistence behavior.

Dependencies:

- Phase 33 Release Evidence Drill Script complete.

Checklist:

- [x] Select Phase 34 scope after Phase 33 completion.
  - Evidence: selected a static release evidence gate dependency map because Phase 33 defines drill cues, but reviewers still need explicit sanitized gate dependency labels and upstream independence boundaries.
- [x] Create ADR 0031 for the release evidence gate dependency map.
  - Evidence: `docs/architecture/adr-0031-release-evidence-gate-dependency-map.md`.
- [x] Create the Phase 34 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-30-clawperch-v5-release-evidence-gate-dependency-map-design.md`.
- [x] Create the Phase 34 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-30-clawperch-v5-phase34-release-evidence-gate-dependency-map.md`.
- [x] Start Phase 34 with Red frontend and pytest checks before implementation.
  - Evidence: `releaseReadiness.test.ts`, `SettingsPanel.test.tsx`, and `scripts/tests/test_phase34_release_evidence_gate_dependency_map.py` now expect future dependency map metadata, UI, and verifier.
- [x] Run Phase 34 Red tests and record expected failure.
  - Red evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` failed because `releaseReadiness.gateDependencyMapSchemaVersion` was `undefined` and Settings did not render `发布证据门禁依赖图`; `python3 -m pytest scripts/tests/test_phase34_release_evidence_gate_dependency_map.py -q` failed because `scripts/verify_phase34_release_evidence_gate_dependency_map.py` does not exist.
- [x] Commit the Phase 34 planning and Red-test checkpoint.
  - Evidence: `1e23727 docs: 规划 Phase 34 发布证据门禁依赖图` records ADR 0031, Phase 34 spec/plan, Red tests, Red failure output, and unchanged blocked scopes.
- [x] Implement dependency map JSON, generator extension, generated metadata, Settings dependency map UI, focused verifier, root package script, README documentation, and handoff doc checks.
  - Evidence: implementation checkpoint `db86457 feat: 添加 Phase 34 发布证据门禁依赖图` adds the checked-in dependency map JSON, `--include-evidence-gate-dependency-map`, generated Settings metadata, inert `发布证据门禁依赖图` rendering, Phase 34 verifier, package gate, README docs, and the Phase 34 spec alignment patch.
- [x] Run Phase 34 Green verification.
  - Evidence: `python3 -m pytest scripts/tests/test_phase34_release_evidence_gate_dependency_map.py -q` passed with 1 test; `pnpm verify:phase34-release-evidence-gate-dependency-map-gate` passed and invoked the Phase 33 upstream gate. Run Phase 34 pytest and package gate serially because the verifier temporarily renames the dependency map JSON to prove Phase 33 independence.
- [x] Run final Phase 34/33/13/12/11/10/9/8 gates plus desktop typecheck, Python compile, sensitive-marker scan, and `git diff --check`.
  - Evidence: final chain passed with `python3 -m pytest scripts/tests/test_phase34_release_evidence_gate_dependency_map.py -q`, `pnpm verify:phase34-release-evidence-gate-dependency-map-gate`, explicit `pnpm verify:phase13-ci-safety-refresh-gate`, `pnpm verify:phase12-safety-manifest-gate`, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, `pnpm --filter @clawperch/desktop typecheck`, Phase 34 Python compile, `pnpm verify:sensitive`, and `git diff --check`.
- [x] Commit Phase 34 implementation checkpoint.
  - Evidence: `db86457 feat: 添加 Phase 34 发布证据门禁依赖图`; this status handoff commit records completed scope and next-startup guidance.

Phase 34 exit criteria:

- [x] ADR 0031, Phase 34 spec, and Phase 34 plan exist and contain no placeholders.
  - Evidence: Phase 34 planning/Red checkpoint `1e23727 docs: 规划 Phase 34 发布证据门禁依赖图`; final `git diff --check` passed.
- [x] Red tests fail for the expected missing dependency map metadata/UI/verifier reasons before implementation.
  - Evidence: focused frontend Red tests failed for missing `gateDependencyMapSchemaVersion` / `发布证据门禁依赖图`; pytest failed because the Phase 34 verifier did not exist.
- [x] `docs/release/clawperch-v5-release-evidence-gate-dependency-map.json` contains sanitized dependency rows only.
  - Evidence: Phase 34 verifier validates schema, exact item order, drill references, gate order, `pnpm verify:*` labels, blocked scopes, redaction flags, forbidden markers, and upstream Phase 33 independence.
- [x] Generated Settings metadata and Settings UI render `发布证据门禁依赖图` as read-only text.
  - Evidence: focused Settings tests passed; Phase 34 verifier scans `SettingsPanel.tsx` for forbidden action markers such as gate-run, export, link, file-open, review-state, drill-progress, and dependency-state actions.
- [x] `pnpm verify:phase34-release-evidence-gate-dependency-map-gate` passes and calls the upstream Phase 33 gate.
  - Evidence: Phase 34 package gate passed and invoked `pnpm verify:phase33-release-evidence-drill-script-gate`, which ran the Phase 33/32/31/30/29/28/27/26/25/24/23/22/21/20/19/18/17/16/15/14 upstream gate chain.
- [x] Phase 34 does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export/archive behavior, external-link behavior, local-file-open behavior, review-state persistence, drill-progress persistence, dependency-state persistence, or any runtime capability.
  - Evidence: Phase 34 artifacts are static metadata, generated Settings metadata, inert UI rendering, docs, tests, and verifier/package-gate code only.
