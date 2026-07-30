# ADR 0034: Release Evidence Glossary Crosswalk

Accepted for Phase 37 planning.

## Context

Phase 27 added a static release-readiness glossary, and Phase 28 added a static release evidence catalog. Reviewers can read each artifact independently, but the repository still lacks a compact checked-in crosswalk that maps the approved glossary terms to the exact evidence surfaces that prove each term remains bounded.

The next post-MVP slice must stay low risk and must not continue the Phase 36 reviewer FAQ chain. It must not extend runtime source ingestion, command execution, scanner reach, retention behavior, export behavior, archive creation, CI artifact upload, external-link behavior, local file-open behavior, FAQ-state persistence, review-state persistence, drill-progress persistence, dependency-state persistence, failure-state persistence, raw command output retention, or raw provider payload persistence.

## Decision

Add a Phase 37 static release evidence glossary crosswalk.

The glossary crosswalk will:

- live under `docs/release/clawperch-v5-release-evidence-glossary-crosswalk.json`;
- use schema version `clawperch.release-evidence-glossary-crosswalk.v1`;
- be generated from `docs/release/clawperch-v5-safety-gate-index.json`, `docs/release/clawperch-v5-release-readiness-glossary.json`, and `docs/release/clawperch-v5-release-evidence-catalog.json`;
- map each crosswalk item to one existing glossary term id and one existing evidence catalog item id;
- store only sanitized labels, numeric crosswalk order, safe interpretation text, evidence surface text, blocked misread text, and `pnpm verify:*` evidence command labels;
- require the Phase 27 glossary and Phase 28 evidence catalog before it can be included.

The crosswalk must not add buttons, run gates, execute scripts, export files, create archives, upload artifacts, open external links, open local files, persist FAQ answers, persist review state, persist failure state, persist dependency state, persist drill progress, read runtime sources, store raw command output, store raw provider payloads, persist local paths, persist prompts, persist logs, retain scanner file contents, or keep adapter stdout/stderr.

## Alternatives Considered

- **Leave the glossary and evidence catalog separate:** rejected because release reviewers need a consistent term-to-evidence interpretation without rereading multiple sections.
- **Add clickable evidence links:** rejected because external-link and local file-open behavior remain blocked.
- **Track reviewer acknowledgement state:** rejected because review-state, FAQ-state, drill-progress, dependency-state, and failure-state persistence remain out of scope.

## Consequences

- Operators get a read-only crosswalk aligned to existing Phase 27 and Phase 28 metadata.
- The offline generator gains one optional mode after `--include-evidence-catalog`.
- Phase 18 through Phase 28 checks remain independent from the optional Phase 37 crosswalk.
- Phase 29 through Phase 36 checks must not depend on the optional Phase 37 crosswalk.
- Future release-hardening phases that change glossary or evidence catalog language must update this crosswalk contract and verifier.

## Change Control

Changing this decision requires a new ADR/spec/plan, Red tests, and proof that the replacement keeps fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, and does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export behavior, archive creation, external-link behavior, local file-open behavior, FAQ-state persistence, review-state persistence, drill-progress persistence, dependency-state persistence, failure-state persistence, or any runtime capability.
