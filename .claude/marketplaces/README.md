# marketplaces/

Reserved for plugin marketplace configurations.

Currently empty. The one marketplace this repo uses is declared inline in
`.claude/settings.json`:

```json
"extraKnownMarketplaces": {
  "claude-kit": {
    "source": { "source": "github", "repo": "LarsLT/claude-kit" }
  }
}
```

Run `/plugin` after cloning to sync `core@claude-kit` and `design@claude-kit`.

Reference: https://docs.claude.com/en/docs/claude-code/plugin-marketplaces
