# ADR 0018: Release Readiness Shows a Static Boundary Matrix

> Date: 2026-07-28
> Status: proposed for Phase 21 release-readiness hardening
> Owner: ClawPerch maintainers
> Review date: 2026-08-28

## Context

Phase 17 made release readiness visible in Settings, Phase 18 moved that metadata behind an offline generator, Phase 19 added sanitized history, and Phase 20 added a compact review checklist. Those views show the gate chain and reviewer evidence, but they do not present the safety boundaries as a single explicit matrix that operators can scan before deciding whether the post-MVP build is still within the approved scope.

The next post-MVP slice must stay low risk. It must not extend runtime source ingestion, command execution, scanner reach, retention behavior, CI artifact upload, raw command output retention, or raw provider payload persistence.

## Decision

Add a Phase 21 static release-readiness boundary matrix.

The matrix will:

- live under `docs/release/clawperch-v5-release-readiness-boundary-matrix.json`;
- use schema version `clawperch.release-readiness-boundary-matrix.v1`;
- be generated offline into the existing Settings `releaseReadiness.ts` static module;
- render in Settings as an inert `发布边界矩阵` section;
- record only boundary ids, labels, allowed-state text, blocked-state text, and sanitized `pnpm verify:*` evidence command labels;
- reuse the same blocked-scope and redaction assertions already enforced by the safety-gate index, history snapshot, and review checklist.

The matrix must not record raw command output, raw provider payloads, local paths, prompts, logs, scanner file contents, adapter stdout/stderr, full shell commands, or CI artifacts.

## Alternatives Considered

- **Rely on the Phase 20 review checklist only:** rejected because the checklist says what to inspect, while the boundary matrix says which capabilities remain allowed or blocked.
- **Add a runtime capability inspector in Settings:** rejected because Phase 21 must stay static, read-only, and free of IPC or command-running behavior.
- **Generate CI artifacts for the boundary matrix:** rejected because CI artifact upload remains explicitly blocked.

## Consequences

- Operators get a compact read-only boundary summary directly beside the existing release-readiness metadata.
- The existing offline generator gains one more optional mode after `--include-history --include-review`.
- Future release-hardening phases that change blocked scopes or redaction semantics must keep the boundary matrix synchronized.
- Phase 18, Phase 19, and Phase 20 checks remain independent from the optional Phase 21 boundary matrix.

## Verification Required Before Reversal

Changing this decision requires a new ADR/spec/plan, Red tests, and proof that the replacement keeps fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, and does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, or any runtime capability.
