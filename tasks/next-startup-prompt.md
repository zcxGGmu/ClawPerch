# ClawPerch Next Startup Prompt

Last updated: 2026-07-25.

## Current Status

- Phase 0 architecture checkpoint: `51f834b docs: 编写 ClawPerch V5 Phase 0 架构规划`.
- Latest committed handoff/status checkpoint before this docs refresh: `ec9706b docs: 刷新 ClawPerch V5 续跑状态`; Phase 7 Task 9 code checkpoint is `3976b37 test: 添加 V5 端到端和隐私验证`. Run `git log -1 --oneline` at startup to confirm the newest status commit.
- Completed: V4.8 Runtime Adapter spike, V5 development plan, detailed V5 engineering plan, V5 tracking checklist, Phase 0 ADRs, Phase 0 integration spec, Phase 0 implementation plan, Phase 1 desktop scaffold, Phase 2 runtime contract package, Phase 3 Task 3 Runtime Snapshot Store and Fixture Service, Phase 3 Task 4 React Agent Mission Control UI vertical slice, Task 4 review fixes, Phase 3 fixture UI parity, Phase 4 Task 5 Runtime Adapter Package Promotion, Phase 4 Task 6 Tauri Local Runtime Service, Phase 5 Task 7 SQLite Settings and Snapshot Persistence, Phase 6 Task 8 Command Broker MVP, and Phase 7 Task 9 E2E/Sensitive Marker Scan/Visual Regression.
- Phase 1 checkpoint: `d53c4ed feat: 搭建 ClawPerch V5 桌面壳`.
- Phase 2 checkpoint: `1c0e59d feat: 提升 Runtime Snapshot 共享契约`.
- Phase 3 Task 3 checkpoint: `9b1cf5e feat: 接入 fixture Runtime Snapshot store`.
- Phase 3 Task 4 checkpoint: `7a9c77d feat: 迁移 Agent Mission Control 前端`.
- Phase 3 Task 4 review-fix checkpoint: `97255c2 fix: 改进 Agent 行可访问性与命令预览`.
- Phase 3 fixture UI parity checkpoint: `e5d8430 feat: 补齐 Phase 3 fixture UI parity`.
- Phase 4 Task 5 checkpoint: `ed77ef0 feat: 提升 Runtime Adapter 为本地包`.
- Phase 4 Task 5 status checkpoint: `137a383 docs: 记录 ClawPerch V5 Phase 4 Task 5 状态`.
- Phase 4 Task 6 checkpoint: `a668af3 feat: 通过 Tauri 刷新运行时快照`.
- Phase 4 Task 6 status checkpoint: `1f304fa docs: 记录 ClawPerch V5 Phase 4 Task 6 状态`.
- Phase 5 Task 7 checkpoint: `577865a feat: 添加本地设置和快照持久化`.
- Phase 5 Task 7 status checkpoint: `7b6cfc9 docs: 记录 ClawPerch V5 Phase 5 状态`.
- Phase 6 Task 8 checkpoint: `5e4b882 feat: 添加 Command Broker 安全模型`.
- Phase 6 Task 8 status checkpoint: `5e960b9 docs: 记录 ClawPerch V5 Phase 6 状态`.
- Phase 6 Task 8 Red evidence: Rust broker tests failed before implementation because `clawperch_desktop::command_broker` and `SqliteStorage::command_audit_records` did not exist; frontend command tests failed because `commandService` and `CommandPreviewDialog` did not exist; CommandDock refresh callback test failed until command results notified the parent surface.
- Phase 6 Task 8 verification passed before checkpoint commit: focused broker tests passed with 7 tests, focused command UI/service tests passed with 11 tests, root `pnpm test` passed with 60 total tests, root `pnpm typecheck` passed, root `pnpm build` passed, full Cargo tests passed with 23 integration tests, Cargo Clippy passed with `-D warnings`, adapter pytest passed with 10 tests, `pnpm validate:runtime-fixtures` passed, Playwright fixture journeys passed with 4 tests including command preview, sensitive-marker scan passed over 17 files, and `git diff --check` passed.
- Phase 7 Task 9 code checkpoint: `3976b37 test: 添加 V5 端到端和隐私验证`. Verification passed before checkpoint commit: Red E2E failed first on missing `command-preview-dialog` hook and settings reload reset; final `python3 scripts/verify_v5_local.py` passed with 6 Playwright journeys, 5 DOM artifacts, 5 screenshot artifacts, `pnpm build`, sensitive-marker scan over 22 files, root `pnpm test` with 61 total tests, root `pnpm typecheck`, and `git diff --check`.
- Pending next: Phase 7 Task 10 packaging/release candidate.
- Not completed: Phase 7 Task 10 packaging/release candidate and Phase 8 real-source integration.

## Prompt To Use Next Time

```text
继续 ClawPerch V5 Desktop MVP 开发。请先阅读并遵循 AGENTS.md 指令，然后复习 tasks/lessons.md、tasks/todo.md、tasks/clawperch-v5-development-checklist.md、tasks/next-startup-prompt.md、docs/superpowers/specs/2026-07-24-clawperch-v5-desktop-shell-runtime-integration-design.md、docs/superpowers/plans/2026-07-24-clawperch-v5-desktop-mvp.md，以及 docs/architecture/adr-0001 到 adr-0005。

当前状态：Phase 0 ADR/spec/implementation-plan、Phase 1 desktop scaffold、Phase 2 runtime contract package、Phase 3 Task 3 Runtime Snapshot Store and Fixture Service、Phase 3 Task 4 React Agent Mission Control vertical slice、Phase 3 fixture UI parity、Phase 4 Task 5 Runtime Adapter Package Promotion、Phase 4 Task 6 Tauri Local Runtime Service、Phase 5 Task 7 SQLite Settings and Snapshot Persistence、Phase 6 Task 8 Command Broker MVP 与 Phase 7 Task 9 E2E/Sensitive Marker Scan/Visual Regression 均已完成。Phase 1 code checkpoint 为 `d53c4ed feat: 搭建 ClawPerch V5 桌面壳`；Phase 2 checkpoint 为 `1c0e59d feat: 提升 Runtime Snapshot 共享契约`；Phase 3 Task 3 checkpoint 为 `9b1cf5e feat: 接入 fixture Runtime Snapshot store`；Phase 3 Task 4 UI checkpoint 为 `7a9c77d feat: 迁移 Agent Mission Control 前端`；Task 4 review-fix checkpoint 为 `97255c2 fix: 改进 Agent 行可访问性与命令预览`；Phase 3 parity checkpoint 为 `e5d8430 feat: 补齐 Phase 3 fixture UI parity`；Phase 4 Task 5 code checkpoint 为 `ed77ef0 feat: 提升 Runtime Adapter 为本地包`；Phase 4 Task 5 status checkpoint 为 `137a383 docs: 记录 ClawPerch V5 Phase 4 Task 5 状态`；Phase 4 Task 6 code checkpoint 为 `a668af3 feat: 通过 Tauri 刷新运行时快照`；Phase 4 Task 6 status checkpoint 为 `1f304fa docs: 记录 ClawPerch V5 Phase 4 Task 6 状态`；Phase 5 Task 7 code checkpoint 为 `577865a feat: 添加本地设置和快照持久化`；Phase 5 Task 7 status checkpoint 为 `7b6cfc9 docs: 记录 ClawPerch V5 Phase 5 状态`；Phase 6 Task 8 code checkpoint 为 `5e4b882 feat: 添加 Command Broker 安全模型`；Phase 6 status checkpoint 为 `5e960b9 docs: 记录 ClawPerch V5 Phase 6 状态`；Phase 7 Task 9 code checkpoint 为 `3976b37 test: 添加 V5 端到端和隐私验证`。Task 8 已补 Rust typed Command Broker contracts、whitelist、safe/guarded/dangerous broker decisions、Tauri `preview_command` / `execute_command` commands、command audit persistence/privacy validation、frontend `commandService`、CommandPreviewDialog、CommandDock broker-backed preview 和 command-result-triggered Runtime Snapshot refresh。验证 focused broker tests、focused command UI/service tests、root `pnpm test`、root `pnpm typecheck`、root `pnpm build`、full `cargo test`、`cargo clippy`、adapter pytest、`pnpm validate:runtime-fixtures`、Playwright fixture journeys、command-audit/rendered UI sensitive-marker scan 和 `git diff --check` 均通过。当前未完成：Phase 7 Task 10 packaging / release candidate，以及 Phase 8 real-source integration。请先确认 git status、当前分支和 `git log -1 --oneline`，然后继续 Phase 7：从 `docs/superpowers/plans/2026-07-24-clawperch-v5-desktop-mvp.md` 的 Task 10 Packaging and Release Candidate Smoke 开始，补 packaged build/release verification script、QA checklist、release notes、app metadata、dependency audit，并保留 Task 9 的 E2E/敏感标记/视觉证据 gate。每个阶段性 checkpoint 完成后，自动更新开发状态文档、记录完成/未完成项、运行验证、提交中文 commit，并给出下一次启动可直接使用的续跑提示词。
```
