# plugins/

Reserved for local plugins committed alongside the project.

Currently empty, and likely to stay that way. This repo's plugins come from the
`claude-kit` marketplace (`core` and `design`), declared in `.claude/settings.json` under
`enabledPlugins`. Anything reusable should go there rather than here — a logo repo is not
where shared tooling should live.

Individual agents, commands, and skills live in their own top-level folders inside
`.claude/`.

Reference: https://docs.claude.com/en/docs/claude-code/plugins
