# ClawPerch V5 Phase 28 Release Evidence Catalog Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a sanitized static release evidence catalog and render it in Settings without enabling runtime/source/command/scanner/retention/export/archive/external-link behavior.

**Architecture:** Keep the existing release readiness JSON files as checked-in sources. Add a checked-in evidence catalog JSON, extend the existing offline generator with an optional evidence-catalog mode after glossary, render read-only evidence rows in Settings, and add a Phase 28 verifier that calls the upstream Phase 27 gate while preventing circular dependencies.

**Tech Stack:** JSON release metadata, Python generator/verifier and pytest, React/TypeScript Settings metadata, Vitest/React Testing Library, pnpm workspace scripts, Markdown status docs.

---

## Files

- Create: `docs/architecture/adr-0025-release-evidence-catalog.md`
- Create: `docs/superpowers/specs/2026-07-29-clawperch-v5-release-evidence-catalog-design.md`
- Create: `docs/superpowers/plans/2026-07-29-clawperch-v5-phase28-release-evidence-catalog.md`
- Create: `docs/release/clawperch-v5-release-evidence-catalog.json`
- Create: `scripts/verify_phase28_release_evidence_catalog.py`
- Create: `scripts/tests/test_phase28_release_evidence_catalog.py`
- Modify: `scripts/generate_phase18_release_readiness_metadata.py`
- Modify: `apps/desktop/src/features/settings/releaseReadiness.ts`
- Modify: `apps/desktop/src/features/settings/releaseReadiness.test.ts`
- Modify: `apps/desktop/src/features/settings/SettingsPanel.tsx`
- Modify: `apps/desktop/src/features/settings/SettingsPanel.test.tsx`
- Modify: `package.json`
- Modify: `README.md`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`
- Modify: `tasks/next-startup-prompt.md`

## Scope Guardrails

- Do not add or modify Tauri commands.
- Do not read real provider sources.
- Do not add SQLite tables or retention behavior.
- Do not add Command Broker actions.
- Do not upload CI artifacts.
- Do not export files, create archives, open external links, or open local files.
- Do not add Settings actions that run gates.
- Do not store raw command output, raw provider payloads, local paths, prompts, logs, scanner file contents, adapter stdout/stderr, or full shell commands.
- Keep Settings release readiness inert and read-only.

### Task 1: Planning and Red-Test Checkpoint

**Files:**
- Create: `docs/architecture/adr-0025-release-evidence-catalog.md`
- Create: `docs/superpowers/specs/2026-07-29-clawperch-v5-release-evidence-catalog-design.md`
- Create: `docs/superpowers/plans/2026-07-29-clawperch-v5-phase28-release-evidence-catalog.md`
- Modify: `apps/desktop/src/features/settings/releaseReadiness.test.ts`
- Modify: `apps/desktop/src/features/settings/SettingsPanel.test.tsx`
- Create: `scripts/tests/test_phase28_release_evidence_catalog.py`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`

- [ ] **Step 1: Add the Red metadata test**

Add assertions that `releaseReadiness.evidenceCatalogSchemaVersion` equals `clawperch.release-evidence-catalog.v1`, `evidenceCatalogCountLabel` equals `证据目录 6 项`, and `evidenceCatalogItems` use the exact ordered ids:

```typescript
[
  "gate-chain-evidence",
  "static-metadata-evidence",
  "handoff-evidence",
  "release-candidate-evidence",
  "sensitive-boundary-evidence",
  "troubleshooting-evidence",
]
```

- [ ] **Step 2: Add the Red SettingsPanel test**

Add assertions that Settings renders `发布证据目录`, `证据目录 6 项`, `Gate chain evidence`, `Sensitive boundary evidence`, and does not render `导出证据目录` or `运行证据目录门禁` buttons.

- [ ] **Step 3: Add the Red pytest**

```python
from __future__ import annotations

import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
VERIFIER = ROOT / "scripts" / "verify_phase28_release_evidence_catalog.py"


def test_phase28_release_evidence_catalog_runs() -> None:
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

- [ ] **Step 4: Run the Red tests**

Run:

```bash
pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel
python3 -m pytest scripts/tests/test_phase28_release_evidence_catalog.py -q
```

Expected: frontend tests fail because evidence catalog metadata/UI are missing; pytest fails because the Phase 28 verifier does not exist.

- [ ] **Step 5: Run planning checks**

Run:

```bash
python3 - <<'PY'
from pathlib import Path
paths = [
    Path("docs/architecture/adr-0025-release-evidence-catalog.md"),
    Path("docs/superpowers/specs/2026-07-29-clawperch-v5-release-evidence-catalog-design.md"),
    Path("docs/superpowers/plans/2026-07-29-clawperch-v5-phase28-release-evidence-catalog.md"),
]
bad = []
for path in paths:
    text = path.read_text()
    for token in ["TB" + "D", "TO" + "DO", "FIX" + "ME", "fill" + " in"]:
        if token in text:
            bad.append(f"{path}: {token}")
if bad:
    raise SystemExit("\n".join(bad))
PY
git diff --check
```

Expected: no placeholder tokens and no whitespace errors.

- [ ] **Step 6: Commit planning and Red-test checkpoint**

Run:

```bash
git add docs/architecture/adr-0025-release-evidence-catalog.md docs/superpowers/specs/2026-07-29-clawperch-v5-release-evidence-catalog-design.md docs/superpowers/plans/2026-07-29-clawperch-v5-phase28-release-evidence-catalog.md apps/desktop/src/features/settings/releaseReadiness.test.ts apps/desktop/src/features/settings/SettingsPanel.test.tsx scripts/tests/test_phase28_release_evidence_catalog.py tasks/todo.md tasks/clawperch-v5-development-checklist.md
git commit -m "docs: 规划 Phase 28 发布证据目录"
```

Expected: commit succeeds and intentionally leaves Phase 28 Red tests failing until implementation starts.

### Task 2: Evidence Catalog Metadata Implementation

**Files:**
- Create: `docs/release/clawperch-v5-release-evidence-catalog.json`
- Modify: `scripts/generate_phase18_release_readiness_metadata.py`
- Modify: `apps/desktop/src/features/settings/releaseReadiness.ts`
- Modify: `apps/desktop/src/features/settings/SettingsPanel.tsx`

- [ ] **Step 1: Add the sanitized evidence catalog JSON**

Create six ordered evidence catalog items with ids `gate-chain-evidence`, `static-metadata-evidence`, `handoff-evidence`, `release-candidate-evidence`, `sensitive-boundary-evidence`, and `troubleshooting-evidence`. Use repository-relative paths, sanitized purpose text, and `pnpm verify:*` labels only.

- [ ] **Step 2: Extend the offline generator**

Add `--include-evidence-catalog`. It requires `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary`, reads the evidence catalog JSON, validates schema/order/labels/repository-relative artifact paths/review-purpose text/evidence commands/blocked scopes/redaction flags, and renders evidence catalog fields into `releaseReadiness.ts`.

- [ ] **Step 3: Render read-only Settings evidence catalog**

Add an inert `发布证据目录` section under the existing release-readiness panel. Render labels, artifact paths, review-purpose text, and evidence command labels as text only.

- [ ] **Step 4: Run focused Green frontend tests**

Run:

```bash
python3 scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog
pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel
```

Expected: both frontend tests pass.

### Task 3: Phase 28 Verifier and Documentation

**Files:**
- Create: `scripts/verify_phase28_release_evidence_catalog.py`
- Modify: `package.json`
- Modify: `README.md`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`
- Modify: `tasks/next-startup-prompt.md`

- [ ] **Step 1: Add the root package script**

Add:

```json
"verify:phase28-release-evidence-catalog-gate": "python3 scripts/verify_phase28_release_evidence_catalog.py"
```

- [ ] **Step 2: Implement the Phase 28 verifier**

The verifier checks required files, evidence catalog schema, item order, repository-relative artifact paths, review-purpose text, evidence command labels, blocked scopes, redaction flags, generated metadata sync, Settings inertness, README/status docs, Phase 27 upstream gate, no Phase 18/19/20/21/22/23/24/25/26/27 circular dependency, Phase 27 generator independence, and `git diff --check`.

- [ ] **Step 3: Document Phase 28 in README**

Add a `### Phase 28 Release Evidence Catalog` section with the root gate command and blocked-scope summary.

- [ ] **Step 4: Update status docs**

Record planning/Red checkpoint, implementation scope, Red evidence, Green evidence, unchanged blocked scopes, and next-startup prompt.

- [ ] **Step 5: Run Green Phase 28 verification**

Run:

```bash
python3 -m pytest scripts/tests/test_phase28_release_evidence_catalog.py -q
pnpm verify:phase28-release-evidence-catalog-gate
```

Expected: both pass.

### Task 4: Final Verification, Review, and Handoff

**Files:**
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`
- Modify: `tasks/next-startup-prompt.md`

- [ ] **Step 1: Run final verification chain**

Run:

```bash
python3 -m pytest scripts/tests/test_phase28_release_evidence_catalog.py -q
pnpm verify:phase28-release-evidence-catalog-gate
pnpm verify:phase13-ci-safety-refresh-gate
pnpm verify:phase12-safety-manifest-gate
pnpm verify:phase11-age-retention-gate
pnpm verify:phase10-ci-gate
pnpm verify:phase9-diagnostics-gate
pnpm verify:phase8-release-gate
pnpm --filter @clawperch/desktop typecheck
python3 -m py_compile scripts/generate_phase18_release_readiness_metadata.py scripts/verify_phase28_release_evidence_catalog.py
pnpm verify:sensitive
git diff --check
```

Expected: all commands pass. The Phase 28 gate also runs Phase 27/26/25/24/23/22/21/20/19/18/17/16/15/14 upstream gates.

- [ ] **Step 2: Review the diff for boundary drift**

Inspect the diff for Tauri command additions, source reads, Command Broker changes, scanner expansion, retention changes, raw output/payload retention, CI artifact upload, export/archive behavior, external-link behavior, local file-open behavior, or non-inert Settings actions.

- [ ] **Step 3: Commit implementation checkpoint**

Run:

```bash
git add docs/release/clawperch-v5-release-evidence-catalog.json scripts/generate_phase18_release_readiness_metadata.py apps/desktop/src/features/settings/releaseReadiness.ts apps/desktop/src/features/settings/SettingsPanel.tsx scripts/verify_phase28_release_evidence_catalog.py package.json README.md tasks/todo.md tasks/clawperch-v5-development-checklist.md tasks/next-startup-prompt.md
git commit -m "feat: 添加 Phase 28 发布证据目录"
```

Expected: commit succeeds.

## Definition of Done

- [ ] ADR 0025, Phase 28 spec, and Phase 28 plan exist and contain no placeholders.
- [ ] Red tests fail for missing generated evidence catalog fields, missing Settings UI, and missing verifier.
- [ ] Evidence catalog JSON stores sanitized labels, repository-relative artifact paths, review-purpose text, and `pnpm verify:*` labels only.
- [ ] Generator requires glossary metadata before evidence catalog metadata and keeps earlier include modes independent.
- [ ] Settings renders `发布证据目录` as inert text only.
- [ ] Phase 28 gate and final verification chain pass.
