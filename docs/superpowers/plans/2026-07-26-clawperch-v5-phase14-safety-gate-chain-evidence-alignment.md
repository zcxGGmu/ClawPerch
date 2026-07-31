# ClawPerch V5 Phase 14 Safety Gate Chain Evidence Alignment Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Align the sanitized local safety-gate evidence manifest with the latest Phase 13 CI safety chain before any higher-risk post-MVP work starts.

**Architecture:** Keep existing Phase 8/9/10/11/12/13 gates as the source of truth. Update only evidence/reporting and verification wiring so the default manifest records Phase 13 first, then Phase 12/11/10/9/8, while all blocked scopes and redaction flags stay unchanged.

**Tech Stack:** Python verification scripts, pytest, pnpm package scripts, GitHub Actions YAML checks, Markdown ADR/spec/status docs.

---

## Files

- Create: `docs/architecture/adr-0011-safety-gate-chain-evidence-alignment.md`.
- Create: `docs/superpowers/specs/2026-07-26-clawperch-v5-safety-gate-chain-evidence-alignment-design.md`.
- Create: `docs/superpowers/plans/2026-07-26-clawperch-v5-phase14-safety-gate-chain-evidence-alignment.md`.
- Create: `scripts/tests/test_phase14_safety_gate_chain_consistency.py`.
- Create: `scripts/verify_phase14_safety_gate_chain.py`.
- Modify: `scripts/generate_phase12_safety_gate_manifest.py`.
- Modify: `scripts/verify_phase12_safety_manifest_gate.py`.
- Modify: `package.json`.
- Modify: `README.md`.
- Modify: `tasks/todo.md`.
- Modify: `tasks/clawperch-v5-development-checklist.md`.
- Modify: `tasks/next-startup-prompt.md`.

## Scope Guardrails

- Do not enable logs ingestion.
- Do not enable `local-guarded` mutations.
- Do not enable dangerous command execution.
- Do not broaden scanner access.
- Do not add new retention behavior.
- Do not persist raw provider payloads.
- Do not retain raw command output, adapter stdout/stderr, prompts, logs, scanner file contents, full commands, or absolute local paths.
- Do not upload safety manifest artifacts from CI.

### Task 1: Planning and Red Tests Checkpoint

**Files:**
- Create: `docs/architecture/adr-0011-safety-gate-chain-evidence-alignment.md`
- Create: `docs/superpowers/specs/2026-07-26-clawperch-v5-safety-gate-chain-evidence-alignment-design.md`
- Create: `docs/superpowers/plans/2026-07-26-clawperch-v5-phase14-safety-gate-chain-evidence-alignment.md`
- Create: `scripts/tests/test_phase14_safety_gate_chain_consistency.py`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`
- Modify: `tasks/next-startup-prompt.md`

- [ ] **Step 1: Write ADR 0011**

Document that Phase 14 is evidence alignment only. Include Phase 13/12/11/10/9/8 gate labels and explicitly block logs ingestion, `local-guarded` mutations, dangerous command execution, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, and CI artifact upload.

- [ ] **Step 2: Write the Phase 14 design spec**

Define the default evidence chain:

```text
phase13-ci-safety-refresh -> phase12-safety-manifest -> phase11-age-retention -> phase10-ci-gate -> phase9-diagnostics -> phase8-release
```

Define the verifier requirements, Red failure, and blocked-scope/redaction invariants.

- [ ] **Step 3: Write this implementation plan**

Include real file paths, Red tests, implementation steps, verification commands, handoff updates, and Chinese commit checkpoints.

- [ ] **Step 4: Write the failing pytest**

Add `scripts/tests/test_phase14_safety_gate_chain_consistency.py`:

```python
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
```

- [ ] **Step 5: Run Red pytest**

Run:

```bash
python3 -m pytest scripts/tests/test_phase14_safety_gate_chain_consistency.py -q
```

Expected: FAIL because the current default manifest starts with `phase11-age-retention` and does not include `phase13-ci-safety-refresh`.

- [ ] **Step 6: Run planning-doc checks**

Run:

```bash
python3 - <<'PY'
from pathlib import Path

paths = [
    Path("docs/architecture/adr-0011-safety-gate-chain-evidence-alignment.md"),
    Path("docs/superpowers/specs/2026-07-26-clawperch-v5-safety-gate-chain-evidence-alignment-design.md"),
    Path("docs/superpowers/plans/2026-07-26-clawperch-v5-phase14-safety-gate-chain-evidence-alignment.md"),
]
needles = [
    "T" + "BD",
    "TO" + "DO",
    "FILL" + "_ME" + "_IN",
    "PENDING" + "_MARKER",
]
hits = [f"{path}:{needle}" for path in paths for needle in needles if needle in path.read_text(encoding="utf-8")]
if hits:
    raise SystemExit("\n".join(hits))
PY
git diff --check
```

Expected: no unresolved placeholders and no whitespace errors.

- [ ] **Step 7: Commit the planning and Red-test checkpoint**

Run:

```bash
git add docs/architecture/adr-0011-safety-gate-chain-evidence-alignment.md docs/superpowers/specs/2026-07-26-clawperch-v5-safety-gate-chain-evidence-alignment-design.md docs/superpowers/plans/2026-07-26-clawperch-v5-phase14-safety-gate-chain-evidence-alignment.md scripts/tests/test_phase14_safety_gate_chain_consistency.py tasks/todo.md tasks/clawperch-v5-development-checklist.md tasks/next-startup-prompt.md
git commit -m "docs: 规划 Phase 14 安全门禁证据链对齐"
```

Expected: commit succeeds. This checkpoint intentionally leaves the Phase 14 Red test failing until implementation starts.

### Task 2: Manifest Generator Alignment

**Files:**
- Modify: `scripts/generate_phase12_safety_gate_manifest.py`
- Modify: `scripts/tests/test_phase14_safety_gate_chain_consistency.py`

- [ ] **Step 1: Add Phase 13 and Phase 12 gate IDs to the generator**

Update `GATES` so its default order is:

```python
GATES: dict[str, tuple[str, list[str]]] = {
    "phase13": ("phase13-ci-safety-refresh", ["pnpm", "verify:phase13-ci-safety-refresh-gate"]),
    "phase12": ("phase12-safety-manifest", ["pnpm", "verify:phase12-safety-manifest-gate"]),
    "phase11": ("phase11-age-retention", ["pnpm", "verify:phase11-age-retention-gate"]),
    "phase10": ("phase10-ci-gate", ["pnpm", "verify:phase10-ci-gate"]),
    "phase9": ("phase9-diagnostics", ["pnpm", "verify:phase9-diagnostics-gate"]),
    "phase8": ("phase8-release", ["pnpm", "verify:phase8-release-gate"]),
}
```

Change the default `--gates` value to:

```text
phase13,phase12,phase11,phase10,phase9,phase8
```

- [ ] **Step 2: Run the Phase 14 pytest Green**

Run:

```bash
python3 -m pytest scripts/tests/test_phase14_safety_gate_chain_consistency.py -q
```

Expected: PASS.

### Task 3: Phase 14 Verifier and Documentation

**Files:**
- Create: `scripts/verify_phase14_safety_gate_chain.py`
- Modify: `scripts/verify_phase12_safety_manifest_gate.py`
- Modify: `package.json`
- Modify: `README.md`

- [ ] **Step 1: Add the focused Phase 14 verifier**

Create `scripts/verify_phase14_safety_gate_chain.py` that:

- verifies `package.json` exposes `verify:phase14-safety-chain-gate`;
- verifies ADR/spec/plan/README include `pnpm verify:phase13-ci-safety-refresh-gate`, `pnpm verify:phase12-safety-manifest-gate`, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, and `pnpm verify:phase8-release-gate`;
- runs the Phase 12 generator in dry-run mode and checks gate order;
- checks blocked-scope keys and redaction flags match Phase 12;
- checks `.github/workflows/release-gates.yml` still orders Phase 9 before Phase 11 before Phase 12;
- rejects `actions/upload-artifact`, `pnpm verify:v5-release`, and `execute_shell_command`;
- runs `git diff --check`.

- [ ] **Step 2: Update Phase 12 verifier expectations**

Update `EXPECTED_GATE_IDS` and `EXPECTED_COMMANDS` in `scripts/verify_phase12_safety_manifest_gate.py` to include Phase 13 then Phase 12 before Phase 11/10/9/8.

- [ ] **Step 3: Add root package script**

Add:

```json
"verify:phase14-safety-chain-gate": "python3 scripts/verify_phase14_safety_gate_chain.py"
```

- [ ] **Step 4: Document the Phase 14 gate in README**

Add:

```markdown
### Phase 14 Safety Gate Chain Evidence Alignment

```bash
pnpm verify:phase14-safety-chain-gate
```

The Phase 14 gate proves local safety-gate evidence records the latest Phase 13/12/11/10/9/8 chain without retaining raw outputs, uploading artifacts, or enabling new runtime capabilities.
```

- [ ] **Step 5: Run focused Green gates**

Run:

```bash
pnpm verify:phase14-safety-chain-gate
pnpm verify:phase12-safety-manifest-gate
```

Expected: both PASS.

### Task 4: Final Verification and Handoff

**Files:**
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`
- Modify: `tasks/next-startup-prompt.md`

- [ ] **Step 1: Run final safety gates**

Run:

```bash
pnpm verify:phase14-safety-chain-gate
pnpm verify:phase13-ci-safety-refresh-gate
pnpm verify:phase12-safety-manifest-gate
pnpm verify:phase11-age-retention-gate
pnpm verify:phase10-ci-gate
pnpm verify:phase9-diagnostics-gate
pnpm verify:phase8-release-gate
git diff --check
```

Expected: all PASS.

- [ ] **Step 2: Update status and next-startup docs**

Record:

- Phase 14 planning checkpoint SHA;
- Phase 14 Red-test failure evidence;
- Phase 14 implementation checkpoint SHA after Green;
- completed and not completed scope;
- blocked high-risk capabilities remain blocked.

- [ ] **Step 3: Commit implementation and handoff**

Run:

```bash
git add scripts/generate_phase12_safety_gate_manifest.py scripts/verify_phase12_safety_manifest_gate.py scripts/verify_phase14_safety_gate_chain.py scripts/tests/test_phase14_safety_gate_chain_consistency.py package.json README.md tasks/todo.md tasks/clawperch-v5-development-checklist.md tasks/next-startup-prompt.md
git commit -m "test: 对齐 Phase 14 安全门禁证据链"
```

Expected: commit succeeds after verification.

## Self-Review Checklist for Implementers

- [ ] Red pytest fails before generator changes.
- [ ] Default manifest includes Phase 13 first, then Phase 12/11/10/9/8.
- [ ] Manifest schema and blocked-scope keys stay compatible with Phase 12.
- [ ] No CI artifacts are uploaded.
- [ ] No logs ingestion, `local-guarded` mutation, dangerous command execution, broad scanner access, new retention behavior, or raw provider payload persistence is enabled.
- [ ] Final Phase 14/13/12/11/10/9/8 gates pass before implementation checkpoint close.
