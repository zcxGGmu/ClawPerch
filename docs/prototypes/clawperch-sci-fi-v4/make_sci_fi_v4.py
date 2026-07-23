from pathlib import Path
import html
import shutil
import subprocess

OUT = Path(__file__).resolve().parent


def styles() -> str:
    return """
    .ui{font-family:Inter,ui-sans-serif,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}
    .mono{font-family:"SF Mono","Fira Code","Cascadia Mono",ui-monospace,monospace}
    .brand{font-size:21px;font-weight:800;fill:#eaf7ff;letter-spacing:.1px}
    .title{font-size:18px;font-weight:780;fill:#eaf7ff}
    .h2{font-size:14px;font-weight:760;fill:#dcefff}
    .label{font-size:10px;font-weight:760;fill:#7ea0b8;letter-spacing:.55px}
    .small{font-size:11px;font-weight:620;fill:#9ab2c3}
    .tiny{font-size:9px;font-weight:620;fill:#8199aa}
    .value{font-size:13px;font-weight:780;fill:#eaf7ff}
    .micro{font-size:8px;font-weight:760;fill:#7ea0b8;letter-spacing:.6px}
    .cyan{fill:#18d8ff}.green{fill:#24f3a0}.amber{fill:#ffb84d}.red{fill:#ff5f73}.violet{fill:#9b7bff}.muted{fill:#718696}
    .btnText{font-size:11px;font-weight:780;fill:#061016}.btnDark{font-size:11px;font-weight:780;fill:#dff6ff}
    """


def svg(w: int, h: int, body: str) -> str:
    return f"""<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg">
<defs>
  <radialGradient id="screenGlow" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate({w*.70:.0f} {h*.22:.0f}) rotate(130) scale({w*.88:.0f} {h*.74:.0f})">
    <stop stop-color="#173b57"/><stop offset=".45" stop-color="#08131d"/><stop offset="1" stop-color="#03070d"/>
  </radialGradient>
  <linearGradient id="glass" x1="0" y1="0" x2="560" y2="620" gradientUnits="userSpaceOnUse"><stop stop-color="#132536" stop-opacity=".94"/><stop offset="1" stop-color="#07111d" stop-opacity=".96"/></linearGradient>
  <linearGradient id="rim" x1="0" y1="0" x2="560" y2="620" gradientUnits="userSpaceOnUse"><stop stop-color="#18d8ff" stop-opacity=".76"/><stop offset=".50" stop-color="#9b7bff" stop-opacity=".22"/><stop offset="1" stop-color="#24f3a0" stop-opacity=".58"/></linearGradient>
  <filter id="panelShadow" x="-18%" y="-18%" width="136%" height="145%" color-interpolation-filters="sRGB"><feDropShadow dx="0" dy="20" stdDeviation="24" flood-color="#00060b" flood-opacity=".62"/><feDropShadow dx="0" dy="0" stdDeviation="10" flood-color="#18d8ff" flood-opacity=".14"/></filter>
  <filter id="neon" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="3" result="blur"/><feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  <pattern id="grid" width="28" height="28" patternUnits="userSpaceOnUse"><path d="M28 0H0V28" stroke="#2b5368" stroke-opacity=".34" stroke-width="1"/></pattern>
  <marker id="arrow" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto"><path d="M0 0L0 6L9 3Z" fill="#18d8ff"/></marker>
  <style>{styles()}</style>
</defs>
{body}
</svg>"""


def bg(w: int, h: int) -> str:
    stars = []
    for i in range(72):
        x = (i * 97) % w
        y = 38 + ((i * 53) % max(1, h - 92))
        r = 0.55 + (i % 3) * 0.22
        opacity = 0.15 + (i % 5) * 0.05
        stars.append(
            f'<circle cx="{x}" cy="{y}" r="{r:.2f}" fill="#b7eaff" opacity="{opacity:.2f}"/>'
        )
    return f"""
<rect width="{w}" height="{h}" fill="url(#screenGlow)"/>
<rect width="{w}" height="{h}" fill="url(#grid)" opacity=".30"/>
<g opacity=".75">{''.join(stars)}</g>
<g class="ui"><rect width="{w}" height="30" fill="#071018" fill-opacity=".82"/><circle cx="18" cy="15" r="5" fill="#ff5f57"/><circle cx="35" cy="15" r="5" fill="#ffbd2e"/><circle cx="52" cy="15" r="5" fill="#28c840"/><text x="84" y="19" class="tiny">桌面空间 07</text><text x="{w-126}" y="19" class="tiny">23:18 / 本地</text></g>"""


def panel(x=358, y=56, w=540, h=604, title="ClawPerch", mode="V4 巡检") -> str:
    return f"""
<g class="ui" filter="url(#panelShadow)" transform="translate({x} {y})">
  <rect width="{w}" height="{h}" rx="22" fill="url(#rim)" opacity=".92"/><rect x="1.2" y="1.2" width="{w-2.4}" height="{h-2.4}" rx="21" fill="url(#glass)"/>
  <circle cx="28" cy="32" r="4.8" fill="#ff5f57"/><circle cx="46" cy="32" r="4.8" fill="#ffbd2e"/><circle cx="64" cy="32" r="4.8" fill="#28c840"/>
  <text x="88" y="39" class="brand">{html.escape(title)}</text><text x="{w-162}" y="35" class="micro">{html.escape(mode)}</text>
  <rect x="{w-92}" y="20" width="70" height="24" rx="12" fill="#0b201c" stroke="#24f3a0" stroke-opacity=".75"/><circle cx="{w-75}" cy="32" r="5" class="green" filter="url(#neon)"/><text x="{w-64}" y="36" class="micro">同步</text>"""


def end() -> str:
    return "</g>"


def pill(x: int, y: int, w: int, text: str, color="#18d8ff") -> str:
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="28" rx="14" fill="#0d2533" '
        f'stroke="{color}" stroke-opacity=".55"/><text x="{x+14}" y="{y+19}" '
        f'class="tiny">{html.escape(text)}</text>'
    )


def metric_strip() -> str:
    return """
<g transform="translate(24 66)"><rect width="492" height="66" rx="16" fill="#0b1b29" stroke="#28465a"/>
  <text x="24" y="28" class="label">集群摘要</text><text x="24" y="49" class="value">运行 3 / 阻塞 1 / 空闲 2</text>
  <line x1="267" y1="15" x2="267" y2="51" stroke="#28465a"/><text x="292" y="28" class="label">令牌</text><text x="292" y="49" class="value mono">184K</text>
  <text x="386" y="28" class="label">成本</text><text x="386" y="49" class="value mono">$3.82</text>
</g>"""


def agent_node(x: int, y: int, name: str, color: str, sub: str) -> str:
    return f"""<g transform="translate({x} {y})"><circle cx="0" cy="0" r="22" fill="#07131d" stroke="{color}" stroke-width="2"/>
<path d="M-9 3C-4 13 4 13 9 3M-12 -5C-6 -13 6 -13 12 -5" stroke="{color}" stroke-width="2" stroke-linecap="round"/>
<circle cx="-7" cy="-2" r="2.4" fill="{color}"/><circle cx="7" cy="-2" r="2.4" fill="{color}"/>
<rect x="-48" y="30" width="96" height="42" rx="10" fill="#07131d" stroke="{color}" stroke-opacity=".55"/>
<text x="-36" y="48" class="micro" fill="{color}">{html.escape(name)}</text><text x="-36" y="63" class="tiny">{html.escape(sub)}</text></g>"""


def hologrid() -> str:
    return f"""<g transform="translate(24 158)"><text x="0" y="0" class="h2">Agent 巡检台</text><text x="324" y="0" class="tiny">12 秒刷新</text>
<rect x="384" y="-17" width="98" height="26" rx="10" fill="#0d2533" stroke="#18d8ff"/><text x="404" y="0" class="tiny">Agent Fleet</text>
<rect x="0" y="18" width="492" height="250" rx="18" fill="#06131e" stroke="#244f65"/>
<path d="M55 191L246 83L440 192L248 232L55 191Z" fill="#0a2433" stroke="#1e6f85"/>
<path d="M56 91L244 34L438 93L247 145L56 91Z" fill="#0b2f42" stroke="#2489a2"/>
<path d="M56 91V191L248 232V145L56 91Z" fill="#0a1f2e"/><path d="M438 93V192L248 232V145L438 93Z" fill="#0d2937"/>
{agent_node(132, 78, 'CODEX-1', '#18d8ff', '运行测试')}{agent_node(352, 78, 'OPENCLAW', '#24f3a0', '网关健康')}
{agent_node(178, 152, 'SCOUT', '#ffb84d', '阻塞 18 分钟')}{agent_node(350, 162, 'REVIEWER', '#718696', '空闲')}</g>"""


def queue_summary() -> str:
    return """
<g transform="translate(24 430)"><rect width="492" height="118" rx="18" fill="#101823" stroke="#ffb84d" stroke-opacity=".58"/>
<text x="22" y="30" class="h2">队列摘要</text><text x="22" y="52" class="small">运行 3 · 阻塞 1 · 空闲 2 · 最近事件 5</text>
<rect x="22" y="70" width="136" height="32" rx="10" fill="#0d2533" stroke="#18d8ff"/><text x="42" y="91" class="btnDark">进入队列</text>
<rect x="178" y="70" width="126" height="32" rx="10" fill="#0b201c" stroke="#24f3a0"/><text x="198" y="91" class="tiny">连接健康</text>
<rect x="324" y="70" width="142" height="32" rx="10" fill="#2a1d0d" stroke="#ffb84d"/><text x="344" y="91" class="tiny">1 阻塞需处理</text></g>"""


def collapsed() -> str:
    body = bg(960, 430) + """
<g class="ui" filter="url(#panelShadow)" transform="translate(410 272)">
<rect width="456" height="78" rx="28" fill="#081724" stroke="#18d8ff" stroke-opacity=".58"/>
<text x="28" y="30" class="micro">L0 常驻层 · 巡检</text>
<circle cx="36" cy="50" r="8" class="cyan" filter="url(#neon)"/><circle cx="62" cy="50" r="8" class="green" filter="url(#neon)"/><circle cx="88" cy="50" r="8" class="amber" filter="url(#neon)"/>
<text x="114" y="54" class="value">3 工作中 / 1 阻塞</text>
<rect x="288" y="22" width="74" height="34" rx="14" fill="#0d2533" stroke="#18d8ff"/><text x="306" y="44" class="tiny">队列 7</text>
<rect x="374" y="22" width="62" height="34" rx="14" fill="#0b201c" stroke="#24f3a0"/><text x="386" y="44" class="tiny">成本正常</text></g>"""
    return svg(960, 430, body)


def expanded() -> str:
    body = (
        bg(960, 720)
        + panel(376, 58, title="巡检面板", mode="L1 巡检层")
        + metric_strip()
        + hologrid()
        + """<g transform="translate(24 386)"><text x="0" y="0" class="h2">最近事件</text>
<text x="0" y="22" class="small">健康 · Codex 测试运行中 · OpenClaw 网关已同步 · Scout 阻塞 18 分钟</text></g>"""
        + queue_summary()
        + end()
    )
    return svg(960, 720, body)


def agent_detail() -> str:
    body = (
        bg(960, 720)
        + panel(320, 58, w=596, title="任务队列", mode="L2 工作层")
        + """<g transform="translate(24 72)"><text x="0" y="0" class="h2">任务队列 / 已选阻塞卡</text>
<rect x="0" y="22" width="250" height="420" rx="18" fill="#06131e" stroke="#244f65"/>
<text x="22" y="54" class="value">阻塞 · scout-analysis</text><text x="22" y="82" class="small">等待时长 18 分钟 · 推荐下一步</text></g>
<g transform="translate(292 70)"><rect width="280" height="470" rx="18" fill="#0b1722" stroke="#18d8ff" stroke-opacity=".55"/>
<text x="24" y="38" class="title">任务详情</text><text x="228" y="38" class="tiny">Esc</text><text x="24" y="66" class="small">从任务队列打开的右侧抽屉</text>
<rect x="24" y="92" width="232" height="76" rx="14" fill="#0d2533" stroke="#29465b"/>
<text x="42" y="122" class="label">运行计数</text><text x="42" y="146" class="value mono">18 分钟 · 4 次工具调用 · 1 个阻塞</text>
<text x="24" y="202" class="h2">最近事件</text><text x="24" y="228" class="small">工具调用完成 · 补丁候选已评分</text><text x="24" y="250" class="small">任务阻塞 · 等待分配处理</text>
<rect x="24" y="302" width="68" height="38" rx="12" fill="#18d8ff"/><text x="44" y="326" class="btnText">恢复</text>
<rect x="104" y="302" width="68" height="38" rx="12" fill="#0d2533" stroke="#18d8ff"/><text x="126" y="326" class="btnDark">日志</text>
<rect x="184" y="302" width="68" height="38" rx="12" fill="#24121a" stroke="#ff5f73"/><text x="204" y="326" class="btnDark">暂停</text>
<rect x="24" y="382" width="232" height="40" rx="12" fill="#102433" stroke="#24f3a0"/><text x="92" y="407" class="btnDark">返回队列</text></g>"""
        + end()
    )
    return svg(960, 720, body)


def command_palette() -> str:
    body = (
        bg(960, 720)
        + panel(376, 58, title="任务队列", mode="命令")
        + queue_summary()
        + end()
        + '<rect x="376" y="58" width="540" height="604" rx="22" fill="#01070d" fill-opacity=".70"/>'
        + """<g class="ui" filter="url(#panelShadow)" transform="translate(420 188)">
<rect width="452" height="348" rx="22" fill="#081724" stroke="#18d8ff" stroke-opacity=".70"/>
<text x="28" y="42" class="title">命令面板</text><text x="340" y="42" class="tiny">Esc 关闭</text>
<rect x="28" y="72" width="396" height="56" rx="14" fill="#0d2533" stroke="#29465b"/>
<text x="48" y="96" class="label">发送给</text><text x="128" y="96" class="value">SCOUT · 阻塞任务</text>
<text x="48" y="116" class="label">目标任务</text><text x="128" y="116" class="small">claim-selection / 队列项 #B17</text>
<text x="28" y="158" class="h2">安全模板</text><rect x="28" y="174" width="396" height="54" rx="14" fill="#0b201c" stroke="#24f3a0"/>
<text x="48" y="206" class="small">恢复任务并要求说明下一步风险</text>
<text x="28" y="258" class="h2">风险说明</text><text x="28" y="282" class="small">不会发送原始 shell 命令；危险操作默认隐藏。</text>
<rect x="28" y="306" width="94" height="40" rx="12" fill="#0d2533" stroke="#18d8ff"/><text x="55" y="331" class="btnDark">取消</text>
<rect x="330" y="306" width="94" height="40" rx="12" fill="#18d8ff"/><text x="357" y="331" class="btnText">发送</text></g>"""
    )
    return svg(960, 720, body)


def logs() -> str:
    body = (
        bg(960, 720)
        + panel(320, 58, w=596, title="任务日志", mode="任务过滤")
        + """<g transform="translate(24 72)"><rect width="548" height="480" rx="18" fill="#06131e" stroke="#244f65"/>
<text x="24" y="38" class="title">任务过滤 · scout-analysis</text>
<text x="24" y="66" class="small">最近事件 / 工具调用 / 告警 · 隐私摘要模式</text>
<g class="mono"><text x="24" y="112" class="small">23:15:04 工具调用完成 · 已收集候选问题</text>
<text x="24" y="144" class="small">23:16:20 最近事件：阻塞 · 等待任务分配</text>
<text x="24" y="176" class="small">23:17:42 告警 · 分支冲突风险较低</text>
<text x="24" y="208" class="small">23:18:03 事件 · 推荐下一步已就绪</text></g>
<rect x="24" y="404" width="118" height="40" rx="12" fill="#0d2533" stroke="#18d8ff"/><text x="52" y="429" class="btnDark">复制摘要</text>
<rect x="160" y="404" width="118" height="40" rx="12" fill="#102433" stroke="#24f3a0"/><text x="188" y="429" class="btnDark">回到队列</text></g>"""
        + end()
    )
    return svg(960, 720, body)


def queue() -> str:
    body = (
        bg(960, 720)
        + panel(286, 58, w=630, title="任务队列", mode="L2 工作层")
        + """<g transform="translate(24 70)"><text x="0" y="0" class="h2">任务队列</text><text x="438" y="0" class="tiny">返回巡检</text>
<rect x="0" y="20" width="582" height="426" rx="18" fill="#06131e" stroke="#244f65"/>
<g transform="translate(18 42)"><rect width="168" height="350" rx="16" fill="#071724" stroke="#18d8ff" stroke-opacity=".45"/>
<text x="18" y="30" class="h2">运行中</text><text x="18" y="58" class="small">3 个进行中任务</text>
<rect x="18" y="82" width="132" height="78" rx="12" fill="#0d2533" stroke="#18d8ff"/><text x="32" y="110" class="small">codex-tests</text><text x="32" y="134" class="tiny">64% · 最新事件</text></g>
<g transform="translate(207 42)"><rect width="168" height="350" rx="16" fill="#110f12" stroke="#ffb84d" stroke-opacity=".60"/>
<text x="18" y="30" class="h2">阻塞</text><text x="18" y="58" class="small">1 个需处理</text>
<rect x="18" y="82" width="132" height="112" rx="12" fill="#2a1d0d" stroke="#ffb84d"/><text x="32" y="110" class="small">scout-analysis</text><text x="32" y="134" class="tiny">等待时长 18 分钟</text><text x="32" y="158" class="tiny">推荐下一步</text></g>
<g transform="translate(396 42)"><rect width="168" height="350" rx="16" fill="#071724" stroke="#718696" stroke-opacity=".45"/>
<text x="18" y="30" class="h2">空闲</text><text x="18" y="58" class="small">2 个 agent 可用</text>
<rect x="18" y="82" width="132" height="78" rx="12" fill="#111b24" stroke="#718696"/><text x="32" y="110" class="small">reviewer</text><text x="32" y="134" class="tiny">可审查补丁</text></g>
<rect x="24" y="526" width="156" height="40" rx="12" fill="#102433" stroke="#24f3a0"/><text x="64" y="551" class="btnDark">返回巡检</text></g>"""
        + end()
    )
    return svg(960, 720, body)


def command_result() -> str:
    body = (
        bg(960, 720)
        + panel(286, 58, w=630, title="任务队列", mode="命令已发送")
        + """<g transform="translate(24 68)">
<rect width="582" height="70" rx="16" fill="#0b201c" stroke="#24f3a0" stroke-opacity=".72"/>
<circle cx="30" cy="35" r="10" class="green" filter="url(#neon)"/>
<text x="52" y="30" class="h2">指令已发送 · SCOUT 正在恢复</text>
<text x="52" y="52" class="small">安全模板已进入队列，任务状态从阻塞切换为恢复中。</text>
</g>
<g transform="translate(24 166)"><text x="0" y="0" class="h2">任务队列</text><text x="438" y="0" class="tiny">返回巡检</text>
<rect x="0" y="20" width="582" height="306" rx="18" fill="#06131e" stroke="#244f65"/>
<g transform="translate(18 42)"><rect width="168" height="236" rx="16" fill="#071724" stroke="#18d8ff" stroke-opacity=".45"/>
<text x="18" y="30" class="h2">运行中</text><text x="18" y="58" class="small">4 个进行中任务</text>
<rect x="18" y="82" width="132" height="92" rx="12" fill="#0d2533" stroke="#24f3a0"/>
<text x="32" y="108" class="small">scout-analysis</text><text x="32" y="132" class="tiny">恢复中 · 12%</text><text x="32" y="154" class="tiny">等待 agent 回执</text></g>
<g transform="translate(207 42)"><rect width="168" height="236" rx="16" fill="#11130f" stroke="#24f3a0" stroke-opacity=".45"/>
<text x="18" y="30" class="h2">阻塞</text><text x="18" y="58" class="small">0 个需处理</text>
<rect x="18" y="90" width="132" height="54" rx="12" fill="#0b201c" stroke="#24f3a0" stroke-opacity=".45"/>
<text x="34" y="122" class="tiny">阻塞已转入恢复中</text></g>
<g transform="translate(396 42)"><rect width="168" height="236" rx="16" fill="#071724" stroke="#718696" stroke-opacity=".45"/>
<text x="18" y="30" class="h2">空闲</text><text x="18" y="58" class="small">2 个 agent 可用</text>
<rect x="18" y="82" width="132" height="78" rx="12" fill="#111b24" stroke="#718696"/>
<text x="32" y="110" class="small">reviewer</text><text x="32" y="134" class="tiny">可审查补丁</text></g></g>
<g transform="translate(24 512)"><text x="0" y="0" class="h2">最近事件</text>
<text x="0" y="26" class="small">23:18:12 命令已发送 · 使用安全模板恢复任务</text>
<text x="0" y="50" class="small">23:18:19 工具调用启动 · 等待 agent 回执</text></g>
<rect x="24" y="604" width="118" height="40" rx="12" fill="#0d2533" stroke="#18d8ff"/><text x="52" y="629" class="btnDark">查看日志</text>
<rect x="158" y="604" width="118" height="40" rx="12" fill="#24121a" stroke="#ff5f73"/><text x="186" y="629" class="btnDark">撤回指令</text>
<rect x="450" y="604" width="156" height="40" rx="12" fill="#102433" stroke="#24f3a0"/><text x="490" y="629" class="btnDark">返回巡检</text>"""
        + end()
    )
    return svg(960, 720, body)


def agent_status_row(
    x: int,
    y: int,
    width: int,
    name: str,
    status: str,
    task: str,
    heartbeat: str,
    cost: str,
    event: str,
    color: str,
    selected: bool = False,
) -> str:
    height = 86 if selected else 52
    fill = "#122030" if selected else "#071724"
    stroke_width = 1.8 if selected else 1
    details = ""
    if selected:
        details = f"""
<rect x="42" y="54" width="{width - 64}" height="20" rx="10" fill="#2a1d0d" stroke="{color}" stroke-opacity=".48"/>
<text x="54" y="68" class="tiny">已展开：阻塞 18 分钟 · 需决策 · 可查看任务 / 日志 / 恢复</text>"""
    return f"""<g transform="translate({x} {y})">
<rect width="{width}" height="{height}" rx="14" fill="{fill}" stroke="{color}" stroke-opacity=".66" stroke-width="{stroke_width}"/>
<circle cx="20" cy="26" r="7" fill="{color}" filter="url(#neon)"/>
<text x="38" y="25" class="h2">{html.escape(name)}</text>
<text x="38" y="43" class="tiny">{html.escape(event)}</text>
<text x="146" y="25" class="small">{html.escape(status)}</text>
<text x="146" y="43" class="tiny">{html.escape(task)}</text>
<text x="246" y="25" class="small">{html.escape(heartbeat)}</text>
<text x="246" y="43" class="tiny mono">{html.escape(cost)}</text>
<text x="{width - 22}" y="34" class="h2">{'收起' if selected else '展开'}</text>
{details}
</g>"""


def agent_fleet() -> str:
    body = (
        bg(960, 720)
        + panel(230, 58, w=686, title="Agent Fleet", mode="OpenClaw Agent 状态")
        + """<g transform="translate(24 66)">
<rect width="638" height="64" rx="16" fill="#0b1b29" stroke="#28465a"/>
<text x="24" y="26" class="label">Agent 总览</text><text x="24" y="48" class="value">运行中 3 · 阻塞 1 · 恢复中 1 · 空闲 2</text>
<line x1="352" y1="13" x2="352" y2="51" stroke="#28465a"/>
<text x="378" y="26" class="label">Token / 成本</text><text x="378" y="48" class="value mono">184K · $3.82</text>
</g>
<g transform="translate(24 154)">
<text x="0" y="0" class="h2">OpenClaw Agent 横条列表</text><text x="238" y="0" class="tiny">阻塞优先 · 点击横条展开详情</text>
<rect x="0" y="24" width="394" height="430" rx="18" fill="#06131e" stroke="#244f65"/>
<text x="18" y="48" class="label">Agent</text><text x="146" y="48" class="label">状态 / 任务</text><text x="246" y="48" class="label">心跳 / 成本</text>
"""
        + agent_status_row(14, 64, 366, "SCOUT", "阻塞", "scout-analysis", "11 秒前", "41K · $0.86", "原因：缺少确认", "#ffb84d", selected=True)
        + agent_status_row(14, 160, 366, "CODEX-1", "运行中", "codex-tests", "6 秒前", "52K · $1.02", "最近：pytest running", "#18d8ff")
        + agent_status_row(14, 222, 366, "PLANNER", "恢复中", "plan-refine", "5 秒前", "33K · $0.64", "进度：12%", "#24f3a0")
        + agent_status_row(14, 284, 366, "BENCH", "运行中", "benchmark", "8 秒前", "26K · $0.48", "最近：eval running", "#18d8ff")
        + agent_status_row(14, 346, 366, "REVIEWER", "空闲", "等待分配", "9 秒前", "18K · $0.32", "能力：patch review", "#718696")
        + agent_status_row(14, 400, 366, "DOCS", "空闲", "docs-scan", "24 秒前", "14K · $0.20", "等待调度", "#718696")
        + """</g>
<g transform="translate(438 154)">
<rect width="224" height="454" rx="18" fill="#0b1722" stroke="#18d8ff" stroke-opacity=".55"/>
<text x="22" y="34" class="title">Agent 详情</text><text x="170" y="34" class="tiny">Esc</text>
<text x="22" y="66" class="h2">SCOUT · 阻塞</text>
<rect x="22" y="88" width="180" height="72" rx="14" fill="#2a1d0d" stroke="#ffb84d" stroke-opacity=".72"/>
<text x="40" y="118" class="label">当前任务</text><text x="106" y="118" class="small">scout-analysis</text>
<text x="40" y="142" class="label">等待</text><text x="106" y="142" class="small">18 分钟 · 需决策</text>
<text x="22" y="198" class="h2">运行指标</text>
<text x="22" y="224" class="small">最后心跳：11 秒前</text>
<text x="22" y="248" class="small">工具调用：4 次 · 最近 1 次成功</text>
<text x="22" y="272" class="small">Token / 成本：41K · $0.86</text>
<text x="22" y="318" class="h2">最近事件</text>
<text x="22" y="344" class="small">blocked · 等待任务分配确认</text>
<text x="22" y="368" class="small">tool_call.done · 候选补丁已评分</text>
<rect x="22" y="402" width="56" height="36" rx="12" fill="#18d8ff"/><text x="34" y="425" class="btnText">任务</text>
<rect x="86" y="402" width="56" height="36" rx="12" fill="#0d2533" stroke="#18d8ff"/><text x="98" y="425" class="btnDark">日志</text>
<rect x="150" y="402" width="52" height="36" rx="12" fill="#2a1d0d" stroke="#ffb84d"/><text x="158" y="425" class="btnDark">恢复</text>
</g>
<rect x="24" y="628" width="132" height="40" rx="12" fill="#102433" stroke="#24f3a0"/><text x="56" y="653" class="btnDark">返回巡检</text>
<rect x="174" y="628" width="132" height="40" rx="12" fill="#0d2533" stroke="#18d8ff"/><text x="206" y="653" class="btnDark">进入队列</text>"""
        + end()
    )
    return svg(960, 720, body)


def settings() -> str:
    toggles = "".join(
        [
            pill(24, 162, 420, "自动收起 · 开启", "#18d8ff"),
            pill(24, 204, 420, "仅异常弹出 · 开启", "#24f3a0"),
            pill(24, 246, 420, "隐私摘要 · 开启", "#24f3a0"),
            pill(24, 288, 420, "危险操作 · 关闭", "#ff5f73"),
        ]
    )
    body = (
        bg(960, 720)
        + panel(376, 58, title="设置", mode="连接器")
        + f"""<g transform="translate(28 78)"><text x="0" y="0" class="h2">连接与桌面行为</text>
<rect x="0" y="22" width="484" height="88" rx="16" fill="#0b1b29" stroke="#28465a"/>
<text x="24" y="56" class="value">OpenClaw 网关</text><text x="24" y="82" class="small">健康 · 本地 websocket</text>
<rect x="0" y="132" width="484" height="236" rx="16" fill="#0b1b29" stroke="#28465a"/>{toggles}
<rect x="0" y="404" width="132" height="42" rx="12" fill="#18d8ff"/><text x="40" y="431" class="btnText">保存</text>
<rect x="154" y="404" width="132" height="42" rx="12" fill="#0d2533" stroke="#18d8ff"/><text x="194" y="431" class="btnDark">测试连接</text></g>"""
        + end()
    )
    return svg(960, 720, body)


def alert_overlay() -> str:
    body = (
        bg(960, 720)
        + panel(376, 58, title="巡检面板", mode="告警")
        + metric_strip()
        + queue_summary()
        + end()
        + '<rect x="376" y="58" width="540" height="604" rx="22" fill="#01070d" fill-opacity=".72"/>'
        + """<g class="ui" filter="url(#panelShadow)" transform="translate(416 218)">
<rect width="460" height="260" rx="22" fill="#120d08" stroke="#ffb84d" stroke-opacity=".82"/>
<circle cx="42" cy="44" r="12" class="amber" filter="url(#neon)"/><text x="68" y="42" class="title">高优先级异常</text>
<text x="68" y="66" class="small">任务队列中有 1 个阻塞任务等待处理。</text>
<rect x="28" y="98" width="404" height="50" rx="13" fill="#241909" stroke="#ffb84d" stroke-opacity=".54"/>
<text x="50" y="128" class="h2">查看原因后回到队列继续处理</text>
<rect x="28" y="170" width="126" height="44" rx="13" fill="#18d8ff"/><text x="66" y="198" class="btnText">查看原因</text>
<rect x="170" y="170" width="126" height="44" rx="13" fill="#0d2533" stroke="#18d8ff"/><text x="207" y="198" class="btnDark">回到队列</text>
<rect x="312" y="170" width="120" height="44" rx="13" fill="#24121a" stroke="#ff5f73"/><text x="346" y="198" class="btnDark">稍后处理</text></g>"""
    )
    return svg(960, 720, body)


def flow_card(x: int, y: int, title: str, lines: list[str], color="#18d8ff") -> str:
    body = (
        f'<g class="ui" transform="translate({x} {y})"><rect width="270" height="220" '
        f'rx="22" fill="#081724" stroke="{color}" stroke-opacity=".50" filter="url(#panelShadow)"/>'
        f'<text x="24" y="42" class="h2">{html.escape(title)}</text>'
    )
    for idx, line in enumerate(lines):
        body += f'<text x="24" y="{82 + idx * 28}" class="value">{html.escape(line)}</text>'
    return body + "</g>"


def flow_map() -> str:
    body = """<rect width="1520" height="940" fill="#03070d"/><rect width="1520" height="940" fill="url(#grid)" opacity=".22"/>
<g class="ui"><text x="54" y="62" class="brand">ClawPerch V4 L0/L1/L2 点击流</text>
<text x="54" y="92" class="small">常驻巡检 → 巡检面板 → 任务队列，让巡检轻量、处理聚焦。</text></g>"""
    cards = [
        (70, 150, "L0 常驻层", ["常驻巡检胶囊", "巡检状态", "异常脉冲"], "#18d8ff"),
        (400, 150, "L1 巡检层", ["巡检面板", "队列摘要", "进入队列"], "#24f3a0"),
        (730, 150, "L2 工作层", ["任务队列", "运行 / 阻塞 / 空闲", "返回巡检"], "#ffb84d"),
        (1060, 150, "任务详情", ["右侧任务抽屉", "任务详情", "返回队列"], "#18d8ff"),
        (70, 530, "Agent Fleet", ["Agent 横条列表", "点击展开详情", "心跳 / Token / 成本"], "#18d8ff"),
        (400, 530, "命令结果", ["命令已发送", "恢复中", "返回队列"], "#24f3a0"),
        (730, 530, "安全命令", ["命令面板", "安全模板", "发送给 agent"], "#9b7bff"),
        (1060, 530, "日志抽屉", ["任务日志", "任务过滤", "回到队列"], "#718696"),
    ]
    for card in cards:
        body += flow_card(*card)
    arrows = [
        (340, 260, 400, 260, "常驻巡检 -> 巡检面板"),
        (670, 260, 730, 260, "巡检面板 -> 任务队列"),
        (535, 370, 205, 530, "巡检面板 -> Agent Fleet"),
        (340, 620, 730, 380, "Agent Fleet -> 任务队列"),
        (1000, 260, 1060, 260, "任务队列 -> 任务详情"),
        (865, 370, 865, 530, "任务队列 -> 命令面板"),
        (730, 620, 670, 620, "命令面板 -> 命令结果"),
        (535, 530, 730, 380, "命令结果 -> 任务队列"),
        (1000, 620, 1060, 620, "任务队列 -> 任务日志"),
        (730, 380, 535, 380, "任务队列 -> 巡检面板"),
    ]
    for x1, y1, x2, y2, label in arrows:
        body += (
            f'<g class="ui"><path d="M{x1} {y1}C{(x1+x2)/2} {y1} {(x1+x2)/2} {y2} {x2} {y2}" '
            f'stroke="#18d8ff" stroke-width="3" fill="none" marker-end="url(#arrow)"/>'
            f'<text x="{(x1+x2)/2-74}" y="{(y1+y2)/2-10}" class="tiny">{html.escape(label)}</text></g>'
        )
    return svg(1520, 940, body)


def export_png(svg_path: Path) -> None:
    png_path = svg_path.with_suffix(".png")
    converter = shutil.which("rsvg-convert")
    if converter:
        subprocess.run([converter, str(svg_path), "-o", str(png_path)], check=True)
        return
    import cairosvg

    cairosvg.svg2png(url=str(svg_path), write_to=str(png_path))


def storyboard() -> None:
    screens = [
        ("00-click-flow-map.svg", flow_map()),
        ("01-collapsed-perch.svg", collapsed()),
        ("02-mission-deck.svg", expanded()),
        ("10-agent-fleet.svg", agent_fleet()),
        ("03-agent-inspector.svg", agent_detail()),
        ("04-command-palette.svg", command_palette()),
        ("05-telemetry-logs.svg", logs()),
        ("06-queue-board.svg", queue()),
        ("07-settings.svg", settings()),
        ("08-alert-overlay.svg", alert_overlay()),
        ("09-command-result.svg", command_result()),
    ]
    for name, content in screens:
        svg_path = OUT / name
        svg_path.write_text(content, encoding="utf-8")
        export_png(svg_path)

    combined = (
        '<svg width="1740" height="3060" viewBox="0 0 1740 3060" xmlns="http://www.w3.org/2000/svg">'
        '<defs><filter id="panelShadow"><feDropShadow dx="0" dy="12" stdDeviation="16" flood-color="#00060b" flood-opacity=".5"/></filter></defs>'
        '<rect width="1740" height="3060" fill="#03070d"/><style>' + styles() + "</style>"
    )
    positions = [(50, 70), (900, 70), (50, 610), (900, 610), (50, 1150), (900, 1150), (50, 1690), (900, 1690), (50, 2230), (900, 2230)]
    labels = ["常驻巡检", "巡检面板", "Agent Fleet", "任务详情", "命令面板", "任务日志", "任务队列", "设置", "异常提醒", "命令结果"]
    for idx, (_name, content) in enumerate(screens[1:]):
        x, y = positions[idx]
        inner = content.split("</defs>", 1)[1].rsplit("</svg>", 1)[0]
        combined += f'<g transform="translate({x} {y})"><text x="0" y="-20" class="h2">{labels[idx]}</text><g transform="scale(.72)">{inner}</g></g>'
    combined += "</svg>"
    storyboard_path = OUT / "storyboard.svg"
    storyboard_path.write_text(combined, encoding="utf-8")
    export_png(storyboard_path)


if __name__ == "__main__":
    storyboard()
