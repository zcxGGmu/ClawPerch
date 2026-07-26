#!/usr/bin/env python3
from __future__ import annotations

import json
import subprocess
from pathlib import Path
from typing import Iterable

ROOT = Path(__file__).resolve().parents[1]

PACKAGE_JSON = ROOT / "package.json"
SOURCE_CONFIG_SERVICE = ROOT / "apps" / "desktop" / "src" / "services" / "sourceConfigService.ts"
FIXTURE_SOURCE_CONFIG = ROOT / "packages" / "runtime-adapter" / "fixtures" / "source-config.fixture.json"
GUIDANCE_DOC = ROOT / "docs" / "operations" / "clawperch-v5-real-source-provider-guidance.md"

LEAK_SCAN_ROOTS = [
    GUIDANCE_DOC,
    ROOT / "apps" / "desktop" / "e2e" / ".artifacts",
    ROOT / "apps" / "desktop" / "dist",
    ROOT / "apps" / "desktop" / "src-tauri" / "tests" / ".artifacts" / "storage",
    ROOT / "apps" / "desktop" / "src-tauri" / "tests" / ".artifacts" / "command-broker",
    ROOT / "packages" / "runtime-adapter" / "fixtures",
    ROOT / "packages" / "runtime-adapter" / "py" / "tests" / ".artifacts",
]

FORBIDDEN_LEAK_MARKERS = [
    b"RAW_PROMPT_SHOULD_NOT_LEAK",
    b"SECRET_VALUE_SHOULD_NOT_LEAK",
    b"API_KEY_SHOULD_NOT_LEAK",
    b"FULL_COMMAND_SHOULD_NOT_LEAK",
    b"FULL_LOG_BODY_SHOULD_NOT_LEAK",
    b"UNAUTHORIZED_FILE_CONTENT_SHOULD_NOT_LEAK",
    b'"rawPrompt"',
    b'"fullCommand"',
    b'"fullLogBody"',
    b'"sessionTranscript"',
    b'"terminalSnippet"',
    b'"toolInput"',
    b"/Users/",
    b"/home/",
    b"BEGIN PRIVATE KEY",
    b"OPENAI_API_KEY",
    b"ANTHROPIC_API_KEY",
]

REQUIRED_GUIDANCE_TOKENS = [
    "fixture mode deterministic",
    "real providers disabled by default",
    "local scanner allowlist-only",
    "metadata/summaries-only",
    "dangerous commands remain blocked",
    "Logs ingestion is not enabled by this checkpoint.",
    "Local-guarded mutations are not enabled by this checkpoint.",
]

COMMANDS = [
    ("provider guidance", ["pnpm", "verify:source-guidance"]),
    ("adapter provider privacy and fixture determinism", ["python3", "-m", "pytest", "packages/runtime-adapter/py/tests", "-q"]),
    ("runtime fixture validation", ["pnpm", "validate:runtime-fixtures"]),
    (
        "source health history",
        ["cargo", "test", "--manifest-path", "apps/desktop/src-tauri/Cargo.toml", "--test", "source_health_history"],
    ),
    (
        "desktop source and command surfaces",
        [
            "pnpm",
            "--filter",
            "@clawperch/desktop",
            "test",
            "--",
            "--run",
            "sourceHealthService",
            "controlPlane",
            "SettingsPanel",
            "sourceConfigService",
            "commandService",
            "CommandPreviewDialog",
            "CommandDock",
        ],
    ),
    ("Playwright fixture journeys", ["pnpm", "--filter", "@clawperch/desktop", "test:e2e"]),
    ("desktop production build for marker scan", ["pnpm", "--filter", "@clawperch/desktop", "build"]),
    (
        "Command Broker dangerous-block regression",
        ["cargo", "test", "--manifest-path", "apps/desktop/src-tauri/Cargo.toml", "--test", "command_broker"],
    ),
    ("sensitive marker scan", ["python3", "scripts/verify_sensitive_markers.py"]),
    ("whitespace check", ["git", "diff", "--check"]),
]


def run(command: list[str]) -> None:
    print(f"$ {' '.join(command)}", flush=True)
    subprocess.run(command, cwd=ROOT, check=True)


def read_text(path: Path) -> str:
    if not path.is_file():
        raise AssertionError(f"Missing required file: {path.relative_to(ROOT)}")
    return path.read_text(encoding="utf-8")


def iter_files(root: Path) -> Iterable[Path]:
    if root.is_file():
        yield root
        return

    if not root.exists():
        return

    for path in root.rglob("*"):
        if path.is_file():
            yield path


def verify_root_script() -> None:
    package_json = json.loads(read_text(PACKAGE_JSON))
    expected = "python3 scripts/verify_phase8_real_source_release_gate.py"
    actual = package_json.get("scripts", {}).get("verify:phase8-release-gate")
    if actual != expected:
        raise AssertionError("package.json must expose verify:phase8-release-gate")


def verify_source_defaults() -> None:
    source = read_text(SOURCE_CONFIG_SERVICE)
    required_tokens = [
        "export const DEFAULT_SOURCE_CONFIG",
        'mode: "local-readonly"',
        'privacy: "strict"',
        'kind: "openclaw-local-state"',
        'rootPath: ""',
        'kind: "codex-session-index"',
        "sessionRoots: []",
        'kind: "local-scanner-readonly"',
        "allowlistedRoots: []",
        "maxDepth: 4",
        "maxFiles: 500",
        'kind: "sanitized-evidence-log"',
    ]
    missing = [token for token in required_tokens if token not in source]
    if missing:
        raise AssertionError(f"DEFAULT_SOURCE_CONFIG is missing release-gate tokens: {', '.join(missing)}")

    if source.count("enabled: false") < 4:
        raise AssertionError("DEFAULT_SOURCE_CONFIG must keep every real provider disabled by default")


def verify_fixture_source_config() -> None:
    fixture_config = json.loads(read_text(FIXTURE_SOURCE_CONFIG))
    expected_fixture_kinds = {
        "openclaw": "openclaw-fixture",
        "codex": "codex-fixture",
        "localScanner": "local-scanner-fixture",
        "logs": "logs-fixture",
    }
    providers = fixture_config.get("providers", {})
    for provider, expected_kind in expected_fixture_kinds.items():
        config = providers.get(provider)
        if not isinstance(config, dict):
            raise AssertionError(f"fixture source config is missing provider {provider}")
        if config.get("kind") != expected_kind:
            raise AssertionError(f"fixture provider {provider} must use {expected_kind}")
        if config.get("enabled") is not True:
            raise AssertionError(f"fixture provider {provider} must stay enabled for deterministic fixtures")


def verify_guidance_tokens() -> None:
    guidance = read_text(GUIDANCE_DOC)
    missing = [token for token in REQUIRED_GUIDANCE_TOKENS if token not in guidance]
    if missing:
        raise AssertionError(f"provider guidance is missing release-gate tokens: {', '.join(missing)}")


def verify_no_raw_leaks() -> None:
    failures: list[str] = []
    scanned = 0

    for root in LEAK_SCAN_ROOTS:
        for path in iter_files(root):
            scanned += 1
            content = path.read_bytes()
            for marker in FORBIDDEN_LEAK_MARKERS:
                if marker in content:
                    failures.append(f"{path.relative_to(ROOT)} contains {marker.decode('ascii', errors='replace')}")

    if failures:
        raise AssertionError("Raw leak scan failed:\n- " + "\n- ".join(failures))

    print(f"Phase 8 raw leak scan passed: {scanned} files scanned.")


def main() -> int:
    verify_root_script()
    verify_source_defaults()
    verify_fixture_source_config()
    verify_guidance_tokens()

    for _label, command in COMMANDS:
        run(command)

    verify_no_raw_leaks()
    print("Phase 8 real-source release gate passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
