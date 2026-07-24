# ClawPerch Next Startup Prompt

Last updated: 2026-07-24.

## Current Status

- Phase 0 architecture checkpoint: `51f834b docs: 编写 ClawPerch V5 Phase 0 架构规划`.
- Previous handoff/status checkpoint: `c6fff49 docs: 同步 ClawPerch V5 续跑提示`; run `git log -1 --oneline` at startup to confirm the newest status commit.
- Completed: V4.8 Runtime Adapter spike, V5 development plan, detailed V5 engineering plan, V5 tracking checklist, Phase 0 ADRs, Phase 0 integration spec, Phase 0 implementation plan, Phase 1 desktop scaffold, Phase 2 runtime contract package.
- Phase 1 checkpoint: `d53c4ed feat: 搭建 ClawPerch V5 桌面壳`.
- Phase 1 verification passed: `pnpm verify:scaffold`, including Tauri no-bundle build and prototype-import guard.
- Phase 2 checkpoint: pending final commit stamping in this session; confirm with `git log -1 --oneline`.
- Phase 2 verification passed before checkpoint commit: focused contract tests, `pnpm validate:runtime-fixtures`, root `pnpm test`, and `pnpm typecheck`.
- Pending: Phase 3 Runtime Snapshot Store and Fixture Service.
- Not started: Phase 4 adapter package/local runtime service, Phase 5 SQLite settings, Phase 6 Command Broker, Phase 7 release candidate, Phase 8 real-source integration.

## Prompt To Use Next Time

```text
继续 ClawPerch V5 Desktop MVP 开发。请先阅读并遵循 AGENTS.md 指令，然后复习 tasks/lessons.md、tasks/todo.md、tasks/clawperch-v5-development-checklist.md、tasks/next-startup-prompt.md、docs/superpowers/specs/2026-07-24-clawperch-v5-desktop-shell-runtime-integration-design.md、docs/superpowers/plans/2026-07-24-clawperch-v5-desktop-mvp.md，以及 docs/architecture/adr-0001 到 adr-0005。

当前状态：Phase 0 ADR/spec/implementation-plan、Phase 1 desktop scaffold 与 Phase 2 runtime contract package 已完成。Phase 1 code checkpoint 为 `d53c4ed feat: 搭建 ClawPerch V5 桌面壳`；Phase 2 checkpoint 请先用 `git log -1 --oneline` 确认最新 handoff/status commit。Phase 2 已新增 `@clawperch/runtime-contract`、Runtime Snapshot v2 schema、TypeScript types、validator、V4.8 fixture acceptance、负向 schema tests、versioning docs、`pnpm validate:runtime-fixtures` 和 desktop import-boundary test。请先确认 git status、当前分支和 `git log -1 --oneline`，然后从 Phase 3 / Task 3 “Runtime Snapshot Store and Fixture Service” 开始，按计划复制 V4.8 generated snapshot 到 app fixture，先写失败的 store/selector tests，再实现 fixture service 和 RuntimeSnapshotStore，并持续更新 tasks/clawperch-v5-development-checklist.md、tasks/todo.md、tasks/next-startup-prompt.md 和必要的 lessons。每个阶段性 checkpoint 完成后，自动更新开发状态文档、记录完成/未完成项、运行验证、提交中文 commit，并给出下一次启动可直接使用的续跑提示词。
```
