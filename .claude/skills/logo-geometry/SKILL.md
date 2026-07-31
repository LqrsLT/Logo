---
name: logo-geometry
description: How the Zelf mark is actually constructed - the four anchor points, the ring arcs, the eight petal curves, the weave gaps, and how a draw.io waypoint chain maps onto an SVG path. Use when moving any part of the logo, converting between the weave and one-line lineages, writing an SVG by hand from draw.io waypoints, or working out which segment of a d string corresponds to which part of the mark.
---

# Zelf mark geometry

Read `.claude/docs/brand.md` for what the mark *is*. This is how it is built, in enough
detail to change it without breaking it.

## The four anchors

All coordinates below are the `logo-oneline` space (`src/logo-weave.drawio` is the same
shape translated by roughly `-172, -215`).

```
   TL (200,250) ─────────────── TR (346,247)
        │                            │
        │                            │
   BL (200,394) ─────────────── BR (346,393)
```

Every curve in the mark begins and ends at one of these four points. The line revisits
each anchor several times; that repetition is what makes it a knot rather than an outline.

## The path, segment by segment

`dist/logo-oneline.svg` is one `<path>`. Read it as five passes:

| Pass | Commands | What it draws |
| --- | --- | --- |
| 1 | `M 358,380 Q 398,324 346,247` | ring, right arc — starts *past* the closure, leaving the gap |
| 2 | `Q 276,186 200,250` · `Q 148,319 200,394` | ring, top and left arcs |
| 3 | `Q 298,356 346,247` | petal BL→TR (upper half) |
| 4 | `Q 294,276 257,314` `L 242,330` `Q 220,360 200,394` | petal TR→BL (lower half), **crossing** at the `L` |
| 5 | `Q 274,453 346,393` | ring, bottom arc — closes the ring at BR |

then the second diagonal, TL↔BR, in the same shape, with three more `L` crossings, and a
final `Q 311,378 346,393` landing back at BR.

**The `L` commands are the weave crossings.** They are the only straight segments in an
otherwise all-curve drawing, which makes them trivial to find. In
`src/logo-weave.drawio` those same four places are *gaps* between separate edges — the
line stops, skips, and resumes, so it reads as passing behind. Converting between
lineages is exactly the operation of turning those four `L` segments into breaks, or
back.

## Ring arcs bulge outward

Each ring arc's control point sits outside the anchor rectangle: `398,324` right of TR/BR,
`276,186` above TL/TR, `148,319` left of TL/BL, `274,453` below BL/BR. Pulling a control
point inward flattens that side of the ring into an oval. If the ring starts looking
egg-shaped, a control point moved.

## The gap

Pass 1 starts at `358,380`; the path ends at `346,393`. Those two points are ~18 units
apart in the lower right, and that opening is intentional (`brand.md`). If you extend
pass 1 back toward `346,393`, you have closed the ring and changed the mark.

## draw.io waypoints → SVG path

A `curved=1` edge with `sourcePoint` `s`, waypoints `w1..wn`, `targetPoint` `t` becomes:

```
M s  Q w1 w2  Q w3 w4  Q w5 w6 ...  Q wn t
```

Each `Q` consumes two waypoints: control, then endpoint. So the waypoint list must have
an **odd** count between `s` and `t` for the chain to end cleanly on `t`. If your
converted path ends one point short or overshoots, that parity is why.

`src/logo-oneline.drawio` densifies its waypoints heavily — ~90 points where the SVG uses
~20 `Q` commands — because the app resamples a curve when you drag it. Consecutive
duplicate points (e.g. `346,247` twice in a row) are resampling artifacts marking an
anchor; they are safe to collapse when hand-writing the SVG, and that is where most of
the point-count difference goes.

## Changing geometry safely

1. Decide which lineage the change belongs to. They do not sync (`docs/drawio-workflow.md`).
2. Edit the `.drawio` waypoints, not the SVG.
3. Re-derive the `d` string.
4. Render at 256 and at 32 (`/preview`) and **look at both**. Centre crossings are where
   small-size damage shows first.
5. Check the viewBox still contains the stroke — moving a curve outward silently starts
   clipping. `rules/svg.md` S5 has the check.

## Sanity numbers

- Path bbox, one-line: `x 174.00..375.39`, `y 217.23..423.25`
- viewBox, one-line: `169.00 212.25 211.37 216.00` → ~2 units slack per side over the
  3-unit stroke halo
- Stroke: 6 units, round cap, round join, no fill
- Ring is ~200 units across; the mark is very slightly taller than wide
