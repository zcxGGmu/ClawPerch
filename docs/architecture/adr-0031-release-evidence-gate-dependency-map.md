# ADR 0031: Release Evidence Gate Dependency Map

Accepted for Phase 34 planning.

## Context

Phase 33 added a static release evidence drill script. Reviewers can now rehearse the bounded evidence path, but the repository still lacks a compact checked-in map that shows which existing `pnpm verify:*` gates each drill row depends on and which upstream gate labels must remain independent.

The next post-MVP slice must stay low risk. It must not extend runtime source ingestion, command execution, scanner reach, retention behavior, export behavior, archive creation, CI artifact upload, external-link behavior, local file-open behavior, review-state persistence, drill-progress persistence, raw command output retention, or raw provider payload persistence.

## Decision

Add a Phase 34 static release evidence gate dependency map.

The dependency map will:

- live under `docs/release/clawperch-v5-release-evidence-gate-dependency-map.json`;
- use schema version `clawperch.release-evidence-gate-dependency-map.v1`;
- be generated from `docs/release/clawperch-v5-safety-gate-index.json` and `docs/release/clawperch-v5-release-evidence-drill-script.json`;
- map each dependency item to one Phase 33 drill script item id;
- store only sanitized labels, numeric gate order, one primary gate command label, upstream gate command labels, dependency-check text, and isolation-boundary text;
- require the Phase 33 drill script before it can be included.

The dependency map must not add buttons, run gates, execute scripts, export files, create archives, upload artifacts, open external links, open local files, persist dependency state, persist drill progress, persist review state, read runtime sources, store raw command output, store raw provider payloads, persist local paths, persist prompts, persist logs, retain scanner file contents, or keep adapter stdout/stderr.

## Alternatives Considered

- **Leave dependencies implicit in drill script commands:** rejected because the drill script lists command labels, but does not explain the dependency and independence relationship reviewers should preserve.
- **Add a clickable dependency graph:** rejected because links or local file-open behavior remain blocked.
- **Add a gate runner:** rejected because Settings must not execute gates or retain raw command output.

## Consequences

- Operators get a compact, read-only gate dependency map aligned to the Phase 33 drill script.
- The offline generator gains one optional mode after `--include-evidence-drill-script`.
- Phase 18 through Phase 33 checks remain independent from the optional Phase 34 dependency map.
- Future release-hardening phases that change evidence gate dependency language must update this dependency map contract and verifier.

## Change Control

Changing this decision requires a new ADR/spec/plan, Red tests, and proof that the replacement keeps fixture mode deterministic, real providers disabled by default, Local Scanner allowlist-only and metadata/summaries-only, privacy probe tests required, Command Broker dangerous commands blocked, `rawPayloadRetention` blocked, and does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export behavior, archive creation, external-link behavior, local file-open behavior, review-state persistence, drill-progress persistence, or any runtime capability.
