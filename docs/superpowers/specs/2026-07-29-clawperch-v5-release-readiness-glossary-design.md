# ClawPerch V5 Phase 27 Release Readiness Glossary Design

## 1. Goal

Add a static release readiness glossary so Settings can explain repeated release-boundary terms beside the Phase 26 troubleshooting index.

Phase 27 answers a narrow review question: "When an operator sees terms such as fixture mode, Local Scanner allowlist, Command Broker dangerous block, or raw payload redaction, what do those terms mean and which existing safe evidence command proves the boundary?"

## 2. Non-Goals

Phase 27 does not:

- add runtime source ingestion or provider reads;
- enable logs ingestion;
- enable `local-guarded` mutations;
- enable dangerous commands;
- expand Local Scanner access;
- add retention behavior beyond Phase 11;
- persist raw provider payloads or raw command output;
- upload CI artifacts;
- export files or create archives;
- run gates from the Settings UI;
- collect glossary review state;
- add external documentation links or open local files from the UI.

## 3. Current State

- `docs/release/clawperch-v5-safety-gate-index.json` records the current safety chain and blocked scopes.
- `docs/release/clawperch-v5-release-readiness-history.json` records sanitized Phase 18 through Phase 8 history.
- `docs/release/clawperch-v5-release-readiness-review.json` records the Phase 20 review checklist.
- `docs/release/clawperch-v5-release-readiness-boundary-matrix.json` records the Phase 21 boundary matrix.
- `docs/release/clawperch-v5-release-handoff-packet.json` records the Phase 22 handoff packet.
- `docs/release/clawperch-v5-release-risk-register.json` records the Phase 23 risk register.
- `docs/release/clawperch-v5-release-decision-summary.json` records the Phase 24 release decision summary.
- `docs/release/clawperch-v5-release-operator-runbook.json` records the Phase 25 operator sequence.
- `docs/release/clawperch-v5-release-troubleshooting-index.json` records the Phase 26 safe failure map.
- `scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting` generates the current full Settings release-readiness metadata.
- Phase 18 through Phase 26 checks must stay independent from Phase 27 optional metadata.

## 4. Glossary Contract

Create `docs/release/clawperch-v5-release-readiness-glossary.json`:

```json
{
  "schemaVersion": "clawperch.release-readiness-glossary.v1",
  "generatedFrom": [
    "docs/release/clawperch-v5-safety-gate-index.json",
    "docs/release/clawperch-v5-release-readiness-history.json",
    "docs/release/clawperch-v5-release-readiness-review.json",
    "docs/release/clawperch-v5-release-readiness-boundary-matrix.json",
    "docs/release/clawperch-v5-release-handoff-packet.json",
    "docs/release/clawperch-v5-release-risk-register.json",
    "docs/release/clawperch-v5-release-decision-summary.json",
    "docs/release/clawperch-v5-release-operator-runbook.json",
    "docs/release/clawperch-v5-release-troubleshooting-index.json"
  ],
  "updatedAt": "2026-07-29",
  "items": [
    {
      "id": "fixture-mode",
      "term": "Fixture mode",
      "meaning": "The deterministic default runtime path that uses checked-in fixture snapshots instead of live provider reads.",
      "safeUse": "Use it as the baseline review mode unless a future ADR explicitly approves broader runtime access.",
      "evidenceCommand": "pnpm verify:phase8-release-gate"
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

The final implementation uses seven ordered glossary items:

1. `fixture-mode` explains deterministic fixture mode.
2. `local-readonly-provider` explains disabled-by-default real provider reads.
3. `local-scanner-allowlist` explains allowlist-only Local Scanner behavior.
4. `command-broker-dangerous-block` explains dangerous command blocking.
5. `raw-payload-redaction` explains raw payload, prompt, log, path, and scanner-content redaction.
6. `static-release-metadata` explains checked-in generated Settings metadata.
7. `handoff-freshness` explains startup and status handoff freshness.

Each item stores only a term, sanitized meaning text, safe-use guidance, and a `pnpm verify:*` evidence command label.

## 5. Settings Metadata Contract

Extend generated `releaseReadiness.ts` with:

- `glossarySchemaVersion`;
- `glossaryUpdatedAt`;
- `glossaryCountLabel`;
- `glossaryItems`.

Each `glossaryItems` entry contains:

- `id`;
- `term`;
- `meaning`;
- `safeUse`;
- `evidenceCommand`.

Settings renders a read-only section labeled `发布术语表` inside the existing `发布就绪` panel. It must not add buttons, IPC calls, runtime file reads, shell execution, file export, archive creation, upload behavior, retention changes, external links, or gate-running actions.

## 6. Verification Gate

Add `scripts/verify_phase27_release_readiness_glossary.py` and root script `pnpm verify:phase27-release-readiness-glossary-gate`.

The verifier must:

1. require ADR 0024, this spec, the implementation plan, glossary JSON, generator, generated metadata, tests, README, task docs, Phase 26 verifier, Phase 25 verifier, Phase 24 verifier, Phase 23 verifier, Phase 22 verifier, Phase 21 verifier, Phase 20 verifier, Phase 19 verifier, and Phase 18 verifier;
2. validate glossary schema version, item order, required ids, term text, meaning text, safe-use text, `pnpm verify:*` evidence command labels, blocked scopes, and redaction flags;
3. reject forbidden raw markers such as private paths, raw provider payloads, prompts, logs, scanner contents, adapter stdout/stderr, secrets, CI artifact upload, file export, archive creation, and external-link behavior;
4. run the Phase 27 focused frontend tests;
5. run the generator `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --check`;
6. run upstream `pnpm verify:phase26-release-troubleshooting-index-gate`;
7. run `git diff --check`;
8. confirm Phase 18 through Phase 26 gates do not depend on Phase 27.

## 7. Red Test Requirements

Before implementation:

- `releaseReadiness.test.ts` must expect `glossarySchemaVersion`, `glossaryCountLabel`, and ordered glossary item ids.
- `SettingsPanel.test.tsx` must expect `发布术语表`, representative glossary terms, and no `导出术语表` or `运行术语门禁` action.
- `scripts/tests/test_phase27_release_readiness_glossary.py` must call the future Phase 27 verifier.

Expected Red result: frontend tests fail because generated glossary fields and UI are missing, and pytest fails because `scripts/verify_phase27_release_readiness_glossary.py` does not exist.

## 8. Self-Review

- Scope is static metadata, docs, and verification only.
- No Tauri command, source provider, Command Broker, scanner, retention, CI artifact, export, archive, external-link, or runtime behavior changes are required.
- The glossary stores sanitized terms, meanings, safe-use text, and `pnpm verify:*` command labels only.
- Phase 27 depends on Phase 26, but Phase 18 through Phase 26 must not depend on Phase 27.
