# ADR 0032: Release Evidence Gate Failure Triage

Accepted for Phase 35 planning.

## Context

Phase 34 added a static release evidence gate dependency map. Reviewers can now see which upstream gate labels protect each drill row, but the repository still lacks a compact checked-in triage guide that tells operators how to respond when one of those gate rows fails without expanding runtime behavior or storing any failure state.

The next post-MVP slice must stay low risk. It must not extend runtime source ingestion, command execution, scanner reach, retention behavior, export behavior, archive creation, CI artifact upload, external-link behavior, local file-open behavior, review-state persistence, drill-progress persistence, dependency-state persistence, failure-state persistence, raw command output retention, or raw provider payload persistence.

## Decision

Add a Phase 35 static release evidence gate failure triage guide.

The triage guide will:

- live under `docs/release/clawperch-v5-release-evidence-gate-failure-triage.json`;
- use schema version `clawperch.release-evidence-gate-failure-triage.v1`;
- be generated from `docs/release/clawperch-v5-safety-gate-index.json` and `docs/release/clawperch-v5-release-evidence-gate-dependency-map.json`;
- map each triage item to one Phase 34 gate dependency map item id;
- store only sanitized labels, numeric triage order, failure-symptom text, first-safe-check text, escalation-cue text, blocked-response text, and `pnpm verify:*` evidence command labels;
- require the Phase 34 dependency map before it can be included.

The triage guide must not add buttons, run gates, execute scripts, export files, create archives, upload artifacts, open external links, open local files, persist failure state, persist dependency state, persist drill progress, persist review state, read runtime sources, store raw command output, store raw provider payloads, persist local paths, persist prompts, persist logs, retain scanner file contents, or keep adapter stdout/stderr.

## Alternatives Considered

- **Leave failure handling in free-form handoff notes:** rejected because repeated release evidence reviews need the same bounded response vocabulary as the dependency map.
- **Add clickable failure actions:** rejected because gate-running, links, and local file-open behavior remain blocked.
- **Record failure state in Settings:** rejected because review-state, drill-progress, dependency-state, and failure-state persistence remain out of scope.

## Consequences

- Operators get a read-only failure triage guide aligned to the Phase 34 dependency map.
- The offline generator gains one optional mode after `--include-evidence-gate-dependency-map`.
- Phase 18 through Phase 34 checks remain independent from the optional Phase 35 triage guide.
- Future release-hardening phases that change failure triage language must update this triage contract and verifier.

## Change Control

Changing this decision requires a new ADR/spec/plan, Red tests, and proof that the replacement keeps fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, and does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export behavior, archive creation, external-link behavior, local file-open behavior, review-state persistence, drill-progress persistence, dependency-state persistence, failure-state persistence, or any runtime capability.
