# ClawPerch Next Startup Prompt

Last updated: 2026-07-26.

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
- Phase 7 Task 10 status checkpoint: `9b8e184 docs: 记录 ClawPerch V5 Phase 7 Task 10 状态`.
- Phase 8 source integration spec checkpoint: `130b6c3 docs: 编写 ClawPerch V5 Phase 8 真实来源集成规格`.
- Phase 8 source integration spec status checkpoint: `e87d6fa docs: 记录 ClawPerch V5 Phase 8 规格状态`.
- Phase 8 source config contract/persistence implementation plan checkpoint: `e196d7f docs: 编写 ClawPerch V5 Phase 8 source config 实施计划`.
- Phase 8 Task 1 shared source-config contract checkpoint: `411d033 feat: 添加 source config 共享契约`.
- Phase 8 Task 2 SQLite source-config storage checkpoint: `3076a3d feat: 持久化 source config 并校验 allowlist`.
- Phase 8 Task 3 Tauri source-config command checkpoint: `bdb777d feat: 暴露 source config 本地命令`.
- Phase 8 Task 3 path-preview validation fix checkpoint: `d0f1ce7 fix: 校验 source config 路径预览`.
- Phase 8 Task 4 frontend source-config service checkpoint: `ab2d661 feat: 接入 source config 前端服务`.
- Phase 8 Task 5 SettingsPanel source-config UX checkpoint: `132ee39 feat: 添加来源配置设置界面`.
- Phase 8 Task 6 adapter disabled-provider checkpoint: `48ab990 feat: 支持 source config 禁用来源语义`.
- Phase 8 Task 7 source-config privacy regression checkpoint: `0b49c54 test: 添加 source config 隐私红线回归`.
- Phase 8 Task 8 Command Broker dangerous-block checkpoint: `809c309 test: 固定危险命令阻断回归`.
- Phase 8 Task 9 E2E status/live-region fix checkpoint: `65cf1c9 fix: 稳定设置状态可访问定位`.
- Phase 8 source config Task 9 final status checkpoint: `43ac5b7 docs: 记录 ClawPerch V5 Phase 8 source config 完成状态`.
- Phase 8 OpenClaw read-only provider checkpoint: `d361bb0 feat: 添加 OpenClaw 只读来源 provider`.
- Phase 8 Codex read-only provider checkpoint: `60aea9f feat: 添加 Codex 只读来源 provider`.
- Phase 8 Codex provider status checkpoint is this docs refresh commit. Run `git log -1 --oneline` at startup to confirm the newest status commit.
- Completed: V4.8 Runtime Adapter spike, V5 development plan, detailed V5 engineering plan, V5 tracking checklist, Phase 0 ADR/spec/implementation plan, Phase 1 desktop scaffold, Phase 2 runtime contract package, Phase 3 Task 3 store/fixture service, Phase 3 Task 4 React UI vertical slice, Phase 3 fixture UI parity, Phase 4 Task 5 adapter package promotion, Phase 4 Task 6 Tauri local runtime service, Phase 5 SQLite persistence, Phase 6 Command Broker MVP, Phase 7 E2E/privacy/release candidate, Phase 8 post-MVP real-source integration spec, Phase 8 source config contract/persistence implementation plan, Phase 8 Task 1 shared source-config contract, Phase 8 Task 2 SQLite source-config storage, Phase 8 Task 3 Tauri source-config commands/path preview validation, Phase 8 Task 4 frontend source-config service/browser fallback, Phase 8 Task 5 SettingsPanel source-config UX, Phase 8 Task 6 adapter disabled-provider semantics / fixture determinism, Phase 8 Task 7 source-config privacy regression, Phase 8 Task 8 Command Broker dangerous-block regression, Phase 8 Task 9 full source-config checkpoint verification/status handoff, Phase 8 OpenClaw read-only provider checkpoint, and Phase 8 Codex read-only provider checkpoint.
- Phase 8 spec covers: OpenClaw/Codex/local scanner source config, read-only provider boundaries, allowlist UX, source health degradation, privacy probe samples, fixture-mode deterministic regression, and Command Broker dangerous-command non-regression.
- Phase 8 spec verification passed before checkpoint commit: placeholder scan over the spec/status docs produced no matches and `git diff --check` passed.
- Phase 8 source config implementation plan verification passed before checkpoint commit: placeholder scan over the plan produced no unresolved marker matches and `git diff --check` passed.
- OpenClaw provider verification passed: focused OpenClaw Red tests failed first with `SourceConfigInvalid`; Green verification passed with full adapter pytest (23 tests), fixture validation, source-config contract/storage tests, Command Broker regression, desktop settings/source/command tests, root tests/typecheck/build, full Cargo tests, Cargo Clippy, Playwright fixture journeys, sensitive-marker scan, and `git diff --check`.
- Codex provider verification passed: focused Codex Red tests failed first with `SourceConfigInvalid`; Green verification passed with focused Codex tests (7), OpenClaw non-regression (6), full adapter pytest (30 tests), fixture validation, source-config contract/storage tests, Command Broker regression, desktop settings/source/command tests, root tests/typecheck/build, full Cargo tests, Cargo Clippy, Playwright fixture journeys, sensitive-marker scan, and `git diff --check`.
- Pending next: start the local scanner read-only provider checkpoint behind source config, beginning with Red tests for allowlisted root metadata reads, symlink/root escape rejection, scan budgets, privacy probes, source health degradation, fixture deterministic regression, and OpenClaw/Codex provider non-regression.
- Not completed: local scanner provider, logs ingestion beyond checked-in fixture summaries, provider-specific source health history UI, local-guarded mutations, and dangerous command execution.
- Do not enable logs ingestion, local-guarded mutations, or dangerous commands. Local scanner reads must remain allowlist-only, metadata/summaries-only, and disabled until its own Red tests and boundary implementation exist.

## Prompt To Use Next Time

```text
继续 ClawPerch V5 Desktop MVP 开发。请先阅读并遵循 AGENTS.md 指令，然后复习 tasks/lessons.md、tasks/todo.md、tasks/clawperch-v5-development-checklist.md、tasks/next-startup-prompt.md、docs/superpowers/specs/2026-07-24-clawperch-v5-desktop-shell-runtime-integration-design.md、docs/superpowers/specs/2026-07-25-clawperch-v5-post-mvp-real-source-integration-design.md、docs/superpowers/plans/2026-07-24-clawperch-v5-desktop-mvp.md，以及 docs/architecture/adr-0001 到 adr-0005。

当前状态：Phase 0 ADR/spec/implementation-plan、Phase 1 desktop scaffold、Phase 2 runtime contract package、Phase 3 Task 3 Runtime Snapshot Store and Fixture Service、Phase 3 Task 4 React Agent Mission Control vertical slice、Phase 3 fixture UI parity、Phase 4 Task 5 Runtime Adapter Package Promotion、Phase 4 Task 6 Tauri Local Runtime Service、Phase 5 SQLite Settings and Snapshot Persistence、Phase 6 Command Broker MVP、Phase 7 E2E/Sensitive Marker Scan/Visual Regression + Packaging and Release Candidate Smoke、Phase 8 post-MVP real-source integration spec、Phase 8 source config contract/persistence implementation plan、Phase 8 source config contract/persistence implementation、Phase 8 OpenClaw read-only provider checkpoint、Phase 8 Codex read-only provider checkpoint 均已完成。Phase 7 Task 10 code checkpoint 为 `466020c chore: 准备 ClawPerch V5 发布候选验证`；Phase 7 Task 10 status checkpoint 为 `9b8e184 docs: 记录 ClawPerch V5 Phase 7 Task 10 状态`；Phase 8 spec checkpoint 为 `130b6c3 docs: 编写 ClawPerch V5 Phase 8 真实来源集成规格`；Phase 8 source config plan checkpoint 为 `e196d7f docs: 编写 ClawPerch V5 Phase 8 source config 实施计划`；Phase 8 Task 1 code checkpoint 为 `411d033 feat: 添加 source config 共享契约`；Phase 8 Task 2 code checkpoint 为 `3076a3d feat: 持久化 source config 并校验 allowlist`；Phase 8 Task 3 command checkpoint 为 `bdb777d feat: 暴露 source config 本地命令`；Phase 8 Task 3 path-preview fix checkpoint 为 `d0f1ce7 fix: 校验 source config 路径预览`；Phase 8 Task 4 frontend service checkpoint 为 `ab2d661 feat: 接入 source config 前端服务`；Phase 8 Task 5 SettingsPanel checkpoint 为 `132ee39 feat: 添加来源配置设置界面`；Phase 8 Task 6 adapter disabled-provider checkpoint 为 `48ab990 feat: 支持 source config 禁用来源语义`；Phase 8 Task 7 privacy checkpoint 为 `0b49c54 test: 添加 source config 隐私红线回归`；Phase 8 Task 8 Command Broker dangerous-block checkpoint 为 `809c309 test: 固定危险命令阻断回归`；Phase 8 Task 9 E2E status fix checkpoint 为 `65cf1c9 fix: 稳定设置状态可访问定位`；Phase 8 source config final status checkpoint 为 `43ac5b7 docs: 记录 ClawPerch V5 Phase 8 source config 完成状态`；Phase 8 OpenClaw provider checkpoint 为 `d361bb0 feat: 添加 OpenClaw 只读来源 provider`；Phase 8 Codex provider checkpoint 为 `60aea9f feat: 添加 Codex 只读来源 provider`；Phase 8 Codex provider final status checkpoint 是最新 docs refresh commit，请启动时用 `git log -1 --oneline` 确认。

Phase 8 spec 已明确 OpenClaw/Codex/local scanner source config、read-only provider 边界、allowlist UX、source health degradation、privacy probe samples、fixture-mode deterministic regression，以及 Command Broker 仍不启用 dangerous commands。OpenClaw local-state read-only provider 已启用在 adapter/source-config 边界内，仅读取显式 `rootPath/agents.json`；Codex session-index read-only provider 已启用在 adapter/source-config 边界内，仅读取显式 `sessionRoots/*/sessions.json`；真实 local scanner provider 仍未启用；logs ingestion、local-guarded mutations 和 dangerous commands 仍 blocked。

请先确认 git status、当前分支和 `git log -1 --oneline`，然后继续 Phase 8：基于 `docs/superpowers/specs/2026-07-25-clawperch-v5-post-mvp-real-source-integration-design.md` 开始下一项 read-only provider checkpoint：先为 local scanner provider 写 Red tests，覆盖 allowlisted root metadata reads、symlink/root escape rejection、scan budget enforcement、privacy probe、source health degradation、fixture deterministic regression，以及 OpenClaw/Codex provider non-regression；在测试和边界存在前不要启用真实 local scanner 读取。保持 fixture mode deterministic、real providers disabled-by-default、local scanner allowlist-only、metadata/summaries-only、privacy probe tests required、Command Broker dangerous commands blocked；不要启用 logs ingestion、local-guarded mutations 或 dangerous commands。每个阶段性 checkpoint 完成后，自动更新开发状态文档、记录完成/未完成项、运行验证、提交中文 commit，并给出下一次启动可直接使用的续跑提示词。
```
