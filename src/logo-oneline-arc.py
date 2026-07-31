#!/usr/bin/env python3
"""Generate the Zelf one-line mark from true circular arcs.

Every segment of the output path is an SVG `A` command. No Beziers, no straight
line. draw.io cannot express this: a `curved=1` edge interpolates quadratics
through waypoints, which is why the hand-drawn lineages have a lumpy ring and
four kinks at the old weave crossings.

Run it and answer the prompts; Enter takes the default:

    python3 src/logo-oneline-arc.py

Geometry is in `.claude/skills/logo-geometry/SKILL.md`; the trade against the
other two lineages is in `.claude/docs/brand.md`.
"""

import math
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

# Arbitrary origin. The viewBox is built around it, so it never shows.
CENTRE = (273.0, 320.5)
SLACK = 1.0  # extra viewBox margin beyond the stroke halo

DEFAULT_RING = 103.0  # ring radius; the four anchors sit on it at 45 deg
DEFAULT_GAP = 28.0  # ring opening in degrees, anchored at BR, opening upward
DEFAULT_SAGITTA = 22.0  # how far a petal arc bows off its chord at midpoint
DEFAULT_STROKE = 6.0
DEFAULT_COLOR = "#FFFFFF"
DEFAULT_SVG = "dist/logo-oneline-arc.svg"
DEFAULT_SIZES = "32,64,128,256,512,1024"


def on_ring(deg, ring):
    """Point on the ring at `deg`, measured in screen angles (y grows down)."""
    cx, cy = CENTRE
    a = math.radians(deg)
    return cx + ring * math.cos(a), cy + ring * math.sin(a)


def arc_radius(chord, sagitta):
    """Radius of the circle cutting `chord` with the given bow height."""
    return (chord * chord / 4 + sagitta * sagitta) / (2 * sagitta)


def build(ring, gap, sagitta, stroke, color, size=None):
    """The mark as a standalone SVG document.

    `size` is the width and height in px the SVG reports; it only scales how the
    file displays by default. Pass None for the natural size, where one user unit
    renders as one px.
    """
    cx, cy = CENTRE

    # Anchors on the diagonals. Opposite pairs are a diameter apart, so each
    # petal chord is exactly twice the ring radius.
    tr, tl, bl, br = (on_ring(d, ring) for d in (-45, -135, 135, 45))
    tail = on_ring(45 - gap, ring)
    petal = arc_radius(2 * ring, sagitta)

    def arc(radius, sweep, point):
        return f"A {radius:.2f} {radius:.2f} 0 0 {sweep} {point[0]:.2f} {point[1]:.2f}"

    # An Eulerian path, so the mark draws in one motion. Reorder these and it
    # stops being a single unbroken stroke.
    d = " ".join(
        [
            f"M {tail[0]:.2f} {tail[1]:.2f}",
            arc(ring, 0, tr),  # ring, right stub, from the free tail up to TR
            arc(ring, 0, tl),  # ring, top
            arc(ring, 0, bl),  # ring, left
            arc(petal, 1, tr),  # petal BL->TR, bowing out to the lower right
            arc(petal, 1, bl),  # petal TR->BL, bowing out to the upper left
            arc(ring, 0, br),  # ring, bottom, closes onto BR
            arc(petal, 1, tl),  # petal BR->TL, bowing out to the upper right
            arc(petal, 1, br),  # petal TL->BR, bowing out to the lower left
        ]
    )

    # Petals bow only `sagitta` off the centre, so they stay inside the ring.
    # That makes the bounds the circle's, plus half a stroke for the round cap.
    edge = ring + stroke / 2 + SLACK
    side = size if size else round(2 * edge)
    view_box = f"{cx - edge:.2f} {cy - edge:.2f} {2 * edge:.2f} {2 * edge:.2f}"

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{side}" height="{side}"'
        f' viewBox="{view_box}">\n'
        f'  <path d="{d}" fill="none" stroke="{color}" stroke-width="{stroke:g}"'
        f' stroke-linecap="round" stroke-linejoin="round"/>\n'
        f"</svg>\n"
    )


def render_pngs(svg_path, out_dir, sizes, background):
    """Rasterise `svg_path` at each size with rsvg-convert. Returns paths written.

    PNGs are throwaway previews and must not be committed, so `out_dir` defaults
    to a temp directory. Sending it into the repo is a deliberate act.
    """
    if shutil.which("rsvg-convert") is None:
        raise SystemExit(
            "rsvg-convert not found; it is the only renderer this repo uses"
        )

    out_dir.mkdir(parents=True, exist_ok=True)
    written = []
    for size in sizes:
        png = out_dir / f"{svg_path.stem}-{size}.png"
        subprocess.run(
            [
                "rsvg-convert",
                "-b",
                background,
                "-w",
                str(size),
                "-o",
                str(png),
                str(svg_path),
            ],
            check=True,
        )
        written.append(png)
    return written


def ask(prompt, default):
    """Ask for one value. A blank reply or a non-interactive run takes the default."""
    if not sys.stdin.isatty():
        return str(default)
    return input(f"{prompt} [{default}]: ").strip() or str(default)


def ask_number(prompt, default, low=None, high=None):
    """Ask for a number, re-prompting until it parses and sits inside the bounds."""
    while True:
        raw = ask(prompt, default)
        try:
            value = float(raw)
        except ValueError:
            print(f"  {raw!r} is not a number")
            continue
        if low is not None and value <= low:
            print(f"  needs to be greater than {low:g}")
        elif high is not None and value >= high:
            print(f"  needs to be less than {high:g}")
        else:
            return value


def ask_yes(prompt, default="n"):
    return ask(prompt, default).lower().startswith("y")


def main():
    print("Zelf mark, arc build. Press Enter to take the default.\n")

    ring = ask_number("Ring radius", DEFAULT_RING, low=0)
    gap = ask_number("Ring gap in degrees", DEFAULT_GAP, low=0, high=360)
    sagitta = ask_number("Petal bow off the chord", DEFAULT_SAGITTA, low=0)
    stroke = ask_number("Stroke width", DEFAULT_STROKE, low=0)
    color = ask("Stroke colour", DEFAULT_COLOR)

    natural = round(2 * (ring + stroke / 2 + SLACK))
    size = int(ask_number("SVG width and height in px", natural, low=0))

    svg = build(ring, gap, sagitta, stroke, color, size)

    svg_path = Path(ask("\nSVG output path", DEFAULT_SVG))
    svg_path.parent.mkdir(parents=True, exist_ok=True)
    svg_path.write_text(svg)
    print(f"wrote {svg_path}")

    if not ask_yes("\nRender PNGs too?"):
        return

    out_dir = Path(ask("PNG directory", Path(tempfile.gettempdir()) / "zelf-logo"))
    sizes = [
        int(float(s)) for s in ask("PNG sizes", DEFAULT_SIZES).split(",") if s.strip()
    ]
    background = ask("PNG background, 'none' is transparent", "none")

    for path in render_pngs(svg_path, out_dir, sizes, background):
        print(f"wrote {path}")


if __name__ == "__main__":
    main()
