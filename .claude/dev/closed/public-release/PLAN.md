# public-release

## Why

Lars, 2026-12-01: the generator goes on larstokkie.com as a project, so this repo goes
public and should read well to a stranger. The portfolio side is planned in
`LqrsLT/Portfolio` under `.claude/dev/active/logo-project/`.

## Approach

- Default branch `variant/oneline-arc` renamed to `main`. Lars lets Claude work on
  `main` and push here, no feature branches.
- Root `README.md` for strangers. `.claude/README.md` stays the tooling overview.
- `LICENSE`: MIT for the generator code, the mark itself all rights reserved.
- `dist/logo-oneline-arc-tile.svg`: the larstokkie.com favicon, light mark on a dark
  rounded tile. It is a shipped asset, and the only file in `dist/` that shows on
  GitHub's light theme, so the README uses it.
- Rules and docs brought up to date: `main`, pushing allowed, eight files, the favicon
  exists, what the tile showed about 16 px.
- On GitHub: description, topics, homepage, public, `main` protected against force
  pushes and deletion. No required PR, it would block pushing to `main`.

## Steps

- [x] Rename the branch
- [x] Tile SVG, rendered and looked at
- [x] README and LICENSE
- [x] Rules and docs
- [x] Push, then the GitHub settings

## Decisions

- No geometry changed. The tile wraps the arc mark at ring 100, gap 28, bow 22,
  stroke 18, exactly as the site ships it.
