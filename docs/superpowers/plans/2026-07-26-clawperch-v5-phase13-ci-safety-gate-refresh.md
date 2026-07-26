# ClawPerch V5 Phase 13 CI Safety Gate Refresh Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Refresh the CI release-gates workflow so pull requests and branch pushes run the latest Phase 9/11/12 safety chain while `main` and manual runs keep the Phase 8 read-only real-source gate.

**Architecture:** Existing local gate scripts remain the source of truth. A new Phase 13 verifier checks package script wiring, ADR/spec/plan tokens, workflow trigger shape, Phase 9/11/12 fast-gate ordering, Phase 8 heavy-gate ordering, and absence of raw-output artifact upload. Workflow implementation then adds two fast-gate steps and keeps runtime permissions unchanged.

**Tech Stack:** GitHub Actions YAML, Python verification script, pnpm workspace scripts, existing Phase 8/9/10/11/12 gate scripts, Markdown planning/status docs.

---

## Files

- Create: `docs/architecture/adr-0010-ci-safety-gate-refresh.md`.
- Create: `docs/superpowers/specs/2026-07-26-clawperch-v5-ci-safety-gate-refresh-design.md`.
- Create: `docs/superpowers/plans/2026-07-26-clawperch-v5-phase13-ci-safety-gate-refresh.md`.
- Create: `scripts/verify_phase13_ci_safety_gate_refresh.py`.
- Modify: `package.json` to add `verify:phase13-ci-safety-refresh-gate`.
- Modify: `.github/workflows/release-gates.yml` to add Phase 11 and Phase 12 fast-gate steps.
- Modify: `README.md` to document the Phase 13 gate.
- Modify: `tasks/todo.md`, `tasks/clawperch-v5-development-checklist.md`, and `tasks/next-startup-prompt.md` for checkpoint handoff.

## Scope Guardrails

- Do not enable logs ingestion.
- Do not enable `local-guarded` mutations.
- Do not enable dangerous command execution.
- Do not broaden Local Scanner access.
- Do not add new retention behavior beyond running the existing Phase 11 gate.
- Do not persist raw prompts, full commands, full log bodies, scanner file contents, adapter stdout/stderr, raw provider payloads, or absolute local paths.
- Do not upload Phase 12 safety manifest artifacts from CI.

### Task 1: Planning Checkpoint

**Files:**
- Create: `docs/architecture/adr-0010-ci-safety-gate-refresh.md`
- Create: `docs/superpowers/specs/2026-07-26-clawperch-v5-ci-safety-gate-refresh-design.md`
- Create: `docs/superpowers/plans/2026-07-26-clawperch-v5-phase13-ci-safety-gate-refresh.md`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`
- Modify: `tasks/next-startup-prompt.md`

- [ ] **Step 1: Write ADR 0010 and the Phase 13 spec**

Document the CI safety-gate refresh, latest gate chain, ordering requirements, non-goals, blocked scopes, and artifact-upload ban.

- [ ] **Step 2: Write this implementation plan**

Include exact files, Red gate behavior, workflow implementation, verification commands, and checkpoint handoff rules.

- [ ] **Step 3: Update status trackers**

Add Phase 13 planning status to:

```text
tasks/todo.md
tasks/clawperch-v5-development-checklist.md
tasks/next-startup-prompt.md
```

- [ ] **Step 4: Run docs checks**

Run:

```bash
python3 - <<'PY'
from pathlib import Path

terms = ["T" + "BD", "TO" + "DO", "FIX" + "ME", "fill " + "in"]
paths = [
    Path("docs/architecture/adr-0010-ci-safety-gate-refresh.md"),
    Path("docs/superpowers/specs/2026-07-26-clawperch-v5-ci-safety-gate-refresh-design.md"),
    Path("docs/superpowers/plans/2026-07-26-clawperch-v5-phase13-ci-safety-gate-refresh.md"),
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

- [ ] **Step 5: Commit planning checkpoint**

Run:

```bash
git add docs/architecture/adr-0010-ci-safety-gate-refresh.md docs/superpowers/specs/2026-07-26-clawperch-v5-ci-safety-gate-refresh-design.md docs/superpowers/plans/2026-07-26-clawperch-v5-phase13-ci-safety-gate-refresh.md tasks/todo.md tasks/clawperch-v5-development-checklist.md tasks/next-startup-prompt.md
git commit -m "docs: 规划 Phase 13 CI 安全门禁刷新"
```

### Task 2: Phase 13 Red Verification Gate

**Files:**
- Create: `scripts/verify_phase13_ci_safety_gate_refresh.py`
- Modify: `package.json`

- [ ] **Step 1: Add the failing verifier**

Create `scripts/verify_phase13_ci_safety_gate_refresh.py` with checks equivalent to:

```python
PACKAGE_JSON = ROOT / "package.json"
WORKFLOW = ROOT / ".github" / "workflows" / "release-gates.yml"
ADR = ROOT / "docs" / "architecture" / "adr-0010-ci-safety-gate-refresh.md"
SPEC = ROOT / "docs" / "superpowers" / "specs" / "2026-07-26-clawperch-v5-ci-safety-gate-refresh-design.md"
PLAN = ROOT / "docs" / "superpowers" / "plans" / "2026-07-26-clawperch-v5-phase13-ci-safety-gate-refresh.md"
```

Required workflow tokens:

```python
REQUIRED_WORKFLOW_TOKENS = [
    "pull_request:",
    "push:",
    "workflow_dispatch:",
    "pnpm install --frozen-lockfile",
    "pnpm verify:phase9-diagnostics-gate",
    "pnpm verify:phase11-age-retention-gate",
    "pnpm verify:phase12-safety-manifest-gate",
    "pnpm verify:phase8-release-gate",
    "playwright install --with-deps chromium",
    "contents: read",
]
```

The verifier must reject:

```text
pnpm verify:v5-release
actions/upload-artifact
execute_shell_command
```

It must also assert ordering:

```text
phase9 index < phase11 index < phase12 index
playwright install index < phase8 index
```

- [ ] **Step 2: Wire the root script**

Add to root `package.json`:

```json
"verify:phase13-ci-safety-refresh-gate": "python3 scripts/verify_phase13_ci_safety_gate_refresh.py"
```

- [ ] **Step 3: Run the Red verifier**

Run:

```bash
python3 scripts/verify_phase13_ci_safety_gate_refresh.py
```

Expected: fail because `.github/workflows/release-gates.yml` does not yet include `pnpm verify:phase11-age-retention-gate` and `pnpm verify:phase12-safety-manifest-gate`.

### Task 3: CI Workflow Refresh

**Files:**
- Modify: `.github/workflows/release-gates.yml`
- Modify: `README.md`

- [ ] **Step 1: Add Phase 11 fast-gate step**

After the existing Phase 9 step, add:

```yaml
      - name: Run Phase 11 age-retention safety gate
        run: pnpm verify:phase11-age-retention-gate
```

- [ ] **Step 2: Add Phase 12 fast-gate step**

After the Phase 11 step, add:

```yaml
      - name: Run Phase 12 safety manifest gate
        run: pnpm verify:phase12-safety-manifest-gate
```

Do not add `actions/upload-artifact`. Phase 12 dry-run artifacts stay ignored local workspace artifacts.

- [ ] **Step 3: Document Phase 13**

Add a README section:

```markdown
### Phase 13 CI Safety Gate Refresh

```bash
pnpm verify:phase13-ci-safety-refresh-gate
```

The Phase 13 gate proves CI runs the latest Phase 9/11/12 fast safety chain and keeps Phase 8 on main/manual paths without enabling new runtime capabilities or uploading raw artifacts.
```

- [ ] **Step 4: Run Green Phase 13 verifier**

Run:

```bash
pnpm verify:phase13-ci-safety-refresh-gate
```

Expected: PASS.

### Task 4: Final Verification and Handoff

**Files:**
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`
- Modify: `tasks/next-startup-prompt.md`

- [ ] **Step 1: Run final verification**

Run:

```bash
pnpm verify:phase13-ci-safety-refresh-gate
pnpm verify:phase12-safety-manifest-gate
pnpm verify:phase11-age-retention-gate
pnpm verify:phase10-ci-gate
pnpm verify:phase9-diagnostics-gate
pnpm verify:phase8-release-gate
git diff --check
```

Expected: all PASS.

- [ ] **Step 2: Update handoff docs**

Record:

```text
Phase 13 CI Safety Gate Refresh checkpoint
Red evidence
Green verification evidence
completed scope
not completed blocked scopes
next-startup prompt
```

- [ ] **Step 3: Commit implementation checkpoint**

Run:

```bash
git add scripts/verify_phase13_ci_safety_gate_refresh.py package.json .github/workflows/release-gates.yml README.md tasks/todo.md tasks/clawperch-v5-development-checklist.md tasks/next-startup-prompt.md
git commit -m "ci: 刷新 Phase 13 安全门禁链路"
```

## Self-Review Checklist for Implementers

- [ ] Phase 13 starts from Red verification before workflow changes.
- [ ] `release-gates.yml` keeps Phase 9, adds Phase 11, then adds Phase 12 in that order.
- [ ] Phase 8 remains main/manual only and still installs Playwright before running.
- [ ] `pnpm verify:v5-release` is not added to pull-request CI.
- [ ] `actions/upload-artifact` is not added.
- [ ] No logs ingestion, local-guarded mutation, dangerous command execution, broad scanner access, new retention mode, or raw payload persistence is enabled.
- [ ] Checkpoint status docs list completed and unfinished Phase 13 work with verification evidence.
