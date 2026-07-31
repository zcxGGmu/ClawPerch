#!/usr/bin/env python3
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path
from typing import Iterable

ROOT = Path(__file__).resolve().parents[1]
DESKTOP_DIR = ROOT / "apps" / "desktop"
TAURI_DIR = DESKTOP_DIR / "src-tauri"
TAURI_CONF = TAURI_DIR / "tauri.conf.json"
QA_DOC = ROOT / "docs" / "release" / "clawperch-v5-mvp-qa.md"
RELEASE_NOTES = ROOT / "docs" / "release" / "clawperch-v5-mvp-release-notes.md"
MACOS_APP = TAURI_DIR / "target" / "debug" / "bundle" / "macos" / "ClawPerch.app"
MACOS_INFO_PLIST = MACOS_APP / "Contents" / "Info.plist"
MACOS_RESOURCES = MACOS_APP / "Contents" / "Resources"
LINUX_BUNDLE_DIR = TAURI_DIR / "target" / "debug" / "bundle"
WINDOWS_EXE = TAURI_DIR / "target" / "debug" / "clawperch-desktop.exe"

REQUIRED_QA_MARKERS = [
    "launch packaged app",
    "confirm fixture mode badge",
    "manual refresh",
    "switch filters/search",
    "select Agent and expand row",
    "verify selected hidden-detail warning",
    "preview safe command",
    "attempt guarded command and confirm block",
    "change refresh interval and restart app",
    "scan visible UI for forbidden markers",
]

REQUIRED_RELEASE_MARKERS = [
    "ClawPerch V5 MVP",
    "fixture",
    "local-readonly",
    "local-guarded",
    "Runtime Snapshot",
    "Command Broker",
    "SQLite",
    "sensitive-marker",
    "not included",
]


def run(command: list[str]) -> None:
    print(f"$ {' '.join(command)}", flush=True)
    subprocess.run(command, cwd=ROOT, check=True)


def read_text(path: Path) -> str:
    if not path.is_file():
        raise AssertionError(f"Missing required release file: {path.relative_to(ROOT)}")
    return path.read_text(encoding="utf-8")


def require_markers(path: Path, markers: Iterable[str]) -> None:
    content = read_text(path)
    missing = [marker for marker in markers if marker not in content]
    if missing:
        raise AssertionError(
            f"{path.relative_to(ROOT)} is missing release markers: {', '.join(missing)}"
        )


def verify_release_docs() -> None:
    require_markers(QA_DOC, REQUIRED_QA_MARKERS)
    require_markers(RELEASE_NOTES, REQUIRED_RELEASE_MARKERS)


def verify_tauri_metadata() -> None:
    config = json.loads(TAURI_CONF.read_text(encoding="utf-8"))
    bundle = config.get("bundle", {})

    expected = {
        "productName": "ClawPerch",
        "version": "0.1.0",
        "identifier": "com.clawperch.desktop",
    }
    for key, value in expected.items():
        if config.get(key) != value:
            raise AssertionError(f"tauri.conf.json {key} must be {value!r}")

    if not bundle.get("active"):
        raise AssertionError("tauri.conf.json bundle.active must be true for RC smoke")

    targets = bundle.get("targets")
    if targets != ["app"]:
        raise AssertionError("tauri.conf.json bundle.targets must be ['app'] for local RC smoke")

    icons = bundle.get("icon")
    if not icons or "icons/icon.png" not in icons:
        raise AssertionError("tauri.conf.json bundle.icon must include icons/icon.png")

    for key in ("category", "shortDescription", "longDescription"):
        if not bundle.get(key):
            raise AssertionError(f"tauri.conf.json bundle.{key} must be present")


def verify_root_scripts() -> None:
    package_json = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))
    scripts = package_json.get("scripts", {})
    if scripts.get("verify:v5-release") != "python3 scripts/verify_v5_release_candidate.py":
        raise AssertionError("package.json must expose verify:v5-release")


def verify_packaged_artifact() -> None:
    if sys.platform == "darwin":
        if not (MACOS_APP / "Contents" / "MacOS" / "clawperch-desktop").is_file():
            raise AssertionError(f"Missing packaged macOS app: {MACOS_APP.relative_to(ROOT)}")
        return

    if sys.platform.startswith("win"):
        if not WINDOWS_EXE.is_file():
            raise AssertionError(f"Missing packaged Windows executable: {WINDOWS_EXE.relative_to(ROOT)}")
        return

    if not LINUX_BUNDLE_DIR.exists():
        raise AssertionError(f"Missing Linux bundle directory: {LINUX_BUNDLE_DIR.relative_to(ROOT)}")


def smoke_launch_packaged_app() -> None:
    if os.environ.get("CLAWPERCH_SKIP_APP_LAUNCH_SMOKE") == "1":
        print("Skipping packaged app launch smoke because CLAWPERCH_SKIP_APP_LAUNCH_SMOKE=1.")
        return

    if sys.platform != "darwin":
        print("Packaged app launch smoke is only automated on macOS; artifact smoke already passed.")
        return

    subprocess.run(["open", "-n", str(MACOS_APP)], cwd=ROOT, check=True)
    time.sleep(3)
    process = subprocess.run(
        ["pgrep", "-fl", "clawperch-desktop"],
        cwd=ROOT,
        capture_output=True,
        check=False,
        text=True,
    )
    if process.returncode != 0:
        raise AssertionError("Packaged app launch smoke failed: clawperch-desktop process not found")

    print(process.stdout.strip(), flush=True)
    subprocess.run(["osascript", "-e", 'tell application "ClawPerch" to quit'], cwd=ROOT, check=False)
    time.sleep(1)
    subprocess.run(["pkill", "-f", "clawperch-desktop"], cwd=ROOT, check=False)


def verify_tooling_available() -> None:
    for tool in ("pnpm", "cargo", "python3"):
        if shutil.which(tool) is None:
            raise AssertionError(f"Required tool is not available on PATH: {tool}")


def main() -> int:
    verify_tooling_available()
    verify_release_docs()
    verify_tauri_metadata()
    verify_root_scripts()

    run(["pnpm", "install", "--frozen-lockfile"])
    run(["pnpm", "audit", "--prod", "--audit-level", "high"])
    run(["pnpm", "verify:v5-local"])
    run(["python3", "-m", "pytest", "packages/runtime-adapter/py/tests", "-q"])
    run(["cargo", "test", "--manifest-path", "apps/desktop/src-tauri/Cargo.toml"])
    run(["cargo", "clippy", "--manifest-path", "apps/desktop/src-tauri/Cargo.toml", "--", "-D", "warnings"])
    run(["pnpm", "--filter", "@clawperch/desktop", "tauri", "build", "--debug", "--ci"])
    verify_packaged_artifact()
    smoke_launch_packaged_app()
    run(
        [
            "python3",
            "scripts/verify_sensitive_markers.py",
            "apps/desktop/e2e/.artifacts",
            "apps/desktop/dist",
            "apps/desktop/src-tauri/tests/.artifacts/storage",
            "apps/desktop/src-tauri/tests/.artifacts/command-broker",
            "apps/desktop/src-tauri/target/debug/bundle/macos/ClawPerch.app/Contents/Info.plist",
            "apps/desktop/src-tauri/target/debug/bundle/macos/ClawPerch.app/Contents/Resources",
            "packages/runtime-adapter/fixtures",
            "packages/runtime-adapter/py/tests/.artifacts",
        ]
    )
    run(["git", "diff", "--check"])
    print("V5 release candidate verification passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
