from __future__ import annotations

import json
import os
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Mapping

from .sanitize import assert_no_privacy_probe


REQUIRED_PROVIDERS = ("openclaw", "codex", "localScanner", "logs")
FIXTURE_PROVIDER_KINDS = {
    "openclaw": "openclaw-fixture",
    "codex": "codex-fixture",
    "localScanner": "local-scanner-fixture",
    "logs": "logs-fixture",
}
REAL_PROVIDER_KINDS = {
    "openclaw": "openclaw-local-state",
    "codex": "codex-session-index",
    "localScanner": "local-scanner-readonly",
    "logs": "sanitized-evidence-log",
}


class SourceConfigError(Exception):
    pass


class ProviderReadError(Exception):
    def __init__(self, provider: str, message: str):
        self.provider = provider
        super().__init__(message)


@dataclass
class ProviderSource:
    name: str
    payload: Dict[str, Any]
    health_state: str = "healthy"
    health_reason: str = ""
    enabled: bool = True


def load_provider_sources(config_path: Path, mode: str = "fixture") -> Dict[str, ProviderSource]:
    config = load_source_config(config_path, mode=mode)
    providers = config["providers"]
    sources: Dict[str, ProviderSource] = {}

    for provider_name in REQUIRED_PROVIDERS:
        provider_config = providers[provider_name]
        if not provider_config.get("enabled", False):
            if mode == "fixture":
                raise SourceConfigError(f"provider {provider_name} must be enabled for fixture generation")
            sources[provider_name] = ProviderSource(
                name=provider_name,
                payload={},
                health_state="unknown",
                health_reason="provider disabled by source config",
                enabled=False,
            )
            continue

        simulate = provider_config.get("simulate")
        if simulate == "unexpected-error":
            raise ProviderReadError(provider_name, f"provider {provider_name} failed unexpectedly")

        payload = read_provider_payload(config_path, provider_name, provider_config)

        assert_no_privacy_probe(provider_name, payload)

        payload_health_state = payload.pop("_healthState", "")
        payload_health_reason = payload.pop("_healthReason", "")
        health_state = str(payload_health_state) if payload_health_state else "healthy"
        reason = str(payload_health_reason) if payload_health_reason else ""
        if simulate in {"degraded", "timeout"}:
            health_state = "degraded"
            reason = f"provider {provider_name} timeout simulated" if simulate == "timeout" else "fixture provider degraded for verification"
        sources[provider_name] = ProviderSource(
            name=provider_name,
            payload=payload,
            health_state=health_state,
            health_reason=reason,
            enabled=True,
        )

    return sources


def load_source_config(config_path: Path, mode: str = "fixture") -> Dict[str, Any]:
    try:
        config = json.loads(config_path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise SourceConfigError("source config file does not exist") from exc
    except json.JSONDecodeError as exc:
        raise SourceConfigError("source config must be valid JSON") from exc

    assert_no_privacy_probe("source-config", config)

    if not isinstance(config, dict) or not isinstance(config.get("providers"), dict):
        raise SourceConfigError("source config requires a providers object")

    providers = config["providers"]
    for provider_name in REQUIRED_PROVIDERS:
        provider_config = providers.get(provider_name)
        if not isinstance(provider_config, dict):
            raise SourceConfigError(f"source config missing provider {provider_name}")
        validate_provider_config(provider_name, provider_config, mode=mode)

    return config


def validate_provider_config(provider_name: str, provider_config: Mapping[str, Any], mode: str = "fixture") -> None:
    enabled = provider_config.get("enabled") is True
    if not enabled and mode == "fixture":
        raise SourceConfigError(f"provider {provider_name} must set enabled true")
    if not enabled:
        return
    kind = provider_config.get("kind")
    if not isinstance(kind, str) or not kind.strip():
        raise SourceConfigError(f"provider {provider_name} requires kind")
    if kind not in {FIXTURE_PROVIDER_KINDS[provider_name], REAL_PROVIDER_KINDS[provider_name]}:
        raise SourceConfigError(f"provider {provider_name} has unsupported kind")
    if kind == FIXTURE_PROVIDER_KINDS[provider_name] and not is_non_empty_string(provider_config.get("path")):
        raise SourceConfigError(f"provider {provider_name} requires path")
    if kind == "openclaw-local-state" and not is_non_empty_string(provider_config.get("rootPath")):
        raise SourceConfigError("provider openclaw requires rootPath")
    if kind == "codex-session-index" and not is_non_empty_string_list(provider_config.get("sessionRoots")):
        raise SourceConfigError("provider codex requires sessionRoots")
    if kind == "local-scanner-readonly":
        validate_local_scanner_config(provider_config)
    if kind == "sanitized-evidence-log":
        raise SourceConfigError(f"provider {provider_name} real reads are not enabled in this checkpoint")


def read_provider_payload(config_path: Path, provider_name: str, provider_config: Mapping[str, Any]) -> Dict[str, Any]:
    kind = provider_config.get("kind")
    if kind == "openclaw-local-state":
        return read_openclaw_local_state(config_path, provider_config)
    if kind == "codex-session-index":
        return read_codex_session_index(config_path, provider_config)
    if kind == "local-scanner-readonly":
        return read_local_scanner_readonly(config_path, provider_config)

    source_path = resolve_source_path(config_path, provider_config)
    try:
        payload = json.loads(source_path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise SourceConfigError(f"provider {provider_name} path does not exist") from exc
    except json.JSONDecodeError as exc:
        raise ProviderReadError(provider_name, f"provider {provider_name} returned malformed JSON") from exc

    if not isinstance(payload, dict):
        raise ProviderReadError(provider_name, f"provider {provider_name} returned non-object JSON")
    return payload


def read_openclaw_local_state(config_path: Path, provider_config: Mapping[str, Any]) -> Dict[str, Any]:
    root_path = resolve_openclaw_root(config_path, str(provider_config["rootPath"]))
    state_path = root_path / "agents.json"
    try:
        payload = json.loads(state_path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise SourceConfigError("provider openclaw state file does not exist") from exc
    except json.JSONDecodeError as exc:
        raise ProviderReadError("openclaw", "provider openclaw returned malformed JSON") from exc

    if not isinstance(payload, dict):
        raise ProviderReadError("openclaw", "provider openclaw returned non-object JSON")
    return payload


def read_codex_session_index(config_path: Path, provider_config: Mapping[str, Any]) -> Dict[str, Any]:
    session_roots = resolve_codex_session_roots(config_path, provider_config)
    combined: Dict[str, Any] = {
        "source": "codex",
        "updatedAt": "",
        "sessions": [],
    }

    for root_path in session_roots:
        sessions_path = root_path / "sessions.json"
        try:
            payload = json.loads(sessions_path.read_text(encoding="utf-8"))
        except FileNotFoundError as exc:
            raise SourceConfigError("provider codex session index file does not exist") from exc
        except json.JSONDecodeError as exc:
            raise ProviderReadError("codex", "provider codex returned malformed JSON") from exc

        if not isinstance(payload, dict):
            raise ProviderReadError("codex", "provider codex returned non-object JSON")
        assert_no_privacy_probe("codex", payload)
        sessions = payload.get("sessions")
        if not isinstance(sessions, list):
            raise ProviderReadError("codex", "provider codex sessions must be an array")

        if not combined["updatedAt"] and isinstance(payload.get("updatedAt"), str):
            combined["updatedAt"] = payload["updatedAt"]
        combined["sessions"].extend(sessions)

    return combined


def validate_local_scanner_config(provider_config: Mapping[str, Any]) -> None:
    if not is_non_empty_string_list(provider_config.get("allowlistedRoots")):
        raise SourceConfigError("provider localScanner requires allowlistedRoots")
    max_depth = provider_config.get("maxDepth")
    if not isinstance(max_depth, int) or not 1 <= max_depth <= 8:
        raise SourceConfigError("provider localScanner maxDepth must be between 1 and 8")
    max_files = provider_config.get("maxFiles")
    if not isinstance(max_files, int) or not 1 <= max_files <= 5000:
        raise SourceConfigError("provider localScanner maxFiles must be between 1 and 5000")
    if not is_string_list(provider_config.get("includeGlobs")):
        raise SourceConfigError("provider localScanner includeGlobs must be strings")
    if not is_string_list(provider_config.get("excludeGlobs")):
        raise SourceConfigError("provider localScanner excludeGlobs must be strings")


def read_local_scanner_readonly(config_path: Path, provider_config: Mapping[str, Any]) -> Dict[str, Any]:
    roots = resolve_local_scanner_roots(config_path, provider_config)
    max_depth = int(provider_config["maxDepth"])
    max_files = int(provider_config["maxFiles"])
    include_globs = [str(item) for item in provider_config.get("includeGlobs", ["**/*"])]
    exclude_globs = [str(item) for item in provider_config.get("excludeGlobs", [])]

    file_count = 0
    dir_count = 0
    budget_exceeded = False
    extensions: Counter[str] = Counter()

    for root_path in roots:
        for path in sorted(root_path.rglob("*")):
            rel_path = path.relative_to(root_path)
            rel_posix = rel_path.as_posix()
            if len(rel_path.parts) > max_depth:
                continue
            if matches_any(rel_posix, exclude_globs):
                if path.is_dir():
                    continue
                continue
            if path.is_symlink():
                target = path.resolve(strict=True)
                if not target.is_relative_to(root_path):
                    raise SourceConfigError("provider localScanner symlink must stay inside allowlisted root")
                continue
            if path.is_dir():
                dir_count += 1
                continue
            if not path.is_file():
                continue
            if not matches_any(rel_posix, include_globs):
                continue
            scan_file_privacy_probe(path)
            if file_count >= max_files:
                budget_exceeded = True
                continue
            file_count += 1
            extensions[path.suffix.lower() or "[none]"] += 1

    extension_summary = ",".join(f"{extension}:{count}" for extension, count in sorted(extensions.items()))
    reason = f"roots={len(roots)} dirs={dir_count} files={file_count} extensions={extension_summary}"
    if budget_exceeded:
        reason = f"{reason} maxFiles={max_files} budget-exceeded"

    return {
        "source": "local-scanner",
        "providerKind": "local-scanner-readonly",
        "updatedAt": "",
        "workspacePath": ",".join(root.name for root in roots),
        "processes": [],
        "metadataSummary": {
            "rootCount": len(roots),
            "directoryCount": dir_count,
            "fileCount": file_count,
            "extensions": dict(sorted(extensions.items())),
            "maxDepth": max_depth,
            "maxFiles": max_files,
            "budgetExceeded": budget_exceeded,
        },
        "_healthState": "degraded" if budget_exceeded else "healthy",
        "_healthReason": reason,
    }


def resolve_source_path(config_path: Path, provider_config: Mapping[str, Any]) -> Path:
    raw_path = Path(str(provider_config["path"]))
    if raw_path.is_absolute():
        return raw_path
    return (config_path.parent / raw_path).resolve()


def resolve_openclaw_root(config_path: Path, raw_root_path: str) -> Path:
    raw_path = Path(raw_root_path)
    config_dir = config_path.parent.resolve()
    candidate = raw_path if raw_path.is_absolute() else config_dir / raw_path
    if candidate.is_symlink():
        raise SourceConfigError("provider openclaw rootPath must not be a symlink")

    try:
        root_path = candidate.resolve(strict=True)
    except FileNotFoundError as exc:
        raise SourceConfigError("provider openclaw rootPath does not exist") from exc

    if not root_path.is_dir():
        raise SourceConfigError("provider openclaw rootPath must be a directory")
    if not raw_path.is_absolute() and not root_path.is_relative_to(config_dir):
        raise SourceConfigError("provider openclaw relative rootPath must stay inside source config directory")
    reject_broad_root(root_path)
    return root_path


def resolve_codex_session_roots(config_path: Path, provider_config: Mapping[str, Any]) -> list[Path]:
    roots = provider_config.get("sessionRoots")
    if not isinstance(roots, list) or not roots:
        raise SourceConfigError("provider codex requires sessionRoots")

    resolved_roots: list[Path] = []
    for raw_root in roots:
        if not is_non_empty_string(raw_root):
            raise SourceConfigError("provider codex sessionRoots must be non-empty strings")
        resolved_roots.append(resolve_codex_session_root(config_path, str(raw_root)))
    return resolved_roots


def resolve_codex_session_root(config_path: Path, raw_root_path: str) -> Path:
    raw_path = Path(raw_root_path)
    config_dir = config_path.parent.resolve()
    candidate = raw_path if raw_path.is_absolute() else config_dir / raw_path
    if candidate.is_symlink():
        raise SourceConfigError("provider codex sessionRoot must not be a symlink")

    try:
        root_path = candidate.resolve(strict=True)
    except FileNotFoundError as exc:
        raise SourceConfigError("provider codex sessionRoot does not exist") from exc

    if not root_path.is_dir():
        raise SourceConfigError("provider codex sessionRoot must be a directory")
    if not raw_path.is_absolute() and not root_path.is_relative_to(config_dir):
        raise SourceConfigError("provider codex relative sessionRoot must stay inside source config directory")
    reject_broad_root(root_path)
    return root_path


def resolve_local_scanner_roots(config_path: Path, provider_config: Mapping[str, Any]) -> list[Path]:
    roots = provider_config.get("allowlistedRoots")
    if not isinstance(roots, list) or not roots:
        raise SourceConfigError("provider localScanner requires allowlistedRoots")

    resolved_roots: list[Path] = []
    for raw_root in roots:
        if not is_non_empty_string(raw_root):
            raise SourceConfigError("provider localScanner allowlistedRoots must be non-empty strings")
        resolved_roots.append(resolve_local_scanner_root(config_path, str(raw_root)))
    return resolved_roots


def resolve_local_scanner_root(config_path: Path, raw_root_path: str) -> Path:
    raw_path = Path(raw_root_path)
    config_dir = config_path.parent.resolve()
    candidate = raw_path if raw_path.is_absolute() else config_dir / raw_path
    if candidate.is_symlink():
        raise SourceConfigError("provider localScanner allowlistedRoot must not be a symlink")

    try:
        root_path = candidate.resolve(strict=True)
    except FileNotFoundError as exc:
        raise SourceConfigError("provider localScanner allowlistedRoot does not exist") from exc

    if not root_path.is_dir():
        raise SourceConfigError("provider localScanner allowlistedRoot must be a directory")
    if not raw_path.is_absolute() and not root_path.is_relative_to(config_dir):
        raise SourceConfigError("provider localScanner relative allowlistedRoot must stay inside source config directory")
    reject_broad_root(root_path)
    return root_path


def matches_any(rel_posix: str, patterns: list[str]) -> bool:
    if not patterns:
        return False
    rel_path = Path(rel_posix)
    return any(matches_pattern(rel_path, rel_posix, pattern) for pattern in patterns)


def matches_pattern(rel_path: Path, rel_posix: str, pattern: str) -> bool:
    if pattern in {"*", "**/*"}:
        return True
    if rel_path.match(pattern):
        return True
    if pattern.startswith("**/") and rel_path.match(pattern[3:]):
        return True
    if pattern.endswith("/**") and (rel_posix == pattern[:-3] or rel_posix.startswith(f"{pattern[:-3]}/")):
        return True
    return False


def scan_file_privacy_probe(path: Path) -> None:
    if path.stat().st_size > 64 * 1024:
        return
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return
    assert_no_privacy_probe("localScanner", {"contentSample": text})


def reject_broad_root(path: Path) -> None:
    if path.parent == path:
        raise SourceConfigError("provider rootPath must not be filesystem root")

    home = os.environ.get("HOME")
    if home:
        try:
            if path == Path(home).resolve():
                raise SourceConfigError("provider rootPath must not be the home directory")
        except FileNotFoundError:
            return


def is_non_empty_string(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def is_non_empty_string_list(value: Any) -> bool:
    return isinstance(value, list) and bool(value) and all(is_non_empty_string(item) for item in value)


def is_string_list(value: Any) -> bool:
    return isinstance(value, list) and all(isinstance(item, str) for item in value)
