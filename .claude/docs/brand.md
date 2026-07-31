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

## Color

The mark is monochrome. Every current file strokes `#FFFFFF`, i.e. it is drawn to sit on
a dark background. There is no light-background variant yet, and no `currentColor`
version.

`dist/logo-weave.svg` additionally carries draw.io's `light-dark()` theme hack, which
silently inverts the stroke to near-black under a dark OS theme. That is an export
artifact, not a design decision — see `known-issues.md`.

## Open questions

These are genuinely undecided. Don't resolve them unilaterally.

- **Weave or one-line?** Both lineages are maintained. No winner declared.
- **Light-background variant.** Nothing exists for white/light surfaces.
- **Does it hold at favicon size?** Not tested at 16 px. The centre crossings are the
  risk — they may mud into a blob.
- **Wordmark.** There is none. The mark is standalone.
- **Clear space and minimum size.** Undefined.
