# ClawPerch V4.5 Agent Mission Control Interactive Prototype

这是 V4.4 横条 Agent Fleet 后的下一阶段：在保留横条列表、筛选、搜索和右侧详情的基础上，参考 Mission Control 的控制面信息架构，加入全局跳转、任务管线、活动流、质量门禁和 Agent 指令台。

## 参考边界

- 借鉴 Mission Control 的产品组织方式：任务、Agent、活动、成本和治理信号集中到一个控制面。
- 不复制 Mission Control 的代码、截图素材或完整后台范围。
- ClawPerch 仍然聚焦 OpenClaw / Codex Agent 桌面巡检和轻量调度，而不是完整团队后台。

## 文件

| 文件 | 用途 |
| --- | --- |
| `index.html` | 零依赖可交互原型，可直接用浏览器打开。 |
| `agent_runtime_state.json` | OpenClaw Agent runtime state 与控制面摘要的 mock 数据契约。 |
| `verify_interactive_agent_fleet.py` | 本地静态校验脚本。 |

## 交互点

- 左侧控制台导航：总览、Agents、任务、活动、记忆、设置。
- 全局跳转输入框：可输入 Agent、任务、日志或审批关键词，按 Enter 后同步到 Agent 搜索。
- 任务管线：Inbox / 已分配 / 执行中 / 待复核 / 完成，用于模拟任务从收件到回执的运营视图。
- 活动流：展示当前选中 Agent、任务事件、日志异常和成本阈值更新。
- 质量门禁：展示审批、测试/日志回执和离线运行时风险。
- 6 / 20 / 50 Agents 场景切换，用于验证不同密度。
- 状态筛选：全部、阻塞、运行中、恢复中、空闲、失败、离线。
- 搜索 Agent、任务、队列或最近事件。
- 默认 Agent 条目是单行横条，只展示 Agent、状态、任务短名、心跳和展开入口；初始状态不展开任何行。
- 点击 Agent 横条后，该行才展开最近事件、Token / 成本、工具调用、队列和下一步动作，并同步右侧 Agent 详情。
- Agent 指令台暴露 Wake / Spawn / Hide / Sync Config 原型动作。
- 键盘可用：Agent 行支持 Tab 聚焦、上下方向键移动、Enter/Space 选择。


## V4.7 Runtime Contract

V4.7 将 mock 数据升级为 `clawperch.agent-runtime-state.v2`。这个契约把展示数据拆成 Runtime Snapshot、Agent、Task、Event、Command、Cost 和 Governance signals，便于后续接入 OpenClaw / Codex runtime 前先验证状态语义。

### Agent / Task / Event / Command 实体关系

- Agent 表示 OpenClaw / Codex / local runtime 中的执行单元。
- Task 表示用户真正追踪的工作对象。
- Event 同时服务活动流、日志证据和详情抽屉。
- Command 仍是原型动作，不执行真实命令；每个命令都声明 risk level、approval 和 expected transition。

### 异常场景

- 心跳延迟：Agent row 显示短标记，详情解释 stale / offline 阈值。
- Agent 离线：详情显示最后在线时间，并提供重连与日志动作。
- 命令发送失败：任务保持原状态，详情显示失败原因、重试、撤回和日志动作。
- 日志证据缺失：详情显示 `日志证据缺失`，不伪造证据。
- 成本风险：顶部状态和展开态显示 `成本风险`。
- 当前筛选未包含此 Agent：右侧详情保留，并提示清除筛选或选择可见 Agent。

## V4.8 Runtime Adapter

V4.8 将 `agent_runtime_state.json` 从手写 mock 推进为 adapter-generated Runtime Snapshot。`runtime_adapter/fixtures/` 中的 OpenClaw、Codex、本地扫描器和日志 source fixtures 会通过 `runtime_adapter/generate_runtime_state.py` 归一化为 `clawperch.agent-runtime-state.v2`。

运行顺序：

```bash
python3 docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/test_runtime_adapter.py
python3 docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/generate_runtime_state.py
python3 docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/verify_interactive_agent_fleet.py
```

边界：

- 只使用 fake/local fixtures，不连接真实 OpenClaw API 或 Codex session store。
- Adapter 负责隐私清洗；UI 不展示 raw prompt、secret 或完整 shell command。
- 桌面壳选型仍保持开放，V4.8 只验证数据接入边界。

## 验证方式

```bash
python3 docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/verify_interactive_agent_fleet.py
```

期望输出：

```text
Interactive Agent Fleet verification passed
```

## 打开方式

直接打开 `index.html` 即可。也可以在该目录启动本地服务器：

```bash
python3 -m http.server 49707
```
