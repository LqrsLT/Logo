# Restructure the repo and rewrite its history

Three asks, in this order: land the uncommitted work, reword the existing history, then
move the assets into folders.

## Why

- Four commits exist. Three of their subjects (`initial commit`, `docs: ai gen first
  try`, `docs: version 2 of ai gen logo`) say nothing about what the mark looks like,
  which is what `rules/git.md` G7 asks for. Two use `docs:` for what were `feat:` changes.
- Three files are uncommitted, including `logo-oneline.svg` — the only clean deliverable
  in the repo.
- Five assets sit at the root with no signal about which are sources and which ship.

No remote is configured, so rewriting history is safe: nothing to force-push, nobody to
disrupt.

## Target layout

```
src/          logo-weave.drawio, logo-oneline.drawio
dist/         logo-weave.svg, logo-oneline.svg
experiments/  logo-oneline-round.drawio
```

`logo.drawio` / `logo.svg` become `logo-weave.*` so the two lineages read symmetrically.
The stencil moves to `experiments/` so it cannot be mistaken for a source.

## Steps

1. **Land the working tree**, smallest unit first:
   - `fix:` drop `light-dark()` from `logo-oneline.drawio`'s stroke
   - `feat:` the widened ring gap (start point moved 358,380 -> 372,356)
   - `feat:` `logo-oneline.svg`, the clean deliverable
   - `feat:` `logo-oneline-round.drawio`, the stencil experiment
2. **Reword the four existing commits** by replaying them with `git commit-tree`,
   preserving every tree, author, and date. Trees are untouched — only subjects change.
3. **Move the assets** with `git mv`, and update every path reference in `.claude/`
   in the same commit so the docs never point at a file that is not there.

## Constraints

- One-line Conventional Commits subjects, no scope parens, no emoji, no attribution (G2).
- Subjects describe the visible outcome, not the edit (G7).
- Never push (G3). Never commit a render (G8).
- Geometry is not to be touched (hard rule 1). The working-tree gap change is the user's
  own edit being committed, not a change being made.

## Known drift, not fixed here

`dist/logo-oneline.svg` starts at `M 358 380`; `src/logo-oneline.drawio` now starts at
`372,356`. The export predates the source edit, so the deliverable still has the
narrower gap. That is a geometry decision for the user, not cleanup to do silently.
