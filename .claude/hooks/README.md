# hooks/

Reserved for project-local hook scripts, wired in `.claude/settings.json::hooks`.

Currently empty. The one hook this repo runs, `svg-lint`, ships with the `design` plugin
from `claude-kit` — it is general SVG hygiene, not Zelf-specific, so it lives there.

## What svg-lint does

Fires on every `Edit`/`Write` to an `.svg`.

**Blocks (exit 2):** malformed XML · missing `viewBox` on the root `<svg>` · embedded
draw.io `content="&lt;mxfile"` payload · `light-dark()` in a style attribute.

**Warns:** ink touching the canvas edge, i.e. the `viewBox` is clipping the stroke. Passed
back as context rather than a block, since full-bleed is occasionally intentional.

`dist/logo-weave.svg` currently trips both blocking checks — see `docs/known-issues.md`.
That is deliberate: the file is not shippable and edits to it should stop until it's
cleaned.

## Adding a project-local hook

1. Drop the script here, `chmod +x`.
2. Wire it in `settings.json` under the right event matcher, using `$CLAUDE_PROJECT_DIR`.
3. Document it above.

If the hook would be useful in any design repo, put it in `claude-kit`'s `design` plugin
instead.

Reference: https://docs.claude.com/en/docs/claude-code/hooks
