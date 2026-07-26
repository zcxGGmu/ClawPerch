# ClawPerch V5 Phase 17 Settings Release Readiness Panel Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a low-risk, read-only Settings release-readiness panel that summarizes the Phase 16 safety-gate index without enabling runtime/source/command/scanner/retention behavior.

**Architecture:** Keep the Phase 16 safety-gate index as the source of truth. Add static frontend metadata under `apps/desktop/src/features/settings/`, render it in `SettingsPanel`, and add a focused Phase 17 verifier that checks UI tests, docs, metadata, package script wiring, blocked scopes, and upstream Phase 16 gate consistency.

**Tech Stack:** React, TypeScript, Vitest/React Testing Library, Python verification script, pnpm workspace scripts, existing Phase 16/15/14/13/12/11/10/9/8 safety gates.

---

## Files

- Create: `docs/architecture/adr-0014-settings-release-readiness-panel.md`.
- Create: `docs/superpowers/specs/2026-07-26-clawperch-v5-settings-release-readiness-panel-design.md`.
- Create: `docs/superpowers/plans/2026-07-26-clawperch-v5-phase17-settings-release-readiness-panel.md`.
- Create: `scripts/tests/test_phase17_release_readiness_panel.py`.
- Create: `scripts/verify_phase17_release_readiness_panel.py`.
- Create: `apps/desktop/src/features/settings/releaseReadiness.ts`.
- Modify: `apps/desktop/src/features/settings/SettingsPanel.tsx`.
- Modify: `apps/desktop/src/features/settings/SettingsPanel.test.tsx`.
- Modify: `apps/desktop/src/styles/global.css`.
- Modify: `package.json`.
- Modify: `README.md`.
- Modify: `tasks/todo.md`.
- Modify: `tasks/clawperch-v5-development-checklist.md`.
- Modify: `tasks/next-startup-prompt.md`.

## Scope Guardrails

- Do not add Tauri commands or frontend service calls.
- Do not read `docs/release/clawperch-v5-safety-gate-index.json` at app runtime.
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
- Create: `docs/architecture/adr-0014-settings-release-readiness-panel.md`
- Create: `docs/superpowers/specs/2026-07-26-clawperch-v5-settings-release-readiness-panel-design.md`
- Create: `docs/superpowers/plans/2026-07-26-clawperch-v5-phase17-settings-release-readiness-panel.md`
- Create: `scripts/tests/test_phase17_release_readiness_panel.py`
- Modify: `apps/desktop/src/features/settings/SettingsPanel.test.tsx`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`
- Modify: `tasks/next-startup-prompt.md`

- [ ] **Step 1: Write ADR 0014**

Document why Settings needs a read-only release-readiness panel, why static metadata is sufficient, and why the slice does not add runtime, source, scanner, command, retention, payload, or artifact behavior.

- [ ] **Step 2: Write the Phase 17 design spec**

Define the Settings UI contract, Red test requirements, final verification commands, no-runtime-read rule, blocked scopes, and circularity constraint that Phase 16 must not depend on Phase 17.

- [ ] **Step 3: Write this implementation plan**

Include real file paths, exact Red tests, implementation files, verification commands, status docs, and Chinese commit messages.

- [ ] **Step 4: Add the Red SettingsPanel test**

Append this behavior test to `apps/desktop/src/features/settings/SettingsPanel.test.tsx`:

```tsx
it("shows release readiness metadata without runtime gate actions", async () => {
  render(
    <SettingsPanel
      service={createSettingsService(DEFAULT_APP_SETTINGS)}
      diagnosticsService={createDiagnosticsTestService()}
      sourceConfigService={createSourceConfigTestService()}
    />,
  );

  expect(await screen.findByText("发布就绪")).toBeInTheDocument();
  expect(screen.getByText("安全门禁 9 项")).toBeInTheDocument();
  expect(screen.getByText("最新门禁 Phase 16")).toBeInTheDocument();
  expect(screen.getByText("pnpm verify:phase16-safety-index-gate")).toBeInTheDocument();
  expect(screen.getByText("Phase 8 / Read-only real-source")).toBeInTheDocument();
  expect(screen.getByText("logs ingestion 阻止")).toBeInTheDocument();
  expect(screen.getByText("raw command output 未保留")).toBeInTheDocument();
  expect(screen.queryByRole("button", { name: "运行安全门禁" })).not.toBeInTheDocument();
});
```

- [ ] **Step 5: Add the Red Phase 17 pytest**

Create `scripts/tests/test_phase17_release_readiness_panel.py`:

```python
from __future__ import annotations

import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
VERIFIER = ROOT / "scripts" / "verify_phase17_release_readiness_panel.py"


def test_phase17_release_readiness_panel_runs() -> None:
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

- [ ] **Step 6: Run the Red tests**

Run:

```bash
pnpm --filter @clawperch/desktop test -- --run SettingsPanel
python3 -m pytest scripts/tests/test_phase17_release_readiness_panel.py -q
```

Expected: SettingsPanel fails because the `发布就绪` panel does not exist; pytest fails because `scripts/verify_phase17_release_readiness_panel.py` does not exist.

- [ ] **Step 7: Run planning-file checks**

Run:

```bash
python3 - <<'PY'
from pathlib import Path
paths = [
    Path("docs/architecture/adr-0014-settings-release-readiness-panel.md"),
    Path("docs/superpowers/specs/2026-07-26-clawperch-v5-settings-release-readiness-panel-design.md"),
    Path("docs/superpowers/plans/2026-07-26-clawperch-v5-phase17-settings-release-readiness-panel.md"),
    Path("scripts/tests/test_phase17_release_readiness_panel.py"),
]
needles = ["TB" + "D", "TO" + "DO", "fill " + "in", "lat" + "er"]
for path in paths:
    text = path.read_text(encoding="utf-8")
    for needle in needles:
        if needle in text:
            raise SystemExit(f"{path} contains placeholder token {needle}")
print("Phase 17 planning files have no placeholder tokens.")
PY
git diff --check
```

Expected: no placeholder tokens and no whitespace errors.

- [ ] **Step 8: Commit planning and Red-test checkpoint**

Run:

```bash
git add docs/architecture/adr-0014-settings-release-readiness-panel.md docs/superpowers/specs/2026-07-26-clawperch-v5-settings-release-readiness-panel-design.md docs/superpowers/plans/2026-07-26-clawperch-v5-phase17-settings-release-readiness-panel.md scripts/tests/test_phase17_release_readiness_panel.py apps/desktop/src/features/settings/SettingsPanel.test.tsx tasks/todo.md tasks/clawperch-v5-development-checklist.md tasks/next-startup-prompt.md
git commit -m "docs: 规划 Phase 17 发布就绪面板"
```

Expected: commit succeeds. This checkpoint intentionally leaves the Phase 17 Red tests failing until implementation starts.

### Task 2: Static Metadata and Settings Panel Implementation

**Files:**
- Create: `apps/desktop/src/features/settings/releaseReadiness.ts`
- Modify: `apps/desktop/src/features/settings/SettingsPanel.tsx`
- Modify: `apps/desktop/src/styles/global.css`

- [ ] **Step 1: Add static release-readiness metadata**

Create `apps/desktop/src/features/settings/releaseReadiness.ts` with Phase 16 through Phase 8 gate labels, safe command labels, blocked scopes, and redaction flags. Use only literals; do not import filesystem or Tauri APIs.

- [ ] **Step 2: Render the Settings panel**

Import the metadata in `SettingsPanel.tsx` and render a read-only `<section aria-label="发布就绪">` after diagnostic retention. The section must include no button named `运行安全门禁`.

- [ ] **Step 3: Add styling**

Add compact list styles in `apps/desktop/src/styles/global.css` reusing the existing Settings panel style language.

- [ ] **Step 4: Run the focused Green UI test**

Run:

```bash
pnpm --filter @clawperch/desktop test -- --run SettingsPanel
```

Expected: pass.

### Task 3: Phase 17 Verifier and Documentation

**Files:**
- Create: `scripts/verify_phase17_release_readiness_panel.py`
- Modify: `package.json`
- Modify: `README.md`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`
- Modify: `tasks/next-startup-prompt.md`

- [ ] **Step 1: Add the root script**

Add to `package.json`:

```json
"verify:phase17-release-readiness-gate": "python3 scripts/verify_phase17_release_readiness_panel.py"
```

- [ ] **Step 2: Add the verifier**

Create `scripts/verify_phase17_release_readiness_panel.py` that checks:

- required ADR/spec/plan/UI/test files exist;
- package script wiring is exact;
- README and handoff docs mention Phase 17, `pnpm verify:phase17-release-readiness-gate`, startup commands, upstream Phase 16/15/14/13/12/11/10/9/8 gates, and blocked scopes;
- static frontend metadata contains the Phase 16 through Phase 8 gate chain and no forbidden raw-output markers or local paths;
- `SettingsPanel.tsx` renders `releaseReadiness` metadata and does not call Tauri `invoke` or add a `运行安全门禁` action;
- Phase 17 UI test passes;
- upstream `pnpm verify:phase16-safety-index-gate` passes;
- `git diff --check` passes.

- [ ] **Step 3: Document Phase 17**

Add a README section:

```markdown
### Phase 17 Settings Release Readiness Panel

```bash
pnpm verify:phase17-release-readiness-gate
```

The Phase 17 gate proves Settings renders a read-only release-readiness summary from static checked-in metadata aligned to the Phase 16 safety-gate index. It does not enable logs ingestion, local-guarded mutations, dangerous command execution, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, or any runtime capability.
```

- [ ] **Step 4: Run Green Phase 17 verification**

Run:

```bash
python3 -m pytest scripts/tests/test_phase17_release_readiness_panel.py -q
pnpm verify:phase17-release-readiness-gate
pnpm verify:phase16-safety-index-gate
pnpm --filter @clawperch/desktop typecheck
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
pnpm --filter @clawperch/desktop test -- --run SettingsPanel
python3 -m pytest scripts/tests/test_phase17_release_readiness_panel.py -q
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
python3 -m py_compile scripts/verify_phase17_release_readiness_panel.py scripts/tests/test_phase17_release_readiness_panel.py
git diff --check
```

Expected: all pass.

- [ ] **Step 2: Review for scope creep**

Review the diff for runtime expansion, accidental source reads, Tauri IPC additions, command execution actions, raw-output markers, CI artifact upload, and brittle UI assertions. Fix Critical and Important issues before completion.

- [ ] **Step 3: Commit implementation checkpoint**

Run:

```bash
git add apps/desktop/src/features/settings/releaseReadiness.ts apps/desktop/src/features/settings/SettingsPanel.tsx apps/desktop/src/features/settings/SettingsPanel.test.tsx apps/desktop/src/styles/global.css scripts/verify_phase17_release_readiness_panel.py scripts/tests/test_phase17_release_readiness_panel.py package.json README.md tasks/todo.md tasks/clawperch-v5-development-checklist.md tasks/next-startup-prompt.md
git commit -m "feat: 添加 Phase 17 发布就绪面板"
```

Expected: commit succeeds.

- [ ] **Step 4: Commit final status handoff**

Update handoff docs with:

- Phase 17 planning/Red checkpoint SHA;
- Phase 17 implementation checkpoint SHA;
- Red failure evidence;
- Green verification evidence;
- completed and unfinished scope;
- next action: choose the next low-risk post-MVP slice only after a new ADR/spec/implementation plan and Red tests.

Run:

```bash
pnpm verify:phase17-release-readiness-gate
git add tasks/todo.md tasks/clawperch-v5-development-checklist.md tasks/next-startup-prompt.md
git commit -m "docs: 记录 Phase 17 发布就绪面板状态"
```

Expected: final status commit succeeds and the next-startup prompt is ready to copy.

## Self-Review Checklist for Implementers

- [ ] Phase 17 starts from Red SettingsPanel and pytest failures before implementation.
- [ ] Settings renders static metadata only.
- [ ] No Tauri command, frontend service, local source read, command execution, scanner, retention, or CI artifact behavior changes.
- [ ] Phase 17 verifier calls Phase 16 but Phase 16 does not require Phase 17.
- [ ] README and handoff docs mention Phase 17 and blocked scopes.
- [ ] No raw command output, local paths, prompts, logs, scanner file contents, adapter stdout/stderr, or raw provider payloads are rendered or retained.
