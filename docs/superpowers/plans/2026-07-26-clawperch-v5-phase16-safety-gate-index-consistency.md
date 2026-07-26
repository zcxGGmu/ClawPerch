# ClawPerch V5 Phase 16 Safety Gate Index Consistency Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a low-risk safety-gate index and verifier that prove package scripts, README, task handoff docs, and gate metadata stay synchronized with the latest Phase 16/15/14/13/12/11/10/9/8 safety chain.

**Architecture:** Keep Phase 15 and earlier gates as the source of truth. Add a small checked-in JSON index and a focused Python verifier that reads repository metadata, confirms docs and scripts agree, calls the upstream Phase 15 gate, and avoids circular dependencies or raw output retention.

**Tech Stack:** Python verifier and pytest, pnpm workspace scripts, JSON metadata under `docs/release/`, Markdown ADR/spec/status docs.

---

## Files

- Create: `docs/architecture/adr-0013-safety-gate-index-consistency.md`.
- Create: `docs/superpowers/specs/2026-07-26-clawperch-v5-safety-gate-index-consistency-design.md`.
- Create: `docs/superpowers/plans/2026-07-26-clawperch-v5-phase16-safety-gate-index-consistency.md`.
- Create: `docs/release/clawperch-v5-safety-gate-index.json`.
- Create: `scripts/tests/test_phase16_safety_gate_index.py`.
- Create: `scripts/verify_phase16_safety_gate_index.py`.
- Modify: `package.json`.
- Modify: `README.md`.
- Modify: `tasks/todo.md`.
- Modify: `tasks/clawperch-v5-development-checklist.md`.
- Modify: `tasks/next-startup-prompt.md`.

## Scope Guardrails

- Do not enable logs ingestion.
- Do not enable `local-guarded` mutations.
- Do not enable dangerous command execution.
- Do not broaden Local Scanner access.
- Do not add new retention behavior.
- Do not persist raw provider payloads.
- Do not retain raw command output.
- Do not upload CI artifacts.
- Do not change Runtime Snapshot, source config, adapter provider, Tauri command, Command Broker, SQLite retention, or React runtime behavior.

### Task 1: Planning and Red-Test Checkpoint

**Files:**
- Create: `docs/architecture/adr-0013-safety-gate-index-consistency.md`
- Create: `docs/superpowers/specs/2026-07-26-clawperch-v5-safety-gate-index-consistency-design.md`
- Create: `docs/superpowers/plans/2026-07-26-clawperch-v5-phase16-safety-gate-index-consistency.md`
- Create: `scripts/tests/test_phase16_safety_gate_index.py`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`
- Modify: `tasks/next-startup-prompt.md`

- [ ] **Step 1: Write ADR 0013**

Document why safety-gate index drift is a release risk before higher-risk post-MVP work. Include the Phase 15 implementation checkpoint `e9f9895`, latest startup status checkpoint `bb5191c`, non-goals, blocked scopes, circularity constraints, and verification requirements.

- [ ] **Step 2: Write the Phase 16 design spec**

Define the safety-gate index contract:

```text
docs/release/clawperch-v5-safety-gate-index.json
pnpm verify:phase16-safety-index-gate
python3 scripts/verify_phase16_safety_gate_index.py
```

The spec must list exact gate order, startup evidence, required blocked-scope language, Red test behavior, circularity checks, and final verification commands.

- [ ] **Step 3: Write the implementation plan**

Include real file paths, exact Red test, verifier behavior, docs update steps, verification commands, and handoff commits.

- [ ] **Step 4: Add the Red pytest**

Create `scripts/tests/test_phase16_safety_gate_index.py`:

```python
from __future__ import annotations

import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
VERIFIER = ROOT / "scripts" / "verify_phase16_safety_gate_index.py"


def test_phase16_safety_gate_index_runs() -> None:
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
python3 -m pytest scripts/tests/test_phase16_safety_gate_index.py -q
```

Expected: fail because `scripts/verify_phase16_safety_gate_index.py` does not exist.

- [ ] **Step 6: Run planning checks**

Run:

```bash
python3 - <<'PY'
from pathlib import Path
files = [
    Path("docs/architecture/adr-0013-safety-gate-index-consistency.md"),
    Path("docs/superpowers/specs/2026-07-26-clawperch-v5-safety-gate-index-consistency-design.md"),
    Path("docs/superpowers/plans/2026-07-26-clawperch-v5-phase16-safety-gate-index-consistency.md"),
    Path("scripts/tests/test_phase16_safety_gate_index.py"),
]
for path in files:
    text = path.read_text(encoding="utf-8")
    lowered = text.lower()
    forbidden = ["t" + "bd", "fill in " + "details", "pending" + "_marker"]
    hits = [token for token in forbidden if token in lowered]
    if hits:
        raise SystemExit(f"{path} contains placeholder token(s): {hits}")
print("Phase 16 planning files have no placeholder tokens.")
PY
git diff --check
```

Expected: no placeholder tokens and no whitespace errors.

- [ ] **Step 7: Commit planning and Red-test checkpoint**

Run:

```bash
git add docs/architecture/adr-0013-safety-gate-index-consistency.md docs/superpowers/specs/2026-07-26-clawperch-v5-safety-gate-index-consistency-design.md docs/superpowers/plans/2026-07-26-clawperch-v5-phase16-safety-gate-index-consistency.md scripts/tests/test_phase16_safety_gate_index.py tasks/todo.md tasks/clawperch-v5-development-checklist.md tasks/next-startup-prompt.md
git commit -m "docs: 规划 Phase 16 安全门禁索引一致性"
```

Expected: commit succeeds. This checkpoint intentionally leaves the Phase 16 Red test failing until implementation starts.

### Task 2: Safety Gate Index and Verifier Implementation

**Files:**
- Create: `docs/release/clawperch-v5-safety-gate-index.json`
- Create: `scripts/verify_phase16_safety_gate_index.py`
- Modify: `package.json`
- Modify: `README.md`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`
- Modify: `tasks/next-startup-prompt.md`

- [ ] **Step 1: Add the root package script**

Modify `package.json`:

```json
"verify:phase16-safety-index-gate": "python3 scripts/verify_phase16_safety_gate_index.py"
```

- [ ] **Step 2: Add the safety-gate index JSON**

Create `docs/release/clawperch-v5-safety-gate-index.json` with schema version `clawperch.safety-gate-index.v1`, gate order Phase 16 through Phase 8, blocked scope statuses, and redaction flags.

- [ ] **Step 3: Implement the focused verifier**

Create `scripts/verify_phase16_safety_gate_index.py` with checks equivalent to:

```python
EXPECTED_GATE_IDS = [
    "phase16-safety-index",
    "phase15-safety-handoff",
    "phase14-safety-chain",
    "phase13-ci-safety-refresh",
    "phase12-safety-manifest",
    "phase11-age-retention",
    "phase10-ci-gate",
    "phase9-diagnostics",
    "phase8-release",
]
EXPECTED_COMMANDS = [
    "pnpm verify:phase16-safety-index-gate",
    "pnpm verify:phase15-safety-handoff-gate",
    "pnpm verify:phase14-safety-chain-gate",
    "pnpm verify:phase13-ci-safety-refresh-gate",
    "pnpm verify:phase12-safety-manifest-gate",
    "pnpm verify:phase11-age-retention-gate",
    "pnpm verify:phase10-ci-gate",
    "pnpm verify:phase9-diagnostics-gate",
    "pnpm verify:phase8-release-gate",
]
```

The script must read package/docs/task files, assert required tokens, parse the index JSON, reject forbidden raw-output markers, verify the Phase 12 generator does not include Phase 16/15 by default, verify the Phase 15 verifier does not require Phase 16, run `pnpm verify:phase15-safety-handoff-gate`, run `git diff --check`, and print `Phase 16 safety gate index verification passed.`

- [ ] **Step 4: Document the Phase 16 gate in README**

Add:

```markdown
### Phase 16 Safety Gate Index Consistency

```bash
pnpm verify:phase16-safety-index-gate
```

The Phase 16 gate proves the checked-in safety-gate index, package scripts, README, task status, checklist, next-startup prompt, and upstream Phase 15/14/13/12/11/10/9/8 safety gates stay synchronized without enabling runtime capabilities.
```

- [ ] **Step 5: Update handoff docs**

Update `tasks/todo.md`, `tasks/clawperch-v5-development-checklist.md`, and `tasks/next-startup-prompt.md` so they mention Phase 16, the safety-gate index file, the Phase 16 gate, upstream gates, latest Phase 15 checkpoints, startup commands, and blocked scopes.

- [ ] **Step 6: Run Green pytest and focused gate**

Run:

```bash
python3 -m pytest scripts/tests/test_phase16_safety_gate_index.py -q
pnpm verify:phase16-safety-index-gate
```

Expected: both pass.

### Task 3: Final Verification, Review, and Handoff

**Files:**
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`
- Modify: `tasks/next-startup-prompt.md`

- [ ] **Step 1: Run final gate chain**

Run:

```bash
python3 -m pytest scripts/tests/test_phase16_safety_gate_index.py -q
pnpm verify:phase16-safety-index-gate
pnpm verify:phase15-safety-handoff-gate
pnpm verify:phase14-safety-chain-gate
pnpm verify:phase13-ci-safety-refresh-gate
pnpm verify:phase12-safety-manifest-gate
pnpm verify:phase11-age-retention-gate
pnpm verify:phase10-ci-gate
pnpm verify:phase9-diagnostics-gate
pnpm verify:phase8-release-gate
python3 -m py_compile scripts/verify_phase16_safety_gate_index.py scripts/tests/test_phase16_safety_gate_index.py
git diff --check
```

Expected: all pass.

- [ ] **Step 2: Request code review**

Ask a code-review subagent to review the Phase 16 diff for scope creep, circular gate dependencies, privacy leaks, brittle docs assertions, and missing verification. Fix Critical and Important issues before completion.

- [ ] **Step 3: Commit implementation checkpoint**

Run:

```bash
git add docs/release/clawperch-v5-safety-gate-index.json scripts/verify_phase16_safety_gate_index.py package.json README.md tasks/todo.md tasks/clawperch-v5-development-checklist.md tasks/next-startup-prompt.md
git commit -m "test: 添加 Phase 16 安全门禁索引一致性"
```

- [ ] **Step 4: Commit final status handoff**

Refresh task files again with final verification evidence and latest commit SHA, then run:

```bash
pnpm verify:phase16-safety-index-gate
git diff --check
git add tasks/todo.md tasks/clawperch-v5-development-checklist.md tasks/next-startup-prompt.md
git commit -m "docs: 记录 Phase 16 安全门禁索引状态"
```

Expected: final status commit succeeds and the next-startup prompt is ready to copy.
