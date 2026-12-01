# Asset inventory

Eight files in three folders. Three lineages, three roles: **source** (edit here),
**deliverable** (ship this), **experiment** (neither yet).

| File | Lineage | Role | Structure | Stroke |
| --- | --- | --- | --- | --- |
| `src/logo-weave.drawio` | weave | source | 12 separate edges, 4 deliberate gaps | `#FFFFFF`, 6 |
| `dist/logo-weave.svg` | weave | deliverable **(dirty)** | 12 `<g><path>` pairs | `#ffffff` + `light-dark()` |
| `src/logo-oneline.drawio` | one-line | source | 1 edge, ~90 waypoints, `curved=1` | `#000000`, 6 |
| `dist/logo-oneline.svg` | one-line | deliverable **(clean)** | 1 `<path>` | `#FFFFFF`, 6 |
| `src/logo-oneline-arc.py` | arc | source **(generator)** | python3, 6 parameters | `#FFFFFF`, 6 |
| `dist/logo-oneline-arc.svg` | arc | deliverable **(clean, generated)** | 1 `<path>`, 9 `A` commands | `#FFFFFF`, 6 |
| `dist/logo-oneline-arc-tile.svg` | arc | deliverable **(clean, favicon)** | 1 `<rect>` + 1 `<path>` | `#e8e8ea` on `#0b0b10`, 18 |
| `experiments/logo-oneline-round.drawio` | one-line | experiment | 1 stencil vertex | `#000000`, 6 |

## Which one to touch

- **Changing the woven mark's geometry** → `src/logo-weave.drawio`, then re-export and
  clean.
- **Changing the one-line mark's geometry** → `src/logo-oneline.drawio`. It is the
  readable source: waypoints as plain `<mxPoint>` elements you can edit by hand.
- **Changing the arc mark's geometry** → the constants at the top of
  `src/logo-oneline-arc.py`, then regenerate. Never hand-edit
  `dist/logo-oneline-arc.svg`; the arc radii are derived and will drift.
- **Shipping something today** → `dist/logo-oneline.svg` or `dist/logo-oneline-arc.svg`.
  Both are clean, correct, and safe to embed.
- **Never hand-edit `dist/logo-weave.svg` geometry.** It is a raw draw.io export
  carrying the entire source document in a `content=` attribute. Edit the `.drawio` and
  re-export.

## Per file

### `dist/logo-oneline.svg` — the good one

One `<path>`, `viewBox="169.00 212.25 211.37 216.00"`, coordinates at 2 decimals, ~2
units of slack around the stroke on every side. No editor cruft, no `light-dark()`. This
is what a committed SVG in this repo should look like.

Hardcoded `#FFFFFF`, so it is invisible on a light background. That is a known gap, not a
bug in the file.

### `dist/logo-weave.svg` — the dirty one

A straight draw.io export. Problems, in order of severity:

1. `content="&lt;mxfile ..."` on the root `<svg>` — the whole source document, base64ish
   and unreadable, re-embedded on every export. Any edit produces an enormous diff.
2. `style="stroke: light-dark(rgb(255,255,255), rgb(18,18,18))"` on all 12 paths — the
   mark inverts to near-black under a dark OS theme.
3. `viewBox="-0.5 -0.5 207 212"` clips the stroke by 0.25 units on the left and 0.03 on
   top. A hairline, but it is a clip.
4. `pointer-events="stroke"`, `stroke-miterlimit="10"`, and a `<g>` wrapper per path.

The `svg-lint` hook blocks 1 and 2 on any edit to this file. Fixing it properly means
re-exporting and cleaning, not patching in place — see `/export-svg`.

### `src/logo-oneline-arc.py` → `dist/logo-oneline-arc.svg` — the generated one

The only asset in the repo with a build step, and the only one whose geometry is exact.
Every segment of its path is an **`A` arc** — no Béziers, no straight line, no kinks.

It is an interactive prompt, not a flag-driven script. Each option gets a panel saying
what it actually moves before you're asked for a value. Enter takes the default.

```bash
# once
python3 -m venv .venv && .venv/bin/python -m pip install -r requirements.txt

# every time
.venv/bin/python src/logo-oneline-arc.py
```

| Prompt | Default | What it moves |
| --- | --- | --- |
| Ring radius | `103` | the circle everything hangs off; scales the whole mark |
| Ring gap | `28` | degrees of opening at the lower right |
| Petal bow | `22` | how fat the X's lenses are |
| Stroke width | `6` | line weight; the viewBox grows with it |
| Stroke colour | `#FFFFFF` | validated; bare hex gets its `#` added |
| File name | `logo-oneline-arc` | **name only** — always written into `dist/` |
| Render PNGs? | `n` | opens three more prompts |
| PNG directory | `$TMPDIR/zelf-logo` | leave it outside the repo |
| PNG sizes | `32,64,128,256,512,1024` | comma-separated widths |
| PNG background | `none` | `none` is transparent |

The file name is a bare stem. Directory components and a trailing `.svg` are stripped, so
the output cannot escape `dist/`. It then prints the resulting geometry, including the
derived petal arc radius, so the numbers behind the file are visible.

**Colour is validated, not taken on trust.** Accepted: hex in 3/4/6/8 digits, the 148 CSS
named colours, `rgb()`/`rgba()`/`hsl()`/`hsla()`, `currentColor`, `none`, `transparent`.
A bare hex like `000000` gets its missing `#` added and is echoed back as `#000000` —
that omission silently produced an unrenderable `stroke="000000"` before. Anything else is
rejected and re-prompted, which also keeps arbitrary text out of the `stroke` attribute.

There is deliberately **no size prompt.** The SVG's `width`/`height` are
`2 × (radius + stroke/2 + 1)`, fully derived, and the viewBox is geometric — the file
scales cleanly wherever it is embedded.

PNGs shell out to `rsvg-convert`. They are previews, and G8 says renders do not enter the
repo — the default directory is deliberately outside it, and `.gitignore` catching `*.png`
is a backstop, not permission.

Non-interactive runs (no tty: pipes, CI, a hook) take every default silently and write the
deliverable. So `.venv/bin/python src/logo-oneline-arc.py </dev/null` regenerates
`dist/logo-oneline-arc.svg` byte-identically.

### The dependency

This script is the **only** thing in the repo that needs one. `requirements.txt` pins
`rich`, used for the prompt panels. System python here is PEP 668 externally-managed, so
it lives in a repo-local `.venv/` (gitignored) rather than being installed system-wide.
Everything else — the weave and one-line lineages, `/preview`, `/export-svg` — is still
`rsvg-convert` + `magick` + `xmllint` + stock `python3`.

It exists because draw.io cannot draw a circle. A `curved=1` edge interpolates quadratic
Béziers through waypoints, so the two hand-drawn lineages have a lumpy ring, uneven petal
tension, and (in the one-line case) four straight `L` segments where the weave crossings
used to be. None of that is fixable by moving waypoints.

Shipped gap is 28°, noticeably wider than the ~10° the other lineages carry.

### `dist/logo-oneline-arc-tile.svg` — the favicon

The larstokkie.com favicon, added 2026-12-01. The arc path at ring 100, gap 28, bow 22
(the size the site's own logo uses), stroked `#e8e8ea` at 18 on a 240 unit `#0b0b10`
square with corner radius 52. The tile is what makes it show on both light and dark
tab bars; a bare white or black mark disappears on one of them.

Stroke 18 came from a ladder of 14 to 32 rendered at 16, 32 and 48 px: heavier fills
the lenses in at 16 and blobs the petals at 32. The site rasterises it to a 16/32/48
`favicon.ico` and a 180 px apple-touch-icon; those rasters live in the Portfolio repo,
not here. It is also the README image, since it is the one file in `dist/` that shows
on GitHub's light theme.

Hand-written from generator output, not generated. Regenerate the path with
`build(100, 28, 22, ...)` if the arc geometry ever changes.

### `experiments/logo-oneline-round.drawio` — the stencil experiment

The same one-line geometry re-encoded as a `shape=stencil(...)` vertex: one resizable
object with `aspect="fixed"`, instead of an edge with ~90 loose waypoints. Better to
place and scale in a document; the geometry is deflate+base64 so you must decode to read
or edit it. The `drawio` skill has the codec.

Its `strokeColor` is currently `#000000` while `src/logo-oneline.drawio` is also `#000000` —
both differ from the `#FFFFFF` the SVGs ship. Colour lives in whatever consumes the
stencil, so this matters less here than it would in a deliverable.

Superseded in practice by the arc lineage: the stencil is a blob with no handles, so it
cannot be edited at all, and it carries the same lumpy geometry as its parent. Decode it
with the `drawio` skill's codec if you need to read it.

## What does not exist yet

No PNG exports, no light-background variant of the bare mark, no wordmark, no
`currentColor` icon. The favicon exists as `dist/logo-oneline-arc-tile.svg`. Rendered PNGs are previews only and must stay out of the repo.
