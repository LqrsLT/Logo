# draw.io workflow for this repo

The `drawio` skill (from `design@claude-kit`) covers the file format, the compression
codec, and the stencil DSL. This file covers only what is specific to the Zelf mark.

## The round trip

```
src/logo-oneline.drawio
        │
        │  edit waypoints ──► render check ──► hand-write SVG
        ▼
dist/logo-oneline.svg
```

There is no export step in the middle for the one-line mark, and that is deliberate. A
`curved=1` edge with waypoints `w0..wn` maps directly onto an SVG path:

```
M w0  Q w1 w2  Q w3 w4  Q w5 w6 ...
```

draw.io's own SVG export of the same edge produces a `<g>`-wrapped path with a
`content="&lt;mxfile"` payload, `light-dark()` styling, and coordinates to 8 decimals.
Writing the `d` string from the source waypoints is less work than cleaning that up, and
the result is a file you can read in a diff. `/export-svg` walks through it.

## Editing waypoints

`src/logo-oneline.drawio` holds one `<mxCell edge="1">` whose `<Array as="points">` is the
whole drawing, in order. Editing it by hand is fine and often easier than the app — the
app cannot express "move this waypoint 3 units left".

Two things to know:

- **Order matters.** The waypoints are traversed in document order. Reordering two
  entries does not tidy anything; it reroutes the line.
- **`dx`/`dy` on `<mxGraphModel>` is the saved scroll position.** It changes every time
  the file is opened in the app. Ignore it in diffs; don't bother reverting it.

## Keeping the two lineages in sync

`src/logo-weave.drawio` and `src/logo-oneline.drawio` are the same geometry in two
different coordinate spaces — the one-line version is translated by roughly `+172,
+215`. They are **not** generated from each other and there is no script that keeps them
aligned.

If a geometry change should land in both, do it twice and render both. If it should land
in only one, say so in the commit message, because a reader will otherwise assume the
other one was forgotten.

## Where the weave gaps went

The four crossing gaps in `src/logo-weave.drawio` (between edges 5/6, 8/9, 9/10, 11/12)
became short straight `L` segments in the one-line path. If you are restoring the weave
in the one-line lineage, those `L` commands are where to cut it back apart — they are
the only straight segments in an otherwise all-curve drawing, so they are easy to find.

## The stencil variant

`experiments/logo-oneline-round.drawio` stores its geometry deflate+base64 inside
`shape=stencil(...)`. To change it: decode, edit the shape XML, re-encode, replace the
blob. The codec and the shape DSL are both in the `drawio` skill. Round-tripping is
exact, so a decode/encode with no edit must produce a byte-identical blob — check that
first if you are unsure the codec is right.
