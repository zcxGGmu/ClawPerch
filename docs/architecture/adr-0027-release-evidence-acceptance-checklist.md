# ADR 0027: Release Evidence Uses a Static Acceptance Checklist

## Status

Accepted for Phase 30 planning.

## Context

Phase 28 introduced a sanitized release evidence catalog, and Phase 29 mapped those evidence entries to blocked release boundaries through a static coverage matrix. Reviewers can now see which evidence surfaces cover each boundary, but the repository still lacks a compact checked-in answer to the next review question: what must be true before each coverage row is accepted, and what should cause a reviewer to stop the release review?

The next post-MVP slice must stay low risk. It must not extend runtime source ingestion, command execution, scanner reach, retention behavior, export behavior, archive creation, CI artifact upload, external-link behavior, local file-open behavior, raw command output retention, or raw provider payload persistence.

## Decision

Add a Phase 30 static release evidence acceptance checklist.

The acceptance checklist will:

- live under `docs/release/clawperch-v5-release-evidence-acceptance-checklist.json`;
- use schema version `clawperch.release-evidence-acceptance-checklist.v1`;
- be generated offline into the existing Settings `releaseReadiness.ts` static module;
- render an inert `发布证据验收清单` section in Settings;
- map each acceptance item to one Phase 29 coverage matrix item id;
- store only sanitized labels, acceptance criteria, rejection triggers, and existing `pnpm verify:*` gate labels;
- require the Phase 29 coverage matrix before it can be included.

The checklist must not add buttons, execute gates, export files, create archives, upload artifacts, open external links, read local files from the UI, read runtime sources, store raw command output, store raw provider payloads, persist local paths, persist prompts, persist logs, retain scanner file contents, or keep adapter stdout/stderr.

## Alternatives Considered

- **Leave acceptance implicit in reviewer prose:** rejected because reviewers would still need to infer pass/fail criteria from multiple release documents.
- **Add interactive review state:** rejected because collecting acceptance state would introduce persistence and workflow behavior beyond this low-risk slice.
- **Generate an acceptance report artifact:** rejected because export and archive behavior remain blocked.

## Consequences

- Operators get a compact, read-only acceptance checklist aligned to the Phase 29 coverage matrix.
- The offline generator gains one optional mode after `--include-coverage-matrix`.
- Phase 18 through Phase 29 checks remain independent from the optional Phase 30 acceptance checklist.
- Future release-hardening phases that change evidence acceptance criteria must update this checklist contract and verifier.

## Reversal

Changing this decision requires a new ADR/spec/plan, Red tests, and proof that the replacement keeps fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, and does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export behavior, archive creation, external-link behavior, local file-open behavior, or any runtime capability.
