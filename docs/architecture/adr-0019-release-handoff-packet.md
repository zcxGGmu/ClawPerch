# ADR 0019: Release Readiness Includes a Static Handoff Packet

> Date: 2026-07-28
> Status: proposed for Phase 22 release-readiness hardening
> Owner: ClawPerch maintainers
> Review date: 2026-08-28

## Context

Phase 17 through Phase 21 made release readiness visible through static Settings metadata: safety gate summary, offline sync provenance, sanitized history, review checklist, and boundary matrix. Operators can now see whether the build stays inside the approved safety envelope, but they still need a compact handoff packet that lists which checked-in documents and metadata artifacts should be reviewed before a post-MVP handoff or restart.

The next slice must remain low risk. It must not extend runtime source ingestion, command execution, scanner reach, retention behavior, CI artifact upload, raw command output retention, or raw provider payload persistence.

## Decision

Add a Phase 22 static release handoff packet.

The packet will:

- live under `docs/release/clawperch-v5-release-handoff-packet.json`;
- use schema version `clawperch.release-handoff-packet.v1`;
- be generated offline into the existing Settings `releaseReadiness.ts` static module;
- render in Settings as an inert `发布交接包` section;
- list only checked-in artifact paths, safe labels, sanitized review focus text, and `pnpm verify:*` evidence command labels;
- require Phase 21 boundary metadata before it can be included.

The packet must not export files, upload artifacts, run gates from Settings, read runtime sources, store raw command output, store raw provider payloads, persist local paths, persist prompts, persist logs, retain scanner file contents, or keep adapter stdout/stderr.

## Alternatives Considered

- **Rely on `tasks/next-startup-prompt.md` only:** rejected because it is a restart prompt, not a release handoff artifact index.
- **Generate a zip or CI artifact:** rejected because CI artifact upload and export behavior remain blocked.
- **Add a runtime handoff inspector:** rejected because Phase 22 must stay static, offline, and read-only.

## Consequences

- Operators get a compact checklist of checked-in handoff artifacts beside the existing release-readiness metadata.
- The offline generator gains one optional mode after `--include-boundary`.
- Phase 18 through Phase 21 checks remain independent from the optional Phase 22 packet.
- Future release-hardening phases that add release artifacts must update the packet contract and verifier.

## Verification Required Before Reversal

Changing this decision requires a new ADR/spec/plan, Red tests, and proof that the replacement keeps fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, and does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export behavior, or any runtime capability.
