# ClawPerch V4.8 Runtime Adapter Spike Design Spec

## 1. 背景

ClawPerch V4.7 已经把互动原型的数据基础升级为 `clawperch.agent-runtime-state.v2`，明确了 Runtime Snapshot、Agent、Task、Event、Command、Cost、Governance、刷新策略、隐私模式和异常状态的关系。

下一阶段的主要风险不再是原型能否表达状态，而是真实工程实现是否会把 OpenClaw、Codex、本地扫描器、日志来源和桌面壳 UI 直接耦合在一起。一旦 UI 直接读取多种 runtime source，后续会很难测试、替换或保护隐私边界。

V4.8 的目标是先定义并验证 Runtime Adapter 这一层：所有外部或本地 runtime source 都先归一化为 V2 Runtime Snapshot，再交给 UI 使用。桌面壳选型在本阶段只做决策框架和最小 spike 边界，不直接搭完整 app。

## 2. 目标

V4.8 应完成五件事：

1. 定义 Runtime Adapter 的职责、输入源、输出契约和错误边界。
2. 设计 fake/local adapter spike，让 V2 Runtime Snapshot 可以从可替换的数据源生成。
3. 定义 OpenClaw、Codex session scanner、local scanner 和 logs source 的最小映射规则。
4. 明确桌面壳选型标准，避免过早绑定 Tauri、Electron 或原生菜单栏方案。
5. 建立验证方式，确保 adapter 输出不泄漏 raw prompt、secret 或完整 shell command，并持续满足 V2 contract verifier。

## 3. 方案比较

### 方案 A：Adapter-first Spike（推荐）

先新增一个 runtime adapter 边界，用 fake/local source 生成 `clawperch.agent-runtime-state.v2`。互动原型仍可继续读取 JSON，但 JSON 不再被视为手写 mock，而是 adapter 输出物。

优点：

- 先解决真实接入前的工程边界问题。
- 保持 UI 与 runtime source 解耦，后续桌面壳可替换。
- 可以用现有 verifier 继续锁住 V2 contract、异常场景和隐私规则。

代价：

- 还不会产生完整桌面 app。
- 需要新增少量 adapter 测试和生成脚本。

### 方案 B：Desktop-shell-first MVP

先选择 Tauri 或 Electron，搭建窗口、托盘或菜单栏壳，再嵌入现有互动原型。

优点：

- 更快看到像产品的可运行 app。
- 能尽早暴露桌面权限、打包和窗口行为问题。

代价：

- 容易把 mock JSON 和 UI 绑定进桌面壳。
- 在 runtime source 不清楚时，桌面框架讨论会抢走核心设计注意力。

### 方案 C：Spec-only Architecture Pass

只写架构和选型规格，不做任何 adapter spike。

优点：

- 风险最低，文档最清楚。
- 不会引入半成品工程目录。

代价：

- 无法验证 V2 contract 从生成器输出到原型消费的实际摩擦。
- 下一阶段仍可能在实现时发现字段、路径或隐私边界问题。

V4.8 选择方案 A。

## 4. V4.8 架构

V4.8 引入一个轻量 Runtime Adapter 层，但仍保持项目处于 prototype / spike 阶段。

```text
OpenClaw source     \
Codex source         -> Runtime Adapter -> Runtime Snapshot v2 JSON -> Interactive Agent Fleet UI
Local scanner       /
Logs source         /
```

### 4.1 Runtime Adapter 职责

Runtime Adapter 只做四件事：

- 读取一个或多个 source snapshot。
- 将 source-specific 字段映射为 V2 contract 的 Agent / Task / Event / Command / Cost / Governance 实体。
- 应用隐私策略，删除 raw prompt、secret、完整 shell command 和未授权日志正文。
- 输出可被 `verify_interactive_agent_fleet.py` 验证的 Runtime Snapshot v2。

Runtime Adapter 不做以下事情：

- 不渲染 UI。
- 不执行真实命令。
- 不直接决定桌面壳技术。
- 不持久化用户敏感内容。
- 不绕过 V4.7 的 command approval / rollback 语义。

### 4.2 Source 边界

V4.8 先定义四类 source 的最小输入形状。

#### OpenClaw Source

用于表示 OpenClaw 创建或管理的 Agent。

最小输入：

- `sourceAgentId`
- `displayName`
- `status`
- `currentTask`
- `lastHeartbeatAt`
- `workspace`
- `toolCallSummary`
- `allowedActions`

输出重点：

- 生成 `Agent.provider = "openclaw"`。
- 将 OpenClaw 状态归一化到 `blocked | failed | running | recovering | idle | offline`。
- 将需要人工确认的动作映射为 `Task.requiresApproval = true` 或 guarded command。

#### Codex Source

用于表示 Codex task / session scanner 看到的本地或远程任务状态。

最小输入：

- `sessionId`
- `threadOrTaskTitle`
- `branch`
- `phase`
- `lastActivityAt`
- `verificationSummary`
- `gitState`

输出重点：

- 生成 `Agent.provider = "codex"` 或 `Task.ownerAgentId`。
- 将验证结果写入 Event evidence 摘要，而不是原始日志全文。
- 将 git / branch 状态表达为 Task phase、Event 或 Governance signal。

#### Local Scanner Source

用于表示本机可见的进程、工作区、文件状态和心跳。

最小输入：

- `workspacePath`
- `processState`
- `lastSeenAt`
- `scannerWarnings`

输出重点：

- 驱动 `heartbeat.stale` 和 `heartbeat.offline`。
- 驱动 `sourceHealth.localScanner`。
- 不读取或展示未授权文件内容。

#### Logs Source

用于表示可展示的日志证据摘要。

最小输入：

- `eventId`
- `targetId`
- `severity`
- `summary`
- `evidenceSummary`
- `available`

输出重点：

- `available = false` 时生成日志证据缺失事件。
- 只输出 summary / evidence summary。
- 不输出 raw prompt、secret、完整 shell command。

### 4.3 输出契约

Adapter 输出必须继续使用：

```text
clawperch.agent-runtime-state.v2
```

输出文件在 spike 阶段仍可落到：

```text
docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/agent_runtime_state.json
```

但 implementation plan 应将“手写 mock JSON”逐步替换为“由 adapter fixture 生成 JSON”。原型 HTML 不需要知道 JSON 是手写还是生成。

### 4.4 隐私边界

V4.8 必须延续 V4.7 隐私原则：

- 默认开启 `privacyMode.hideRawPrompt`。
- 默认开启 `privacyMode.hideSecrets`。
- 默认开启 `privacyMode.hideFullCommand`。
- Event summary 和 evidence 只能是摘要级别。
- verifier 必须继续扫描敏感示例 marker。

新增要求：

- Adapter fixture 中也不得包含 raw prompt、secret、完整 shell command。
- 如果 source 输入包含敏感字段，adapter 测试必须证明输出会移除或摘要化。
- UI 不负责二次清洗；清洗必须发生在 adapter 边界。

## 5. Desktop Shell 决策标准

V4.8 不直接选择最终桌面框架，但需要给 V4.9 或 app MVP 留出决策标准。

### Tauri 候选条件

更适合：

- 需要较小安装包。
- 需要 Rust sidecar 管理本地扫描、文件权限和进程访问。
- UI 仍是 Web 技术，但希望本地权限边界更窄。

风险：

- 团队需要接受 Rust / Tauri 工具链。
- 早期 spike 可能花时间在打包而非 runtime adapter。

### Electron 候选条件

更适合：

- 需要快速复用 Web UI、Node 文件系统能力和成熟桌面生态。
- 需要更快做出跨平台窗口行为。

风险：

- 包体和资源占用更大。
- Node 权限边界必须严格设计，避免 renderer 直接访问敏感资源。

### 原生菜单栏 / 轻量壳候选条件

更适合：

- ClawPerch 最终定位是常驻巡检挂件，而不是完整控制台应用。
- UI 只需要小窗口、托盘、通知和深链入口。

风险：

- 与当前 Mission Control 风格的复杂信息架构可能不匹配。
- 需要更早压缩交互范围。

V4.8 的决策产物应是一个矩阵，而不是立即锁死框架。

## 6. Spike 文件范围

如果该规格进入实施计划，建议修改或创建：

- `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/`
  - 新增 adapter spike 目录，放置 source fixtures、adapter 脚本和测试。
- `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/fixtures/*.json`
  - 放置 OpenClaw / Codex / local scanner / logs 的最小输入样例。
- `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/generate_runtime_state.py`
  - 从 fixtures 生成 `agent_runtime_state.json`。
- `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/test_runtime_adapter.py`
  - 验证字段映射、异常场景、隐私清洗和输出 V2 contract。
- `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/verify_interactive_agent_fleet.py`
  - 增加 adapter 生成入口或生成物一致性检查。
- `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/README.md`
  - 记录 adapter spike 的运行方式和边界。
- `docs/prototypes/clawperch-sci-fi-v4/README.md`
  - 补充 V4.8 说明。
- `tasks/todo.md`
  - 跟踪 V4.8 规格、计划、实现和验证。

## 7. 不做范围

V4.8 不做以下内容：

- 不连接真实 OpenClaw API。
- 不读取真实 Codex 会话数据库或私有日志。
- 不搭完整 Tauri / Electron 应用。
- 不实现托盘、通知、自动启动或系统权限申请。
- 不执行真实命令。
- 不设计团队账号、云同步、远程计费或权限后台。

## 8. 验收标准

V4.8 规格和后续实施完成后，评审者应能判断：

- Runtime Adapter 的职责和非职责清楚。
- 每类 source 到 V2 contract 的最小映射规则清楚。
- fake/local adapter 可以生成当前互动原型消费的 Runtime Snapshot v2。
- 生成物继续通过 V4.7 verifier。
- 敏感输入不会进入 adapter 输出。
- 桌面壳选型有明确标准，但没有过早绑定具体框架。

## 9. 验证计划

实施阶段至少应运行：

```bash
python3 docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/test_runtime_adapter.py
python3 docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/generate_runtime_state.py
python3 docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/verify_interactive_agent_fleet.py
python3 docs/prototypes/clawperch-sci-fi-v4/verify_sci_fi_v4.py
python3 -m py_compile docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/generate_runtime_state.py
```

如果 implementation plan 修改 `index.html` 中的 JavaScript，还需要继续运行 JS 语法检查。

## 10. 自审记录

- 占位符检查：本文不包含待填充标记、临时事项标记或未完成章节。
- 范围检查：V4.8 聚焦 Runtime Adapter spike 与桌面壳决策标准，不进入真实 app 实现。
- 一致性检查：本文延续 V4.7 的 Runtime Snapshot v2 和隐私边界，没有改变 Agent row 交互原则。
- 风险检查：最大风险是 adapter 目录过早变成产品实现；实施计划应保持 fake/local fixtures 和生成器级别，避免连接真实 runtime。
