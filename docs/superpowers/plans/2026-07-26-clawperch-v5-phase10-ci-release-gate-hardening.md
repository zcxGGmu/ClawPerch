# ClawPerch V5 Phase 10 CI Release Gate Hardening Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add CI wiring for existing ClawPerch safety and release gates so marker scanning, diagnostic retention, dangerous-command blocking, and read-only real-source gates are enforced automatically.

**Architecture:** Keep the local verification scripts as the source of truth. GitHub Actions installs the repo toolchain and calls Phase 9 on pull requests plus Phase 8 on main/manual runs. A focused Phase 10 verification script proves the workflow is wired without enabling new runtime capabilities.

**Tech Stack:** GitHub Actions YAML, pnpm, Python verification script, Rust stable toolchain, Playwright Chromium dependency installation, existing Phase 8/9 gates.

---

## Files

- Create: `docs/architecture/adr-0007-ci-release-gate-hardening.md`
- Create: `docs/superpowers/specs/2026-07-26-clawperch-v5-ci-release-gate-hardening-design.md`
- Create: `docs/superpowers/plans/2026-07-26-clawperch-v5-phase10-ci-release-gate-hardening.md`
- Create: `scripts/verify_phase10_ci_release_gate.py`
- Create: `.github/workflows/release-gates.yml`
- Modify: `package.json`
- Modify: `README.md`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`
- Modify: `tasks/next-startup-prompt.md`

### Task 1: ADR, Spec, Plan, and Planning Status

**Files:**
- Create: `docs/architecture/adr-0007-ci-release-gate-hardening.md`
- Create: `docs/superpowers/specs/2026-07-26-clawperch-v5-ci-release-gate-hardening-design.md`
- Create: `docs/superpowers/plans/2026-07-26-clawperch-v5-phase10-ci-release-gate-hardening.md`
- Modify: `tasks/todo.md`

- [ ] **Step 1: Write ADR 0007 and Phase 10 spec**

Document that Phase 10 adds CI automation only and keeps these scopes blocked:

```text
logs ingestion
local-guarded mutations
dangerous command execution
broad scanner access
age-based diagnostic retention
raw provider payload persistence
```

- [ ] **Step 2: Write this implementation plan**

Include exact Red test evidence, workflow commands, verification commands, and handoff requirements.

- [ ] **Step 3: Update `tasks/todo.md` with the Phase 10 plan**

Add a Phase 10 section with checkboxes for docs, Red gate, workflow implementation, Green verification, status docs, and Chinese commit.

- [ ] **Step 4: Run docs whitespace check**

Run:

```bash
git diff --check
```

Expected: PASS.

### Task 2: Phase 10 Red Gate

**Files:**
- Create: `scripts/verify_phase10_ci_release_gate.py`
- Modify: `package.json`

- [ ] **Step 1: Add the Phase 10 verification script**

The script checks:

```text
package.json exposes verify:phase10-ci-gate
ADR/spec/plan include blocked-scope tokens
.github/workflows/release-gates.yml exists
workflow includes pull_request, push, workflow_dispatch
workflow includes pnpm install --frozen-lockfile
workflow includes pnpm verify:phase9-diagnostics-gate
workflow includes pnpm verify:phase8-release-gate
workflow installs Playwright Chromium dependencies before Phase 8
workflow avoids pnpm verify:v5-release in pull-request path
git diff --check passes
```

- [ ] **Step 2: Add the root package script**

Add:

```json
"verify:phase10-ci-gate": "python3 scripts/verify_phase10_ci_release_gate.py"
```

- [ ] **Step 3: Run Red gate**

Run:

```bash
python3 scripts/verify_phase10_ci_release_gate.py
```

Expected: FAIL because `.github/workflows/release-gates.yml` does not exist.

### Task 3: GitHub Actions Workflow

**Files:**
- Create: `.github/workflows/release-gates.yml`

- [ ] **Step 1: Add fast safety gate job**

Create a job that runs on pull request, `main`, `codex/**`, and manual dispatch:

```bash
pnpm install --frozen-lockfile
pnpm verify:phase9-diagnostics-gate
```

- [ ] **Step 2: Add read-only real-source gate job**

Create a heavier job for `main` and manual dispatch:

```bash
pnpm --filter @clawperch/desktop exec playwright install --with-deps chromium
pnpm verify:phase8-release-gate
```

- [ ] **Step 3: Run Green Phase 10 gate**

Run:

```bash
pnpm verify:phase10-ci-gate
```

Expected: PASS.

### Task 4: Verification and Handoff

**Files:**
- Modify: `README.md`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`
- Modify: `tasks/next-startup-prompt.md`

- [ ] **Step 1: Document the CI gate**

Update README with:

```bash
pnpm verify:phase10-ci-gate
```

Explain that Phase 10 wires Phase 9 into PR/push CI and Phase 8 into main/manual CI without enabling new runtime capabilities.

- [ ] **Step 2: Run final verification**

Run:

```bash
pnpm verify:phase10-ci-gate
pnpm verify:phase9-diagnostics-gate
pnpm verify:phase8-release-gate
git diff --check
```

Expected: all PASS.

- [ ] **Step 3: Update status documents and next startup prompt**

Record:

```text
Phase 10 CI Release Gate Hardening checkpoint
completed scope
not completed blocked scopes
verification evidence
latest commit after commit
```

- [ ] **Step 4: Commit**

Run:

```bash
git add docs/architecture/adr-0007-ci-release-gate-hardening.md docs/superpowers/specs/2026-07-26-clawperch-v5-ci-release-gate-hardening-design.md docs/superpowers/plans/2026-07-26-clawperch-v5-phase10-ci-release-gate-hardening.md scripts/verify_phase10_ci_release_gate.py .github/workflows/release-gates.yml package.json README.md tasks/todo.md tasks/clawperch-v5-development-checklist.md tasks/next-startup-prompt.md
git commit -m "ci: 添加 Phase 10 发布门禁自动化"
```
