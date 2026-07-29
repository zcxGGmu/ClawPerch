# ADR 0026: Release Evidence Coverage Matrix

## Status

Accepted for Phase 29 planning.

## Context

Phase 17 through Phase 28 made ClawPerch V5 release readiness visible as static Settings metadata: safety gates, generated provenance, history, review checklist, boundary matrix, handoff packet, risk register, decision summary, operator runbook, troubleshooting index, glossary, and evidence catalog. The evidence catalog lists safe evidence surfaces, but reviewers still need a compact way to see which evidence covers each blocked release boundary.

The next post-MVP slice must stay low risk. It must not extend runtime source ingestion, command execution, scanner reach, retention behavior, export behavior, archive creation, CI artifact upload, external-link behavior, local file-open behavior, raw command output retention, or raw provider payload persistence.

## Decision

Add a Phase 29 static release evidence coverage matrix.

The coverage matrix will:

- live under `docs/release/clawperch-v5-release-evidence-coverage-matrix.json`;
- use schema version `clawperch.release-evidence-coverage-matrix.v1`;
- be generated offline into the existing Settings `releaseReadiness.ts` static module;
- render an inert `发布证据覆盖矩阵` section in Settings;
- map only sanitized coverage labels, blocked-scope group labels, evidence catalog item ids, existing `pnpm verify:*` gate labels, and reviewer check text;
- require the Phase 28 evidence catalog before it can be included.

The matrix must not add buttons, execute gates, export files, create archives, upload artifacts, open external links, read local files from the UI, read runtime sources, store raw command output, store raw provider payloads, persist local paths, persist prompts, persist logs, retain scanner file contents, or keep adapter stdout/stderr.

## Alternatives Considered

- **Leave coverage implicit in the evidence catalog:** rejected because reviewers would need to mentally map each evidence item back to blocked scopes and gates.
- **Add clickable evidence or gate actions:** rejected because external-link, local file-open, and gate-running behavior remain blocked for this low-risk slice.
- **Generate a coverage report artifact:** rejected because export and archive behavior remain blocked.

## Consequences

- Operators get a compact, read-only map from blocked release boundaries to safe evidence labels.
- The offline generator gains one optional mode after `--include-evidence-catalog`.
- Phase 18 through Phase 28 checks remain independent from the optional Phase 29 coverage matrix.
- Future release-hardening phases that change evidence coverage must update the matrix contract and verifier.

## Reversal

Changing this decision requires a new ADR/spec/plan, Red tests, and proof that the replacement keeps fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, and does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export behavior, archive creation, external-link behavior, local file-open behavior, or any runtime capability.
