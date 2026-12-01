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

## G3. Push to `main`

Lars lets Claude push here (2026-12-01). Commit on `main`, then `git push`. Never
force push: `main` is protected against it.

## G4. No PRs needed

Work lands on `main` directly. If a PR is ever opened, its body follows the same hygiene
as commits: no emojis, no Claude attribution, no "Generated with" footer.

## G5. Diffs

`git diff` is allowed whenever it's useful or the user asks.

For an asset repo it is also close to useless on its own: a diff of a `d` string does not
tell you what changed visually. Pair every geometry diff with a render (`/preview`).

## G6. Branching

Default branch here is `main`, and work happens on it. No feature branches. `main` keeps
the marks that are actually in use; an experiment that is not ready goes in
`experiments/`, not on a branch.

## G7. Say what changed visually

Asset commits need a human-readable "what does this look like now". A subject line of
`fix: adjust waypoints` is worthless. Prefer `fix: widen viewBox so the stroke stops
clipping` — describe the visible outcome, not the edit.

## G8. Never commit renders

PNG previews go to a temp dir. `.gitignore` covers `*.png` as a backstop; do not rely on
it, and do not add exceptions to ship a raster. If a raster deliverable is genuinely
needed, that is a decision to raise, not a file to sneak in.
