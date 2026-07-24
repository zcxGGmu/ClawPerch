#!/usr/bin/env bash
set -euo pipefail

pnpm --filter @clawperch/desktop test -- --run app-shell
pnpm --filter @clawperch/desktop typecheck
pnpm --filter @clawperch/desktop build
pnpm --filter @clawperch/desktop tauri build --debug --no-bundle --ci
cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml

if rg -n "docs/prototypes|clawperch-sci-fi|interactive-agent-fleet" apps/desktop; then
  echo "Desktop app code must not import prototype assets or data directly." >&2
  exit 1
fi

git diff --check
