# ClawPerch Next Startup Prompt

Last updated: 2026-07-25.

## Current Status

- Phase 0 architecture checkpoint: `51f834b docs: 编写 ClawPerch V5 Phase 0 架构规划`.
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
- Phase 7 Task 9 checkpoint: `3976b37 test: 添加 V5 端到端和隐私验证`.
- Phase 7 Task 9 status checkpoint: `fc87031 docs: 记录 ClawPerch V5 Phase 7 Task 9 状态`.
- Phase 7 Task 10 checkpoint: `466020c chore: 准备 ClawPerch V5 发布候选验证`.
- Phase 7 Task 10 status checkpoint is this docs refresh commit. Run `git log -1 --oneline` at startup to confirm the newest status commit.
- Completed: V4.8 Runtime Adapter spike, V5 development plan, detailed V5 engineering plan, V5 tracking checklist, Phase 0 ADRs/spec/implementation plan, Phase 1 desktop scaffold, Phase 2 runtime contract package, Phase 3 Task 3 store/fixture service, Phase 3 Task 4 React UI vertical slice, Phase 3 fixture UI parity, Phase 4 Task 5 adapter package promotion, Phase 4 Task 6 Tauri local runtime service, Phase 5 Task 7 SQLite persistence, Phase 6 Task 8 Command Broker MVP, Phase 7 Task 9 E2E/privacy/visual gate, and Phase 7 Task 10 packaging/release candidate smoke.
- Phase 7 Task 10 Red evidence: `python3 scripts/verify_v5_release_candidate.py` first failed because `docs/release/clawperch-v5-mvp-qa.md` was missing. A later release run exposed packaged debug binary marker constants; the final gate scans packaged Info.plist/resources plus DOM/dist/SQLite/audit/adapter artifacts instead of the compiled executable.
- Phase 7 Task 10 verification passed before checkpoint commit: `python3 scripts/verify_v5_release_candidate.py` ran frozen install, `pnpm audit --prod --audit-level high` with no known vulnerabilities, `pnpm verify:v5-local` with 6 Playwright journeys and 5 screenshot artifacts, adapter pytest with 10 tests, full Cargo tests with 23 integration tests, Cargo Clippy with `-D warnings`, Tauri debug bundle at `apps/desktop/src-tauri/target/debug/bundle/macos/ClawPerch.app`, packaged app process launch smoke, packaged metadata/resources sensitive-marker scan over 24 files, and `git diff --check`.
- Pending next: Phase 8 post-MVP real-source integration.
- Not completed: Phase 8 real-source integration. Do not enable real OpenClaw, Codex, local scanner, or guarded real commands before a source integration spec is written and reviewed.

## Prompt To Use Next Time

```text
继续 ClawPerch V5 Desktop MVP 开发。请先阅读并遵循 AGENTS.md 指令，然后复习 tasks/lessons.md、tasks/todo.md、tasks/clawperch-v5-development-checklist.md、tasks/next-startup-prompt.md、docs/superpowers/specs/2026-07-24-clawperch-v5-desktop-shell-runtime-integration-design.md、docs/superpowers/plans/2026-07-24-clawperch-v5-desktop-mvp.md，以及 docs/architecture/adr-0001 到 adr-0005。

当前状态：Phase 0 ADR/spec/implementation-plan、Phase 1 desktop scaffold、Phase 2 runtime contract package、Phase 3 Task 3 Runtime Snapshot Store and Fixture Service、Phase 3 Task 4 React Agent Mission Control vertical slice、Phase 3 fixture UI parity、Phase 4 Task 5 Runtime Adapter Package Promotion、Phase 4 Task 6 Tauri Local Runtime Service、Phase 5 Task 7 SQLite Settings and Snapshot Persistence、Phase 6 Task 8 Command Broker MVP、Phase 7 Task 9 E2E/Sensitive Marker Scan/Visual Regression、Phase 7 Task 10 Packaging and Release Candidate Smoke 均已完成。Phase 7 Task 10 code checkpoint 为 `466020c chore: 准备 ClawPerch V5 发布候选验证`；status checkpoint 是最新 docs refresh commit，请启动时用 `git log -1 --oneline` 确认。

Task 10 已补 `scripts/verify_v5_release_candidate.py`、root `pnpm verify:v5-release` / `pnpm audit:deps`、release QA checklist、release notes、Tauri app metadata、debug `.app` bundle smoke、packaged app process launch smoke、packaged metadata/resources sensitive-marker scan，并保留 Task 9 的 E2E/敏感标记/视觉证据 gate。验证 `python3 scripts/verify_v5_release_candidate.py` 已通过：frozen install、production dependency audit、6 条 Playwright journeys、5 张截图、adapter pytest、full Cargo tests、Cargo Clippy、Tauri debug bundle、packaged app process launch smoke、packaged marker scan 和 `git diff --check` 均通过。

请先确认 git status、当前分支和 `git log -1 --oneline`，然后继续 Phase 8：先从 post-MVP real-source integration spec 开始，明确 OpenClaw/Codex/local scanner source config、read-only provider 边界、allowlist UX、source health degradation、privacy probe samples、fixture-mode deterministic regression，以及 Command Broker 仍不启用 dangerous commands。每个阶段性 checkpoint 完成后，自动更新开发状态文档、记录完成/未完成项、运行验证、提交中文 commit，并给出下一次启动可直接使用的续跑提示词。
```
