# ADR 0010: CI Runs the Latest Safety Gate Chain

> Date: 2026-07-26
> Status: proposed for Phase 13 release hardening
> Owner: ClawPerch maintainers
> Review date: 2026-08-26

## Context

Phase 10 introduced the `release-gates` GitHub Actions workflow. That workflow still reflects the Phase 10 world: pull requests and branch pushes run the Phase 9 diagnostic gate, while `main` and manual runs also run the Phase 8 read-only real-source gate.

Phase 11 and Phase 12 added newer local safety gates after the CI workflow was created:

- `pnpm verify:phase11-age-retention-gate` proves count-and-age pruning for sanitized diagnostic rows while keeping raw payload retention blocked.
- `pnpm verify:phase12-safety-manifest-gate` proves sanitized safety-gate evidence manifests can be generated without retaining raw command output, provider payloads, local paths, prompts, logs, scanner file contents, adapter stdout/stderr, or full commands.

Before ClawPerch considers higher-risk post-MVP work such as logs ingestion, `local-guarded` mutations, dangerous command execution, broader scanner access, new retention behavior, or raw provider payload persistence, CI should run the latest safety chain rather than relying on local memory.

## Decision

Add a Phase 13 CI safety-gate refresh.

The existing `release-gates` workflow remains the CI boundary, but its fast job must run the latest local safety chain:

- keep `pnpm verify:phase9-diagnostics-gate` visible for the historical diagnostic baseline and current Phase 10 verifier;
- add `pnpm verify:phase11-age-retention-gate` to prove current retention behavior in CI;
- add `pnpm verify:phase12-safety-manifest-gate` to prove sanitized evidence reporting stays valid in CI.

The heavier read-only real-source job remains scoped to `main` and manual dispatch, and continues to run `pnpm verify:phase8-release-gate` after installing Playwright Chromium dependencies.

Add a focused Phase 13 verification script that proves:

- ADR/spec/plan files exist and list the blocked high-risk scopes;
- `package.json` exposes `verify:phase13-ci-safety-refresh-gate`;
- `.github/workflows/release-gates.yml` includes Phase 9, Phase 11, Phase 12, and Phase 8 gate commands;
- the fast job orders Phase 9 before Phase 11 and Phase 11 before Phase 12;
- the Phase 8 job still installs Playwright Chromium before the Phase 8 gate;
- the workflow does not call packaged release smoke on every pull request;
- the workflow does not upload safety artifacts or raw logs;
- `git diff --check` passes.

Phase 13 does not replace the existing local gate scripts. It updates CI to call them.

## Alternatives Considered

- **Leave CI at Phase 10:** rejected because Phase 11/12 would remain local-only and future risky work could start without automated coverage of the latest safety boundaries.
- **Replace Phase 9 with Phase 11 only:** rejected for this slice because the existing Phase 10 verifier expects the Phase 9 command to remain visible in the workflow. A later cleanup can remove duplication with a dedicated migration plan.
- **Run the full packaged release smoke in CI:** rejected because the release-gates workflow should stay focused on safety gates; packaged smoke remains a local/manual release candidate gate.
- **Upload manifest artifacts from CI:** rejected because Phase 12 artifacts are local ignored evidence and should not become a CI log or artifact retention channel without a separate retention spec.

## Consequences

- Pull requests and branch pushes get automated coverage for Phase 9 diagnostics, Phase 11 age retention, and Phase 12 sanitized manifest checks.
- `main` and manual runs continue to get the heavier Phase 8 real-source release gate.
- CI runtime increases because the fast job calls more gates. That cost is accepted before any higher-risk post-MVP capability starts.
- No logs ingestion, `local-guarded` mutation, dangerous command execution, broad scanner access, new retention mode, raw provider payload persistence, raw command output retention, or artifact upload is enabled.

## Verification Required Before Reversal

Revisit this ADR only if CI runtime or hosted runner limits block normal development. A reversal must include:

- fresh local evidence from Phase 12, Phase 11, Phase 10, Phase 9, and Phase 8 gates;
- an alternative automated check that keeps the latest safety chain visible;
- proof that raw outputs, local paths, prompts, logs, scanner file contents, adapter stdout/stderr, full commands, and provider payloads are still not retained;
- updated handoff and release documentation.
