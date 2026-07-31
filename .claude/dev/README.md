# dev/ — work notes lifecycle

One subfolder per idea / variant / investigation. Each lives in one of three stages. A
folder moves through them; it doesn't get copied.

```
proposed/  →  active/  →  closed/
 (idea)       (working)   (done, landed)
```

## Stages

- **`proposed/<slug>/`** — an idea we've discussed but aren't building yet. Park it here
  to sideline it without losing the thinking. Tracked in git so the backlog is shared.
  Promote to `active/` when work starts; delete if we decide against it.

- **`active/<slug>/`** — in-flight work. `PLAN.md` is the source of truth, not chat.
  Tracked in git so work syncs across machines. See `active/README.md` for the template.

- **`closed/<slug>/`** — work that has landed. Move the folder here once it's done. Kept
  as institutional memory: what we tried, what we rejected, why. Before moving, promote
  anything durable into `.claude/docs/`.

## Moving between stages

```bash
git mv .claude/dev/proposed/<slug> .claude/dev/active/<slug>
git mv .claude/dev/active/<slug>   .claude/dev/closed/<slug>
```

All three stages are tracked, so use `git mv` and the history follows. A brand-new
`active/` folder still needs a `git add`.

## Why this matters more for an asset repo

Design work is iterative and most of the record is in *rejected* attempts. A git log of
`fix: adjust waypoints` tells you nothing about why the third attempt at the light
variant was abandoned. `closed/<slug>/PLAN.md` is the only place that survives.

Sketches, alternate `.drawio` files, and reference images belong in the folder alongside
`PLAN.md`. Rendered PNGs still don't — those are throwaway (`rules/git.md` G8).

## When to skip all this

One-shot fixes: a viewBox correction, a colour swap, stripping export cruft. Commit and
move on.
