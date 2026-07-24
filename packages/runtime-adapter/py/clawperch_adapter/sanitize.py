from __future__ import annotations

from typing import Any, Iterable, List


FORBIDDEN_KEYS = {
    "rawprompt",
    "secret",
    "apikey",
    "api_key",
    "fullcommand",
    "fulllogbody",
    "filecontent",
    "unauthorizedfilecontent",
}

FORBIDDEN_MARKERS = [
    "RAW_PROMPT_SHOULD_NOT_LEAK",
    "SECRET_VALUE_SHOULD_NOT_LEAK",
    "API_KEY_SHOULD_NOT_LEAK",
    "FULL_COMMAND_SHOULD_NOT_LEAK",
    "FULL_LOG_BODY_SHOULD_NOT_LEAK",
    "UNAUTHORIZED_FILE_CONTENT_SHOULD_NOT_LEAK",
    "example-redacted-token",
    "secret=",
    "api_key",
]


class PrivacyBlockedError(Exception):
    def __init__(self, provider: str, reasons: Iterable[str]):
        self.provider = provider
        self.reasons = list(reasons)
        super().__init__(f"PrivacyBlocked: {provider} payload contains blocked fields")


def assert_no_privacy_probe(provider: str, payload: Any) -> None:
    findings: List[str] = []
    scan_for_privacy_findings(payload, findings)
    if findings:
        raise PrivacyBlockedError(provider, sorted(set(findings)))


def scan_for_privacy_findings(value: Any, findings: List[str]) -> None:
    if isinstance(value, dict):
        for key, item in value.items():
            normalized = normalize_key(str(key))
            if normalized in FORBIDDEN_KEYS:
                findings.append(f"blocked key: {key}")
            scan_for_privacy_findings(item, findings)
        return

    if isinstance(value, list):
        for item in value:
            scan_for_privacy_findings(item, findings)
        return

    if isinstance(value, str):
        for marker in FORBIDDEN_MARKERS:
            if marker in value:
                findings.append(f"blocked marker: {marker}")


def sanitize_message(message: str) -> str:
    sanitized = message
    for marker in FORBIDDEN_MARKERS:
        sanitized = sanitized.replace(marker, "[redacted]")
    return sanitized[:240]


def assert_sanitized_output(value: Any) -> None:
    findings: List[str] = []
    scan_for_privacy_findings(value, findings)
    if findings:
        raise PrivacyBlockedError("adapter-output", sorted(set(findings)))


def normalize_key(key: str) -> str:
    return key.replace("-", "").replace("_", "").lower()
