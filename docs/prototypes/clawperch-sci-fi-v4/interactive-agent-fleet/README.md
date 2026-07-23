# ClawPerch V4.4 Agent Fleet Interactive Prototype

这是 V4.3 横条列表后的下一阶段：用一个可点击的静态 HTML 原型验证多 Agent 场景下的列表密度、筛选和详情同步。

## 文件

| 文件 | 用途 |
| --- | --- |
| `index.html` | 零依赖可交互原型，可直接用浏览器打开。 |
| `agent_runtime_state.json` | OpenClaw Agent runtime state 的 mock 数据契约。 |
| `verify_interactive_agent_fleet.py` | 本地静态校验脚本。 |

## 交互点

- 6 / 20 / 50 Agents 场景切换，用于验证不同密度。
- 状态筛选：全部、阻塞、运行中、恢复中、空闲、失败、离线。
- 搜索 Agent、任务、队列或最近事件。
- 点击 Agent 横条后，该行展开，并同步右侧 Agent 详情。
- 键盘可用：Agent 行支持 Tab 聚焦、上下方向键移动、Enter/Space 选择。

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
