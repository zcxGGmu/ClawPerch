# ADR 0025: Release Evidence Catalog

## Status

Accepted for Phase 28 planning.

## Context

Phase 17 through Phase 27 made ClawPerch V5 release readiness visible as static Settings metadata: safety gates, generated provenance, history, review checklist, boundary matrix, handoff packet, risk register, decision summary, operator runbook, troubleshooting index, and glossary. Operators can now understand the release boundary terms, but the safe evidence entry points remain spread across gate labels, release JSON, README sections, task handoffs, and generated Settings metadata.

The next post-MVP slice must stay low risk. It must not extend runtime source ingestion, command execution, scanner reach, retention behavior, export behavior, archive creation, CI artifact upload, external-link behavior, raw command output retention, or raw provider payload persistence.

## Decision

Add a Phase 28 static release evidence catalog.

The catalog will:

- live under `docs/release/clawperch-v5-release-evidence-catalog.json`;
- use schema version `clawperch.release-evidence-catalog.v1`;
- be generated offline into the existing Settings `releaseReadiness.ts` static module;
- render an inert `发布证据目录` section in Settings;
- list only repository-relative artifact labels, sanitized review purpose text, and existing `pnpm verify:*` evidence command labels;
- require the Phase 27 glossary before it can be included.

The catalog must not add buttons, execute gates, export files, create archives, upload artifacts, open external links, read runtime sources, store raw command output, store raw provider payloads, persist local paths, persist prompts, persist logs, retain scanner file contents, or keep adapter stdout/stderr.

## Alternatives Considered

- **Leave evidence entry points only in README and gate output:** rejected because Settings is now the release-readiness review surface and should show the safe evidence map in one place.
- **Add clickable links to evidence files:** rejected because external-link and file-open behavior remain blocked for this low-risk slice.
- **Generate an evidence bundle or archive:** rejected because export and archive behavior remain blocked.

## Consequences

- Operators get a compact, read-only catalog of safe release evidence surfaces without launching any checks from the UI.
- The offline generator gains one optional mode after `--include-glossary`.
- Phase 18 through Phase 27 checks remain independent from the optional Phase 28 evidence catalog.
- Future release-hardening phases that change evidence surfaces must update the catalog contract and verifier.

## Reversal

Changing this decision requires a new ADR/spec/plan, Red tests, and proof that the replacement keeps fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, and does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export behavior, archive creation, external-link behavior, or any runtime capability.
