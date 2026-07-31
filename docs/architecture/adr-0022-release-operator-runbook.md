# ADR 0022: Release Readiness Includes a Static Operator Runbook

> Date: 2026-07-28
> Status: proposed for Phase 25 release-readiness hardening
> Owner: ClawPerch maintainers
> Review date: 2026-08-28

## Context

Phase 17 through Phase 24 made ClawPerch V5 release readiness visible as static Settings metadata: safety gates, generated provenance, history, review checklist, boundary matrix, handoff packet, risk register, and decision summary. The decision summary says the current release candidate is ready for review, but the operator review sequence is still spread across README, release notes, QA, handoff, risk, and decision metadata.

The next post-MVP slice must stay low risk. It must not extend runtime source ingestion, command execution, scanner reach, retention behavior, export behavior, archive creation, CI artifact upload, raw command output retention, or raw provider payload persistence.

## Decision

Add a Phase 25 static release operator runbook.

The runbook will:

- live under `docs/release/clawperch-v5-release-operator-runbook.json`;
- use schema version `clawperch.release-operator-runbook.v1`;
- be generated offline into the existing Settings `releaseReadiness.ts` static module;
- render in Settings as an inert `发布操作手册` section;
- list only ordered step ids, labels, sanitized operator action text, expected result text, and `pnpm verify:*` evidence command labels;
- require the Phase 24 decision summary before it can be included.

The runbook must not add buttons, execute gates, export files, create archives, upload artifacts, read runtime sources, store raw command output, store raw provider payloads, persist local paths, persist prompts, persist logs, retain scanner file contents, or keep adapter stdout/stderr.

## Alternatives Considered

- **Leave the runbook in README only:** rejected because Settings already contains the release-readiness surface and operators should see the review sequence next to the evidence metadata.
- **Add an interactive release checklist:** rejected because Phase 25 must stay static, offline, and read-only.
- **Generate a downloadable release pack:** rejected because export, archive creation, and CI artifact behavior remain blocked.

## Consequences

- Operators get a compact release review sequence beside the decision summary.
- The offline generator gains one optional mode after `--include-decision`.
- Phase 18 through Phase 24 checks remain independent from the optional Phase 25 runbook.
- Future release-hardening phases that change the operator sequence must update the runbook contract and verifier.

## Verification Required Before Reversal

Changing this decision requires a new ADR/spec/plan, Red tests, and proof that the replacement keeps fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, and does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export behavior, archive creation, or any runtime capability.
