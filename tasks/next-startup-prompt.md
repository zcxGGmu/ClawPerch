# ClawPerch Next Startup Prompt

Last updated: 2026-07-24.

## Current Status

- Phase 0 architecture checkpoint: `51f834b docs: 编写 ClawPerch V5 Phase 0 架构规划`.
- Latest handoff/status checkpoint: `86540d6 docs: 记录 ClawPerch V5 Phase 1 验证状态`; run `git log -1 --oneline` at startup to confirm whether a newer status commit exists.
- Completed: V4.8 Runtime Adapter spike, V5 development plan, detailed V5 engineering plan, V5 tracking checklist, Phase 0 ADRs, Phase 0 integration spec, Phase 0 implementation plan, Phase 1 desktop scaffold.
- Phase 1 checkpoint: `d53c4ed feat: 搭建 ClawPerch V5 桌面壳`.
- Phase 1 verification passed: `pnpm verify:scaffold`, including Tauri no-bundle build and prototype-import guard.
- Pending: Phase 2 runtime contract package.
- Not started: Phase 3 frontend migration, Phase 4 adapter package/local runtime service, Phase 5 SQLite settings, Phase 6 Command Broker, Phase 7 release candidate, Phase 8 real-source integration.

## Prompt To Use Next Time

```text
继续 ClawPerch V5 Desktop MVP 开发。请先阅读并遵循 AGENTS.md 指令，然后复习 tasks/lessons.md、tasks/todo.md、tasks/clawperch-v5-development-checklist.md、tasks/next-startup-prompt.md、docs/superpowers/specs/2026-07-24-clawperch-v5-desktop-shell-runtime-integration-design.md、docs/superpowers/plans/2026-07-24-clawperch-v5-desktop-mvp.md，以及 docs/architecture/adr-0001 到 adr-0005。

当前状态：Phase 0 ADR/spec/implementation-plan 与 Phase 1 desktop scaffold 已完成。Phase 1 code checkpoint 为 `d53c4ed feat: 搭建 ClawPerch V5 桌面壳`，最新 handoff/status checkpoint 为 `86540d6 docs: 记录 ClawPerch V5 Phase 1 验证状态`。请先确认 git status、当前分支和 `git log -1 --oneline`。Phase 1 验证已通过：`pnpm verify:scaffold`，其中包含 app-shell test、TypeScript typecheck、Vite build、Tauri no-bundle build、Cargo test、prototype-import guard 和 `git diff --check`。下一步从 Phase 2 / Task 2 “Runtime Contract Package” 开始，按计划先写失败的 runtime-contract schema 测试，再实现 shared contract package，并持续更新 tasks/clawperch-v5-development-checklist.md、tasks/todo.md、tasks/next-startup-prompt.md 和必要的 lessons。每个阶段性 checkpoint 完成后，自动更新开发状态文档、记录完成/未完成项、运行验证、提交中文 commit，并给出下一次启动可直接使用的续跑提示词。
```
