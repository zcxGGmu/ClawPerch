# ClawPerch V5 Phase 18 Release Readiness Metadata Sync Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Generate the Settings release-readiness static metadata from the checked-in safety gate index so Phase 17 UI data cannot drift silently.

**Architecture:** Keep `docs/release/clawperch-v5-safety-gate-index.json` as the reviewable source for gate ordering, commands, blocked scopes, redaction flags, schema version, and update date. Add an offline Python generator with `--check`, update the static frontend module with generated provenance fields, and add a Phase 18 verifier that runs the generator check plus the upstream Phase 17 gate.

**Tech Stack:** Python 3 standard library, React, TypeScript, Vitest/React Testing Library, pnpm workspace scripts, existing Phase 17/16/15/14/13/12/11/10/9/8 safety gates.

---

## Files

- Create: `docs/architecture/adr-0015-release-readiness-metadata-sync.md`.
- Create: `docs/superpowers/specs/2026-07-27-clawperch-v5-release-readiness-metadata-sync-design.md`.
- Create: `docs/superpowers/plans/2026-07-27-clawperch-v5-phase18-release-readiness-metadata-sync.md`.
- Create: `apps/desktop/src/features/settings/releaseReadiness.test.ts`.
- Create: `scripts/tests/test_phase18_release_readiness_metadata_sync.py`.
- Create: `scripts/generate_phase18_release_readiness_metadata.py`.
- Create: `scripts/verify_phase18_release_readiness_metadata_sync.py`.
- Modify: `apps/desktop/src/features/settings/releaseReadiness.ts`.
- Modify: `apps/desktop/src/features/settings/SettingsPanel.tsx`.
- Modify: `apps/desktop/src/features/settings/SettingsPanel.test.tsx`.
- Modify: `package.json`.
- Modify: `README.md`.
- Modify: `tasks/todo.md`.
- Modify: `tasks/clawperch-v5-development-checklist.md`.
- Modify: `tasks/next-startup-prompt.md`.

## Scope Guardrails

- Do not add Tauri commands or frontend service calls.
- Do not read `docs/release/clawperch-v5-safety-gate-index.json` at app runtime.
- Do not run package scripts from the app.
- Do not enable logs ingestion.
- Do not enable local-guarded mutations.
- Do not enable dangerous command execution.
- Do not expand Local Scanner reach.
- Do not add new retention behavior.
- Do not retain raw command output.
- Do not upload CI artifacts.
- Do not change Runtime Snapshot, source config, adapter provider, Command Broker, SQLite retention, or real-source behavior.

### Task 1: Planning and Red-Test Checkpoint

**Files:**
- Create: `docs/architecture/adr-0015-release-readiness-metadata-sync.md`
- Create: `docs/superpowers/specs/2026-07-27-clawperch-v5-release-readiness-metadata-sync-design.md`
- Create: `docs/superpowers/plans/2026-07-27-clawperch-v5-phase18-release-readiness-metadata-sync.md`
- Create: `apps/desktop/src/features/settings/releaseReadiness.test.ts`
- Create: `scripts/tests/test_phase18_release_readiness_metadata_sync.py`
- Modify: `apps/desktop/src/features/settings/SettingsPanel.test.tsx`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`
- Modify: `tasks/next-startup-prompt.md`

- [ ] **Step 1: Write ADR 0015**

Document why generated static metadata is needed, why offline generation avoids runtime expansion, and which high-risk capabilities remain blocked.

- [ ] **Step 2: Write the Phase 18 design spec**

Define the generator contract, runtime boundary, Red tests, final verification commands, blocked scopes, and the circularity rule that Phase 17 must not depend on Phase 18.

- [ ] **Step 3: Write this implementation plan**

Include exact file paths, Red tests, implementation files, verification commands, status docs, and Chinese commit messages.

- [ ] **Step 4: Add the Red releaseReadiness unit test**

Create `apps/desktop/src/features/settings/releaseReadiness.test.ts`:

```ts
import { describe, expect, it } from "vitest";

import { releaseReadiness } from "./releaseReadiness";

describe("releaseReadiness generated metadata", () => {
  it("records deterministic offline sync provenance", () => {
    expect(releaseReadiness.sourceSchemaVersion).toBe("clawperch.safety-gate-index.v1");
    expect(releaseReadiness.sourceUpdatedAt).toBe("2026-07-26");
    expect(releaseReadiness.generatedBy).toBe("scripts/generate_phase18_release_readiness_metadata.py");
    expect(releaseReadiness.syncModeLabel).toBe(
      "静态同步版本 clawperch.release-readiness.generated.v1",
    );
  });

  it("keeps gate commands synchronized with the indexed safety chain", () => {
    expect(releaseReadiness.gates.map((gate) => gate.command)).toEqual([
      "pnpm verify:phase16-safety-index-gate",
      "pnpm verify:phase15-safety-handoff-gate",
      "pnpm verify:phase14-safety-chain-gate",
      "pnpm verify:phase13-ci-safety-refresh-gate",
      "pnpm verify:phase12-safety-manifest-gate",
      "pnpm verify:phase11-age-retention-gate",
      "pnpm verify:phase10-ci-gate",
      "pnpm verify:phase9-diagnostics-gate",
      "pnpm verify:phase8-release-gate",
    ]);
  });
});
```

- [ ] **Step 5: Add the Red SettingsPanel assertion**

Append this assertion to the existing Phase 17 release-readiness test in `apps/desktop/src/features/settings/SettingsPanel.test.tsx`:

```tsx
expect(
  screen.getByText("静态同步版本 clawperch.release-readiness.generated.v1"),
).toBeInTheDocument();
```

- [ ] **Step 6: Add the Red Phase 18 pytest**

Create `scripts/tests/test_phase18_release_readiness_metadata_sync.py`:

```python
from __future__ import annotations

import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
VERIFIER = ROOT / "scripts" / "verify_phase18_release_readiness_metadata_sync.py"


def test_phase18_release_readiness_metadata_sync_runs() -> None:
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

- [ ] **Step 7: Run the Red tests**

Run:

```bash
pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel
python3 -m pytest scripts/tests/test_phase18_release_readiness_metadata_sync.py -q
```

Expected: frontend tests fail because generated sync fields and marker copy are missing; pytest fails because `scripts/verify_phase18_release_readiness_metadata_sync.py` does not exist.

- [ ] **Step 8: Run planning-file checks**

Run:

```bash
python3 - <<'PY'
from pathlib import Path
paths = [
    Path("docs/architecture/adr-0015-release-readiness-metadata-sync.md"),
    Path("docs/superpowers/specs/2026-07-27-clawperch-v5-release-readiness-metadata-sync-design.md"),
    Path("docs/superpowers/plans/2026-07-27-clawperch-v5-phase18-release-readiness-metadata-sync.md"),
    Path("apps/desktop/src/features/settings/releaseReadiness.test.ts"),
    Path("scripts/tests/test_phase18_release_readiness_metadata_sync.py"),
]
needles = ["TB" + "D", "TO" + "DO", "fill " + "in"]
for path in paths:
    text = path.read_text(encoding="utf-8")
    for needle in needles:
        if needle in text:
            raise SystemExit(f"{path} contains placeholder token {needle}")
print("Phase 18 planning files have no placeholder tokens.")
PY
git diff --check
```

Expected: no placeholder tokens and no whitespace errors.

- [ ] **Step 9: Commit planning and Red-test checkpoint**

Run:

```bash
git add docs/architecture/adr-0015-release-readiness-metadata-sync.md docs/superpowers/specs/2026-07-27-clawperch-v5-release-readiness-metadata-sync-design.md docs/superpowers/plans/2026-07-27-clawperch-v5-phase18-release-readiness-metadata-sync.md apps/desktop/src/features/settings/releaseReadiness.test.ts apps/desktop/src/features/settings/SettingsPanel.test.tsx scripts/tests/test_phase18_release_readiness_metadata_sync.py tasks/todo.md tasks/clawperch-v5-development-checklist.md tasks/next-startup-prompt.md
git commit -m "docs: 规划 Phase 18 发布就绪元数据同步"
```

Expected: commit succeeds. This checkpoint intentionally leaves the Phase 18 Red tests failing until implementation starts.

### Task 2: Offline Generator and Static Metadata

**Files:**
- Create: `scripts/generate_phase18_release_readiness_metadata.py`
- Modify: `apps/desktop/src/features/settings/releaseReadiness.ts`

- [ ] **Step 1: Add deterministic generator**

Create `scripts/generate_phase18_release_readiness_metadata.py` with:

- `--check` mode that compares generated content with the checked-in TypeScript file;
- stable output with no wall-clock timestamp;
- validation that all indexed blocked scopes are `blocked`;
- validation that all indexed redaction flags are `false`;
- fixed display label maps for known gate IDs, blocked-scope keys, and redaction keys.

- [ ] **Step 2: Generate metadata**

Run:

```bash
python3 scripts/generate_phase18_release_readiness_metadata.py
python3 scripts/generate_phase18_release_readiness_metadata.py --check
```

Expected: the first command rewrites `releaseReadiness.ts`; the second command exits 0 with synchronized output.

- [ ] **Step 3: Run focused metadata test**

Run:

```bash
pnpm --filter @clawperch/desktop test -- --run releaseReadiness
```

Expected: pass.

### Task 3: Settings Rendering and Phase 18 Gate

**Files:**
- Modify: `apps/desktop/src/features/settings/SettingsPanel.tsx`
- Create: `scripts/verify_phase18_release_readiness_metadata_sync.py`
- Modify: `package.json`
- Modify: `README.md`

- [ ] **Step 1: Render sync marker**

Render `releaseReadiness.syncModeLabel` in the existing `发布就绪` section. Do not add a button or any runtime action.

- [ ] **Step 2: Add root script**

Add to `package.json`:

```json
"verify:phase18-release-readiness-sync-gate": "python3 scripts/verify_phase18_release_readiness_metadata_sync.py"
```

- [ ] **Step 3: Add Phase 18 verifier**

Create `scripts/verify_phase18_release_readiness_metadata_sync.py` that checks:

- required ADR/spec/plan/test/generator/UI files exist;
- package script wiring is exact;
- README and handoff docs mention Phase 18, `pnpm verify:phase18-release-readiness-sync-gate`, startup commands, upstream Phase 17/16/15/14/13/12/11/10/9/8 gates, and blocked scopes;
- generated metadata contains provenance fields, the Phase 16 through Phase 8 chain, blocked scopes, and redaction flags;
- generated metadata contains no forbidden raw-output markers or local paths;
- `SettingsPanel.tsx` renders `syncModeLabel` and does not call Tauri `invoke`;
- `python3 scripts/generate_phase18_release_readiness_metadata.py --check` passes;
- `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` passes;
- `pnpm verify:phase17-release-readiness-gate` passes;
- `git diff --check` passes.

- [ ] **Step 4: Document Phase 18**

Add a README section:

```markdown
### Phase 18 Release Readiness Metadata Sync

```bash
pnpm verify:phase18-release-readiness-sync-gate
```

The Phase 18 gate proves the Settings release-readiness static metadata is generated from the checked-in Phase 16 safety-gate index and remains synchronized through an offline `--check` verifier. It does not enable logs ingestion, local-guarded mutations, dangerous command execution, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, or any runtime capability.
```

- [ ] **Step 5: Run Green Phase 18 focused verification**

Run:

```bash
pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel
python3 -m pytest scripts/tests/test_phase18_release_readiness_metadata_sync.py -q
python3 scripts/generate_phase18_release_readiness_metadata.py --check
pnpm verify:phase18-release-readiness-sync-gate
pnpm verify:phase17-release-readiness-gate
pnpm --filter @clawperch/desktop typecheck
python3 -m py_compile scripts/generate_phase18_release_readiness_metadata.py scripts/verify_phase18_release_readiness_metadata_sync.py scripts/tests/test_phase18_release_readiness_metadata_sync.py
git diff --check
```

Expected: all pass.

### Task 4: Final Verification, Review, and Handoff

**Files:**
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`
- Modify: `tasks/next-startup-prompt.md`

- [ ] **Step 1: Run final gate chain**

Run:

```bash
pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel
python3 -m pytest scripts/tests/test_phase18_release_readiness_metadata_sync.py -q
python3 scripts/generate_phase18_release_readiness_metadata.py --check
pnpm verify:phase18-release-readiness-sync-gate
pnpm verify:phase17-release-readiness-gate
pnpm verify:phase16-safety-index-gate
pnpm verify:phase15-safety-handoff-gate
pnpm verify:phase14-safety-chain-gate
pnpm verify:phase13-ci-safety-refresh-gate
pnpm verify:phase12-safety-manifest-gate
pnpm verify:phase11-age-retention-gate
pnpm verify:phase10-ci-gate
pnpm verify:phase9-diagnostics-gate
pnpm verify:phase8-release-gate
pnpm --filter @clawperch/desktop typecheck
python3 -m py_compile scripts/generate_phase18_release_readiness_metadata.py scripts/verify_phase18_release_readiness_metadata_sync.py scripts/tests/test_phase18_release_readiness_metadata_sync.py
git diff --check
```

Expected: all pass.

- [ ] **Step 2: Review for scope creep**

Review the diff for runtime expansion, accidental source reads in app code, Tauri IPC additions, command execution actions, raw-output markers, CI artifact upload, new retention behavior, and brittle generated output. Fix Critical and Important issues before completion.

- [ ] **Step 3: Commit implementation checkpoint**

Run:

```bash
git add apps/desktop/src/features/settings/releaseReadiness.ts apps/desktop/src/features/settings/releaseReadiness.test.ts apps/desktop/src/features/settings/SettingsPanel.tsx apps/desktop/src/features/settings/SettingsPanel.test.tsx scripts/generate_phase18_release_readiness_metadata.py scripts/verify_phase18_release_readiness_metadata_sync.py scripts/tests/test_phase18_release_readiness_metadata_sync.py package.json README.md tasks/todo.md tasks/clawperch-v5-development-checklist.md tasks/next-startup-prompt.md
git commit -m "feat: 同步 Phase 18 发布就绪元数据"
```

Expected: commit succeeds.

- [ ] **Step 4: Commit final status handoff**

Update handoff docs with:

- Phase 18 planning/Red checkpoint SHA;
- Phase 18 implementation checkpoint SHA;
- Red failure evidence;
- Green verification evidence;
- completed and unfinished scope;
- next action: choose another low-risk post-MVP slice only after a new ADR/spec/implementation plan and Red tests.

Run:

```bash
pnpm verify:phase18-release-readiness-sync-gate
git add tasks/todo.md tasks/clawperch-v5-development-checklist.md tasks/next-startup-prompt.md
git commit -m "docs: 记录 Phase 18 发布就绪元数据同步状态"
```

Expected: final status commit succeeds and the next-startup prompt is ready to copy.

## Self-Review Checklist for Implementers

- [ ] Phase 18 starts from Red frontend and pytest failures before implementation.
- [ ] `releaseReadiness.ts` is generated and deterministic.
- [ ] Settings renders static metadata only.
- [ ] No Tauri command, frontend service, local source read, command execution, scanner, retention, or CI artifact behavior changes.
- [ ] Phase 18 verifier calls Phase 17 but Phase 17 does not require Phase 18.
- [ ] README and handoff docs mention Phase 18 and blocked scopes.
- [ ] No raw command output, local paths, prompts, logs, scanner file contents, adapter stdout/stderr, or raw provider payloads are rendered or retained.
