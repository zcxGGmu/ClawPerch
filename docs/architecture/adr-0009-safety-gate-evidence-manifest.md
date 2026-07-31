# ADR 0009: Safety Gate Evidence Manifest Before Riskier Post-MVP Work

> Date: 2026-07-26
> Status: proposed for Phase 12 release hardening
> Owner: ClawPerch maintainers
> Review date: 2026-08-26

## Context

Phase 8 added the read-only real-source release gate, Phase 9 added bounded diagnostic retention, Phase 10 moved safety gates into CI, and Phase 11 added count-and-age pruning for sanitized diagnostics. These gates are now strong enough to protect later post-MVP work, but their evidence is still spread across command output, task notes, CI YAML, README snippets, and handoff prompts.

Before ClawPerch considers higher-risk capabilities such as logs ingestion, `local-guarded` mutations, dangerous command execution, broader scanner access, new retention behavior, or raw provider payload persistence, maintainers need one sanitized evidence manifest that records which safety gates were run and which risky scopes remain blocked.

The manifest must not become a new debug-log store. It must summarize gate identity, command status, commit metadata, and blocked-scope policy without persisting raw command output, raw provider payloads, full paths, prompts, full commands, logs, adapter stdout/stderr, or scanner file contents.

## Decision

Add a Phase 12 safety gate evidence manifest boundary.

The repository will gain a local generator that can run selected existing gates and write a sanitized manifest under ignored local artifact directories. The manifest schema version is `clawperch.safety-gate-manifest.v1` and includes:

- repository branch and commit SHA;
- generated timestamp;
- selected gate IDs and exact safe command labels;
- pass/fail/ skipped status and duration metadata;
- blocked-scope assertions for logs ingestion, `local-guarded` mutations, dangerous commands, broad scanner access, new retention behavior, and raw provider payload persistence;
- a redaction status that confirms no raw command output or provider payload was retained.

The Phase 12 verification gate must prove:

- the generator exists and is wired from `package.json`;
- report artifacts are written only to ignored local artifact paths;
- command output is summarized, not stored;
- the blocked-scope list stays explicit;
- existing Phase 8/9/10/11 gates remain referenced as the source of truth;
- `git diff --check` remains clean.

Phase 12 does not replace Phase 8, Phase 9, Phase 10, or Phase 11 gates. It creates a normalized evidence layer above them.

## Alternatives Considered

- **Keep handoff evidence only in Markdown:** lowest effort, but every restart still requires manual reconstruction across multiple files and command outputs.
- **Persist full gate logs:** rejected because it risks retaining local paths, prompts, command fragments, logs, adapter output, and provider payloads.
- **Duplicate gate logic in the manifest generator:** rejected because Phase 8/9/10/11 scripts are already the source of truth. Phase 12 should call and summarize existing gates.
- **Wait until logs ingestion or guarded mutations:** rejected because a clean evidence manifest is more valuable before higher-risk capabilities are introduced.

## Consequences

- Release and handoff reviews get one sanitized JSON/Markdown evidence surface.
- CI and local gates remain authoritative; the manifest records their outcomes rather than reimplementing them.
- Raw outputs remain transient terminal output only and are not written to report artifacts.
- Future post-MVP capabilities that change source ingestion, scanner reach, command execution, retention, or payload persistence must update the manifest blocked-scope assertions and gate list.

## Verification Required Before Reversal

Revisit this ADR only if the manifest adds unacceptable runtime cost or duplicates gate behavior. A reversal must include:

- exact evidence showing the manifest is redundant or harmful;
- confirmation that Phase 8/9/10/11 gates still provide equivalent review evidence;
- updated release documentation and task handoff notes;
- a replacement method for proving high-risk scopes remain blocked.
