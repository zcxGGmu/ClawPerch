# Runtime Snapshot Contract Versioning

`clawperch.agent-runtime-state.v2` is the V5 MVP contract shared by fixture data, frontend services, adapter output, and future persistence boundaries.

## Compatibility Rules

- Additive fields are allowed when existing required fields and semantic checks continue to pass.
- Breaking field renames, removals, or meaning changes require a future `clawperch.agent-runtime-state.v3`.
- Unknown major schema versions are rejected by `validateRuntimeSnapshot`.
- The V4.8 generated fixture is accepted as the baseline v2 fixture even though it predates V5-only `mode` and `snapshotId` fields.
- When `mode` or `snapshotId` are present, the validator enforces V5 MVP semantics.

## Required Review

- Schema changes must include positive fixture coverage and negative malformed-data coverage.
- Producer changes must prove output validates before UI rendering or persistence.
- Consumer changes must import `@clawperch/runtime-contract` instead of duplicating Runtime Snapshot types.
