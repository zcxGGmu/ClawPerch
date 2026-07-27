# ADR 0017: Release Readiness Uses a Static Review Checklist

> Date: 2026-07-27
> Status: proposed for Phase 20 release-readiness hardening
> Owner: ClawPerch maintainers
> Review date: 2026-08-27

## Context

Phase 17 made release readiness visible in Settings, Phase 18 generated the static metadata from the safety-gate index, and Phase 19 added a sanitized history snapshot. That gives operators current status and history, but not a compact review checklist that says which evidence must be checked before treating the build as release-ready.

The next post-MVP slice must stay low risk. It must not add runtime source ingestion, command execution, scanner reach, retention behavior, CI artifact upload, raw command output retention, or raw provider payload persistence.

## Decision

Add a Phase 20 static release-readiness review checklist.

The checklist will:

- live under `docs/release/clawperch-v5-release-readiness-review.json`;
- use schema version `clawperch.release-readiness-review.v1`;
- be generated offline into the existing Settings `releaseReadiness.ts` static module;
- render in Settings as an inert `发布核对清单` section;
- record only review item ids, labels, categories, sanitized evidence command labels, and required status text;
- reuse the same blocked-scope and redaction assertions already enforced by the safety-gate index and Phase 19 history.

The checklist must not record raw command output, raw provider payloads, local paths, prompts, logs, scanner file contents, adapter stdout/stderr, full shell commands, or CI artifacts.

## Alternatives Considered

- **Use only the Phase 19 history list:** rejected because history tells what happened, not what a reviewer should check before handoff.
- **Add a runtime review workflow in Settings:** rejected because Phase 20 must stay static, read-only, and free of IPC or command-running behavior.
- **Generate CI artifacts for reviewers:** rejected because CI artifact upload remains explicitly blocked.

## Consequences

- Release readiness becomes easier to review without opening long task handoff files.
- Settings gains one more read-only static section, still compiled into the frontend.
- The generator and verifier gain an optional Phase 20 review mode.
- Future release-hardening phases that change the readiness chain must keep the review checklist synchronized.

## Verification Required Before Reversal

Changing this decision requires a new ADR/spec/plan, Red tests, and proof that the replacement keeps fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, and does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, or any runtime capability.
