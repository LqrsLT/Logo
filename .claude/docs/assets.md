# Asset inventory

Five files in three folders. Two lineages, three roles: **source** (edit here),
**deliverable** (ship this), **experiment** (neither yet).

| File | Lineage | Role | Structure | Stroke |
| --- | --- | --- | --- | --- |
| `src/logo-weave.drawio` | weave | source | 12 separate edges, 4 deliberate gaps | `#FFFFFF`, 6 |
| `dist/logo-weave.svg` | weave | deliverable **(dirty)** | 12 `<g><path>` pairs | `#ffffff` + `light-dark()` |
| `src/logo-oneline.drawio` | one-line | source | 1 edge, ~90 waypoints, `curved=1` | `#000000`, 6 |
| `dist/logo-oneline.svg` | one-line | deliverable **(clean)** | 1 `<path>` | `#FFFFFF`, 6 |
| `experiments/logo-oneline-round.drawio` | one-line | experiment | 1 stencil vertex | `#000000`, 6 |

## Which one to touch

- **Changing the woven mark's geometry** → `src/logo-weave.drawio`, then re-export and
  clean.
- **Changing the one-line mark's geometry** → `src/logo-oneline.drawio`. It is the
  readable source: waypoints as plain `<mxPoint>` elements you can edit by hand.
- **Shipping something today** → `dist/logo-oneline.svg`. It is the only file that is
  clean, correct, and safe to embed.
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

### `experiments/logo-oneline-round.drawio` — the stencil experiment

The same one-line geometry re-encoded as a `shape=stencil(...)` vertex: one resizable
object with `aspect="fixed"`, instead of an edge with ~90 loose waypoints. Better to
place and scale in a document; the geometry is deflate+base64 so you must decode to read
or edit it. The `drawio` skill has the codec.

Its `strokeColor` is currently `#000000` while `src/logo-oneline.drawio` is also `#000000` —
both differ from the `#FFFFFF` the SVGs ship. Colour lives in whatever consumes the
stencil, so this matters less here than it would in a deliverable.

## What does not exist yet

No PNG exports, no favicon, no light-background variant, no wordmark, no `currentColor`
icon. Rendered PNGs are previews only and must stay out of the repo.
