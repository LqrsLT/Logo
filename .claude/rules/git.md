# Git — HARD RULES

## G1. Commit your work

Do commit. Don't wait to be asked.

- Keep commits small. One commit = one unit of work.
- When a unit of work is done, commit it.

## G2. Commit message format

- One line. No body.
- Use a Conventional Commits type prefix: `feat: ...`, `fix: ...`, `docs: ...`.
- No parentheses `()` — type prefix only, no scope. So `feat: ...`, never `feat(logo): ...`.
- No emojis.
- No `Co-Authored-By` trailer. Never attribute the commit to Claude, anywhere.

## G3. Never push

Never run `git push`. Commits stay local. The user pushes.

## G4. You may open PRs, but never push

You may create pull requests with `gh pr create` when work is ready for review. This does
not loosen G3: the human pushes the branch, you open the PR from the already-pushed
branch. PR bodies follow the same hygiene as commits — no emojis, no Claude attribution,
no "Generated with" footer.

The human reviews and merges. Don't merge PRs yourself.

## G5. Diffs

`git diff` is allowed whenever it's useful or the user asks.

For an asset repo it is also close to useless on its own: a diff of a `d` string does not
tell you what changed visually. Pair every geometry diff with a render (`/preview`).

## G6. Branching

Default branch here is `master`. Branch off it for anything exploratory — a new variant,
a restyle, a weave experiment. Trunk keeps the marks that are actually in use.

## G7. Say what changed visually

Asset commits need a human-readable "what does this look like now". A subject line of
`fix: adjust waypoints` is worthless. Prefer `fix: widen viewBox so the stroke stops
clipping` — describe the visible outcome, not the edit.

## G8. Never commit renders

PNG previews go to a temp dir. `.gitignore` covers `*.png` as a backstop; do not rely on
it, and do not add exceptions to ship a raster. If a raster deliverable is genuinely
needed, that is a decision to raise, not a file to sneak in.
