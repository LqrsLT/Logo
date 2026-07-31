---
description: Start a new logo variant on a branch with a plan. Usage / new-variant <slug>
---

Set up work on a new variant of the mark named `$ARGUMENTS` — a recolour, a light-
background version, a simplified small-size version, a weave/one-line conversion.

Before generating anything, read `.claude/docs/brand.md` and `.claude/docs/assets.md`.
A variant that violates the mark's intent is worse than no variant.

## Steps

1. **Ask which lineage** it derives from, if not obvious from context: the weave
   (`src/logo-weave.drawio`, 12 edges) or the one-line (`src/logo-oneline.drawio`,
   single stroke). They do not sync, so this is a real fork.

2. **Branch.** `git checkout -b variant/$ARGUMENTS` off `master` (`rules/git.md` G6).

3. **Write the plan** to `.claude/dev/active/$ARGUMENTS/PLAN.md` before touching a file —
   template in `.claude/dev/active/README.md`. For a variant, the plan must answer:
   - What problem does this variant solve that the existing files don't?
   - Which lineage, and does the change need to land in the other one too?
   - What background(s) is it for, and what colour does it hardcode?
   - What would make it good enough to replace an existing file, versus sit alongside it?

4. **Copy the source**, don't start from the SVG:
   `cp src/logo-oneline.drawio src/logo-$ARGUMENTS.drawio`. Change the `<diagram id>` so
   the two files don't collide when opened together.

5. **Iterate**: edit the `.drawio`, `/export-svg`, `/preview`, look, adjust. Commit each
   step that produces a visibly different result (`rules/git.md` G7 — say what changed
   visually).

6. **When it lands**, promote anything durable into `.claude/docs/assets.md` (the new file
   and its role) and `brand.md` (if the variant resolves an open question), then
   `git mv .claude/dev/active/$ARGUMENTS .claude/dev/closed/$ARGUMENTS`.

## Naming

`logo-<lineage>-<variant>.drawio` in `src/`, and its export as
`logo-<lineage>-<variant>.svg` in `dist/`. A variant that isn't meant to ship yet stays in
`experiments/` until it is. Role decides the folder; the filename carries the lineage.
