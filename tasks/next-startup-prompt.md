# ClawPerch Next Startup Prompt

Last updated: 2026-07-24.

## Current Status

- Phase 0 architecture checkpoint: `51f834b docs: 编写 ClawPerch V5 Phase 0 架构规划`.
- Handoff/status docs were updated after the architecture checkpoint; run `git log -1 --oneline` at startup to confirm the latest status commit.
- Completed: V4.8 Runtime Adapter spike, V5 development plan, detailed V5 engineering plan, V5 tracking checklist, Phase 0 ADRs, Phase 0 integration spec, Phase 0 implementation plan.
- Pending: user review/approval of the V5 implementation plan.
- Not started: Phase 1 desktop scaffold, Phase 2 runtime contract package, Phase 3 frontend migration, Phase 4 adapter package/local runtime service, Phase 5 SQLite settings, Phase 6 Command Broker, Phase 7 release candidate, Phase 8 real-source integration.

## Prompt To Use Next Time

```text
继续 ClawPerch V5 Desktop MVP 开发。请先阅读并遵循 AGENTS.md 指令，然后复习 tasks/lessons.md、tasks/todo.md、tasks/clawperch-v5-development-checklist.md、tasks/next-startup-prompt.md、docs/superpowers/specs/2026-07-24-clawperch-v5-desktop-shell-runtime-integration-design.md、docs/superpowers/plans/2026-07-24-clawperch-v5-desktop-mvp.md，以及 docs/architecture/adr-0001 到 adr-0005。

当前状态：Phase 0 ADR/spec/implementation-plan 文档已完成，架构 checkpoint 为 51f834b；handoff/status 文档已在该 checkpoint 之后更新，请用 `git log -1 --oneline` 确认最新状态提交。V5 implementation plan 仍需用户 review/approval 后才能进入 Phase 1。请先确认 git status 和当前分支。如果我批准 implementation plan，就从 Phase 1 / Task 1 “Workspace and Desktop Scaffold” 开始，在隔离分支或 worktree 中按计划 TDD 执行，并持续更新 tasks/clawperch-v5-development-checklist.md、tasks/todo.md 和必要的 lessons。每个阶段性 checkpoint 完成后，自动更新开发状态文档、记录完成/未完成项、运行验证、提交中文 commit，并给出下一次启动可直接使用的续跑提示词。
```
