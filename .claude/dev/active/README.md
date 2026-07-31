# dev/active/

One subfolder per in-flight variant or investigation. Persists across sessions so context
survives.

## Layout

```
dev/active/<slug>/
├── PLAN.md          # what + why + steps + decisions
├── NOTES.md         # scratch findings, dead ends, links
└── (sketches, alternate .drawio files, reference images)
```

## When to create one

- A new variant of the mark (recolour, light background, small-size version).
- Converting between the weave and one-line lineages.
- Any change spanning more than one session.

## When NOT to

- One-shot fixes — viewBox correction, colour swap, stripping export cruft. Commit and move on.

## Lifecycle

Active stage of `proposed/ → active/ → closed/`; see `../README.md`.

1. Create the folder with `PLAN.md` when work starts (or `git mv` it in from `proposed/`).
2. Update as decisions get made — `PLAN.md` is the source of truth, not chat.
3. When it lands: promote durable facts to `.claude/docs/`, then `git mv` the folder to
   `dev/closed/<slug>/`. Delete instead only if nothing is worth keeping.

## PLAN.md template

```markdown
# <variant or investigation name>

## Why
<problem this solves, who asked>

## Lineage
<weave (src/logo-weave.drawio) or one-line (src/logo-oneline.drawio) — and does it
need to land in both?>

## Approach
<the chosen design, in 3-10 bullets>

## Steps
- [ ] step 1
- [ ] step 2

## Decisions
- chose X over Y because Z

## Rejected
- tried X, looked wrong at 32 px because Y

## Open questions
- ?
```

The **Rejected** section is not optional for design work. The failed attempts are most of
what a future reader needs.
