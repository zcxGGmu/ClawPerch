# ADR 0029: Release Evidence Uses a Static Escalation Matrix

## Status

Accepted for Phase 32 planning.

## Context

Phase 31 introduced a static release evidence review sequence. Reviewers can now see the safe order for reviewing Phase 30 acceptance rows, including the stop condition for each review step. The repository still does not show the sanitized escalation response when a stop condition is triggered. Without a checked-in escalation matrix, future operators may improvise follow-up steps, rerun broad commands, export evidence, or record review progress outside the bounded release-hardening path.

The next post-MVP slice must stay low risk. It must not extend runtime source ingestion, command execution, scanner reach, retention behavior, export behavior, archive creation, CI artifact upload, external-link behavior, local file-open behavior, review-state persistence, raw command output retention, or raw provider payload persistence.

## Decision

Add a Phase 32 static release evidence escalation matrix.

The escalation matrix will:

- live under `docs/release/clawperch-v5-release-evidence-escalation-matrix.json`;
- use schema version `clawperch.release-evidence-escalation-matrix.v1`;
- be generated offline into the existing Settings `releaseReadiness.ts` static module;
- render an inert `发布证据升级矩阵` section in Settings;
- map each escalation item to one Phase 31 review sequence item id;
- store only sanitized labels, numeric escalation order, safe trigger text, safe response text, and existing `pnpm verify:*` gate labels;
- require the Phase 31 review sequence before it can be included.

The matrix must not add buttons, execute gates, export files, create archives, upload artifacts, open external links, read local files from the UI, read runtime sources, store raw command output, store raw provider payloads, persist local paths, persist prompts, persist logs, retain scanner file contents, keep adapter stdout/stderr, or persist review state.

## Alternatives Considered

- **Leave escalation implicit in the Phase 31 stop conditions:** rejected because stop conditions say when to halt, not the bounded next response.
- **Add interactive escalation tickets:** rejected because tickets would introduce review-state persistence and workflow state beyond this low-risk slice.
- **Generate an escalation report artifact:** rejected because export and archive behavior remain blocked.

## Consequences

- Operators get a compact, read-only escalation matrix aligned to the Phase 31 review sequence.
- The offline generator gains one optional mode after `--include-evidence-review-sequence`.
- Phase 18 through Phase 31 checks remain independent from the optional Phase 32 escalation matrix.
- Future release-hardening phases that change stop-condition handling must update this escalation matrix contract and verifier.

## Reversal

Changing this decision requires a new ADR/spec/plan, Red tests, and proof that the replacement keeps fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, and does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export behavior, archive creation, external-link behavior, local file-open behavior, review-state persistence, or any runtime capability.
