#!/usr/bin/env python3
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GUIDANCE_DOC = ROOT / "docs" / "operations" / "clawperch-v5-real-source-provider-guidance.md"
README_DOC = ROOT / "README.md"

REQUIRED_SECTIONS = [
    "# ClawPerch V5 Real Source Provider Guidance",
    "## Scope and Safety Baseline",
    "## OpenClaw Local State Provider",
    "## Codex Session Index Provider",
    "## Local Scanner Read-Only Provider",
    "## Source Health and Error States",
    "## Verification Gate",
    "## Deferred Scope",
]

REQUIRED_TOKENS = [
    "openclaw-local-state",
    "rootPath",
    "agents.json",
    "codex-session-index",
    "sessionRoots",
    "sessions.json",
    "local-scanner-readonly",
    "allowlistedRoots",
    "maxDepth",
    "maxFiles",
    "includeGlobs",
    "excludeGlobs",
    "fixture mode deterministic",
    "real providers disabled by default",
    "local scanner allowlist-only",
    "metadata/summaries-only",
    "dangerous commands remain blocked",
    "degraded",
    "offline",
    "unknown",
    "PrivacyBlocked",
    "SourceConfigInvalid",
    "SourceDegraded",
    "python3 -m pytest packages/runtime-adapter/py/tests -q",
    "pnpm validate:runtime-fixtures",
    "python3 scripts/verify_sensitive_markers.py",
    "cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml --test command_broker",
]

FORBIDDEN_TOKENS = [
    "RAW_PROMPT_SHOULD_NOT_LEAK",
    "SECRET_VALUE_SHOULD_NOT_LEAK",
    "API_KEY_SHOULD_NOT_LEAK",
    "FULL_COMMAND_SHOULD_NOT_LEAK",
    "FULL_LOG_BODY_SHOULD_NOT_LEAK",
    "UNAUTHORIZED_FILE_CONTENT_SHOULD_NOT_LEAK",
    "/Users/",
    "/home/",
    "sk-",
]


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def require_file(path: Path, failures: list[str]) -> str:
    if not path.is_file():
        failures.append(f"Missing required file: {path.relative_to(ROOT)}")
        return ""
    return read_text(path)


def require_tokens(label: str, content: str, tokens: list[str], failures: list[str]) -> None:
    for token in tokens:
        if token not in content:
            failures.append(f"{label}: missing required text `{token}`")


def reject_tokens(label: str, content: str, tokens: list[str], failures: list[str]) -> None:
    for token in tokens:
        if token in content:
            failures.append(f"{label}: contains forbidden sensitive text `{token}`")


def main() -> int:
    failures: list[str] = []
    guidance = require_file(GUIDANCE_DOC, failures)
    readme = require_file(README_DOC, failures)

    if guidance:
        require_tokens("provider guidance", guidance, REQUIRED_SECTIONS, failures)
        require_tokens("provider guidance", guidance, REQUIRED_TOKENS, failures)
        reject_tokens("provider guidance", guidance, FORBIDDEN_TOKENS, failures)

    if readme and "docs/operations/clawperch-v5-real-source-provider-guidance.md" not in readme:
        failures.append("README.md: missing link to provider source guidance")

    if failures:
        print("Provider source guidance verification failed:")
        for failure in failures:
            print(f"- {failure}")
        return 1

    print("Provider source guidance verification passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
