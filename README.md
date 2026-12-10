# Bale spec

The UI, UX and behaviour specification of [Bale](https://github.com/getbale/bale-for-silo), a TV client for Silo,
written so that other clients and platforms can use it too.

- **Part A** (platform inputs, design tokens, layout formulas) is platform-neutral: it derives each platform's values
  (Xbox, tvOS, Android TV, Roku) from one source.
- **Part B** describes one app's surface: Bale's TV pages.

## What's here

| File | What it is |
|---|---|
| `ui-spec.md` | The index and source of truth for layout and look; names the part that holds each section |
| `ui-tokens.md`, `ui-pages.md`, `ui-components.md`, `ui-architecture.md` | The spec's parts (§2, B.1–B.2, B.3–B.4, B.5/B.7) |
| `behavior-spec.md` | What happens on input: focus, Back, returns, timing |
| `decisions.md` | Why the rules are what they are: decisions with dates, compared renders, rejected options |
| `focus-building-blocks.md` | The shared focus building blocks pages use |
| `ui-tokens.yaml`, `ui-tokens.py`, `tokens/` | Token source, the generator, and the generated per-platform token files |
| `ui-layout-*.py` | Render generators that draw the pages from the tokens and formulas |
| `icons/`, `fonts/` | Lucide icons and the two typefaces the renders use (Inter, Plus Jakarta Sans; SIL OFL 1.1) |
| `archive/` | The retired v1 rules; history only (tag `ui-spec-v1-final` is the full pre-cleanup spec) |

`AGENTS.md` describes the workflow: spec first, render every state, then code.

## Using it

Python tools run with [uv](https://docs.astral.sh/uv/):

    uv run ui-tokens.py all          # regenerate tokens/ui-tokens.<platform>.json
    uv run ui-tokens.py --check      # fail if the generated files are out of date
    uv run python -I ui-layout-gen.py xbox|tvos|roku

Renders use neutral placeholders unless `BALE_MOCK_DATA` names a private sample-data file; never commit that file or
renders made from it.

Bale includes this repository as a Git submodule at `docs/ui` and checks its code against the tokens in its tests.

## History

This repository was split out of getbale/bale-for-silo on 2026-12-09 with its full history (files that began at
`docs/ui-spec.md` and `docs/ui-layout-*.py` included).

## Licence

GNU Affero General Public License v3.0, as Bale (`LICENSE`). Contributions are also licensed so the project can
later move to a more permissive licence (never a more restrictive one); see `CONTRIBUTING.md`. The fonts in `fonts/` are under the SIL Open Font
License 1.1 (their licence files sit next to them); the icons in `icons/lucide` are under the ISC licence noted there.
