# ClawPerch 科幻桌面挂件原型 V4

## 设计定位

ClawPerch V4 是一个轻量桌面巡检挂件原型。它不是完整后台 dashboard，而是帮助用户在桌面上持续掌握 OpenClaw 与 Codex agent fleet 的健康、负载、成本和任务队列状态。

## V4 核心变化

V4 聚焦“日常巡检 + 任务队列管理”。相比 V3，V4 保留科幻 HUD 视觉方向，但把交互重点从单个阻塞告警转向“常驻巡检 → 巡检面板 → 任务队列 → 任务详情/命令/日志”的闭环。

## 双层结构

- L0 常驻层：最小化的巡检胶囊，只显示巡检、队列、阻塞和成本状态。
- L1 巡检层：用于判断是否需要介入，核心入口是队列摘要。
- L2 工作层：集中管理运行中、阻塞和空闲任务。
- 任务详情、命令面板和任务日志都绑定到当前选中的任务上下文。

## 原型图片

| 文件 | 用途 |
| --- | --- |
| `storyboard.png` | V4 所有核心屏幕总览。 |
| `00-click-flow-map.png` | L0/L1/L2 点击流和任务上下文路径。 |
| `01-collapsed-perch.png` | 常驻巡检胶囊。 |
| `02-mission-deck.png` | 巡检决策层。 |
| `03-agent-inspector.png` | 任务队列内的任务详情抽屉。 |
| `04-command-palette.png` | 带任务上下文的安全命令面板。 |
| `05-telemetry-logs.png` | 任务过滤后的最近事件和工具调用日志。 |
| `06-queue-board.png` | 运行中 / 阻塞 / 空闲三栏任务队列。 |
| `07-settings.png` | 连接、自动收起、隐私摘要和危险操作设置。 |
| `08-alert-overlay.png` | 高优先级异常入口，处理后回到队列。 |
| `09-command-result.png` | 安全命令发送后的队列回流和状态反馈。 |
| `10-agent-fleet.png` | OpenClaw 多 Agent 横条列表和选中 Agent 详情。 |
| `interactive-agent-fleet/index.html` | V4.7 可点击 Agent Mission Control 原型，用于验证全局跳转、任务管线、活动流、质量门禁、V2 runtime contract，以及 6 / 20 / 50 / Edge Cases Agent 横条密度。 |

## 核心屏幕

1. 常驻巡检：L0 常驻层，显示巡检、队列、阻塞和成本状态。
2. 巡检面板：L1 巡检层，显示健康状态、最近事件、Token / 成本和队列摘要。
3. 任务队列：L2 工作层，按运行中、阻塞、空闲组织任务。
4. 任务详情：从任务卡打开的右侧抽屉，支持返回队列。
5. 命令面板：显示发送对象、目标任务、安全模板和风险说明。
6. 任务日志：显示任务过滤后的最近事件、工具调用和复制摘要动作。
7. 设置：控制自动收起、仅异常弹出、隐私摘要和危险操作。
8. 异常提醒：仅用于高优先级异常，提供查看原因、回到队列和稍后处理。
9. 命令结果：发送安全命令后回到任务队列，显示任务从阻塞切换为恢复中。
10. Agent Fleet：把 OpenClaw 中创建的多个 Agent 作为一等对象展示，每条横条显示状态、当前任务、心跳、Token / 成本和最近事件。V4.5 进一步加入 Mission Control 参考过的全局跳转、任务管线、活动流、质量门禁和 Agent 指令台。

## 主要用户旅程

### 日常巡检

用户从常驻巡检胶囊看到轻量状态，展开巡检面板查看健康、最近事件、成本和队列摘要。如果没有问题，用户收起返回桌面；如果队列积压或阻塞，用户点击进入队列。

### 多 Agent 状态

用户从巡检面板进入 Agent Fleet，先看所有 OpenClaw Agent 的横条列表：阻塞 Agent 置顶，运行中、恢复中和空闲 Agent 继续向下排列。每条默认横条只展示 Agent、状态、当前任务短名和最后心跳，初始状态不展开任何行；点击横条后，该行进入展开态，才显示 Token / 成本、最近事件、工具调用、队列上下文和可执行动作，右侧详情抽屉同步显示完整运行指标。

### 可点击 Agent Fleet

V4.4 在 `interactive-agent-fleet/index.html` 中提供可交互原型。用户可以切换 6 / 20 / 50 Agents、按状态筛选、搜索 Agent，并点击横条验证“展开行 + 右侧详情同步”的交互。

V4.7 进一步把 mock runtime state 升级为 `clawperch.agent-runtime-state.v2`，用于验证 Agent、Task、Event、Command、Cost、Governance、刷新策略、隐私模式和异常状态的关系。互动原型现在覆盖心跳延迟、Agent 离线、命令发送失败、日志证据缺失、成本风险和筛选隐藏详情提示。

V4.8 新增 Runtime Adapter spike：`interactive-agent-fleet/runtime_adapter/` 使用 fake/local source fixtures 生成 `clawperch.agent-runtime-state.v2`，让互动原型先验证 OpenClaw / Codex / local scanner / logs source 的归一化边界，而不是直接进入桌面 app 实现。

### 任务队列

用户进入任务队列后按运行中、阻塞、空闲三栏扫描任务。点击任务卡打开任务详情；需要指令时打开命令面板；需要证据时打开任务日志。完成操作后回到任务队列。

### 命令结果

用户从命令面板发送安全模板后，界面回到任务队列，并用绿色结果条、任务卡状态和最近事件说明“命令已发送、SCOUT 正在恢复”。如果用户判断发送有误，可以撤回指令；如果需要证据，可以直接查看日志。

## 交互模型

```mermaid
flowchart LR
    A[常驻巡检 / L0 常驻层] -->|展开| B[巡检面板 / L1 巡检层]
    B -->|进入队列| C[任务队列 / L2 工作层]
    B -->|查看 Agent| H[Agent Fleet]
    C -->|点击任务| D[任务详情]
    C -->|安全命令| E[命令面板]
    C -->|查看日志| F[任务日志]
    E -->|发送成功| G[命令结果]
    D -->|返回队列| C
    E -->|发送或取消| C
    G -->|恢复中| C
    F -->|回到队列| C
    H -->|进入队列| C
    H -->|返回巡检| B
    C -->|返回巡检| B
    B -->|收起| A
```

## 实现说明

- V4 使用 `make_sci_fi_v4.py` 生成 SVG，并通过 `rsvg-convert` 或 `cairosvg` 导出 PNG。
- SVG 是可编辑源文件，PNG 是评审用导出图。
- V4 不修改 V3 资产，所有文件位于 `docs/prototypes/clawperch-sci-fi-v4/`。
- 原型默认隐藏 raw prompt、secret 和完整 shell command，只展示隐私摘要。

## 验证方式

```bash
python3 docs/prototypes/clawperch-sci-fi-v4/make_sci_fi_v4.py
python3 docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/test_runtime_adapter.py
python3 docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/generate_runtime_state.py
python3 docs/prototypes/clawperch-sci-fi-v4/verify_sci_fi_v4.py
python3 docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/verify_interactive_agent_fleet.py
```

期望输出：

```text
V4 prototype verification passed
```
