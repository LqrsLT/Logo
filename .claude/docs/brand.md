# The Zelf mark

## What it is

A circle enclosing a four-petal woven X, drawn entirely in curved line work — no fill, no
type, no container shape. Uniform 6-unit stroke, round caps and joins. It reads as a knot
or a woven star inside a ring.

Two details carry the character, and both look like mistakes if you don't know they're
deliberate:

**The ring is not closed.** There is a gap in the lower right, between roughly
`(346,393)` and `(358,380)`. The stroke runs past the closure point and stops short of
its own tail — the mark looks hand-drawn in one motion rather than compass-struck. Do
not close it.

**The petals cross over and under.** In the original construction the diagonal strokes
break at four crossing points, so one line appears to pass behind the other. That weave
is the whole idea of the mark. See "The weave" below.

## Construction

Four anchor points, positioned as a rectangle inside the ring (source coordinates, the
`logo-oneline` space):

```
  (200,250) ────────── (346,247)     top-left, top-right
      │                    │
      │                    │
  (200,394) ────────── (346,393)     bottom-left, bottom-right
```

Every stroke in the mark starts and ends at one of these four points. Nothing floats.

- **The ring** is four quadratic arcs chaining the anchors: right → top → left → bottom,
  bulging outward past each anchor.
- **The petals** are eight arcs: each anchor connects to the two diagonally opposite ones
  by a pair of curves that bow away from the straight line. The result is four
  lens/petal shapes meeting at the centre, which reads as an X.

There is no perfect symmetry. The curves are hand-placed waypoints, not a generated
construction, and the small irregularities are part of the drawing.

## The weave

The petal strokes cross each other at four points near the centre. In
`src/logo-weave.drawio` the mark is **12 separate edges** with deliberate gaps at those
crossings, so the eye fills in a continuous line passing *behind* the crossing stroke.

In the one-line lineage those four gaps were filled with short straight `L` segments to
make the mark a single unbroken stroke. That is a real trade, not a cleanup:

| | weave (`logo-weave.*`) | one-line (`logo-oneline.*`) |
| --- | --- | --- |
| Depth / over-under illusion | yes | lost — every crossing is a flat junction |
| Draws as one continuous motion | no, 12 pieces | yes |
| Animates as a single path (`stroke-dasharray`) | no | yes |
| Survives at 16 px | gaps close up and mud the centre | cleaner |
| Engraves / plots / cuts as one tool path | no | yes |

Neither has been picked. The one-line version exists because a single continuous stroke
is what you want for draw-on animation and for single-tool-path output; the weave
version is the better-looking static mark.

## The arc lineage

`src/logo-oneline-arc.py` → `dist/logo-oneline-arc.svg` is a third construction, added
after the hand-drawn ring was judged too lumpy to read as a ring.

It is not a redesign. The four anchors in the existing files already sat on a circle —
all four are ~103 units from `(273,320.5)`, at exactly 45°, 135°, 225°, 315°. The arc
version makes that construction exact:

- the ring is **one circle**, `R = 103`, opened by a **28° gap** at the lower right
- each diagonal is a **diameter**, so the petals are four circular arcs of radius ~255,
  two per diagonal, bowing 22 units off their chord
- **every segment is an SVG `A`.** No `Q`, no `L` — the four straight kinks the one-line
  lineage inherited from the weave crossings are gone
- it is still one unbroken stroke: the traversal is an Eulerian path whose only two
  loose ends are the ends of the gap

**Draw order matters, and it is not free.** Each lens is two arcs between the same pair of
anchors, so the path can leave along either side. It leaves on the side *away* from where
the previous stroke ended and returns along the near side, which means a `stroke-dasharray`
draw-on animation reads as one continuous motion. Take the other side and the line visibly
doubles back on itself at each crossing. This is set by the sweep flag on the four petal
arcs; flipping it changes nothing about how the mark looks, only how it animates.

What it gives up is the hand-drawn quality. The irregularity described above is real and
was possibly deliberate; the arc version regularises all of it, on request. The older
lineages keep the irregular drawing — that is why they were not overwritten.

Also: **draw.io cannot express this mark.** A `curved=1` edge interpolates quadratic
Béziers through waypoints, so a true circle is unreachable there no matter where the
waypoints go. This lineage is generated, and there is no `.drawio` for it.

## Color

The mark is monochrome. Every current file strokes `#FFFFFF`, i.e. it is drawn to sit on
a dark background. There is no light-background variant yet, and no `currentColor`
version. The one exception is the favicon tile, which strokes `#e8e8ea` on its own `#0b0b10`
square so it carries its background with it.

`dist/logo-weave.svg` additionally carries draw.io's `light-dark()` theme hack, which
silently inverts the stroke to near-black under a dark OS theme. That is an export
artifact, not a design decision — see `known-issues.md`.

## Open questions

These are genuinely undecided. Don't resolve them unilaterally.

- **Weave, one-line, or arc?** All three lineages are maintained. No winner declared.
  The arc version is the cleanest drawing; the weave is still the only one with depth.
- **Light-background variant.** Nothing exists for white/light surfaces.
- **Does it hold at favicon size?** No. The arc version was rendered at 16 px and the
  centre lens muds into a blob, as predicted. 32 px is the floor for all three lineages.
  A favicon needs a simplified mark, not a tuning pass.
  Tried anyway for the larstokkie.com favicon, 2026-12-01: at ring 100 and stroke 18 on
  a dark tile the arc mark still reads as a ring with an X at 16 px, muddy in the
  centre. Heavier strokes fill the lenses in. Shipped as
  `dist/logo-oneline-arc-tile.svg`. Whether a simplified mark is needed stays open.
- **Wordmark.** There is none. The mark is standalone.
- **Clear space and minimum size.** Undefined.
