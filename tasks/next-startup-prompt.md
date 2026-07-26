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
- Phase 4 Task 6 checkpoint: `a668af3 feat: 通过 Tauri 刷新运行时快照`.
- Phase 5 Task 7 checkpoint: `577865a feat: 添加本地设置和快照持久化`.
- Phase 6 Task 8 checkpoint: `5e4b882 feat: 添加 Command Broker 安全模型`.
- Phase 7 Task 9 checkpoint: `3976b37 test: 添加 V5 端到端和隐私验证`.
- Phase 7 Task 10 checkpoint: `466020c chore: 准备 ClawPerch V5 发布候选验证`.
- Phase 8 source integration spec checkpoint: `130b6c3 docs: 编写 ClawPerch V5 Phase 8 真实来源集成规格`.
- Phase 8 source config contract/persistence implementation plan checkpoint: `e196d7f docs: 编写 ClawPerch V5 Phase 8 source config 实施计划`.
- Phase 8 source config implementation checkpoints: `411d033`, `3076a3d`, `bdb777d`, `d0f1ce7`, `ab2d661`, `132ee39`, `48ab990`, `0b49c54`, `809c309`, `65cf1c9`, and final status checkpoint `43ac5b7`.
- Phase 8 OpenClaw read-only provider checkpoint: `d361bb0 feat: 添加 OpenClaw 只读来源 provider`.
- Phase 8 Codex read-only provider checkpoint: `60aea9f feat: 添加 Codex 只读来源 provider`.
- Phase 8 Local Scanner read-only provider checkpoint: `47b3760 feat: 添加 Local Scanner 只读来源 provider`.
- Phase 8 source health inspection/history checkpoint: `a610d2e feat: 添加来源健康历史检查`.
- Phase 8 provider-specific source documentation/error-state guidance checkpoint: `37e0924 docs: 添加真实来源 provider 指南`.
- Phase 8 release gate/status consolidation checkpoint: this checkpoint commit. Run `git log -1 --oneline` at startup to confirm the newest status/docs commit.
- Completed: V4.8 Runtime Adapter spike, V5 development plan, detailed V5 engineering plan, V5 tracking checklist, Phase 0 ADR/spec/implementation plan, Phase 1 desktop scaffold, Phase 2 runtime contract package, Phase 3 Runtime Snapshot store/fixture service, Phase 3 React UI vertical slice, Phase 3 fixture UI parity, Phase 4 adapter package/local runtime service, Phase 5 SQLite persistence, Phase 6 Command Broker MVP, Phase 7 E2E/privacy/release candidate, Phase 8 post-MVP real-source integration spec, Phase 8 source config contract/persistence implementation plan, Phase 8 source config implementation, Phase 8 OpenClaw read-only provider, Phase 8 Codex read-only provider, Phase 8 Local Scanner read-only provider, Phase 8 source health inspection/history, Phase 8 provider-specific source documentation/error-state guidance, and Phase 8 release gate/status consolidation.
- OpenClaw provider verification passed: focused OpenClaw Red tests failed first with `SourceConfigInvalid`; Green verification passed with full adapter pytest (23 tests), fixture validation, source-config contract/storage tests, Command Broker regression, desktop settings/source/command tests, root tests/typecheck/build, full Cargo tests, Cargo Clippy, Playwright fixture journeys, sensitive-marker scan, and `git diff --check`.
- Codex provider verification passed: focused Codex Red tests failed first with `SourceConfigInvalid`; Green verification passed with focused Codex tests (7), OpenClaw non-regression (6), full adapter pytest (30 tests), fixture validation, source-config contract/storage tests, Command Broker regression, desktop settings/source/command tests, root tests/typecheck/build, full Cargo tests, Cargo Clippy, Playwright fixture journeys, sensitive-marker scan, and `git diff --check`.
- Local Scanner provider verification passed: focused Local Scanner Red tests failed first with `SourceConfigInvalid`; Green verification passed with focused Local Scanner tests (9), full adapter pytest (38 tests), fixture validation, source-config contract/storage tests, Command Broker regression, desktop settings/source/command/runtime tests, root tests/typecheck/build, full Cargo tests, Cargo Clippy, Playwright fixture journeys, sensitive-marker scan, and `git diff --check`.
- Source health inspection/history verification passed: Red Rust test failed first because `get_source_health_history_with_storage` did not exist; Red frontend tests failed because `sourceHealthService` and 来源健康历史 UI did not exist. Green verification passed with source-health Rust tests (2), sourceHealthService/controlPlane tests (7), full adapter pytest (38), fixture validation, source-config and Command Broker regressions, focused desktop tests (58), root tests, desktop/root typecheck/build, full Cargo tests, Cargo Clippy, Playwright fixture journeys (6), sensitive-marker scan over 22 files, and `git diff --check`.
- Phase 8 spec covers: OpenClaw/Codex/local scanner source config, read-only provider boundaries, allowlist UX, source health degradation, privacy probe samples, fixture-mode deterministic regression, and Command Broker dangerous-command non-regression.
- OpenClaw local-state read-only provider reads only explicit `rootPath/agents.json`.
- Codex session-index read-only provider reads only explicit `sessionRoots/*/sessions.json`.
- Local Scanner read-only provider reads only bounded metadata from explicit `allowlistedRoots`, rejects symlink/root escapes, enforces scan budgets, blocks privacy probes, and does not create local Scanner Agents.
- Source health inspection/history derives from sanitized `adapter_runs.source_states_json` / adapter run summaries, exposes Tauri `get_source_health_history`, and renders 来源健康历史 without raw logs, paths, prompts, full commands, or forbidden markers.
- Provider-specific source documentation/error-state guidance verification passed: Red documentation check failed first because `docs/operations/clawperch-v5-real-source-provider-guidance.md` and the README link were missing; Green verification passed with `pnpm verify:source-guidance`, adapter pytest (38 tests), runtime fixture validation (10 tests), focused desktop source/settings/command tests (32 tests), sensitive-marker scan over 22 files, Command Broker dangerous-block regression (9 tests), and `git diff --check`.
- Phase 8 release gate/status consolidation verification passed: Red release-gate check failed first because `scripts/verify_phase8_real_source_release_gate.py` did not exist; Green verification passed with `python3 scripts/verify_phase8_real_source_release_gate.py`, covering provider guidance, adapter privacy probes and fixture determinism (38 tests), runtime fixture validation (10 tests), source health history (2 Rust tests), focused desktop source/settings/command tests (32 tests), Playwright fixture journeys (6 tests), desktop production build, Command Broker dangerous-block regression (9 tests), sensitive-marker scan over 22 files, raw-leak scan over 23 files, and `git diff --check`.
- Pending next: no Phase 8 read-only real-source release-gate work remains; any logs ingestion, local-guarded mutation, dangerous command execution, or broader scanner capability must start with a new spec/ADR and Red tests.
- Not completed: logs ingestion beyond checked-in fixture summaries, local-guarded mutations, and dangerous command execution.
- Do not enable logs ingestion, local-guarded mutations, or dangerous commands. Keep fixture mode deterministic, real providers disabled by default, local scanner allowlist-only, metadata/summaries-only, and Command Broker dangerous commands blocked.

## Prompt To Use Next Time

```text
继续 ClawPerch V5 Desktop MVP 开发。请先阅读并遵循 AGENTS.md 指令，然后复习 tasks/lessons.md、tasks/todo.md、tasks/clawperch-v5-development-checklist.md、tasks/next-startup-prompt.md、docs/superpowers/specs/2026-07-24-clawperch-v5-desktop-shell-runtime-integration-design.md、docs/superpowers/specs/2026-07-25-clawperch-v5-post-mvp-real-source-integration-design.md、docs/superpowers/plans/2026-07-24-clawperch-v5-desktop-mvp.md，以及 docs/architecture/adr-0001 到 adr-0005。

当前状态：Phase 0 ADR/spec/implementation-plan、Phase 1 desktop scaffold、Phase 2 runtime contract package、Phase 3 Task 3 Runtime Snapshot Store and Fixture Service、Phase 3 Task 4 React Agent Mission Control vertical slice、Phase 3 fixture UI parity、Phase 4 Task 5 Runtime Adapter Package Promotion、Phase 4 Task 6 Tauri Local Runtime Service、Phase 5 SQLite Settings and Snapshot Persistence、Phase 6 Command Broker MVP、Phase 7 E2E/Sensitive Marker Scan/Visual Regression + Packaging and Release Candidate Smoke、Phase 8 post-MVP real-source integration spec、Phase 8 source config contract/persistence implementation plan、Phase 8 source config contract/persistence implementation、Phase 8 OpenClaw read-only provider checkpoint、Phase 8 Codex read-only provider checkpoint、Phase 8 Local Scanner read-only provider checkpoint、Phase 8 source health inspection/history checkpoint、Phase 8 provider-specific source documentation/error-state guidance checkpoint、Phase 8 release gate/status consolidation checkpoint 均已完成。Phase 8 OpenClaw provider checkpoint 为 `d361bb0 feat: 添加 OpenClaw 只读来源 provider`；Phase 8 Codex provider checkpoint 为 `60aea9f feat: 添加 Codex 只读来源 provider`；Phase 8 Local Scanner provider checkpoint 为 `47b3760 feat: 添加 Local Scanner 只读来源 provider`；Phase 8 source health inspection/history checkpoint 为 `a610d2e feat: 添加来源健康历史检查`；Phase 8 provider-specific source documentation/error-state guidance checkpoint 为 `37e0924 docs: 添加真实来源 provider 指南`；本次 release gate/status consolidation checkpoint 为本次 checkpoint commit，请启动时用 `git log -1 --oneline` 确认最新状态/文档提交。

Phase 8 spec 已明确 OpenClaw/Codex/local scanner source config、read-only provider 边界、allowlist UX、source health degradation、privacy probe samples、fixture-mode deterministic regression，以及 Command Broker 仍不启用 dangerous commands。OpenClaw 仅读取显式 `rootPath/agents.json`；Codex 仅读取显式 `sessionRoots/*/sessions.json`；Local Scanner 仅读取显式 `allowlistedRoots` 下的 bounded metadata，不创建本地 Scanner Agents，不持久化 raw file contents；logs ingestion、local-guarded mutations 和 dangerous commands 仍 blocked。

请先确认 git status、当前分支和 `git log -1 --oneline`，然后复核 Phase 8 release gate/status consolidation 最新状态。Phase 8 read-only real-source integration 已有 consolidated gate：`pnpm verify:phase8-release-gate` / `python3 scripts/verify_phase8_real_source_release_gate.py`。如继续新的 post-MVP 能力，请先写新的 spec/ADR 和实施计划，再用 Red tests 开始；不要在没有新规格的情况下启用 logs ingestion、local-guarded mutations、dangerous commands、广泛 scanner 访问或 raw provider payload 持久化。保持 fixture mode deterministic、real providers disabled-by-default、local scanner allowlist-only、metadata/summaries-only、privacy probe tests required、Command Broker dangerous commands blocked。每个阶段性 checkpoint 完成后，自动更新开发状态文档、记录完成/未完成项、运行验证、提交中文 commit，并给出下一次启动可直接使用的续跑提示词。
```
