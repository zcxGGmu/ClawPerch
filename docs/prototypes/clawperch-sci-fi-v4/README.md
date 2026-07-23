# ClawPerch Sci-Fi Desktop Widget Prototype V4

## 设计定位

ClawPerch V4 是一个轻量桌面巡检挂件原型，重点不是完整后台 dashboard，而是让用户在桌面上持续掌握 OpenClaw 与 Codex agent fleet 的健康、负载、成本和任务队列状态。

## V4 核心变化

V4 focuses on 日常巡检 + 任务队列管理。相比 V3，V4 保留科幻 HUD 视觉方向，但把交互重点从单个阻塞告警转向「常驻巡检 → 队列工作层 → 任务详情/命令/日志」的闭环。

## 双层结构

- L0 Collapsed Perch is the always-on patrol state：只显示巡检、队列、阻塞和成本状态。
- L1 Mission Deck is the patrol decision layer：用于判断是否需要进入队列工作层。
- L2 Queue Board is the task work layer：集中管理 Running、Blocked 和 Idle 任务。
- Agent Inspector, Command Palette, and Telemetry Logs stay scoped to the selected task.

## 原型图片

| File | Purpose |
| --- | --- |
| `storyboard.png` | V4 所有核心屏幕总览。 |
| `00-click-flow-map.png` | L0/L1/L2 点击流和任务上下文路径。 |
| `01-collapsed-perch.png` | 常驻巡检胶囊。 |
| `02-mission-deck.png` | 巡检决策层。 |
| `03-agent-inspector.png` | Queue Board 内的任务详情抽屉。 |
| `04-command-palette.png` | 带任务上下文的安全命令面板。 |
| `05-telemetry-logs.png` | 任务过滤后的最近事件和工具调用日志。 |
| `06-queue-board.png` | Running / Blocked / Idle 队列工作层。 |
| `07-settings.png` | 连接、自动收起、隐私摘要和危险操作设置。 |
| `08-alert-overlay.png` | 高优先级异常入口，处理后回到队列。 |

## 核心屏幕

1. Collapsed Perch：L0 常驻层，显示巡检、队列、阻塞和成本状态。
2. Mission Deck：L1 巡检层，显示健康状态、最近事件、token/cost 和队列摘要。
3. Queue Board：L2 工作层，按 Running、Blocked、Idle 组织任务。
4. Agent Inspector：从任务卡打开的右侧抽屉，支持返回队列。
5. Command Palette：显示发送给哪个 agent、目标任务、安全模板和风险说明。
6. Telemetry Logs：显示任务过滤后的最近事件、工具调用和复制摘要动作。
7. Settings：控制自动收起、仅异常弹出、隐私摘要和危险操作。
8. Alert Overlay：仅用于高优先级异常，提供查看原因、回到队列和稍后处理。

## 主要用户旅程

### 日常巡检

用户从 Collapsed Perch 看到轻量状态，展开 Mission Deck 查看健康、最近事件、成本和队列摘要。如果没有问题，用户收起返回桌面；如果队列积压或阻塞，用户点击进入队列。

### 任务队列

用户进入 Queue Board 后按 Running、Blocked、Idle 扫描任务。点击任务卡打开 Agent Inspector；需要指令时打开 Command Palette；需要证据时打开 Telemetry Logs。完成操作后回到 Queue Board。

## 交互模型

```mermaid
flowchart LR
    A[Collapsed Perch / L0 常驻层] -->|展开| B[Mission Deck / L1 巡检层]
    B -->|进入队列| C[Queue Board / L2 工作层]
    C -->|点击任务| D[Agent Inspector]
    C -->|安全命令| E[Command Palette]
    C -->|查看日志| F[Telemetry Logs]
    D -->|返回队列| C
    E -->|发送或取消| C
    F -->|回到队列| C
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
python3 docs/prototypes/clawperch-sci-fi-v4/verify_sci_fi_v4.py
```

期望输出：

```text
V4 prototype verification passed
```
