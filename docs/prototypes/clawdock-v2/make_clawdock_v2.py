from pathlib import Path

OUT = Path(__file__).resolve().parent


def css():
    return """
    .ui{font-family:Inter,ui-sans-serif,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}
    .mono{font-family:"SF Mono","Cascadia Mono",ui-monospace,monospace}
    .title{font-size:18px;font-weight:760;fill:#1d2832}
    .h2{font-size:14px;font-weight:740;fill:#25323c}
    .label{font-size:11px;font-weight:650;fill:#5d6a73}
    .small{font-size:10px;font-weight:620;fill:#6b7780}
    .tiny{font-size:9px;font-weight:620;fill:#68747d}
    .value{font-size:12px;font-weight:760;fill:#202932}
    .micro{font-size:8px;font-weight:700;fill:#66737d;letter-spacing:.2px}
    .ok{fill:#12845d}.work{fill:#2f6feb}.warn{fill:#bd7400}.bad{fill:#bd3d31}.idle{fill:#7f8a93}
    .btnText{font-size:11px;font-weight:760;fill:#f8faf8}
    .darkText{font-size:11px;font-weight:760;fill:#25313a}
    """


def svg_doc(w, h, body):
    return f"""<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="{w}" y2="{h}" gradientUnits="userSpaceOnUse">
    <stop stop-color="#eef2ec"/><stop offset=".55" stop-color="#e5ebe5"/><stop offset="1" stop-color="#dce8ec"/>
  </linearGradient>
  <linearGradient id="panel" x1="0" y1="0" x2="520" y2="620" gradientUnits="userSpaceOnUse">
    <stop stop-color="#fcfcfa" stop-opacity=".94"/><stop offset="1" stop-color="#eef4f2" stop-opacity=".86"/>
  </linearGradient>
  <filter id="shadow" x="-15%" y="-15%" width="130%" height="140%" color-interpolation-filters="sRGB">
    <feDropShadow dx="0" dy="18" stdDeviation="24" flood-color="#2b3b43" flood-opacity=".22"/>
  </filter>
  <filter id="soft"><feDropShadow dx="0" dy="8" stdDeviation="10" flood-color="#2b3b43" flood-opacity=".16"/></filter>
  <style>{css()}</style>
</defs>
{body}
</svg>
"""


def desktop_bg(w=920, h=680):
    return f"""
<rect width="{w}" height="{h}" fill="url(#bg)"/>
<g opacity=".35">
  <circle cx="132" cy="120" r="72" fill="#c9e5d4"/>
  <circle cx="{w-120}" cy="170" r="92" fill="#bfd7e3"/>
  <circle cx="230" cy="{h-150}" r="118" fill="#d8cfb8"/>
  <path d="M0 {h-122}C130 {h-154} 240 {h-92} 382 {h-138}C520 {h-184} 612 {h-104} {w} {h-150}V{h}H0V{h-122}Z" fill="#cbd9d2"/>
</g>
<g class="ui">
  <rect width="{w}" height="30" fill="#fafaf8" fill-opacity=".78"/>
  <circle cx="18" cy="15" r="5" fill="#d34c3f"/>
  <circle cx="35" cy="15" r="5" fill="#e5b13b"/>
  <circle cx="52" cy="15" r="5" fill="#35a66f"/>
  <text x="84" y="19" class="small">Desktop</text>
  <text x="{w-112}" y="19" class="small">Wed 22:42</text>
</g>
"""


def mac_dots(x, y):
    return f"""
<circle cx="{x}" cy="{y}" r="5" fill="#d34c3f"/>
<circle cx="{x+18}" cy="{y}" r="5" fill="#e5b13b"/>
<circle cx="{x+36}" cy="{y}" r="5" fill="#35a66f"/>
"""


def status_dot(x, y, cls, label=None):
    text = f'<text x="{x+12}" y="{y+4}" class="tiny">{label}</text>' if label else ""
    return f'<circle cx="{x}" cy="{y}" r="5" class="{cls}"/>{text}'


def icon_plus(x, y, dark=False):
    stroke = "#fff" if not dark else "#26313b"
    return f'<path d="M{x-7} {y}H{x+7}M{x} {y-7}V{y+7}" stroke="{stroke}" stroke-width="2" stroke-linecap="round"/>'


def icon_arrow(x, y):
    return f'<path d="M{x-8} {y}H{x+8}M{x+1} {y-8}L{x+9} {y}L{x+1} {y+8}" stroke="#26313b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'


def icon_x(x, y):
    return f'<path d="M{x-6} {y-6}L{x+6} {y+6}M{x+6} {y-6}L{x-6} {y+6}" stroke="#bd3d31" stroke-width="2" stroke-linecap="round"/>'


def widget_frame(x=360, y=70, w=520, h=580, title="ClawDock", sub="OpenClaw"):
    return f"""
<g class="ui" filter="url(#shadow)" transform="translate({x} {y})">
  <rect width="{w}" height="{h}" rx="20" fill="url(#panel)" stroke="#fff" stroke-opacity=".78"/>
  <rect width="{w}" height="{h}" rx="20" stroke="#24313a" stroke-opacity=".08"/>
  {mac_dots(28, 32)}
  <text x="84" y="38" class="title">{title}</text>
  <text x="{w-142}" y="35" class="small">{sub}</text>
  <rect x="{w-70}" y="20" width="48" height="22" rx="11" fill="#dff4ea" stroke="#b7e1ce"/>
  {status_dot(w-56,31,"ok")}
  <text x="{w-47}" y="35" class="tiny ok">LIVE</text>
"""


def close_g():
    return "</g>"


def summary_card(x=28, y=70, w=464):
    return f"""
<g transform="translate({x} {y})">
  <rect width="{w}" height="58" rx="13" fill="#fff" fill-opacity=".68" stroke="#dce4e2"/>
  <circle cx="24" cy="29" r="10" fill="#dff4ea"/>
  <path d="M20 29.5L23 32.5L29 24.5" stroke="#12845d" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <text x="50" y="24" class="label">今日代理队列</text>
  <text x="50" y="43" class="value">3 working · 1 blocked · 2 idle</text>
  <text x="306" y="24" class="label">Token</text><text x="306" y="43" class="value mono">184k</text>
  <text x="382" y="24" class="label">Cost</text><text x="382" y="43" class="value mono">$3.82</text>
</g>
"""


def office_scene(x=28, y=162, w=464, h=288, selected=None):
    halo = {
        "codex": '<rect x="87" y="47" width="68" height="62" rx="14" fill="#2f6feb" fill-opacity=".11" stroke="#2f6feb" stroke-dasharray="4 4"/>',
        "scout": '<rect x="126" y="144" width="68" height="62" rx="14" fill="#bd7400" fill-opacity=".12" stroke="#bd7400" stroke-dasharray="4 4"/>',
        "openclaw": '<rect x="247" y="43" width="72" height="64" rx="14" fill="#12845d" fill-opacity=".12" stroke="#12845d" stroke-dasharray="4 4"/>',
    }.get(selected or "", "")
    return f"""
<g transform="translate({x} {y})">
  <text x="0" y="0" class="h2">虚拟工位</text>
  <text x="{w-95}" y="0" class="small">12m ago synced</text>
  <rect x="0" y="16" width="{w}" height="{h}" rx="15" fill="#f7f5ef" stroke="#d8ded8"/>
  <path d="M42 224L222 118L410 224L226 260L42 224Z" fill="#e9e2d1" stroke="#d2c8b4"/>
  <path d="M46 92L220 34L402 94L224 148L46 92Z" fill="#eef2ec" stroke="#d5ded6"/>
  <path d="M46 92V224L226 260V148L46 92Z" fill="#d7e2dc"/>
  <path d="M402 94V224L226 260V148L402 94Z" fill="#c9d9d4"/>
  {halo}
  {desk(98,85,"#8fa8b2","#dcedea")}
  {desk(258,82,"#a4937c","#f0ead8")}
  {desk(138,182,"#91a06e","#f3f6e8")}
  {desk(300,180,"#af887d","#f7e6df")}
  {person(116,62,"#2f6feb","codex-1","work")}
  {person(280,62,"#12845d","openclaw","ok")}
  {person(156,160,"#bd7400","scout","warn")}
  {person(318,160,"#7f8a93","reviewer","idle",.72)}
  <path d="M158 84C194 63 232 63 280 82" stroke="#2f6feb" stroke-width="2" stroke-dasharray="4 5" opacity=".46"/>
  <path d="M190 174C230 142 264 139 320 172" stroke="#bd7400" stroke-width="2" stroke-dasharray="4 5" opacity=".42"/>
</g>
"""


def desk(x, y, color, screen):
    return f"""
<g transform="translate({x} {y})">
  <rect width="58" height="31" rx="5" fill="{color}"/>
  <rect x="8" y="5" width="42" height="15" rx="2" fill="{screen}"/>
  <rect x="22" y="31" width="14" height="25" fill="#8b7a65"/>
</g>
"""


def person(x, y, color, name, cls, opacity=1):
    return f"""
<g transform="translate({x} {y})" opacity="{opacity}" filter="url(#soft)">
  <circle cx="15" cy="12" r="10" fill="#eac1a5"/>
  <rect x="6" y="22" width="18" height="26" rx="7" fill="{color}"/>
  <rect x="0" y="30" width="8" height="16" rx="4" fill="{color}"/>
  <rect x="23" y="30" width="8" height="16" rx="4" fill="{color}"/>
  <text x="-16" y="65" class="tiny">{name}</text>
  <circle cx="40" cy="5" r="5" class="{cls}"/>
</g>
"""


def alert_card(x=28, y=472, w=464, title="scout 需要确认", detail="等待任务领取策略: 发现 2 个候选 issue"):
    return f"""
<g transform="translate({x} {y})">
  <rect width="{w}" height="86" rx="15" fill="#fff" fill-opacity=".72" stroke="#dce4e2"/>
  <circle cx="24" cy="24" r="8" class="warn"/>
  <text x="44" y="23" class="h2">{title}</text>
  <text x="44" y="44" class="small">{detail}</text>
  <rect x="296" y="14" width="48" height="34" rx="9" fill="#25313a"/>
  {icon_plus(320,31)}
  <rect x="354" y="14" width="48" height="34" rx="9" fill="#e9eee9" stroke="#cfd8d3"/>
  {icon_arrow(378,31)}
  <rect x="412" y="14" width="28" height="34" rx="9" fill="#f1e5e1" stroke="#e0c4bb"/>
  {icon_x(426,31)}
  <line x1="18" y1="61" x2="{w-18}" y2="61" stroke="#e1e7e3"/>
  <text x="18" y="78" class="tiny mono">gateway: ok · codex: 6 sessions · last event: tool_call.done</text>
</g>
"""


def collapsed():
    body = desktop_bg(920, 420)
    body += """
<g class="ui" filter="url(#shadow)" transform="translate(420 275)">
  <rect width="420" height="62" rx="22" fill="#f9faf7" fill-opacity=".92" stroke="#fff"/>
  <circle cx="30" cy="31" r="8" class="work"/><circle cx="56" cy="31" r="8" class="ok"/><circle cx="82" cy="31" r="8" class="warn"/><circle cx="108" cy="31" r="8" class="idle"/>
  <text x="136" y="28" class="value">3 working · 1 blocked</text>
  <text x="136" y="45" class="tiny">click pill to expand · drag from empty area</text>
  <rect x="330" y="13" width="42" height="36" rx="12" fill="#eef3f0" stroke="#cfd8d3"/>
  <path d="M342 25L351 35L360 25" stroke="#26313b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="388" cy="31" r="5" class="warn"/>
</g>
<g class="ui" transform="translate(420 355)">
  <path d="M345 -22C345 0 345 0 345 20" stroke="#bd7400" stroke-width="2" stroke-dasharray="4 4"/>
  <text x="0" y="18" class="small">点击展开。橙点表示有 agent 需要人工确认。</text>
</g>
"""
    return svg_doc(920, 420, body)


def expanded():
    body = desktop_bg(920, 680)
    body += widget_frame()
    body += summary_card()
    body += office_scene()
    body += alert_card()
    body += close_g()
    return svg_doc(920, 680, body)


def detail():
    body = desktop_bg(980, 700)
    body += widget_frame(48, 55, 520, 600)
    body += summary_card()
    body += office_scene(selected="scout")
    body += alert_card(title="scout 阻塞中", detail="需要选择是否领取 Linux/RISC-V issue")
    body += close_g()
    body += """
<g class="ui" filter="url(#shadow)" transform="translate(592 88)">
  <rect width="340" height="540" rx="20" fill="#fbfcfa" fill-opacity=".96" stroke="#fff"/>
  <text x="26" y="38" class="title">scout</text>
  <rect x="246" y="18" width="64" height="24" rx="12" fill="#fff2d8" stroke="#e4c87e"/>
  <circle cx="262" cy="30" r="5" class="warn"/><text x="272" y="34" class="tiny warn">BLOCKED</text>
  <text x="26" y="72" class="label">当前任务</text>
  <rect x="24" y="84" width="292" height="78" rx="13" fill="#f7f5ef" stroke="#e1ded6"/>
  <text x="42" y="112" class="h2">Linux/RISC-V issue scout</text>
  <text x="42" y="134" class="small">比较 2 个候选任务，等待领取策略。</text>
  <text x="42" y="151" class="tiny mono">repo: linux-riscv · branch: scout-0722</text>
  <text x="26" y="196" class="label">运行指标</text>
  <rect x="24" y="208" width="88" height="58" rx="12" fill="#eef6ff" stroke="#d6e7ff"/><text x="42" y="232" class="small">Tokens</text><text x="42" y="251" class="value mono">42k</text>
  <rect x="126" y="208" width="88" height="58" rx="12" fill="#eff8f2" stroke="#d7eadf"/><text x="143" y="232" class="small">Tools</text><text x="143" y="251" class="value mono">17</text>
  <rect x="228" y="208" width="88" height="58" rx="12" fill="#fff4e3" stroke="#ead6b7"/><text x="244" y="232" class="small">Idle</text><text x="244" y="251" class="value mono">08m</text>
  <text x="26" y="302" class="label">最近事件</text>
  <line x1="44" y1="322" x2="44" y2="412" stroke="#d8ded8"/>
  <circle cx="44" cy="324" r="5" class="work"/><text x="62" y="328" class="small">tool_call.done · github search</text>
  <circle cx="44" cy="356" r="5" class="work"/><text x="62" y="360" class="small">reasoning · ranked candidates</text>
  <circle cx="44" cy="388" r="5" class="warn"/><text x="62" y="392" class="small">needs decision · claim or skip</text>
  <rect x="24" y="444" width="88" height="42" rx="12" fill="#25313a"/><text x="48" y="470" class="btnText">继续</text>
  <rect x="126" y="444" width="88" height="42" rx="12" fill="#eef3f0" stroke="#cfd8d3"/><text x="150" y="470" class="darkText">日志</text>
  <rect x="228" y="444" width="88" height="42" rx="12" fill="#f1e5e1" stroke="#e0c4bb"/><text x="249" y="470" class="darkText">暂停</text>
  <text x="26" y="516" class="tiny">点击办公室小人 → 打开此详情抽屉；Esc 或空白处关闭。</text>
</g>
"""
    return svg_doc(980, 700, body)


def action_sheet():
    body = desktop_bg(920, 680)
    body += widget_frame()
    body += summary_card()
    body += office_scene(selected="scout")
    body += alert_card(title="scout 需要确认", detail="点击 + 或继续按钮打开操作面板")
    body += """
<rect x="360" y="70" width="520" height="580" rx="20" fill="#0e1820" fill-opacity=".42"/>
<g class="ui" transform="translate(388 326)">
  <rect width="464" height="286" rx="18" fill="#fbfcfa" stroke="#fff"/>
  <text x="24" y="38" class="title">给 scout 下达下一步</text>
  <text x="24" y="62" class="small">建议使用模板，避免误触发高风险命令。</text>
  <rect x="24" y="86" width="416" height="48" rx="12" fill="#f7f5ef" stroke="#e1ded6"/>
  <text x="44" y="116" class="h2">领取候选 A，并写一段风险说明</text>
  <rect x="24" y="146" width="416" height="48" rx="12" fill="#fff" stroke="#dce4e2"/>
  <text x="44" y="176" class="h2">跳过候选，继续搜索更小任务</text>
  <rect x="24" y="206" width="270" height="44" rx="12" fill="#fff" stroke="#dce4e2"/>
  <text x="44" y="233" class="small">自定义消息...</text>
  <rect x="310" y="206" width="64" height="44" rx="12" fill="#25313a"/><text x="332" y="234" class="btnText">发送</text>
  <rect x="384" y="206" width="56" height="44" rx="12" fill="#eef3f0" stroke="#cfd8d3"/><text x="404" y="234" class="darkText">取消</text>
  <text x="24" y="272" class="tiny">规则：重启、删除、写密钥等危险动作不出现在默认模板里。</text>
</g>
"""
    body += close_g()
    return svg_doc(920, 680, body)


def logs_view():
    body = desktop_bg(980, 700)
    body += widget_frame(48, 55, 520, 600)
    body += summary_card()
    body += office_scene(selected="codex")
    body += alert_card(title="codex-1 工作中", detail="正在修改测试并运行验证")
    body += close_g()
    body += """
<g class="ui" filter="url(#shadow)" transform="translate(592 88)">
  <rect width="340" height="540" rx="20" fill="#101820" stroke="#26313a"/>
  <text x="24" y="38" class="title" fill="#f4f8f6">codex-1 日志</text>
  <rect x="236" y="18" width="78" height="28" rx="14" fill="#1d2a33" stroke="#3a4a55"/>
  <text x="254" y="37" class="tiny" fill="#dce7e2">Follow</text>
  <rect x="24" y="66" width="292" height="32" rx="10" fill="#17222b" stroke="#2a3a45"/>
  <text x="42" y="87" class="tiny" fill="#aebbc2">filters: tool · error · decision · output</text>
  <g class="mono">
    <text x="24" y="130" class="tiny" fill="#7fdbb0">22:31:08 tool_call.done</text>
    <text x="24" y="150" class="tiny" fill="#d7e1e6">pytest tests/unit/test_runner.py -q</text>
    <text x="24" y="182" class="tiny" fill="#7fb0ff">22:32:41 edit</text>
    <text x="24" y="202" class="tiny" fill="#d7e1e6">src/runner/scheduler.ts lines 88-112</text>
    <text x="24" y="234" class="tiny" fill="#ffcc7a">22:34:16 decision</text>
    <text x="24" y="254" class="tiny" fill="#d7e1e6">retry flaky timeout with event wait</text>
    <text x="24" y="286" class="tiny" fill="#7fdbb0">22:36:02 verification</text>
    <text x="24" y="306" class="tiny" fill="#d7e1e6">12 passed, 1 skipped</text>
    <text x="24" y="338" class="tiny" fill="#ff8c7a">22:37:20 warning</text>
    <text x="24" y="358" class="tiny" fill="#d7e1e6">branch has uncommitted user changes</text>
  </g>
  <rect x="24" y="450" width="88" height="42" rx="12" fill="#25313a"/><text x="44" y="476" class="btnText">发送</text>
  <rect x="126" y="450" width="88" height="42" rx="12" fill="#1d2a33" stroke="#3a4a55"/><text x="152" y="476" class="darkText" fill="#dce7e2">复制</text>
  <rect x="228" y="450" width="88" height="42" rx="12" fill="#1d2a33" stroke="#3a4a55"/><text x="250" y="476" class="darkText" fill="#dce7e2">打开</text>
</g>
"""
    return svg_doc(980, 700, body)


def settings_view():
    body = desktop_bg(920, 680)
    body += widget_frame()
    body += """
<g transform="translate(28 70)">
  <text x="0" y="0" class="h2">连接与权限</text>
  <rect x="0" y="16" width="464" height="90" rx="15" fill="#fff" fill-opacity=".72" stroke="#dce4e2"/>
  <circle cx="28" cy="46" r="8" class="ok"/><text x="48" y="42" class="h2">OpenClaw Gateway</text><text x="48" y="63" class="small mono">ws://127.0.0.1:18789 · token imported</text>
  <rect x="366" y="36" width="68" height="28" rx="14" fill="#dff4ea" stroke="#b7e1ce"/><text x="389" y="55" class="tiny ok">OK</text>
  <rect x="0" y="122" width="464" height="90" rx="15" fill="#fff" fill-opacity=".72" stroke="#dce4e2"/>
  <circle cx="28" cy="152" r="8" class="ok"/><text x="48" y="148" class="h2">Codex Session Scanner</text><text x="48" y="169" class="small mono">~/.codex/sessions · 6 active sessions</text>
  <rect x="366" y="142" width="68" height="28" rx="14" fill="#dff4ea" stroke="#b7e1ce"/><text x="389" y="161" class="tiny ok">OK</text>
  <rect x="0" y="228" width="464" height="190" rx="15" fill="#fff" fill-opacity=".72" stroke="#dce4e2"/>
  <text x="24" y="260" class="h2">桌面行为</text>
  <text x="24" y="292" class="small">自动收起到屏幕右下角</text><rect x="384" y="276" width="48" height="26" rx="13" fill="#25313a"/><circle cx="419" cy="289" r="9" fill="#fff"/>
  <text x="24" y="326" class="small">仅在 blocked/failed 时弹出</text><rect x="384" y="310" width="48" height="26" rx="13" fill="#25313a"/><circle cx="419" cy="323" r="9" fill="#fff"/>
  <text x="24" y="360" class="small">隐藏 prompt 内容，只显示摘要</text><rect x="384" y="344" width="48" height="26" rx="13" fill="#25313a"/><circle cx="419" cy="357" r="9" fill="#fff"/>
  <text x="24" y="394" class="small">允许危险操作按钮</text><rect x="384" y="378" width="48" height="26" rx="13" fill="#e2e7e4"/><circle cx="397" cy="391" r="9" fill="#fff"/>
  <rect x="0" y="440" width="142" height="42" rx="12" fill="#25313a"/><text x="42" y="466" class="btnText">保存</text>
  <rect x="156" y="440" width="142" height="42" rx="12" fill="#eef3f0" stroke="#cfd8d3"/><text x="198" y="466" class="darkText">测试连接</text>
  <rect x="312" y="440" width="120" height="42" rx="12" fill="#f1e5e1" stroke="#e0c4bb"/><text x="344" y="466" class="darkText">重置</text>
</g>
"""
    body += close_g()
    return svg_doc(920, 680, body)


def flow_map():
    body = '<rect width="1420" height="920" fill="#eef2ec"/>'
    body += '<g class="ui"><text x="48" y="58" class="title">ClawDock 前端点击流与主要功能</text><text x="48" y="84" class="small">桌面挂件采用“收起常驻 + 展开监控 + 局部抽屉/底部面板”的导航，不进入完整后台。</text></g>'
    cards = [
        (60, 130, "1 收起态", "状态胶囊\n点击展开\n橙点提醒"),
        (382, 130, "2 展开态", "办公室小人\n队列摘要\n阻塞提醒"),
        (704, 130, "3 Agent 详情", "任务/指标\n事件时间线\n继续/日志/暂停"),
        (1026, 130, "4 操作面板", "模板回复\n自定义消息\n危险动作隐藏"),
        (382, 500, "5 日志模式", "终端/事件流\n筛选/复制\n打开原会话"),
        (704, 500, "6 设置模式", "OpenClaw/Codex\n隐私/弹窗\n权限开关"),
    ]
    for x, y, title, lines in cards:
        body += f'<g class="ui" transform="translate({x} {y})"><rect width="270" height="230" rx="22" fill="#fbfcfa" filter="url(#shadow)" stroke="#fff"/><text x="24" y="42" class="h2">{title}</text>'
        for i, line in enumerate(lines.split("\\n")):
            body += f'<text x="24" y="{82+i*30}" class="value">{line}</text>'
        body += '<rect x="24" y="172" width="222" height="32" rx="10" fill="#eef3f0" stroke="#cfd8d3"/><text x="48" y="193" class="tiny">primary click target >= 44px</text></g>'
    arrows = [
        (330,245,382,245,"click pill"),
        (652,245,704,245,"click agent"),
        (974,245,1026,245,"click continue"),
        (840,360,518,500,"click logs"),
        (840,360,840,500,"click settings"),
        (1090,500,1090,360,"send/cancel returns"),
    ]
    for x1,y1,x2,y2,label in arrows:
        body += f'<g class="ui"><path d="M{x1} {y1}C{(x1+x2)/2} {y1} {(x1+x2)/2} {y2} {x2} {y2}" stroke="#2f6feb" stroke-width="3" fill="none" marker-end="url(#arrow)"/><text x="{(x1+x2)/2-38}" y="{(y1+y2)/2-8}" class="tiny">{label}</text></g>'
    return svg_doc(1420, 920, body.replace("<defs>", '<defs><marker id="arrow" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto"><path d="M0,0 L0,6 L9,3 z" fill="#2f6feb"/></marker>'))


def storyboard():
    screens = [
        ("01-collapsed.svg", collapsed()),
        ("02-expanded-office.svg", expanded()),
        ("03-agent-detail.svg", detail()),
        ("04-action-sheet.svg", action_sheet()),
        ("05-logs-timeline.svg", logs_view()),
        ("06-settings.svg", settings_view()),
        ("00-click-flow-map.svg", flow_map()),
    ]
    for name, content in screens:
        (OUT / name).write_text(content, encoding="utf-8")
    combined = '<svg width="1600" height="1900" viewBox="0 0 1600 1900" xmlns="http://www.w3.org/2000/svg"><rect width="1600" height="1900" fill="#e8eee9"/><style>' + css() + '</style>'
    positions = [(40,60),(820,60),(40,580),(820,580),(40,1100),(820,1100)]
    for idx, (file_name, content) in enumerate(screens[:6]):
        x, y = positions[idx]
        label = file_name.replace(".svg","").replace("-", " ")
        combined += f'<g transform="translate({x} {y})"><text x="0" y="-18" class="h2">{label}</text>'
        inner = content.split("</defs>", 1)[1].rsplit("</svg>", 1)[0]
        combined += f'<g transform="scale(.72)">{inner}</g></g>'
    combined += "</svg>"
    (OUT / "storyboard.svg").write_text(combined, encoding="utf-8")


if __name__ == "__main__":
    storyboard()
