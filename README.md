# Logo

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="dist/logo-oneline-arc.svg" />
    <img src="dist/logo-oneline-arc-tile.svg" width="180" alt="The mark: an open ring around a four-petal X, drawn as one line" />
  </picture>
</p>

The mark on [larstokkie.com](https://larstokkie.com): a ring, opened at the lower right,
around a four-petal X. It is drawn as line work only, with no fill and no type.

The version the site uses is not drawn by hand. A Python script builds it from a few
numbers, every segment is a true circular arc, and the whole mark is one unbroken
stroke.

## How the arc version is built

`src/logo-oneline-arc.py` lays the mark out like this:

- The ring is one circle, radius 103, opened by a 28 degree gap at the lower right.
- Four anchors sit on the ring at 45, 135, 225 and 315 degrees, so each diagonal is a
  diameter.
- Each petal is a circular arc that bows 22 units off its diameter. Its radius follows
  from the chord and that bow, so nothing is placed by eye.
- Every segment is an SVG `A` command. No Béziers, no straight lines.
- The path is one stroke from one end of the gap to the other, an Eulerian path through
  the four anchors. Each lens leaves on its far side and comes back on its near side, so
  a `stroke-dasharray` draw-on animation reads as one motion and never doubles back.

That last point is what the site relies on: its logo is this mark built with a ring of
100, and it animates that single path drawing itself in. The favicon is the same mark on
a dark tile, `dist/logo-oneline-arc-tile.svg`.

## Running the generator

```bash
python3 -m venv .venv && .venv/bin/python -m pip install -r requirements.txt
.venv/bin/python src/logo-oneline-arc.py
```

It asks for each option in turn and says what the option moves before asking. Enter
takes the default.

| Prompt         | Default            | What it moves                                     |
| -------------- | ------------------ | ------------------------------------------------- |
| Ring radius    | `103`              | the circle everything hangs off, so the whole mark |
| Ring gap       | `28`               | degrees of opening at the lower right             |
| Petal bow      | `22`               | how fat the X's lenses are                        |
| Stroke width   | `6`                | line weight, the viewBox grows with it            |
| Stroke colour  | `#FFFFFF`          | any CSS colour, checked before it is written      |
| File name      | `logo-oneline-arc` | the output name, always written into `dist/`      |
| Render PNGs?   | `n`                | optional previews through `rsvg-convert`          |

The colour is validated rather than taken on trust: hex, the CSS named colours,
`rgb()`/`hsl()`, `currentColor`, `none` and `transparent` pass, and a bare `000000` gets
its missing `#`. The file name is cut down to a bare name, so output cannot land outside
`dist/`.

Without a terminal (a pipe, CI, a hook) it takes every default silently, so this
regenerates the shipped file byte for byte:

```bash
.venv/bin/python src/logo-oneline-arc.py </dev/null
```

`rich` draws the prompts and is the only dependency. PNG previews need `rsvg-convert` and
go to a temp directory, never into the repo.

## Files

| Path                                   | What it is                                                         |
| -------------------------------------- | ------------------------------------------------------------------ |
| `src/logo-oneline-arc.py`              | the generator                                                      |
| `dist/logo-oneline-arc.svg`            | its output with the defaults, white stroke for dark backgrounds    |
| `dist/logo-oneline-arc-tile.svg`       | the larstokkie.com favicon: the mark on a dark rounded tile        |
| `src/logo-oneline.drawio`, `dist/logo-oneline.svg` | the hand-drawn one-line version the generator replaced |
| `src/logo-weave.drawio`, `dist/logo-weave.svg`     | the original: 12 separate edges with gaps where the lines cross, so they read as woven |
| `experiments/`                         | the one-line version as a draw.io stencil                          |

The two hand-drawn versions stay because each keeps something the arc version gave up:
the weave has the over-and-under depth, and both have the small irregularities of a line
drawn by hand.

`.claude/` holds the working notes and rules for editing the mark with Claude Code:
what the mark is, which file is canonical for what, and the SVG rules every committed
file follows.

## License

The generator code is MIT, see [`LICENSE`](LICENSE). The mark itself is not: the shape
the generator draws with its default values, and every drawing in `dist/`, `src/*.drawio`
and `experiments/`, is the personal logo of Lars Tokkie, all rights reserved. Use the
code to make your own marks, not to reuse this one.
