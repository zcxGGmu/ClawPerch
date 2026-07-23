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
    "09-command-result",
    "10-agent-fleet",
    "storyboard",
]

REQUIRED_MARKERS = {
    "01-collapsed-perch.svg": ["巡检", "队列", "阻塞"],
    "02-mission-deck.svg": ["巡检面板", "队列摘要", "进入队列"],
    "03-agent-inspector.svg": ["任务详情", "任务队列", "Esc"],
    "04-command-palette.svg": ["命令面板", "发送给", "风险说明", "安全模板"],
    "05-telemetry-logs.svg": ["任务过滤", "最近事件", "工具调用", "复制摘要"],
    "06-queue-board.svg": ["运行中", "阻塞", "空闲", "返回巡检"],
    "08-alert-overlay.svg": ["高优先级异常", "回到队列", "稍后处理"],
    "09-command-result.svg": ["命令已发送", "恢复中", "撤回指令", "查看日志"],
    "10-agent-fleet.svg": ["Agent Fleet", "最后心跳", "当前任务", "Token / 成本", "Agent 详情"],
    "storyboard.svg": ["常驻巡检", "巡检面板", "任务队列", "Agent Fleet"],
    "README.md": ["V4", "双层结构", "日常巡检", "任务队列", "命令结果", "Agent Fleet"],
}

FORBIDDEN_MARKERS = [
    "Claim " + "candidate A",
    "Select whether to claim " + "Linux/RISC-V",
    "SCOUT " + "BLOCKED",
    "V4 focuses on",
    "FLEET SUMMARY",
    "DESKTOP SPACE",
    "Running / Blocked / Idle",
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
