# ADR 0030: Release Evidence Drill Script

Accepted for Phase 33 planning.

## Context

Phase 32 added a static release evidence escalation matrix. Reviewers can now see which bounded response applies when a Phase 31 review stop condition appears, but there is still no checked-in rehearsal sequence that tells an operator how to walk through those escalation rows during a release-readiness dry run.

The next post-MVP slice must stay low risk. It must not extend runtime source ingestion, command execution, scanner reach, retention behavior, export behavior, archive creation, CI artifact upload, external-link behavior, local file-open behavior, review-state persistence, raw command output retention, or raw provider payload persistence.

## Decision

Add a Phase 33 static release evidence drill script.

The drill script will:

- live under `docs/release/clawperch-v5-release-evidence-drill-script.json`;
- use schema version `clawperch.release-evidence-drill-script.v1`;
- be generated from `docs/release/clawperch-v5-safety-gate-index.json` and `docs/release/clawperch-v5-release-evidence-escalation-matrix.json`;
- map each drill item to one Phase 32 escalation matrix item id;
- store only sanitized labels, numeric drill order, static drill cue text, expected outcome text, and existing `pnpm verify:*` gate labels;
- require the Phase 32 escalation matrix before it can be included.

The drill script must not add buttons, run gates, execute scripts, export files, create archives, upload artifacts, open external links, open local files, persist drill progress, persist review state, read runtime sources, store raw command output, store raw provider payloads, persist local paths, persist prompts, persist logs, retain scanner file contents, or keep adapter stdout/stderr.

## Alternatives Considered

- **Leave release drills implicit in the escalation matrix:** rejected because escalation rows explain what to do after a stop condition, not how to rehearse the full bounded review path.
- **Add interactive drill progress tracking:** rejected because progress tracking would introduce review-state persistence beyond this low-risk slice.
- **Generate a dry-run report artifact:** rejected because export and archive behavior remain blocked.

## Consequences

- Operators get a compact, read-only drill script aligned to the Phase 32 escalation matrix.
- The offline generator gains one optional mode after `--include-evidence-escalation-matrix`.
- Phase 18 through Phase 32 checks remain independent from the optional Phase 33 drill script.
- Future release-hardening phases that change evidence rehearsal language must update this drill script contract and verifier.

## Change Control

Changing this decision requires a new ADR/spec/plan, Red tests, and proof that the replacement keeps fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, and does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export behavior, archive creation, external-link behavior, local file-open behavior, review-state persistence, or any runtime capability.
