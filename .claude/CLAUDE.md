# Logo — the Zelf mark

A design-asset repo, not a code repo. It holds one logo mark: a near-closed circle
enclosing a woven four-petal X, drawn as continuous curved line work. Sources are
draw.io documents; the deliverables are hand-cleaned SVGs.

**Read `.claude/docs/brand.md` first** — it describes what the mark is, how it is
constructed, and which decisions are still open. Do not restyle, recolor, or re-letter
anything before reading it.

## Quick context

- **Files:** eight, split by role. `src/` is what you edit, `dist/` is what ships,
  `experiments/` is neither yet. `.claude/docs/assets.md` says which one is canonical for
  what. There is no test suite. One asset is generated; everything else is hand-drawn.

  ```
  src/          logo-weave.drawio, logo-oneline.drawio, logo-oneline-arc.py
  dist/         logo-weave.svg, logo-oneline.svg, logo-oneline-arc.svg,
                logo-oneline-arc-tile.svg
  experiments/  logo-oneline-round.drawio
  ```

- **Two lineages:** the original (`logo-weave.*`) draws the mark as **12 separate edges**
  with deliberate gaps at the crossings, so the strokes read as woven over-and-under. The
  one-line lineage (`logo-oneline.*`) draws the same shape as **one unbroken stroke**,
  which trades the weave illusion for a single continuous line. Both are live. Neither has
  been declared the winner.
- **Geometry:** 6-unit stroke, round caps and joins, no fill. Four anchor points that the
  line revisits: roughly `(346,247)`, `(200,250)`, `(200,394)`, `(346,393)` in source
  coordinates.
- **Tooling:** `rsvg-convert` (render), `magick` (inspect), `xmllint` (validate). No
  Inkscape, no svgo, no Node toolchain on this machine.
- **Plugins:** `core@claude-kit` and `design@claude-kit`. The `design` plugin supplies the
  `svg-hygiene` and `drawio` skills, the `svg-lint` hook, and `/svg-preview`. General SVG
  and draw.io craft lives there; what *this* mark is lives in `.claude/docs/`.

## Where to read before acting

| Task type                             | Read first                                            |
|---------------------------------------|-------------------------------------------------------|
| Understanding the mark                | `.claude/docs/brand.md`                               |
| Which file to edit / which to ship    | `.claude/docs/assets.md`                              |
| Any edit to an `.svg`                 | `.claude/rules/svg.md`, `svg-hygiene` skill           |
| Any edit to a `.drawio`               | `.claude/docs/drawio-workflow.md`, `drawio` skill     |
| Moving the line itself                | `.claude/skills/logo-geometry/SKILL.md`               |
| Something renders wrong               | `.claude/docs/known-issues.md`                        |
| Multi-session work                    | `.claude/dev/` (`proposed/` → `active/` → `closed/`)  |
| Committing                            | `.claude/rules/git.md`                                |

## Hard rules (do not violate)

1. **Never change geometry without being asked.** Rounding a coordinate, closing the
   circle's gap, evening out a curve — these look like cleanup and are not. The gap and
   the asymmetry may be intentional. Ask.
2. **Look at every change.** An SVG edit is not done until it has been rendered and read
   as an image. Use `/preview`. Reasoning about a `d` string without looking at it is how
   marks get silently broken.
3. **Edit the `.drawio` for geometry, the `.svg` for hygiene.** Coordinates come from the
   source document. Hand-editing an SVG is for viewBox, color, and precision only.
4. **Committed SVG is clean SVG.** No `content="&lt;mxfile"` payload, no `light-dark()`,
   no `pointer-events`, no 8-decimal coordinates. The `svg-lint` hook blocks the first
   two. See `.claude/rules/svg.md`.
5. **The viewBox must contain the stroke.** A 6-unit stroke overhangs its path by 3 units
   per side. `dist/logo-weave.svg` gets this wrong today — see
   `.claude/docs/known-issues.md`.
6. **No new tools or dependencies.** `rsvg-convert` + `magick` + `xmllint` + `python3` is
   the whole kit. Don't reach for svgo, Inkscape, or an npm package.

   One exception, granted deliberately: `src/logo-oneline-arc.py` uses `rich` for its
   prompts, pinned in `requirements.txt` and installed into a gitignored `.venv/`. It is
   the only file in the repo with a dependency, and the only one with a build step. That
   exception does not generalise — ask before adding a second.
7. **Write plans to disk.** Anything beyond a one-shot edit gets a
   `.claude/dev/active/<slug>/PLAN.md` before work starts, so it's reviewable in an
   editor rather than trapped in chat. Lifecycle in `.claude/dev/README.md`.
8. **Git.** Small commits, one-line Conventional Commits subject, no scope parentheses, no
   emoji, no Claude attribution. Work on `main` and push it, no feature branches.
   Full policy in `.claude/rules/git.md`.

## Previews are throwaway

Rendered PNGs go to a temp dir, never into the repo. The repo holds sources and
deliverables only. `.gitignore` covers `*.png` as a backstop, but don't rely on it.

Slash commands: `/preview`, `/export-svg`, `/new-variant`, `/svg-preview` (from the plugin).

## Folder map (.claude/)

```
.claude/
├── CLAUDE.md          # this file — always loaded
├── README.md          # human-facing overview
├── settings.json      # shared (tracked) — perms, plugins
├── settings.local.json# personal (gitignored)
├── agents/            # logo-critic — renders and critiques a mark
├── commands/          # /preview, /export-svg, /new-variant
├── dev/               # work notes: proposed/ → active/ → closed/
├── docs/              # brand, asset inventory, workflow, known issues
├── rules/             # hard rules for SVG and git
└── skills/            # logo-geometry — how this specific line is built
```
