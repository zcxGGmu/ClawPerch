# ADR 0023: Release Readiness Includes a Static Troubleshooting Index

> Date: 2026-07-28
> Status: proposed for Phase 26 release-readiness hardening
> Owner: ClawPerch maintainers
> Review date: 2026-08-28

## Context

Phase 17 through Phase 25 made ClawPerch V5 release readiness visible as static Settings metadata: safety gates, generated provenance, history, review checklist, boundary matrix, handoff packet, risk register, decision summary, and operator runbook. Operators can now see the ordered release review sequence, but common failure symptoms are still spread across README notes, gate scripts, and handoff text.

The next post-MVP slice must stay low risk. It must not extend runtime source ingestion, command execution, scanner reach, retention behavior, export behavior, archive creation, CI artifact upload, raw command output retention, or raw provider payload persistence.

## Decision

Add a Phase 26 static release troubleshooting index.

The troubleshooting index will:

- live under `docs/release/clawperch-v5-release-troubleshooting-index.json`;
- use schema version `clawperch.release-troubleshooting-index.v1`;
- be generated offline into the existing Settings `releaseReadiness.ts` static module;
- render in Settings as an inert `发布排障索引` section;
- list only issue ids, labels, sanitized symptom text, safe check text, recovery hint text, and `pnpm verify:*` evidence command labels;
- require the Phase 25 operator runbook before it can be included.

The troubleshooting index must not add buttons, execute gates, export files, create archives, upload artifacts, read runtime sources, store raw command output, store raw provider payloads, persist local paths, persist prompts, persist logs, retain scanner file contents, or keep adapter stdout/stderr.

## Alternatives Considered

- **Leave troubleshooting guidance in README only:** rejected because Settings already contains the release-readiness surface and operators should see safe failure mapping beside the operator runbook.
- **Add interactive troubleshooting actions:** rejected because Phase 26 must stay static, offline, and read-only.
- **Persist troubleshooting sessions:** rejected because retention and raw command output behavior remain blocked.

## Consequences

- Operators get a compact safe-failure map without launching any checks from the UI.
- The offline generator gains one optional mode after `--include-runbook`.
- Phase 18 through Phase 25 checks remain independent from the optional Phase 26 troubleshooting index.
- Future release-hardening phases that change troubleshooting taxonomy must update the index contract and verifier.

## Verification Required Before Reversal

Changing this decision requires a new ADR/spec/plan, Red tests, and proof that the replacement keeps fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, and does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export behavior, archive creation, or any runtime capability.
