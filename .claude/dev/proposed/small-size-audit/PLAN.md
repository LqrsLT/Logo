# Small-size audit and favicon decision

## Why

Nobody has looked at this mark below ~100 px. It is line art with four crossings at the
centre and a 6-unit stroke on a ~200-unit ring — at 16 px that stroke is under half a
pixel wide and the crossings are within a pixel of each other. Either it survives or it
needs a simplified small-size variant, and right now we don't know which.

This blocks any use as a favicon, app icon, or inline UI icon.

## Lineage

Both. The one-line version should degrade better (no gaps to close up), which is worth
confirming since it's the argument for that lineage existing.

## Approach

- Render both lineages at 16, 24, 32, 48, 64 on dark and light.
- Look for the three known failure modes: centre crossings merging into a blob, the
  counters between petals filling in, the ring's gap disappearing (which changes the
  mark's character, not just its detail).
- If it fails, the fix is a separate simplified variant, not a change to the full mark.
  Likely candidates: heavier stroke relative to the ring, fewer crossings, or dropping the
  weave entirely at small sizes.

## Steps

- [ ] Render the size ladder for `dist/logo-weave.svg` and `dist/logo-oneline.svg`
- [ ] Run the `logo-critic` agent on each
- [ ] Record the smallest size at which each still reads, in `docs/brand.md` under a new
      "minimum size" heading
- [ ] Decide: does a small-size variant need to exist? If yes, `/new-variant logo-small`
- [ ] Note whether the one-line version actually degrades better than the weave — this is
      evidence for the open lineage question in `docs/brand.md`

## Open questions

- Is a favicon actually needed? Nothing in this repo says where the mark gets used.
- If a simplified variant is needed, at what size does the handoff happen?
