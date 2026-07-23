# ClawPerch V4 Prototype Polish Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a V4 prototype asset set that makes ClawPerch's daily patrol monitoring and task queue management interaction model clear.

**Architecture:** Create a new `docs/prototypes/clawperch-sci-fi-v4/` sibling directory instead of editing V3 in place. Reuse the V3 SVG generator structure, update the copy, state model, and screen composition for the L0/L1/L2 double-layer flow, then generate SVG and PNG assets plus a Chinese README. Add a small Python verifier so each task can prove the expected assets and content markers exist.

**Tech Stack:** Python 3 stdlib, SVG, `rsvg-convert` for PNG export with `cairosvg` fallback, Pillow for image dimension checks, `rg` for content validation.

---

## File Structure

- Create: `docs/prototypes/clawperch-sci-fi-v4/make_sci_fi_v4.py`
  - V4 SVG/PNG generator copied from V3 and updated for the double-layer interaction model.
- Create: `docs/prototypes/clawperch-sci-fi-v4/verify_sci_fi_v4.py`
  - Local verification script for expected files, Chinese V4 content markers, PNG dimensions, and stale V3 copy.
- Create: `docs/prototypes/clawperch-sci-fi-v4/README.md`
  - Chinese prototype documentation for V4 screens, click paths, and implementation notes.
- Generate: `docs/prototypes/clawperch-sci-fi-v4/*.svg`
  - V4 editable vector sources.
- Generate: `docs/prototypes/clawperch-sci-fi-v4/*.png`
  - V4 review-ready raster exports.
- Modify: `tasks/todo.md`
  - Track implementation progress and final review notes.

## Task 1: Add V4 Verification Harness

**Files:**
- Create: `docs/prototypes/clawperch-sci-fi-v4/verify_sci_fi_v4.py`
- Modify: `tasks/todo.md`

- [ ] **Step 1: Create the V4 prototype directory**

Run:

```bash
mkdir -p docs/prototypes/clawperch-sci-fi-v4
```

Expected: command exits with code `0`.

- [ ] **Step 2: Write the failing verification script**

Create `docs/prototypes/clawperch-sci-fi-v4/verify_sci_fi_v4.py` with this exact content:

```python
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent

EXPECTED_BASES = [
    "00-click-flow-map",
    "01-collapsed-perch",
    "02-mission-deck",
    "03-agent-inspector",
    "04-command-palette",
    "05-telemetry-logs",
    "06-queue-board",
    "07-settings",
    "08-alert-overlay",
    "storyboard",
]

REQUIRED_MARKERS = {
    "01-collapsed-perch.svg": ["巡检", "队列", "阻塞"],
    "02-mission-deck.svg": ["Mission Deck", "队列摘要", "进入队列"],
    "03-agent-inspector.svg": ["任务详情", "Queue Board", "Esc"],
    "04-command-palette.svg": ["发送给", "风险说明", "安全模板"],
    "05-telemetry-logs.svg": ["任务过滤", "最近事件", "复制摘要"],
    "06-queue-board.svg": ["Running", "Blocked", "Idle", "返回巡检"],
    "08-alert-overlay.svg": ["高优先级异常", "回到队列", "稍后处理"],
    "storyboard.svg": ["collapsed perch", "mission deck", "queue board"],
    "README.md": ["V4", "双层结构", "日常巡检", "任务队列"],
}

FORBIDDEN_MARKERS = [
    "Claim candidate A",
    "Select whether to claim Linux/RISC-V",
    "SCOUT BLOCKED",
]


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def assert_files_exist() -> None:
    missing = []
    for base in EXPECTED_BASES:
        for suffix in (".svg", ".png"):
            path = ROOT / f"{base}{suffix}"
            if not path.exists():
                missing.append(path.name)
    if not (ROOT / "README.md").exists():
        missing.append("README.md")
    if missing:
        raise AssertionError("Missing expected files: " + ", ".join(missing))


def assert_content_markers() -> None:
    for filename, markers in REQUIRED_MARKERS.items():
        content = read_text(ROOT / filename)
        missing = [marker for marker in markers if marker not in content]
        if missing:
            raise AssertionError(f"{filename} missing markers: {missing}")


def assert_no_stale_copy() -> None:
    for path in list(ROOT.glob("*.svg")) + [ROOT / "README.md"]:
        content = read_text(path)
        stale = [marker for marker in FORBIDDEN_MARKERS if marker in content]
        if stale:
            raise AssertionError(f"{path.name} contains stale V3 copy: {stale}")


def assert_png_dimensions() -> None:
    for base in EXPECTED_BASES:
        svg_path = ROOT / f"{base}.svg"
        png_path = ROOT / f"{base}.png"
        svg_text = read_text(svg_path)
        width_marker = 'width="'
        height_marker = 'height="'
        width = int(svg_text.split(width_marker, 1)[1].split('"', 1)[0])
        height = int(svg_text.split(height_marker, 1)[1].split('"', 1)[0])
        with Image.open(png_path) as image:
            if image.size != (width, height):
                raise AssertionError(
                    f"{png_path.name} has size {image.size}, expected {(width, height)}"
                )


def main() -> None:
    assert_files_exist()
    assert_content_markers()
    assert_no_stale_copy()
    assert_png_dimensions()
    print("V4 prototype verification passed")


if __name__ == "__main__":
    main()
```

- [ ] **Step 3: Run the verifier and confirm it fails for the right reason**

Run:

```bash
python3 docs/prototypes/clawperch-sci-fi-v4/verify_sci_fi_v4.py
```

Expected: fails with `AssertionError: Missing expected files:` because V4 assets do not exist yet.

- [ ] **Step 4: Update task tracking**

Append this line under `tasks/todo.md` `## Review`:

```markdown
- V4 implementation started with a verifier so asset generation can be checked after each screen pass.
```

- [ ] **Step 5: Commit**

Run:

```bash
git add docs/prototypes/clawperch-sci-fi-v4/verify_sci_fi_v4.py tasks/todo.md
git commit -m "test: add ClawPerch V4 prototype verifier"
```

Expected: commit succeeds.

## Task 2: Scaffold V4 Generator and Deterministic Asset Export

**Files:**
- Create: `docs/prototypes/clawperch-sci-fi-v4/make_sci_fi_v4.py`
- Generate: initial `docs/prototypes/clawperch-sci-fi-v4/*.svg`
- Generate: initial `docs/prototypes/clawperch-sci-fi-v4/*.png`
- Test: `docs/prototypes/clawperch-sci-fi-v4/verify_sci_fi_v4.py`

- [ ] **Step 1: Copy the V3 generator into the V4 directory**

Run:

```bash
cp docs/prototypes/clawperch-sci-fi-v3/make_sci_fi_v3.py docs/prototypes/clawperch-sci-fi-v4/make_sci_fi_v4.py
```

Expected: command exits with code `0`.

- [ ] **Step 2: Add PNG export helpers to the V4 generator**

In `docs/prototypes/clawperch-sci-fi-v4/make_sci_fi_v4.py`, add these imports below `from pathlib import Path`:

```python
import shutil
import subprocess
```

Then add this function above `def storyboard():`:

```python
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
```

Then change `storyboard()` so every SVG write also exports a PNG:

```python
for name, content in screens:
    svg_path = OUT / name
    svg_path.write_text(content, encoding="utf-8")
    export_png(svg_path)
```

After `storyboard.svg` is written, add:

```python
export_png(OUT / "storyboard.svg")
```

- [ ] **Step 3: Generate the initial V4 assets**

Run:

```bash
python3 docs/prototypes/clawperch-sci-fi-v4/make_sci_fi_v4.py
```

Expected: command exits with code `0` and creates SVG/PNG files in `docs/prototypes/clawperch-sci-fi-v4/`.

- [ ] **Step 4: Run verifier and confirm the expected content failure**

Run:

```bash
python3 docs/prototypes/clawperch-sci-fi-v4/verify_sci_fi_v4.py
```

Expected: fails with missing markers or stale V3 copy, because the generator still contains V3 interaction copy.

- [ ] **Step 5: Commit**

Run:

```bash
git add docs/prototypes/clawperch-sci-fi-v4
git commit -m "chore: scaffold ClawPerch V4 prototype generator"
```

Expected: commit succeeds.

## Task 3: Update L0/L1 Patrol Layer Screens

**Files:**
- Modify: `docs/prototypes/clawperch-sci-fi-v4/make_sci_fi_v4.py`
- Generate: `01-collapsed-perch.svg`, `01-collapsed-perch.png`, `02-mission-deck.svg`, `02-mission-deck.png`
- Test: `docs/prototypes/clawperch-sci-fi-v4/verify_sci_fi_v4.py`

- [ ] **Step 1: Update `collapsed()` for queue-aware patrol**

In `collapsed()`, replace the visible copy and status strip so the rendered SVG includes these exact Chinese labels:

```text
巡检
3 工作中 / 1 阻塞
队列 7
成本正常
```

Keep the compact pill shape, but add a small queue count cluster and make the amber pulse represent blocked or abnormal queue state.

- [ ] **Step 2: Update `metric_strip()` for V4 fleet summary**

In `metric_strip()`, replace V3 labels with:

```text
FLEET SUMMARY
3 running / 1 blocked / 2 idle
TOKENS
184K
BURN
$3.82
```

The row must remain a compact patrol summary and must not turn into a full task list.

- [ ] **Step 3: Update `expanded()` / Mission Deck to emphasize Queue Summary**

In `expanded()`, ensure the main panel includes:

```text
Mission Deck
队列摘要
进入队列
最近事件
健康
```

Make Queue Summary a primary click target near the lower half of the panel. Keep Holographic Agent Deck as a patrol visualization, but reduce nonessential glow and make the queue entry visually stronger than the old alert row.

- [ ] **Step 4: Regenerate V4 assets**

Run:

```bash
python3 docs/prototypes/clawperch-sci-fi-v4/make_sci_fi_v4.py
```

Expected: command exits with code `0`.

- [ ] **Step 5: Run focused content checks**

Run:

```bash
rg -n "巡检|队列摘要|进入队列|最近事件|健康" docs/prototypes/clawperch-sci-fi-v4/01-collapsed-perch.svg docs/prototypes/clawperch-sci-fi-v4/02-mission-deck.svg
```

Expected: all listed markers are found.

- [ ] **Step 6: Commit**

Run:

```bash
git add docs/prototypes/clawperch-sci-fi-v4
git commit -m "feat: update ClawPerch V4 patrol layer screens"
```

Expected: commit succeeds.

## Task 4: Update Queue Board and Agent Inspector Work Layer

**Files:**
- Modify: `docs/prototypes/clawperch-sci-fi-v4/make_sci_fi_v4.py`
- Generate: `03-agent-inspector.svg`, `03-agent-inspector.png`, `06-queue-board.svg`, `06-queue-board.png`
- Test: `docs/prototypes/clawperch-sci-fi-v4/verify_sci_fi_v4.py`

- [ ] **Step 1: Update `queue()` as the V4 work layer**

In `queue()`, replace the board copy and lane cards so the rendered SVG includes:

```text
Queue Board
Running
Blocked
Idle
返回巡检
任务队列
等待时长
推荐下一步
```

Use three lanes with distinct densities:

```text
Running: current progress, agent, latest event
Blocked: reason, wait time, recommended next step
Idle: available agent, capability, last completed task
```

- [ ] **Step 2: Update `agent_detail()` as a Queue Board drawer**

In `agent_detail()`, change the role from standalone agent detail page to right-side drawer opened from Queue Board. The rendered SVG must include:

```text
任务详情
Queue Board
Esc
运行计数
最近事件
返回队列
```

Keep `Resume`, `Logs`, and `Pause` actions, but make their labels contextual to the selected task.

- [ ] **Step 3: Regenerate assets**

Run:

```bash
python3 docs/prototypes/clawperch-sci-fi-v4/make_sci_fi_v4.py
```

Expected: command exits with code `0`.

- [ ] **Step 4: Run focused content checks**

Run:

```bash
rg -n "Queue Board|Running|Blocked|Idle|返回巡检|任务详情|返回队列|Esc" docs/prototypes/clawperch-sci-fi-v4/03-agent-inspector.svg docs/prototypes/clawperch-sci-fi-v4/06-queue-board.svg
```

Expected: all listed markers are found.

- [ ] **Step 5: Commit**

Run:

```bash
git add docs/prototypes/clawperch-sci-fi-v4
git commit -m "feat: update ClawPerch V4 queue work layer"
```

Expected: commit succeeds.

## Task 5: Update Command, Logs, Settings, Alert, and Flow Map

**Files:**
- Modify: `docs/prototypes/clawperch-sci-fi-v4/make_sci_fi_v4.py`
- Generate: `00-click-flow-map.svg`, `04-command-palette.svg`, `05-telemetry-logs.svg`, `07-settings.svg`, `08-alert-overlay.svg`, matching PNGs, and storyboard files
- Test: `docs/prototypes/clawperch-sci-fi-v4/verify_sci_fi_v4.py`

- [ ] **Step 1: Update `command_palette()` for task-scoped safe commands**

Ensure `04-command-palette.svg` includes:

```text
发送给
目标任务
风险说明
安全模板
取消
发送
```

The modal must show which agent receives the command and which task it applies to. Destructive actions remain hidden by default.

- [ ] **Step 2: Update `logs()` for task-filtered telemetry**

Ensure `05-telemetry-logs.svg` includes:

```text
任务过滤
最近事件
工具调用
复制摘要
回到队列
```

The drawer must read as a filtered log stream for the selected task, not a global terminal dump.

- [ ] **Step 3: Update `settings()` for queue/patrol behavior**

Ensure `07-settings.svg` includes:

```text
自动收起
仅异常弹出
隐私摘要
危险操作
测试连接
```

Keep connector health in the settings screen, but make desktop behavior and privacy settings clear.

- [ ] **Step 4: Update `alert_overlay()` as a secondary high-priority path**

Ensure `08-alert-overlay.svg` includes:

```text
高优先级异常
回到队列
稍后处理
查看原因
```

The overlay should route the user back to Queue Board instead of replacing the queue management flow.

- [ ] **Step 5: Update `flow_map()` for L0/L1/L2 navigation**

Ensure `00-click-flow-map.svg` includes:

```text
L0 常驻层
L1 巡检层
L2 工作层
Collapsed Perch
Mission Deck
Queue Board
Agent Inspector
Command Palette
Telemetry Logs
```

The flow map must show:

```text
Collapsed Perch -> Mission Deck -> Queue Board -> Agent Inspector
Queue Board -> Command Palette
Queue Board -> Telemetry Logs
Queue Board -> Mission Deck
```

- [ ] **Step 6: Regenerate and run the full verifier**

Run:

```bash
python3 docs/prototypes/clawperch-sci-fi-v4/make_sci_fi_v4.py
python3 docs/prototypes/clawperch-sci-fi-v4/verify_sci_fi_v4.py
```

Expected: verifier prints `V4 prototype verification passed`.

- [ ] **Step 7: Commit**

Run:

```bash
git add docs/prototypes/clawperch-sci-fi-v4
git commit -m "feat: complete ClawPerch V4 interaction screens"
```

Expected: commit succeeds.

## Task 6: Write V4 README and Final Review Notes

**Files:**
- Create/Modify: `docs/prototypes/clawperch-sci-fi-v4/README.md`
- Modify: `tasks/todo.md`
- Test: `docs/prototypes/clawperch-sci-fi-v4/verify_sci_fi_v4.py`

- [ ] **Step 1: Write the V4 README**

Create `docs/prototypes/clawperch-sci-fi-v4/README.md` with these sections:

```markdown
# ClawPerch Sci-Fi Desktop Widget Prototype V4

## 设计定位

## V4 核心变化

## 双层结构

## 原型图片

## 核心屏幕

## 主要用户旅程

## 交互模型

## 实现说明

## 验证方式
```

The README must explicitly explain:

```text
V4 focuses on 日常巡检 + 任务队列管理.
L0 Collapsed Perch is the always-on patrol state.
L1 Mission Deck is the patrol decision layer.
L2 Queue Board is the task work layer.
Agent Inspector, Command Palette, and Telemetry Logs stay scoped to the selected task.
```

- [ ] **Step 2: Add Mermaid interaction model**

In the README `## 交互模型` section, include this Mermaid diagram:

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

- [ ] **Step 3: Update task review notes**

Append this under `tasks/todo.md` `## Review`:

```markdown
- V4 prototype assets now have a dedicated sibling directory, verifier, generated SVG/PNG exports, and Chinese README.
- Final V4 pass keeps V3 visual direction but clarifies the L0/L1/L2 patrol-to-queue interaction model.
```

- [ ] **Step 4: Run full verification**

Run:

```bash
python3 docs/prototypes/clawperch-sci-fi-v4/make_sci_fi_v4.py
python3 docs/prototypes/clawperch-sci-fi-v4/verify_sci_fi_v4.py
rg -n "双层结构|日常巡检|任务队列|V4" docs/prototypes/clawperch-sci-fi-v4/README.md
```

Expected:

```text
V4 prototype verification passed
```

and `rg` prints matches from the README.

- [ ] **Step 5: Commit**

Run:

```bash
git add docs/prototypes/clawperch-sci-fi-v4 tasks/todo.md
git commit -m "docs: document ClawPerch V4 prototype"
```

Expected: commit succeeds.

## Task 7: Final Visual and Repository Verification

**Files:**
- Read: `docs/prototypes/clawperch-sci-fi-v4/storyboard.png`
- Read: `docs/prototypes/clawperch-sci-fi-v4/*.svg`
- Modify: `tasks/todo.md`

- [ ] **Step 1: Run the full deterministic verification suite**

Run:

```bash
python3 -m py_compile docs/prototypes/clawperch-sci-fi-v4/make_sci_fi_v4.py docs/prototypes/clawperch-sci-fi-v4/verify_sci_fi_v4.py
python3 docs/prototypes/clawperch-sci-fi-v4/make_sci_fi_v4.py
python3 docs/prototypes/clawperch-sci-fi-v4/verify_sci_fi_v4.py
```

Expected:

```text
V4 prototype verification passed
```

- [ ] **Step 2: Check generated asset inventory**

Run:

```bash
find docs/prototypes/clawperch-sci-fi-v4 -maxdepth 1 -type f | sort
```

Expected: output includes `README.md`, `make_sci_fi_v4.py`, `verify_sci_fi_v4.py`, 10 `.svg` files, and 10 `.png` files.

- [ ] **Step 3: Check for stale V3 copy in V4**

Run:

```bash
rg -n "Claim candidate A|Select whether to claim Linux/RISC-V|SCOUT BLOCKED" docs/prototypes/clawperch-sci-fi-v4 || true
```

Expected: no output.

- [ ] **Step 4: Review storyboard visually**

Open or inspect:

```text
docs/prototypes/clawperch-sci-fi-v4/storyboard.png
```

Confirm manually:

```text
Collapsed Perch reads as lightweight patrol.
Mission Deck reads as patrol decision layer.
Queue Board reads as the primary task work layer.
Agent Inspector appears scoped to Queue Board.
Command Palette and Telemetry Logs preserve task context.
```

- [ ] **Step 5: Update task tracking**

In `tasks/todo.md`, mark all V4 prototype implementation tasks as complete and append:

```markdown
- Final verification passed: generator compile, asset regeneration, content verifier, stale-copy scan, and visual storyboard review.
```

- [ ] **Step 6: Final commit**

Run:

```bash
git add docs/prototypes/clawperch-sci-fi-v4 tasks/todo.md
git commit -m "chore: verify ClawPerch V4 prototype assets"
```

Expected: commit succeeds.

## Self-Review Checklist

- Spec coverage: Tasks cover L0 Collapsed Perch, L1 Mission Deck, L2 Queue Board, Agent Inspector, Command Palette, Telemetry Logs, Settings, Alert Overlay, flow map, README, and verification.
- Scope control: The plan creates a prototype asset set only; it does not start desktop app implementation or connector/API work.
- File safety: V3 assets are preserved; V4 lives in a sibling directory.
- Verification: The plan uses a failing verifier first, then generator runs, content checks, PNG dimension checks, stale-copy scan, and visual storyboard review.
- Commit cadence: Each major screen group has a dedicated commit.
