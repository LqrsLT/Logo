# Clean up dist/logo-weave.svg

## Why

`dist/logo-weave.svg` is a raw draw.io export. It embeds the entire source document in a
`content="&lt;mxfile ..."` attribute, styles all 12 paths with `light-dark()` (so the mark
inverts to near-black under a dark OS theme), and clips the stroke by a hairline. It is
the deliverable for the weave lineage and it is not shippable.

The `svg-lint` hook now blocks edits to it, which means the next person to touch it is
forced into this task with no plan. Hence the plan.

## Lineage

Weave (`src/logo-weave.drawio`, 12 edges). No effect on the one-line lineage.

## Approach

- Derive the SVG from `src/logo-weave.drawio` waypoints by hand rather than
  re-exporting — see `/export-svg`. The export would reintroduce everything we are
  removing.
- Keep 12 separate `<path>` elements. Merging them into one path destroys the weave
  (`rules/svg.md` S7).
- One viewBox covering all 12, padded by 3 units (half the stroke) per side. Current path
  bbox is `x 2.25..203.20`, `y 2.47..208.01`, so the viewBox needs to reach `-0.75` and
  `206.20` horizontally, `-0.53` and `211.01` vertically. Today's `-0.5 -0.5 207 212`
  misses the left by 0.25.
- Decide the colour explicitly: fixed `#FFFFFF` (matching `dist/logo-oneline.svg`, dark
  backgrounds only) rather than `light-dark()`.
- Round to 2 decimals.

## Steps

- [ ] Extract the 12 edges' source/waypoint/target chains from `src/logo-weave.drawio`
- [ ] Build 12 `d` strings, collapsing resampling duplicates
- [ ] Compute the combined bbox including quadratic extrema, pad by 3
- [ ] Write the file: one `<svg>`, 12 bare `<path>`, no `<g>`
- [ ] `/preview` and diff visually against a render of the current
      `dist/logo-weave.svg` — should be indistinguishable apart from the hairline that
      was being clipped
- [ ] Confirm the weave still reads at 128 px

## Decisions

- Hand-derive rather than re-export and strip: the export is the thing producing the
  problems, and cleaning it is more work than writing 12 path strings.

## Open questions

- Should the cleaned file also get a light-background sibling, or is that a separate
  variant? Probably separate — see `light-background-variant`.
