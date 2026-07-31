# Known issues & footguns

## Active / unresolved

### `dist/logo-weave.svg` is an unclean export
Carries the full draw.io source in `content="&lt;mxfile ..."`, `light-dark()` styling on
all 12 paths, `pointer-events`, `stroke-miterlimit`, and a `<g>` wrapper per path. The
`svg-lint` hook blocks edits to it until the payload and `light-dark()` are gone. Fixing
it means a clean re-export (`/export-svg`), not a patch. Details in `assets.md`.

### `dist/logo-weave.svg` clips the stroke
`viewBox="-0.5 -0.5 207 212"`; the path bbox with its 3-unit stroke halo needs
`-0.75 .. 206.20` horizontally and `-0.53 .. 211.01` vertically. So it loses 0.25 units
on the left and 0.03 on top. Hairline, but real, and it will get worse if anyone nudges a
curve outward. `dist/logo-oneline.svg` has ~2 units of slack on all four sides and is fine.

### No light-background variant
Every file hardcodes a white (or black) stroke. On the wrong background the mark is
invisible. Nothing to ship for light surfaces yet.

### Untested at small sizes
Nobody has looked at this mark at 16 or 32 px. The four centre crossings are where a
line-art mark usually dies — strokes merge, counters fill. Check before committing to a
favicon.

## Footguns

### A stroke overhangs its path
Half the stroke width falls outside the path. A 6-unit stroke needs 3 units of viewBox
padding per side, and more where `stroke-linejoin="miter"` produces a spike. Fitting a
viewBox to the path bounds always clips.

### draw.io's `light-dark()` inverts the mark
The app exports `style="stroke: light-dark(rgb(255,255,255), rgb(18,18,18))"` so the
drawing follows the *viewer's* OS theme. For a diagram that is helpful; for a brand asset
it means the logo silently turns black on someone's machine. Strip it and set the real
colour.

### `dx`/`dy` churn in `.drawio` diffs
`<mxGraphModel dx="..." dy="...">` is the saved scroll position and changes on every open.
Not a content change. Don't chase it, don't revert it.

### The gap in the ring is intentional
The circle does not close, in the lower right. It looks like an unfinished path. Leave it.

### Waypoint order is geometry
In a `curved=1` edge the `<Array as="points">` entries are traversed in document order.
Sorting or reordering them reroutes the line rather than tidying the file.

### Renders belong in a temp dir
PNG previews are throwaway. `.gitignore` catches `*.png` as a backstop, but write them to
`mktemp -d` in the first place so they never get near a commit.

### Two lineages, no sync
`src/logo-weave.drawio` (weave, 12 edges) and `src/logo-oneline.drawio` (one stroke) are
the same shape in different coordinate spaces, maintained by hand. Changing one does not
change the other, and nothing warns you.
