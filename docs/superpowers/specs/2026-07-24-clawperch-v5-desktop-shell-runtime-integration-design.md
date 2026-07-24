# ClawPerch V5 Desktop Shell & Runtime Integration Design

> Date: 2026-07-24
> Status: Phase 0 design draft for review
> Source plan: `docs/clawperch-v5-desktop-mvp-development-plan.md`
> Related ADRs:
> - `docs/architecture/adr-0001-desktop-shell-tauri.md`
> - `docs/architecture/adr-0002-runtime-snapshot-contract.md`
> - `docs/architecture/adr-0003-python-adapter-sidecar.md`
> - `docs/architecture/adr-0004-local-sqlite-persistence.md`
> - `docs/architecture/adr-0005-command-broker-safety-model.md`

## 1. 目标

V5 的目标是把 V4.8 的 Agent Mission Control 原型推进为本地桌面 MVP，但不把 UI、运行时来源、命令执行和持久化混在一起。

本规格锁定第一版可实施边界：

- 桌面壳使用 Tauri，前端使用 React + TypeScript + Vite。
- 包管理器使用 `pnpm`，仓库根目录使用 workspace。
- Runtime Snapshot 升级为共享 contract package。
- Runtime Adapter 先以 Python sidecar 运行。
- 本地持久化使用 SQLite。
- 所有命令经过 Command Broker。
- UI 只消费验证后的 Runtime Snapshot，不直接读取 OpenClaw、Codex、本地扫描器、日志或文件系统。

## 2. 非目标

V5 MVP 不做：

- 云后端、同步、多用户权限、计费或团队管理。
- 真实危险命令执行。
- 任意插件市场或通用连接器系统。
- 直接从 React 读取 OpenClaw、Codex session、进程列表、日志或文件。
- 重做 V4 视觉方向。
- 完整 i18n 框架。中文仍是面向用户的默认文案语言，代码标识符保持英文。

## 3. 最终运行模式

V5 支持三个显式模式。当前模式必须在 Runtime Snapshot 面板中可见。

| Mode | 用途 | 数据来源 | 命令行为 |
| --- | --- | --- | --- |
| `fixture` | 本地开发、截图、确定性回归 | checked-in fixtures | 只模拟命令 |
| `local-readonly` | 第一版真实工作站只读集成 | 显式配置的本地来源 | 只允许 safe commands |
| `local-guarded` | MVP 后的受控变更预备模式 | 本地来源 + 审批规则 | safe + guarded commands 通过 broker，dangerous 仍阻止 |

默认安装进入 `fixture` 模式，`privacyMode` 默认 `strict`，真实来源默认关闭。

## 4. 仓库结构

V5 实施从以下结构开始：

```text
apps/
  desktop/
    package.json
    src/
      main.tsx
      app/
        App.tsx
        AppShell.tsx
      features/
        agent-fleet/
        runtime-snapshot/
        command-center/
        settings/
      services/
      stores/
      styles/
      test/
    src-tauri/
      Cargo.toml
      src/
        main.rs
        commands/
        storage/
        adapter_runner/
        command_broker/
packages/
  runtime-contract/
    package.json
    schema/runtime-snapshot-v2.schema.json
    src/types.ts
    src/validate.ts
    tests/
  runtime-adapter/
    py/
      pyproject.toml
      clawperch_adapter/
      tests/
    fixtures/
scripts/
  verify_sensitive_markers.py
```

原型目录 `docs/prototypes/` 继续作为设计和回归参考，新 app 代码不得 import 原型 HTML、SVG、Python generator 或原型 runtime adapter 文件。

## 5. 包管理和基础命令

第一版 workspace 使用 `pnpm`。

根目录新增：

```text
package.json
pnpm-workspace.yaml
pnpm-lock.yaml
```

第一版脚本目标：

```bash
pnpm install
pnpm lint
pnpm typecheck
pnpm test
pnpm build
pnpm test:e2e
python3 -m pytest packages/runtime-adapter/py/tests
cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml
cargo clippy --manifest-path apps/desktop/src-tauri/Cargo.toml -- -D warnings
```

在 Phase 1 scaffold 前，允许继续使用现有 V4.8 原型验证链作为基线。

## 6. Runtime Snapshot Contract

Contract package 是 Runtime Snapshot 的唯一共享定义：

```text
packages/runtime-contract/
  schema/runtime-snapshot-v2.schema.json
  src/types.ts
  src/validate.ts
  tests/runtime-snapshot-schema.test.ts
  docs/versioning.md
```

第一版 schema 必须覆盖：

- root fields: `schemaVersion`, `snapshotId`, `mode`, `updatedAt`, `privacyMode`;
- `refreshPolicy`;
- `statusDefinitions`;
- `agents`;
- `tasks`;
- `events`;
- `commandTemplates`;
- `sourceHealth`;
- `governanceSignals`;
- `costSummary`;
- development-only fixture scenario metadata.

验证规则：

- 缺少 `privacyMode` 必须拒绝。
- 未知 Agent status 必须拒绝。
- 命令缺少或错误的 `riskLevel` 必须拒绝。
- 缺少 source health provider 必须拒绝。
- heartbeat stale/offline 字段不是 boolean 必须拒绝。
- fixture mode 中 dangerous command 不得标记为可执行。
- 未知 major schema version 必须拒绝。

TypeScript 类型可以先手写，但必须有测试证明 schema fixture 和 TypeScript validator 一起使用，避免 UI 与 JSON Schema 漂移。

## 7. Frontend Runtime Boundary

React component 不直接调用 Tauri。所有 runtime 行为走 service layer：

```text
apps/desktop/src/services/runtimeSnapshotService.ts
apps/desktop/src/services/settingsService.ts
apps/desktop/src/services/commandService.ts
```

服务接口：

```ts
runtimeSnapshotService.refresh(): Promise<RuntimeSnapshotResult>
runtimeSnapshotService.getCached(): Promise<RuntimeSnapshotResult>
settingsService.load(): Promise<SettingsResult>
settingsService.save(patch: SettingsPatch): Promise<SettingsResult>
commandService.preview(request: CommandRequest): Promise<CommandPreviewResult>
commandService.executeSafe(request: CommandRequest): Promise<CommandResultEnvelope>
```

服务层规则：

- 每个 Tauri response 先通过 schema 或 typed parser。
- 组件只接收 typed result，不解析 raw exception。
- 失败时保留 last valid snapshot。
- 错误 message 只能是 sanitized user-facing summary。
- retry 和 backoff 由 store/service 管理，presentational components 不做重试策略。

## 8. Frontend Store 与 UI 状态

Runtime Snapshot store 第一版状态：

```text
snapshot
status: idle | loading | ready | stale | error
selectedAgentId
expandedAgentId
filter
searchQuery
lastRefreshStartedAt
lastRefreshCompletedAt
adapterError
```

不变量：

- 首屏没有 row 默认展开。
- compact Agent row 只显示 Agent、状态、短任务名、heartbeat、展开 affordance。
- queue、成本、recent event、tool/runtime counts、explanatory context 只出现在 expanded row 或 detail drawer。
- `selectedAgentId` 可以被当前 filter 隐藏，drawer 必须显示 filtered-detail warning，不得清空选择。
- filters/search 不修改 snapshot 数据，只派生 visible rows。
- status 排序使用 snapshot 的 `statusDefinitions.sortRank`，并优先暴露 blocked、failed、offline、stale、high-risk task。

必须保留的 V4 行为：

- compact horizontal Agent rows；
- selected row + right detail drawer；
- filtered-out selected detail warning；
- source health、privacy mode、governance signals 可见；
- 不显示 raw prompt、secret、full command、full log body。

## 9. Adapter Sidecar Invocation

Python adapter package 提供 CLI：

```bash
clawperch-adapter generate \
  --sources <source-config.json> \
  --output <runtime-snapshot.json> \
  --mode fixture|local-readonly \
  --privacy strict
```

Tauri local runtime service 流程：

```text
refresh_runtime_snapshot
  -> create adapter run summary
  -> write temporary source config
  -> launch adapter with bounded timeout
  -> read output file
  -> validate Runtime Snapshot schema
  -> run sensitive marker scan / privacy assertions
  -> persist accepted snapshot and adapter summary
  -> delete temp output unless debug retention is enabled
  -> return CommandResponse<RuntimeSnapshot>
```

Exit code mapping：

| Exit code | Runtime error code | UI behavior |
| --- | --- | --- |
| `0` | none | 更新 UI |
| `10` | `SourceDegraded` | 更新 UI 并显示 degraded source warning |
| `20` | `AdapterValidationFailed` | 保留 previous snapshot，显示验证失败 |
| `30` | `PrivacyBlocked` | 保留 previous snapshot，显示 privacy block |
| `40` | `SourceConfigInvalid` | 显示 settings/source config error |
| `50` | `AdapterUnavailable` 或 `Unknown` | 保留 previous snapshot，显示 adapter failure |

Provider conceptual interface：

```text
read_source() -> SourceSnapshot
health() -> SourceHealth
sanitize(SourceSnapshot) -> SanitizedSourceSnapshot
map(SanitizedSourceSnapshot) -> PartialRuntimeSnapshot
```

第一版 fixture providers：

- `OpenClawFixtureProvider`
- `CodexFixtureProvider`
- `LocalScannerFixtureProvider`
- `LogsFixtureProvider`

## 10. Tauri Command Envelope

所有 Tauri command 返回统一 envelope：

```text
CommandResponse<T>
- ok: boolean
- data?: T
- error?: RuntimeError
- requestId: string
- completedAt: string
```

RuntimeError：

```text
code:
  AdapterUnavailable
  AdapterValidationFailed
  PrivacyBlocked
  SourceConfigInvalid
  SourceDegraded
  StorageUnavailable
  CommandBlocked
  CommandFailed
  Unknown
message: sanitized user-facing message
source?: openclaw | codex | localScanner | logs | storage | commandBroker
retryable: boolean
evidenceEventIds?: string[]
```

Frontend 必须根据 `code` 分支，不解析 message。

## 11. SQLite 第一版 Schema

Phase 5 引入 versioned migrations。第一版 SQL：

```sql
CREATE TABLE schema_migrations (
  version INTEGER PRIMARY KEY,
  applied_at TEXT NOT NULL
);

CREATE TABLE settings (
  key TEXT PRIMARY KEY,
  value_json TEXT NOT NULL,
  updated_at TEXT NOT NULL
);

CREATE TABLE source_configs (
  id TEXT PRIMARY KEY,
  provider TEXT NOT NULL,
  enabled INTEGER NOT NULL CHECK (enabled IN (0, 1)),
  config_json TEXT NOT NULL,
  created_at TEXT NOT NULL,
  updated_at TEXT NOT NULL
);

CREATE TABLE runtime_snapshots (
  id TEXT PRIMARY KEY,
  schema_version TEXT NOT NULL,
  mode TEXT NOT NULL,
  snapshot_json TEXT NOT NULL,
  agent_count INTEGER NOT NULL,
  task_count INTEGER NOT NULL,
  event_count INTEGER NOT NULL,
  created_at TEXT NOT NULL
);

CREATE TABLE adapter_runs (
  id TEXT PRIMARY KEY,
  mode TEXT NOT NULL,
  status TEXT NOT NULL,
  source_states_json TEXT NOT NULL,
  agent_count INTEGER NOT NULL,
  task_count INTEGER NOT NULL,
  event_count INTEGER NOT NULL,
  error_code TEXT,
  sanitized_message TEXT,
  started_at TEXT NOT NULL,
  completed_at TEXT
);

CREATE TABLE command_audits (
  id TEXT PRIMARY KEY,
  command_id TEXT NOT NULL,
  target_kind TEXT NOT NULL,
  target_id TEXT NOT NULL,
  risk_level TEXT NOT NULL,
  status TEXT NOT NULL,
  approval_required INTEGER NOT NULL CHECK (approval_required IN (0, 1)),
  approved_at TEXT,
  result_json TEXT,
  created_at TEXT NOT NULL
);
```

写入前和读取后都要 validate。任何表都不得保存 raw prompt、secret、full shell command、full log body、raw provider payload。

## 12. Command Broker MVP

Command contracts：

```text
CommandRequest
- commandId
- targetKind: agent | task | source | app
- targetId
- requestedAt
- snapshotId
- approvalId?

CommandPreview
- commandId
- targetKind
- targetId
- riskLevel: safe | guarded | dangerous
- approvalRequired
- expectedTransition
- rollbackActionId?
- summary
- blockedReason?

CommandResult
- commandId
- targetKind
- targetId
- status: previewed | approved | sent | failed | rolled_back | blocked
- summary
- expectedTransition
- rollbackActionId?
- auditId
- evidenceEventIds
- error?
```

第一批命令：

| Command ID | Risk | Behavior |
| --- | --- | --- |
| `refresh_runtime_snapshot` | safe | 刷新 snapshot |
| `open_log_summary` | safe | 打开 sanitized log/evidence summary |
| `focus_agent` | safe | UI selection intent only |
| `preview_retry_task` | guarded | 只预览，不真实执行 |
| `request_agent_recover` | guarded | 记录 approval/blocked result |
| `rollback_last_command` | guarded | V5 MVP 中 blocked/simulated |
| `execute_shell_command` | dangerous | 始终 blocked |

规则：

- UI 不能构造 shell 字符串。
- unknown command 必须拒绝。
- guarded command 需要 approval record。
- guarded command 使用 stale snapshot 时必须拒绝。
- dangerous command 在 V5 MVP 始终 blocked。
- 每次 command attempt 都写 command audit metadata。

## 13. 第一批 Playwright Journeys

Phase 3 起新增 Playwright journeys：

```text
launch fixture mode
render base 6/8 Agent snapshot
render 20-Agent density
render 50-Agent density
filter offline Agents
open failed-command Agent detail
preserve selected detail when current filter hides it
preview safe command
show guarded command approval/block state
open settings and persist refresh interval
```

截图检查重点：

- 首屏像操作台，不像 landing page。
- compact rows 初始单行、不展开。
- 50-Agent density 没有 row-height jump。
- drawer 与 selected row 同步。
- source health、privacy mode、mode badge 可见。

## 14. 安全与隐私验证

维护 forbidden marker list，覆盖：

```text
RAW_PROMPT_SHOULD_NOT_LEAK
SECRET_VALUE_SHOULD_NOT_LEAK
API_KEY_SHOULD_NOT_LEAK
FULL_COMMAND_SHOULD_NOT_LEAK
FULL_LOG_BODY_SHOULD_NOT_LEAK
UNAUTHORIZED_FILE_CONTENT_SHOULD_NOT_LEAK
```

扫描对象：

- adapter generated snapshot JSON；
- rendered DOM snapshot；
- SQLite rows；
- command audit result JSON；
- sanitized logs；
- packaged-app generated files。

失败策略：

- adapter privacy block 是 blocking error；
- UI DOM marker scan 失败不能进入下一 phase；
- SQLite marker scan 失败不能发布 release candidate。

## 15. Phase 0 自审

本规格解决了 V5 checklist 中 Phase 0 的关键决策：

- final runtime modes: `fixture`, `local-readonly`, `local-guarded`；
- final Tauri command whitelist；
- final package manager: `pnpm`；
- root workspace structure；
- Runtime Snapshot schema package shape；
- Python adapter sidecar invocation strategy；
- SQLite schema and migration strategy；
- first safe/guarded/dangerous commands；
- first Playwright journeys and visual surfaces。

已避免的范围膨胀：

- 没有引入云后端。
- 没有启用危险命令执行。
- 没有把 adapter 逻辑移入 React。
- 没有把完整 i18n、插件市场或真实 source provider 放进 V5 MVP。

剩余必须由实施计划覆盖：

- 每个 phase 的红灯测试、最小实现、验证命令和 commit checkpoint；
- 从 V4.8 原型 adapter 到 `packages/runtime-adapter` 的迁移步骤；
- compact Agent row 的组件测试和 screenshot 回归；
- sensitive marker scan 在 adapter、DOM、SQLite、audit 的落点。
