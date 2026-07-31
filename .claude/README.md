# .claude/

Project-specific Claude Code configuration. Everything here except `settings.local.json`
is checked in, so the setup travels with the repo.

## What lives where

- **`CLAUDE.md`** — auto-loaded into every conversation. Top-level rules and pointers.
- **`agents/`** — `logo-critic`, which renders a mark and judges it as a logo.
- **`commands/`** — `/preview`, `/export-svg`, `/new-variant`.
- **`dev/`** — work notes: `proposed/` → `active/` → `closed/`. All tracked.
- **`docs/`** — durable knowledge: what the mark is (`brand.md`), which file is which
  (`assets.md`), the draw.io round trip, known footguns.
- **`rules/`** — hard rules for SVG and git.
- **`skills/`** — `logo-geometry`, the anatomy of this specific drawing.
- **`hooks/`, `marketplaces/`, `plugins/`** — placeholders; the real tooling comes from
  the `claude-kit` marketplace.

## Tooling

Two plugins from [`LarsLT/claude-kit`](https://github.com/LarsLT/claude-kit), wired in
`settings.json`:

| Plugin | What it brings |
| --- | --- |
| `core` | `stop-slop`, `grill-me`, `ponytail`, `karpathy-guidelines` skills |
| `design` | `svg-hygiene` and `drawio` skills, the `svg-lint` hook, `/svg-preview` |

Run `/plugin` after cloning to sync them.

`design` is the general craft — how SVG and draw.io files should look anywhere. This
folder is the specific: what the Zelf mark *is* and how it is built. Keep that split when
adding things; if it would apply to someone else's logo repo, it belongs in the kit.

## Prerequisites

`rsvg-convert` (librsvg), `magick` (ImageMagick 7), `xmllint` (libxml2), `python3`. All
present on this machine. The `svg-lint` hook degrades to fewer checks if one is missing
rather than erroring.

There is no build, no package manager, no test suite. Verification is: render it and look
at it.

## Working here

1. Read `docs/brand.md` — the mark has deliberate quirks that look like mistakes.
2. Read `docs/assets.md` — five files, two lineages, and only one of them is clean.
3. Geometry changes go in the `.drawio`. SVGs are derived.
4. Render and look before claiming anything works.

## Updating

New footgun → `docs/known-issues.md`. New file → `docs/assets.md`. A resolved open
question → `docs/brand.md`. Don't let it live only in chat.
