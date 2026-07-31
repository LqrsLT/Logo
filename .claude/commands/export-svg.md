---
description: Derive a clean SVG from a .drawio source by hand. Usage / export-svg <file.drawio>
---

Produce a committable `.svg` from `$ARGUMENTS`. Do **not** use draw.io's own SVG export —
it embeds the source document in `content="&lt;mxfile"`, adds `light-dark()` theming, and
emits 8-decimal coordinates. Deriving the path from the source waypoints is less work than
cleaning that up.

Read `.claude/skills/logo-geometry/SKILL.md` for the waypoint→path mapping and
`.claude/rules/svg.md` for what the output must satisfy.

## Steps

1. **Read the source.** For an edge-based file, pull `sourcePoint`, the ordered
   `<Array as="points">`, and `targetPoint` from each `<mxCell edge="1">`. For a
   `shape=stencil(...)` vertex, decode first — the `drawio` skill has the codec.

2. **Build the `d` string.** A `curved=1` edge maps to `M s Q w1 w2 Q w3 w4 ... Q wn t`;
   each `Q` eats two waypoints. Collapse consecutive duplicate points (app resampling
   artifacts at anchors). Round everything to 2 decimals.

3. **Compute the viewBox from the path bounds plus half the stroke width** — 3 units per
   side at the current 6-unit weight. Quadratic extrema matter: a curve can bulge past
   both its endpoints, so solve for `t` where the derivative is zero rather than taking
   the min/max of the control points.

4. **Write the file.** One root `<svg>`, one `<path>` per continuous stroke, explicit
   `fill="none"`, explicit stroke colour, `stroke-linecap="round"`,
   `stroke-linejoin="round"`. Nothing else. `dist/logo-oneline.svg` is the reference shape.

5. **Verify.** Run `/preview` on the result and compare against a render of the existing
   SVG for that lineage, if there is one. The two should be indistinguishable unless the
   point of the export was a geometry change.

## Multi-edge sources

`src/logo-weave.drawio` is 12 separate edges with deliberate gaps at the weave
crossings. Keep them as 12 `<path>` elements — merging them into one path destroys the
over-under illusion (`rules/svg.md` S7). Compute one viewBox covering all of them.

## Before you claim it's done

The `svg-lint` hook blocks a payload or `light-dark()`, but it cannot tell you the curve
is wrong. Render it and look.
