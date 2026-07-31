# ClawPerch V5 Phase 15 Safety Handoff Freshness Gate Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a low-risk release-hardening gate that proves ClawPerch startup and status handoff docs remain synchronized with the latest safety chain and blocked-scope reminders.

**Architecture:** Keep existing Phase 8/9/10/11/12/13/14 gates as the source of truth. Add only a documentation freshness verifier, root package script, README section, and task-status updates; the verifier reads checked-in docs and calls the upstream Phase 14 gate without touching runtime/source/command/retention capabilities.

**Tech Stack:** Python verification script and pytest, pnpm workspace scripts, Markdown planning/status docs, existing Phase 14 safety-chain verifier.

---

## Files

- Create: `docs/architecture/adr-0012-safety-handoff-freshness-gate.md`.
- Create: `docs/superpowers/specs/2026-07-26-clawperch-v5-safety-handoff-freshness-gate-design.md`.
- Create: `docs/superpowers/plans/2026-07-26-clawperch-v5-phase15-safety-handoff-freshness-gate.md`.
- Create: `scripts/tests/test_phase15_safety_handoff_freshness.py`.
- Create: `scripts/verify_phase15_safety_handoff_freshness.py`.
- Modify: `package.json`.
- Modify: `README.md`.
- Modify: `tasks/todo.md`.
- Modify: `tasks/clawperch-v5-development-checklist.md`.
- Modify: `tasks/next-startup-prompt.md`.

## Scope Guardrails

- Do not enable logs ingestion.
- Do not enable `local-guarded` mutations.
- Do not enable dangerous command execution.
- Do not expand Local Scanner access.
- Do not add new retention behavior.
- Do not persist raw provider payloads.
- Do not retain raw command output.
- Do not upload CI artifacts.
- Do not change Runtime Snapshot, source config, adapter provider, Tauri command, Command Broker, SQLite retention, or React runtime behavior.

### Task 1: Planning and Red-Test Checkpoint

**Files:**
- Create: `docs/architecture/adr-0012-safety-handoff-freshness-gate.md`
- Create: `docs/superpowers/specs/2026-07-26-clawperch-v5-safety-handoff-freshness-gate-design.md`
- Create: `docs/superpowers/plans/2026-07-26-clawperch-v5-phase15-safety-handoff-freshness-gate.md`
- Create: `scripts/tests/test_phase15_safety_handoff_freshness.py`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`

- [ ] **Step 1: Write ADR 0012**

Document why stale status/handoff docs are a release risk before higher-risk post-MVP work. Include Phase 14 implementation checkpoint `a55581c`, latest startup status checkpoint `b9a76fb`, non-goals, blocked scopes, and verification requirements.

- [ ] **Step 2: Write the Phase 15 design spec**

Define the freshness contract:

```text
pnpm verify:phase15-safety-handoff-gate
python3 scripts/verify_phase15_safety_handoff_freshness.py
```

The spec must list the exact startup commands, required gate labels, Phase 14 checkpoint tokens, blocked scopes, Red test behavior, and final verification commands.

- [ ] **Step 3: Write the implementation plan**

Include real file paths, exact Red test, verifier behavior, docs update steps, verification commands, and handoff commits.

- [ ] **Step 4: Add the Red pytest**

Create `scripts/tests/test_phase15_safety_handoff_freshness.py`:

```python
from __future__ import annotations

import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
VERIFIER = ROOT / "scripts" / "verify_phase15_safety_handoff_freshness.py"


def test_phase15_safety_handoff_gate_runs() -> None:
    completed = subprocess.run(
        ["python3", str(VERIFIER)],
        cwd=ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )

    assert completed.returncode == 0, completed.stdout + completed.stderr
```

- [ ] **Step 5: Run the Red pytest**

Run:

```bash
python3 -m pytest scripts/tests/test_phase15_safety_handoff_freshness.py -q
```

Expected: fail because `scripts/verify_phase15_safety_handoff_freshness.py` does not exist.

- [ ] **Step 6: Run planning checks**

Run:

```bash
python3 - <<'PY'
from pathlib import Path
files = [
    Path("docs/architecture/adr-0012-safety-handoff-freshness-gate.md"),
    Path("docs/superpowers/specs/2026-07-26-clawperch-v5-safety-handoff-freshness-gate-design.md"),
    Path("docs/superpowers/plans/2026-07-26-clawperch-v5-phase15-safety-handoff-freshness-gate.md"),
    Path("scripts/tests/test_phase15_safety_handoff_freshness.py"),
]
for path in files:
    text = path.read_text(encoding="utf-8")
    lowered = text.lower()
    forbidden = ["t" + "bd", "la" + "ter", "fill in " + "details"]
    hits = [token for token in forbidden if token in lowered]
    if hits:
        raise SystemExit(f"{path} contains placeholder token(s): {hits}")
print("Phase 15 planning files have no placeholder tokens.")
PY
git diff --check
```

Expected: no placeholder tokens and no whitespace errors.

- [ ] **Step 7: Commit planning and Red-test checkpoint**

Run:

```bash
git add docs/architecture/adr-0012-safety-handoff-freshness-gate.md docs/superpowers/specs/2026-07-26-clawperch-v5-safety-handoff-freshness-gate-design.md docs/superpowers/plans/2026-07-26-clawperch-v5-phase15-safety-handoff-freshness-gate.md scripts/tests/test_phase15_safety_handoff_freshness.py tasks/todo.md tasks/clawperch-v5-development-checklist.md
git commit -m "docs: 规划 Phase 15 安全交接新鲜度门禁"
```

Expected: commit succeeds. This checkpoint intentionally leaves the Phase 15 Red test failing until implementation starts.

### Task 2: Phase 15 Verifier Implementation

**Files:**
- Create: `scripts/verify_phase15_safety_handoff_freshness.py`
- Modify: `package.json`
- Modify: `README.md`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`
- Modify: `tasks/next-startup-prompt.md`

- [ ] **Step 1: Add the root package script**

Modify `package.json`:

```json
"verify:phase15-safety-handoff-gate": "python3 scripts/verify_phase15_safety_handoff_freshness.py"
```

- [ ] **Step 2: Implement the focused verifier**

Create `scripts/verify_phase15_safety_handoff_freshness.py` with checks equivalent to:

```python
EXPECTED_SCRIPT = "python3 scripts/verify_phase15_safety_handoff_freshness.py"
EXPECTED_GATES = [
    "pnpm verify:phase15-safety-handoff-gate",
    "pnpm verify:phase14-safety-chain-gate",
    "pnpm verify:phase13-ci-safety-refresh-gate",
    "pnpm verify:phase12-safety-manifest-gate",
    "pnpm verify:phase11-age-retention-gate",
    "pnpm verify:phase10-ci-gate",
    "pnpm verify:phase9-diagnostics-gate",
    "pnpm verify:phase8-release-gate",
]
STARTUP_COMMANDS = [
    "git status --short --branch",
    "git branch --show-current",
    "git log -1 --oneline",
]
BLOCKED_SCOPE_TOKENS = [
    "logs ingestion",
    "local-guarded",
    "dangerous command",
    "broad scanner access",
    "new retention behavior",
    "raw provider payload",
    "raw command output",
    "CI artifact upload",
]
```

The script must read package/docs/task files, assert required tokens, run `pnpm verify:phase14-safety-chain-gate`, run `git diff --check`, and print `Phase 15 safety handoff freshness verification passed.`

- [ ] **Step 3: Document the Phase 15 gate in README**

Add:

```markdown
### Phase 15 Safety Handoff Freshness Gate

```bash
pnpm verify:phase15-safety-handoff-gate
```

The Phase 15 gate proves README, task status, checklist, and next-startup prompt stay synchronized with the latest Phase 14/13/12/11/10/9/8 safety chain and blocked-scope reminders. It does not enable logs ingestion, local-guarded mutations, dangerous command execution, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, or any runtime capability.
```

- [ ] **Step 4: Update handoff docs**

Update `tasks/todo.md`, `tasks/clawperch-v5-development-checklist.md`, and `tasks/next-startup-prompt.md` so they mention Phase 15, startup commands, latest known Phase 14 checkpoint tokens, the Phase 15 gate, upstream gates, and blocked scopes.

- [ ] **Step 5: Run Green pytest and focused gate**

Run:

```bash
python3 -m pytest scripts/tests/test_phase15_safety_handoff_freshness.py -q
pnpm verify:phase15-safety-handoff-gate
```

Expected: both pass.

### Task 3: Final Verification and Handoff

**Files:**
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`
- Modify: `tasks/next-startup-prompt.md`

- [ ] **Step 1: Run final gate chain**

Run:

```bash
python3 -m pytest scripts/tests/test_phase15_safety_handoff_freshness.py -q
pnpm verify:phase15-safety-handoff-gate
pnpm verify:phase14-safety-chain-gate
pnpm verify:phase13-ci-safety-refresh-gate
pnpm verify:phase12-safety-manifest-gate
pnpm verify:phase11-age-retention-gate
pnpm verify:phase10-ci-gate
pnpm verify:phase9-diagnostics-gate
pnpm verify:phase8-release-gate
python3 -m py_compile scripts/verify_phase15_safety_handoff_freshness.py scripts/tests/test_phase15_safety_handoff_freshness.py
git diff --check
```

Expected: all pass.

- [ ] **Step 2: Commit implementation checkpoint**

Run:

```bash
git add scripts/verify_phase15_safety_handoff_freshness.py scripts/tests/test_phase15_safety_handoff_freshness.py package.json README.md tasks/todo.md tasks/clawperch-v5-development-checklist.md tasks/next-startup-prompt.md
git commit -m "test: 添加 Phase 15 安全交接新鲜度门禁"
```

Expected: commit succeeds after verification.

- [ ] **Step 3: Refresh final status handoff**

Update `tasks/todo.md`, `tasks/clawperch-v5-development-checklist.md`, and `tasks/next-startup-prompt.md` with:

- Phase 15 planning/Red checkpoint SHA;
- Phase 15 implementation checkpoint SHA;
- Red failure evidence;
- Green verification evidence;
- blocked high-risk capabilities still blocked;
- next action: choose the next low-risk post-MVP slice only after a new ADR/spec/implementation plan and Red tests.

- [ ] **Step 4: Commit status handoff**

Run:

```bash
git add tasks/todo.md tasks/clawperch-v5-development-checklist.md tasks/next-startup-prompt.md
git commit -m "docs: 记录 Phase 15 安全交接新鲜度状态"
```

Expected: commit succeeds; `git log -1 --oneline` returns the new status commit.

## Self-Review Checklist for Implementers

- [ ] Phase 15 starts from Red pytest before verifier implementation.
- [ ] Verifier checks handoff docs, startup commands, Phase 14 checkpoints, Phase 15 gate, and upstream gate labels.
- [ ] Verifier calls Phase 14 but does not call packaged release smoke.
- [ ] README documents Phase 15.
- [ ] Status docs and next-startup prompt include the latest safety constraints.
- [ ] No logs ingestion, `local-guarded` mutation, dangerous command execution, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, or runtime capability is enabled.
