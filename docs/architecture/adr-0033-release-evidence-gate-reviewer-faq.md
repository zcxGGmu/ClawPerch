# ADR 0033: Release Evidence Gate Reviewer FAQ

Accepted for Phase 36 planning.

## Context

Phase 35 added a static release evidence gate failure triage guide. Reviewers can now see a sanitized symptom, first safe check, escalation cue, and blocked response for each gate dependency failure. The repository still lacks a compact checked-in FAQ that explains the reviewer questions behind those triage rows without turning them into runtime actions or persisted failure state.

The next post-MVP slice must stay low risk. It must not extend runtime source ingestion, command execution, scanner reach, retention behavior, export behavior, archive creation, CI artifact upload, external-link behavior, local file-open behavior, review-state persistence, drill-progress persistence, dependency-state persistence, failure-state persistence, raw command output retention, or raw provider payload persistence.

## Decision

Add a Phase 36 static release evidence gate reviewer FAQ.

The reviewer FAQ will:

- live under `docs/release/clawperch-v5-release-evidence-gate-reviewer-faq.json`;
- use schema version `clawperch.release-evidence-gate-reviewer-faq.v1`;
- be generated from `docs/release/clawperch-v5-safety-gate-index.json` and `docs/release/clawperch-v5-release-evidence-gate-failure-triage.json`;
- map each FAQ item to one Phase 35 gate failure triage item id;
- store only sanitized labels, numeric FAQ order, reviewer question text, reviewer answer text, safe evidence cue text, blocked action text, and `pnpm verify:*` evidence command labels;
- require the Phase 35 failure triage guide before it can be included.

The FAQ must not add buttons, run gates, execute scripts, export files, create archives, upload artifacts, open external links, open local files, persist FAQ answers, persist failure state, persist dependency state, persist drill progress, persist review state, read runtime sources, store raw command output, store raw provider payloads, persist local paths, persist prompts, persist logs, retain scanner file contents, or keep adapter stdout/stderr.

## Alternatives Considered

- **Leave reviewer questions implicit in triage text:** rejected because future release reviews need the same bounded question/answer vocabulary across all six evidence surfaces.
- **Add clickable FAQ links or local-file references:** rejected because external-link and local file-open behavior remain blocked.
- **Store answered FAQ state in Settings:** rejected because review-state, drill-progress, dependency-state, and failure-state persistence remain out of scope.

## Consequences

- Operators get a read-only FAQ aligned to the Phase 35 triage rows.
- The offline generator gains one optional mode after `--include-evidence-gate-failure-triage`.
- Phase 18 through Phase 35 checks remain independent from the optional Phase 36 FAQ.
- Future release-hardening phases that change reviewer question language must update this FAQ contract and verifier.

## Change Control

Changing this decision requires a new ADR/spec/plan, Red tests, and proof that the replacement keeps fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, and does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export behavior, archive creation, external-link behavior, local file-open behavior, review-state persistence, drill-progress persistence, dependency-state persistence, failure-state persistence, or any runtime capability.
