# ClawPerch V5 Phase 22 Release Handoff Packet Design

## 1. Goal

Add a static release handoff packet so Settings can show which checked-in artifacts an operator should review before handing off the post-MVP build or restarting development.

Phase 22 answers a narrow review question: "Which checked-in artifacts make up the current release handoff packet, and which safe gate proves each artifact is still current?"

## 2. Non-Goals

Phase 22 does not:

- add runtime source ingestion or provider reads;
- enable logs ingestion;
- enable `local-guarded` mutations;
- enable dangerous commands;
- expand Local Scanner access;
- add retention behavior beyond Phase 11;
- persist raw provider payloads or raw command output;
- upload CI artifacts;
- export files or create archives;
- run gates from the Settings UI.

## 3. Current State

- `docs/release/clawperch-v5-mvp-release-notes.md` records the original local MVP release notes.
- `docs/release/clawperch-v5-mvp-qa.md` records the manual QA checklist.
- `docs/release/clawperch-v5-safety-gate-index.json` records the current safety chain and blocked scopes.
- `docs/release/clawperch-v5-release-readiness-history.json` records sanitized Phase 18 through Phase 8 history.
- `docs/release/clawperch-v5-release-readiness-review.json` records the Phase 20 review checklist.
- `docs/release/clawperch-v5-release-readiness-boundary-matrix.json` records the Phase 21 boundary matrix.
- `tasks/next-startup-prompt.md` records the current restart prompt.
- `scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary` generates the current full Settings release-readiness metadata.
- Phase 18, Phase 19, Phase 20, and Phase 21 checks must stay independent from Phase 22 optional metadata.

## 4. Handoff Packet Contract

Create `docs/release/clawperch-v5-release-handoff-packet.json`:

```json
{
  "schemaVersion": "clawperch.release-handoff-packet.v1",
  "generatedFrom": [
    "docs/release/clawperch-v5-safety-gate-index.json",
    "docs/release/clawperch-v5-release-readiness-history.json",
    "docs/release/clawperch-v5-release-readiness-review.json",
    "docs/release/clawperch-v5-release-readiness-boundary-matrix.json",
    "docs/release/clawperch-v5-mvp-release-notes.md",
    "docs/release/clawperch-v5-mvp-qa.md",
    "tasks/next-startup-prompt.md"
  ],
  "updatedAt": "2026-07-28",
  "items": [
    {
      "id": "release-notes",
      "label": "Release notes",
      "artifactPath": "docs/release/clawperch-v5-mvp-release-notes.md",
      "evidenceCommand": "pnpm verify:v5-release",
      "reviewFocus": "release scope and known limitations"
    }
  ],
  "blockedScopes": {
    "logsIngestion": "blocked",
    "localGuardedMutations": "blocked",
    "dangerousCommands": "blocked",
    "broadScannerAccess": "blocked",
    "newRetentionBehavior": "blocked",
    "rawProviderPayloadPersistence": "blocked",
    "rawCommandOutputRetention": "blocked",
    "ciArtifactUpload": "blocked"
  },
  "redaction": {
    "rawCommandOutputRetained": false,
    "rawProviderPayloadRetained": false,
    "localPathsRetained": false,
    "promptsRetained": false,
    "logsRetained": false,
    "adapterStdoutStderrRetained": false,
    "scannerFileContentsRetained": false
  }
}
```

The final implementation uses seven handoff items:

1. `release-notes` points to the release notes.
2. `manual-qa-checklist` points to the manual QA checklist.
3. `safety-gate-index` points to the safety-gate index.
4. `release-history` points to the release-readiness history.
5. `release-review-checklist` points to the release-readiness review checklist.
6. `boundary-matrix` points to the release-readiness boundary matrix.
7. `startup-handoff` points to the next-startup prompt.

Each item stores only repository-relative checked-in paths, safe labels, safe review focus text, and `pnpm verify:*` evidence command labels.

## 5. Settings Metadata Contract

Extend generated `releaseReadiness.ts` with:

- `handoffSchemaVersion`;
- `handoffUpdatedAt`;
- `handoffCountLabel`;
- `handoffItems`.

Each `handoffItems` entry contains:

- `id`;
- `label`;
- `artifactPath`;
- `evidenceCommand`;
- `reviewFocus`.

Settings renders a read-only section labeled `发布交接包` inside the existing `发布就绪` panel. It must not add buttons, IPC calls, runtime file reads, shell execution, file export, archive creation, upload behavior, or gate-running actions.

## 6. Verification Gate

Add `scripts/verify_phase22_release_handoff_packet.py` and root script `pnpm verify:phase22-release-handoff-packet-gate`.

The verifier must:

1. require ADR 0019, this spec, the implementation plan, handoff packet JSON, generator, generated metadata, tests, README, task docs, Phase 21 verifier, Phase 20 verifier, Phase 19 verifier, and Phase 18 verifier;
2. validate packet schema version, item order, required item ids, repository-relative artifact paths, `pnpm verify:*` evidence command labels, blocked scopes, and redaction flags;
3. reject forbidden raw markers such as private paths, raw provider payloads, prompts, logs, scanner contents, adapter stdout/stderr, secrets, CI artifact upload, file export, and archive creation;
4. run the Phase 22 focused frontend tests;
5. run the generator `--include-history --include-review --include-boundary --include-handoff --check`;
6. run upstream `pnpm verify:phase21-release-boundary-matrix-gate`;
7. run `git diff --check`;
8. confirm Phase 18, Phase 19, Phase 20, and Phase 21 gates do not depend on Phase 22.

## 7. Red Test Requirements

Before implementation:

- `releaseReadiness.test.ts` must expect `handoffSchemaVersion`, `handoffCountLabel`, and ordered handoff item ids.
- `SettingsPanel.test.tsx` must expect `发布交接包`, representative handoff labels, and no `导出交接包` action.
- `scripts/tests/test_phase22_release_handoff_packet.py` must call the future Phase 22 verifier.

Expected Red result: frontend tests fail because generated handoff fields and UI are missing, and pytest fails because `scripts/verify_phase22_release_handoff_packet.py` does not exist.

## 8. Self-Review

- Scope is static metadata, docs, and verification only.
- No Tauri command, source provider, Command Broker, scanner, retention, CI artifact, export, archive, or runtime behavior changes are required.
- The packet stores sanitized labels, repository-relative checked-in paths, review focus text, and `pnpm verify:*` command labels only.
- Phase 22 depends on Phase 21, but Phase 18, Phase 19, Phase 20, and Phase 21 must not depend on Phase 22.
