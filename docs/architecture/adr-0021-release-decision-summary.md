# ADR 0021: Release Readiness Includes a Static Decision Summary

> Date: 2026-07-28
> Status: proposed for Phase 24 release-readiness hardening
> Owner: ClawPerch maintainers
> Review date: 2026-08-28

## Context

Phase 17 through Phase 23 made release readiness visible through static Settings metadata: safety gate summary, offline sync provenance, sanitized history, review checklist, boundary matrix, handoff packet, and risk register. Operators can now see the evidence chain and known risks, but the final release decision is still implicit across release notes, QA, handoff, and risk docs.

The next post-MVP slice must remain low risk. It must not extend runtime source ingestion, command execution, scanner reach, retention behavior, export behavior, CI artifact upload, raw command output retention, or raw provider payload persistence.

## Decision

Add a Phase 24 static release decision summary.

The decision summary will:

- live under `docs/release/clawperch-v5-release-decision-summary.json`;
- use schema version `clawperch.release-decision-summary.v1`;
- be generated offline into the existing Settings `releaseReadiness.ts` static module;
- render in Settings as an inert `发布决策摘要` section;
- list only decision ids, labels, sanitized status text, rationale text, and `pnpm verify:*` evidence command labels;
- require Phase 23 risk metadata before it can be included.

The decision summary must not export files, create archives, upload artifacts, run gates from Settings, read runtime sources, store raw command output, store raw provider payloads, persist local paths, persist prompts, persist logs, retain scanner file contents, or keep adapter stdout/stderr.

## Alternatives Considered

- **Leave the decision in release notes only:** rejected because release notes are narrative and do not provide a compact decision-to-evidence map in Settings.
- **Add an interactive go/no-go workflow:** rejected because Phase 24 must stay static, offline, and read-only.
- **Generate a signed release report artifact:** rejected because export, archive creation, and CI artifact behavior remain blocked.

## Consequences

- Operators get a compact final decision summary next to the risk register and handoff packet.
- The offline generator gains one optional mode after `--include-risk`.
- Phase 18 through Phase 23 checks remain independent from the optional Phase 24 decision summary.
- Future release-hardening phases that change the decision posture must update the decision summary contract and verifier.

## Verification Required Before Reversal

Changing this decision requires a new ADR/spec/plan, Red tests, and proof that the replacement keeps fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, and does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export behavior, archive creation, or any runtime capability.
