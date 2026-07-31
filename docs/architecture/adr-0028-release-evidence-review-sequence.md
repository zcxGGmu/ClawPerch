# ADR 0028: Release Evidence Uses a Static Review Sequence

## Status

Accepted for Phase 31 planning.

## Context

Phase 30 introduced a static release evidence acceptance checklist. Reviewers can now see acceptance criteria and stop-review triggers for each coverage row, but the repository still does not show the safest order for reviewing those rows. Without a checked-in review sequence, a future operator may start with handoff or artifact evidence before confirming the runtime, scanner, command, and privacy boundaries that should gate the rest of the review.

The next post-MVP slice must stay low risk. It must not extend runtime source ingestion, command execution, scanner reach, retention behavior, export behavior, archive creation, CI artifact upload, external-link behavior, local file-open behavior, review-state persistence, raw command output retention, or raw provider payload persistence.

## Decision

Add a Phase 31 static release evidence review sequence.

The review sequence will:

- live under `docs/release/clawperch-v5-release-evidence-review-sequence.json`;
- use schema version `clawperch.release-evidence-review-sequence.v1`;
- be generated offline into the existing Settings `releaseReadiness.ts` static module;
- render an inert `发布证据评审顺序` section in Settings;
- map each sequence item to one Phase 30 acceptance checklist item id;
- store only sanitized labels, numeric review order, safe review action text, stop condition text, and existing `pnpm verify:*` gate labels;
- require the Phase 30 acceptance checklist before it can be included.

The sequence must not add buttons, execute gates, export files, create archives, upload artifacts, open external links, read local files from the UI, read runtime sources, store raw command output, store raw provider payloads, persist local paths, persist prompts, persist logs, retain scanner file contents, keep adapter stdout/stderr, or persist review state.

## Alternatives Considered

- **Leave order implicit in the acceptance checklist:** rejected because the checklist defines criteria, not review ordering.
- **Add interactive review progress:** rejected because recording progress would introduce review-state persistence beyond this low-risk slice.
- **Generate a review report artifact:** rejected because export and archive behavior remain blocked.

## Consequences

- Operators get a compact, read-only sequence aligned to the Phase 30 acceptance checklist.
- The offline generator gains one optional mode after `--include-acceptance-checklist`.
- Phase 18 through Phase 30 checks remain independent from the optional Phase 31 review sequence.
- Future release-hardening phases that change evidence review ordering must update this sequence contract and verifier.

## Reversal

Changing this decision requires a new ADR/spec/plan, Red tests, and proof that the replacement keeps fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, and does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export behavior, archive creation, external-link behavior, local file-open behavior, review-state persistence, or any runtime capability.
