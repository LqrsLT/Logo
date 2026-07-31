# oneline-arc — the mark rebuilt from true circular arcs

## Why

The user likes `experiments/logo-oneline-round.drawio` but hit two walls:

1. **It can't be edited.** `shape=stencil(...)` is a deflate+base64 blob — one resizable
   vertex with `aspect="fixed"` and no handles.
2. **It doesn't flow.** The ring is visibly lumpy, petal tension is uneven, and there are
   four straight kinks near the centre.

Both trace to the same cause: **draw.io cannot draw a circular arc.** A `curved=1` edge
interpolates quadratic Béziers through waypoints, so a ring built that way is a chain of
four `Q` bulges, never a circle. The four `L` segments are worse — they are the old weave
gaps filled in with straight line, and they read as kinks.

Requested: bigger gap, and every segment a clean arc or part of a circle.

## Lineage

One-line (`src/logo-oneline.drawio`). Does **not** need to land in the weave lineage —
the weave's whole point is 12 separate edges, and its crossings are gaps rather than `L`
segments, so it has no kinks to fix.

This variant leaves draw.io behind. That is the point, not a side effect.

## Approach

The existing anchors already sat on a circle — `(200,250) (346,247) (200,394) (346,393)`
are all ~103 units from `(273,320.5)`, at 45°/135°/225°/315°. So this is the mark's own
geometry made exact, not a redesign.

- **Ring:** one circle, `C=(273,320.5)`, `R=103`, opened by a `gap` arc at the
  lower right. Drawn as four `A` segments because the traversal interleaves with petals.
- **Anchors:** exactly 45°, 135°, 225°, 315° on that circle. Each diagonal is therefore a
  **diameter** — chord `2R = 206`.
- **Petals:** four arcs, two per diagonal, bowing opposite ways to form a lens. Radius
  derived from sagitta: `r = (c²/4 + s²) / 2s`. At `s = 22` (matched to the old quadratic's
  actual deviation) that is `r ≈ 255.3`.
- **Every segment is an SVG `A`.** Zero `Q`, zero `L`, zero straight line.
- **Still one unbroken stroke.** The traversal is a genuine Eulerian path: the two free
  ends are the gap endpoints (degree 1), every anchor is degree 4.
- Petals stay inside the ring — the lens midpoint is the circle centre offset by `s`, well
  under `R` — so the viewBox is just the circle bbox plus the stroke halo.

## Source of truth

`src/logo-oneline-arc.py` (python3, already in the tool kit — no new dependency). The mark
is six numbers; the derived arc radii must not be hand-maintained, which is how the
geometry drifted in the first place.

**Interactive, not flag-driven.** Every knob is a prompt, each introduced by a `rich`
panel explaining what it moves: ring radius, gap, petal bow, stroke width, colour, file
name, and optionally a PNG set. Enter takes the default. A non-interactive run (no tty)
takes every default silently, so `.venv/bin/python src/logo-oneline-arc.py </dev/null`
still reproduces the committed deliverable byte for byte.

The file name is a bare stem and always lands in `dist/`. Directory components and a
trailing `.svg` are stripped, so the output cannot escape into the rest of the repo.

Colour input is normalised and validated: hex (3/4/6/8), the CSS named colours,
`rgb()`/`hsl()` functions, `currentColor`, `none`, `transparent`. A bare `000000` gains
its `#`; anything unrecognised is rejected rather than written into the `stroke`
attribute verbatim.

PNG rendering shells out to `rsvg-convert` and defaults to `$TMPDIR/zelf-logo`, outside
the repo, because renders must never be committed.

This is the repo's first generated asset, and the only file with a dependency. `CLAUDE.md`
rule 6 has been amended to record the exception rather than left contradicting the code.

## Steps

- [x] Decode the stencil, confirm it matches `dist/logo-oneline.svg`
- [x] Confirm the four anchors are concyclic
- [x] Prototype the arc rebuild, render, compare against current
- [x] Pick a gap size — 10° / 28° / 45° rendered side by side
- [x] Land `src/logo-oneline-arc.py`
- [x] Generate `dist/logo-oneline-arc.svg`, verify viewBox contains the stroke (S5) —
      all four edges read 0 alpha at 256 px
- [x] Render at 512 / 64 / 32 / 16 on dark and light, look at all of them
- [x] Update `.claude/docs/assets.md` and `brand.md`
- [ ] `logo-critic` pass
- [ ] Try sagitta 18 and 26 against the current 22
- [ ] Decide whether this replaces `dist/logo-oneline.svg` or sits alongside it

## Decisions

- **Gap 28°**, up from ~10°. Tail ends about a third of the way up the right side.
  Clearly open, ring still reads as a ring.
- **Generator script over hand-edited SVG.** The arc radii are derived; hand-recomputing
  them on every gap change is the failure mode this variant exists to fix.
- **Perfect symmetry, accepted.** `brand.md` records the hand-placed irregularity as
  possibly deliberate and `rules/svg.md` S3 forbids regularising it unasked. It was asked
  for explicitly ("everything should be a clean arc or part of a circle"). The old
  lineages keep the irregular drawing; this one does not.
- **Gap anchored at BR**, opening counter-clockwise up the right side — same placement and
  same handedness as the original, only wider.
- **Prompts over CLI flags**, on request. Costs scriptability, which the tty fallback
  buys back: no tty means all defaults, so the deliverable still regenerates in a pipe.
- **`rich` over stdlib prompting**, on request, overriding hard rule 6. Chosen over
  `questionary` because the ask was "more info per option" and panels carry explanatory
  text better than arrow-key menus; also the only one of the two in the Arch repos.
- **Repo `.venv/` over a system package.** System python is PEP 668 externally-managed,
  so `pip` cannot write to it. A venv needs no sudo and works for anyone who clones,
  at the cost of running the script as `.venv/bin/python`.
- **No SVG size prompt.** It was redundant with the radius: natural size is
  `2 × (radius + stroke/2 + 1)` and the viewBox is geometric, so the file already scales.
  Added by over-reading an earlier "size" request, removed once challenged.
- **Petal sweep flag is 0, not 1.** Each lens now leaves on its far side and returns on
  the near one, so a draw-on animation continues the previous stroke instead of doubling
  back at the crossings. Rendering is unchanged; only traversal order moves.

## Rejected

- **Fixing it inside draw.io.** Not possible. Quadratic-only curves; a circle is
  unreachable no matter where the waypoints go.
- **Gap 45°.** Tail lands at 3 o'clock, level with the centre. Reads as a broken C rather
  than a ring with a gap.
- **Re-encoding a new stencil.** Deferred, not refused. The stencil stays a read-only
  build artifact if it comes back at all — never a thing to hand-edit.

## Verified

- `xmllint` clean; no `mxfile`, no `light-dark()`, no `pointer-events`.
- viewBox `166.00 213.50 214.00 214.00` — 0 alpha on all four edges at 256 px, so the
  stroke is contained (S5).
- Rendered on `#121212` and on white (stroke swapped to `#121212` for the light check).
  Ring is a true circle, X is symmetric, no kinks anywhere.
- Draw order checked by rendering `stroke-dasharray` frames at the quarter points, not by
  reading the `d` string. Both lenses leave on the far side. Flipping the sweep flag moved
  625 of 262144 pixels at 512 px, all sub-pixel antialiasing, so the shape is untouched.
- 64 px and 32 px hold. **16 px muds** — the centre lens collapses into a blob. Same
  failure as the existing lineages, not a regression, still unsolved.

## Open questions

- Does this replace the one-line lineage, or become a third? `brand.md` still has
  "weave or one-line?" undecided; this makes it a three-way.
- Still `#FFFFFF` hardcoded. The light-background gap is untouched here.
- Sagitta 22 was reverse-engineered from the old curve, not chosen. Worth a look at
  18 and 26.
- 16 px needs a simplified mark, not a tuning pass. Feeds
  `dev/proposed/small-size-audit/`.
