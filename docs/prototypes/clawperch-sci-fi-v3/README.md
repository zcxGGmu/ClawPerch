# ClawPerch Sci-Fi Desktop Widget Prototype V3

ClawPerch V3 is a lightweight desktop companion for monitoring and managing OpenClaw and Codex agents. The design intentionally avoids a full web dashboard: it behaves like a floating HUD widget that can collapse into a small desktop perch, expand into a mission deck, and open focused overlays only when the user needs detail or intervention.

## Visual Direction

- Dark sci-fi HUD surface with glass panels, neon rims, grid/starfield background, and compact telemetry.
- Status-first color language: cyan for active Codex work, green for healthy OpenClaw gateway, amber for blocked/human decision states, red for risky or destructive controls, gray for idle agents.
- Holographic "agent deck" replaces the earlier soft office look: each agent appears as a small worker node on a 3D-ish isometric workspace.
- The product should feel like an always-on command perch, not a browser admin app.

## Prototype Images

| File | Purpose |
| --- | --- |
| `storyboard.png` | Overview of all major screens in one board. |
| `00-click-flow-map.png` | Navigation map for all key click paths. |
| `01-collapsed-perch.png` | Minimal always-on desktop state. |
| `02-mission-deck.png` | Main expanded monitoring state. |
| `03-agent-inspector.png` | Agent detail side inspector. |
| `04-command-palette.png` | Safe intervention command sheet. |
| `05-telemetry-logs.png` | Live logs and event timeline. |
| `06-queue-board.png` | Running, blocked, and idle task queue. |
| `07-settings.png` | Connector and desktop behavior settings. |
| `08-alert-overlay.png` | Human-decision alert overlay. |

SVG source files are kept beside each PNG so the design can be edited without raster degradation.

## Core Screens

### 1. Collapsed Perch

- Shape: compact floating pill pinned to a desktop corner.
- Shows: active count, blocked count, mini status dots, alert pulse, expand button.
- Primary use: keep the agent fleet visible without occupying screen space.
- Click behavior:
  - Click the pill or chevron: expand to Mission Deck.
  - Click amber pulse: open Alert Overlay directly.
  - Drag empty pill area: reposition widget.

### 2. Mission Deck

- Shape: main expanded widget panel, still small enough to live above other desktop work.
- Shows: fleet status, token count, spend estimate, holographic agent map, top priority alert.
- Primary use: glanceable health and fast routing to the right detail surface.
- Click behavior:
  - Click agent node: open Agent Inspector for that agent.
  - Click plus button on alert row: open Command Palette with suggested safe command.
  - Click arrow button on alert row: open Agent Inspector for the blocked agent.
  - Click X button on alert row: snooze or dismiss non-critical alert.
  - Click Settings entry in real implementation: open Settings.

### 3. Agent Inspector

- Shape: right-side detail drawer, not a full navigation page.
- Shows: selected agent state, current task, runtime counters, recent event stream, action buttons.
- Primary use: understand what one agent is doing and intervene safely.
- Click behavior:
  - Resume: opens Command Palette prefilled with safe command templates.
  - Logs: opens Telemetry Logs.
  - Pause: requires confirmation for active agents.
  - Esc / outside click: closes inspector and returns to Mission Deck.

### 4. Command Palette

- Shape: centered modal sheet over dimmed Mission Deck.
- Shows: suggested safe commands, custom instruction input, send button, escape button.
- Primary use: steer an agent without exposing raw shell or risky controls in the main UI.
- Click behavior:
  - Suggested command: selects the template and previews the exact instruction.
  - Send: dispatches through the OpenClaw/Codex connector.
  - Esc: closes sheet without dispatch.
  - Destructive commands: hidden by default and require explicit settings enablement plus second confirmation.

### 5. Telemetry Logs

- Shape: right-side drawer similar to Agent Inspector.
- Shows: filtered stream for tool calls, edits, decisions, warnings, and verification events.
- Primary use: inspect the agent's run without opening a terminal.
- Click behavior:
  - Follow: pins the log view to latest events.
  - Send: opens Command Palette scoped to the selected agent.
  - Copy: copies filtered log excerpt.
  - Open: opens the underlying Codex/OpenClaw session if available.

### 6. Queue Board

- Shape: compact operational board drawer.
- Shows: running tasks, blocked tasks, idle lanes, progress bars, owning agent.
- Primary use: lightweight task management without inheriting a full Mission Control dashboard.
- Click behavior:
  - Running item: opens Agent Inspector.
  - Blocked item: opens Alert Overlay or Command Palette.
  - New Task: opens task creation flow in the connector layer.
  - Sync Now: refreshes OpenClaw gateway and Codex session scanner.

### 7. Settings

- Shape: focused settings panel inside the widget frame.
- Shows: OpenClaw gateway status, Codex session scanner status, desktop behavior toggles.
- Primary use: configure local connectors and privacy behavior.
- Key settings:
  - Auto-collapse to corner.
  - Pop only when blocked or failed.
  - Privacy summary mode.
  - Expose destructive actions, off by default.

### 8. Alert Overlay

- Shape: high-priority modal on top of the deck.
- Shows: human decision reason, recommended action, alternate action, snooze.
- Primary use: surface only the situations where the human actually needs to decide.
- Click behavior:
  - Claim A: sends the recommended command through Command Palette/connector path.
  - Ask Why: asks the agent for rationale before acting.
  - Snooze: dismisses temporarily and keeps amber pulse in the collapsed perch.

## Main Functions

- Live fleet status for OpenClaw and Codex agents.
- Visual agent map showing active, blocked, idle, and healthy connector states.
- Blocker-first alerting so the widget interrupts only when useful.
- Agent-level detail with task, runtime counters, recent events, and safe controls.
- Logs/timeline drawer for tool calls, edits, decisions, warnings, and verification.
- Queue board for running, blocked, and idle work lanes.
- Token and cost summary for quick spend awareness.
- Connector health for OpenClaw Gateway and Codex session scanner.
- Privacy mode that shows summaries by default instead of raw prompts or secrets.

## Interaction Model

```mermaid
flowchart LR
    A[Collapsed Perch] -->|click pill| B[Mission Deck]
    A -->|click amber pulse| H[Alert Overlay]
    B -->|click agent| C[Agent Inspector]
    B -->|click alert plus| D[Command Palette]
    B -->|click alert arrow| C
    C -->|Resume| D
    C -->|Logs| E[Telemetry Logs]
    E -->|Send| D
    B -->|Queue| F[Queue Board]
    B -->|Settings| G[Settings]
    F -->|blocked item| H
    H -->|Claim / Ask Why| D
```

## Implementation Notes

- Keep the desktop widget shell local-first and lightweight; avoid routing everything through a browser dashboard.
- Use a fixed z-index scale: base widget, drawers, command modal, critical alert overlay.
- Keep all click targets at least 44 px in the real implementation.
- Use 150-300 ms transitions for expand/collapse, drawer open, modal open, and status changes.
- Respect reduced-motion: disable glow pulsing and use simple opacity/state changes.
- Never show raw secrets, API keys, auth tokens, or full shell commands in the default UI.
- Keep destructive controls disabled and hidden unless explicitly enabled in Settings.

