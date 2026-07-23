from pathlib import Path
import shutil
import subprocess

OUT = Path(__file__).resolve().parent


def styles() -> str:
    return """
    .ui{font-family:Inter,ui-sans-serif,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}
    .mono{font-family:"SF Mono","Cascadia Mono",ui-monospace,monospace}
    .brand{font-size:19px;font-weight:780;fill:#eaf7ff;letter-spacing:.1px}
    .title{font-size:16px;font-weight:760;fill:#eaf7ff}
    .h2{font-size:13px;font-weight:740;fill:#dcefff}
    .label{font-size:10px;font-weight:700;fill:#7ea0b8;letter-spacing:.55px}
    .small{font-size:10px;font-weight:620;fill:#9ab2c3}
    .tiny{font-size:9px;font-weight:620;fill:#8199aa}
    .value{font-size:12px;font-weight:760;fill:#eaf7ff}
    .micro{font-size:8px;font-weight:760;fill:#7ea0b8;letter-spacing:.6px}
    .cyan{fill:#18d8ff}.green{fill:#24f3a0}.amber{fill:#ffb84d}.red{fill:#ff5f73}.violet{fill:#9b7bff}.muted{fill:#718696}
    .strokeCyan{stroke:#18d8ff}.strokeGreen{stroke:#24f3a0}.strokeAmber{stroke:#ffb84d}.strokeRed{stroke:#ff5f73}.strokeViolet{stroke:#9b7bff}
    .btnText{font-size:10px;font-weight:760;fill:#061016}
    .btnDark{font-size:10px;font-weight:760;fill:#dff6ff}
    """


def svg(w: int, h: int, body: str, defs_extra: str = "") -> str:
    return f"""<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg">
<defs>
  <radialGradient id="screenGlow" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate({w*0.72:.0f} {h*0.25:.0f}) rotate(130) scale({w*0.85:.0f} {h*0.72:.0f})">
    <stop stop-color="#173b57"/><stop offset=".45" stop-color="#08131d"/><stop offset="1" stop-color="#03070d"/>
  </radialGradient>
  <linearGradient id="glass" x1="0" y1="0" x2="560" y2="620" gradientUnits="userSpaceOnUse">
    <stop stop-color="#132536" stop-opacity=".94"/><stop offset=".5" stop-color="#081724" stop-opacity=".90"/><stop offset="1" stop-color="#07111d" stop-opacity=".96"/>
  </linearGradient>
  <linearGradient id="rim" x1="0" y1="0" x2="560" y2="620" gradientUnits="userSpaceOnUse">
    <stop stop-color="#18d8ff" stop-opacity=".78"/><stop offset=".45" stop-color="#9b7bff" stop-opacity=".24"/><stop offset="1" stop-color="#24f3a0" stop-opacity=".62"/>
  </linearGradient>
  <filter id="panelShadow" x="-18%" y="-18%" width="136%" height="145%" color-interpolation-filters="sRGB">
    <feDropShadow dx="0" dy="20" stdDeviation="24" flood-color="#00060b" flood-opacity=".62"/>
    <feDropShadow dx="0" dy="0" stdDeviation="12" flood-color="#18d8ff" flood-opacity=".18"/>
  </filter>
  <filter id="neon" x="-80%" y="-80%" width="260%" height="260%">
    <feGaussianBlur stdDeviation="3" result="blur"/><feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <pattern id="grid" width="28" height="28" patternUnits="userSpaceOnUse">
    <path d="M28 0H0V28" stroke="#2b5368" stroke-opacity=".35" stroke-width="1"/>
  </pattern>
  <marker id="arrow" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto"><path d="M0 0L0 6L9 3Z" fill="#18d8ff"/></marker>
  <style>{styles()}</style>
  {defs_extra}
</defs>
{body}
</svg>
"""


def bg(w: int, h: int) -> str:
    stars = []
    for i in range(70):
        x = (i * 97) % w
        y = 38 + ((i * 53) % max(1, h - 92))
        r = 0.55 + (i % 3) * 0.22
        opacity = 0.16 + (i % 5) * 0.05
        stars.append(f'<circle cx="{x}" cy="{y}" r="{r:.2f}" fill="#b7eaff" opacity="{opacity:.2f}"/>')
    return f"""
<rect width="{w}" height="{h}" fill="url(#screenGlow)"/>
<rect width="{w}" height="{h}" fill="url(#grid)" opacity=".30"/>
<g opacity=".75">{''.join(stars)}</g>
<g class="ui">
  <rect width="{w}" height="30" fill="#071018" fill-opacity=".82"/>
  <circle cx="18" cy="15" r="5" fill="#ff5f57"/><circle cx="35" cy="15" r="5" fill="#ffbd2e"/><circle cx="52" cy="15" r="5" fill="#28c840"/>
  <text x="84" y="19" class="tiny">DESKTOP SPACE 07</text>
  <text x="{w-126}" y="19" class="tiny">22:58 / LOCAL</text>
</g>
"""


def panel(x=358, y=56, w=540, h=604, title="ClawPerch", mode="OPENCLAW"):
    return f"""
<g class="ui" filter="url(#panelShadow)" transform="translate({x} {y})">
  <rect width="{w}" height="{h}" rx="22" fill="url(#rim)" opacity=".92"/>
  <rect x="1.2" y="1.2" width="{w-2.4}" height="{h-2.4}" rx="21" fill="url(#glass)"/>
  <path d="M24 1.5H148M392 1.5H516M1.5 110V24Q1.5 1.5 24 1.5M538.5 110V24Q538.5 1.5 516 1.5" stroke="#18d8ff" stroke-opacity=".55"/>
  <circle cx="28" cy="32" r="4.8" fill="#ff5f57"/><circle cx="46" cy="32" r="4.8" fill="#ffbd2e"/><circle cx="64" cy="32" r="4.8" fill="#28c840"/>
  <text x="88" y="39" class="brand">{title}</text>
  <text x="{w-154}" y="35" class="micro">{mode}</text>
  <rect x="{w-92}" y="20" width="70" height="24" rx="12" fill="#0b201c" stroke="#24f3a0" stroke-opacity=".75"/>
  <circle cx="{w-75}" cy="32" r="5" class="green" filter="url(#neon)"/>
  <text x="{w-64}" y="36" class="micro" fill="#baffdf">SYNC</text>
"""


def end():
    return "</g>"


def metric_strip():
    return """
<g transform="translate(24 66)">
  <rect width="492" height="66" rx="16" fill="#0b1b29" stroke="#28465a"/>
  <path d="M22 33L32 43L50 22" stroke="#24f3a0" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" filter="url(#neon)"/>
  <text x="70" y="28" class="label">FLEET STATUS</text>
  <text x="70" y="49" class="value">3 active / 1 blocked / 2 idle</text>
  <line x1="267" y1="15" x2="267" y2="51" stroke="#28465a"/>
  <text x="292" y="28" class="label">TOKENS</text><text x="292" y="49" class="value mono">184K</text>
  <text x="386" y="28" class="label">BURN</text><text x="386" y="49" class="value mono">$3.82</text>
</g>
"""


def hologrid(selected=""):
    selected_ring = {
        "scout": '<ellipse cx="178" cy="178" rx="58" ry="31" stroke="#ffb84d" stroke-width="2" stroke-dasharray="5 6" filter="url(#neon)"/>',
        "codex": '<ellipse cx="139" cy="104" rx="55" ry="30" stroke="#18d8ff" stroke-width="2" stroke-dasharray="5 6" filter="url(#neon)"/>',
        "openclaw": '<ellipse cx="354" cy="104" rx="66" ry="32" stroke="#24f3a0" stroke-width="2" stroke-dasharray="5 6" filter="url(#neon)"/>',
    }.get(selected, "")
    return f"""
<g transform="translate(24 158)">
  <text x="0" y="0" class="h2">Holographic Agent Deck</text>
  <text x="355" y="0" class="tiny">12 sec refresh</text>
  <rect x="0" y="18" width="492" height="294" rx="18" fill="#06131e" stroke="#244f65"/>
  <path d="M55 217L246 93L440 218L248 259L55 217Z" fill="#0a2433" stroke="#1e6f85"/>
  <path d="M56 99L244 34L438 101L247 160L56 99Z" fill="#0b2f42" stroke="#2489a2"/>
  <path d="M56 99V217L248 259V160L56 99Z" fill="#0a1f2e"/>
  <path d="M438 101V218L248 259V160L438 101Z" fill="#0d2937"/>
  <path d="M82 118L246 68L408 120M106 194L247 112L386 196M248 160V250" stroke="#18d8ff" stroke-opacity=".18"/>
  {selected_ring}
  {agent_node(132,82,"CODEX-1","cyan","Editing tests")}
  {agent_node(352,82,"OPENCLAW","green","Gateway OK")}
  {agent_node(178,162,"SCOUT","amber","Needs decision")}
  {agent_node(350,176,"REVIEWER","muted","Idle")}
  <path d="M156 96C212 64 292 62 350 94" stroke="#18d8ff" stroke-width="2.2" stroke-dasharray="4 7" opacity=".7"/>
  <path d="M198 177C246 140 296 142 350 184" stroke="#ffb84d" stroke-width="2.2" stroke-dasharray="4 7" opacity=".66"/>
  <circle cx="248" cy="93" r="5" class="violet" filter="url(#neon)"/>
  <circle cx="246" cy="160" r="4" class="cyan" filter="url(#neon)"/>
</g>
"""


def agent_node(x, y, name, cls, sub):
    color = {"cyan": "#18d8ff", "green": "#24f3a0", "amber": "#ffb84d", "muted": "#718696", "red": "#ff5f73"}[cls]
    glow = "url(#neon)" if cls != "muted" else "none"
    return f"""
<g transform="translate({x} {y})">
  <circle cx="0" cy="0" r="23" fill="#07131d" stroke="{color}" stroke-width="2" filter="{glow}"/>
  <path d="M-9 3C-4 14 4 14 9 3M-12 -5C-6 -14 6 -14 12 -5" stroke="{color}" stroke-width="2" stroke-linecap="round"/>
  <circle cx="-7" cy="-2" r="2.6" fill="{color}"/><circle cx="7" cy="-2" r="2.6" fill="{color}"/>
  <rect x="-46" y="31" width="92" height="38" rx="10" fill="#07131d" stroke="{color}" stroke-opacity=".62"/>
  <text x="-34" y="49" class="micro" fill="{color}">{name}</text>
  <text x="-34" y="63" class="tiny">{sub}</text>
</g>
"""


def alert_bar(title="SCOUT BLOCKED", detail="Select whether to claim Linux/RISC-V issue candidate A."):
    return f"""
<g transform="translate(24 494)">
  <rect width="492" height="82" rx="16" fill="#101823" stroke="#ffb84d" stroke-opacity=".62"/>
  <circle cx="26" cy="27" r="7" class="amber" filter="url(#neon)"/>
  <text x="48" y="27" class="h2">{title}</text>
  <text x="48" y="48" class="small">{detail}</text>
  <rect x="320" y="17" width="44" height="38" rx="11" fill="#18d8ff"/><text x="337" y="41" class="btnText">+</text>
  <rect x="374" y="17" width="44" height="38" rx="11" fill="#0d2533" stroke="#18d8ff"/><path d="M388 36H404M398 28L406 36L398 44" stroke="#dff6ff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="428" y="17" width="38" height="38" rx="11" fill="#24121a" stroke="#ff5f73"/><path d="M440 28L454 42M454 28L440 42" stroke="#ff8b9a" stroke-width="2" stroke-linecap="round"/>
  <line x1="20" y1="62" x2="472" y2="62" stroke="#29465b"/>
  <text x="20" y="77" class="tiny mono">gateway ok | codex 6 sessions | latest tool_call.done | privacy summary mode</text>
</g>
"""


def collapsed():
    body = bg(960, 430)
    body += """
<g class="ui" filter="url(#panelShadow)" transform="translate(444 280)">
  <rect width="420" height="70" rx="26" fill="#081724" stroke="#18d8ff" stroke-opacity=".58"/>
  <rect x="1" y="1" width="418" height="68" rx="25" stroke="#24f3a0" stroke-opacity=".22"/>
  <circle cx="34" cy="35" r="9" class="cyan" filter="url(#neon)"/>
  <circle cx="62" cy="35" r="9" class="green" filter="url(#neon)"/>
  <circle cx="90" cy="35" r="9" class="amber" filter="url(#neon)"/>
  <circle cx="118" cy="35" r="9" class="muted"/>
  <text x="150" y="31" class="value">3 active / 1 blocked</text>
  <text x="150" y="50" class="tiny">click to unfold mission deck</text>
  <rect x="332" y="17" width="48" height="36" rx="13" fill="#0d2533" stroke="#18d8ff"/>
  <path d="M346 29L356 40L366 29" stroke="#dff6ff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="394" cy="35" r="4.8" class="amber" filter="url(#neon)"/>
</g>
<g class="ui" transform="translate(520 365)">
  <path d="M250 -42V-7" stroke="#ffb84d" stroke-width="2" stroke-dasharray="4 4"/>
  <text x="-12" y="14" class="small">Collapsed perch: only health, blocked count, and alert pulse remain visible.</text>
</g>
"""
    return svg(960, 430, body)


def expanded():
    body = bg(960, 720)
    body += panel(376, 58)
    body += metric_strip()
    body += hologrid()
    body += alert_bar()
    body += end()
    return svg(960, 720, body)


def agent_detail():
    body = bg(1120, 760)
    body += panel(52, 58)
    body += metric_strip()
    body += hologrid("scout")
    body += alert_bar("SCOUT BLOCKED", "Decision pending: claim, skip, or ask for narrower issue.")
    body += end()
    body += """
<g class="ui" filter="url(#panelShadow)" transform="translate(640 82)">
  <rect width="390" height="596" rx="22" fill="#081724" stroke="#18d8ff" stroke-opacity=".56"/>
  <path d="M24 1.5H146M244 1.5H366" stroke="#18d8ff" stroke-opacity=".6"/>
  <text x="26" y="44" class="brand">SCOUT</text>
  <rect x="282" y="21" width="78" height="26" rx="13" fill="#211808" stroke="#ffb84d"/>
  <circle cx="300" cy="34" r="5" class="amber" filter="url(#neon)"/><text x="312" y="38" class="micro" fill="#ffd58a">BLOCKED</text>
  <text x="26" y="82" class="label">CURRENT TASK</text>
  <rect x="24" y="94" width="342" height="86" rx="16" fill="#0b1b29" stroke="#29465b"/>
  <text x="44" y="126" class="h2">Linux/RISC-V issue scout</text>
  <text x="44" y="148" class="small">Compare 2 candidates and request claim strategy.</text>
  <text x="44" y="166" class="tiny mono">repo linux-riscv | branch scout-0722</text>
  <text x="26" y="214" class="label">RUNTIME</text>
  <rect x="24" y="228" width="98" height="64" rx="14" fill="#071c2b" stroke="#18d8ff" stroke-opacity=".46"/><text x="43" y="253" class="tiny">Tokens</text><text x="43" y="274" class="value mono">42K</text>
  <rect x="146" y="228" width="98" height="64" rx="14" fill="#071f1c" stroke="#24f3a0" stroke-opacity=".46"/><text x="170" y="253" class="tiny">Tools</text><text x="170" y="274" class="value mono">17</text>
  <rect x="268" y="228" width="98" height="64" rx="14" fill="#241909" stroke="#ffb84d" stroke-opacity=".52"/><text x="292" y="253" class="tiny">Idle</text><text x="292" y="274" class="value mono">08m</text>
  <text x="26" y="330" class="label">EVENT STREAM</text>
  <line x1="45" y1="352" x2="45" y2="455" stroke="#29465b"/>
  <circle cx="45" cy="354" r="5" class="cyan" filter="url(#neon)"/><text x="64" y="358" class="small">tool_call.done | github search</text>
  <circle cx="45" cy="391" r="5" class="violet" filter="url(#neon)"/><text x="64" y="395" class="small">ranked candidates | confidence 0.74</text>
  <circle cx="45" cy="428" r="5" class="amber" filter="url(#neon)"/><text x="64" y="432" class="small">needs decision | claim or skip</text>
  <rect x="24" y="494" width="98" height="44" rx="13" fill="#18d8ff"/><text x="54" y="522" class="btnText">RESUME</text>
  <rect x="146" y="494" width="98" height="44" rx="13" fill="#0d2533" stroke="#18d8ff"/><text x="181" y="522" class="btnDark">LOGS</text>
  <rect x="268" y="494" width="98" height="44" rx="13" fill="#251621" stroke="#ff5f73"/><text x="301" y="522" class="btnDark">PAUSE</text>
  <text x="26" y="568" class="tiny">Click an agent node to open this inspector. Esc closes it.</text>
</g>
"""
    return svg(1120, 760, body)


def command_palette():
    body = bg(960, 720)
    body += panel(376, 58)
    body += metric_strip()
    body += hologrid("scout")
    body += alert_bar()
    body += end()
    body += '<rect x="376" y="58" width="540" height="604" rx="22" fill="#01070d" fill-opacity=".62"/>'
    body += """
<g class="ui" transform="translate(406 342)">
  <rect width="480" height="286" rx="20" fill="#081724" stroke="#18d8ff" stroke-opacity=".58" filter="url(#panelShadow)"/>
  <text x="26" y="42" class="title">Command Palette</text>
  <text x="26" y="65" class="small">Safe templates are first. Destructive commands require a second confirmation.</text>
  <rect x="26" y="88" width="428" height="48" rx="13" fill="#0b1b29" stroke="#18d8ff" stroke-opacity=".48"/>
  <text x="48" y="118" class="h2">Claim candidate A and write risk summary</text>
  <rect x="26" y="148" width="428" height="48" rx="13" fill="#0b1b29" stroke="#29465b"/>
  <text x="48" y="178" class="h2">Skip candidates and search for smaller issue</text>
  <rect x="26" y="208" width="292" height="44" rx="13" fill="#06131e" stroke="#29465b"/>
  <text x="48" y="235" class="small">Custom instruction...</text>
  <rect x="332" y="208" width="58" height="44" rx="13" fill="#18d8ff"/><text x="350" y="236" class="btnText">SEND</text>
  <rect x="402" y="208" width="52" height="44" rx="13" fill="#0d2533" stroke="#29465b"/><text x="417" y="236" class="btnDark">ESC</text>
  <text x="26" y="272" class="tiny">Default command goes through OpenClaw/Codex connector; raw shell is never exposed here.</text>
</g>
"""
    return svg(960, 720, body)


def logs():
    body = bg(1120, 760)
    body += panel(52, 58)
    body += metric_strip()
    body += hologrid("codex")
    body += alert_bar("CODEX-1 ACTIVE", "Running focused tests and verification.")
    body += end()
    body += """
<g class="ui" filter="url(#panelShadow)" transform="translate(640 82)">
  <rect width="390" height="596" rx="22" fill="#050b11" stroke="#18d8ff" stroke-opacity=".46"/>
  <text x="26" y="44" class="brand">CODEX-1 LOGS</text>
  <rect x="278" y="22" width="78" height="28" rx="14" fill="#071f1c" stroke="#24f3a0"/><text x="299" y="41" class="micro" fill="#baffdf">FOLLOW</text>
  <rect x="24" y="70" width="342" height="36" rx="12" fill="#0b1b29" stroke="#29465b"/>
  <text x="44" y="93" class="tiny">filters: tool | decision | output | warning</text>
  <g class="mono">
    <text x="26" y="138" class="tiny" fill="#24f3a0">22:31:08 tool_call.done</text>
    <text x="26" y="159" class="tiny" fill="#d7e7ef">pytest tests/unit/test_runner.py -q</text>
    <text x="26" y="194" class="tiny" fill="#18d8ff">22:32:41 edit</text>
    <text x="26" y="215" class="tiny" fill="#d7e7ef">src/runner/scheduler.ts lines 88-112</text>
    <text x="26" y="250" class="tiny" fill="#9b7bff">22:34:16 decision</text>
    <text x="26" y="271" class="tiny" fill="#d7e7ef">replace timeout with event wait</text>
    <text x="26" y="306" class="tiny" fill="#24f3a0">22:36:02 verification</text>
    <text x="26" y="327" class="tiny" fill="#d7e7ef">12 passed, 1 skipped</text>
    <text x="26" y="362" class="tiny" fill="#ffb84d">22:37:20 warning</text>
    <text x="26" y="383" class="tiny" fill="#d7e7ef">branch has uncommitted user changes</text>
  </g>
  <rect x="24" y="502" width="98" height="44" rx="13" fill="#18d8ff"/><text x="54" y="530" class="btnText">SEND</text>
  <rect x="146" y="502" width="98" height="44" rx="13" fill="#0d2533" stroke="#18d8ff"/><text x="179" y="530" class="btnDark">COPY</text>
  <rect x="268" y="502" width="98" height="44" rx="13" fill="#0d2533" stroke="#29465b"/><text x="301" y="530" class="btnDark">OPEN</text>
</g>
"""
    return svg(1120, 760, body)


def queue():
    body = bg(1120, 760)
    body += panel(52, 58)
    body += metric_strip()
    body += hologrid()
    body += alert_bar()
    body += end()
    body += """
<g class="ui" filter="url(#panelShadow)" transform="translate(640 82)">
  <rect width="390" height="596" rx="22" fill="#081724" stroke="#18d8ff" stroke-opacity=".5"/>
  <text x="26" y="44" class="brand">MISSION QUEUE</text>
  <text x="26" y="78" class="label">RUNNING</text>
  <rect x="24" y="92" width="342" height="78" rx="15" fill="#071c2b" stroke="#18d8ff" stroke-opacity=".44"/>
  <text x="44" y="122" class="h2">Fix scheduler race test</text><text x="44" y="145" class="small">codex-1 | 62% | verifying</text>
  <rect x="270" y="116" width="70" height="12" rx="6" fill="#0d2533"/><rect x="270" y="116" width="44" height="12" rx="6" fill="#18d8ff"/>
  <text x="26" y="210" class="label">BLOCKED</text>
  <rect x="24" y="224" width="342" height="78" rx="15" fill="#241909" stroke="#ffb84d" stroke-opacity=".6"/>
  <text x="44" y="254" class="h2">RISC-V issue scout</text><text x="44" y="277" class="small">scout | needs claim decision</text>
  <text x="26" y="342" class="label">IDLE</text>
  <rect x="24" y="356" width="342" height="70" rx="15" fill="#0b1b29" stroke="#29465b"/>
  <text x="44" y="385" class="h2">Reviewer lane</text><text x="44" y="407" class="small">ready for next handoff</text>
  <rect x="24" y="488" width="152" height="44" rx="13" fill="#18d8ff"/><text x="61" y="516" class="btnText">NEW TASK</text>
  <rect x="198" y="488" width="168" height="44" rx="13" fill="#0d2533" stroke="#18d8ff"/><text x="244" y="516" class="btnDark">SYNC NOW</text>
</g>
"""
    return svg(1120, 760, body)


def settings():
    body = bg(960, 720)
    body += panel(376, 58)
    body += f"""
<g transform="translate(24 70)">
  <text x="0" y="0" class="h2">Connector Matrix</text>
  <rect x="0" y="20" width="492" height="92" rx="16" fill="#0b1b29" stroke="#29465b"/>
  <circle cx="30" cy="50" r="8" class="green" filter="url(#neon)"/><text x="54" y="48" class="h2">OpenClaw Gateway</text><text x="54" y="71" class="tiny mono">ws://127.0.0.1:18789 | token imported</text>
  <rect x="404" y="40" width="58" height="28" rx="14" fill="#071f1c" stroke="#24f3a0"/><text x="424" y="59" class="micro" fill="#baffdf">OK</text>
  <rect x="0" y="132" width="492" height="92" rx="16" fill="#0b1b29" stroke="#29465b"/>
  <circle cx="30" cy="162" r="8" class="green" filter="url(#neon)"/><text x="54" y="160" class="h2">Codex Session Scanner</text><text x="54" y="183" class="tiny mono">~/.codex/sessions | 6 active sessions</text>
  <rect x="404" y="152" width="58" height="28" rx="14" fill="#071f1c" stroke="#24f3a0"/><text x="424" y="171" class="micro" fill="#baffdf">OK</text>
  <rect x="0" y="250" width="492" height="202" rx="16" fill="#0b1b29" stroke="#29465b"/>
  <text x="24" y="284" class="h2">Desktop Behavior</text>
  {toggle(24,316,"Auto-collapse to corner",True)}
  {toggle(24,354,"Pop only when blocked or failed",True)}
  {toggle(24,392,"Privacy summary mode",True)}
  {toggle(24,430,"Expose destructive actions",False)}
  <rect x="0" y="486" width="142" height="44" rx="13" fill="#18d8ff"/><text x="48" y="514" class="btnText">SAVE</text>
  <rect x="166" y="486" width="150" height="44" rx="13" fill="#0d2533" stroke="#18d8ff"/><text x="205" y="514" class="btnDark">TEST LINK</text>
  <rect x="340" y="486" width="128" height="44" rx="13" fill="#24121a" stroke="#ff5f73"/><text x="378" y="514" class="btnDark">RESET</text>
</g>
"""
    body += end()
    return svg(960, 720, body)


def toggle(x, y, text, on):
    fill = "#18d8ff" if on else "#233646"
    knob = x + 424 if on else x + 395
    return f'<text x="{x}" y="{y+18}" class="small">{text}</text><rect x="{x+382}" y="{y}" width="58" height="28" rx="14" fill="{fill}" fill-opacity=".95"/><circle cx="{knob}" cy="{y+14}" r="10" fill="#eaf7ff"/>'


def alert_overlay():
    body = bg(960, 720)
    body += panel(376, 58)
    body += metric_strip()
    body += hologrid("scout")
    body += alert_bar()
    body += end()
    body += '<rect x="376" y="58" width="540" height="604" rx="22" fill="#01070d" fill-opacity=".72"/>'
    body += """
<g class="ui" filter="url(#panelShadow)" transform="translate(416 222)">
  <rect width="460" height="250" rx="22" fill="#120d08" stroke="#ffb84d" stroke-opacity=".82"/>
  <circle cx="42" cy="44" r="12" class="amber" filter="url(#neon)"/>
  <text x="68" y="42" class="title">Human Decision Required</text>
  <text x="68" y="66" class="small">SCOUT found two issues and needs a claim strategy.</text>
  <rect x="28" y="96" width="404" height="44" rx="13" fill="#241909" stroke="#ffb84d" stroke-opacity=".54"/>
  <text x="50" y="124" class="h2">Claim candidate A | smaller scope | low conflict risk</text>
  <rect x="28" y="154" width="126" height="44" rx="13" fill="#18d8ff"/><text x="63" y="182" class="btnText">CLAIM A</text>
  <rect x="170" y="154" width="126" height="44" rx="13" fill="#0d2533" stroke="#18d8ff"/><text x="206" y="182" class="btnDark">ASK WHY</text>
  <rect x="312" y="154" width="120" height="44" rx="13" fill="#24121a" stroke="#ff5f73"/><text x="347" y="182" class="btnDark">SNOOZE</text>
  <text x="28" y="226" class="tiny">Notification appears only for blocked/failed states unless changed in settings.</text>
</g>
"""
    return svg(960, 720, body)


def flow_map():
    body = '<rect width="1520" height="940" fill="#03070d"/><rect width="1520" height="940" fill="url(#grid)" opacity=".22"/>'
    body += '<g class="ui"><text x="54" y="62" class="brand">ClawPerch Sci-Fi V3 Click Flow</text><text x="54" y="92" class="small">Floating widget navigation: no full admin shell, all detail appears as inspector, palette, or overlay.</text></g>'
    cards = [
        (70, 150, "1 Collapsed Perch", "Click pill to unfold\nAlert pulse opens overlay\nDrag empty area"),
        (400, 150, "2 Mission Deck", "Agent map\nFleet metrics\nHighest priority alert"),
        (730, 150, "3 Agent Inspector", "Task, runtime, events\nResume / Logs / Pause\nEsc closes"),
        (1060, 150, "4 Command Palette", "Safe templates\nCustom instruction\nNo raw shell"),
        (400, 530, "5 Telemetry Logs", "Follow mode\nFilter events\nCopy/open session"),
        (730, 530, "6 Queue Board", "Running/blocked/idle\nProgress bars\nSync now"),
        (1060, 530, "7 Settings", "Connectors\nPrivacy mode\nDesktop behavior"),
    ]
    for x, y, title, lines in cards:
        body += f'<g class="ui" transform="translate({x} {y})"><rect width="270" height="230" rx="22" fill="#081724" stroke="#18d8ff" stroke-opacity=".48" filter="url(#panelShadow)"/><text x="24" y="42" class="h2">{title}</text>'
        for idx, line in enumerate(lines.split("\\n")):
            body += f'<text x="24" y="{84+idx*30}" class="value">{line}</text>'
        body += '<rect x="24" y="176" width="222" height="34" rx="12" fill="#0d2533" stroke="#29465b"/><text x="44" y="198" class="tiny">target >= 44px | keyboard reachable</text></g>'
    arrows = [(340,265,400,265,"expand"),(670,265,730,265,"agent click"),(1000,265,1060,265,"resume"),(865,380,535,530,"logs"),(865,380,865,530,"queue"),(1195,380,1195,530,"settings")]
    for x1,y1,x2,y2,label in arrows:
        body += f'<g class="ui"><path d="M{x1} {y1}C{(x1+x2)/2} {y1} {(x1+x2)/2} {y2} {x2} {y2}" stroke="#18d8ff" stroke-width="3" fill="none" marker-end="url(#arrow)"/><text x="{(x1+x2)/2-28}" y="{(y1+y2)/2-10}" class="tiny">{label}</text></g>'
    return svg(1520, 940, body)


def export_png(svg_path: Path) -> None:
    png_path = svg_path.with_suffix(".png")
    converter = shutil.which("rsvg-convert")
    if converter:
        subprocess.run(
            [converter, str(svg_path), "-o", str(png_path)],
            check=True,
        )
        return

    import cairosvg

    cairosvg.svg2png(url=str(svg_path), write_to=str(png_path))


def storyboard():
    screens = [
        ("00-click-flow-map.svg", flow_map()),
        ("01-collapsed-perch.svg", collapsed()),
        ("02-mission-deck.svg", expanded()),
        ("03-agent-inspector.svg", agent_detail()),
        ("04-command-palette.svg", command_palette()),
        ("05-telemetry-logs.svg", logs()),
        ("06-queue-board.svg", queue()),
        ("07-settings.svg", settings()),
        ("08-alert-overlay.svg", alert_overlay()),
    ]
    for name, content in screens:
        svg_path = OUT / name
        svg_path.write_text(content, encoding="utf-8")
        export_png(svg_path)

    combined = '<svg width="1740" height="2520" viewBox="0 0 1740 2520" xmlns="http://www.w3.org/2000/svg"><defs><filter id="panelShadow"><feDropShadow dx="0" dy="12" stdDeviation="16" flood-color="#00060b" flood-opacity=".5"/></filter></defs><rect width="1740" height="2520" fill="#03070d"/><style>' + styles() + '</style>'
    positions = [(50,70),(900,70),(50,610),(900,610),(50,1150),(900,1150),(50,1690),(900,1690)]
    for idx, (name, content) in enumerate(screens[1:]):
        x, y = positions[idx]
        label = name.replace(".svg", "").replace("-", " ")
        inner = content.split("</defs>", 1)[1].rsplit("</svg>", 1)[0]
        combined += f'<g transform="translate({x} {y})"><text x="0" y="-20" class="h2">{label}</text><g transform="scale(.72)">{inner}</g></g>'
    combined += "</svg>"
    storyboard_path = OUT / "storyboard.svg"
    storyboard_path.write_text(combined, encoding="utf-8")
    export_png(storyboard_path)


if __name__ == "__main__":
    storyboard()
