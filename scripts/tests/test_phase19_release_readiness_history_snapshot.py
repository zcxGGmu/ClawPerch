from __future__ import annotations

import importlib.util
import json
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
VERIFIER = ROOT / "scripts" / "verify_phase19_release_readiness_history_snapshot.py"
GENERATOR = ROOT / "scripts" / "generate_phase18_release_readiness_metadata.py"
HISTORY = ROOT / "docs" / "release" / "clawperch-v5-release-readiness-history.json"
README = ROOT / "README.md"


def load_verifier_module():
    spec = importlib.util.spec_from_file_location("phase19_verifier", VERIFIER)
    assert spec is not None
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def test_phase19_release_readiness_history_snapshot_runs() -> None:
    completed = subprocess.run(
        ["python3", str(VERIFIER)],
        cwd=ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )

    assert completed.returncode == 0, completed.stdout + completed.stderr


def test_phase18_metadata_check_does_not_require_phase19_history_file() -> None:
    backup = HISTORY.with_suffix(".json.phase19-test-backup")
    HISTORY.rename(backup)
    try:
        completed = subprocess.run(
            ["python3", str(GENERATOR), "--check"],
            cwd=ROOT,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )
    finally:
        backup.rename(HISTORY)

    assert completed.returncode == 0, completed.stdout + completed.stderr


def test_phase19_verifier_rejects_corrupted_intermediate_history_fields() -> None:
    module = load_verifier_module()
    original = HISTORY.read_text(encoding="utf-8")
    payload = json.loads(original)
    payload["entries"][4]["category"] = "unexpected-category"
    payload["entries"][4]["checkpoint"] = "a55581c test: bogus but sanitized checkpoint"

    try:
        HISTORY.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        with pytest.raises(AssertionError):
            module.verify_history()
    finally:
        HISTORY.write_text(original, encoding="utf-8")


def test_phase19_verifier_scans_owned_docs_for_forbidden_markers() -> None:
    module = load_verifier_module()
    original = README.read_text(encoding="utf-8")

    try:
        forbidden_marker = "RAW_PROVIDER" + "_PAYLOAD"
        README.write_text(original + f"\n{forbidden_marker}\n", encoding="utf-8")
        with pytest.raises(AssertionError):
            module.verify_docs()
    finally:
        README.write_text(original, encoding="utf-8")
