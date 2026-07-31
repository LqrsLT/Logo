---
description: Render a logo file at several sizes on dark and light, then look at it. Usage / preview [file]
---

Render `$ARGUMENTS` — default: every `.svg` at the repo root — and **read the resulting
PNGs**. Producing files is not the point; seeing the mark is.

```bash
OUT=$(mktemp -d)
for bg in '#1a1a1a:dark' '#ffffff:light'; do
  for s in 32 128 512; do
    rsvg-convert -b "${bg%:*}" -w $s "<file>" -o "$OUT/$(basename "<file>" .svg)-${bg#*:}-$s.png"
  done
done
echo "$OUT"
```

Temp dir only — never write renders into the repo (`rules/git.md` G8).

Then Read at least the dark-512, dark-32, and light-512 renders and report:

- **What it looks like now**, in one or two sentences. If the change was geometric, say
  what moved visually, not what the diff said.
- **Small size.** At 32 px, do the centre crossings merge? Do the counters fill? Does the
  ring gap still read?
- **Light background.** Every current file strokes white — on light it will be blank. Say
  so rather than describing an empty image.
- **Clipping**, on a transparent render:

  ```bash
  rsvg-convert -b none -w 256 "<file>" -o "$OUT/t.png"
  for c in 256x1+0+0 1x256+0+0; do magick "$OUT/t.png" -alpha extract -crop $c -format '%[fx:maxima]\n' info: ; done
  ```

  Non-zero means the viewBox is cutting the stroke.

For `.drawio` input there is no direct render path — say so and point at the matching
`.svg`, or at `/export-svg` if none exists yet.

For a full design critique rather than a look, use the `logo-critic` agent.
