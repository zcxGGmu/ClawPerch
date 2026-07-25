# ClawPerch V5 MVP QA Checklist

> Release candidate: V5 MVP `0.1.0`
> Scope: fixture-mode desktop MVP with local-readonly and local-guarded modes documented but not enabled as real-source workflows.

## Automated Gate

- [ ] Run `pnpm verify:v5-release` from a clean checkout.
- [ ] Confirm `pnpm install --frozen-lockfile` succeeds.
- [ ] Confirm production dependency audit reports no high or critical advisories.
- [ ] Confirm Task 9 local gate still passes through `pnpm verify:v5-local`.
- [ ] Confirm adapter pytest, Cargo tests, Cargo Clippy, Tauri debug app packaging, packaged app launch smoke, and sensitive-marker scan pass.
- [ ] Confirm `git diff --check` passes after release docs and metadata changes.

## Manual Smoke

- [ ] launch packaged app from `apps/desktop/src-tauri/target/debug/bundle/macos/ClawPerch.app`.
- [ ] confirm fixture mode badge is visible on first launch.
- [ ] manual refresh through Runtime Snapshot controls and confirm the surface remains populated.
- [ ] switch filters/search and confirm compact Agent rows stay single-line by default.
- [ ] select Agent and expand row, then confirm queue, cost, events, and command context stay in expanded/detail surfaces only.
- [ ] verify selected hidden-detail warning by selecting ROUTER, filtering it out, and confirming the drawer is preserved.
- [ ] preview safe command and confirm the Command Broker dialog shows sanitized metadata only.
- [ ] attempt guarded command and confirm block or approval-required state is visible.
- [ ] change refresh interval and restart app; confirm the persisted value is still displayed.
- [ ] scan visible UI for forbidden markers and confirm raw prompt, secret, API key, full command, full log body, and unauthorized file content are absent.

## Release Decision

- [ ] No blocking privacy, command-safety, or compact-row regressions remain.
- [ ] Release notes limitations are reviewed before sharing the candidate.
- [ ] Phase 8 real-source integration remains explicitly outside this release candidate.
