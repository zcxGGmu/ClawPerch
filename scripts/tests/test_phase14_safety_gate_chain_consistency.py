from __future__ import annotations

import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
GENERATOR = ROOT / "scripts" / "generate_phase12_safety_gate_manifest.py"


def generate_default_manifest(tmp_path: Path) -> tuple[dict[str, object], str]:
    output_dir = tmp_path / "reports"
    subprocess.run(
        ["python3", str(GENERATOR), "--dry-run", "--output-dir", str(output_dir)],
        cwd=ROOT,
        check=True,
    )
    manifest = json.loads((output_dir / "safety-gate-manifest.json").read_text())
    markdown = (output_dir / "safety-gate-manifest.md").read_text()
    return manifest, markdown


def test_default_manifest_records_phase13_first(tmp_path: Path) -> None:
    manifest, _markdown = generate_default_manifest(tmp_path)

    gates = manifest["gates"]
    assert isinstance(gates, list)
    assert [gate["id"] for gate in gates] == [
        "phase13-ci-safety-refresh",
        "phase12-safety-manifest",
        "phase11-age-retention",
        "phase10-ci-gate",
        "phase9-diagnostics",
        "phase8-release",
    ]
    assert gates[0]["command"] == "pnpm verify:phase13-ci-safety-refresh-gate"


def test_default_manifest_markdown_names_phase13_without_raw_artifacts(tmp_path: Path) -> None:
    _manifest, markdown = generate_default_manifest(tmp_path)

    assert "phase13-ci-safety-refresh" in markdown
    forbidden = [
        "actions/upload-artifact",
        "RAW_PROVIDER_PAYLOAD",
        "FULL_COMMAND_SHOULD_NOT_LEAK",
        "/Users/",
        "adapter stdout",
        "adapter stderr",
    ]
    assert not any(marker in markdown for marker in forbidden)
