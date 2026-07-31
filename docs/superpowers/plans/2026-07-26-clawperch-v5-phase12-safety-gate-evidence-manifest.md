# ClawPerch V5 Phase 12 Safety Gate Evidence Manifest Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a sanitized safety-gate evidence manifest that records Phase 8/9/10/11 gate outcomes without persisting raw command output, provider payloads, logs, prompts, full commands, scanner file contents, adapter stdout/stderr, or absolute local paths.

**Architecture:** Existing Phase 8/9/10/11 gate scripts remain the source of truth. A new Python generator invokes allowlisted gate commands, captures only status/duration metadata, and writes JSON/Markdown summaries under ignored local artifacts. A focused Phase 12 verifier checks schema, redaction, script wiring, blocked-scope policy, and whitespace.

**Tech Stack:** Python standard library, pnpm workspace scripts, existing ClawPerch verification scripts, `.gitignore` artifact conventions, Markdown release documentation.

---

## Files

- Create: `scripts/generate_phase12_safety_gate_manifest.py` for sanitized manifest generation.
- Create: `scripts/verify_phase12_safety_manifest_gate.py` for focused Phase 12 verification.
- Create: `scripts/tests/test_phase12_safety_gate_manifest.py` for Red/Green generator unit coverage.
- Modify: `package.json` to add `verify:phase12-safety-manifest-gate`.
- Modify: `README.md` to document the Phase 12 gate and manifest command.
- Modify: `tasks/todo.md`, `tasks/clawperch-v5-development-checklist.md`, and `tasks/next-startup-prompt.md` for checkpoint handoff.

## Scope Guardrails

- Do not enable logs ingestion.
- Do not enable `local-guarded` mutations.
- Do not enable dangerous command execution.
- Do not broaden Local Scanner access.
- Do not add new retention behavior beyond reporting the blocked state.
- Do not persist raw prompts, full commands, full log bodies, scanner file contents, adapter stdout/stderr, raw provider payloads, or absolute local paths.

### Task 1: Planning Checkpoint

**Files:**
- Create: `docs/architecture/adr-0009-safety-gate-evidence-manifest.md`
- Create: `docs/superpowers/specs/2026-07-26-clawperch-v5-safety-gate-evidence-manifest-design.md`
- Create: `docs/superpowers/plans/2026-07-26-clawperch-v5-phase12-safety-gate-evidence-manifest.md`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`
- Modify: `tasks/next-startup-prompt.md`

- [ ] **Step 1: Write ADR 0009 and the Phase 12 spec**

Document the safety-gate evidence manifest, JSON fields, local ignored artifact path, blocked scopes, non-goals, and privacy boundaries.

- [ ] **Step 2: Write this implementation plan**

Include exact files, Red tests, Green implementation, verification commands, and checkpoint handoff rules.

- [ ] **Step 3: Run docs checks**

Run:

```bash
python3 - <<'PY'
from pathlib import Path

terms = ["T" + "BD", "TO" + "DO", "FIX" + "ME", "fill " + "in"]
paths = [
    Path("docs/architecture/adr-0009-safety-gate-evidence-manifest.md"),
    Path("docs/superpowers/specs/2026-07-26-clawperch-v5-safety-gate-evidence-manifest-design.md"),
    Path("docs/superpowers/plans/2026-07-26-clawperch-v5-phase12-safety-gate-evidence-manifest.md"),
]
matches = []
for path in paths:
    text = path.read_text(encoding="utf-8")
    for term in terms:
        if term in text:
            matches.append(f"{path}: contains {term}")
if matches:
    raise SystemExit("\n".join(matches))
PY
git diff --check
```

Expected: no unresolved placeholders and no whitespace errors.

### Task 2: Phase 12 Red Verification Gate

**Files:**
- Create: `scripts/verify_phase12_safety_manifest_gate.py`
- Modify: `package.json`

- [ ] **Step 1: Add the failing verifier**

Create `scripts/verify_phase12_safety_manifest_gate.py` with these checks:

```python
PACKAGE_JSON = ROOT / "package.json"
GENERATOR = ROOT / "scripts" / "generate_phase12_safety_gate_manifest.py"
ADR = ROOT / "docs" / "architecture" / "adr-0009-safety-gate-evidence-manifest.md"
SPEC = ROOT / "docs" / "superpowers" / "specs" / "2026-07-26-clawperch-v5-safety-gate-evidence-manifest-design.md"
PLAN = ROOT / "docs" / "superpowers" / "plans" / "2026-07-26-clawperch-v5-phase12-safety-gate-evidence-manifest.md"
```

The script must assert `package.json` exposes:

```json
"verify:phase12-safety-manifest-gate": "python3 scripts/verify_phase12_safety_manifest_gate.py"
```

It must fail if `scripts/generate_phase12_safety_gate_manifest.py` is missing.

- [ ] **Step 2: Wire the root script**

Add to root `package.json`:

```json
"verify:phase12-safety-manifest-gate": "python3 scripts/verify_phase12_safety_manifest_gate.py"
```

- [ ] **Step 3: Run the Red verifier**

Run:

```bash
python3 scripts/verify_phase12_safety_manifest_gate.py
```

Expected: fail with a message equivalent to `Missing required Phase 12 file: scripts/generate_phase12_safety_gate_manifest.py`.

### Task 3: Manifest Generator Red Unit Tests

**Files:**
- Create: `scripts/tests/test_phase12_safety_gate_manifest.py`

- [ ] **Step 1: Write failing schema and redaction tests**

Create focused Python tests:

```python
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
GENERATOR = ROOT / "scripts" / "generate_phase12_safety_gate_manifest.py"


def test_dry_run_manifest_has_expected_schema(tmp_path):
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


def test_manifest_artifacts_do_not_retain_raw_output_or_absolute_paths(tmp_path):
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
```

- [ ] **Step 2: Run Red unit tests**

Run:

```bash
python3 -m pytest scripts/tests/test_phase12_safety_gate_manifest.py -q
```

Expected: fail because the generator file does not exist.

### Task 4: Manifest Generator Implementation

**Files:**
- Create: `scripts/generate_phase12_safety_gate_manifest.py`

- [ ] **Step 1: Add allowlisted gate definitions**

Define only these gate IDs and commands:

```python
GATES = {
    "phase11": ("phase11-age-retention", ["pnpm", "verify:phase11-age-retention-gate"]),
    "phase10": ("phase10-ci-gate", ["pnpm", "verify:phase10-ci-gate"]),
    "phase9": ("phase9-diagnostics", ["pnpm", "verify:phase9-diagnostics-gate"]),
    "phase8": ("phase8-release", ["pnpm", "verify:phase8-release-gate"]),
}
```

Reject unknown gate IDs before running commands.

- [ ] **Step 2: Capture metadata only**

Run each command with `subprocess.run(..., stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)` unless `--dry-run` is set. Record only:

```python
{
    "id": gate_id,
    "command": "pnpm verify:phase11-age-retention-gate",
    "status": "passed" | "failed" | "skipped",
    "durationMs": duration_ms,
}
```

Do not store stdout or stderr in memory after command completion.

- [ ] **Step 3: Write JSON and Markdown summaries**

Write:

```text
safety-gate-manifest.json
safety-gate-manifest.md
```

The Markdown file should include commit, branch, gate status rows, blocked scopes, and the statement `Raw command output retained: false`.

- [ ] **Step 4: Keep paths sanitized**

Store only repository-relative artifact paths and branch/commit metadata from:

```bash
git branch --show-current
git rev-parse --short HEAD
```

Do not include the absolute output directory in JSON or Markdown content.

- [ ] **Step 5: Run Green unit tests**

Run:

```bash
python3 -m pytest scripts/tests/test_phase12_safety_gate_manifest.py -q
```

Expected: all Phase 12 generator tests pass.

### Task 5: Phase 12 Verification Gate Implementation

**Files:**
- Modify: `scripts/verify_phase12_safety_manifest_gate.py`
- Modify: `README.md`

- [ ] **Step 1: Add docs and script-token checks**

The verifier must check ADR/spec/plan text contains:

```python
REQUIRED_DOC_TOKENS = [
    "clawperch.safety-gate-manifest.v1",
    "pnpm verify:phase11-age-retention-gate",
    "pnpm verify:phase10-ci-gate",
    "pnpm verify:phase9-diagnostics-gate",
    "pnpm verify:phase8-release-gate",
    "logs ingestion",
    "local-guarded mutations",
    "dangerous command execution",
    "broad scanner access",
    "raw provider payload",
]
```

- [ ] **Step 2: Add dry-run artifact verification**

The verifier must run:

```bash
python3 scripts/generate_phase12_safety_gate_manifest.py --dry-run --output-dir apps/desktop/e2e/.artifacts/safety-gates
```

Then parse `safety-gate-manifest.json` and assert the schema version, blocked scopes, gate IDs, and redaction flags.

- [ ] **Step 3: Verify ignored artifact path**

Assert `.gitignore` contains:

```text
apps/*/e2e/.artifacts/
```

and assert `git status --short -- apps/desktop/e2e/.artifacts/safety-gates` returns no tracked changes.

- [ ] **Step 4: Document Phase 12 in README**

Add a README section:

````markdown
### Phase 12 Safety Gate Evidence Manifest

```bash
pnpm verify:phase12-safety-manifest-gate
```

The Phase 12 gate proves sanitized release-gate evidence can be generated without retaining raw command output, raw provider payloads, local paths, prompts, logs, scanner file contents, or adapter stdout/stderr.
````

- [ ] **Step 5: Run Green Phase 12 verifier**

Run:

```bash
pnpm verify:phase12-safety-manifest-gate
```

Expected: focused Phase 12 verifier passes.

### Task 6: Full Verification and Handoff

**Files:**
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`
- Modify: `tasks/next-startup-prompt.md`

- [ ] **Step 1: Run full relevant gates**

Run:

```bash
pnpm verify:phase12-safety-manifest-gate
pnpm verify:phase11-age-retention-gate
pnpm verify:phase10-ci-gate
pnpm verify:phase9-diagnostics-gate
pnpm verify:phase8-release-gate
git diff --check
```

Expected: all commands exit `0`.

- [ ] **Step 2: Update handoff docs**

Record:

- Phase 12 implementation checkpoint SHA;
- Red test failures observed before implementation;
- Green verification commands;
- unchanged blocked scopes.

- [ ] **Step 3: Commit the implementation checkpoint**

Run:

```bash
git add scripts package.json README.md tasks docs
git commit -m "feat: 添加 Phase 12 安全门禁证据清单"
```

- [ ] **Step 4: Prepare next-startup prompt**

Update `tasks/next-startup-prompt.md` so the next turn starts by confirming `git status`, branch, and `git log -1 --oneline`, then chooses any further post-MVP capability only after a new ADR/spec/plan and Red tests.
