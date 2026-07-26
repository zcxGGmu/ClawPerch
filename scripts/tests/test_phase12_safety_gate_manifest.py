from __future__ import annotations

import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
GENERATOR = ROOT / "scripts" / "generate_phase12_safety_gate_manifest.py"


def test_dry_run_manifest_has_expected_schema(tmp_path: Path) -> None:
    output_dir = tmp_path / "reports"
    subprocess.run(
        [
            "python3",
            str(GENERATOR),
            "--dry-run",
            "--gates",
            "phase11,phase10",
            "--output-dir",
            str(output_dir),
        ],
        cwd=ROOT,
        check=True,
    )

    manifest = json.loads((output_dir / "safety-gate-manifest.json").read_text())
    assert manifest["schemaVersion"] == "clawperch.safety-gate-manifest.v1"
    assert [gate["id"] for gate in manifest["gates"]] == [
        "phase11-age-retention",
        "phase10-ci-gate",
    ]
    assert manifest["blockedScopes"]["dangerousCommands"] == "blocked"
    assert manifest["redaction"]["rawCommandOutputRetained"] is False


def test_manifest_artifacts_do_not_retain_raw_output_or_absolute_paths(tmp_path: Path) -> None:
    output_dir = tmp_path / "reports"
    subprocess.run(
        ["python3", str(GENERATOR), "--dry-run", "--output-dir", str(output_dir)],
        cwd=ROOT,
        check=True,
    )

    combined = "\n".join(path.read_text() for path in output_dir.iterdir())
    forbidden = [
        "FULL_LOG_BODY_SHOULD_NOT_LEAK",
        "RAW_PROVIDER_PAYLOAD",
        "/Users/",
        "adapter stdout",
        "adapter stderr",
    ]
    assert not any(marker in combined for marker in forbidden)
