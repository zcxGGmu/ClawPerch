# ClawPerch V4 Interaction Design Spec

## 1. 背景

ClawPerch 当前仓库已经有两版产品交互原型素材，其中 `clawperch-sci-fi-v3` 确立了科幻 HUD 的视觉方向、主要屏幕和点击流。下一阶段不是进入桌面应用工程实现，而是继续打磨产品交互原型，让它更清楚地表达“轻量常驻巡检 + 任务队列管理”的核心价值。

本轮 V4 设计使用中文文案，并以 V3 的 Mission Deck、Collapsed Perch、Queue Board、Agent Inspector、Telemetry Logs、Settings 和 Alert Overlay 为基础，不推翻既有视觉资产。

## 2. 设计目标

V4 需要让用户一眼理解 ClawPerch 不是完整后台 dashboard，而是一个桌面常驻工作助手：

- 平时占用极少空间，持续显示 agent fleet 的健康、负载和异常。
- 展开后先服务日常巡检，而不是立刻进入复杂管理界面。
- 当用户需要管理任务时，能一键进入更密集的 Queue Board 工作层。
- 队列工作层保持任务上下文，不让详情、日志或命令面板把用户带离队列。

## 3. 核心方案：双层结构

V4 采用三层可见状态，其中 L1 和 L2 是主要交互层：

### L0 常驻层：Collapsed Perch

Collapsed Perch 是桌面角落的最小常驻状态，只承载必须被持续看见的信息。

必须显示：

- 当前 active agent 数。
- 当前 blocked task 数。
- OpenClaw / Codex connector 健康状态点。
- 异常脉冲：仅用于 blocked、failed、成本异常或 token 异常。

主要动作：

- 点击主体：展开到 Mission Deck。
- 点击异常脉冲：展开到 Mission Deck，并定位到相关队列摘要。
- 拖拽空白区域：移动挂件位置。

不在 L0 展示完整任务列表、长日志或命令按钮。

### L1 巡检层：Mission Deck

Mission Deck 是展开后的默认视图，负责快速回答“现在是否需要我介入？”

必须包含：

- Fleet Summary：active、blocked、idle、failed。
- Connector Health：OpenClaw Gateway 与 Codex Session Scanner。
- Spend / Token Snapshot：本轮 token、估算成本、异常阈值提示。
- Recent Events：最近 3-5 条关键事件摘要。
- Queue Summary：running、blocked、idle 三组数量和最重要任务摘要。

主要动作：

- 点击 Queue Summary：进入 Queue Board 工作层。
- 点击单个 agent 节点：打开 Agent Inspector 抽屉。
- 点击最近事件：打开 Telemetry Logs 抽屉，并带入过滤条件。
- 点击收起按钮：返回 Collapsed Perch。

Mission Deck 不应成为完整工作台。它的任务是判断是否需要进入 Queue Board。

### L2 工作层：Queue Board

Queue Board 是任务队列管理的主工作层，适合处理 running、blocked 和 idle 任务。

默认布局：

- Running lane：显示正在执行的任务、进度、所属 agent、最近事件。
- Blocked lane：显示阻塞原因、等待时长、推荐下一步和风险标签。
- Idle lane：显示空闲 agent、可接任务能力和最近完成记录。

任务卡必须显示：

- 任务名称或简短目标。
- 所属 agent / connector。
- 状态：running、blocked、idle、paused、failed、resolved。
- 运行时长或等待时长。
- 最近关键事件。
- 可用动作：查看、暂停、恢复、分配、打开日志。

主要动作：

- 点击任务卡：在右侧打开 Agent Inspector，不离开 Queue Board。
- 点击 blocked 任务的推荐动作：打开 Command Palette，命令默认以安全模板展示。
- 点击日志动作：打开 Telemetry Logs，过滤到当前任务。
- 点击返回巡检：回到 Mission Deck，并保留最新队列摘要。

## 4. 导航和状态流

### 日常巡检流

1. 用户看到桌面角落的 Collapsed Perch。
2. 用户点击展开 Mission Deck。
3. Mission Deck 展示 fleet 健康、队列摘要、最近事件和成本/token。
4. 如果没有异常，用户收起回到 Collapsed Perch。
5. 如果队列积压或阻塞，用户点击 Queue Summary 进入 Queue Board。

### 队列管理流

1. 用户进入 Queue Board。
2. 用户按 running、blocked、idle 三栏扫描任务。
3. 用户点击任务卡打开 Agent Inspector。
4. 用户在 Inspector 中查看任务详情、运行计数和最近事件。
5. 用户需要日志时打开 Telemetry Logs；需要下达指令时打开 Command Palette。
6. 操作完成后回到 Queue Board，确认任务状态变化。

### 安全命令流

1. 用户在 blocked 任务上选择推荐动作。
2. Command Palette 打开，并显示“将发送给哪个 agent、目标任务、命令模板、风险说明”。
3. 用户可选择安全模板或编辑自定义说明。
4. Send 后返回 Queue Board，任务卡进入 running、waiting 或仍 blocked。
5. 发送失败时在任务卡和 Command Palette 中显示可恢复错误，不吞掉失败。

## 5. 信息层级

V4 的信息密度按层递增：

- L0：只显示数量和异常状态。
- L1：显示摘要、趋势和是否需要介入。
- L2：显示任务级细节和可执行操作。

颜色语义沿用 V3：

- 青色：Codex active / running。
- 绿色：OpenClaw healthy / resolved。
- 琥珀色：blocked / needs decision。
- 红色：failed / destructive / risky。
- 灰色：idle / muted / historical。

V4 需要减少“所有东西都在发光”的视觉噪音。发光优先给 active、blocked 和用户当前聚焦对象。

## 6. 屏幕变更范围

### 需要重点改稿的 V3 屏幕

- `01-collapsed-perch`：增加队列计数和异常脉冲语义。
- `02-mission-deck`：把 Queue Summary 提升为主要入口，而不是普通底部信息。
- `03-agent-inspector`：明确它是 Queue Board 内的右侧抽屉，不是独立页面。
- `04-command-palette`：补充命令接收对象、任务上下文和风险说明。
- `05-telemetry-logs`：支持从任务卡带入过滤条件。
- `06-queue-board`：升级为 V4 工作层核心屏幕。
- `08-alert-overlay`：降低为高优先级异常入口，不再是本轮主线。

### 暂不扩展的内容

- 不新增完整后台 dashboard。
- 不设计用户登录、团队权限或云同步。
- 不进入真实桌面框架实现。
- 不设计完整 OpenClaw/Codex API 协议。

## 7. 可用性要求

- 所有主点击目标至少 44 px。
- 每个层级都必须有明确返回路径：L2 返回 L1，L1 收起到 L0。
- Command Palette 和 Agent Inspector 支持 Esc 关闭。
- 任务操作必须有可见反馈：pending、success、failed。
- blocked 状态不能只靠颜色表达，必须有文字原因。
- 隐私模式默认隐藏 raw prompt、secret、完整 shell command，只展示摘要。
- destructive 动作默认隐藏，需要设置中显式启用并二次确认。

## 8. V4 原型验收标准

V4 原型完成后，应能让评审者不看解释文档也理解：

- ClawPerch 平时是轻量桌面巡检挂件。
- Mission Deck 是判断是否需要介入的巡检层。
- Queue Board 是处理任务队列的工作层。
- Agent Inspector、Telemetry Logs 和 Command Palette 都服务于当前任务上下文。
- 任务状态从 collapsed、expanded、queue、detail、command、back-to-queue 的路径清楚可追踪。

## 9. 自审记录

- 占位符检查：本文不包含未完成标记或待补内容。
- 范围检查：本 spec 只覆盖 V4 交互原型打磨，不包含应用实现。
- 一致性检查：L0/L1/L2 层级与已确认的“双层结构”一致；L0 是常驻入口，L1 是巡检层，L2 是队列工作层。
- 风险检查：最大风险是 Queue Board 信息过密；V4 需要通过分栏、摘要和抽屉保持密度可控。
