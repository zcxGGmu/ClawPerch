# ClawPerch Next Startup Prompt

Last updated: 2026-07-25.

## Current Status

- Phase 0 architecture checkpoint: `51f834b docs: 编写 ClawPerch V5 Phase 0 架构规划`.
- Latest pre-Task-6 handoff/status checkpoint: `137a383 docs: 记录 ClawPerch V5 Phase 4 Task 5 状态`; run `git log -1 --oneline` at startup to confirm whether a newer status commit exists after this handoff.
- Completed: V4.8 Runtime Adapter spike, V5 development plan, detailed V5 engineering plan, V5 tracking checklist, Phase 0 ADRs, Phase 0 integration spec, Phase 0 implementation plan, Phase 1 desktop scaffold, Phase 2 runtime contract package, Phase 3 Task 3 Runtime Snapshot Store and Fixture Service, Phase 3 Task 4 React Agent Mission Control UI vertical slice, Task 4 review fixes, Phase 3 fixture UI parity, Phase 4 Task 5 Runtime Adapter Package Promotion, and Phase 4 Task 6 Tauri Local Runtime Service.
- Phase 1 checkpoint: `d53c4ed feat: 搭建 ClawPerch V5 桌面壳`.
- Phase 2 checkpoint: `1c0e59d feat: 提升 Runtime Snapshot 共享契约`.
- Phase 3 Task 3 checkpoint: `9b1cf5e feat: 接入 fixture Runtime Snapshot store`.
- Phase 3 Task 4 checkpoint: `7a9c77d feat: 迁移 Agent Mission Control 前端`.
- Phase 3 Task 4 review-fix checkpoint: `97255c2 fix: 改进 Agent 行可访问性与命令预览`.
- Phase 3 fixture UI parity checkpoint: `e5d8430 feat: 补齐 Phase 3 fixture UI parity`.
- Phase 4 Task 5 checkpoint: `ed77ef0 feat: 提升 Runtime Adapter 为本地包`.
- Phase 4 Task 5 status checkpoint: `137a383 docs: 记录 ClawPerch V5 Phase 4 Task 5 状态`.
- Phase 4 Task 6 checkpoint: `a668af3 feat: 通过 Tauri 刷新运行时快照`.
- Phase 4 Task 6 Red evidence: focused Rust runtime snapshot test failed before implementation because `clawperch_desktop::adapter_runner`, `commands::runtime_snapshot`, `runtime_error`, `serde_json`, and `tempfile` did not exist; focused frontend service/store tests failed because `createIpcRuntimeSnapshotService` did not exist and degraded valid snapshots were marked `error`.
- Phase 4 Task 6 verification passed before checkpoint commit: focused Cargo runtime snapshot tests passed with 6 tests, focused frontend runtimeSnapshot service/store tests passed with 12 tests, real packaged fixture adapter invocation passed through Rust, root `pnpm test` passed with 42 total tests, root `pnpm typecheck` passed, root `pnpm build` passed, adapter pytest passed with 10 tests, full Cargo tests passed with 6 runtime snapshot tests, Cargo Clippy passed with `-D warnings`, `pnpm validate:runtime-fixtures` passed, sensitive marker scan passed, and `git diff --check` passed.
- Pending: Phase 5 Task 7 SQLite Settings and Snapshot Persistence.
- Not started: Phase 6 Command Broker, Phase 7 release candidate, Phase 8 real-source integration.

## Prompt To Use Next Time

```text
继续 ClawPerch V5 Desktop MVP 开发。请先阅读并遵循 AGENTS.md 指令，然后复习 tasks/lessons.md、tasks/todo.md、tasks/clawperch-v5-development-checklist.md、tasks/next-startup-prompt.md、docs/superpowers/specs/2026-07-24-clawperch-v5-desktop-shell-runtime-integration-design.md、docs/superpowers/plans/2026-07-24-clawperch-v5-desktop-mvp.md，以及 docs/architecture/adr-0001 到 adr-0005。

当前状态：Phase 0 ADR/spec/implementation-plan、Phase 1 desktop scaffold、Phase 2 runtime contract package、Phase 3 Task 3 Runtime Snapshot Store and Fixture Service、Phase 3 Task 4 React Agent Mission Control vertical slice、Phase 3 fixture UI parity、Phase 4 Task 5 Runtime Adapter Package Promotion 与 Phase 4 Task 6 Tauri Local Runtime Service 均已完成。Phase 1 code checkpoint 为 `d53c4ed feat: 搭建 ClawPerch V5 桌面壳`；Phase 2 checkpoint 为 `1c0e59d feat: 提升 Runtime Snapshot 共享契约`；Phase 3 Task 3 checkpoint 为 `9b1cf5e feat: 接入 fixture Runtime Snapshot store`；Phase 3 Task 4 UI checkpoint 为 `7a9c77d feat: 迁移 Agent Mission Control 前端`；Task 4 review-fix checkpoint 为 `97255c2 fix: 改进 Agent 行可访问性与命令预览`；Phase 3 parity checkpoint 为 `e5d8430 feat: 补齐 Phase 3 fixture UI parity`；Phase 4 Task 5 code checkpoint 为 `ed77ef0 feat: 提升 Runtime Adapter 为本地包`；Phase 4 Task 5 status checkpoint 为 `137a383 docs: 记录 ClawPerch V5 Phase 4 Task 5 状态`；Phase 4 Task 6 code checkpoint 为 `a668af3 feat: 通过 Tauri 刷新运行时快照`。Task 6 已补 Rust `adapter_runner`、`CommandResponse<T>` envelope、typed `RuntimeError`、`refresh_runtime_snapshot` / `get_runtime_snapshot` Tauri commands、bounded Python sidecar invocation、exit-code mapping、schema/privacy boundary validation、last-valid snapshot behavior、frontend `createIpcRuntimeSnapshotService` 与 degraded snapshot stale-store behavior。验证 focused Cargo runtime snapshot tests、real packaged fixture adapter invocation、focused frontend runtimeSnapshot service/store tests、adapter tests、`pnpm validate:runtime-fixtures`、root `pnpm test`、root `pnpm typecheck`、root `pnpm build`、`cargo test`、`cargo clippy`、sensitive marker scan 和 `git diff --check` 均通过。请先确认 git status、当前分支和 `git log -1 --oneline`，然后继续 Phase 5：从 `docs/superpowers/plans/2026-07-24-clawperch-v5-desktop-mvp.md` 的 Task 7 开始，先写 failing SQLite migration/settings/snapshot retention tests，再实现 storage migrations、settings commands/services、snapshot persistence 与 retention，并持续更新 tasks/clawperch-v5-development-checklist.md、tasks/todo.md、tasks/next-startup-prompt.md 和必要的 lessons。每个阶段性 checkpoint 完成后，自动更新开发状态文档、记录完成/未完成项、运行验证、提交中文 commit，并给出下一次启动可直接使用的续跑提示词。
```
