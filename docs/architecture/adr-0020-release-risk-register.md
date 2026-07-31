# ADR 0020: Release Readiness Includes a Static Risk Register

> Date: 2026-07-28
> Status: proposed for Phase 23 release-readiness hardening
> Owner: ClawPerch maintainers
> Review date: 2026-08-28

## Context

Phase 17 through Phase 22 made release readiness visible through static Settings metadata: safety gate summary, offline sync provenance, sanitized history, review checklist, boundary matrix, and handoff packet. Operators can now see which gates and artifacts make up the handoff, but the remaining release risks are still scattered across release notes, handoff docs, and blocked-scope prose.

The next post-MVP slice must stay low risk. It must not extend runtime source ingestion, command execution, scanner reach, retention behavior, export behavior, CI artifact upload, raw command output retention, or raw provider payload persistence.

## Decision

Add a Phase 23 static release risk register.

The risk register will:

- live under `docs/release/clawperch-v5-release-risk-register.json`;
- use schema version `clawperch.release-risk-register.v1`;
- be generated offline into the existing Settings `releaseReadiness.ts` static module;
- render in Settings as an inert `发布风险登记` section;
- list only risk ids, labels, categories, severity labels, sanitized risk statements, mitigation text, and `pnpm verify:*` evidence command labels;
- require Phase 22 handoff metadata before it can be included.

The risk register must not export files, create archives, upload artifacts, run gates from Settings, read runtime sources, store raw command output, store raw provider payloads, persist local paths, persist prompts, persist logs, retain scanner file contents, or keep adapter stdout/stderr.

## Alternatives Considered

- **Rely on release notes only:** rejected because release notes are narrative and do not provide a compact risk-to-evidence map.
- **Add a runtime risk inspector:** rejected because Phase 23 must stay static, offline, and read-only.
- **Generate a shareable risk report artifact:** rejected because export and CI artifact behavior remain blocked.

## Consequences

- Operators get a compact list of release risks next to the handoff packet and boundary matrix.
- The offline generator gains one optional mode after `--include-handoff`.
- Phase 18 through Phase 22 checks remain independent from the optional Phase 23 risk register.
- Future release-hardening phases that change known risks must update the risk register contract and verifier.

## Verification Required Before Reversal

Changing this decision requires a new ADR/spec/plan, Red tests, and proof that the replacement keeps fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, and does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export behavior, archive creation, or any runtime capability.
