#!/usr/bin/env python3
from __future__ import annotations

import sys
from pathlib import Path

FORBIDDEN_MARKERS = [
    b"RAW_PROMPT_SHOULD_NOT_LEAK",
    b"SECRET_VALUE_SHOULD_NOT_LEAK",
    b"API_KEY_SHOULD_NOT_LEAK",
    b"FULL_COMMAND_SHOULD_NOT_LEAK",
    b"FULL_LOG_BODY_SHOULD_NOT_LEAK",
    b"UNAUTHORIZED_FILE_CONTENT_SHOULD_NOT_LEAK",
]

DEFAULT_ROOTS = [
    Path("apps/desktop/e2e/.artifacts"),
    Path("apps/desktop/dist"),
    Path("apps/desktop/src-tauri/tests/.artifacts/storage"),
    Path("apps/desktop/src-tauri/tests/.artifacts/command-broker"),
    Path("packages/runtime-adapter/fixtures"),
    Path("packages/runtime-adapter/py/tests/.artifacts"),
]


def iter_files(root: Path):
    if root.is_file():
        yield root
        return

    if not root.exists():
        return

    for path in root.rglob("*"):
        if path.is_file():
            yield path


def main() -> int:
    roots = [Path(arg) for arg in sys.argv[1:]] or DEFAULT_ROOTS
    scanned = 0
    failures: list[str] = []

    for root in roots:
        for path in iter_files(root):
            scanned += 1
            content = path.read_bytes()
            for marker in FORBIDDEN_MARKERS:
                if marker in content:
                    failures.append(f"{path}: contains {marker.decode('ascii')}")

    if failures:
        print("Sensitive marker scan failed:")
        for failure in failures:
            print(f"- {failure}")
        return 1

    print(f"Sensitive marker scan passed: {scanned} files scanned.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
