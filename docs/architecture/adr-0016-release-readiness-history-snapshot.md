# ADR 0016: Release Readiness Uses a Sanitized History Snapshot

## Status

Accepted.

## Context

Phase 16 created a checked-in safety-gate index, Phase 17 rendered a read-only Settings release-readiness panel, and Phase 18 generated that panel metadata from the index. The panel now proves the current gate chain is synchronized, but it does not preserve a compact, auditable history of which release-hardening phases produced the current readiness state.

The next post-MVP slice must stay low risk. It must not add runtime source ingestion, command execution, scanner reach, retention behavior, CI artifact upload, or raw payload persistence.

## Decision

Add a Phase 19 sanitized release-readiness history snapshot generated offline from the existing safety-gate index and static checkpoint metadata.

The history snapshot will:

- live under `docs/release/clawperch-v5-release-readiness-history.json`;
- use schema version `clawperch.release-readiness-history.v1`;
- record phase id, label, category, checkpoint label, gate command, and sanitized status only;
- include the same blocked-scope and redaction assertions already enforced by the safety-gate index;
- be consumed by the existing Phase 18 metadata generator so Settings can render a read-only history summary.

The snapshot must not record raw command output, raw provider payloads, local paths, prompts, logs, scanner file contents, adapter stdout/stderr, full commands beyond existing `pnpm verify:*` script labels, or CI artifacts.

## Alternatives Considered

- **Render history directly from `tasks/todo.md`:** rejected because task logs are long-form handoff prose and easier to drift than a small checked-in JSON contract.
- **Store history in SQLite:** rejected because Phase 19 is release metadata only and must not introduce runtime persistence behavior.
- **Upload release-gate artifacts from CI:** rejected because CI artifact upload remains explicitly blocked.

## Consequences

- Release readiness becomes easier to audit from Settings without opening long task handoff files.
- Phase 19 remains static metadata and verification hardening only.
- Future phases that update the safety chain must update both the current index and the sanitized history snapshot, with a verifier catching drift.

## Verification Required Before Reversal

Changing this decision requires new ADR/spec/plan artifacts, Red tests, and explicit proof that the replacement still blocks logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, and CI artifact upload.
