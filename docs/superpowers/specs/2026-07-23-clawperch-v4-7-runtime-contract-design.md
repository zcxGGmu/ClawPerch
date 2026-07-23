# ClawPerch V4.7 Runtime Contract & Edge Cases Design Spec

## 1. 背景

ClawPerch V4.6 已经验证了 Agent Fleet 的核心交互方向：默认 Agent 条目是紧凑单行横条，点击后才展开最近事件、Token / 成本、工具调用、队列上下文和下一步动作，右侧详情抽屉同步当前 Agent。

当前 `interactive-agent-fleet/agent_runtime_state.json` 仍偏向“展示型 mock 数据”。它能支撑原型渲染，但还没有明确回答真实 OpenClaw / Codex 运行时接入时必须处理的问题：

- 哪些字段是运行时必填，哪些只是展示增强。
- Agent、Task、Event、Command、Cost、Governance 之间如何关联。
- 心跳过期、Agent 离线、命令失败、日志缺失、成本超限时，界面应该显示什么。
- 全局搜索、状态筛选和右侧详情在异常情况下如何保持一致。
- 哪些动作只是原型按钮，哪些未来需要审批、证据或回滚机制。

V4.7 的目标不是进入桌面应用实现，而是在继续维护互动原型的前提下，把 runtime state contract 和异常状态模型设计到可执行、可验证的程度。

## 2. 目标

V4.7 应完成四件事：

1. 将 mock runtime state 升级为更接近真实接入的契约，明确根对象、实体、字段语义和关联关系。
2. 补齐异常场景矩阵，让 Agent Fleet 不只展示正常运行，也能表达离线、失败、阻塞、命令失败、日志缺失和成本风险。
3. 定义互动原型的 UI 反应规则，确保紧凑横条原则不被破坏。
4. 增强 verifier，让契约、异常场景和交互标记可以被本地脚本检查。

## 3. 方案比较

### 方案 A：Runtime Contract + Edge Case Pass（推荐）

先把 `agent_runtime_state.json` 升级为 V4.7 契约，并在互动原型中加入边界场景视图。实现时主要修改 mock 数据、静态 HTML、README 和 verifier。

优点：

- 解决真实接入前最大的结构风险。
- 保持原型阶段节奏，不被完整 app 实现拖住。
- 可以通过本地 verifier 检查字段、状态和文案标记。

代价：

- 仍然不会连接真实 OpenClaw / Codex runtime。
- 会让 mock contract 比当前版本更严格，后续改字段需要同步 verifier。

### 方案 B：继续视觉 polish

继续优化 HUD 视觉、间距、颜色、动效和微交互。

优点：

- 对展示评审更直观。
- 改动风险较低。

代价：

- 不解决 runtime 数据语义。
- 容易继续堆视觉而掩盖状态模型不完整的问题。

### 方案 C：直接进入桌面 app MVP

开始搭建真实桌面应用壳，尝试接入 runtime 数据。

优点：

- 更快进入工程验证。
- 能暴露真实 API、权限和刷新机制问题。

代价：

- 当前 contract 还不够清晰，容易把 mock 假设写进产品实现。
- 需要同时处理技术选型、进程权限、数据订阅和 UI 状态，范围过大。

V4.7 选择方案 A。

## 4. V4.7 契约架构

V4.7 在现有 `clawperch.agent-runtime-state.v1` 基础上演进为原型契约的下一版。实现时建议将 `schemaVersion` 升级为：

```text
clawperch.agent-runtime-state.v2
```

V2 契约应保留 V1 中已经被 UI 使用的字段含义，但将数据拆成更清楚的运行时实体。

### 4.1 根对象：Runtime Snapshot

根对象代表 ClawPerch 某次刷新拿到的完整运行时快照。

必需字段：

- `schemaVersion`：契约版本，V4.7 使用 `clawperch.agent-runtime-state.v2`。
- `updatedAt`：快照生成时间，ISO 8601 字符串，必须含时区。
- `refreshPolicy`：刷新策略，包括 `mode`、`intervalSeconds`、`staleAfterSeconds`、`offlineAfterSeconds`。
- `privacyMode`：隐私策略，至少包含 `hideRawPrompt`、`hideSecrets`、`hideFullCommand`。
- `sourceHealth`：OpenClaw / Codex / local scanner 的连接健康状态。
- `statusDefinitions`：Agent 状态枚举、排序、颜色和默认动作。
- `agents`：Agent 实体列表。
- `tasks`：Task 实体列表。
- `events`：最近活动与证据事件。
- `commandTemplates`：可展示但不直接执行的命令模板。
- `costSummary`：Token、成本、阈值和风险标记。
- `governanceSignals`：审批、质量门禁、隐私和离线风险。
- `scenarioPresets`：6 / 20 / 50 / edge case 场景定义。
- `interactionRules`：原型必须遵守的交互规则。

### 4.2 Agent 实体

Agent 是 OpenClaw 或 Codex 创建/扫描到的运行单元。Agent 行默认只显示单行摘要，更多内容进入展开态和详情抽屉。

必需字段：

- `id`：稳定 key，不能依赖展示名。
- `name`：显示名，例如 `SCOUT`、`CODEX-1`。
- `provider`：`openclaw | codex | local | unknown`。
- `status`：`blocked | failed | running | recovering | idle | offline`。
- `statusReason`：状态原因短句，blocked / failed / offline 必填。
- `currentTaskId`：当前 Task id；空闲时可为 `null`。
- `heartbeat`：包含 `lastSeenAt`、`secondsAgo`、`stale`、`offline`。
- `workspace`：运行所在 workspace 或队列。
- `capabilities`：能力标签，例如 `code`、`test`、`research`、`planning`。
- `runtime`：包含 `runtimeMinutes`、`toolCalls`、`successCalls`、`failureCalls`。
- `spend`：包含 `tokens`、`costUsd`、`thresholdState`。
- `lastEventId`：最近事件 id。
- `allowedActionIds`：当前允许展示的 action id 列表。

### 4.3 Task 实体

Task 是用户真正要追踪的工作对象，可以由一个 Agent 执行，也可以在队列中等待分配。

必需字段：

- `id`：稳定 Task id。
- `title`：短标题。
- `state`：`inbox | assigned | running | blocked | review | done | failed`。
- `priority`：`low | normal | high | urgent`。
- `ownerAgentId`：所属 Agent id；未分配时可为 `null`。
- `queue`：队列或工作区。
- `phase`：当前阶段，例如 `planning`、`implementation`、`verification`、`review`。
- `blockedReason`：阻塞原因；非 blocked 可为 `null`。
- `requiresApproval`：是否需要人工审批。
- `evidenceEventIds`：相关日志、测试、回执事件 id。
- `nextActionId`：推荐下一步 action id。

### 4.4 Event 实体

Event 是活动流、日志证据和详情抽屉的共同来源。

必需字段：

- `id`：稳定事件 id。
- `type`：`agent | task | command | log | cost | system | governance`。
- `severity`：`info | success | warn | risk | error`。
- `timestamp`：ISO 8601 字符串。
- `actorId`：触发方 Agent、系统或用户 id。
- `targetType`：`agent | task | command | system`。
- `targetId`：目标实体 id。
- `summary`：可展示摘要，必须不含 raw prompt、secret 或完整 shell command。
- `evidence`：可选证据摘要，例如测试结果、日志片段、审批回执。

### 4.5 Command Template 实体

V4.7 仍然只做命令原型，不执行真实命令。每个命令必须表达风险和审批边界。

必需字段：

- `id`：稳定 action id。
- `label`：按钮文案。
- `targetKind`：`agent | task | fleet`。
- `riskLevel`：`safe | guarded | destructive`。
- `requiresApproval`：是否必须人工确认。
- `expectedTransition`：发送成功后期望的 Task / Agent 状态变化。
- `rollbackActionId`：可回滚动作；没有时为 `null`。
- `copy`：命令面板中展示的安全说明。

## 5. 异常场景矩阵

V4.7 必须把以下场景加入 contract 和互动原型可见状态。

| 场景 | Contract 信号 | UI 表现 | 用户可用动作 |
| --- | --- | --- | --- |
| Agent 心跳过期但未离线 | `heartbeat.stale=true` | 单行横条显示“心跳延迟”标记 | 查看详情、同步状态 |
| Agent 离线 | `status=offline`、`heartbeat.offline=true` | 排序靠前但低于 blocked / failed，详情抽屉显示最后在线时间 | 重连、查看日志 |
| 命令发送失败 | command event `severity=error` | 任务仍保持原状态，结果条显示失败原因 | 重试、撤回、查看日志 |
| 日志缺失 | Event evidence 为空或 `sourceHealth.logs=degraded` | 详情抽屉显示“日志证据缺失” | 刷新、打开源 |
| 成本超限 | `spend.thresholdState=risk` 或 cost signal risk | 顶部状态条与 Agent 展开态显示成本风险 | 暂停、设置阈值 |
| 审批未处理 | `requiresApproval=true` | Quality Gate 显示审批阻塞，blocked task 写明等待人 | 批准、拒绝、查看上下文 |
| 50+ Agent 密度 | scenario preset `fifty` 或更多 | 默认仍为单行横条，不展开任何行 | 筛选、搜索、键盘导航 |
| 当前详情被筛选隐藏 | active Agent 不在 filtered rows | 详情抽屉保持但显示“当前筛选未包含此 Agent” | 清除筛选、选择可见 Agent |

## 6. UI 反应规则

V4.7 必须继续遵守 V4.6 lessons：

- 默认 Agent 条目必须是一个紧凑单行横条。
- 单行横条只展示 Agent、状态、任务短名、心跳和展开入口。
- Token / 成本、最近事件、工具调用、队列和解释性上下文只能进入展开态或右侧详情抽屉。
- 初始状态不展开任何 Agent 行。
- blocked 和 failed Agent 必须保持在首屏可发现。

新增规则：

- 顶部状态区需要显示 runtime snapshot 的刷新时间、source health 和隐私模式。
- 详情抽屉必须能解释当前状态的来源：最近事件、Task、Command 或 Governance signal。
- 命令失败不能被 success copy 覆盖，必须保留失败状态和恢复动作。
- 搜索/筛选不能悄悄清空右侧详情；如果 active Agent 被筛掉，需要给出明确提示。
- 隐私模式默认开启，任何可见示例都不得包含 raw prompt、secret 或完整 shell command。

## 7. 文件范围

如果该规格进入实现阶段，预期修改：

- `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/agent_runtime_state.json`
  - 升级为 V2 runtime snapshot mock contract。
- `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/index.html`
  - 渲染 V2 字段、异常场景、source health、command failure 和 filtered detail 提示。
- `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/verify_interactive_agent_fleet.py`
  - 增加 V2 schema、必填字段、异常场景和隐私标记检查。
- `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/README.md`
  - 记录 V4.7 contract、异常矩阵和验证方式。
- `docs/prototypes/clawperch-sci-fi-v4/README.md`
  - 在 V4 主 README 中补充 V4.7 交付说明。
- `tasks/todo.md`
  - 跟踪 V4.7 规格、计划、实现、验证和阶段提交。
- `tasks/lessons.md`
  - 如果过程中出现纠正或新稳定规则，再记录。

可选创建：

- `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/agent_runtime_state.schema.json`
  - 如果 verifier 需要更严格地复用字段定义，可添加 JSON Schema；否则先用 Python verifier 避免过度工程化。

## 8. 不做范围

V4.7 不做以下内容：

- 不连接真实 OpenClaw API。
- 不连接真实 Codex session scanner。
- 不实现桌面应用框架、菜单栏、系统托盘或后台进程。
- 不设计团队权限、登录、云同步或计费后台。
- 不执行真实命令；命令仍是可视化原型动作。

## 9. 验收标准

V4.7 完成后，评审者应能通过互动原型和 README 判断：

- runtime contract 不再只是展示数据，而是有清晰实体、字段、关联和刷新边界。
- Agent、Task、Event、Command、Cost、Governance 的关系可追踪。
- 心跳过期、离线、命令失败、日志缺失、成本超限和审批阻塞都有可见 UI 反应。
- 6 / 20 / 50 Agent 场景下，默认单行横条仍然成立。
- verifier 能阻止 contract 字段缺失、异常场景缺失、关键 UI marker 缺失和隐私泄漏示例。

## 10. 验证计划

实现阶段至少运行：

```bash
python3 docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/verify_interactive_agent_fleet.py
python3 docs/prototypes/clawperch-sci-fi-v4/verify_sci_fi_v4.py
python3 -m py_compile docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/verify_interactive_agent_fleet.py
```

如果修改 `index.html` 中的 JavaScript，还需要运行 JS 语法检查；如果启动本地 server 做视觉检查，需要先用真实 HTTP GET 确认服务可访问。

## 11. 自审记录

- 占位符检查：本文不包含待填充标记、临时事项标记或未完成章节。
- 范围检查：V4.7 聚焦 runtime contract、异常场景和互动原型验证，不进入真实 app 实现。
- 一致性检查：本规格延续 V4.6 的紧凑 Agent 横条规则，没有把成本、日志或长上下文放回默认行。
- 风险检查：最大风险是 V2 contract 一次性过大；实现时应优先覆盖 Agent / Task / Event / Command / Cost / Governance 的最小可用字段，再让 verifier 锁定这些字段。
