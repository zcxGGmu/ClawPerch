#!/usr/bin/env python3
from __future__ import annotations

import struct
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ARTIFACT_ROOT = ROOT / "apps" / "desktop" / "e2e" / ".artifacts"

REQUIRED_DOM_ARTIFACTS = [
    "fixture-base.html",
    "command-preview.html",
    "guarded-command-blocked.html",
    "settings-persisted.html",
    "filtered-detail-preserved.html",
]

REQUIRED_SCREENSHOTS = [
    "fixture-base.png",
    "agent-density-50.png",
    "command-preview.png",
    "guarded-command-blocked.png",
    "settings-persisted.png",
]


def run(command: list[str]) -> None:
    print(f"$ {' '.join(command)}", flush=True)
    subprocess.run(command, cwd=ROOT, check=True)


def verify_dom_artifacts() -> None:
    dom_root = ARTIFACT_ROOT / "dom"
    missing = [name for name in REQUIRED_DOM_ARTIFACTS if not (dom_root / name).is_file()]

    if missing:
        raise AssertionError(f"Missing DOM artifacts: {', '.join(missing)}")


def verify_png(path: Path) -> None:
    data = path.read_bytes()

    if len(data) < 33 or data[:8] != b"\x89PNG\r\n\x1a\n":
        raise AssertionError(f"{path} is not a valid PNG")

    width, height = struct.unpack(">II", data[16:24])

    if width < 800 or height < 600:
        raise AssertionError(f"{path} dimensions are too small: {width}x{height}")

    if len(data) < 20_000:
        raise AssertionError(f"{path} appears blank or truncated: {len(data)} bytes")


def verify_screenshot_artifacts() -> None:
    screenshot_root = ARTIFACT_ROOT / "screenshots"
    missing = [name for name in REQUIRED_SCREENSHOTS if not (screenshot_root / name).is_file()]

    if missing:
        raise AssertionError(f"Missing screenshot artifacts: {', '.join(missing)}")

    for name in REQUIRED_SCREENSHOTS:
        verify_png(screenshot_root / name)


def main() -> int:
    run(["pnpm", "--filter", "@clawperch/desktop", "test:e2e"])
    verify_dom_artifacts()
    verify_screenshot_artifacts()
    run(["pnpm", "build"])
    run(["python3", "scripts/verify_sensitive_markers.py"])
    run(["pnpm", "test"])
    run(["pnpm", "typecheck"])
    run(["git", "diff", "--check"])
    print("V5 local verification passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
