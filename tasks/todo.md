# ClawPerch V4 Prototype Polish

## Plan

- [x] Complete Phase 31 release evidence review sequence.
- [x] Complete Phase 32 release evidence escalation matrix.
- [x] Complete Phase 33 release evidence drill script.
- [x] Complete Phase 34 release evidence gate dependency map.
- [x] Complete Phase 35 release evidence gate failure triage.
- [x] Complete Phase 36 release evidence gate reviewer FAQ.
- [x] Complete Phase 37 release evidence glossary crosswalk.

## GitHub Pages Product Homepage Checkpoint

Status: complete. Checkpoint: this docs refresh commit; confirm with `git log -1 --oneline`. Scope: publish the ClawPerch product homepage with the same static `web/` + GitHub Pages workflow pattern used by `zcxGGmu/CodeInsights`, without changing the desktop app runtime UI or expanding runtime/source/command/scanner/retention/export/archive/external-link/local-file-open/FAQ-state/review-state/drill-progress/dependency-state/failure-state behavior.

- [x] Confirm repository state and create an isolated branch.
  - Evidence: startup state was clean on `main...origin/main` at `da05f5b docs: 优化产品主页视觉体验`; branch `codex/github-pages-homepage` was created for the Pages update.
- [x] Inspect CodeInsights Pages pattern.
  - Evidence: GitHub metadata reports CodeInsights homepage as `https://zcxggmu.github.io/CodeInsights`; repository file tree includes `web/`; `.github/workflows/deploy-pages.yml` configures Pages, tests the static homepage, uploads `./web`, and deploys with `actions/deploy-pages@v4`.
- [x] Add ClawPerch static Pages artifact.
  - Evidence: added `web/index.html`, `web/assets/screenshots/agent-widget-desktop.svg`, and `web/README.md`; `docs/product-homepage.html` now redirects local readers to `../web/index.html`.
- [x] Add Pages deploy workflow and homepage structure test.
  - Evidence: added `.github/workflows/deploy-pages.yml` and `web/tests/test_homepage_structure.py`; root `package.json` now exposes `pnpm verify:pages-homepage`.
- [x] Update README product links.
  - Evidence: README now points the product homepage to `https://zcxggmu.github.io/ClawPerch/` and links `web/index.html` as the static homepage source.
- [x] Verify local structure, responsive rendering, safety gates, GitHub Pages settings, and push to `main`.
  - Evidence: `pnpm verify:pages-homepage` passed with 6 tests; HTML parser accepted `web/index.html` and `docs/product-homepage.html`; Playwright overflow checks passed at 320/375/390/768/1024/1440 widths; screenshots were captured at `/tmp/clawperch-pages-homepage-desktop.png` and `/tmp/clawperch-pages-homepage-mobile.png`; `pnpm --filter @clawperch/desktop typecheck`, `pnpm verify:sensitive`, `pnpm verify:phase37-release-evidence-glossary-crosswalk-gate`, and `git diff --check` passed. ClawPerch Pages did not exist before this update (`gh api repos/zcxGGmu/ClawPerch/pages` returned 404), so the workflow deploy plus Pages setup is the enabling step after merge to `main`.

Review: This task adds the CodeInsights-style static `web/` homepage artifact, GitHub Pages Actions workflow, README public homepage link, and structure verifier only. It does not create a PR, does not alter the desktop runtime UI, and keeps all previously blocked Phase 8-37 capability areas blocked.

## Product Homepage UI Polish Checkpoint

Status: complete. Checkpoint: this docs refresh commit; confirm with `git log -1 --oneline`. Scope: use the `ui-ux-pro-max` guidance to refine `docs/product-homepage.html` as a static product homepage only; do not change the desktop app runtime UI and do not expand runtime/source/command/scanner/retention/export/archive/external-link/local-file-open/FAQ-state/review-state/drill-progress/dependency-state/failure-state behavior.

- [x] Confirm repository state and create an isolated docs branch.
  - Evidence: startup state was clean on `main...origin/main` at `37ae2cb docs: 优化 README 并添加产品主页`; branch `codex/product-homepage-ui-polish` was created for this docs/static-site update.
- [x] Run UI design-system lookup before implementation.
  - Evidence: `ui-ux-pro-max` recommended a Real-Time / Operations Landing pattern, Bento Box Grid structure, dark developer-tool palette, Inter typography, visible trust signals, 44px targets, focus states, reduced-motion support, and 375/768/1024/1440 responsive verification.
- [x] Improve homepage visual hierarchy and trust-signal density.
  - Evidence: added the hero safety-status strip, expanded the feature section into a bento-style operations grid, added fleet proof points, and added a three-step operational workflow.
- [x] Improve accessibility, focus, mobile layout, and image behavior.
  - Evidence: added a skip link, visible focus rings, pointer affordances, active button feedback, responsive image sizing, mobile-specific grid collapse, and `prefers-reduced-motion` remains supported.
- [x] Verify screenshots, no horizontal overflow, static parsing, sensitive scan, Phase 37 gate, and diff hygiene.
  - Evidence: HTML parser accepted `docs/product-homepage.html`; Playwright overflow checks passed at 320/375/390/768/1024/1440 widths; screenshots were captured at `/tmp/clawperch-product-homepage-ui-polish-desktop-v2.png`, `/tmp/clawperch-product-homepage-ui-polish-mobile-v2.png`, `/tmp/clawperch-product-homepage-ui-polish-desktop-full.png`, and `/tmp/clawperch-product-homepage-ui-polish-mobile-full.png`; `pnpm --filter @clawperch/desktop typecheck`, `pnpm verify:sensitive`, `pnpm verify:phase37-release-evidence-glossary-crosswalk-gate`, and `git diff --check` passed.

Review: This task is a static product-homepage UI polish only. The homepage now follows the Real-Time / Operations Landing and Bento Box Grid direction from `ui-ux-pro-max`, keeps 8px card radius per project UI guardrails, and leaves all runtime/source/command/scanner/retention/export/archive/external-link/local-file-open/FAQ-state/review-state/drill-progress/dependency-state/failure-state capabilities blocked.

## README and Product Homepage Refresh Checkpoint

Status: complete. Checkpoint: this docs refresh commit; confirm with `git log -1 --oneline`. Scope: improve the root README and add a standalone static product homepage inspired by the high-level README/product narrative patterns in `code-yeongyu/oh-my-openagent` and `lazycodex.ai`, without copying external text/assets and without changing the desktop runtime UI or expanding runtime/source/command/scanner/retention/export/archive/external-link/local-file-open/FAQ-state/review-state/drill-progress/dependency-state/failure-state behavior.

- [x] Confirm repository state before finishing the docs refresh.
  - Evidence: `git status --short --branch` returned `## codex/readme-product-homepage`; `git branch --show-current` returned `codex/readme-product-homepage`; `git log -1 --oneline` returned `49aae68 merge: 合并 Phase 37 发布证据术语交叉索引`.
- [x] Review current task context, project lessons, status trackers, README, and homepage implementation.
  - Evidence: repo-local `AGENTS.md` is not present, so the user-provided AGENTS instructions are authoritative; reviewed `tasks/lessons.md`, this file, `tasks/clawperch-v5-development-checklist.md`, `tasks/next-startup-prompt.md`, `README.md`, and `docs/product-homepage.html`.
- [x] Refresh README positioning and entry path.
  - Evidence: `README.md` now opens with product positioning, badges, product links, TL;DR setup, why-it-exists matrix, current status, runtime modes, safety boundaries, verification commands, and repository map while preserving the detailed Phase 8-37 gate reference.
- [x] Add standalone product homepage.
  - Evidence: added `docs/product-homepage.html` with a responsive local-first Agent Mission Control narrative, hero visual using the existing prototype asset, workflow/safety/evidence sections, and README CTAs.
- [x] Align prototype branding for the homepage asset.
  - Evidence: `docs/prototypes/agent-widget-desktop.svg` title now reads `ClawPerch` instead of the older `ClawDock` prototype label.
- [x] Verify syntax, key docs tokens, responsive layout, and mobile overflow.
  - Evidence: HTML parser accepted `docs/product-homepage.html`; key README/homepage token `rg` checks passed; desktop and 390px mobile screenshots were captured at `/tmp/clawperch-product-homepage-desktop-final.png` and `/tmp/clawperch-product-homepage-mobile-final.png`; Playwright overflow check returned `{"scrollWidth":390,"clientWidth":390,"bodyScrollWidth":390,"bodyClientWidth":390}`.
- [x] Run final repo safety and release-gate checks.
  - Evidence: `pnpm --filter @clawperch/desktop typecheck`, `pnpm verify:sensitive`, `pnpm verify:phase37-release-evidence-glossary-crosswalk-gate`, `git diff --check`, and a direct trailing-whitespace scan of the new untracked homepage passed.

Review: This task is documentation/static-site only. The README now reads as a product entry point before the detailed release-gate reference, and the homepage can be opened directly from `docs/product-homepage.html` without a dev server. It does not create a PR, does not alter app runtime behavior, and keeps all previously blocked Phase 8-37 capability areas blocked.

## Phase 37 Release Evidence Glossary Crosswalk Checkpoint

Status: complete. Planning/Red checkpoint: `fcda12f docs: 规划 Phase 37 发布证据术语交叉索引`. Implementation checkpoint: `8b99813 feat: 添加 Phase 37 发布证据术语交叉索引`. Status handoff: this docs refresh commit; confirm with `git log -1 --oneline`. Scope: added sanitized static release evidence glossary crosswalk metadata and rendered it in Settings from generated metadata only; did not continue the Phase 36 FAQ chain, and did not expand runtime/source/command/scanner/retention/export/archive/external-link/local-file-open/FAQ-state/review-state/drill-progress/dependency-state/failure-state behavior.

- [x] Confirm startup git status, current branch, and latest status commit.
  - Evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter` with Phase 37 implementation files modified/untracked; `git branch --show-current` returned `codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `6b1b7a0 docs: 记录 Phase 37 规划状态`.
- [x] Review project lessons, todo, V5 checklist, next-startup prompt, requested Phase 8-37 specs/plans, ADR 0001-0034, Phase 37 generated metadata, SettingsPanel, generator, verifier, README gate docs, and workflow boundaries.
  - Evidence: repo-local `AGENTS.md` is not present, so the user-provided AGENTS instructions are authoritative; local reads covered current status docs and Phase 37 implementation patterns.
- [x] Choose the next low-risk post-MVP slice.
  - Evidence: selected Phase 37 Release Evidence Glossary Crosswalk because it maps existing Phase 27 glossary terms to Phase 28 evidence catalog surfaces without directly extending Phase 36 and without expanding runtime/source/command/scanner/retention/export/archive/external-link/local-file-open/FAQ-state/review-state/drill-progress/dependency-state/failure-state capability.
- [x] Write ADR 0034.
  - Evidence: `docs/architecture/adr-0034-release-evidence-glossary-crosswalk.md`.
- [x] Write Phase 37 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-31-clawperch-v5-release-evidence-glossary-crosswalk-design.md`.
- [x] Write Phase 37 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-31-clawperch-v5-phase37-release-evidence-glossary-crosswalk.md`.
- [x] Add Phase 37 Red tests before implementation.
  - Evidence: `releaseReadiness.test.ts` expects generated glossary crosswalk fields; `SettingsPanel.test.tsx` expects the `发布证据术语交叉索引` section; `scripts/tests/test_phase37_release_evidence_glossary_crosswalk.py` runs the future Phase 37 verifier.
- [x] Run Phase 37 Red tests and record expected failure.
  - Red evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` failed because `releaseReadiness.evidenceGlossaryCrosswalkSchemaVersion` was `undefined` and Settings did not render `发布证据术语交叉索引`; `python3 -m pytest scripts/tests/test_phase37_release_evidence_glossary_crosswalk.py -q` failed because `scripts/verify_phase37_release_evidence_glossary_crosswalk.py` does not exist.
- [x] Commit the Phase 37 planning and Red-test checkpoint.
  - Evidence: `fcda12f docs: 规划 Phase 37 发布证据术语交叉索引`.
- [x] Refresh Phase 37 planning status handoff docs.
  - Evidence: this docs refresh commit records planning/Red completion, implementation-not-started scope, and next-startup prompt.
- [x] Implement crosswalk metadata, generator extension, Settings UI, verifier, README docs, and package gate.
  - Evidence: added checked-in glossary crosswalk JSON, `--include-evidence-glossary-crosswalk`, generated Settings metadata fields, inert `发布证据术语交叉索引` rendering, Phase 37 verifier, package gate `pnpm verify:phase37-release-evidence-glossary-crosswalk-gate`, and README docs.
- [x] Run Phase 37 Green verification.
  - Evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` passed with 2 files / 32 tests; `python3 -m pytest scripts/tests/test_phase37_release_evidence_glossary_crosswalk.py -q` passed with 1 test; `pnpm verify:phase37-release-evidence-glossary-crosswalk-gate` passed and validated Phase 28 generator/gate independence by temporarily renaming the Phase 37 crosswalk JSON.
- [x] Run final Phase 37 verification chain.
  - Evidence: `python3 -m pytest scripts/tests/test_phase37_release_evidence_glossary_crosswalk.py -q`, `pnpm verify:phase37-release-evidence-glossary-crosswalk-gate`, explicit `pnpm verify:phase13-ci-safety-refresh-gate`, `pnpm verify:phase12-safety-manifest-gate`, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, `pnpm --filter @clawperch/desktop typecheck`, Phase 37 Python compile, `pnpm verify:sensitive`, and `git diff --check` passed. Phase 37 gate also ran Phase 28/27/26/25/24/23/22/21/20/19/18/17/16/15/14 upstream gates.
- [x] Commit Phase 37 implementation checkpoint and status handoff.
  - Evidence: implementation checkpoint `8b99813 feat: 添加 Phase 37 发布证据术语交叉索引`; this status handoff docs refresh commit records the final checkpoint and next-startup prompt.

Review: Phase 37 is complete as static release metadata and read-only Settings UI only. It keeps fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, and does not enable logs ingestion, `local-guarded` mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export/archive behavior, external-link behavior, local-file-open behavior, FAQ-state persistence, review-state persistence, drill-progress persistence, dependency-state persistence, failure-state persistence, or any runtime capability. Phase 37 pytest and package gate ran serially because the verifier temporarily renames the crosswalk JSON while validating Phase 28 independence.

## Phase 36 Release Evidence Gate Reviewer FAQ Checkpoint

Status: complete. Planning/Red checkpoint: `933366c docs: 规划 Phase 36 发布证据门禁评审 FAQ`. Implementation checkpoint: `bb64816 feat: 添加 Phase 36 发布证据门禁评审 FAQ`. Status handoff: this docs refresh commit; confirm with `git log -1 --oneline`. Scope: add sanitized static release evidence gate reviewer FAQ metadata and render it in Settings from generated metadata only; no runtime/source/command/scanner/retention/export/archive/external-link/local-file-open/FAQ-state/review-state/drill-progress/dependency-state/failure-state behavior changes.

- [x] Confirm startup git status, current branch, and latest status commit.
  - Evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git branch --show-current` returned `codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `97a2fc2 docs: 记录 Phase 35 发布证据门禁失败分诊状态`.
- [x] Review project lessons, todo, V5 checklist, next-startup prompt, requested Phase 8-35 specs/plans, ADR 0001-0032, Phase 35 generated metadata, SettingsPanel, generator, verifier, README gate docs, and workflow boundaries.
  - Evidence: repo-local `AGENTS.md` is not present, so the user-provided AGENTS instructions are authoritative; local reads covered current status docs and Phase 35 implementation patterns.
- [x] Choose the next low-risk post-MVP slice.
  - Evidence: selected Phase 36 Release Evidence Gate Reviewer FAQ because it maps existing Phase 35 triage rows to sanitized reviewer questions, bounded answers, safe evidence cues, and blocked actions without expanding runtime/source/command/scanner/retention/export/archive/external-link/local-file-open/FAQ-state/review-state/drill-progress/dependency-state/failure-state capability.
- [x] Write ADR 0033.
  - Evidence: `docs/architecture/adr-0033-release-evidence-gate-reviewer-faq.md`.
- [x] Write Phase 36 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-31-clawperch-v5-release-evidence-gate-reviewer-faq-design.md`.
- [x] Write Phase 36 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-31-clawperch-v5-phase36-release-evidence-gate-reviewer-faq.md`.
- [x] Add Phase 36 Red tests before implementation.
  - Evidence: `releaseReadiness.test.ts` expects generated gate reviewer FAQ fields; `SettingsPanel.test.tsx` expects the `发布证据门禁评审 FAQ` section; `scripts/tests/test_phase36_release_evidence_gate_reviewer_faq.py` runs the future Phase 36 verifier.
- [x] Run Phase 36 Red tests and record expected failure.
  - Red evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` failed because `releaseReadiness.gateReviewerFaqSchemaVersion` was `undefined` and Settings did not render `发布证据门禁评审 FAQ`; `python3 -m pytest scripts/tests/test_phase36_release_evidence_gate_reviewer_faq.py -q` failed because `scripts/verify_phase36_release_evidence_gate_reviewer_faq.py` does not exist.
- [x] Commit the Phase 36 planning and Red-test checkpoint.
  - Evidence: `933366c docs: 规划 Phase 36 发布证据门禁评审 FAQ`.
- [x] Implement FAQ metadata, generator extension, Settings UI, verifier, README docs, and package gate.
  - Evidence: added `docs/release/clawperch-v5-release-evidence-gate-reviewer-faq.json`, `--include-evidence-gate-reviewer-faq`, generated Settings metadata, inert `发布证据门禁评审 FAQ` rendering, Phase 36 verifier, package gate `pnpm verify:phase36-release-evidence-gate-reviewer-faq-gate`, and README docs.
- [x] Run Phase 36 Green verification.
  - Evidence: `python3 -m pytest scripts/tests/test_phase36_release_evidence_gate_reviewer_faq.py -q` passed; `pnpm verify:phase36-release-evidence-gate-reviewer-faq-gate` passed and validated Phase 35 generator independence by temporarily renaming the Phase 36 FAQ JSON.
- [x] Run final Phase 36 verification chain.
  - Evidence: `python3 -m pytest scripts/tests/test_phase36_release_evidence_gate_reviewer_faq.py -q`, `pnpm verify:phase36-release-evidence-gate-reviewer-faq-gate`, explicit `pnpm verify:phase13-ci-safety-refresh-gate`, `pnpm verify:phase12-safety-manifest-gate`, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, `pnpm --filter @clawperch/desktop typecheck`, Phase 36 Python compile, `pnpm verify:sensitive`, and `git diff --check` passed. Phase 36 gate also ran Phase 35/34/33/32/31/30/29/28/27/26/25/24/23/22/21/20/19/18/17/16/15/14 upstream gates.
- [x] Commit Phase 36 implementation checkpoint and status handoff.
  - Evidence: implementation checkpoint `bb64816 feat: 添加 Phase 36 发布证据门禁评审 FAQ`; this status handoff docs refresh commit records the final checkpoint and next-startup prompt.

Review: Phase 36 is complete as static release metadata and read-only Settings UI only. It keeps fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, and does not enable logs ingestion, `local-guarded` mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export/archive behavior, external-link behavior, local-file-open behavior, FAQ-state persistence, review-state persistence, drill-progress persistence, dependency-state persistence, failure-state persistence, or any runtime capability. Phase 36 pytest and package gate should run serially because the verifier temporarily renames the FAQ JSON while validating Phase 35 independence.

## Phase 35 Release Evidence Gate Failure Triage Checkpoint

Status: complete. Planning/Red checkpoint: `cd1da4c docs: 规划 Phase 35 发布证据门禁失败分诊`. Implementation checkpoint: `52571af feat: 添加 Phase 35 发布证据门禁失败分诊`. Status handoff: this docs refresh commit; confirm with `git log -1 --oneline`. Scope: add sanitized static release evidence gate failure triage metadata and render it in Settings from generated metadata only; no runtime/source/command/scanner/retention/export/archive/external-link/local-file-open/review-state/drill-progress/dependency-state/failure-state behavior changes.

- [x] Confirm startup git status, current branch, and latest status commit.
  - Evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git branch --show-current` returned `codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `a9fdaf6 docs: 记录 Phase 34 发布证据门禁依赖图状态`.
- [x] Review project lessons, todo, V5 checklist, next-startup prompt, requested Phase 8-34 specs/plans, ADR 0001-0031, Phase 34 generated metadata, SettingsPanel, generator, verifier, README gate docs, and workflow boundaries.
  - Evidence: repo-local `AGENTS.md` is not present, so the user-provided AGENTS instructions are authoritative.
- [x] Choose the next low-risk post-MVP slice.
  - Evidence: selected Phase 35 Release Evidence Gate Failure Triage because it maps existing Phase 34 dependency rows to sanitized failure symptoms, first safe checks, escalation cues, and blocked responses without expanding runtime/source/command/scanner/retention/export/archive/external-link/local-file-open/review-state/drill-progress/dependency-state/failure-state capability.
- [x] Write ADR 0032.
  - Evidence: `docs/architecture/adr-0032-release-evidence-gate-failure-triage.md`.
- [x] Write Phase 35 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-30-clawperch-v5-release-evidence-gate-failure-triage-design.md`.
- [x] Write Phase 35 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-30-clawperch-v5-phase35-release-evidence-gate-failure-triage.md`.
- [x] Add Phase 35 Red tests before implementation.
  - Evidence: `releaseReadiness.test.ts` expects generated gate failure triage fields; `SettingsPanel.test.tsx` expects the `发布证据门禁失败分诊` section; `scripts/tests/test_phase35_release_evidence_gate_failure_triage.py` runs the future Phase 35 verifier.
- [x] Run Phase 35 Red tests and record expected failure.
  - Red evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` failed because `releaseReadiness.gateFailureTriageSchemaVersion` was `undefined` and Settings did not render `发布证据门禁失败分诊`; `python3 -m pytest scripts/tests/test_phase35_release_evidence_gate_failure_triage.py -q` failed because `scripts/verify_phase35_release_evidence_gate_failure_triage.py` does not exist.
- [x] Commit the Phase 35 planning and Red-test checkpoint.
  - Evidence: `cd1da4c docs: 规划 Phase 35 发布证据门禁失败分诊` records ADR 0032, the Phase 35 spec/plan, Red tests, Red failure output, and unchanged blocked scopes.
- [x] Implement triage metadata, generator extension, Settings UI, verifier, README docs, and package gate.
  - Evidence: implementation checkpoint `52571af feat: 添加 Phase 35 发布证据门禁失败分诊` adds `docs/release/clawperch-v5-release-evidence-gate-failure-triage.json`, `--include-evidence-gate-failure-triage`, generated Settings metadata, inert `发布证据门禁失败分诊` rendering, Phase 35 verifier, package gate, and README docs.
- [x] Run Phase 35 Green verification.
  - Evidence: `python3 -m pytest scripts/tests/test_phase35_release_evidence_gate_failure_triage.py -q` passed; `pnpm verify:phase35-release-evidence-gate-failure-triage-gate` passed and validated Phase 34 generator independence by temporarily renaming the Phase 35 triage JSON.
- [x] Run final Phase 35 verification chain.
  - Evidence: `python3 -m pytest scripts/tests/test_phase35_release_evidence_gate_failure_triage.py -q`, `pnpm verify:phase35-release-evidence-gate-failure-triage-gate`, explicit `pnpm verify:phase13-ci-safety-refresh-gate`, `pnpm verify:phase12-safety-manifest-gate`, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, `pnpm --filter @clawperch/desktop typecheck`, Phase 35 Python compile, `pnpm verify:sensitive`, and `git diff --check` passed. Phase 35 gate also ran Phase 34/33/32/31/30/29/28/27/26/25/24/23/22/21/20/19/18/17/16/15/14 upstream gates.
- [x] Commit Phase 35 implementation checkpoint and status handoff.
  - Evidence: implementation checkpoint `52571af feat: 添加 Phase 35 发布证据门禁失败分诊`; this status handoff docs refresh commit records the final checkpoint and next-startup prompt.

Review: Phase 35 is complete as static release metadata and read-only Settings UI only. It keeps fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, and does not enable logs ingestion, `local-guarded` mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export/archive behavior, external-link behavior, local-file-open behavior, review-state persistence, drill-progress persistence, dependency-state persistence, failure-state persistence, or any runtime capability. Phase 35 pytest and package gate should run serially because the verifier temporarily renames the triage JSON while validating Phase 34 independence.

## Phase 34 Release Evidence Gate Dependency Map Checkpoint

Status: complete. Planning/Red checkpoint: `1e23727 docs: 规划 Phase 34 发布证据门禁依赖图`. Planning status checkpoint: `612248f docs: 记录 Phase 34 规划状态`. Implementation checkpoint: `db86457 feat: 添加 Phase 34 发布证据门禁依赖图`. Status handoff: this docs refresh commit; confirm with `git log -1 --oneline`. Scope: add sanitized static release evidence gate dependency metadata and render it in Settings from generated metadata only; no runtime/source/command/scanner/retention/export/archive/external-link/local-file-open/review-state/drill-progress/dependency-state behavior changes.

- [x] Confirm startup git status, current branch, and latest status commit.
  - Evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git branch --show-current` returned `codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `14da05a docs: 记录 Phase 33 发布证据演练脚本状态`.
- [x] Review project lessons, todo, V5 checklist, next-startup prompt, requested Phase 8-33 specs/plans, ADR 0001-0030, Phase 33 generated metadata, SettingsPanel, generator, verifier, README gate docs, and workflow boundaries.
  - Evidence: repo-local `AGENTS.md` is not present, so the user-provided AGENTS instructions are authoritative.
- [x] Choose the next low-risk post-MVP slice.
  - Evidence: selected Phase 34 Release Evidence Gate Dependency Map because it maps existing static drill rows to sanitized gate dependency labels without expanding runtime/source/command/scanner/retention/export/archive/external-link/local-file-open/review-state/drill-progress/dependency-state capability.
- [x] Write ADR 0031.
  - Evidence: `docs/architecture/adr-0031-release-evidence-gate-dependency-map.md`.
- [x] Write Phase 34 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-30-clawperch-v5-release-evidence-gate-dependency-map-design.md`.
- [x] Write Phase 34 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-30-clawperch-v5-phase34-release-evidence-gate-dependency-map.md`.
- [x] Add Phase 34 Red tests before implementation.
  - Evidence: `releaseReadiness.test.ts` expects generated gate dependency map fields; `SettingsPanel.test.tsx` expects the `发布证据门禁依赖图` section; `scripts/tests/test_phase34_release_evidence_gate_dependency_map.py` runs the future Phase 34 verifier.
- [x] Run Phase 34 Red tests and record expected failure.
  - Red evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` failed because `releaseReadiness.gateDependencyMapSchemaVersion` was `undefined` and Settings did not render `发布证据门禁依赖图`; `python3 -m pytest scripts/tests/test_phase34_release_evidence_gate_dependency_map.py -q` failed because `scripts/verify_phase34_release_evidence_gate_dependency_map.py` does not exist.
- [x] Commit the Phase 34 planning and Red-test checkpoint.
  - Evidence: `1e23727 docs: 规划 Phase 34 发布证据门禁依赖图` records ADR 0031, Phase 34 spec/plan, Red tests, Red failure output, and unchanged blocked scopes.
- [x] Implement dependency map metadata, generator extension, Settings UI, verifier, README docs, and package gate.
  - Evidence: implementation checkpoint `db86457 feat: 添加 Phase 34 发布证据门禁依赖图` adds `docs/release/clawperch-v5-release-evidence-gate-dependency-map.json`, `--include-evidence-gate-dependency-map`, generated Settings metadata, inert `发布证据门禁依赖图` rendering, Phase 34 verifier, package gate, README docs, and the Phase 34 spec alignment patch.
- [x] Run Phase 34 Green verification.
  - Evidence: `python3 -m pytest scripts/tests/test_phase34_release_evidence_gate_dependency_map.py -q` passed; `pnpm verify:phase34-release-evidence-gate-dependency-map-gate` passed and validated Phase 33 generator independence by temporarily renaming the Phase 34 dependency map JSON.
- [x] Run final Phase 34 verification chain.
  - Evidence: `python3 -m pytest scripts/tests/test_phase34_release_evidence_gate_dependency_map.py -q`, `pnpm verify:phase34-release-evidence-gate-dependency-map-gate`, explicit `pnpm verify:phase13-ci-safety-refresh-gate`, `pnpm verify:phase12-safety-manifest-gate`, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, `pnpm --filter @clawperch/desktop typecheck`, Phase 34 Python compile, `pnpm verify:sensitive`, and `git diff --check` passed. Phase 34 gate also ran Phase 33/32/31/30/29/28/27/26/25/24/23/22/21/20/19/18/17/16/15/14 upstream gates.
- [x] Commit Phase 34 implementation checkpoint and status handoff.
  - Evidence: implementation checkpoint `db86457 feat: 添加 Phase 34 发布证据门禁依赖图`; this status handoff docs refresh commit records the final checkpoint and next-startup prompt.

Review: Phase 34 is complete as static release metadata and read-only Settings UI only. It keeps fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, and does not enable logs ingestion, `local-guarded` mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export/archive behavior, external-link behavior, local-file-open behavior, review-state persistence, drill-progress persistence, dependency-state persistence, or any runtime capability. Phase 34 pytest and package gate should run serially because the verifier temporarily renames the dependency map JSON while validating Phase 33 independence.

## Phase 33 Release Evidence Drill Script Checkpoint

Status: complete. Planning/Red checkpoint: `eff523e docs: 规划 Phase 33 发布证据演练脚本`. Implementation checkpoint: `cfa990b feat: 添加 Phase 33 发布证据演练脚本`. Status handoff: this docs refresh commit; confirm with `git log -1 --oneline`. Scope: add sanitized static release evidence drill script metadata and render it in Settings from generated metadata only; no runtime/source/command/scanner/retention/export/archive/external-link/local-file-open/review-state/drill-progress behavior changes.

- [x] Confirm startup git status, current branch, and latest status commit.
  - Evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git branch --show-current` returned `codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `edb1354 docs: 记录 Phase 32 发布证据升级矩阵状态`.
- [x] Review project lessons, todo, V5 checklist, next-startup prompt, requested Phase 8-32 specs/plans, ADR 0001-0029, Phase 32 generated metadata, SettingsPanel, generator, verifier, README gate docs, and workflow boundaries.
  - Evidence: repo-local `AGENTS.md` is not present, so the user-provided AGENTS instructions are authoritative.
- [x] Choose the next low-risk post-MVP slice.
  - Evidence: selected Phase 33 Release Evidence Drill Script because it converts Phase 32 escalation rows into sanitized dry-run cues without expanding runtime/source/command/scanner/retention/export/archive/external-link/local-file-open/review-state/drill-progress capability.
- [x] Write ADR 0030.
  - Evidence: `docs/architecture/adr-0030-release-evidence-drill-script.md`.
- [x] Write Phase 33 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-30-clawperch-v5-release-evidence-drill-script-design.md`.
- [x] Write Phase 33 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-30-clawperch-v5-phase33-release-evidence-drill-script.md`.
- [x] Add Phase 33 Red tests before implementation.
  - Evidence: `releaseReadiness.test.ts` expects generated drill script fields; `SettingsPanel.test.tsx` expects the `发布证据演练脚本` section; `scripts/tests/test_phase33_release_evidence_drill_script.py` runs the future Phase 33 verifier.
- [x] Run Phase 33 Red tests and record expected failure.
  - Red evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` failed because `releaseReadiness.drillScriptSchemaVersion` was `undefined` and Settings did not render `发布证据演练脚本`; `python3 -m pytest scripts/tests/test_phase33_release_evidence_drill_script.py -q` failed because `scripts/verify_phase33_release_evidence_drill_script.py` does not exist.
- [x] Commit the Phase 33 planning and Red-test checkpoint.
  - Evidence: `eff523e docs: 规划 Phase 33 发布证据演练脚本` records ADR 0030, Phase 33 spec/plan, Red tests, Red failure output, and unchanged blocked scopes.
- [x] Implement drill script metadata, generator extension, Settings UI, verifier, README docs, and package gate.
  - Evidence: implementation checkpoint `cfa990b feat: 添加 Phase 33 发布证据演练脚本` adds `docs/release/clawperch-v5-release-evidence-drill-script.json`, `--include-evidence-drill-script`, generated Settings metadata, inert `发布证据演练脚本` rendering, Phase 33 verifier, package gate, and README docs.
- [x] Run Phase 33 Green verification.
  - Evidence: generator write/check, focused frontend tests, Phase 33 pytest, and `pnpm verify:phase33-release-evidence-drill-script-gate` passed; Phase 33 pytest and package gate were run serially because the verifier temporarily renames the drill script JSON to prove Phase 32 independence.
- [x] Run final Phase 33 verification chain.
  - Evidence: `python3 -m pytest scripts/tests/test_phase33_release_evidence_drill_script.py -q`, `pnpm verify:phase33-release-evidence-drill-script-gate`, explicit `pnpm verify:phase13-ci-safety-refresh-gate`, `pnpm verify:phase12-safety-manifest-gate`, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, `pnpm --filter @clawperch/desktop typecheck`, Phase 33 Python compile, `pnpm verify:sensitive`, and `git diff --check` passed. Phase 33 gate also ran Phase 32/31/30/29/28/27/26/25/24/23/22/21/20/19/18/17/16/15/14 upstream gates.
- [x] Commit Phase 33 implementation checkpoint and status handoff.
  - Evidence: implementation checkpoint `cfa990b feat: 添加 Phase 33 发布证据演练脚本`; this status handoff docs refresh commit records the final checkpoint and next-startup prompt.

Review: Phase 33 is complete as static release metadata and read-only Settings UI only. It keeps fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, and does not enable logs ingestion, `local-guarded` mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export/archive behavior, external-link behavior, local-file-open behavior, review-state persistence, drill-progress persistence, or any runtime capability. Phase 33 verifier checks should run serially with the pytest wrapper because the verifier temporarily renames the drill script JSON while validating Phase 32 independence.

## Phase 32 Release Evidence Escalation Matrix Checkpoint

Status: complete. Planning/Red checkpoint: `33bdeb5 docs: 规划 Phase 32 发布证据升级矩阵`. Implementation checkpoint: `37d9497 feat: 添加 Phase 32 发布证据升级矩阵`. Status handoff: this docs refresh commit; confirm with `git log -1 --oneline`. Scope: add a sanitized static release evidence escalation matrix and render it in Settings from generated metadata only; no runtime/source/command/scanner/retention/export/archive/external-link/local-file-open/review-state behavior changes.

- [x] Confirm startup git status, current branch, and latest status commit.
  - Evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git branch --show-current` returned `codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `035996c docs: 记录 Phase 31 发布证据评审顺序状态`.
- [x] Review project lessons, todo, V5 checklist, next-startup prompt, requested Phase 8-31 specs/plans, ADR 0001-0028, Phase 31 generated metadata, SettingsPanel, generator, verifier, README gate docs, and workflow boundaries.
  - Evidence: repo-local `AGENTS.md` is not present, so the user-provided AGENTS instructions are authoritative.
- [x] Choose the next low-risk post-MVP slice.
  - Evidence: selected Phase 32 Release Evidence Escalation Matrix because it maps existing Phase 31 stop conditions to sanitized safe responses without expanding runtime/source/command/scanner/retention/export/archive/external-link/local-file-open/review-state capability.
- [x] Write ADR 0029.
  - Evidence: `docs/architecture/adr-0029-release-evidence-escalation-matrix.md`.
- [x] Write Phase 32 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-30-clawperch-v5-release-evidence-escalation-matrix-design.md`.
- [x] Write Phase 32 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-30-clawperch-v5-phase32-release-evidence-escalation-matrix.md`.
- [x] Add Phase 32 Red tests before implementation.
  - Evidence: `releaseReadiness.test.ts` expects generated escalation matrix fields; `SettingsPanel.test.tsx` expects the `发布证据升级矩阵` section; `scripts/tests/test_phase32_release_evidence_escalation_matrix.py` runs the future Phase 32 verifier.
- [x] Run Phase 32 Red tests and record expected failure.
  - Red evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` failed because `releaseReadiness.escalationMatrixSchemaVersion` was `undefined` and Settings did not render `发布证据升级矩阵`; `python3 -m pytest scripts/tests/test_phase32_release_evidence_escalation_matrix.py -q` failed because `scripts/verify_phase32_release_evidence_escalation_matrix.py` does not exist.
- [x] Commit the Phase 32 planning and Red-test checkpoint.
  - Evidence: `33bdeb5 docs: 规划 Phase 32 发布证据升级矩阵` records ADR 0029, Phase 32 spec/plan, Red tests, Red failure output, and unchanged blocked scopes.
- [x] Implement escalation matrix metadata, generator extension, Settings UI, verifier, README docs, and package gate.
  - Evidence: added `docs/release/clawperch-v5-release-evidence-escalation-matrix.json`, extended `scripts/generate_phase18_release_readiness_metadata.py` with `--include-evidence-escalation-matrix`, regenerated `releaseReadiness.ts`, rendered `发布证据升级矩阵`, added `scripts/verify_phase32_release_evidence_escalation_matrix.py`, added root `pnpm verify:phase32-release-evidence-escalation-matrix-gate`, and documented Phase 32 in README.
- [x] Run Phase 32 Green verification.
  - Evidence: focused `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel`, `python3 -m pytest scripts/tests/test_phase32_release_evidence_escalation_matrix.py -q`, and `pnpm verify:phase32-release-evidence-escalation-matrix-gate` passed. Phase 32 pytest and package gate were run serially because the verifier temporarily renames the Phase 32 escalation matrix JSON while proving Phase 31 independence.
- [x] Run final Phase 32 verification chain.
  - Evidence: `python3 -m pytest scripts/tests/test_phase32_release_evidence_escalation_matrix.py -q`, `pnpm verify:phase32-release-evidence-escalation-matrix-gate`, explicit `pnpm verify:phase13-ci-safety-refresh-gate`, `pnpm verify:phase12-safety-manifest-gate`, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, `pnpm --filter @clawperch/desktop typecheck`, Phase 32 Python compile, `pnpm verify:sensitive`, and `git diff --check` passed. Phase 32 gate also ran Phase 31/30/29/28/27/26/25/24/23/22/21/20/19/18/17/16/15/14 upstream gates.
- [x] Commit Phase 32 implementation checkpoint and status handoff.
  - Evidence: implementation checkpoint `37d9497 feat: 添加 Phase 32 发布证据升级矩阵`; this status handoff docs refresh commit records the final checkpoint and next-startup prompt.

Review: Phase 32 is complete as static release metadata and read-only Settings UI only. It keeps fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, and does not enable logs ingestion, `local-guarded` mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export/archive behavior, external-link behavior, local-file-open behavior, review-state persistence, or any runtime capability.

## Phase 31 Release Evidence Review Sequence Checkpoint

Status: complete. Planning/Red checkpoint: `ba9ce32 docs: 规划 Phase 31 发布证据评审顺序`. Implementation checkpoint: `e112742 feat: 添加 Phase 31 发布证据评审顺序`. Status handoff: this docs refresh commit; confirm with `git log -1 --oneline`. Scope: add a sanitized static release evidence review sequence and render it in Settings from generated metadata only; no runtime/source/command/scanner/retention/export/archive/external-link/local-file-open/review-state behavior changes.

- [x] Confirm startup git status, current branch, and latest status commit.
  - Evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git branch --show-current` returned `codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `438020d docs: 记录 Phase 30 发布证据验收清单状态`.
- [x] Review project lessons, todo, V5 checklist, next-startup prompt, requested Phase 8-30 specs/plans, ADR 0001-0027, Phase 30 generated metadata, SettingsPanel, generator, verifier, README gate docs, and workflow boundaries.
  - Evidence: repo-local `AGENTS.md` is not present, so the user-provided AGENTS instructions are authoritative.
- [x] Choose the next low-risk post-MVP slice.
  - Evidence: selected Phase 31 Release Evidence Review Sequence because it orders existing Phase 30 acceptance checklist rows without expanding runtime/source/command/scanner/retention/export/archive/external-link/local-file-open/review-state capability.
- [x] Write ADR 0028.
  - Evidence: `docs/architecture/adr-0028-release-evidence-review-sequence.md`.
- [x] Write Phase 31 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-29-clawperch-v5-release-evidence-review-sequence-design.md`.
- [x] Write Phase 31 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-29-clawperch-v5-phase31-release-evidence-review-sequence.md`.
- [x] Add Phase 31 Red tests before implementation.
  - Evidence: `releaseReadiness.test.ts` expects generated review sequence fields; `SettingsPanel.test.tsx` expects the `发布证据评审顺序` section; `scripts/tests/test_phase31_release_evidence_review_sequence.py` runs the future Phase 31 verifier.
- [x] Run Phase 31 Red tests and record expected failure.
  - Red evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` failed because `releaseReadiness.reviewSequenceSchemaVersion` was `undefined` and Settings did not render `发布证据评审顺序`; `python3 -m pytest scripts/tests/test_phase31_release_evidence_review_sequence.py -q` failed because `scripts/verify_phase31_release_evidence_review_sequence.py` does not exist.
- [x] Commit the Phase 31 planning and Red-test checkpoint.
  - Evidence: `ba9ce32 docs: 规划 Phase 31 发布证据评审顺序` records ADR 0028, Phase 31 spec/plan, Red tests, Red failure output, and unchanged blocked scopes.
- [x] Implement review sequence metadata, generator extension, Settings UI, verifier, README docs, and package gate.
  - Evidence: added `docs/release/clawperch-v5-release-evidence-review-sequence.json`, extended `scripts/generate_phase18_release_readiness_metadata.py` with `--include-evidence-review-sequence`, regenerated `releaseReadiness.ts`, rendered `发布证据评审顺序`, added `scripts/verify_phase31_release_evidence_review_sequence.py`, added root `pnpm verify:phase31-release-evidence-review-sequence-gate`, and documented Phase 31 in README.
- [x] Run Phase 31 Green verification.
  - Evidence: generator `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --include-evidence-review-sequence`, focused `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel`, generator `--check`, `python3 -m pytest scripts/tests/test_phase31_release_evidence_review_sequence.py -q`, and `pnpm verify:phase31-release-evidence-review-sequence-gate` passed. Phase 31 pytest and package gate were run serially because the verifier temporarily renames the Phase 31 review sequence JSON while proving Phase 30 independence.
- [x] Run final Phase 31 verification chain.
  - Evidence: `python3 -m pytest scripts/tests/test_phase31_release_evidence_review_sequence.py -q`, `pnpm verify:phase31-release-evidence-review-sequence-gate`, explicit `pnpm verify:phase13-ci-safety-refresh-gate`, `pnpm verify:phase12-safety-manifest-gate`, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, `pnpm --filter @clawperch/desktop typecheck`, Phase 31 Python compile, `pnpm verify:sensitive`, and `git diff --check` passed. Phase 31 gate also ran Phase 30/29/28/27/26/25/24/23/22/21/20/19/18/17/16/15/14 upstream gates.
- [x] Commit Phase 31 implementation checkpoint and status handoff.
  - Evidence: implementation checkpoint `e112742 feat: 添加 Phase 31 发布证据评审顺序`; this status handoff docs refresh commit records the final checkpoint and next-startup prompt.

Review: Phase 31 is complete as static release metadata and read-only Settings UI only. It keeps fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, and does not enable logs ingestion, `local-guarded` mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export/archive behavior, external-link behavior, local-file-open behavior, review-state persistence, or any runtime capability. Phase 31 verifier checks should run serially with the pytest wrapper because the verifier temporarily renames the review sequence JSON while validating Phase 30 independence.

## Phase 30 Release Evidence Acceptance Checklist Checkpoint

Status: complete. Planning/Red checkpoint: `5553632 docs: 规划 Phase 30 发布证据验收清单`. Implementation checkpoint: `3222e03 feat: 添加 Phase 30 发布证据验收清单`. Status handoff: this docs refresh commit; confirm with `git log -1 --oneline`. Scope: add a sanitized static release evidence acceptance checklist and render it in Settings from generated metadata only; no runtime/source/command/scanner/retention/export/archive/external-link/local-file-open/review-state behavior changes.

- [x] Confirm startup git status, current branch, and latest status commit.
  - Evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git branch --show-current` returned `codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `f5707f5 docs: 记录 Phase 29 发布证据覆盖矩阵状态`.
- [x] Review project lessons, todo, V5 checklist, next-startup prompt, requested Phase 8-29 specs/plans, ADR 0001-0026, Phase 29 generated metadata, SettingsPanel, generator, verifier, README gate docs, and workflow boundaries.
  - Evidence: repo-local `AGENTS.md` is not present, so the user-provided AGENTS instructions are authoritative.
- [x] Choose the next low-risk post-MVP slice.
  - Evidence: selected Phase 30 Release Evidence Acceptance Checklist because it turns the Phase 29 coverage matrix into sanitized acceptance criteria without expanding runtime/source/command/scanner/retention/export/archive/external-link/local-file-open behavior.
- [x] Write ADR 0027.
  - Evidence: `docs/architecture/adr-0027-release-evidence-acceptance-checklist.md`.
- [x] Write Phase 30 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-29-clawperch-v5-release-evidence-acceptance-checklist-design.md`.
- [x] Write Phase 30 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-29-clawperch-v5-phase30-release-evidence-acceptance-checklist.md`.
- [x] Add Phase 30 Red tests before implementation.
  - Evidence: `releaseReadiness.test.ts` expects generated acceptance checklist fields; `SettingsPanel.test.tsx` expects the `发布证据验收清单` section; `scripts/tests/test_phase30_release_evidence_acceptance_checklist.py` runs the future Phase 30 verifier.
- [x] Run Phase 30 Red tests and record expected failure.
  - Red evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` failed because `releaseReadiness.acceptanceChecklistSchemaVersion` was `undefined` and Settings did not render `发布证据验收清单`; `python3 -m pytest scripts/tests/test_phase30_release_evidence_acceptance_checklist.py -q` failed because `scripts/verify_phase30_release_evidence_acceptance_checklist.py` does not exist.
- [x] Commit the Phase 30 planning and Red-test checkpoint.
  - Evidence: this planning/Red checkpoint commit records ADR 0027, Phase 30 spec/plan, Red tests, Red failure output, and unchanged blocked scopes.
- [x] Implement acceptance checklist metadata, generator extension, Settings UI, verifier, README docs, and package gate.
  - Evidence: added `docs/release/clawperch-v5-release-evidence-acceptance-checklist.json`, extended `scripts/generate_phase18_release_readiness_metadata.py` with `--include-acceptance-checklist`, regenerated `releaseReadiness.ts`, rendered `发布证据验收清单`, added `scripts/verify_phase30_release_evidence_acceptance_checklist.py`, added root `pnpm verify:phase30-release-evidence-acceptance-checklist-gate`, and documented Phase 30 in README.
- [x] Run Phase 30 Green verification.
  - Evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel`, generator `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --check`, `python3 -m pytest scripts/tests/test_phase30_release_evidence_acceptance_checklist.py -q`, and `pnpm verify:phase30-release-evidence-acceptance-checklist-gate` passed. Phase 30 gate also ran Phase 29/28/27/26/25/24/23/22/21/20/19/18/17/16/15/14 upstream gates.
- [x] Run final Phase 30 verification chain.
  - Evidence: `python3 -m pytest scripts/tests/test_phase30_release_evidence_acceptance_checklist.py -q`, `pnpm verify:phase30-release-evidence-acceptance-checklist-gate`, explicit `pnpm verify:phase13-ci-safety-refresh-gate`, `pnpm verify:phase12-safety-manifest-gate`, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, `pnpm --filter @clawperch/desktop typecheck`, Phase 30 Python compile, `pnpm verify:sensitive`, and `git diff --check` passed.
- [x] Commit Phase 30 implementation checkpoint and status handoff.
  - Evidence: implementation checkpoint `3222e03 feat: 添加 Phase 30 发布证据验收清单`; this status handoff docs refresh commit records the final checkpoint and next-startup prompt.

Review: Phase 30 is selected as static release metadata and read-only Settings UI only. It keeps fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, and does not enable logs ingestion, `local-guarded` mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export/archive behavior, external-link behavior, local-file-open behavior, review-state persistence, or any runtime capability.

- [x] Review current prototype assets and repo status.
- [x] Confirm the next phase is product interaction prototype polish, not app implementation.
- [x] Confirm language preference: Chinese for prototype text, specs, and plans.
- [x] Confirm primary design axis: interaction and state model.
- [x] Confirm target journeys: task queue management and daily patrol monitoring.
- [x] Compare 2-3 interaction structures for combining daily monitoring with queue management.
- [x] Select the preferred V4 interaction structure: two-layer model.
- [x] Review the two-layer interaction design: patrol layer + queue work layer.
- [x] Draft the V4 interaction design spec.
- [x] Self-review the spec for ambiguity, contradictions, and scope creep.
- [x] Ask for user review before implementation planning.
- [x] Create the V4 prototype polish implementation plan.
- [x] Execute V4 prototype polish plan in isolated worktree.

## Phase 29 Release Evidence Coverage Matrix Checkpoint

Status: complete. Planning/Red checkpoint: `5af621e docs: 规划 Phase 29 发布证据覆盖矩阵`. Implementation checkpoint: `89b0a4d feat: 添加 Phase 29 发布证据覆盖矩阵`. Status handoff: this docs refresh commit; confirm with `git log -1 --oneline`. Scope: add a sanitized static release evidence coverage matrix and render it in Settings from generated metadata only; no runtime/source/command/scanner/retention/export/archive/external-link/local-file-open behavior changes.

- [x] Confirm startup git status, current branch, and latest status commit.
  - Evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git branch --show-current` returned `codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `9a6872e docs: 记录 Phase 28 发布证据目录状态` at Phase 29 startup, and the current implementation checkpoint is `89b0a4d feat: 添加 Phase 29 发布证据覆盖矩阵`.
- [x] Review project lessons, todo, V5 checklist, next-startup prompt, requested Phase 8-29 specs/plans, ADR 0001-0026, Phase 29 generated metadata, SettingsPanel, generator, verifier, README gate docs, and workflow boundaries.
  - Evidence: repo-local `AGENTS.md` is not present, so the user-provided AGENTS instructions are authoritative.
- [x] Choose the next low-risk post-MVP slice.
  - Evidence: selected Phase 29 Release Evidence Coverage Matrix because it maps existing safe evidence catalog entries to blocked release boundaries without expanding runtime/source/command/scanner/retention/export/archive/external-link/local-file-open capability.
- [x] Write ADR 0026.
  - Evidence: `docs/architecture/adr-0026-release-evidence-coverage-matrix.md`.
- [x] Write Phase 29 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-29-clawperch-v5-release-evidence-coverage-matrix-design.md`.
- [x] Write Phase 29 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-29-clawperch-v5-phase29-release-evidence-coverage-matrix.md`.
- [x] Add Phase 29 Red tests before implementation.
  - Evidence: `releaseReadiness.test.ts` expects generated coverage matrix fields; `SettingsPanel.test.tsx` expects the `发布证据覆盖矩阵` section; `scripts/tests/test_phase29_release_evidence_coverage_matrix.py` runs the future Phase 29 verifier.
- [x] Run Phase 29 Red tests and record expected failure.
  - Red evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` failed because `releaseReadiness.coverageMatrixSchemaVersion` was `undefined` and Settings did not render `发布证据覆盖矩阵`; `python3 -m pytest scripts/tests/test_phase29_release_evidence_coverage_matrix.py -q` failed because `scripts/verify_phase29_release_evidence_coverage_matrix.py` does not exist.
- [x] Run planning-doc checks before checkpoint commit.
  - Evidence: placeholder scan over ADR 0026, Phase 29 spec, and Phase 29 plan passed; `git diff --check` passed.
- [x] Commit the Phase 29 planning and Red-test checkpoint.
  - Evidence: `5af621e docs: 规划 Phase 29 发布证据覆盖矩阵`.
- [x] Implement coverage matrix JSON, generator extension, generated metadata, Settings coverage matrix UI, focused verifier, root package script, README documentation, and handoff doc checks.
  - Evidence: added `docs/release/clawperch-v5-release-evidence-coverage-matrix.json`, extended `scripts/generate_phase18_release_readiness_metadata.py` with `--include-coverage-matrix`, regenerated `releaseReadiness.ts`, rendered `发布证据覆盖矩阵`, added `scripts/verify_phase29_release_evidence_coverage_matrix.py`, added root `pnpm verify:phase29-release-evidence-coverage-matrix-gate`, and documented Phase 29 in README.
- [x] Run focused Phase 29 frontend tests.
  - Evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` passed with 2 files and 24 tests.
- [x] Run final Phase 29/28/13/12/11/10/9/8 gates plus desktop typecheck, Python compile, sensitive-marker scan, and `git diff --check`.
  - Evidence: `python3 -m pytest scripts/tests/test_phase29_release_evidence_coverage_matrix.py -q`, `pnpm verify:phase29-release-evidence-coverage-matrix-gate`, explicit `pnpm verify:phase13-ci-safety-refresh-gate`, `pnpm verify:phase12-safety-manifest-gate`, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, `pnpm --filter @clawperch/desktop typecheck`, Phase 29 Python compile, `pnpm verify:sensitive`, and `git diff --check` passed. Phase 29 gate also ran Phase 28/27/26/25/24/23/22/21/20/19/18/17/16/15/14 upstream gates.
- [x] Commit Phase 29 implementation checkpoint.
  - Evidence: `89b0a4d feat: 添加 Phase 29 发布证据覆盖矩阵`.

Review: Phase 29 is complete as static release metadata and read-only Settings UI only. It keeps fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, and does not enable logs ingestion, `local-guarded` mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export/archive behavior, external-link behavior, local-file-open behavior, or any runtime capability. Phase 29 verifier checks should run serially with the pytest wrapper because the verifier temporarily renames the coverage matrix JSON while validating independence boundaries.

## Phase 28 Release Evidence Catalog Checkpoint

Status: complete. Planning/Red checkpoint: `6652ab7 docs: 规划 Phase 28 发布证据目录`. Implementation checkpoint: `ac4878d feat: 添加 Phase 28 发布证据目录`. Scope: add a sanitized static release evidence catalog and render it in Settings from generated metadata only; no runtime/source/command/scanner/retention/export/archive/external-link/local-file-open behavior changes.

- [x] Confirm startup git status, current branch, and latest status commit.
  - Evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git branch --show-current` returned `codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `e5ff128 docs: 记录 Phase 27 发布术语表状态`.
- [x] Review project lessons, todo, V5 checklist, next-startup prompt, requested Phase 8-27 specs/plans, ADR 0001-0024, Phase 27 generated metadata, SettingsPanel, generator, verifier, README gate docs, and workflow boundaries.
  - Evidence: repo-local `AGENTS.md` is not present, so the user-provided AGENTS instructions are authoritative.
- [x] Choose the next low-risk post-MVP slice.
  - Evidence: selected Phase 28 Release Evidence Catalog because it adds sanitized checked-in evidence-surface metadata and a read-only Settings summary without expanding runtime/source/command/scanner/retention/export/archive/external-link/local-file-open capability.
- [x] Write ADR 0025.
  - Evidence: `docs/architecture/adr-0025-release-evidence-catalog.md`.
- [x] Write Phase 28 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-29-clawperch-v5-release-evidence-catalog-design.md`.
- [x] Write Phase 28 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-29-clawperch-v5-phase28-release-evidence-catalog.md`.
- [x] Add Phase 28 Red tests before implementation.
  - Evidence: `releaseReadiness.test.ts` expects generated evidence catalog fields; `SettingsPanel.test.tsx` expects the `发布证据目录` section; `scripts/tests/test_phase28_release_evidence_catalog.py` runs the future Phase 28 verifier.
- [x] Run Phase 28 Red tests and record expected failure.
  - Red evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` failed because `releaseReadiness.evidenceCatalogSchemaVersion` was `undefined` and Settings did not render `发布证据目录`; `python3 -m pytest scripts/tests/test_phase28_release_evidence_catalog.py -q` failed because `scripts/verify_phase28_release_evidence_catalog.py` does not exist.
- [x] Run planning-doc checks before checkpoint commit.
  - Evidence: placeholder scan over ADR 0025, Phase 28 spec, and Phase 28 plan passed; `git diff --check` passed.
- [x] Commit the Phase 28 planning and Red-test checkpoint.
  - Evidence: `6652ab7 docs: 规划 Phase 28 发布证据目录`.
- [x] Implement evidence catalog JSON, generator extension, generated metadata, Settings evidence catalog UI, focused verifier, root package script, README documentation, and handoff doc checks.
  - Evidence: added `docs/release/clawperch-v5-release-evidence-catalog.json`, extended `scripts/generate_phase18_release_readiness_metadata.py` with `--include-evidence-catalog`, regenerated `releaseReadiness.ts`, rendered `发布证据目录`, added `scripts/verify_phase28_release_evidence_catalog.py`, added root `pnpm verify:phase28-release-evidence-catalog-gate`, and documented Phase 28 in README.
- [x] Run focused Phase 28 frontend tests.
  - Evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` passed with 2 files and 23 tests.
- [x] Run final Phase 28/27/13/12/11/10/9/8 gates plus desktop typecheck, Python compile, sensitive-marker scan, and `git diff --check`.
  - Evidence: `python3 -m pytest scripts/tests/test_phase28_release_evidence_catalog.py -q`, `pnpm verify:phase28-release-evidence-catalog-gate`, explicit `pnpm verify:phase13-ci-safety-refresh-gate`, `pnpm verify:phase12-safety-manifest-gate`, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, `pnpm --filter @clawperch/desktop typecheck`, Phase 28 Python compile, `pnpm verify:sensitive`, and `git diff --check` passed. Phase 28 gate also ran Phase 27/26/25/24/23/22/21/20/19/18/17/16/15/14 upstream gates.
- [x] Commit Phase 28 implementation checkpoint.
  - Evidence: `ac4878d feat: 添加 Phase 28 发布证据目录`.

Review: Phase 28 remains static release metadata and read-only Settings UI only. It keeps fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, and does not enable logs ingestion, `local-guarded` mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export/archive behavior, external-link behavior, local-file-open behavior, or any runtime capability.

## Review

- Current repo contains prototype assets and generation scripts, not a runnable app.
- V4 should focus on making the desktop widget's routine monitoring and queue operations feel coherent before further visual polish.
- Written spec saved at `docs/superpowers/specs/2026-07-23-clawperch-v4-interaction-design.md`.
- User approved the V4 interaction spec and requested moving into implementation planning.
- Implementation plan saved at `docs/superpowers/plans/2026-07-23-clawperch-v4-prototype-polish.md`.
- V4 implementation started with a verifier so asset generation can be checked after each screen pass.
- User selected Subagent-Driven execution; implementation proceeded in the isolated `codex/clawperch-v4-prototype` worktree.
- V4 prototype assets now have a dedicated sibling directory, verifier, generated SVG/PNG exports, and Chinese README.
- Final V4 pass keeps V3 visual direction but clarifies the L0/L1/L2 patrol-to-queue interaction model.
- Follow-up polish localized the visible V4 copy, strengthened stale-copy checks, and made the generator easier to edit than the first compact inline-SVG pass.
- Final verification passed: generator compile, asset regeneration, content verifier, stale-copy scan, and visual storyboard review.

# ClawPerch V4.1 User Path Review

## Plan

- [x] Re-review project lessons, current V4 README, generator, verifier, and git status.
- [x] Identify the highest-impact interaction gap in the patrol-to-queue path.
- [x] Add a V4.1 command-result screen showing what happens after a safe command is sent.
- [x] Update README and verifier so the command-result path is documented and testable.
- [x] Regenerate SVG/PNG assets and run final verification.

## Review

- V4 already explains L0/L1/L2 entry and task drill-in well.
- The clearest remaining gap is post-command feedback: after the user sends a safe command, the prototype should show the task returning to the queue with a visible state change.
- V4.1 adds `09-command-result` so the safe-command flow now shows command sent, task recovery, rollback option, log access, and return-to-patrol.

# ClawPerch V4.2 Agent Fleet Status

## Plan

- [x] Review current V4/V4.1 assets, verifier, lessons, and UI/UX rules.
- [x] Add an Agent Fleet status screen where OpenClaw-created agents are first-class objects.
- [x] Add an Agent Fleet entry point from the patrol layer and update the click-flow map/storyboard.
- [x] Update README and verifier so Agent state presentation is documented and testable.
- [x] Regenerate assets, run verification, visually inspect the new Agent Fleet screen, and commit.

## Review

- Current V4 shows multiple agents in the巡检面板, but the task queue remains the dominant object model.
- V4.2 should make each OpenClaw Agent visible as a card with status, current task, runtime, heartbeat, Token / 成本, and recent event.
- V4.2 adds `10-agent-fleet` with the initial Agent status card view, selected Agent detail drawer, runtime metrics, recent events, task/log/recover actions, and the patrol-to-Agent-Fleet entry in flow map and storyboard.

# ClawPerch V4.3 Agent Fleet Horizontal Rows

## Plan

- [x] Review current Agent Fleet card matrix and define the horizontal-row interaction target.
- [x] Replace the Agent card matrix with compact horizontal Agent rows that can scale to many agents.
- [x] Add selected/expanded row affordance and keep the right-side detail drawer for the active Agent.
- [x] Update README and verifier to describe/test row-based Agent state presentation.
- [x] Regenerate SVG/PNG assets, visually inspect the Agent Fleet and storyboard, run final verification, and commit.

## Review

- User feedback: if OpenClaw creates many Agents, the 2x2 card matrix can become crowded.
- V4.3 should default to horizontal Agent status rows, with click-to-expand behavior represented by selected row state plus the existing detail drawer.
- V4.3 replaces the Agent Fleet card matrix with a compact horizontal row list: blocked Agent first, selected row expanded inline, and the detail drawer synchronized to the selected Agent.

# ClawPerch V4.4 Interactive Agent Fleet Prototype

## Plan

- [x] Create a standalone interactive HTML prototype for Agent Fleet row selection, expansion, filtering, and density switching.
- [x] Add a mock Agent runtime state JSON contract covering status definitions and 6/20/50-Agent scenarios.
- [x] Add a local verifier for required files, schema markers, accessibility markers, and prototype interaction hooks.
- [x] Update the V4 README with the interactive prototype entry and verification command.
- [x] Run static verifier plus browser interaction checks, visually inspect the prototype, and commit.

## Review

- Next-stage goal: move from static SVG review to a clickable prototype that validates whether horizontal Agent rows remain usable as Agent count grows.
- The prototype should keep the existing sci-fi HUD direction, but prioritize operational scan speed: blocked Agent first, filters visible, selected detail synchronized, and density scenarios one click away.
- Browser regression covered default 6-Agent render, 20-Agent failed filter, ROUTER detail selection, and 50-Agent reset back to all filters with SCOUT selected.

# ClawPerch V4.5 Mission Control Reference Pass

## Plan

- [x] Review Mission Control reference patterns and map them to ClawPerch's desktop patrol / Agent Fleet scope.
- [x] Add a control-plane shell to the interactive prototype: left rail, global command bar, status strip, task pipeline, activity stream, and governance signals.
- [x] Preserve the scalable horizontal Agent rows while adding row actions inspired by agent operation workflows.
- [x] Extend the mock runtime-state contract and README docs for the new overview / operations surfaces.
- [x] Update static verification, run prototype checks, inspect the browser surface, and commit the V4.5 pass.

## Review

- V4.5 references Mission Control at the information-architecture level: global command/search, task pipeline, activity stream, quality gates, and agent operation controls.
- The interactive prototype now presents ClawPerch as an Agent Mission Control workbench while preserving the scalable horizontal Agent row model.
- Runtime contract advanced to `clawperch.agent-runtime-state.v1` with control-plane surfaces, task pipeline, activity events, governance signals, and mission commands.
- Static HTML includes meaningful fallback content so preview tools that do not execute JavaScript still show the core surface.
- Verification passed: interactive prototype verifier, V4 verifier, Python compile, JS syntax check, HTTP marker check, dynamic render check, and Quick Look visual preview.

# ClawPerch V4.6 Compact Agent Rows

## Plan

- [x] Interpret user feedback: default Agent entries should be single-line bars; rich details belong to expanded state and right drawer.
- [x] Compress the default Agent row layout and move secondary details into the expanded context.
- [x] Update fallback HTML, docs, lessons, and verifier markers for the compact-row rule.
- [x] Run static, syntax, HTTP, dynamic render, and visual preview checks.

## Review

- User clarified that the content previously shown inside each Agent row should belong to the expanded state.
- V4.6 changes default Agent rows to compact single-line bars showing only Agent, status, task short name, heartbeat, and expand affordance.
- Initial Agent Fleet state is fully collapsed; clicking a row selects and toggles expanded context while the right drawer remains synchronized.
- Expanded context now carries recent event, Token / cost, tool/runtime counts, queue, and next-step actions.
- Verification covered interactive verifier, V4 verifier, Python compile, JS syntax, HTTP markers, dynamic collapsed/expanded behavior, diff check, and Quick Look preview.

# ClawPerch V4.7 Runtime Contract & Edge Cases

## Plan

- [x] Review project lessons, V4.6 progress, current runtime mock contract, interactive verifier, and git status.
- [x] Confirm next-stage direction: Runtime Contract + Edge Case Pass before app implementation.
- [x] Compare V4.7 options: runtime contract pass, visual polish, or direct desktop app MVP.
- [x] Select the recommended V4.7 scope: runtime contract 与异常场景验证.
- [x] Draft the V4.7 runtime contract and edge case design spec.
- [x] Self-review the spec for placeholders, scope creep, contradictions, and compact-row rule regressions.
- [x] Ask for user review before writing the implementation plan.
- [x] Create the V4.7 implementation plan after spec approval.
- [x] Execute the approved V4.7 implementation plan.
- [x] Strengthen the interactive verifier so the current V1 mock fails against V4.7 contract requirements.
- [x] Upgrade `agent_runtime_state.json` to `clawperch.agent-runtime-state.v2`.
- [x] Update the interactive prototype to render V2 runtime fields and edge-case UI states.
- [x] Update V4.7 documentation and run final verification.

## Review

- V4.6 already validates the compact Agent row interaction model; the next risk is whether the mock runtime state can support real OpenClaw / Codex runtime semantics.
- V4.7 should not jump directly into a desktop app MVP. It should first make Agent, Task, Event, Command, Cost, Governance, refresh, privacy, and abnormal states explicit and testable.
- Written spec saved at `docs/superpowers/specs/2026-07-23-clawperch-v4-7-runtime-contract-design.md`.
- User approved the V4.7 spec and asked to continue into implementation planning.
- Implementation plan saved at `docs/superpowers/plans/2026-07-23-clawperch-v4-7-runtime-contract.md`.

- V4.7 upgrades the interactive Agent Fleet mock data into a V2 runtime snapshot contract.
- The prototype now shows edge cases for stale heartbeat, offline Agent, command failure, missing log evidence, cost risk, approval block, and filtered-out selected detail.
- Final verification covered interactive verifier, V4 static verifier, Python compile, JavaScript syntax extraction check, and git diff whitespace check.

# ClawPerch V4.8 Runtime Adapter Spike

## Plan

- [x] Review project lessons, V4.7 completion state, runtime contract spec, and git status.
- [x] Confirm next-stage direction: Adapter-first spike before desktop app MVP.
- [x] Compare V4.8 options: adapter-first spike, desktop-shell-first MVP, or spec-only architecture pass.
- [x] Select the recommended V4.8 scope: Runtime Adapter Spike + Desktop Shell Decision.
- [x] Draft the V4.8 runtime adapter spike design spec.
- [x] Self-review the spec for placeholders, scope creep, contradictions, and privacy-boundary regressions.
- [x] Ask for user review before writing the implementation plan.
- [x] Create the V4.8 runtime adapter spike implementation plan after spec approval.
- [x] Add fake/local runtime source fixtures and failing adapter tests.
- [x] Implement the Runtime Adapter generator and regenerate `agent_runtime_state.json`.
- [x] Wire adapter generation into verifier and documentation.
- [x] Run final verification and commit the V4.8 adapter spike.

## Review

- V4.7 made `clawperch.agent-runtime-state.v2` explicit and testable; V4.8 should now prevent UI, runtime sources, and desktop shell concerns from becoming tightly coupled.
- V4.8 should not start with a full Tauri / Electron app. It should first define a Runtime Adapter boundary that can generate the V2 Runtime Snapshot from fake/local fixtures.
- Written spec saved at `docs/superpowers/specs/2026-07-23-clawperch-v4-8-runtime-adapter-spike-design.md`.
- User approved the V4.8 Runtime Adapter Spike spec and requested moving into implementation planning.
- Implementation plan saved at `docs/superpowers/plans/2026-07-23-clawperch-v4-8-runtime-adapter-spike.md`.
- V4.8 keeps the project in prototype/spike mode while moving `agent_runtime_state.json` from hand-maintained mock data to adapter-generated Runtime Snapshot output.
- The adapter fixtures cover OpenClaw Agents, Codex session state, local scanner heartbeat/offline status, and logs/evidence availability.
- The adapter tests prove source mapping, edge-case coverage, generated output stability, and privacy cleaning before the prototype verifier runs.
- Final verification covered adapter tests, adapter generation, interactive verifier, V4 verifier, Python compile, JavaScript syntax extraction check, and git diff whitespace check.

# ClawPerch V5 Desktop MVP Development Tracking

## Plan

- [x] Review the V5 desktop MVP development plan and current project state.
- [x] Create a durable phase-by-phase development checklist for V5 iteration tracking.
- [x] Link the V5 checklist from this task log.
- [x] Execute Phase 0: V5 specification, ADRs, and implementation plan.
- [x] Execute Phase 1: desktop app scaffold.
- [x] Execute Phase 2: Runtime Snapshot contract package.
- [x] Execute Phase 3: frontend prototype migration.
- [x] Execute Phase 4: adapter package and local runtime service.
- [x] Execute Phase 5: settings and SQLite persistence.
- [x] Execute Phase 6: Command Broker MVP.
- [x] Execute Phase 7: packaging and release candidate.
- [x] Execute Phase 8: post-MVP real source integration.
- [x] Execute Phase 9: diagnostic retention and release gate hardening.

## Phase 2 Runtime Contract Package Checkpoint

- [x] Confirm startup git status, branch, and latest handoff/status commit.
- [x] Review lessons, V5 checklist, next-startup prompt, V5 integration spec, implementation plan, and ADRs 0001-0005.
- [x] Run fresh Phase 1 scaffold baseline before Phase 2 edits.
- [x] Write the failing Runtime Snapshot contract schema test.
- [x] Run the failing contract test and confirm the expected package/validator failure.
- [x] Implement the shared `packages/runtime-contract` package with schema, TypeScript types, and validator.
- [x] Add complete negative schema tests from the Phase 2 plan.
- [x] Run Phase 2 verification: contract tests, contract typecheck, workspace typecheck, and `git diff --check`.
- [x] Update V5 checklist, this todo file, and next-startup prompt with evidence and next action.
- [x] Commit the Phase 2 checkpoint with a Chinese commit message.

## Phase 3 Runtime Snapshot Store and Fixture Service Checkpoint

- [x] Confirm startup git status, branch, latest commit, and existing dirty files before Phase 3 edits.
- [x] Review lessons, V5 checklist, next-startup prompt, V5 integration spec, implementation plan, and ADRs 0001-0005.
- [x] Run fresh Phase 2 baseline before Phase 3 edits.
- [x] Copy the V4.8 generated Runtime Snapshot into the desktop app fixture directory.
- [x] Write failing Runtime Snapshot store tests for loading, ready/error retention, hidden selection, and collapsed first render.
- [x] Write failing selector tests for visible Agents, detail state, commands, runtime health, and governance summary.
- [x] Implement the fixture service, store reducer/actions, and selectors.
- [x] Run Phase 3 Task 3 verification: focused runtimeSnapshot tests, desktop typecheck, workspace tests, and `git diff --check`.
- [x] Update V5 checklist, this todo file, and next-startup prompt with evidence and next action.
- [x] Commit the Phase 3 Task 3 checkpoint with a Chinese commit message.

## Phase 3 React Agent Mission Control Migration Checkpoint

- [x] Confirm startup git status, branch, latest commit, and existing dirty files before Task 4 edits.
- [x] Review lessons, V5 checklist, next-startup prompt, V5 integration spec, implementation plan, and ADRs 0001-0005.
- [x] Run fresh Task 3 focused baseline before Task 4 edits.
- [x] Write failing compact Agent row component test.
- [x] Write failing expanded Agent row component test.
- [x] Write failing drawer preservation component test.
- [x] Implement `RuntimeSnapshotPanel`, `AgentFleetView`, compact/expanded Agent rows, detail drawer, command dock/settings placeholders, and Chinese copy module.
- [x] Run Task 4 verification: focused Agent tests, desktop typecheck, desktop build, root tests/typecheck, and `git diff --check`.
- [x] Update V5 checklist and this todo file with evidence and next action.
- [x] Commit the Phase 3 Task 4 checkpoint with a Chinese commit message.
- [x] Continue Phase 3 fixture UI parity: TaskPipeline, ActivityStream, GovernancePanel, feature-level error boundaries/stale UI, keyboard navigation, command availability tests, Playwright journeys, DOM sensitive-marker scan, and screenshot review.

## Phase 3 Fixture UI Parity Checkpoint

- [x] Confirm startup git status, branch, latest commit, and existing dirty files before parity edits.
- [x] Review lessons, V5 checklist, next-startup prompt, V5 integration spec, implementation plan, and ADRs 0001-0005.
- [x] Run fresh Task 4 focused baseline before parity edits.
- [x] Write failing tests for TaskPipeline, ActivityStream, GovernancePanel, stale snapshot UI, feature-level error boundary, Agent row keyboard navigation, and command availability.
- [x] Implement TaskPipeline, ActivityStream, GovernancePanel, feature-level error boundary, stale snapshot UI, keyboard navigation, and command availability presentation.
- [x] Add Playwright fixture journeys for fixture launch, base Agent render, offline filter, failed detail, and filtered-detail preservation.
- [x] Add DOM sensitive-marker scan and screenshot capture/review evidence.
- [x] Run Phase 3 parity verification: focused tests, Playwright journeys, DOM sensitive-marker scan, screenshot review, desktop build, root tests/typecheck, and `git diff --check`.
- [x] Update V5 checklist, this todo file, and next-startup prompt with evidence and next action.
- [x] Commit the Phase 3 parity checkpoint with a Chinese commit message.

## Phase 4 Runtime Adapter Package Promotion Checkpoint

- [x] Confirm startup git status, current branch, and latest handoff/status commit before Phase 4 edits.
- [x] Review inline AGENTS.md instructions, lessons, V5 checklist, next-startup prompt, V5 integration spec, implementation plan Task 5, and ADRs 0001-0005.
- [x] Copy V4.8 adapter fixtures into `packages/runtime-adapter/fixtures/`.
- [x] Write failing adapter package tests for valid generation, degraded source exit `10`, validation failure exit `20`, privacy block exit `30`, invalid config exit `40`, unexpected provider failure exit `50`, and source timeout degradation.
- [x] Run the focused adapter package tests and record Red evidence.
- [x] Implement `clawperch_adapter` package modules for CLI, providers, sanitization, snapshot mapping, and run summaries.
- [x] Verify adapter output validates against the shared Runtime Snapshot contract semantics.
- [x] Run Phase 4 Task 5 verification: adapter package tests, adapter CLI generation, sensitive marker scan, root test/typecheck/build, and `git diff --check`.
- [x] Update V5 checklist, this todo file, and next-startup prompt with evidence and next action.
- [x] Commit the Phase 4 Task 5 checkpoint with a Chinese commit message.

## Phase 4 Tauri Local Runtime Service Checkpoint

- [x] Confirm startup git status, current branch, and latest handoff/status commit before Task 6 edits.
- [x] Review inline AGENTS.md instructions, lessons, V5 checklist, next-startup prompt, V5 integration spec, Task 6 plan, and ADRs 0001-0005.
- [x] Write failing Tauri `refresh_runtime_snapshot` command integration tests for success, validation failure mapping, degraded valid snapshot, and last-valid snapshot retention.
- [x] Write failing frontend `runtimeSnapshotService` IPC tests for `ok`, `AdapterValidationFailed`, `SourceDegraded`, and raw exception handling.
- [x] Implement Rust `CommandResponse`, typed `RuntimeError`, bounded adapter runner, fixture source config invocation, exit-code mapping, and last-valid snapshot behavior.
- [x] Register the `refresh_runtime_snapshot` Tauri command and keep React components behind the service boundary.
- [x] Implement frontend IPC service integration while preserving the fixture service for deterministic tests.
- [x] Run Task 6 verification: focused Cargo runtime snapshot tests, focused frontend service/store tests, desktop typecheck, root tests/typecheck/build, sensitive marker scan, and `git diff --check`.
- [x] Update V5 checklist, this todo file, and next-startup prompt with evidence and next action.
- [x] Commit the Phase 4 Task 6 checkpoint with a Chinese commit message.

## Phase 5 SQLite Settings and Snapshot Persistence Checkpoint

- [x] Confirm startup git status, current branch, and latest handoff/status commit before Phase 5 edits.
- [x] Review inline AGENTS.md instructions, lessons, V5 checklist, next-startup prompt, V5 integration spec, Task 7 plan, and ADRs 0001-0005.
- [x] Check in implementation plan before code edits: TDD starts with Rust storage migration/settings/snapshot retention tests, then frontend settings service/panel tests.
- [x] Write failing SQLite migration tests for empty database schema creation and `schema_migrations` tracking.
- [x] Write failing Rust settings tests for default load, invalid value rejection, round-trip validation, and reset-to-safe-defaults behavior.
- [x] Write failing Rust snapshot persistence tests for accepted snapshot persistence, latest-snapshot load, default retention count of 25, adapter run summary persistence, and cache clearing.
- [x] Write failing frontend `settingsService` and `SettingsPanel` tests for IPC parsing, current mode/privacy display, refresh interval save, safe defaults reset, and clear snapshot cache action.
- [x] Implement Rust storage migrations, settings schema validation, settings commands, snapshot persistence, adapter run persistence, and retention cleanup.
- [x] Wire accepted Runtime Snapshots from `refresh_runtime_snapshot` into storage while preserving last-valid in-memory behavior.
- [x] Implement frontend `settingsService` IPC boundary and upgrade `SettingsPanel` from placeholder to persisted settings controls.
- [x] Run Phase 5 verification: focused Cargo storage tests, focused frontend SettingsPanel/settingsService tests, root test/typecheck/build, Cargo test/clippy, SQLite sensitive-marker scan, Playwright fixture journeys, and `git diff --check`.
- [x] Update V5 checklist, this todo file, and next-startup prompt with Phase 5 evidence and next action.
- [x] Commit the Phase 5 checkpoint with a Chinese commit message.
  - Evidence: code checkpoint `577865a feat: 添加本地设置和快照持久化`.

Phase 5 Red evidence:

- Rust storage tests failed before implementation with `could not find storage in clawperch_desktop`.
- Frontend settings tests failed before implementation because `settingsService` did not exist.

Phase 5 verification evidence:

- Focused storage tests passed: `cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml --test storage_migrations` with 9 tests.
- Focused settings tests passed: `pnpm --filter @clawperch/desktop test -- --run SettingsPanel settingsService` with 9 tests.
- Root verification passed: `pnpm test` with 51 total tests, `pnpm typecheck`, `pnpm build`, full `cargo test`, `cargo clippy -- -D warnings`, adapter pytest with 10 tests, and `pnpm validate:runtime-fixtures`.
- Playwright fixture journeys passed after installing the missing local Chromium runtime: `pnpm --filter @clawperch/desktop test:e2e` with 4 tests.
- Privacy and whitespace verification passed: SQLite/e2e/dist/adapter sensitive marker scan over 15 files and `git diff --check`.
- Phase 5 is closed for Task 7 MVP scope. Deferred from this slice: source-config allowlist validation until real-source integration, and age-based retention until an age setting is introduced.

## Phase 6 Command Broker MVP Checkpoint

- [x] Confirm startup git status, current branch, and latest handoff/status commit before Phase 6 edits.
- [x] Review inline AGENTS.md instructions, lessons, V5 checklist, next-startup prompt, V5 integration spec, Task 8 plan, and ADR 0005.
- [x] Write failing Rust Command Broker tests for unknown command blocking, safe command preview/execution, guarded approval preview, stale snapshot blocking, dangerous command blocking, and audit metadata.
- [x] Write failing frontend command service and CommandPreviewDialog tests for safe preview, guarded approval copy, dangerous blocked state, and shell-string/forbidden-marker absence.
- [x] Implement Rust Command Broker contracts, whitelist, broker decision logic, Tauri commands, and command audit persistence.
- [x] Implement frontend `commandService`, `CommandPreviewDialog`, and upgrade `CommandDock` from static chips to broker-backed previews.
- [x] Run Phase 6 verification: focused Cargo broker tests, focused command UI/service tests, root test/typecheck/build, Cargo test/clippy, command audit sensitive-marker scan, and `git diff --check`.
- [x] Update V5 checklist, this todo file, and next-startup prompt with Phase 6 evidence and next action.
- [x] Commit the Phase 6 checkpoint with a Chinese commit message.
  - Evidence: code checkpoint `5e4b882 feat: 添加 Command Broker 安全模型`; status handoff checkpoint `5e960b9 docs: 记录 ClawPerch V5 Phase 6 状态`.

Phase 6 Red evidence:

- Rust broker tests failed before implementation because `clawperch_desktop::command_broker` and `SqliteStorage::command_audit_records` did not exist.
- Frontend command tests failed before implementation because `commandService` and `CommandPreviewDialog` did not exist.
- CommandDock refresh callback coverage failed until broker command results notified the parent Runtime Snapshot surface.

Phase 6 verification evidence:

- Focused broker tests passed: `cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml --test command_broker` with 7 tests.
- Focused command UI/service tests passed: `pnpm --filter @clawperch/desktop test -- --run Command` with 11 tests.
- Runtime Snapshot regression passed: `pnpm --filter @clawperch/desktop test -- --run RuntimeSnapshotPanel` with 1 test.
- Root verification passed: `pnpm test` with 60 total tests, `pnpm typecheck`, `pnpm build`, full `cargo test`, `cargo clippy -- -D warnings`, adapter pytest with 10 tests, and `pnpm validate:runtime-fixtures`.
- Playwright fixture journeys passed with 4 tests, including the broker-backed command preview path.
- Privacy and whitespace verification passed: command-audit/rendered UI sensitive marker scan over 17 files and `git diff --check`.
- Phase 6 is closed for Task 8 MVP scope. Dangerous command execution remains intentionally blocked; real-source command integration remains deferred behind Phase 8 source boundaries.

## Phase 7 Task 9 E2E / Sensitive Marker Scan / Visual Regression Checkpoint

- [x] Confirm startup git status, current branch, and latest handoff/status commit before Phase 7 edits.
  - Evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `ec9706b docs: 刷新 ClawPerch V5 续跑状态`.
- [x] Review inline AGENTS.md instructions, lessons, V5 checklist, next-startup prompt, V5 integration spec, Task 9 plan, and ADRs 0001-0005.
- [x] Write failing Playwright coverage for guarded command block state, settings refresh interval persistence, and additional visual artifacts.
  - Red evidence: `pnpm --filter @clawperch/desktop test:e2e` failed with 3 failures: missing `command-preview-dialog` test hook and refresh interval resetting to `60` after reload.
- [x] Strengthen sensitive-marker scan defaults to include DOM artifacts, dist output, SQLite storage artifacts, command audit artifacts, and adapter artifacts.
  - Evidence: default roots now include `apps/desktop/e2e/.artifacts`, `apps/desktop/dist`, `apps/desktop/src-tauri/tests/.artifacts/storage`, `apps/desktop/src-tauri/tests/.artifacts/command-broker`, adapter fixtures, and adapter artifacts.
- [x] Add or preserve stable operational test hooks for `agent-row`, `agent-detail-drawer`, `runtime-mode-badge`, `source-health-panel`, `command-preview-dialog`, and `settings-panel`.
- [x] Implement the minimum UI/test support needed for Task 9 journeys while preserving compact collapsed Agent rows.
  - Evidence: added browser fixture settings persistence behind the service boundary; Tauri environments still use SQLite IPC.
- [x] Run Task 9 verification: Playwright journeys, sensitive-marker scan, root tests/typecheck/build, and `git diff --check`.
  - Evidence: `python3 scripts/verify_v5_local.py` passed; it ran 6 Playwright journeys, validated 5 DOM artifacts and 5 screenshots, ran `pnpm build`, scanned 22 files for sensitive markers, ran root `pnpm test` with 61 total tests, ran root `pnpm typecheck`, and ran `git diff --check`.
- [x] Update V5 checklist, this todo file, and next-startup prompt with Phase 7 Task 9 evidence and next action.
  - Evidence: refreshed docs after code checkpoint `3976b37 test: 添加 V5 端到端和隐私验证`; next action is Phase 7 Task 10 packaging/release candidate.
- [x] Commit the Phase 7 Task 9 checkpoint with a Chinese commit message.
  - Evidence: code checkpoint `3976b37 test: 添加 V5 端到端和隐私验证`; status checkpoint commit follows this docs refresh.

Phase 7 Task 9 planning notes:

- Existing E2E already covers fixture launch, base Agent render, 20/50 density, offline filter, failed-command detail, filtered-detail preservation, and a safe command preview path.
- Current gaps before Task 9 implementation: guarded command block state is not independently asserted, settings refresh interval is not verified across UI state reload, visual screenshots only cover base and 50-Agent density, and the default sensitive-marker scan omits SQLite storage and command-audit artifact directories.

## Phase 7 Task 10 Packaging and Release Candidate Smoke Checkpoint

Status: complete. Code checkpoint: `466020c chore: 准备 ClawPerch V5 发布候选验证`.

- [x] Confirm startup git status, current branch, and latest handoff/status commit before Task 10 edits.
  - Evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `fc87031 docs: 记录 ClawPerch V5 Phase 7 Task 9 状态`.
- [x] Review inline AGENTS.md instructions, lessons, V5 checklist, next-startup prompt, V5 integration spec, Task 10 plan, and ADRs 0001-0005.
- [x] Write release verification script that keeps the Task 9 E2E / sensitive-marker / screenshot gate and adds packaged build, app metadata, release docs, and dependency audit checks.
  - Evidence: `scripts/verify_v5_release_candidate.py` validates release docs, Tauri metadata, root scripts, frozen install, production dependency audit, Task 9 local gate, adapter pytest, Cargo test/clippy, Tauri debug `.app` bundle, packaged metadata/resources marker scan, and `git diff --check`.
- [x] Run the release verification script before metadata/docs are complete and record the expected Red evidence.
  - Red evidence: first run failed with `Missing required release file: docs/release/clawperch-v5-mvp-qa.md`.
- [x] Add manual QA checklist and release notes under `docs/release/`.
  - Evidence: added `docs/release/clawperch-v5-mvp-qa.md` and `docs/release/clawperch-v5-mvp-release-notes.md`.
- [x] Update app metadata in `apps/desktop/src-tauri/tauri.conf.json` and package scripts without changing runtime behavior.
  - Evidence: Tauri bundle metadata now includes app target, icon, category, short description, and long description; root scripts include `verify:v5-release` and `audit:deps`.
- [x] Run Task 10 verification: release candidate verifier, packaged build smoke, dependency audit, Task 9 local gate, sensitive-marker scan, root tests/typecheck/build, Cargo tests/clippy, adapter pytest, and `git diff --check`.
  - Evidence: `python3 scripts/verify_v5_release_candidate.py` passed. It ran frozen install, `pnpm audit --prod --audit-level high` with no known vulnerabilities, `pnpm verify:v5-local` with 6 Playwright journeys and 5 screenshots, adapter pytest with 10 tests, full Cargo tests with 23 integration tests, Cargo Clippy with `-D warnings`, Tauri debug bundle at `apps/desktop/src-tauri/target/debug/bundle/macos/ClawPerch.app`, packaged app process launch smoke, packaged metadata/resources sensitive-marker scan over 24 files, and `git diff --check`.
- [x] Update V5 checklist, this todo file, and next-startup prompt with Phase 7 Task 10 evidence and next action.
  - Evidence: refreshed docs after code checkpoint `466020c chore: 准备 ClawPerch V5 发布候选验证`; next action is Phase 8 post-MVP real-source integration planning.
- [x] Commit the Phase 7 Task 10 checkpoint with a Chinese commit message.
  - Evidence: code checkpoint `466020c chore: 准备 ClawPerch V5 发布候选验证`; status checkpoint commit follows this docs refresh.

## Phase 8 Post-MVP Real Source Integration Spec Checkpoint

Status: complete. Spec checkpoint: `130b6c3 docs: 编写 ClawPerch V5 Phase 8 真实来源集成规格`. Scope: spec-only checkpoint before enabling any real source provider.

- [x] Confirm startup git status, current branch, and latest handoff/status commit before Phase 8 edits.
  - Evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git branch --show-current` returned `codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `9b8e184 docs: 记录 ClawPerch V5 Phase 7 Task 10 状态`.
- [x] Review inline AGENTS.md instructions, lessons, V5 checklist, next-startup prompt, V5 integration spec, implementation plan, V5 development plan, and ADRs 0001-0005.
  - Evidence: repo-local `AGENTS.md` was not present; user-provided AGENTS instructions are authoritative for this turn.
- [x] Inspect current source-config, adapter, storage, runtime refresh, privacy, fixture regression, and Command Broker boundaries before writing Phase 8 spec.
  - Evidence: current adapter config is fixture-only, `source_configs` has table-only support, settings already accepts `local-readonly`, adapter runner invokes fixture config, and Command Broker blocks `execute_shell_command`.
- [x] Create post-MVP real-source integration spec.
  - Evidence: `docs/superpowers/specs/2026-07-25-clawperch-v5-post-mvp-real-source-integration-design.md`.
- [x] Explicitly define OpenClaw/Codex/local scanner source config, read-only provider boundaries, allowlist UX, source health degradation, privacy probe samples, fixture-mode deterministic regression, and Command Broker dangerous-command non-regression.
  - Evidence: spec sections 5-11 cover the required Phase 8 boundaries.
- [x] Verify the Phase 8 spec checkpoint.
  - Evidence: placeholder scan over the Phase 8 spec/status docs produced no matches; `git diff --check` passed.
- [x] Commit the Phase 8 spec checkpoint with a Chinese commit message.
  - Evidence: `130b6c3 docs: 编写 ClawPerch V5 Phase 8 真实来源集成规格`.
- [x] Update V5 checklist, this todo file, and next-startup prompt with the Phase 8 spec checkpoint SHA and next action.
  - Evidence: this status refresh records next action as the source config contract + persistence implementation plan before real providers are enabled.
- [x] Commit the Phase 8 spec status handoff with a Chinese commit message.
  - Evidence: status checkpoint is this docs refresh commit.

## Phase 8 Source Config Contract and Persistence Plan Checkpoint

Status: complete. Plan checkpoint: `e196d7f docs: 编写 ClawPerch V5 Phase 8 source config 实施计划`. Scope: implementation-plan checkpoint only; no real OpenClaw, Codex, local scanner, logs, local-guarded mutation, or dangerous command execution has been enabled.

- [x] Confirm startup git status, current branch, and latest handoff/status commit before writing the Phase 8 implementation plan.
  - Evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `e87d6fa docs: 记录 ClawPerch V5 Phase 8 规格状态` at startup.
- [x] Review user-provided AGENTS.md instructions, lessons, V5 checklist, next-startup prompt, V5 specs/plans, ADRs 0001-0005, and relevant source-config/settings/adapter/command code boundaries.
  - Evidence: repo-local `AGENTS.md` was not present; user-provided AGENTS instructions are authoritative. Reviewed `source_configs` migration, settings storage/commands, runtime adapter provider loading, SettingsPanel/settingsService, and Command Broker tests.
- [x] Create the source config contract + persistence implementation plan using `writing-plans`.
  - Evidence: `docs/superpowers/plans/2026-07-25-clawperch-v5-phase8-source-config-contract-persistence.md`.
- [x] Cover source config schema/types, SQLite `source_configs` read/write commands, Tauri/frontend Settings integration, path allowlist validation, disabled-provider semantics, fixture deterministic regression, privacy probe Red tests, and Command Broker dangerous-block regression.
  - Evidence: plan Tasks 1-9 cover the requested scope and keep real providers disabled until follow-on provider checkpoints.
- [x] Verify the plan checkpoint before commit.
  - Evidence: placeholder scan over the plan produced no unresolved marker matches; `git diff --check` passed.
- [x] Commit the Phase 8 source config implementation plan with a Chinese commit message.
  - Evidence: `e196d7f docs: 编写 ClawPerch V5 Phase 8 source config 实施计划`.
- [x] Execute the source config contract + persistence implementation plan after plan check-in.
  - Evidence: source-config checkpoint completed through Task 9 with final verification gate; real providers remain disabled and are tracked as the next Phase 8 scope.

## Phase 8 Source Config Contract and Persistence Implementation Checkpoint

Status: complete after implementation. Scope: source-config v1 schema/types, SQLite read/write commands, Settings source-config service/UI, path allowlist validation, disabled-provider semantics, fixture deterministic regression, privacy red tests, Command Broker dangerous-block regression, and full checkpoint verification. Real OpenClaw/Codex/local scanner providers remain disabled and not implemented.

- [x] Review user-provided AGENTS.md instructions, lessons, todo, V5 checklist, next-startup prompt, V5 specs/plans, ADRs 0001-0005, and the Phase 8 source config implementation plan.
- [x] Task 1: implement shared source-config v1 schema/types/validator with Red-Green contract tests.
  - Red evidence: `pnpm --filter @clawperch/runtime-contract test -- --run source-config` failed with 5 failures because `validateSourceConfig` was not exported.
  - Green evidence: focused source-config tests passed with 5 tests, runtime-contract regression passed with 15 tests across runtime snapshot and source config, `pnpm --filter @clawperch/runtime-contract typecheck` passed, and `git diff --check` passed.
  - Code checkpoint: `411d033 feat: 添加 source config 共享契约`.
- [x] Task 2: implement SQLite `source_configs` read/write storage and allowlist validation.
  - Red evidence: `cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml source_config_storage` failed with unresolved `SourceConfig`, `SourceProviderName`, `load_source_config`, `save_source_config`, and `StorageErrorCode::SourceConfigInvalid`.
  - Green evidence: `cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml --test source_config_storage` passed with 5 tests; `cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml --test storage_migrations` passed with 9 tests; `git diff --check` passed.
  - Code checkpoint: `3076a3d feat: 持久化 source config 并校验 allowlist`.
- [x] Task 3: expose Tauri source-config load/save/path-preview commands.
  - Restart evidence: Task 3 command implementation was already present at `bdb777d feat: 暴露 source config 本地命令` when this turn resumed.
  - Green evidence: `cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml --test source_config_command` passed with 4 tests; `cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml source_config` passed; `cargo fmt --manifest-path apps/desktop/src-tauri/Cargo.toml --check` passed; `cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml --test command_broker` passed with 7 tests; `cargo clippy --manifest-path apps/desktop/src-tauri/Cargo.toml -- -D warnings` passed; `git diff --check` passed.
  - Review fix: `d0f1ce7 fix: 校验 source config 路径预览` routes preview through storage allowlist/canonical validation so broad root/home-style paths are not reported as allowed.
- [x] Task 4: add frontend source-config service and browser fallback.
  - Red evidence: `pnpm --filter @clawperch/desktop test -- --run sourceConfigService` failed because `./sourceConfigService` did not exist.
  - Green evidence: `pnpm --filter @clawperch/desktop test -- --run sourceConfigService settingsService` passed with 11 tests; `pnpm --filter @clawperch/desktop typecheck` passed; `git diff --check` passed.
  - Code checkpoint: `ab2d661 feat: 接入 source config 前端服务`.
- [x] Task 5: integrate source-config controls into SettingsPanel without enabling real reads.
  - Red evidence: `pnpm --filter @clawperch/desktop test -- --run SettingsPanel` failed with missing source-config provider state, OpenClaw checkbox, scanner budget fields, and source reset button.
  - Green evidence: `pnpm --filter @clawperch/desktop test -- --run SettingsPanel sourceConfigService` passed with 13 tests; `pnpm --filter @clawperch/desktop typecheck` passed; `git diff --check` passed.
  - Code checkpoint: `132ee39 feat: 添加来源配置设置界面`.
- [x] Task 6: support adapter disabled-provider semantics while preserving fixture determinism.
  - Red evidence: `python3 -m pytest packages/runtime-adapter/py/tests -q` failed because local-readonly disabled Codex returned exit `40` SourceConfigInvalid.
  - Green evidence: adapter pytest passed with 12 tests; `pnpm validate:runtime-fixtures` passed with 10 runtime snapshot fixture tests; `git diff --check` passed.
  - Code checkpoint: `48ab990 feat: 支持 source config 禁用来源语义`.
- [x] Task 7: add source-config privacy probe Red tests.
  - Red evidence: `python3 -m pytest packages/runtime-adapter/py/tests -q -k privacy` failed because source-config path markers returned exit `0` instead of privacy exit `30`.
  - Green evidence: adapter pytest passed with 16 tests; `cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml --test source_config_storage` passed with 6 tests; `python3 scripts/verify_sensitive_markers.py` passed across 22 files; `git diff --check` passed.
  - Code checkpoint: `0b49c54 test: 添加 source config 隐私红线回归`.
- [x] Task 8: lock Command Broker dangerous-command blocking regressions.
  - Regression evidence: `cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml --test command_broker` passed with 9 tests; `pnpm --filter @clawperch/desktop test -- --run commandService CommandPreviewDialog CommandDock` passed with 12 tests; `git diff --check` passed.
  - Code checkpoint: `809c309 test: 固定危险命令阻断回归`.
- [x] Task 9: run full source-config checkpoint verification and refresh status handoff docs.
  - Gate evidence: `pnpm --filter @clawperch/runtime-contract test -- --run source-config` passed with 5 tests; `pnpm --filter @clawperch/runtime-contract typecheck` passed; `cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml source_config` passed with source-config command/storage coverage; `cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml --test command_broker` passed with 9 tests; `python3 -m pytest packages/runtime-adapter/py/tests -q` passed with 16 tests; `pnpm validate:runtime-fixtures` passed with 10 tests; `pnpm --filter @clawperch/desktop test -- --run SettingsPanel sourceConfigService settingsService commandService CommandPreviewDialog CommandDock` passed with 31 tests; `pnpm --filter @clawperch/desktop typecheck` passed; `python3 scripts/verify_sensitive_markers.py` passed across 22 files; `git diff --check` passed.
  - E2E evidence: `pnpm --filter @clawperch/desktop test:e2e` passed with 6 fixture journeys after fixing Settings status live-region naming.
  - Fix checkpoint: `65cf1c9 fix: 稳定设置状态可访问定位`.

## Phase 8 Source Config Contract and Persistence Checkpoint

Status: complete after implementation. Scope: source-config v1 schema/types, SQLite read/write commands, Settings source-config service/UI, path allowlist validation, disabled-provider semantics, fixture deterministic regression, privacy red tests, and Command Broker dangerous-block regression.

- [x] Implement shared source-config contract and validator.
- [x] Persist source config through SQLite `source_configs` rows.
- [x] Add Tauri/frontend source-config read/write/preview commands and services.
- [x] Validate enabled provider paths with explicit allowlists and canonicalization.
- [x] Preserve disabled-provider semantics without payload contribution.
- [x] Prove fixture mode stays deterministic.
- [x] Add source-config privacy red tests.
- [x] Prove dangerous Command Broker paths remain blocked.
- [x] Run source-config checkpoint verification.
- [x] Implement first real OpenClaw read-only provider behind source config.
  - Evidence: `d361bb0 feat: 添加 OpenClaw 只读来源 provider`.

Review: source-config contract/persistence is complete. OpenClaw and Codex read-only providers are now implemented behind source config. Local scanner reads, local-guarded mutations, and dangerous commands remain disabled.

## Phase 8 OpenClaw Read-Only Provider Checkpoint

Status: complete. Code checkpoint: `d361bb0 feat: 添加 OpenClaw 只读来源 provider`. Scope: first read-only OpenClaw provider behind source config. Real Codex provider, local scanner reads, logs ingestion, local-guarded mutations, and dangerous commands remain disabled.

- [x] Confirm startup git status, current branch, and latest handoff/status commit.
  - Evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `43ac5b7 docs: 记录 ClawPerch V5 Phase 8 source config 完成状态`.
- [x] Review user-provided AGENTS.md instructions, lessons, todo, V5 checklist, next-startup prompt, V5 specs/plans, ADRs 0001-0005, and current source-config/adapter boundaries.
- [x] Plan and check in before implementation.
  - Plan: write OpenClaw provider Red tests first, confirm expected failures, then add the minimum adapter/provider implementation needed to pass without enabling Codex/local scanner/log real reads or dangerous commands.
- [x] Write OpenClaw provider Red tests covering source config enabled/disabled behavior.
- [x] Write OpenClaw provider Red tests covering allowlist/canonical path validation.
- [x] Write OpenClaw provider Red tests covering provider-specific privacy probes.
- [x] Write OpenClaw provider Red tests covering source health degradation.
- [x] Write OpenClaw provider Red tests covering fixture deterministic regression.
- [x] Run the focused Red test command and record the expected failure output.
  - Red evidence: `python3 -m pytest packages/runtime-adapter/py/tests/test_runtime_adapter.py -q -k "local_readonly_openclaw or openclaw_local_readonly"` failed with 5 failures because enabled `openclaw-local-state` still returned `SourceConfigInvalid` and privacy/degradation cases could not reach provider payload loading.
- [x] Implement the minimum OpenClaw read-only provider boundary behind `openclaw-local-state`.
  - Evidence: `packages/runtime-adapter/py/clawperch_adapter/providers.py` now dispatches only `openclaw-local-state` to `rootPath/agents.json`, canonicalizes absolute/relative roots, rejects relative root escapes, keeps fixture providers on `path`, and rejects Codex/localScanner/logs real reads in this checkpoint.
- [x] Run focused Green verification plus fixture/privacy/Command Broker regressions.
  - Green evidence: focused OpenClaw provider tests passed with 6 tests; full adapter pytest passed with 23 tests; `pnpm validate:runtime-fixtures` passed with 10 tests; `cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml --test command_broker` passed with 9 tests; `pnpm --filter @clawperch/runtime-contract test -- --run source-config` passed with 5 tests; `cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml source_config` passed with source-config command/storage coverage; focused desktop settings/source/command tests passed with 31 tests; `pnpm test` passed with 76 total JS/TS tests; `pnpm typecheck`, `pnpm build`, full Cargo tests, Cargo Clippy, Playwright fixture journeys with 6 tests, sensitive-marker scan over 22 files, and `git diff --check` all passed.
- [x] Update V5 checklist, this todo file, and next-startup prompt with completed/unfinished scope and verification evidence.
- [x] Commit the OpenClaw provider checkpoint with a Chinese commit message.
  - Evidence: `d361bb0 feat: 添加 OpenClaw 只读来源 provider`.

Review: OpenClaw local-state read-only provider became the first real-source provider boundary. It reads only `agents.json` under an explicit `rootPath`, maps sanitized OpenClaw Agent/task summaries into a validated Runtime Snapshot, supports disabled-provider `unknown` health, blocks privacy probe payloads with exit `30`, degrades timeout simulations with exit `10`, and does not alter fixture-mode output. At that checkpoint, Codex, Local Scanner, logs ingestion, source health history UI, local-guarded mutations, and dangerous commands were still not completed.

## Phase 8 Codex Read-Only Provider Checkpoint

Status: complete. Code checkpoint: `60aea9f feat: 添加 Codex 只读来源 provider`. Scope: add the next read-only provider boundary for Codex session indexes behind source config. Local scanner reads, logs ingestion, local-guarded mutations, and dangerous commands remain disabled.

- [x] Confirm startup git status, current branch, and latest handoff/status commit.
  - Evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git branch --show-current` returned `codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `6b8ef84 docs: 记录 ClawPerch V5 Phase 8 OpenClaw provider 状态`.
- [x] Review user-provided AGENTS.md instructions, lessons, todo, V5 checklist, next-startup prompt, Phase 8 specs/plans, ADRs 0001-0005, and current adapter/source-config boundaries.
- [x] Plan and check in before implementation.
  - Plan: write Codex provider Red tests first, confirm expected failures, then add the minimum adapter/provider implementation needed to pass without enabling local scanner/log real reads or dangerous commands.
- [x] Write Codex provider Red tests covering source config enabled/disabled behavior.
- [x] Write Codex provider Red tests covering session root canonical path validation.
- [x] Write Codex provider Red tests covering provider-specific privacy probes.
- [x] Write Codex provider Red tests covering source health degradation.
- [x] Write Codex provider Red tests covering fixture deterministic regression and OpenClaw provider non-regression.
- [x] Run the focused Red test command and record the expected failure output.
  - Red evidence: `python3 -m pytest packages/runtime-adapter/py/tests/test_runtime_adapter.py -q -k "codex_provider or codex_relative or codex_privacy or codex_timeout or codex_local_readonly"` failed with 6 failures because enabled `codex-session-index` still returned `SourceConfigInvalid` and privacy/degradation cases could not reach Codex payload loading.
- [x] Implement the minimum Codex read-only provider boundary behind `codex-session-index`.
  - Evidence: `packages/runtime-adapter/py/clawperch_adapter/providers.py` now dispatches `codex-session-index` to explicit `sessionRoots/*/sessions.json`, canonicalizes absolute/relative roots, rejects relative root escapes, scans the raw Codex session envelope before mapping summaries, and still rejects local scanner/log real reads in this checkpoint.
- [x] Run focused Green verification plus fixture/privacy/Command Broker regressions.
  - Green evidence: focused Codex provider tests passed with 7 tests; focused OpenClaw non-regression passed with 6 tests; full adapter pytest passed with 30 tests; `pnpm validate:runtime-fixtures` passed with 10 tests; `pnpm --filter @clawperch/runtime-contract test -- --run source-config` passed with 5 tests; `cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml source_config` passed with 7 source-config command/storage tests; `cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml --test command_broker` passed with 9 tests; focused desktop settings/source/command tests passed with 31 tests; `pnpm test` passed with 76 total JS/TS tests; `pnpm typecheck`, `pnpm build`, full Cargo tests, Cargo Clippy, Playwright fixture journeys with 6 tests, sensitive-marker scan over 22 files, and `git diff --check` all passed.
- [x] Update V5 checklist, this todo file, and next-startup prompt with completed/unfinished scope and verification evidence.
- [x] Commit the Codex provider checkpoint with a Chinese commit message.
  - Evidence: `60aea9f feat: 添加 Codex 只读来源 provider`.

Review: Codex session-index read-only provider became the second real-source provider boundary. It reads only `sessions.json` under explicit `sessionRoots`, maps sanitized Codex session/task summaries into a validated Runtime Snapshot, supports disabled-provider `unknown` health through existing semantics, blocks provider-specific privacy probes with exit `30`, degrades timeout simulations with exit `10`, preserves OpenClaw payloads when Codex is degraded, and does not alter fixture-mode output. At that checkpoint, Local Scanner, logs ingestion, source health history UI, local-guarded mutations, and dangerous commands were still not completed.

## Phase 8 Local Scanner Read-Only Provider Checkpoint

Status: complete. Code checkpoint: `47b3760 feat: 添加 Local Scanner 只读来源 provider`. Scope: add the local scanner read-only provider boundary behind source config without enabling logs ingestion, local-guarded mutations, or dangerous commands.

- [x] Confirm startup git status, current branch, and latest handoff/status commit.
  - Evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `49788be docs: 记录 ClawPerch V5 Phase 8 Codex provider 状态`.
- [x] Review user-provided AGENTS.md instructions, lessons, todo, V5 checklist, next-startup prompt, Phase 8 specs/plans, ADRs 0001-0005, and current adapter/source-config boundaries.
  - Evidence: repo-local `AGENTS.md` is not present; user-provided AGENTS instructions are authoritative. Current adapter still rejects `local-scanner-readonly` real reads before this checkpoint.
- [x] Plan and check in before implementation.
  - Plan: write local scanner provider Red tests first, confirm expected failures, then add the minimum adapter/provider implementation needed to pass while keeping fixture mode deterministic, OpenClaw/Codex non-regressed, logs real reads disabled, and Command Broker dangerous commands blocked.
- [x] Write local scanner Red tests covering allowlisted root metadata reads.
- [x] Write local scanner Red tests covering symlink/root escape rejection.
- [x] Write local scanner Red tests covering scan budget enforcement.
- [x] Write local scanner Red tests covering provider-specific privacy probes.
- [x] Write local scanner Red tests covering source health degradation.
- [x] Write local scanner Red tests covering fixture deterministic regression and OpenClaw/Codex provider non-regression.
- [x] Run the focused Red test command and record the expected failure output.
  - Red evidence: `python3 -m pytest packages/runtime-adapter/py/tests/test_runtime_adapter.py -q -k "local_scanner"` failed with 6 failures because enabled `local-scanner-readonly` still returned `SourceConfigInvalid`; symlink/root rejection cases remained blocked by the current broad real-read guard.
- [x] Implement the minimum local scanner read-only provider boundary behind `local-scanner-readonly`.
  - Evidence: `packages/runtime-adapter/py/clawperch_adapter/providers.py` now dispatches `local-scanner-readonly` to explicit `allowlistedRoots`, canonicalizes absolute/relative roots, rejects relative root escapes and symlink roots, enforces `maxFiles` as degraded source health, privacy-scans file samples without persisting bodies, emits metadata-only source health, and does not create local Scanner Agents.
- [x] Run focused Green verification plus fixture/privacy/Command Broker regressions.
  - Green evidence: focused local scanner provider tests passed with 9 tests; full adapter pytest passed with 38 tests; `pnpm validate:runtime-fixtures` passed with 10 tests; `pnpm --filter @clawperch/runtime-contract test -- --run source-config` passed with 5 tests; `cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml source_config` passed with 7 source-config command/storage tests; `cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml --test command_broker` passed with 9 tests; focused desktop settings/source/command/runtime tests passed with 51 tests; `pnpm test` passed with 76 total JS/TS tests; `pnpm typecheck`, `pnpm build`, full Cargo tests, Cargo Clippy, Playwright fixture journeys with 6 tests, sensitive-marker scan over 22 files, and `git diff --check` all passed.
- [x] Update V5 checklist, this todo file, and next-startup prompt with completed/unfinished scope and verification evidence.
- [x] Commit the local scanner provider checkpoint with a Chinese commit message.
  - Evidence: `47b3760 feat: 添加 Local Scanner 只读来源 provider`.

Review: Local scanner read-only provider became the third real-source provider boundary. It reads only explicit allowlisted roots, rejects broad/root-escape/symlink-root paths, counts bounded metadata under `maxDepth` / `maxFiles`, reports source health without adding local Agents, blocks provider-specific privacy probes with exit `30`, degrades scan-budget or timeout cases with exit `10`, preserves OpenClaw/Codex payloads when scanner degrades, and does not alter fixture-mode output. At that checkpoint, logs ingestion, source health history UI, local-guarded mutations, and dangerous commands were still not completed.

## Phase 8 Source Health Inspection/History Checkpoint

Status: complete. Code checkpoint: `a610d2e feat: 添加来源健康历史检查`. Scope: derive source health history from sanitized `adapter_runs.source_states_json` / adapter run summaries, expose read-only UI inspection, and keep fixture determinism, privacy, and Command Broker safety unchanged.

- [x] Confirm startup git status, current branch, and latest handoff/status commit.
  - Evidence: `git status --short` returned clean; `git branch --show-current` returned `codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `aa74bd8 docs: 记录阶段交接习惯`, which is newer than the previous `15a94fb` Local Scanner provider status checkpoint named in the startup prompt.
- [x] Review user-provided AGENTS.md instructions, lessons, todo, V5 checklist, next-startup prompt, Phase 8 specs/plans, ADRs 0001-0005, and current adapter/source-config/runtime boundaries.
  - Evidence: repo-local `AGENTS.md` is not present; user-provided AGENTS instructions are authoritative. Reviewed Phase 8 source health degradation requirements, SQLite `adapter_runs` rules, Runtime Snapshot validation, Command Broker safety ADR, and current GovernancePanel/sourceHealth rendering.
- [x] Write Red Rust storage/command tests for source health history from sanitized adapter runs.
  - Red evidence: `cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml --test source_health_history` failed because `get_source_health_history_with_storage` did not exist.
- [x] Write Red frontend service/UI tests for OpenClaw/Codex/Local Scanner healthy/degraded/offline/unknown history display.
  - Red evidence: `pnpm --filter @clawperch/desktop test -- --run sourceHealthService controlPlane` failed because `sourceHealthService` did not exist and GovernancePanel did not render 来源健康历史.
- [x] Implement the minimum storage query, Tauri command, frontend service, and source health inspection UI needed to pass.
  - Evidence: SQLite exposes bounded `source_health_history` from `adapter_runs.source_states_json`; Tauri registers `get_source_health_history`; React `sourceHealthService` loads IPC/fixture history; GovernancePanel renders 来源健康历史.
- [x] Add privacy assertions proving history rows do not render raw logs, paths, prompts, full commands, or forbidden markers.
  - Evidence: Rust adapter-run history rejects raw local paths before SQLite write; frontend service/UI tests redact forbidden markers and `/Users/...`-style paths; dist sensitive-marker scan passed after marker literals were removed from production source.
- [x] Run focused Green verification plus fixture deterministic, privacy scan, and Command Broker dangerous-block regressions.
  - Evidence: focused source health Rust tests passed with 2 tests; focused sourceHealthService/controlPlane tests passed with 7 tests; full adapter pytest passed with 38 tests; `pnpm validate:runtime-fixtures` passed with 10 tests; `cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml source_config` passed with source-config command/storage tests; Command Broker regression passed with 9 tests; focused desktop tests passed with 58 tests; root `pnpm test` passed with 65 desktop tests plus 15 runtime-contract tests; `pnpm --filter @clawperch/desktop typecheck`, `pnpm build`, full Cargo tests, Cargo Clippy, Playwright fixture journeys with 6 tests, sensitive-marker scan over 22 files, and `git diff --check` all passed.
- [x] Update V5 checklist, this todo file, and next-startup prompt with completed/unfinished scope and verification evidence.
- [x] Commit the source health inspection/history checkpoint with a Chinese commit message.
  - Evidence: `a610d2e feat: 添加来源健康历史检查`; status handoff commit follows this docs refresh.

Review: Source health inspection/history now uses the existing sanitized adapter run store instead of adding a new table. The UI displays OpenClaw/Codex/Local Scanner health history states, keeps fixture-mode history deterministic outside Tauri, and sanitizes forbidden markers/local paths before render. Provider-specific docs/error guidance, logs ingestion, local-guarded mutations, and dangerous command execution remain not completed.

## Phase 8 Provider-Specific Source Documentation/Error-State Guidance Checkpoint

Status: complete. Code checkpoint: `37e0924 docs: 添加真实来源 provider 指南`. Scope: document provider-specific real-source configuration and error-state guidance while keeping fixture mode deterministic, real providers disabled by default, local scanner allowlist-only, metadata/summaries-only, and Command Broker dangerous commands blocked.

- [x] Confirm startup git status, current branch, and latest handoff/status commit.
  - Evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `8792a20 docs: 记录 ClawPerch V5 Phase 8 来源健康状态`.
- [x] Review user-provided AGENTS.md instructions, lessons, todo, V5 checklist, next-startup prompt, Phase 8 specs/plans, ADRs 0001-0005, and current provider/source-health/Command Broker boundaries.
  - Evidence: repo-local `AGENTS.md` is not present; user-provided AGENTS instructions are authoritative. Reviewed Phase 8 source integration spec, V5 desktop shell/runtime spec, ADRs 0001-0005, source-health history tests, adapter provider tests, Command Broker regressions, and current README/release docs.
- [x] Write Red documentation check for provider-specific configuration and error-state guidance.
  - Evidence: added `scripts/verify_provider_source_guidance.py` and root `pnpm verify:source-guidance`.
- [x] Run the Red documentation check and record expected failure.
  - Red evidence: `python3 scripts/verify_provider_source_guidance.py` failed because `docs/operations/clawperch-v5-real-source-provider-guidance.md` was missing and README lacked a guidance link.
- [x] Add provider-specific source configuration/error-state guidance for OpenClaw, Codex, and Local Scanner.
  - Evidence: `docs/operations/clawperch-v5-real-source-provider-guidance.md` documents `openclaw-local-state`, `codex-session-index`, `local-scanner-readonly`, `rootPath`, `sessionRoots`, `allowlistedRoots`, scan budgets, `degraded`/`offline`/`unknown`, `PrivacyBlocked`, `SourceConfigInvalid`, and `SourceDegraded`.
- [x] Link the guidance from README and document the required regression commands.
  - Evidence: README links the provider guidance and the guidance records `pnpm verify:source-guidance`, adapter pytest, runtime fixture validation, source health UI tests, sensitive-marker scan, Command Broker regression, and `git diff --check`.
- [x] Run focused Green verification: provider guidance check, adapter pytest, runtime fixture validation, source health UI tests, sensitive-marker scan, Command Broker dangerous-block regression, and `git diff --check`.
  - Evidence: `pnpm verify:source-guidance` passed; `python3 -m pytest packages/runtime-adapter/py/tests -q` passed with 38 tests; `pnpm validate:runtime-fixtures` passed with 10 tests; `pnpm --filter @clawperch/desktop test -- --run sourceHealthService controlPlane SettingsPanel sourceConfigService commandService CommandPreviewDialog CommandDock` passed with 32 tests; `python3 scripts/verify_sensitive_markers.py` passed across 22 files; `cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml --test command_broker` passed with 9 tests; `git diff --check` passed.
- [x] Update V5 checklist, this todo file, and next-startup prompt with completed/unfinished scope and verification evidence.
- [x] Commit the provider documentation/error-state guidance checkpoint with a Chinese commit message.
  - Evidence: `37e0924 docs: 添加真实来源 provider 指南`.

Review: Provider-specific source documentation/error-state guidance is complete. The new guidance is documentation and verification only; it does not enable logs ingestion, local-guarded mutations, dangerous command execution, broad scanner access, or raw provider payload persistence. Next Phase 8 action is the release-gate/status consolidation pass for the read-only real-source integration line.

## Phase 8 Release Gate/Status Consolidation Checkpoint

Status: complete. Scope: consolidate the read-only real-source release gate without enabling logs ingestion, local-guarded mutations, dangerous command execution, broad scanner access, raw provider payload persistence, or non-deterministic fixture behavior.

- [x] Confirm startup git status, current branch, and latest handoff/status commit.
  - Evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `5a359d8 docs: 记录 Phase 8 provider 指南状态`.
- [x] Review user-provided AGENTS.md instructions, lessons, todo, V5 checklist, next-startup prompt, Phase 8 specs/plans, ADRs 0001-0005, and current release/source verification boundaries.
  - Evidence: repo-local `AGENTS.md` is not present; user-provided AGENTS instructions are authoritative. Reviewed Phase 8 release gate requirements, provider guidance gate, adapter privacy/determinism tests, source health history tests, sensitive-marker scan, Playwright fixture gate, and Command Broker dangerous-block regressions.
- [x] Run the Red release-gate check before implementation.
  - Red evidence: `python3 scripts/verify_phase8_real_source_release_gate.py` failed because the consolidated release-gate script did not exist.
- [x] Add the consolidated Phase 8 real-source release-gate script and root package command.
  - Evidence: `scripts/verify_phase8_real_source_release_gate.py` and root `pnpm verify:phase8-release-gate`.
- [x] Verify the gate covers provider guidance docs, fixture deterministic regression, provider privacy probes, source health history, sensitive-marker scan, Playwright fixture journeys, Command Broker dangerous-block regression, disabled-by-default real providers, allowlist-only scanner defaults, metadata/summaries-only scope, and no raw log/path/prompt leakage.
  - Evidence: the gate checks `DEFAULT_SOURCE_CONFIG`, fixture provider config, provider guidance tokens, raw leak patterns, and runs the required focused commands.
- [x] Run focused Green release-gate verification.
  - Evidence: `python3 scripts/verify_phase8_real_source_release_gate.py` and `pnpm verify:phase8-release-gate` passed; the gate ran `pnpm verify:source-guidance`, adapter pytest with 38 tests, runtime fixture validation with 10 tests, source-health Rust tests with 2 tests, focused desktop source/settings/command tests with 32 tests, Playwright fixture journeys with 6 tests, desktop production build, Command Broker regression with 9 tests, sensitive-marker scan over 22 files, raw-leak scan over 23 files, and `git diff --check`.
- [x] Update V5 checklist, this todo file, and next-startup prompt with completed/unfinished scope and verification evidence.
- [x] Commit the Phase 8 release gate/status consolidation checkpoint with a Chinese commit message.
  - Evidence: this checkpoint commit.

Review: Phase 8 read-only real-source integration now has a consolidated release gate. The gate proved provider guidance, privacy probes, deterministic fixtures, source health history, Playwright fixture journeys, source defaults, Command Broker dangerous-block behavior, sensitive-marker scanning, and raw log/path/prompt leak checks. Playwright DOM artifacts now redact Vite local development paths before writing `e2e/.artifacts/dom/*.html`. Logs ingestion beyond checked-in fixture summaries, local-guarded mutations, and dangerous command execution remain intentionally deferred and still require a new spec/ADR plus Red tests.

## Phase 9 Diagnostic Retention & Release Gate Checkpoint

Status: complete. Code/spec checkpoint: `ff51673 feat: 添加诊断保留发布门禁`. Scope: make diagnostic retention explicit, bounded, visible, and release-gated without enabling logs ingestion, local-guarded mutations, dangerous command execution, broad scanner access, or raw provider payload persistence.

- [x] Confirm startup git status, current branch, and latest release-gate checkpoint.
  - Evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `493a086 test: 巩固 Phase 8 真实来源发布门禁` at Phase 9 startup.
- [x] Write the Phase 9 ADR, design spec, and implementation plan before code edits.
  - Evidence: `docs/architecture/adr-0006-diagnostic-retention-release-gate.md`, `docs/superpowers/specs/2026-07-26-clawperch-v5-diagnostic-retention-release-gate-design.md`, and `docs/superpowers/plans/2026-07-26-clawperch-v5-phase9-diagnostic-retention-release-gate.md`.
- [x] Start with Red diagnostic retention tests and a Red gate check.
  - Red evidence: Rust diagnostic retention test failed because `get_diagnostic_retention_status_with_storage`, `enforce_adapter_run_retention`, and `adapter_run_ids` did not exist; frontend diagnostics tests failed because `diagnosticsService` and the `诊断保留` Settings block did not exist; `python3 scripts/verify_phase9_diagnostic_retention_gate.py` failed because the gate script did not exist.
- [x] Implement bounded diagnostic retention storage, command, service, and Settings UI.
  - Evidence: SQLite now reports snapshot/adapter-run summary counts, prunes adapter runs by configured retention count, exposes `get_diagnostic_retention_status`, and Settings renders sanitized diagnostic retention state only.
- [x] Add the focused Phase 9 diagnostic retention release gate.
  - Evidence: `scripts/verify_phase9_diagnostic_retention_gate.py` and root `pnpm verify:phase9-diagnostics-gate` verify ADR/spec/plan scope tokens, diagnostic retention tests, Settings diagnostics UI, Command Broker dangerous-block regression, sensitive-marker scan, and `git diff --check`.
- [x] Run Green Phase 9 and broader regression verification before the code/spec checkpoint.
  - Evidence: focused diagnostic Rust tests, runtime snapshot/source health Rust regressions, focused diagnostics/settings frontend tests, desktop typecheck, Phase 9 gate, full Cargo tests, Cargo Clippy, Rust fmt check, root `pnpm test`, root `pnpm typecheck`, root `pnpm build`, adapter pytest with 38 tests, runtime fixture validation, Phase 8 release gate, and `git diff --check` passed.
- [x] Commit the Phase 9 code/spec checkpoint with a Chinese commit message.
  - Evidence: `ff51673 feat: 添加诊断保留发布门禁`.
- [x] Update V5 checklist, this todo file, and next-startup prompt with completed/unfinished scope and verification evidence.
  - Evidence: this status docs refresh records the Phase 9 handoff; fresh handoff verification passed with `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, and `git diff --check`. Run `git log -1 --oneline` after commit to confirm the newest status checkpoint.

Review: Phase 9 hardens diagnostics by making retention state visible and bounded while keeping raw payload retention blocked. It does not enable logs ingestion, raw adapter output retention, local file content persistence, broad scanner access, guarded/dangerous commands, or new real-source provider kinds. The next post-MVP capability must start with a new spec/ADR, implementation plan, and Red tests before changing any source-ingestion, mutation, scanner, command, or payload-persistence boundary.

## Phase 10 CI Release Gate Hardening Checkpoint

Status: complete. Scope: add CI wiring for existing Phase 8/9 safety and release gates without enabling logs ingestion, local-guarded mutations, dangerous command execution, broad scanner access, age-based diagnostic retention, or raw provider payload persistence.

- [x] Confirm startup git status, current branch, and latest Phase 9 handoff/status commit.
  - Evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git log -5 --oneline` showed latest `6a1089c docs: 记录 ClawPerch V5 Phase 9 诊断保留状态`.
- [x] Run fresh Phase 9 and Phase 8 release-gate baselines before Phase 10 edits.
  - Evidence: `pnpm verify:phase9-diagnostics-gate` passed with diagnostic Rust/frontend tests, Command Broker regression, sensitive-marker scan, and `git diff --check`; `pnpm verify:phase8-release-gate` passed with provider guidance, adapter pytest, runtime fixture validation, source health history, focused desktop tests, Playwright fixture journeys, desktop build, Command Broker regression, sensitive-marker scan, raw-leak scan, and `git diff --check`.
- [x] Write Phase 10 ADR, design spec, and implementation plan before code edits.
  - Evidence: `docs/architecture/adr-0007-ci-release-gate-hardening.md`, `docs/superpowers/specs/2026-07-26-clawperch-v5-ci-release-gate-hardening-design.md`, and `docs/superpowers/plans/2026-07-26-clawperch-v5-phase10-ci-release-gate-hardening.md`.
- [x] Add Phase 10 verification script and root package command.
  - Evidence: `scripts/verify_phase10_ci_release_gate.py` and root `pnpm verify:phase10-ci-gate`.
- [x] Run the Red Phase 10 gate and confirm it fails because `.github/workflows/release-gates.yml` does not exist.
  - Red evidence: `python3 scripts/verify_phase10_ci_release_gate.py` failed with `Missing required Phase 10 file: .github/workflows/release-gates.yml`.
- [x] Add the GitHub Actions release-gates workflow with a fast Phase 9 PR/push gate and a heavier Phase 8 main/manual gate.
  - Evidence: `.github/workflows/release-gates.yml` runs `pnpm verify:phase9-diagnostics-gate` on pull requests/pushes/manual dispatch and runs `pnpm verify:phase8-release-gate` on `main`/manual paths after Playwright Chromium install.
- [x] Run Green Phase 10 verification plus Phase 9 and Phase 8 release gates.
  - Evidence: `pnpm verify:phase10-ci-gate` passed; `pnpm verify:phase9-diagnostics-gate` passed with 2 diagnostic Rust tests, 18 frontend diagnostics/settings tests, 9 Command Broker tests, sensitive-marker scan over 22 files, and `git diff --check`; `pnpm verify:phase8-release-gate` passed with provider guidance, adapter pytest with 38 tests, runtime fixture validation with 10 tests, source-health Rust tests with 2 tests, focused desktop source/settings/command tests with 33 tests, Playwright fixture journeys with 6 tests, desktop build, Command Broker regression with 9 tests, sensitive-marker scan over 22 files, raw-leak scan over 23 files, and `git diff --check`.
- [x] Update V5 checklist, this todo file, and next-startup prompt with completed/unfinished scope and verification evidence.
  - Evidence: status docs now record Phase 10 CI release-gate hardening, completed scope, blocked scopes, and next startup instructions.
- [x] Commit the Phase 10 CI release gate hardening checkpoint with a Chinese commit message.
  - Evidence: this checkpoint commit; run `git log -1 --oneline` after commit to confirm the newest SHA.

Review: Phase 10 adds CI release-gate hardening only. Pull requests and branch pushes now run the focused Phase 9 diagnostics/sensitive-marker/dangerous-block gate, while `main` and manual workflow runs also run the heavier Phase 8 read-only real-source release gate. The workflow does not run packaged release smoke on every PR and does not enable logs ingestion, local-guarded mutations, dangerous command execution, broad scanner access, age-based diagnostic retention, or raw provider payload persistence.

## Phase 11 Age-Based Diagnostic Retention Checkpoint

Status: complete. Scope: add a count-and-age retention policy for sanitized Runtime Snapshots and adapter-run summaries without enabling logs ingestion, local-guarded mutations, dangerous command execution, broad scanner access, or raw provider payload persistence.

- [x] Confirm Phase 11 direction after Phase 10 completion.
  - Evidence: user confirmed the recommended next phase as age-based diagnostic retention.
- [x] Review current Phase 9 diagnostic-retention implementation before writing Phase 11 docs.
  - Evidence: reviewed Rust diagnostic retention tests, `DiagnosticRetentionStatus`, settings validation, adapter-run retention, diagnostics service, SettingsPanel, and Phase 9 gate script.
- [x] Write ADR 0008 for age-based diagnostic retention.
  - Evidence: `docs/architecture/adr-0008-age-based-diagnostic-retention.md`.
- [x] Write Phase 11 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-26-clawperch-v5-age-based-diagnostic-retention-design.md`.
- [x] Write Phase 11 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-26-clawperch-v5-phase11-age-based-diagnostic-retention.md`.
- [x] Run Phase 11 planning self-review and commit the planning checkpoint.
  - Evidence: placeholder scan over ADR 0008, Phase 11 spec, and Phase 11 plan passed; `git diff --check` passed before planning checkpoint commit.
- [x] Start Phase 11 implementation with Red tests from the plan.
  - Red evidence: Rust `cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml --test diagnostic_retention` failed before implementation for missing `diagnostic_retention_max_age_days`, oldest retained timestamp fields, and `enforce_diagnostic_age_retention`; frontend `pnpm --filter @clawperch/desktop test -- --run diagnosticsService SettingsPanel settingsService` failed with 5 expected age-retention/UI failures; `python3 scripts/verify_phase11_age_retention_gate.py` failed because the script did not exist.
- [x] Implement Rust settings, storage, command, and diagnostic status age retention.
  - Evidence: added `diagnosticRetentionMaxAgeDays` / `diagnostic_retention_max_age_days`, 1-365 validation, SQLite age pruning for `runtime_snapshots.created_at` and `adapter_runs.started_at`, oldest retained timestamp status fields, and retention enforcement after refresh/settings save.
- [x] Implement frontend settings, diagnostics service, and Settings UI support.
  - Evidence: focused frontend tests passed with 22 tests after adding typed parsing, client-side validation, browser fallback persistence, `诊断最大保留天数`, `时间保留 30 天`, and oldest retained timestamp copy.
- [x] Add focused Phase 11 verification gate.
  - Evidence: `scripts/verify_phase11_age_retention_gate.py`, root `pnpm verify:phase11-age-retention-gate`, and README Phase 11 gate documentation were added.
- [x] Run final Phase 11 verification and commit the implementation checkpoint.
  - Evidence: implementation checkpoint `533dcf9 feat: 添加 Phase 11 诊断年龄保留策略`; verification passed with `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, full Cargo tests, Cargo Clippy, root `pnpm test`, root `pnpm typecheck`, root `pnpm build`, and `git diff --check`.

Review: Phase 11 remains intentionally narrower than logs ingestion or local-guarded mutation. It adds `diagnosticRetentionMaxAgeDays`, keeps count retention active, prunes only sanitized diagnostic rows by age, renders age policy in Settings, and preserves `rawPayloadRetention = blocked`.

## Phase 12 Safety Gate Evidence Manifest Checkpoint

Status: complete. Code checkpoint: `1a7f71d feat: 添加 Phase 12 安全门禁证据清单`. Scope: add a sanitized safety-gate evidence manifest without enabling logs ingestion, local-guarded mutations, dangerous command execution, broad scanner access, new retention behavior, or raw provider payload persistence.

- [x] Confirm startup git status, current branch, and latest status commit.
  - Evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git branch --show-current` returned `codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `e4bdd32 docs: 记录 Phase 11 诊断年龄保留状态`.
- [x] Review project lessons, todo, V5 checklist, next-startup prompt, Phase 8/9/10/11 gates, and current release-hardening boundaries.
  - Evidence: reviewed `tasks/lessons.md`, this file, `tasks/clawperch-v5-development-checklist.md`, `tasks/next-startup-prompt.md`, README gate sections, ADR 0007, Phase 10 spec, and Phase 10/11 verification scripts.
- [x] Choose the next low-risk post-MVP planning slice.
  - Evidence: selected Phase 12 Safety Gate Evidence Manifest so the next work only normalizes sanitized gate evidence and does not change runtime permissions or data retention behavior.
- [x] Write ADR 0009 for safety-gate evidence manifests.
  - Evidence: `docs/architecture/adr-0009-safety-gate-evidence-manifest.md`.
- [x] Write Phase 12 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-26-clawperch-v5-safety-gate-evidence-manifest-design.md`.
- [x] Write Phase 12 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-26-clawperch-v5-phase12-safety-gate-evidence-manifest.md`.
- [x] Commit the Phase 12 planning checkpoint.
  - Evidence: `10f8f48 docs: 规划 Phase 12 安全门禁证据清单`.
- [x] Check in with the user before starting Phase 12 Red tests.
  - Evidence: the prior handoff refresh documented completed vs. unfinished scope and returned a copyable next-startup prompt before this implementation checkpoint.
- [x] Confirm Phase 12 implementation startup state after the explicit continuation request.
  - Evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git branch --show-current` returned `codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `638725c docs: 刷新 Phase 12 续跑状态`.
- [x] Re-review Phase 12 ADR/spec/plan and adjacent Phase 8/9/10/11 safety boundaries before code edits.
  - Evidence: reviewed ADR 0001-0009, Phase 12 safety manifest spec/plan, README gate sections, existing Phase 8/9/10/11 verifier scripts, `.gitignore` artifact rules, and Phase 12 status trackers.
- [x] Start Phase 12 Red tests from the implementation plan.
  - Red evidence: `python3 scripts/verify_phase12_safety_manifest_gate.py` failed with `Missing required Phase 12 file: scripts/generate_phase12_safety_gate_manifest.py`; `python3 -m pytest scripts/tests/test_phase12_safety_gate_manifest.py -q` failed 2 tests because the generator file did not exist.
- [x] Implement sanitized manifest generator and focused Phase 12 verification gate.
  - Evidence: added `scripts/generate_phase12_safety_gate_manifest.py`, `scripts/verify_phase12_safety_manifest_gate.py`, `scripts/tests/test_phase12_safety_gate_manifest.py`, root `pnpm verify:phase12-safety-manifest-gate`, and README Phase 12 documentation.
- [x] Run final Phase 12 verification.
  - Evidence: `pnpm verify:phase12-safety-manifest-gate`, focused Phase 12 pytest, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, and `git diff --check` passed.
- [x] Commit the Phase 12 implementation checkpoint.
  - Evidence: `1a7f71d feat: 添加 Phase 12 安全门禁证据清单`.
- [x] Update final handoff docs.
  - Evidence: this status refresh records the Phase 12 implementation checkpoint, completed/unfinished scope, verification evidence, and next-startup prompt.

Review: Phase 12 remains a release-hardening/reporting slice. It creates a sanitized JSON/Markdown evidence manifest under ignored local artifacts, records Phase 8/9/10/11 gate status and duration metadata, rejects unknown gate IDs, and keeps raw command output, provider payloads, logs, prompts, full commands, scanner file contents, adapter stdout/stderr, and absolute local paths out of persisted artifacts.

## Phase 13 CI Safety Gate Refresh Planning Checkpoint

Status: implementation complete. Scope: refresh CI release-gates wiring so pull requests and branch pushes run the latest Phase 9/11/12 safety chain while `main` and manual runs keep the Phase 8 read-only real-source gate.

- [x] Confirm startup git status, current branch, and latest status commit.
  - Evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git branch --show-current` returned `codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `04c1243 docs: 记录 Phase 12 安全门禁证据清单状态`.
- [x] Review project lessons, todo, V5 checklist, next-startup prompt, Phase 8/9/10/11/12 specs and plans, ADR 0001-0009, current workflow, and gate scripts.
  - Evidence: repo-local `AGENTS.md` is not present, so the user-provided AGENTS instructions are authoritative. Reviewed `tasks/lessons.md`, this file, `tasks/clawperch-v5-development-checklist.md`, `tasks/next-startup-prompt.md`, ADR 0001-0009, Phase 8/9/10/11/12 specs/plans, `.github/workflows/release-gates.yml`, `scripts/verify_phase10_ci_release_gate.py`, `scripts/verify_phase11_age_retention_gate.py`, and `scripts/verify_phase12_safety_manifest_gate.py`.
- [x] Choose the next low-risk post-MVP planning slice.
  - Evidence: selected Phase 13 CI Safety Gate Refresh because current CI still runs Phase 9 fast and Phase 8 heavy gates but does not yet run Phase 11 age-retention or Phase 12 safety-manifest gates.
- [x] Write ADR 0010 for the latest CI safety-gate chain.
  - Evidence: `docs/architecture/adr-0010-ci-safety-gate-refresh.md`.
- [x] Write Phase 13 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-26-clawperch-v5-ci-safety-gate-refresh-design.md`.
- [x] Write Phase 13 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-26-clawperch-v5-phase13-ci-safety-gate-refresh.md`.
- [x] Commit the Phase 13 planning checkpoint.
  - Evidence: `b71530b docs: 规划 Phase 13 CI 安全门禁刷新`.
- [x] Check in before starting Phase 13 Red tests.
  - Evidence: the planning handoff stopped after the ADR/spec/plan checkpoint; Phase 13 Red tests and workflow implementation were intentionally deferred until the next explicit continuation.
- [x] Reinforce the automatic handoff/status-update habit after the user's explicit reminder.
  - Evidence: `tasks/lessons.md` records that future stage checkpoints must refresh status docs, commit the handoff in Chinese, and return a directly copyable next-startup prompt even when docs already look current.
- [x] Refresh the next-startup prompt after the Phase 13 planning checkpoint.
  - Evidence: `tasks/next-startup-prompt.md` points the next session to Phase 13 Red verifier work before any CI workflow changes.
- [x] Start Phase 13 implementation with the Red gate from the plan.
  - Red evidence: after adding `scripts/verify_phase13_ci_safety_gate_refresh.py` and root `verify:phase13-ci-safety-refresh-gate`, `python3 scripts/verify_phase13_ci_safety_gate_refresh.py` failed because `.github/workflows/release-gates.yml` was missing `pnpm verify:phase11-age-retention-gate` and `pnpm verify:phase12-safety-manifest-gate`.
- [x] Implement Phase 13 CI workflow refresh.
  - Evidence: `.github/workflows/release-gates.yml` now runs Phase 9, Phase 11, then Phase 12 in the fast safety job; the Phase 8 read-only real-source gate remains scoped to `main`/manual and still installs Playwright before running.
- [x] Add the focused Phase 13 verifier and README documentation.
  - Evidence: added `scripts/verify_phase13_ci_safety_gate_refresh.py`, root `pnpm verify:phase13-ci-safety-refresh-gate`, and README Phase 13 gate documentation.
- [x] Run final Phase 13 verification and commit the implementation checkpoint.
  - Evidence: `pnpm verify:phase13-ci-safety-refresh-gate`, `pnpm verify:phase12-safety-manifest-gate`, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, and `git diff --check` passed. Code checkpoint: `c1ba964 ci: 刷新 Phase 13 安全门禁链路`.

Review: Phase 13 is intentionally CI-only release hardening. It adds no artifact upload and does not enable logs ingestion, `local-guarded` mutations, dangerous command execution, broad scanner access, new retention behavior, raw provider payload persistence, raw output retention, or any new runtime capability. The next post-MVP capability must start with a new ADR/spec/implementation plan and Red tests before changing source ingestion, mutation, scanner, command, retention, or payload-persistence boundaries.

## Phase 14 Safety Gate Chain Evidence Alignment Checkpoint

Status: complete. Planning/Red checkpoint: `bc41f24 docs: 规划 Phase 14 安全门禁证据链对齐`. Implementation checkpoint: `a55581c test: 对齐 Phase 14 安全门禁证据链`. Scope: align sanitized local safety-gate evidence with the latest Phase 13 CI safety chain without changing runtime/source/retention behavior.

- [x] Confirm startup git status, current branch, and latest status commit.
  - Evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `9fbbe67 docs: 记录 Phase 13 CI 安全门禁实现状态`.
- [x] Review project lessons, todo, V5 checklist, next-startup prompt, Phase 8/9/10/11/12/13 specs and plans, ADR 0001-0010, current workflow, and gate scripts.
  - Evidence: repo-local `AGENTS.md` is not present, so the user-provided AGENTS instructions are authoritative. Reviewed `tasks/lessons.md`, this file, `tasks/clawperch-v5-development-checklist.md`, `tasks/next-startup-prompt.md`, ADR 0001-0010, Phase 8/9/10/11/12/13 specs/plans, `.github/workflows/release-gates.yml`, Phase 12 manifest generator/verifier, Phase 13 CI verifier, and README gate docs.
- [x] Choose the next low-risk post-MVP slice.
  - Evidence: selected Phase 14 Safety Gate Chain Evidence Alignment because the Phase 12 local manifest still records Phase 8/9/10/11 evidence while Phase 13 added the latest CI safety chain.
- [x] Write ADR 0011.
  - Evidence: `docs/architecture/adr-0011-safety-gate-chain-evidence-alignment.md`.
- [x] Write Phase 14 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-26-clawperch-v5-safety-gate-chain-evidence-alignment-design.md`.
- [x] Write Phase 14 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-26-clawperch-v5-phase14-safety-gate-chain-evidence-alignment.md`.
- [x] Add Phase 14 Red tests before implementation.
  - Evidence: `scripts/tests/test_phase14_safety_gate_chain_consistency.py` asserts the default safety manifest starts with `phase13-ci-safety-refresh` and names it in Markdown.
- [x] Run the Phase 14 Red tests and confirm expected failure.
  - Red evidence: `python3 -m pytest scripts/tests/test_phase14_safety_gate_chain_consistency.py -q` failed with 2 failures because the current default manifest starts with `phase11-age-retention` and the Markdown report does not mention `phase13-ci-safety-refresh`.
- [x] Run planning-doc checks before checkpoint commit.
  - Evidence: placeholder scan over ADR 0011, Phase 14 spec, and Phase 14 plan passed; `git diff --check` passed.
- [x] Commit the Phase 14 planning and Red-test checkpoint.
  - Evidence: `bc41f24 docs: 规划 Phase 14 安全门禁证据链对齐`.
- [x] Implement Phase 14 manifest generator alignment.
  - Evidence: `scripts/generate_phase12_safety_gate_manifest.py` now defaults to `phase13,phase12,phase11,phase10,phase9,phase8`; `python3 -m pytest scripts/tests/test_phase14_safety_gate_chain_consistency.py -q` passed with 2 tests after the Red failure.
- [x] Add the focused Phase 14 verifier and root package script.
  - Evidence: added `scripts/verify_phase14_safety_gate_chain.py` and root `pnpm verify:phase14-safety-chain-gate`; the verifier checks package wiring, ADR/spec/plan/README gate labels, manifest order, blocked scopes, redaction flags, CI ordering, absence of artifact upload/release smoke/dangerous markers, and `git diff --check`.
- [x] Update Phase 12 verifier expectations and README documentation.
  - Evidence: `scripts/verify_phase12_safety_manifest_gate.py` now expects Phase 13 then Phase 12/11/10/9/8 in the dry-run manifest; README documents the Phase 14 gate.
- [x] Run final Phase 14/13/12/11/10/9/8 gates and commit the implementation checkpoint.
  - Evidence: `pnpm verify:phase14-safety-chain-gate`, `pnpm verify:phase13-ci-safety-refresh-gate`, `pnpm verify:phase12-safety-manifest-gate`, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, `python3 -m pytest scripts/tests/test_phase14_safety_gate_chain_consistency.py -q`, `python3 -m pytest scripts/tests/test_phase12_safety_gate_manifest.py -q`, Python compile checks, and `git diff --check` passed before implementation commit `a55581c`.

Review: Phase 14 is intentionally evidence/reporting hardening only. It adds no logs ingestion, `local-guarded` mutations, dangerous command execution, broad scanner access, new retention behavior, raw provider payload persistence, raw output retention, CI artifact upload, or runtime capability. The next post-MVP capability must start with a new ADR/spec/implementation plan and Red tests before changing source ingestion, mutation, scanner, command, retention, or payload-persistence boundaries.

## Phase 15 Safety Handoff Freshness Gate Checkpoint

Status: complete. Planning/Red checkpoint: `de77e00 docs: 规划 Phase 15 安全交接新鲜度门禁`. Implementation checkpoint: `e9f9895 test: 添加 Phase 15 安全交接新鲜度门禁`. Scope: add a documentation/startup-handoff freshness gate without changing runtime/source/command/scanner/retention behavior.

- [x] Confirm startup git status, current branch, and latest status commit.
  - Evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git branch --show-current` returned `codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `b9a76fb docs: 记录 Phase 14 安全门禁证据链状态`.
- [x] Review project lessons, todo, V5 checklist, next-startup prompt, Phase 8/9/10/11/12/13/14 specs and plans, ADR 0001-0011, current workflow, and gate scripts.
  - Evidence: repo-local `AGENTS.md` is not present, so the user-provided AGENTS instructions are authoritative. Reviewed `tasks/lessons.md`, this file, `tasks/clawperch-v5-development-checklist.md`, `tasks/next-startup-prompt.md`, ADR 0001-0011, requested Phase 8-14 specs/plans, Phase 12 manifest generator/verifier, Phase 13/14 verifiers, README gate docs, and startup git state.
- [x] Choose the next low-risk post-MVP slice.
  - Evidence: selected Phase 15 Safety Handoff Freshness Gate because it only checks README/status/checklist/next-startup prompt freshness and does not expand runtime/source/command/retention capability from Phase 14.
- [x] Write ADR 0012.
  - Evidence: `docs/architecture/adr-0012-safety-handoff-freshness-gate.md`.
- [x] Write Phase 15 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-26-clawperch-v5-safety-handoff-freshness-gate-design.md`.
- [x] Write Phase 15 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-26-clawperch-v5-phase15-safety-handoff-freshness-gate.md`.
- [x] Add Phase 15 Red test before implementation.
  - Evidence: `scripts/tests/test_phase15_safety_handoff_freshness.py` runs the future Phase 15 verifier.
- [x] Run the Phase 15 Red test and confirm expected failure.
  - Red evidence: `python3 -m pytest scripts/tests/test_phase15_safety_handoff_freshness.py -q` failed because `scripts/verify_phase15_safety_handoff_freshness.py` does not exist.
- [x] Implement Phase 15 verifier, package script, README documentation, and handoff doc checks.
  - Evidence: added `scripts/verify_phase15_safety_handoff_freshness.py`, root `pnpm verify:phase15-safety-handoff-gate`, README Phase 15 docs, and handoff freshness checks for startup commands, Phase 14 checkpoint tokens, upstream gates, and blocked scopes.
- [x] Run final Phase 15/14/13/12/11/10/9/8 gates.
  - Evidence: `python3 -m pytest scripts/tests/test_phase15_safety_handoff_freshness.py -q`, `pnpm verify:phase15-safety-handoff-gate`, `pnpm verify:phase14-safety-chain-gate`, `pnpm verify:phase13-ci-safety-refresh-gate`, `pnpm verify:phase12-safety-manifest-gate`, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, Phase 15 Python compile, and `git diff --check` passed.
- [x] Commit Phase 15 implementation checkpoint.
  - Evidence: `e9f9895 test: 添加 Phase 15 安全交接新鲜度门禁`.
- [x] Commit final Phase 15 status handoff.
  - Evidence: `bb5191c docs: 记录 Phase 15 安全交接新鲜度状态`.

Review: Phase 15 is intentionally handoff/documentation hardening only. It requires future startups to confirm `git status --short --branch`, `git branch --show-current`, and `git log -1 --oneline`; it must keep fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, and must not enable logs ingestion, `local-guarded` mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, or any runtime capability.

## Phase 16 Safety Gate Index Consistency Checkpoint

Status: complete. Planning/Red checkpoint: `4b35e1f docs: 规划 Phase 16 安全门禁索引一致性`. Implementation checkpoint: `32e40ae test: 添加 Phase 16 安全门禁索引一致性`. Scope: add a checked-in safety-gate index and drift verifier without changing runtime/source/command/scanner/retention behavior.

- [x] Confirm startup git status, current branch, and latest status commit.
  - Evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git branch --show-current` returned `codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `bb5191c docs: 记录 Phase 15 安全交接新鲜度状态`.
- [x] Review project lessons, todo, V5 checklist, next-startup prompt, Phase 8/9/10/11/12/13/14/15 specs and plans, ADR 0001-0012, current workflow, and gate scripts.
  - Evidence: repo-local `AGENTS.md` is not present, so the user-provided AGENTS instructions are authoritative. Reviewed `tasks/lessons.md`, this file, `tasks/clawperch-v5-development-checklist.md`, `tasks/next-startup-prompt.md`, ADR 0001-0012, requested Phase 8-15 specs/plans, Phase 12 manifest generator/verifier, Phase 13/14/15 verifiers, README gate docs, and startup git state.
- [x] Choose the next low-risk post-MVP slice.
  - Evidence: selected Phase 16 Safety Gate Index Consistency because it only checks package/docs/task gate-index drift and does not expand runtime/source/command/retention capability from Phase 15.
- [x] Write ADR 0013.
  - Evidence: `docs/architecture/adr-0013-safety-gate-index-consistency.md`.
- [x] Write Phase 16 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-26-clawperch-v5-safety-gate-index-consistency-design.md`.
- [x] Write Phase 16 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-26-clawperch-v5-phase16-safety-gate-index-consistency.md`.
- [x] Add Phase 16 Red test before implementation.
  - Evidence: `scripts/tests/test_phase16_safety_gate_index.py` runs the future Phase 16 verifier.
- [x] Run the Phase 16 Red test and confirm expected failure.
  - Red evidence: `python3 -m pytest scripts/tests/test_phase16_safety_gate_index.py -q` failed because `scripts/verify_phase16_safety_gate_index.py` does not exist.
- [x] Commit Phase 16 planning/Red checkpoint.
  - Evidence: `4b35e1f docs: 规划 Phase 16 安全门禁索引一致性`.
- [x] Implement Phase 16 safety-gate index, verifier, package script, README section, and handoff doc checks.
  - Evidence: added `docs/release/clawperch-v5-safety-gate-index.json`, `scripts/verify_phase16_safety_gate_index.py`, root `pnpm verify:phase16-safety-index-gate`, README Phase 16 docs, and checks for package/doc/task drift, Phase 12 generator defaults, Phase 15 circularity, blocked scopes, redaction flags, upstream Phase 15 gate, and `git diff --check`.
- [x] Run final Phase 16/15/14/13/12/11/10/9/8 gates.
  - Evidence: `python3 -m pytest scripts/tests/test_phase16_safety_gate_index.py -q`, `pnpm verify:phase16-safety-index-gate`, `pnpm verify:phase15-safety-handoff-gate`, `pnpm verify:phase14-safety-chain-gate`, `pnpm verify:phase13-ci-safety-refresh-gate`, `pnpm verify:phase12-safety-manifest-gate`, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, Phase 16 Python compile, and `git diff --check` passed.
- [x] Request code review and resolve Critical/Important findings.
  - Evidence: attempted native code-review subagent handoff, but the tool rejected the payload with a `message`/`items` exclusivity validation error; local review then checked Phase 16 scope, circularity, forbidden markers, index order, blocked scopes, and verifier coverage. No Critical or Important findings remained after `pnpm verify:phase16-safety-index-gate` and the full upstream gate chain passed.
- [x] Commit Phase 16 implementation checkpoint.
  - Evidence: `32e40ae test: 添加 Phase 16 安全门禁索引一致性`.
- [x] Commit final Phase 16 status handoff.
  - Evidence: this status docs refresh records the Phase 16 handoff; fresh handoff verification passed with `python3 -m pytest scripts/tests/test_phase16_safety_gate_index.py -q`, `pnpm verify:phase16-safety-index-gate`, `pnpm verify:phase13-ci-safety-refresh-gate`, `pnpm verify:phase12-safety-manifest-gate`, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, and `git diff --check`. Run `git log -1 --oneline` after commit to confirm the newest status checkpoint.

Review: Phase 16 is intentionally metadata/release-hardening only. It must keep fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, and must not enable logs ingestion, `local-guarded` mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, or any runtime capability.

## Phase 17 Settings Release Readiness Panel Checkpoint

Status: complete. Planning/Red checkpoint: `f214391 docs: 规划 Phase 17 发布就绪面板`. Implementation checkpoint: `368fa65 feat: 添加 Phase 17 发布就绪面板`. Scope: add a read-only Settings release-readiness panel from static checked-in metadata aligned to the Phase 16 safety-gate index, without changing runtime/source/command/scanner/retention behavior.

- [x] Confirm startup git status, current branch, and latest status commit.
  - Evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git branch --show-current` returned `codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `a088b49 docs: 记录 Phase 16 安全门禁索引状态`.
- [x] Review project lessons, todo, V5 checklist, next-startup prompt, Phase 8/9/10/11/12/13/14/15/16 specs and plans, ADR 0001-0013, current workflow, safety-gate index, and Settings UI.
  - Evidence: repo-local `AGENTS.md` is not present, so the user-provided AGENTS instructions are authoritative. Reviewed `tasks/lessons.md`, this file, `tasks/clawperch-v5-development-checklist.md`, `tasks/next-startup-prompt.md`, ADR 0001-0013, requested Phase 8-16 specs/plans, `.github/workflows/release-gates.yml`, `docs/release/clawperch-v5-safety-gate-index.json`, Phase 15/16 verifiers, README gate docs, and `SettingsPanel`.
- [x] Choose the next low-risk post-MVP slice.
  - Evidence: selected Phase 17 Settings Release Readiness Panel because it is read-only static UI metadata and does not expand runtime/source/command/scanner/retention capability from Phase 16.
- [x] Write ADR 0014.
  - Evidence: `docs/architecture/adr-0014-settings-release-readiness-panel.md`.
- [x] Write Phase 17 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-26-clawperch-v5-settings-release-readiness-panel-design.md`.
- [x] Write Phase 17 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-26-clawperch-v5-phase17-settings-release-readiness-panel.md`.
- [x] Add Phase 17 Red tests before implementation.
  - Evidence: `SettingsPanel.test.tsx` expects the future `发布就绪` section; `scripts/tests/test_phase17_release_readiness_panel.py` runs the future Phase 17 verifier.
- [x] Run the Phase 17 Red tests and confirm expected failure.
  - Red evidence: `pnpm --filter @clawperch/desktop test -- --run SettingsPanel` failed because the `发布就绪` section does not exist; `python3 -m pytest scripts/tests/test_phase17_release_readiness_panel.py -q` failed because `scripts/verify_phase17_release_readiness_panel.py` does not exist.
- [x] Run planning-doc checks before checkpoint commit.
  - Evidence: placeholder scan over ADR 0014, Phase 17 spec, Phase 17 plan, and Phase 17 pytest passed after correcting the plan's self-check snippet; `git diff --check` passed.
- [x] Commit Phase 17 planning/Red checkpoint.
  - Evidence: `f214391 docs: 规划 Phase 17 发布就绪面板`.
- [x] Implement static release-readiness metadata, Settings UI, verifier, package script, README docs, and handoff docs.
  - Evidence: added `releaseReadiness.ts`, rendered `发布就绪` in Settings, added `scripts/verify_phase17_release_readiness_panel.py`, root `pnpm verify:phase17-release-readiness-gate`, README Phase 17 docs, and status handoff updates.
- [x] Run final Phase 17/16/15/14/13/12/11/10/9/8 gates.
  - Evidence: `pnpm --filter @clawperch/desktop test -- --run SettingsPanel`, `python3 -m pytest scripts/tests/test_phase17_release_readiness_panel.py -q`, `pnpm verify:phase17-release-readiness-gate`, `pnpm verify:phase16-safety-index-gate`, `pnpm verify:phase15-safety-handoff-gate`, `pnpm verify:phase14-safety-chain-gate`, `pnpm verify:phase13-ci-safety-refresh-gate`, `pnpm verify:phase12-safety-manifest-gate`, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, `pnpm --filter @clawperch/desktop typecheck`, Phase 17 Python compile, and `git diff --check` passed.
- [x] Commit Phase 17 implementation checkpoint.
  - Evidence: `368fa65 feat: 添加 Phase 17 发布就绪面板`.
- [x] Commit final Phase 17 status handoff.
  - Evidence: `c923874 docs: 记录 Phase 17 发布就绪面板状态`; fresh handoff verification passed with `pnpm verify:phase17-release-readiness-gate` and `git diff --check`. Run `git log -1 --oneline` at startup to confirm the newest status checkpoint.

Review: Phase 17 must remain read-only Settings UI only. It must keep fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, and must not enable logs ingestion, `local-guarded` mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, or any runtime capability.

## 2026-07-27 Status Handoff Refresh

Status: complete. Scope: documentation/status refresh only after the completed Phase 17 checkpoint; no app, runtime, source, command, scanner, retention, CI artifact, or provider behavior changes.

- [x] Confirm current branch, clean starting point, and latest status checkpoint.
  - Evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git branch --show-current` returned `codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `c923874 docs: 记录 Phase 17 发布就绪面板状态`.
- [x] Refresh development status docs with completed vs. unfinished scope.
  - Evidence: updated this file, `tasks/clawperch-v5-development-checklist.md`, and `tasks/next-startup-prompt.md` to show Phase 17 is complete and the next action is a new low-risk post-MVP slice only after ADR/spec/plan and Red tests.
- [x] Reinforce the stage-exit handoff habit.
  - Evidence: `tasks/lessons.md` now states the ClawPerch stage-exit handoff is a mandatory exit gate, including status docs, completed/unfinished scope, verification evidence, next-startup prompt, and Chinese status commit.
- [x] Run handoff verification before committing this refresh.
  - Evidence: `pnpm verify:phase17-release-readiness-gate` and `git diff --check` passed on 2026-07-27 before the docs/status commit.

Review: This refresh documents current progress for the next Codex startup. Completed work is Phase 0 through Phase 17. Not completed remains intentionally unchanged: logs ingestion beyond checked-in fixture summaries, local-guarded mutations, dangerous command execution, broad scanner access, new retention behavior beyond Phase 11, raw command output retention, CI artifact upload, and raw provider payload persistence.

## Phase 18 Release Readiness Metadata Sync Checkpoint

Status: complete. Planning/Red checkpoint: `7653b87 docs: 规划 Phase 18 发布就绪元数据同步`. Implementation checkpoint: `222c145 feat: 同步 Phase 18 发布就绪元数据`. Scope: generate Settings release-readiness static metadata from the checked-in Phase 16 safety-gate index without changing runtime/source/command/scanner/retention behavior.

- [x] Confirm startup git status, current branch, and latest status commit.
  - Evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git branch --show-current` returned `codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `42b6c7f docs: 刷新 Phase 17 续跑状态与习惯`.
- [x] Review project lessons, todo, V5 checklist, next-startup prompt, Phase 8-17 specs/plans, ADR 0001-0014, safety-gate index, Phase 17 Settings UI, and release-readiness verifier.
  - Evidence: repo-local `AGENTS.md` is not present, so the user-provided AGENTS instructions are authoritative. Reviewed the required task docs, ADR 0001-0014, requested Phase 8-17 specs/plans, `docs/release/clawperch-v5-safety-gate-index.json`, `releaseReadiness.ts`, `SettingsPanel`, Phase 16/17 verifiers, and README gate docs.
- [x] Choose the next low-risk post-MVP slice.
  - Evidence: selected Phase 18 Release Readiness Metadata Sync because it reduces static metadata drift between the Phase 16 safety-gate index and Phase 17 Settings panel without adding runtime/source/command/scanner/retention capability.
- [x] Write ADR 0015.
  - Evidence: `docs/architecture/adr-0015-release-readiness-metadata-sync.md`.
- [x] Write Phase 18 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-27-clawperch-v5-release-readiness-metadata-sync-design.md`.
- [x] Write Phase 18 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-27-clawperch-v5-phase18-release-readiness-metadata-sync.md`.
- [x] Add Phase 18 Red tests before implementation.
  - Evidence: `releaseReadiness.test.ts` expects generated provenance fields; `SettingsPanel.test.tsx` expects the generated static sync marker; `scripts/tests/test_phase18_release_readiness_metadata_sync.py` runs the future Phase 18 verifier.
- [x] Run the Phase 18 Red tests and confirm expected failure.
  - Red evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` failed because `releaseReadiness.sourceSchemaVersion` was `undefined` and Settings did not render `静态同步版本 clawperch.release-readiness.generated.v1`; `python3 -m pytest scripts/tests/test_phase18_release_readiness_metadata_sync.py -q` failed because `scripts/verify_phase18_release_readiness_metadata_sync.py` does not exist.
- [x] Commit Phase 18 planning/Red checkpoint.
  - Evidence: `7653b87 docs: 规划 Phase 18 发布就绪元数据同步`.
- [x] Implement Phase 18 offline generator, generated metadata, Settings marker, verifier, package script, README docs, and handoff docs.
  - Evidence: added `scripts/generate_phase18_release_readiness_metadata.py`, generated `releaseReadiness.ts` from `docs/release/clawperch-v5-safety-gate-index.json`, rendered `releaseReadiness.syncModeLabel` in Settings, added `scripts/verify_phase18_release_readiness_metadata_sync.py`, root `pnpm verify:phase18-release-readiness-sync-gate`, and README Phase 18 docs.
- [x] Run final Phase 18/17/16/15/14/13/12/11/10/9/8 gates.
  - Evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel`, Phase 18 pytest, generator `--check`, `pnpm verify:phase18-release-readiness-sync-gate`, Phase 17/16/15/14 upstream gates through the Phase 18 gate, explicit `pnpm verify:phase13-ci-safety-refresh-gate`, `pnpm verify:phase12-safety-manifest-gate`, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, desktop typecheck, Phase 18 Python compile, and `git diff --check` passed. Phase 8 initially failed because the Playwright Chromium runtime was missing; after `pnpm --filter @clawperch/desktop exec playwright install chromium`, the same gate passed.
- [x] Commit Phase 18 implementation checkpoint.
  - Evidence: `222c145 feat: 同步 Phase 18 发布就绪元数据`.
- [x] Commit final Phase 18 status handoff.
  - Evidence: `8ba5564 docs: 记录 Phase 18 发布就绪元数据同步状态`.

Review: Phase 18 must remain offline generation and static Settings metadata only. It must keep fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, and must not enable logs ingestion, `local-guarded` mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, or any runtime capability.

## Phase 19 Release Readiness History Snapshot Checkpoint

Status: complete. Planning/Red checkpoint: `c6b4cfd docs: 规划 Phase 19 发布就绪历史快照`. Implementation checkpoint: `a282a4a feat: 添加 Phase 19 发布就绪历史快照`. Review-fix checkpoint: `46513c4 fix: 修复 Phase 19 发布历史门禁边界`. Scope: add a sanitized static release-readiness history snapshot and render it in Settings from generated metadata only; no runtime/source/command/scanner/retention behavior changes.

- [x] Confirm startup git status, current branch, and latest status commit.
  - Evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git branch --show-current` returned `codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `8ba5564 docs: 记录 Phase 18 发布就绪元数据同步状态`.
- [x] Review project lessons, todo, V5 checklist, next-startup prompt, requested Phase 8-18 specs/plans, ADR 0001-0015, safety-gate index, Phase 18 generated metadata, SettingsPanel, and README gate docs.
  - Evidence: repo-local `AGENTS.md` is not present, so the user-provided AGENTS instructions are authoritative.
- [x] Choose the next low-risk post-MVP slice.
  - Evidence: selected Phase 19 Release Readiness History Snapshot because it adds sanitized checked-in release metadata and a read-only Settings summary without expanding runtime/source/command/scanner/retention capability.
- [x] Write ADR 0016.
  - Evidence: `docs/architecture/adr-0016-release-readiness-history-snapshot.md`.
- [x] Write Phase 19 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-27-clawperch-v5-release-readiness-history-snapshot-design.md`.
- [x] Write Phase 19 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-27-clawperch-v5-phase19-release-readiness-history-snapshot.md`.
- [x] Add Phase 19 Red tests before implementation.
  - Evidence: `releaseReadiness.test.ts` expects generated history fields; `SettingsPanel.test.tsx` expects the `发布历史` section; `scripts/tests/test_phase19_release_readiness_history_snapshot.py` runs the future Phase 19 verifier.
- [x] Run the Phase 19 Red tests and confirm expected failure.
  - Red evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` failed because `releaseReadiness.historySchemaVersion` was `undefined` and Settings did not render `发布历史`; `python3 -m pytest scripts/tests/test_phase19_release_readiness_history_snapshot.py -q` failed because `scripts/verify_phase19_release_readiness_history_snapshot.py` does not exist.
- [x] Commit Phase 19 planning/Red checkpoint.
  - Evidence: `c6b4cfd docs: 规划 Phase 19 发布就绪历史快照`.
- [x] Implement Phase 19 history JSON, generator extension, generated metadata, Settings history UI, verifier, package script, README docs, and handoff docs.
  - Evidence: added `docs/release/clawperch-v5-release-readiness-history.json`, extended the offline generator, regenerated `releaseReadiness.ts`, rendered `发布历史`, added `scripts/verify_phase19_release_readiness_history_snapshot.py`, and added root `pnpm verify:phase19-release-readiness-history-gate`.
- [x] Run final Phase 19/18/17/16/15/14/13/12/11/10/9/8 gates.
  - Evidence: after review-fix checkpoint `46513c4`, `python3 -m pytest scripts/tests/test_phase19_release_readiness_history_snapshot.py -q`, Phase 18 pytest, `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel`, `python3 scripts/verify_phase19_release_readiness_history_snapshot.py`, `pnpm verify:phase19-release-readiness-history-gate`, explicit Phase 13/12/11/10/9/8 gates, desktop typecheck, Python compile, `pnpm verify:sensitive`, and `git diff --check` passed.
- [x] Commit Phase 19 implementation checkpoint.
  - Evidence: `a282a4a feat: 添加 Phase 19 发布就绪历史快照`.
- [x] Commit final Phase 19 status handoff.
  - Evidence: this docs refresh records Phase 19 completed scope, review-fix checkpoint `46513c4`, unchanged blocked scopes, verification evidence, and the next-startup prompt.

Review: Phase 19 must remain static release metadata and read-only Settings UI only. It must keep fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, and must not enable logs ingestion, `local-guarded` mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, or any runtime capability.

## Phase 19 Code Review Fix Checkpoint

Status: complete. Trigger: independent code review found Phase 18/19 gate-boundary and verifier-coverage gaps after implementation checkpoint `a282a4a feat: 添加 Phase 19 发布就绪历史快照`. Review-fix checkpoint: `46513c4 fix: 修复 Phase 19 发布历史门禁边界`.

- [x] Add Red regression coverage proving Phase 18 metadata sync still passes when the optional Phase 19 history JSON is absent.
  - Red evidence: before the fix, `python3 -m pytest scripts/tests/test_phase19_release_readiness_history_snapshot.py -q` failed because the generator unconditionally read `clawperch-v5-release-readiness-history.json`.
- [x] Add Red coverage for exact Phase 19 history labels/categories/checkpoints/gate commands across all entries.
  - Red evidence: the new verifier unit test failed before exact entry validation because corrupted intermediate history fields were not rejected.
- [x] Add Red coverage that Phase 19-owned docs/tests are scanned for forbidden raw markers, not only JSON/generated metadata.
  - Red evidence: the new verifier unit test failed before the doc/test forbidden-marker scan was added.
- [x] Implement the minimal fix: keep base Phase 18 generation independent by default, gate Phase 19 history rendering behind an explicit generator mode, and broaden Phase 19 verifier scans.
  - Evidence: `scripts/generate_phase18_release_readiness_metadata.py --check` no longer reads history; `--include-history --check` performs the full Phase 19 drift check; Phase 19 verifier scans exact entries and Phase 19-owned docs/tests.
- [x] Regenerate static Settings release-readiness metadata with the explicit Phase 19 history mode.
  - Evidence: `python3 scripts/generate_phase18_release_readiness_metadata.py --include-history` regenerated `releaseReadiness.ts` with the explicit command marker.
- [x] Run Phase 19/18 focused tests, Phase 19/18 gates, desktop Settings tests/typecheck, Python compile, `pnpm verify:sensitive`, and `git diff --check`.
  - Evidence: `python3 -m pytest scripts/tests/test_phase19_release_readiness_history_snapshot.py -q`, Phase 18 pytest, focused Settings tests, `python3 scripts/verify_phase19_release_readiness_history_snapshot.py`, `pnpm verify:phase19-release-readiness-history-gate`, desktop typecheck, Python compile, `pnpm verify:sensitive`, and `git diff --check` passed.
- [x] Commit the review-fix checkpoint and final Phase 19 status handoff in Chinese.
  - Evidence: review-fix checkpoint `46513c4 fix: 修复 Phase 19 发布历史门禁边界`; final handoff is this docs refresh commit.

Review: this fix does not add runtime/source/command/scanner/retention capability; it only tightens offline generation and verification boundaries.

## Phase 20 Release Readiness Review Checklist Checkpoint

Status: complete. Planning/Red checkpoint: `063fee8 docs: 规划 Phase 20 发布就绪核对清单`. Implementation checkpoint: `4a9dada feat: 添加 Phase 20 发布就绪核对清单`. Scope: add a sanitized static release-readiness review checklist and render it in Settings from generated metadata only; no runtime/source/command/scanner/retention behavior changes.

- [x] Confirm startup git status, current branch, and latest status commit.
  - Evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git branch --show-current` returned `codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `b91cf56 docs: 记录 Phase 19 发布历史门禁修复状态`.
- [x] Review project lessons, todo, V5 checklist, next-startup prompt, requested Phase 8-19 specs/plans, ADR 0001-0016, safety-gate index, Phase 19 generated metadata, SettingsPanel, and README gate docs.
  - Evidence: repo-local `AGENTS.md` is not present, so the user-provided AGENTS instructions are authoritative.
- [x] Choose the next low-risk post-MVP slice.
  - Evidence: selected Phase 20 Release Readiness Review Checklist because it adds sanitized checked-in review metadata and a read-only Settings summary without expanding runtime/source/command/scanner/retention capability.
- [x] Write ADR 0017.
  - Evidence: `docs/architecture/adr-0017-release-readiness-review-checklist.md`.
- [x] Write Phase 20 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-27-clawperch-v5-release-readiness-review-checklist-design.md`.
- [x] Write Phase 20 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-27-clawperch-v5-phase20-release-readiness-review-checklist.md`.
- [x] Add Phase 20 Red tests before implementation.
  - Evidence: `releaseReadiness.test.ts` expects generated review fields; `SettingsPanel.test.tsx` expects the `发布核对清单` section; `scripts/tests/test_phase20_release_readiness_review_checklist.py` runs the future Phase 20 verifier.
- [x] Run the Phase 20 Red tests and confirm expected failure.
  - Red evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` failed because `releaseReadiness.reviewSchemaVersion` was `undefined` and Settings did not render `发布核对清单`; `python3 -m pytest scripts/tests/test_phase20_release_readiness_review_checklist.py -q` failed because `scripts/verify_phase20_release_readiness_review_checklist.py` does not exist.
- [x] Commit Phase 20 planning/Red checkpoint.
  - Evidence: `063fee8 docs: 规划 Phase 20 发布就绪核对清单`.
- [x] Implement Phase 20 review JSON, generator extension, generated metadata, Settings review checklist UI, verifier, package script, README docs, and handoff docs.
  - Evidence: added `docs/release/clawperch-v5-release-readiness-review.json`, extended the offline generator with `--include-review`, regenerated `releaseReadiness.ts`, rendered `发布核对清单`, added `scripts/verify_phase20_release_readiness_review_checklist.py`, and added root `pnpm verify:phase20-release-readiness-review-gate`.
- [x] Run final Phase 20/19/18/17/16/15/14/13/12/11/10/9/8 gates.
  - Evidence: `python3 -m pytest scripts/tests/test_phase20_release_readiness_review_checklist.py -q`, `pnpm verify:phase20-release-readiness-review-gate`, `pnpm verify:phase13-ci-safety-refresh-gate`, `pnpm verify:phase12-safety-manifest-gate`, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, `pnpm --filter @clawperch/desktop typecheck`, Python compile checks, `pnpm verify:sensitive`, and `git diff --check` passed. Phase 20 gate also ran Phase 19/18/17/16/15/14 upstream gates.
- [x] Commit Phase 20 implementation checkpoint.
  - Evidence: `4a9dada feat: 添加 Phase 20 发布就绪核对清单`.
- [x] Commit final Phase 20 status handoff.
  - Evidence: this docs refresh records Phase 20 completed scope, unchanged blocked scopes, verification evidence, and the next-startup prompt.

Review: Phase 20 remains static release metadata and read-only Settings UI only. It keeps fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, and does not enable logs ingestion, `local-guarded` mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, or any runtime capability.

## Phase 21 Release Readiness Boundary Matrix Checkpoint

Status: complete. Planning/Red checkpoint: `e87917d docs: 规划 Phase 21 发布边界矩阵`. Implementation checkpoint: `9a32f1a feat: 添加 Phase 21 发布边界矩阵`. Scope: add a sanitized static release-readiness boundary matrix and render it in Settings from generated metadata only; no runtime/source/command/scanner/retention behavior changes.

- [x] Confirm startup git status, current branch, and latest status commit.
  - Evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git branch --show-current` returned `codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `fd2ebed docs: 记录 Phase 20 发布就绪核对清单状态`.
- [x] Review project lessons, todo, V5 checklist, next-startup prompt, requested Phase 8-20 specs/plans, ADR 0001-0017, Phase 20 generated metadata, SettingsPanel, and README gate docs.
  - Evidence: repo-local `AGENTS.md` is not present, so the user-provided AGENTS instructions are authoritative.
- [x] Choose the next low-risk post-MVP slice.
  - Evidence: selected Phase 21 Release Readiness Boundary Matrix because it adds sanitized checked-in boundary metadata and a read-only Settings summary without expanding runtime/source/command/scanner/retention capability.
- [x] Write ADR 0018.
  - Evidence: `docs/architecture/adr-0018-release-readiness-boundary-matrix.md`.
- [x] Write Phase 21 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-28-clawperch-v5-release-readiness-boundary-matrix-design.md`.
- [x] Write Phase 21 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-28-clawperch-v5-phase21-release-readiness-boundary-matrix.md`.
- [x] Add Phase 21 Red tests before implementation.
  - Evidence: `releaseReadiness.test.ts` expects generated boundary fields; `SettingsPanel.test.tsx` expects the `发布边界矩阵` section; `scripts/tests/test_phase21_release_readiness_boundary_matrix.py` runs the future Phase 21 verifier.
- [x] Run the Phase 21 Red tests and confirm expected failure.
  - Red evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` failed because `releaseReadiness.boundarySchemaVersion` was `undefined` and Settings did not render `发布边界矩阵`; `python3 -m pytest scripts/tests/test_phase21_release_readiness_boundary_matrix.py -q` failed because `scripts/verify_phase21_release_readiness_boundary_matrix.py` does not exist.
- [x] Commit Phase 21 planning/Red checkpoint.
  - Evidence: `e87917d docs: 规划 Phase 21 发布边界矩阵`.
- [x] Implement Phase 21 boundary matrix JSON, generator extension, generated metadata, Settings boundary matrix UI, verifier, package script, README docs, and handoff docs.
  - Evidence: added `docs/release/clawperch-v5-release-readiness-boundary-matrix.json`, extended the offline generator with `--include-boundary`, regenerated `releaseReadiness.ts`, rendered `发布边界矩阵`, added `scripts/verify_phase21_release_readiness_boundary_matrix.py`, and added root `pnpm verify:phase21-release-boundary-matrix-gate`.
- [x] Run final Phase 21/20/19/18/17/16/15/14/13/12/11/10/9/8 gates.
  - Evidence: `python3 -m pytest scripts/tests/test_phase21_release_readiness_boundary_matrix.py -q`, `pnpm verify:phase21-release-boundary-matrix-gate`, `pnpm verify:phase13-ci-safety-refresh-gate`, `pnpm verify:phase12-safety-manifest-gate`, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, `pnpm --filter @clawperch/desktop typecheck`, Python compile checks, `pnpm verify:sensitive`, and `git diff --check` passed. Phase 21 gate also ran Phase 20/19/18/17/16/15/14 upstream gates.
- [x] Commit Phase 21 implementation checkpoint.
  - Evidence: `9a32f1a feat: 添加 Phase 21 发布边界矩阵`.
- [x] Commit final Phase 21 status handoff.
  - Evidence: this docs refresh records Phase 21 completed scope, unchanged blocked scopes, verification evidence, and the next-startup prompt.

Review: Phase 21 remains static release metadata and read-only Settings UI only. It keeps fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, and does not enable logs ingestion, `local-guarded` mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, or any runtime capability.

## Phase 22 Release Handoff Packet Checkpoint

Status: complete. Planning/Red checkpoint: `cbbc4d4 docs: 规划 Phase 22 发布交接包`. Implementation checkpoint: `d8bc090 feat: 添加 Phase 22 发布交接包`. Scope: add a sanitized static release handoff packet and render it in Settings from generated metadata only; no runtime/source/command/scanner/retention/export behavior changes.

- [x] Confirm startup git status, current branch, and latest status commit.
  - Evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git branch --show-current` returned `codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `4530322 docs: 记录 Phase 21 发布边界矩阵状态`.
- [x] Review project lessons, todo, V5 checklist, next-startup prompt, requested Phase 8-21 specs/plans, ADR 0001-0018, Phase 21 generated metadata, SettingsPanel, generator, verifier, and README gate docs.
  - Evidence: repo-local `AGENTS.md` is not present, so the user-provided AGENTS instructions are authoritative.
- [x] Choose the next low-risk post-MVP slice.
  - Evidence: selected Phase 22 Release Handoff Packet because it adds sanitized checked-in handoff metadata and a read-only Settings summary without expanding runtime/source/command/scanner/retention/export capability.
- [x] Write ADR 0019.
  - Evidence: `docs/architecture/adr-0019-release-handoff-packet.md`.
- [x] Write Phase 22 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-28-clawperch-v5-release-handoff-packet-design.md`.
- [x] Write Phase 22 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-28-clawperch-v5-phase22-release-handoff-packet.md`.
- [x] Add Phase 22 Red tests before implementation.
  - Evidence: `releaseReadiness.test.ts` expects generated handoff fields; `SettingsPanel.test.tsx` expects the `发布交接包` section; `scripts/tests/test_phase22_release_handoff_packet.py` runs the future Phase 22 verifier.
- [x] Run Phase 22 Red tests and record expected failure.
  - Red evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` failed because `releaseReadiness.handoffSchemaVersion` was `undefined` and Settings did not render `发布交接包`; `python3 -m pytest scripts/tests/test_phase22_release_handoff_packet.py -q` failed because `scripts/verify_phase22_release_handoff_packet.py` does not exist.
- [x] Run planning-doc checks before checkpoint commit.
  - Evidence: placeholder scan over ADR 0019, Phase 22 spec, and Phase 22 plan passed; `git diff --check` passed.
- [x] Commit the Phase 22 planning and Red-test checkpoint.
  - Evidence: `cbbc4d4 docs: 规划 Phase 22 发布交接包`.
- [x] Implement handoff packet JSON, generator extension, generated metadata, Settings handoff packet UI, focused verifier, root package script, README documentation, and handoff doc checks.
  - Evidence: added `docs/release/clawperch-v5-release-handoff-packet.json`, extended `scripts/generate_phase18_release_readiness_metadata.py` with `--include-handoff`, regenerated `releaseReadiness.ts`, rendered `发布交接包`, added `scripts/verify_phase22_release_handoff_packet.py`, added root `pnpm verify:phase22-release-handoff-packet-gate`, and documented Phase 22 in README.
- [x] Run final Phase 22/21/13/12/11/10/9/8 gates plus desktop typecheck, Python compile, sensitive-marker scan, and `git diff --check`.
  - Evidence: `python3 -m pytest scripts/tests/test_phase22_release_handoff_packet.py -q`, `pnpm verify:phase22-release-handoff-packet-gate`, explicit `pnpm verify:phase13-ci-safety-refresh-gate`, `pnpm verify:phase12-safety-manifest-gate`, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, `pnpm --filter @clawperch/desktop typecheck`, Phase 22 Python compile, `pnpm verify:sensitive`, and `git diff --check` passed. Phase 22 gate also ran Phase 21/20/19/18/17/16/15/14 upstream gates.
- [x] Commit Phase 22 implementation checkpoint.
  - Evidence: `d8bc090 feat: 添加 Phase 22 发布交接包`.
- [x] Commit final Phase 22 status handoff.
  - Evidence: `63d76fb docs: 记录 Phase 22 发布交接包状态`.

Review: Phase 22 remains static release metadata and read-only Settings UI only. It keeps fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, and does not enable logs ingestion, `local-guarded` mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export/archive behavior, or any runtime capability.

## Phase 23 Release Risk Register Checkpoint

Status: complete. Planning/Red checkpoint: `496cab8 docs: 规划 Phase 23 发布风险登记`. Implementation checkpoint: `579cfcb feat: 添加 Phase 23 发布风险登记`. Scope: add a sanitized static release risk register and render it in Settings from generated metadata only; no runtime/source/command/scanner/retention/export behavior changes.

- [x] Confirm startup git status, current branch, and latest status commit.
  - Evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git branch --show-current` returned `codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `63d76fb docs: 记录 Phase 22 发布交接包状态`.
- [x] Review project lessons, todo, V5 checklist, next-startup prompt, requested Phase 8-22 specs/plans, ADR 0001-0019, Phase 22 generated metadata, SettingsPanel, generator, verifier, README gate docs, and workflow boundaries.
  - Evidence: repo-local `AGENTS.md` is not present, so the user-provided AGENTS instructions are authoritative.
- [x] Choose the next low-risk post-MVP slice.
  - Evidence: selected Phase 23 Release Risk Register because it adds sanitized checked-in risk metadata and a read-only Settings summary without expanding runtime/source/command/scanner/retention/export capability.
- [x] Write ADR 0020.
  - Evidence: `docs/architecture/adr-0020-release-risk-register.md`.
- [x] Write Phase 23 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-28-clawperch-v5-release-risk-register-design.md`.
- [x] Write Phase 23 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-28-clawperch-v5-phase23-release-risk-register.md`.
- [x] Add Phase 23 Red tests before implementation.
  - Evidence: `releaseReadiness.test.ts` expects generated risk fields; `SettingsPanel.test.tsx` expects the `发布风险登记` section; `scripts/tests/test_phase23_release_risk_register.py` runs the future Phase 23 verifier.
- [x] Run Phase 23 Red tests and record expected failure.
  - Red evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` failed because `releaseReadiness.riskSchemaVersion` was `undefined` and Settings did not render `发布风险登记`; `python3 -m pytest scripts/tests/test_phase23_release_risk_register.py -q` failed because `scripts/verify_phase23_release_risk_register.py` does not exist.
- [x] Run planning-doc checks before checkpoint commit.
  - Evidence: placeholder scan over ADR 0020, Phase 23 spec, and Phase 23 plan passed; `git diff --check` passed.
- [x] Commit the Phase 23 planning and Red-test checkpoint.
  - Evidence: `496cab8 docs: 规划 Phase 23 发布风险登记`.
- [x] Implement risk register JSON, generator extension, generated metadata, Settings risk register UI, focused verifier, root package script, README documentation, and handoff doc checks.
  - Evidence: added `docs/release/clawperch-v5-release-risk-register.json`, extended `scripts/generate_phase18_release_readiness_metadata.py` with `--include-risk`, regenerated `releaseReadiness.ts`, rendered `发布风险登记`, added `scripts/verify_phase23_release_risk_register.py`, added root `pnpm verify:phase23-release-risk-register-gate`, and documented Phase 23 in README.
- [x] Run focused Phase 23 frontend tests.
  - Evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` passed with 18 tests.
- [x] Run final Phase 23/22/13/12/11/10/9/8 gates plus desktop typecheck, Python compile, sensitive-marker scan, and `git diff --check`.
  - Evidence: `python3 -m pytest scripts/tests/test_phase23_release_risk_register.py -q`, `pnpm verify:phase23-release-risk-register-gate`, explicit `pnpm verify:phase13-ci-safety-refresh-gate`, `pnpm verify:phase12-safety-manifest-gate`, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, `pnpm --filter @clawperch/desktop typecheck`, Phase 23 Python compile, `pnpm verify:sensitive`, and `git diff --check` passed. Phase 23 gate also ran Phase 22/21/20/19/18/17/16/15/14 upstream gates.
- [x] Commit Phase 23 implementation checkpoint.
  - Evidence: `579cfcb feat: 添加 Phase 23 发布风险登记`.

Review: Phase 23 remains static release metadata and read-only Settings UI only. It keeps fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, and does not enable logs ingestion, `local-guarded` mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export/archive behavior, or any runtime capability.

## Phase 24 Release Decision Summary Checkpoint

Status: complete. Planning/Red checkpoint: `9a1a661 docs: 规划 Phase 24 发布决策摘要`. Implementation checkpoint: `d3ca45f feat: 添加 Phase 24 发布决策摘要`. Scope: add a sanitized static release decision summary and render it in Settings from generated metadata only; no runtime/source/command/scanner/retention/export behavior changes.

- [x] Confirm startup git status, current branch, and latest status commit.
  - Evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git branch --show-current` returned `codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `3fe5215 docs: 记录 Phase 23 发布风险登记状态`.
- [x] Review project lessons, todo, V5 checklist, next-startup prompt, requested Phase 8-23 specs/plans, ADR 0001-0020, Phase 23 generated metadata, SettingsPanel, generator, verifier, README gate docs, and workflow boundaries.
  - Evidence: repo-local `AGENTS.md` is not present, so the user-provided AGENTS instructions are authoritative.
- [x] Choose the next low-risk post-MVP slice.
  - Evidence: selected Phase 24 Release Decision Summary because it adds sanitized checked-in decision metadata and a read-only Settings summary without expanding runtime/source/command/scanner/retention/export capability.
- [x] Write ADR 0021.
  - Evidence: `docs/architecture/adr-0021-release-decision-summary.md`.
- [x] Write Phase 24 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-28-clawperch-v5-release-decision-summary-design.md`.
- [x] Write Phase 24 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-28-clawperch-v5-phase24-release-decision-summary.md`.
- [x] Add Phase 24 Red tests before implementation.
  - Evidence: `releaseReadiness.test.ts` expects generated decision fields; `SettingsPanel.test.tsx` expects the `发布决策摘要` section; `scripts/tests/test_phase24_release_decision_summary.py` runs the future Phase 24 verifier.
- [x] Run Phase 24 Red tests and record expected failure.
  - Red evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` failed because `releaseReadiness.decisionSchemaVersion` was `undefined` and Settings did not render `发布决策摘要`; `python3 -m pytest scripts/tests/test_phase24_release_decision_summary.py -q` failed because `scripts/verify_phase24_release_decision_summary.py` does not exist.
- [x] Run planning-doc checks before checkpoint commit.
  - Evidence: placeholder scan over ADR 0021, Phase 24 spec, and Phase 24 plan passed; `git diff --check` passed.
- [x] Commit the Phase 24 planning and Red-test checkpoint.
  - Evidence: `9a1a661 docs: 规划 Phase 24 发布决策摘要`.
- [x] Implement decision summary JSON, generator extension, generated metadata, Settings decision summary UI, focused verifier, root package script, README documentation, and handoff doc checks.
  - Evidence: added `docs/release/clawperch-v5-release-decision-summary.json`, extended `scripts/generate_phase18_release_readiness_metadata.py` with `--include-decision`, regenerated `releaseReadiness.ts`, rendered `发布决策摘要`, added `scripts/verify_phase24_release_decision_summary.py`, added root `pnpm verify:phase24-release-decision-summary-gate`, and documented Phase 24 in README.
- [x] Run focused Phase 24 frontend tests.
  - Evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` passed with 19 tests.
- [x] Run final Phase 24/23/13/12/11/10/9/8 gates plus desktop typecheck, Python compile, sensitive-marker scan, and `git diff --check`.
  - Evidence: `python3 -m pytest scripts/tests/test_phase24_release_decision_summary.py -q`, `pnpm verify:phase24-release-decision-summary-gate`, explicit `pnpm verify:phase13-ci-safety-refresh-gate`, `pnpm verify:phase12-safety-manifest-gate`, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, `pnpm --filter @clawperch/desktop typecheck`, Phase 24 Python compile, `pnpm verify:sensitive`, and `git diff --check` passed. Phase 24 gate also ran Phase 23/22/21/20/19/18/17/16/15/14 upstream gates.
- [x] Commit Phase 24 implementation checkpoint.
  - Evidence: `d3ca45f feat: 添加 Phase 24 发布决策摘要`.

Review: Phase 24 remains static release metadata and read-only Settings UI only. It keeps fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, and does not enable logs ingestion, `local-guarded` mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export/archive behavior, or any runtime capability.

## Phase 25 Release Operator Runbook Checkpoint

Status: complete. Planning/Red checkpoint: `fa025dc docs: 规划 Phase 25 发布操作手册`. Implementation checkpoint: `2e3a4d7 feat: 添加 Phase 25 发布操作手册`. Scope: add a sanitized static release operator runbook and render it in Settings from generated metadata only; no runtime/source/command/scanner/retention/export/archive behavior changes.

- [x] Confirm startup git status, current branch, and latest status commit.
  - Evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git branch --show-current` returned `codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `3fa6302 docs: 记录 Phase 24 发布决策摘要状态`.
- [x] Review project lessons, todo, V5 checklist, next-startup prompt, requested Phase 8-24 specs/plans, ADR 0001-0021, Phase 24 generated metadata, SettingsPanel, generator, verifier, README gate docs, and workflow boundaries.
  - Evidence: repo-local `AGENTS.md` is not present, so the user-provided AGENTS instructions are authoritative.
- [x] Choose the next low-risk post-MVP slice.
  - Evidence: selected Phase 25 Release Operator Runbook because it adds sanitized checked-in operator sequence metadata and a read-only Settings summary without expanding runtime/source/command/scanner/retention/export/archive capability.
- [x] Write ADR 0022.
  - Evidence: `docs/architecture/adr-0022-release-operator-runbook.md`.
- [x] Write Phase 25 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-28-clawperch-v5-release-operator-runbook-design.md`.
- [x] Write Phase 25 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-28-clawperch-v5-phase25-release-operator-runbook.md`.
- [x] Add Phase 25 Red tests before implementation.
  - Evidence: `releaseReadiness.test.ts` expects generated runbook fields; `SettingsPanel.test.tsx` expects the `发布操作手册` section; `scripts/tests/test_phase25_release_operator_runbook.py` runs the future Phase 25 verifier.
- [x] Run Phase 25 Red tests and record expected failure.
  - Red evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` failed because `releaseReadiness.runbookSchemaVersion` was `undefined` and Settings did not render `发布操作手册`; `python3 -m pytest scripts/tests/test_phase25_release_operator_runbook.py -q` failed because `scripts/verify_phase25_release_operator_runbook.py` does not exist.
- [x] Run planning-doc checks before checkpoint commit.
  - Evidence: placeholder scan over ADR 0022, Phase 25 spec, and Phase 25 plan passed; `git diff --check` passed.
- [x] Commit the Phase 25 planning and Red-test checkpoint.
  - Evidence: `fa025dc docs: 规划 Phase 25 发布操作手册`.
- [x] Implement operator runbook JSON, generator extension, generated metadata, Settings runbook UI, focused verifier, root package script, README documentation, and handoff doc checks.
  - Evidence: added `docs/release/clawperch-v5-release-operator-runbook.json`, extended `scripts/generate_phase18_release_readiness_metadata.py` with `--include-runbook`, regenerated `releaseReadiness.ts`, rendered `发布操作手册`, added `scripts/verify_phase25_release_operator_runbook.py`, added root `pnpm verify:phase25-release-operator-runbook-gate`, and documented Phase 25 in README.
- [x] Run focused Phase 25 frontend tests.
  - Evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` passed with 20 tests.
- [x] Run final Phase 25/24/13/12/11/10/9/8 gates plus desktop typecheck, Python compile, sensitive-marker scan, and `git diff --check`.
  - Evidence: `python3 -m pytest scripts/tests/test_phase25_release_operator_runbook.py -q`, `pnpm verify:phase25-release-operator-runbook-gate`, explicit `pnpm verify:phase13-ci-safety-refresh-gate`, `pnpm verify:phase12-safety-manifest-gate`, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, `pnpm --filter @clawperch/desktop typecheck`, Phase 25 Python compile, `pnpm verify:sensitive`, and `git diff --check` passed. Phase 25 gate also ran Phase 24/23/22/21/20/19/18/17/16/15/14 upstream gates.
- [x] Commit Phase 25 implementation checkpoint.
  - Evidence: `2e3a4d7 feat: 添加 Phase 25 发布操作手册`.

Review: Phase 25 remains static release metadata and read-only Settings UI only. It keeps fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, and does not enable logs ingestion, `local-guarded` mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export/archive behavior, or any runtime capability.

## Phase 26 Release Troubleshooting Index Checkpoint

Status: complete. Planning/Red checkpoint: `93e60d4 docs: 规划 Phase 26 发布排障索引`. Implementation checkpoint: `3ba90c4 feat: 添加 Phase 26 发布排障索引`. Scope: add a sanitized static release troubleshooting index and render it in Settings from generated metadata only; no runtime/source/command/scanner/retention/export/archive behavior changes.

- [x] Confirm startup git status, current branch, and latest status commit.
  - Evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git branch --show-current` returned `codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `c53f51e docs: 记录 Phase 25 发布操作手册状态`.
- [x] Review project lessons, todo, V5 checklist, next-startup prompt, requested Phase 8-25 specs/plans, ADR 0001-0022, Phase 25 generated metadata, SettingsPanel, generator, verifier, README gate docs, and workflow boundaries.
  - Evidence: repo-local `AGENTS.md` is not present, so the user-provided AGENTS instructions are authoritative.
- [x] Choose the next low-risk post-MVP slice.
  - Evidence: selected Phase 26 Release Troubleshooting Index because it adds sanitized checked-in troubleshooting metadata and a read-only Settings summary without expanding runtime/source/command/scanner/retention/export/archive capability.
- [x] Write ADR 0023.
  - Evidence: `docs/architecture/adr-0023-release-troubleshooting-index.md`.
- [x] Write Phase 26 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-28-clawperch-v5-release-troubleshooting-index-design.md`.
- [x] Write Phase 26 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-28-clawperch-v5-phase26-release-troubleshooting-index.md`.
- [x] Add Phase 26 Red tests before implementation.
  - Evidence: `releaseReadiness.test.ts` expects generated troubleshooting fields; `SettingsPanel.test.tsx` expects the `发布排障索引` section; `scripts/tests/test_phase26_release_troubleshooting_index.py` runs the future Phase 26 verifier.
- [x] Run Phase 26 Red tests and record expected failure.
  - Red evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` failed because `releaseReadiness.troubleshootingSchemaVersion` was `undefined` and Settings did not render `发布排障索引`; `python3 -m pytest scripts/tests/test_phase26_release_troubleshooting_index.py -q` failed because `scripts/verify_phase26_release_troubleshooting_index.py` does not exist.
- [x] Run planning-doc checks before checkpoint commit.
  - Evidence: placeholder scan over ADR 0023, Phase 26 spec, and Phase 26 plan passed; `git diff --check` passed.
- [x] Commit the Phase 26 planning and Red-test checkpoint.
  - Evidence: `93e60d4 docs: 规划 Phase 26 发布排障索引`.
- [x] Implement troubleshooting JSON, generator extension, generated metadata, Settings troubleshooting UI, focused verifier, root package script, README documentation, and handoff doc checks.
  - Evidence: added `docs/release/clawperch-v5-release-troubleshooting-index.json`, extended `scripts/generate_phase18_release_readiness_metadata.py` with `--include-troubleshooting`, regenerated `releaseReadiness.ts`, rendered `发布排障索引`, added `scripts/verify_phase26_release_troubleshooting_index.py`, added root `pnpm verify:phase26-release-troubleshooting-index-gate`, and documented Phase 26 in README.
- [x] Run focused Phase 26 frontend tests.
  - Evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` passed with 2 files and 21 tests.
- [x] Run final Phase 26/25/13/12/11/10/9/8 gates plus desktop typecheck, Python compile, sensitive-marker scan, and `git diff --check`.
  - Evidence: `python3 -m pytest scripts/tests/test_phase26_release_troubleshooting_index.py -q`, `pnpm verify:phase26-release-troubleshooting-index-gate`, explicit `pnpm verify:phase13-ci-safety-refresh-gate`, `pnpm verify:phase12-safety-manifest-gate`, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, `pnpm --filter @clawperch/desktop typecheck`, Phase 26 Python compile, `pnpm verify:sensitive`, and `git diff --check` passed. Phase 26 gate also ran Phase 25/24/23/22/21/20/19/18/17/16/15/14 upstream gates.
- [x] Commit Phase 26 implementation checkpoint.
  - Evidence: `3ba90c4 feat: 添加 Phase 26 发布排障索引`.

Review: Phase 26 remains static release metadata and read-only Settings UI only. It keeps fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, and does not enable logs ingestion, `local-guarded` mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export/archive behavior, or any runtime capability.

## Phase 27 Release Readiness Glossary Checkpoint

Status: complete. Planning/Red checkpoint: `c3037f6 docs: 规划 Phase 27 发布术语表`. Implementation checkpoint: `671b5d1 feat: 添加 Phase 27 发布术语表`. Scope: add a sanitized static release readiness glossary and render it in Settings from generated metadata only; no runtime/source/command/scanner/retention/export/archive behavior changes.

- [x] Confirm startup git status, current branch, and latest status commit.
  - Evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git branch --show-current` returned `codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `5a4e8b6 docs: 记录 Phase 26 发布排障索引状态`.
- [x] Review project lessons, todo, V5 checklist, next-startup prompt, requested Phase 8-26 specs/plans, ADR 0001-0023, Phase 26 generated metadata, SettingsPanel, generator, verifier, README gate docs, and workflow boundaries.
  - Evidence: repo-local `AGENTS.md` is not present, so the user-provided AGENTS instructions are authoritative.
- [x] Choose the next low-risk post-MVP slice.
  - Evidence: selected Phase 27 Release Readiness Glossary because it adds sanitized checked-in terminology metadata and a read-only Settings summary without expanding runtime/source/command/scanner/retention/export/archive capability.
- [x] Write ADR 0024.
  - Evidence: `docs/architecture/adr-0024-release-readiness-glossary.md`.
- [x] Write Phase 27 design spec.
  - Evidence: `docs/superpowers/specs/2026-07-29-clawperch-v5-release-readiness-glossary-design.md`.
- [x] Write Phase 27 implementation plan.
  - Evidence: `docs/superpowers/plans/2026-07-29-clawperch-v5-phase27-release-readiness-glossary.md`.
- [x] Add Phase 27 Red tests before implementation.
  - Evidence: `releaseReadiness.test.ts` expects generated glossary fields; `SettingsPanel.test.tsx` expects the `发布术语表` section; `scripts/tests/test_phase27_release_readiness_glossary.py` runs the future Phase 27 verifier.
- [x] Run Phase 27 Red tests and record expected failure.
  - Red evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` failed because `releaseReadiness.glossarySchemaVersion` was `undefined` and Settings did not render `发布术语表`; `python3 -m pytest scripts/tests/test_phase27_release_readiness_glossary.py -q` failed because `scripts/verify_phase27_release_readiness_glossary.py` does not exist.
- [x] Run planning-doc checks before checkpoint commit.
  - Evidence: placeholder scan over ADR 0024, Phase 27 spec, and Phase 27 plan passed; `git diff --check` passed.
- [x] Commit the Phase 27 planning and Red-test checkpoint.
  - Evidence: `c3037f6 docs: 规划 Phase 27 发布术语表`.
- [x] Implement glossary JSON, generator extension, generated metadata, Settings glossary UI, focused verifier, root package script, README documentation, and handoff doc checks.
  - Evidence: added `docs/release/clawperch-v5-release-readiness-glossary.json`, extended `scripts/generate_phase18_release_readiness_metadata.py` with `--include-glossary`, regenerated `releaseReadiness.ts`, rendered `发布术语表`, added `scripts/verify_phase27_release_readiness_glossary.py`, added root `pnpm verify:phase27-release-readiness-glossary-gate`, and documented Phase 27 in README.
- [x] Run focused Phase 27 frontend tests.
  - Evidence: `pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel` passed with 2 files and 22 tests.
- [x] Run final Phase 27/26/13/12/11/10/9/8 gates plus desktop typecheck, Python compile, sensitive-marker scan, and `git diff --check`.
  - Evidence: `python3 -m pytest scripts/tests/test_phase27_release_readiness_glossary.py -q`, `pnpm verify:phase27-release-readiness-glossary-gate`, explicit `pnpm verify:phase13-ci-safety-refresh-gate`, `pnpm verify:phase12-safety-manifest-gate`, `pnpm verify:phase11-age-retention-gate`, `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, `pnpm verify:phase8-release-gate`, `pnpm --filter @clawperch/desktop typecheck`, Phase 27 Python compile, `pnpm verify:sensitive`, and `git diff --check` passed. Phase 27 gate also ran Phase 26/25/24/23/22/21/20/19/18/17/16/15/14 upstream gates.
- [x] Commit Phase 27 implementation checkpoint.
  - Evidence: `671b5d1 feat: 添加 Phase 27 发布术语表`.

Review: Phase 27 remains static release metadata and read-only Settings UI only. It keeps fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, and does not enable logs ingestion, `local-guarded` mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export/archive behavior, external-link behavior, or any runtime capability.

## Review

- Tracking checklist saved at `tasks/clawperch-v5-development-checklist.md`.
- Checklist is organized around V5 phases, global gates, cross-cutting security/privacy, documentation, review/merge rules, deferred scope, and current progress summary.
- Future V5 development should update the checklist continuously instead of relying only on commit messages or this high-level todo file.
- Phase 0 architecture artifacts drafted on 2026-07-24: ADRs 0001-0005, V5 desktop shell/runtime integration spec, and V5 desktop MVP implementation plan.
- Phase 0 was approved to proceed by the user's 2026-07-24 continuation instruction.
- Phase 0 architecture checkpoint: `51f834b docs: 编写 ClawPerch V5 Phase 0 架构规划`.
- Phase 8 source integration spec checkpoint: `130b6c3 docs: 编写 ClawPerch V5 Phase 8 真实来源集成规格`. It is spec-only: real OpenClaw, Codex, local scanner, and dangerous command execution remain disabled until follow-on implementation plans/tests are written.
- Phase 8 source config contract/persistence implementation plan checkpoint: `e196d7f docs: 编写 ClawPerch V5 Phase 8 source config 实施计划`. It was plan-only at that checkpoint; implementation later completed through source-config persistence and the read-only OpenClaw/Codex/Local Scanner provider line.
- Previous handoff/status checkpoint before Phase 2: `c6fff49 docs: 同步 ClawPerch V5 续跑提示`; run `git log -1 --oneline` at startup to confirm the newest status commit.
- Phase 1 scaffold checkpoint: `d53c4ed feat: 搭建 ClawPerch V5 桌面壳`.
- Phase 1 status checkpoint: `86540d6 docs: 记录 ClawPerch V5 Phase 1 验证状态`.
- Phase 2 runtime contract checkpoint: `1c0e59d feat: 提升 Runtime Snapshot 共享契约`.
- Phase 1 scaffold adds the pnpm workspace, Tauri + React desktop app shell, fixture-mode empty state, `get_app_info` command, app-shell smoke test, and `pnpm verify:scaffold`.
- Phase 1 verification passed on 2026-07-24: `pnpm verify:scaffold`, including app-shell test, TypeScript typecheck, Vite build, Tauri no-bundle build, Cargo test, prototype-import guard, and `git diff --check`.
- Phase 2 startup check on 2026-07-24: `git status --short` was clean, branch was `codex/clawperch-v5-desktop-mvp`, latest handoff/status commit was `c6fff49 docs: 同步 ClawPerch V5 续跑提示`, and fresh `pnpm verify:scaffold` passed before contract edits.
- Phase 2 Runtime Contract Package adds `@clawperch/runtime-contract`, JSON schema, TypeScript Runtime Snapshot types, validator, V4.8 fixture acceptance, nine negative contract tests, versioning docs, `pnpm validate:runtime-fixtures`, and a desktop import-boundary test.
- Phase 2 Red evidence: after adding the test/package skeleton, `pnpm --filter @clawperch/runtime-contract test -- --run runtime-snapshot-schema` failed because `../src/validate` did not exist.
- Phase 2 verification evidence: focused contract tests passed with 10 tests, `pnpm validate:runtime-fixtures` passed, root `pnpm test` passed with 12 total tests across runtime-contract and desktop, and `pnpm typecheck` passed.
- Phase 3 Task 3 copies the V4.8 generated Runtime Snapshot into `apps/desktop/src/fixtures/runtime/base-runtime-snapshot.json`, adds a validating fixture service, adds `RuntimeSnapshotStore`, and adds selector coverage for visible Agents, selected detail preservation, available commands, runtime health, and governance summary.
- Phase 3 Task 3 Red evidence: `pnpm --filter @clawperch/desktop test -- --run runtimeSnapshot` failed before implementation because `runtimeSnapshotStore` and `runtimeSnapshotSelectors` modules did not exist.
- Phase 3 Task 3 verification evidence: focused runtimeSnapshot tests passed with 12 tests, `pnpm --filter @clawperch/desktop typecheck` passed, root `pnpm test` passed with 24 total tests across runtime-contract and desktop, and `git diff --check` passed.
- Completed so far: V4.8 adapter spike, V5 development plan, detailed V5 engineering plan, V5 tracking checklist, Phase 0 ADR/spec/implementation-plan docs, Phase 1 desktop scaffold, Phase 2 runtime contract package, Phase 3 Task 3 Runtime Snapshot Store and Fixture Service, Phase 3 Task 4 React Agent Mission Control UI migration, Phase 3 fixture UI parity, Phase 4 Task 5 Runtime Adapter Package Promotion, Phase 4 Task 6 Tauri Local Runtime Service, Phase 5 SQLite Settings and Snapshot Persistence, Phase 6 Task 8 Command Broker MVP, Phase 7 Task 9 E2E/Sensitive Marker Scan/Visual Regression, Phase 7 Task 10 Packaging and Release Candidate Smoke, Phase 8 read-only real-source integration/release gate, Phase 9 diagnostic retention release gate, Phase 10 CI release-gate hardening, Phase 11 age-based diagnostic retention, Phase 12 safety-gate evidence manifest implementation, Phase 13 CI safety-gate refresh implementation, Phase 14 safety-gate chain evidence alignment implementation, Phase 15 safety handoff freshness gate, Phase 16 safety gate index consistency, and Phase 17 Settings release-readiness panel.
- Phase 8 read-only real-source integration is release-gated through the consolidated Phase 8 gate; Phase 9 diagnostic retention is release-gated through `pnpm verify:phase9-diagnostics-gate`.
- Not completed yet: logs ingestion beyond checked-in fixture summaries, local-guarded mutations, dangerous command execution, broader scanner capability, new retention behavior beyond Phase 11, raw command output retention, CI artifact upload, and any raw provider payload persistence.
- Next startup should confirm the newest status commit, then choose the next low-risk post-MVP capability only after a new ADR/spec/implementation plan and Red tests, without enabling logs ingestion, local-guarded mutations, dangerous command execution, broad scanner access, new retention behavior, raw command output retention, CI artifact upload, or raw provider payload persistence by default.

- Task 3 is now closed with a stable code checkpoint at `9b1cf5e feat: 接入 fixture Runtime Snapshot store`.
- Phase 3 Task 4 Red evidence: `pnpm --filter @clawperch/desktop test -- --run Agent` failed before implementation because `AgentRow` and `AgentDetailDrawer` modules did not exist.
- Phase 3 Task 4 adds the React Agent Mission Control fixture UI slice: `RuntimeSnapshotPanel`, `AgentFleetView`, compact `AgentRow`, `AgentRowExpandedContext`, `AgentDetailDrawer`, `CommandDock`, settings placeholder, and centralized Chinese copy.
- Phase 3 Task 4 verification evidence before code checkpoint: focused Agent tests passed with 3 tests, desktop test suite passed with 17 tests, desktop typecheck passed, desktop build passed, root `pnpm test` passed with 27 total tests across runtime-contract and desktop, root `pnpm typecheck` passed, and `git diff --check` passed.
- Phase 3 Task 4 code checkpoint: `7a9c77d feat: 迁移 Agent Mission Control 前端`.
- Phase 3 Task 4 review-fix checkpoint: `97255c2 fix: 改进 Agent 行可访问性与命令预览`.
- Phase 3 Task 4 review-fix evidence: independent code review found medium issues in row accessible name and per-row selector work plus preview button suggestion. Fix added full accessible compact row summary, `selectVisibleAgentRows`, non-executable preview chips, and CommandDock/selector tests. Verification passed: focused review-fix tests with 11 tests, desktop suite with 19 tests, desktop build, root `pnpm test` with 29 total tests, root `pnpm typecheck`, and `git diff --check`.
- Phase 3 parity checkpoint: `e5d8430 feat: 补齐 Phase 3 fixture UI parity`.
- Phase 3 parity Red evidence: focused component tests initially failed because control-plane modules, `RuntimeSnapshotSurface`, `FeatureErrorBoundary`, listbox keyboard behavior, and command availability presentation did not exist yet.
- Phase 3 parity implementation adds `TaskPipeline`, `ActivityStream`, `GovernancePanel`, feature-level error boundary, stale snapshot banner, Agent row keyboard navigation, command availability/approval copy, fixture density selector, Playwright fixture journeys, DOM sensitive-marker scan, and screenshot capture.
- Phase 3 parity verification evidence: focused parity tests passed with 8 tests, desktop suite passed with 26 tests, desktop build passed, root `pnpm test`, root `pnpm typecheck`, root `pnpm build`, `pnpm --filter @clawperch/desktop test:e2e`, `python3 scripts/verify_sensitive_markers.py`, and `git diff --check` all passed.
- Phase 3 parity screenshot evidence: `apps/desktop/e2e/.artifacts/screenshots/fixture-base.png` and `apps/desktop/e2e/.artifacts/screenshots/agent-density-50.png`; visual review confirmed compact rows remain single-line/collapsed by default and 50-Agent density does not leak expanded content.
- Remaining Phase 3 work before exit: none; Phase 3 fixture-mode UI parity is closed.
- Historical note after Phase 3 parity: the then-next step was Phase 4 Task 6; Phase 4, Phase 5, and Phase 6 are now complete, and the current next step is Phase 7 Task 9.
- Phase 4 startup check on 2026-07-25: root `AGENTS.md` file was not present, so the inline AGENTS.md instructions from the user message are authoritative for this turn; work moved from `main` latest `f0ff105 docs: 记录 ClawPerch V5 Phase 3 parity 状态` onto isolated branch `codex/phase4-runtime-adapter`.
- Phase 4 Task 5 code checkpoint: `ed77ef0 feat: 提升 Runtime Adapter 为本地包`.
- Phase 4 Task 5 status checkpoint: `137a383 docs: 记录 ClawPerch V5 Phase 4 Task 5 状态`.
- Phase 4 Task 5 Red evidence: `python3 -m pytest packages/runtime-adapter/py/tests -q` failed with 9 failures because `clawperch_adapter.cli` did not exist.
- Phase 4 Task 5 implementation promotes V4.8 fixtures into `packages/runtime-adapter/fixtures/`, adds `clawperch_adapter` Python package modules for CLI/provider/sanitize/map/summary, adds `source-config.fixture.json`, adds package tests for exit codes `0/10/20/30/40/50`, timeout degradation, privacy probes for all providers, and adapter run summaries.
- Phase 4 Task 5 verification evidence: adapter tests passed with 10 tests, adapter CLI generated an 8-Agent / 7-task / 10-event fixture Runtime Snapshot, adapter sensitive marker scan passed over fixtures and generated artifact, runtime-contract focused tests passed with 10 tests, `pnpm validate:runtime-fixtures` passed, root `pnpm test` passed with 36 total tests across runtime-contract and desktop, root `pnpm typecheck` passed, root `pnpm build` passed, and `git diff --check` passed.
- Phase 4 Task 6 code checkpoint: `a668af3 feat: 通过 Tauri 刷新运行时快照`.
- Phase 4 Task 6 Red evidence: focused Rust runtime snapshot test failed before implementation because `clawperch_desktop::adapter_runner`, `commands::runtime_snapshot`, `runtime_error`, `serde_json`, and `tempfile` did not exist; focused frontend service/store tests failed because `createIpcRuntimeSnapshotService` did not exist and degraded valid snapshots were marked `error`.
- Phase 4 Task 6 implementation adds Rust `adapter_runner`, `CommandResponse<T>` envelope, typed `RuntimeError`, `refresh_runtime_snapshot` / `get_runtime_snapshot` Tauri commands, bounded Python sidecar invocation, exit-code mapping, schema/privacy validation, last-valid snapshot retention, frontend IPC service integration, and degraded valid snapshot stale-state behavior.
- Phase 4 Task 6 verification evidence: focused Cargo runtime snapshot tests passed with 6 tests, focused frontend runtimeSnapshot service/store tests passed with 12 tests, real packaged fixture adapter invocation passed through Rust, root `pnpm test` passed with 42 total tests, root `pnpm typecheck` passed, root `pnpm build` passed, adapter pytest passed with 10 tests, full Cargo tests passed with 6 runtime snapshot tests, Cargo Clippy passed with `-D warnings`, `pnpm validate:runtime-fixtures` passed, sensitive marker scan passed, and `git diff --check` passed.
- Remaining Phase 4 work: none; Phase 4 adapter package and Tauri local runtime service are closed for MVP scope.
- Phase 5 Task 7 code checkpoint: `577865a feat: 添加本地设置和快照持久化`.
- Phase 5 Task 7 Red evidence: Rust storage tests failed before implementation with `could not find storage in clawperch_desktop`; frontend settings tests failed before implementation because `settingsService` did not exist.
- Phase 5 Task 7 implementation adds SQLite migrations/storage, settings commands, accepted Runtime Snapshot persistence, adapter run persistence, retention cleanup, frontend `settingsService`, and persisted SettingsPanel controls.
- Phase 5 Task 7 verification evidence: focused storage tests passed with 9 tests, focused SettingsPanel/settingsService tests passed with 9 tests, root `pnpm test` passed with 51 total tests, root `pnpm typecheck`, root `pnpm build`, full `cargo test`, `cargo clippy -- -D warnings`, adapter pytest with 10 tests, `pnpm validate:runtime-fixtures`, Playwright fixture journeys with 4 tests, sensitive-marker scan, and `git diff --check` all passed.
- Remaining Phase 5 work before exit: none for MVP Task 7; source-config allowlist validation is deferred to Phase 8, and age-based retention waits for an age retention setting.
- Phase 6 Task 8 code checkpoint: `5e4b882 feat: 添加 Command Broker 安全模型`.
- Phase 6 Task 8 Red evidence: Rust broker tests failed before implementation because `clawperch_desktop::command_broker` and `SqliteStorage::command_audit_records` did not exist; frontend command tests failed because `commandService` and `CommandPreviewDialog` did not exist; CommandDock refresh callback coverage failed until command results notified the parent surface.
- Phase 6 Task 8 implementation adds Rust typed Command Broker contracts, whitelist and decision logic, Tauri `preview_command` / `execute_command` commands, command audit persistence/privacy validation, frontend `commandService`, `CommandPreviewDialog`, broker-backed `CommandDock`, and command-result-triggered Runtime Snapshot refresh.
- Phase 6 Task 8 verification evidence: focused broker tests passed with 7 tests, focused command UI/service tests passed with 11 tests, RuntimeSnapshotPanel regression passed with 1 test, root `pnpm test` passed with 60 total tests, root `pnpm typecheck`, root `pnpm build`, full `cargo test`, `cargo clippy -- -D warnings`, adapter pytest with 10 tests, `pnpm validate:runtime-fixtures`, Playwright fixture journeys with 4 tests including command preview, sensitive-marker scan over 17 files, and `git diff --check` all passed.
- Remaining Phase 6 work before exit: none for MVP Task 8; dangerous command execution remains intentionally blocked, and real-source command integration remains deferred to Phase 8.
- Next implementation step: Phase 8 “Post-MVP Real Source Integration”; start with a real-source integration spec and keep fixture mode deterministic.
