# ClawPerch Web

## Overview

This directory contains the static product homepage for `ClawPerch`.
It is intentionally framework-free because GitHub Pages deploys the `web/`
folder directly without a build step.

The public homepage is:

- <https://zcxggmu.github.io/ClawPerch/>

## Local Preview

Run the homepage locally from the repository root:

```bash
python3 -m http.server 8000 -d web
```

Then open <http://localhost:8000/>.

## Files

- `index.html`: homepage structure, copy, and inline visual system
- `assets/screenshots/`: deployable homepage visual assets
- `tests/`: structure tests for the static homepage

## Scope

This version includes:

- Static GitHub Pages homepage layout
- Local Agent Mission Control product positioning
- Deployable visual asset copy under `web/assets/`
- Responsive presentation without a JavaScript framework

This version does not include:

- Live desktop APIs
- Runtime-source access
- Command execution
- Backend services
