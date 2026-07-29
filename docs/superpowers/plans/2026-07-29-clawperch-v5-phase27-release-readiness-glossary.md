# ClawPerch V5 Phase 27 Release Readiness Glossary Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a sanitized static release readiness glossary and render it in Settings without enabling runtime/source/command/scanner/retention/export/archive behavior.

**Architecture:** Keep the existing release readiness JSON files as checked-in sources. Add a checked-in glossary JSON, extend the existing offline generator with an optional glossary mode after troubleshooting, render read-only glossary rows in Settings, and add a Phase 27 verifier that calls the upstream Phase 26 gate while preventing circular dependencies.

**Tech Stack:** JSON release metadata, Python generator/verifier and pytest, React/TypeScript Settings metadata, Vitest/React Testing Library, pnpm workspace scripts, Markdown status docs.

---

## Files

- Create: `docs/architecture/adr-0024-release-readiness-glossary.md`
- Create: `docs/superpowers/specs/2026-07-29-clawperch-v5-release-readiness-glossary-design.md`
- Create: `docs/superpowers/plans/2026-07-29-clawperch-v5-phase27-release-readiness-glossary.md`
- Create: `docs/release/clawperch-v5-release-readiness-glossary.json`
- Create: `scripts/verify_phase27_release_readiness_glossary.py`
- Create: `scripts/tests/test_phase27_release_readiness_glossary.py`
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
- Do not export files, create archives, or add download behavior.
- Do not add external-link behavior from Settings.
- Do not store raw command output, raw provider payloads, local paths, prompts, logs, scanner file contents, adapter stdout/stderr, or full shell commands.
- Keep Settings release readiness inert and read-only.

### Task 1: Planning and Red-Test Checkpoint

**Files:**
- Create: `docs/architecture/adr-0024-release-readiness-glossary.md`
- Create: `docs/superpowers/specs/2026-07-29-clawperch-v5-release-readiness-glossary-design.md`
- Create: `docs/superpowers/plans/2026-07-29-clawperch-v5-phase27-release-readiness-glossary.md`
- Modify: `apps/desktop/src/features/settings/releaseReadiness.test.ts`
- Modify: `apps/desktop/src/features/settings/SettingsPanel.test.tsx`
- Create: `scripts/tests/test_phase27_release_readiness_glossary.py`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`

- [ ] **Step 1: Add the Red metadata test**

Add assertions that `releaseReadiness.glossarySchemaVersion` equals `clawperch.release-readiness-glossary.v1`, `glossaryCountLabel` equals `术语表 7 项`, and `glossaryItems` use the exact ordered ids:

```typescript
[
  "fixture-mode",
  "local-readonly-provider",
  "local-scanner-allowlist",
  "command-broker-dangerous-block",
  "raw-payload-redaction",
  "static-release-metadata",
  "handoff-freshness",
]
```

- [ ] **Step 2: Add the Red SettingsPanel test**

Add assertions that Settings renders `发布术语表`, `术语表 7 项`, `Fixture mode`, `Raw payload redaction`, and does not render `导出术语表` or `运行术语门禁` buttons.

- [ ] **Step 3: Add the Red pytest**

```python
from __future__ import annotations

import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
VERIFIER = ROOT / "scripts" / "verify_phase27_release_readiness_glossary.py"


def test_phase27_release_readiness_glossary_runs() -> None:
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
python3 -m pytest scripts/tests/test_phase27_release_readiness_glossary.py -q
```

Expected: frontend tests fail because glossary metadata/UI are missing; pytest fails because the Phase 27 verifier does not exist.

- [ ] **Step 5: Run planning checks**

Run:

```bash
python3 - <<'PY'
from pathlib import Path
paths = [
    Path("docs/architecture/adr-0024-release-readiness-glossary.md"),
    Path("docs/superpowers/specs/2026-07-29-clawperch-v5-release-readiness-glossary-design.md"),
    Path("docs/superpowers/plans/2026-07-29-clawperch-v5-phase27-release-readiness-glossary.md"),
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
git add docs/architecture/adr-0024-release-readiness-glossary.md docs/superpowers/specs/2026-07-29-clawperch-v5-release-readiness-glossary-design.md docs/superpowers/plans/2026-07-29-clawperch-v5-phase27-release-readiness-glossary.md apps/desktop/src/features/settings/releaseReadiness.test.ts apps/desktop/src/features/settings/SettingsPanel.test.tsx scripts/tests/test_phase27_release_readiness_glossary.py tasks/todo.md tasks/clawperch-v5-development-checklist.md
git commit -m "docs: 规划 Phase 27 发布术语表"
```

Expected: commit succeeds and intentionally leaves Phase 27 Red tests failing until implementation starts.

### Task 2: Glossary Metadata Implementation

**Files:**
- Create: `docs/release/clawperch-v5-release-readiness-glossary.json`
- Modify: `scripts/generate_phase18_release_readiness_metadata.py`
- Modify: `apps/desktop/src/features/settings/releaseReadiness.ts`
- Modify: `apps/desktop/src/features/settings/SettingsPanel.tsx`

- [ ] **Step 1: Add the sanitized glossary JSON**

Create seven ordered glossary items with ids `fixture-mode`, `local-readonly-provider`, `local-scanner-allowlist`, `command-broker-dangerous-block`, `raw-payload-redaction`, `static-release-metadata`, and `handoff-freshness`. Use sanitized text and `pnpm verify:*` labels only.

- [ ] **Step 2: Extend the offline generator**

Add `--include-glossary`. It requires `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting`, reads the glossary JSON, validates schema/order/terms/meanings/safe-use guidance/evidence commands/blocked scopes/redaction flags, and renders glossary fields into `releaseReadiness.ts`.

- [ ] **Step 3: Render read-only Settings glossary**

Add an inert `发布术语表` section under the existing release-readiness panel. Render terms, meaning text, safe-use text, and evidence command labels as text only.

- [ ] **Step 4: Run focused Green frontend tests**

Run:

```bash
python3 scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary
pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel
```

Expected: both frontend tests pass.

### Task 3: Phase 27 Verifier and Documentation

**Files:**
- Create: `scripts/verify_phase27_release_readiness_glossary.py`
- Modify: `package.json`
- Modify: `README.md`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`
- Modify: `tasks/next-startup-prompt.md`

- [ ] **Step 1: Add the root package script**

Add:

```json
"verify:phase27-release-readiness-glossary-gate": "python3 scripts/verify_phase27_release_readiness_glossary.py"
```

- [ ] **Step 2: Implement the Phase 27 verifier**

The verifier checks required files, glossary schema, item order, term/meaning/safe-use text, evidence command labels, blocked scopes, redaction flags, generated metadata sync, Settings inertness, README/status docs, Phase 26 upstream gate, no Phase 18/19/20/21/22/23/24/25/26 circular dependency, Phase 26 generator independence, and `git diff --check`.

- [ ] **Step 3: Document Phase 27 in README**

Add a `### Phase 27 Release Readiness Glossary` section with the root gate command and blocked-scope summary.

- [ ] **Step 4: Update status docs**

Record planning/Red checkpoint, implementation scope, Red evidence, Green evidence, unchanged blocked scopes, and next-startup prompt.

- [ ] **Step 5: Run Green Phase 27 verification**

Run:

```bash
python3 -m pytest scripts/tests/test_phase27_release_readiness_glossary.py -q
pnpm verify:phase27-release-readiness-glossary-gate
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
python3 -m pytest scripts/tests/test_phase27_release_readiness_glossary.py -q
pnpm verify:phase27-release-readiness-glossary-gate
pnpm verify:phase13-ci-safety-refresh-gate
pnpm verify:phase12-safety-manifest-gate
pnpm verify:phase11-age-retention-gate
pnpm verify:phase10-ci-gate
pnpm verify:phase9-diagnostics-gate
pnpm verify:phase8-release-gate
pnpm --filter @clawperch/desktop typecheck
python3 -m py_compile scripts/generate_phase18_release_readiness_metadata.py scripts/verify_phase27_release_readiness_glossary.py
pnpm verify:sensitive
git diff --check
```

Expected: all commands pass. The Phase 27 gate also runs Phase 26/25/24/23/22/21/20/19/18/17/16/15/14 upstream gates.

- [ ] **Step 2: Review the diff for boundary drift**

Inspect the diff for Tauri command additions, source reads, Command Broker changes, scanner expansion, retention changes, raw output/payload retention, CI artifact upload, export/archive behavior, external-link behavior, or non-inert Settings actions.

- [ ] **Step 3: Commit implementation checkpoint**

Run:

```bash
git add docs/release/clawperch-v5-release-readiness-glossary.json scripts/generate_phase18_release_readiness_metadata.py apps/desktop/src/features/settings/releaseReadiness.ts apps/desktop/src/features/settings/SettingsPanel.tsx scripts/verify_phase27_release_readiness_glossary.py package.json README.md tasks/todo.md tasks/clawperch-v5-development-checklist.md tasks/next-startup-prompt.md
git commit -m "feat: 添加 Phase 27 发布术语表"
```

Expected: commit succeeds after the full Phase 27 verification chain passes.

## Self-Review Checklist for Implementers

- [ ] ADR/spec/plan name Phase 27 consistently and contain no placeholder tokens.
- [ ] Red tests fail for missing generated glossary fields, missing Settings UI, and missing verifier.
- [ ] Glossary JSON stores sanitized operator terminology only.
- [ ] Generator requires troubleshooting metadata before glossary metadata and keeps earlier include modes independent.
- [ ] Settings renders text only and adds no buttons, IPC, file reads, shell execution, export, archive, upload, retention, external links, or gate-running behavior.
- [ ] Phase 27 verifier calls the upstream Phase 26 gate and proves Phase 18-26 gates do not depend on Phase 27.
- [ ] Final verification includes focused tests, Phase 27 gate, explicit upstream gates, desktop typecheck, Python compile, sensitive scan, and `git diff --check`.
