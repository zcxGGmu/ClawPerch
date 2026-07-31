# ADR 0024: Release Readiness Includes a Static Glossary

> Date: 2026-07-29
> Status: proposed for Phase 27 release-readiness hardening
> Owner: ClawPerch maintainers
> Review date: 2026-08-29

## Context

Phase 17 through Phase 26 made ClawPerch V5 release readiness visible as static Settings metadata: safety gates, generated provenance, history, review checklist, boundary matrix, handoff packet, risk register, decision summary, operator runbook, and troubleshooting index. Operators can now see what to review and where to start when gates fail, but the repeated boundary terms still require cross-reading ADRs, specs, README sections, and gate metadata.

The next post-MVP slice must stay low risk. It must not extend runtime source ingestion, command execution, scanner reach, retention behavior, export behavior, archive creation, CI artifact upload, raw command output retention, or raw provider payload persistence.

## Decision

Add a Phase 27 static release readiness glossary.

The glossary will:

- live under `docs/release/clawperch-v5-release-readiness-glossary.json`;
- use schema version `clawperch.release-readiness-glossary.v1`;
- be generated offline into the existing Settings `releaseReadiness.ts` static module;
- render in Settings as an inert `发布术语表` section;
- list only term ids, terms, sanitized meanings, safe-use guidance, and `pnpm verify:*` evidence command labels;
- require the Phase 26 troubleshooting index before it can be included.

The glossary must not add buttons, execute gates, export files, create archives, upload artifacts, read runtime sources, store raw command output, store raw provider payloads, persist local paths, persist prompts, persist logs, retain scanner file contents, or keep adapter stdout/stderr.

## Alternatives Considered

- **Leave terminology spread across ADRs and README:** rejected because Settings is now the release-readiness review surface and should explain high-risk boundary terms in place.
- **Add interactive help or links that run checks:** rejected because Phase 27 must stay static, offline, and read-only.
- **Generate a downloadable glossary:** rejected because export and archive behavior remain blocked.

## Consequences

- Operators get a compact glossary beside the troubleshooting index without launching any checks from the UI.
- The offline generator gains one optional mode after `--include-troubleshooting`.
- Phase 18 through Phase 26 checks remain independent from the optional Phase 27 glossary.
- Future release-hardening phases that rename boundary terms must update the glossary contract and verifier.

## Verification Required Before Reversal

Changing this decision requires a new ADR/spec/plan, Red tests, and proof that the replacement keeps fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, and does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export behavior, archive creation, or any runtime capability.
