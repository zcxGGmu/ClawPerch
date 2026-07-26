# ADR 0013: Safety Gate Index Consistency Is Release-Gated

> Date: 2026-07-26
> Status: proposed for Phase 16 release hardening
> Owner: ClawPerch maintainers
> Review date: 2026-08-26

## Context

Phase 15 added a safety handoff freshness gate so future ClawPerch work restarts from current status, branch evidence, and blocked-scope reminders. The next safe post-MVP slice should still avoid runtime, source, scanner, command, retention, and payload-persistence expansion.

The remaining low-risk drift point is the safety-gate command index itself. Gate labels now appear in `package.json`, README, task handoff docs, the Phase 12 manifest generator, and multiple Phase 13-15 verifiers. If those surfaces drift, a future worker could run a stale subset of gates before starting higher-risk work.

## Decision

Add a Phase 16 Safety Gate Index Consistency boundary.

Phase 16 introduces a checked-in, sanitized safety-gate index:

```text
docs/release/clawperch-v5-safety-gate-index.json
```

The index records only gate metadata:

- schema version `clawperch.safety-gate-index.v1`;
- ordered gate IDs from Phase 16 back through Phase 8;
- package script names;
- safe command labels;
- gate scope categories;
- local-only or CI visibility metadata;
- blocked high-risk scopes.

The index must not contain raw command output, adapter stdout/stderr, local paths, prompts, logs, scanner file contents, full commands, raw provider payloads, secrets, or artifact upload configuration.

Add a focused verifier:

```bash
pnpm verify:phase16-safety-index-gate
python3 scripts/verify_phase16_safety_gate_index.py
```

The verifier checks that the index, `package.json`, README, task handoff docs, Phase 12 manifest generator, Phase 15 handoff verifier, and existing upstream gates agree on the current safety chain. It calls the Phase 15 gate as upstream evidence and runs `git diff --check`.

## Non-Goals

Phase 16 does not add or enable:

- logs ingestion;
- `local-guarded` mutations;
- dangerous command execution;
- broad scanner access;
- new retention behavior;
- raw provider payload persistence;
- raw command output retention;
- CI artifact upload;
- runtime snapshot schema changes;
- source provider changes;
- command broker policy changes.

## Consequences

- The gate list becomes reviewable as a small JSON contract rather than scattered prose only.
- Future post-MVP slices must update the index deliberately when they add, rename, or retire a safety gate.
- The Phase 16 gate adds verifier maintenance cost but keeps the change confined to release/docs tooling.
- The Phase 15 handoff gate remains upstream; Phase 16 must not introduce a circular requirement where Phase 15 requires Phase 16.

## Verification Required Before Reversal

Revisit this ADR only if the index creates repeated false positives or duplicates more than it clarifies. A reversal must include:

- fresh evidence from Phase 16 and Phase 15 gates;
- an alternative way to prove `package.json`, README, handoff docs, and the Phase 12 manifest generator agree on safety-gate ordering;
- proof that fixture mode remains deterministic, real providers remain disabled by default, Local Scanner remains allowlist-only and metadata/summaries-only, privacy probe tests remain required, Command Broker dangerous commands remain blocked, and raw payload retention remains blocked.
