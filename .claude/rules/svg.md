# SVG — HARD RULES

The `svg-hygiene` skill explains the craft. These are the non-negotiables for this repo.
Violating them is grounds for rejecting the change.

## S1. Render before you claim it works

An SVG change is not done until the result has been rendered to PNG and **looked at**.
Use `/preview`. Reading a `d` string is not verification — curve edits are easy to get
subtly wrong and invisible in XML.

## S2. Geometry changes go in the `.drawio`

Coordinates come from the source document. Hand-editing an `.svg` is permitted only for
viewBox, colour, and coordinate precision. If a curve moves, the `.drawio` moves first.

## S3. Never "fix" the mark's quirks

The ring's gap in the lower right, the asymmetry between petals, the uneven curve
tension: all deliberate or at least unreviewed. Do not close, straighten, average, or
regularise anything without being asked. If it looks like a mistake, say so and wait.

## S4. Committed SVG carries no editor cruft

Strip on every export:

- `content="&lt;mxfile ..."` — the embedded draw.io round-trip payload
- `light-dark(...)` in any `style` attribute
- `pointer-events`, `stroke-miterlimit`, `data-*`, empty `<defs/>`
- the `<g>` wrapper per path where a bare `<path>` will do

The `svg-lint` hook blocks the first two. The rest is on you.

## S5. Every file has a viewBox, and it contains the stroke

Root `<svg>` always has a `viewBox`. It must cover the path bounds **plus half the stroke
width on every side** — 3 units at the current 6-unit weight. Fitting to path bounds
clips. Verify empirically:

```bash
rsvg-convert -b none -w 256 file.svg -o /tmp/c.png
magick /tmp/c.png -alpha extract -crop 256x1+0+0 -format '%[fx:maxima]' info:   # top edge
```

Non-zero on any edge means it is clipping.

## S6. Two decimals

Round coordinates to 2 decimal places. Design tools emit `375.47431640625`; that
precision is below a rendering pixel at any real size and makes the diff unreadable.

## S7. One path when it is one stroke

The one-line mark is one `<path>`. Don't split it into segments, and don't merge the
12-edge weave version into one path — the separate edges are what makes the weave read.

## S8. Colour is explicit

Either a fixed hex (asset for a known background) or `currentColor` (icon that inherits).
Never both in one file, never a theme function, never a CSS variable that the consumer
has to know about.

## S9. Previews never enter the repo

Render to `mktemp -d`. The repo holds `.drawio` sources and `.svg` deliverables. Nothing
else.
