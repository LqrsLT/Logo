#!/usr/bin/env python3
"""Generate the Zelf one-line mark from true circular arcs.

Every segment of the output path is an SVG `A` command. No Beziers, no straight
line. draw.io cannot express this: a `curved=1` edge interpolates quadratics
through waypoints, which is why the hand-drawn lineages have a lumpy ring and
four kinks at the old weave crossings.

Run it and answer the prompts; Enter takes the default:

    .venv/bin/python src/logo-oneline-arc.py

Geometry is in `.claude/skills/logo-geometry/SKILL.md`; the trade against the
other two lineages is in `.claude/docs/brand.md`.
"""

import math
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

try:
    from rich.console import Console
    from rich.panel import Panel
    from rich.prompt import Confirm, FloatPrompt, Prompt
    from rich.table import Table
    from rich.text import Text
except ModuleNotFoundError:
    sys.exit(
        "rich is missing. Set the venv up once:\n"
        "    python3 -m venv .venv && .venv/bin/python -m pip install -r requirements.txt\n"
        "then run this with .venv/bin/python."
    )

# Arbitrary origin. The viewBox is built around it, so it never shows.
CENTRE = (273.0, 320.5)
SLACK = 1.0  # extra viewBox margin beyond the stroke halo

DIST = Path(__file__).resolve().parent.parent / "dist"

DEFAULT_RING = 103.0  # ring radius; the four anchors sit on it at 45 deg
DEFAULT_GAP = 28.0  # ring opening in degrees, anchored at BR, opening upward
DEFAULT_SAGITTA = 22.0  # how far a petal arc bows off its chord at midpoint
DEFAULT_STROKE = 6.0
DEFAULT_COLOR = "#FFFFFF"
DEFAULT_NAME = "logo-oneline-arc"

# The CSS named colours SVG accepts. Kept as data because the stdlib has no such
# list and pulling a package in for 148 strings is not worth a second dependency.
CSS_COLORS = frozenset(
    [
        "aliceblue",
        "antiquewhite",
        "aqua",
        "aquamarine",
        "azure",
        "beige",
        "bisque",
        "black",
        "blanchedalmond",
        "blue",
        "blueviolet",
        "brown",
        "burlywood",
        "cadetblue",
        "chartreuse",
        "chocolate",
        "coral",
        "cornflowerblue",
        "cornsilk",
        "crimson",
        "cyan",
        "darkblue",
        "darkcyan",
        "darkgoldenrod",
        "darkgray",
        "darkgreen",
        "darkgrey",
        "darkkhaki",
        "darkmagenta",
        "darkolivegreen",
        "darkorange",
        "darkorchid",
        "darkred",
        "darksalmon",
        "darkseagreen",
        "darkslateblue",
        "darkslategray",
        "darkslategrey",
        "darkturquoise",
        "darkviolet",
        "deeppink",
        "deepskyblue",
        "dimgray",
        "dimgrey",
        "dodgerblue",
        "firebrick",
        "floralwhite",
        "forestgreen",
        "fuchsia",
        "gainsboro",
        "ghostwhite",
        "gold",
        "goldenrod",
        "gray",
        "green",
        "greenyellow",
        "grey",
        "honeydew",
        "hotpink",
        "indianred",
        "indigo",
        "ivory",
        "khaki",
        "lavender",
        "lavenderblush",
        "lawngreen",
        "lemonchiffon",
        "lightblue",
        "lightcoral",
        "lightcyan",
        "lightgoldenrodyellow",
        "lightgray",
        "lightgreen",
        "lightgrey",
        "lightpink",
        "lightsalmon",
        "lightseagreen",
        "lightskyblue",
        "lightslategray",
        "lightslategrey",
        "lightsteelblue",
        "lightyellow",
        "lime",
        "limegreen",
        "linen",
        "magenta",
        "maroon",
        "mediumaquamarine",
        "mediumblue",
        "mediumorchid",
        "mediumpurple",
        "mediumseagreen",
        "mediumslateblue",
        "mediumspringgreen",
        "mediumturquoise",
        "mediumvioletred",
        "midnightblue",
        "mintcream",
        "mistyrose",
        "moccasin",
        "navajowhite",
        "navy",
        "oldlace",
        "olive",
        "olivedrab",
        "orange",
        "orangered",
        "orchid",
        "palegoldenrod",
        "palegreen",
        "paleturquoise",
        "palevioletred",
        "papayawhip",
        "peachpuff",
        "peru",
        "pink",
        "plum",
        "powderblue",
        "purple",
        "rebeccapurple",
        "red",
        "rosybrown",
        "royalblue",
        "saddlebrown",
        "salmon",
        "sandybrown",
        "seagreen",
        "seashell",
        "sienna",
        "silver",
        "skyblue",
        "slateblue",
        "slategray",
        "slategrey",
        "snow",
        "springgreen",
        "steelblue",
        "tan",
        "teal",
        "thistle",
        "tomato",
        "turquoise",
        "violet",
        "wheat",
        "white",
        "whitesmoke",
        "yellow",
        "yellowgreen",
    ]
)

HEX_COLOR = re.compile(
    r"#(?:[0-9a-f]{3}|[0-9a-f]{4}|[0-9a-f]{6}|[0-9a-f]{8})\Z", re.IGNORECASE
)
FUNC_COLOR = re.compile(
    r"(?:rgb|rgba|hsl|hsla)\(\s*[0-9a-z.,%\s/+-]+\)\Z", re.IGNORECASE
)
DEFAULT_SIZES = "32,64,128,256,512,1024"

console = Console()


def on_ring(deg, ring):
    """Point on the ring at `deg`, measured in screen angles (y grows down)."""
    cx, cy = CENTRE
    a = math.radians(deg)
    return cx + ring * math.cos(a), cy + ring * math.sin(a)


def arc_radius(chord, sagitta):
    """Radius of the circle cutting `chord` with the given bow height."""
    return (chord * chord / 4 + sagitta * sagitta) / (2 * sagitta)


def build(ring, gap, sagitta, stroke, color):
    """The mark as a standalone SVG document."""
    cx, cy = CENTRE

    # Anchors on the diagonals. Opposite pairs are a diameter apart, so each
    # petal chord is exactly twice the ring radius.
    tr, tl, bl, br = (on_ring(d, ring) for d in (-45, -135, 135, 45))
    tail = on_ring(45 - gap, ring)
    petal = arc_radius(2 * ring, sagitta)

    def arc(radius, sweep, point):
        return f"A {radius:.2f} {radius:.2f} 0 0 {sweep} {point[0]:.2f} {point[1]:.2f}"

    # An Eulerian path, so the mark draws in one motion. Each lens leaves on its
    # far side and returns on its near one, so a draw-on animation never doubles back.
    d = " ".join(
        [
            f"M {tail[0]:.2f} {tail[1]:.2f}",
            arc(ring, 0, tr),  # ring, right stub, from the free tail up to TR
            arc(ring, 0, tl),  # ring, top
            arc(ring, 0, bl),  # ring, left
            arc(petal, 0, tr),  # petal BL->TR, bowing out to the lower right
            arc(petal, 0, bl),  # petal TR->BL, bowing out to the upper left
            arc(ring, 0, br),  # ring, bottom, closes onto BR
            arc(petal, 0, tl),  # petal BR->TL, bowing out to the upper right
            arc(petal, 0, br),  # petal TL->BR, bowing out to the lower left
        ]
    )

    # Petals bow only `sagitta` off the centre, so they stay inside the ring.
    # That makes the bounds the circle's, plus half a stroke for the round cap.
    edge = ring + stroke / 2 + SLACK
    side = round(2 * edge)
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


# Piped or redirected input takes every default silently, so the deliverable
# still regenerates from a script or a hook.
INTERACTIVE = sys.stdin.isatty()


def explain(label, blurb, hint=""):
    """Show an option's heading and what it actually moves, above the input line."""
    body = Text(blurb, style="dim")
    if hint:
        body.append(f"\n{hint}", style="cyan")
    console.print(
        Panel(body, title=f"[bold]{label}", title_align="left", border_style="grey37")
    )


def ask_number(label, blurb, default, low=None, high=None, unit=""):
    """Ask for a number, re-prompting until it parses and sits inside the bounds."""
    if not INTERACTIVE:
        return default

    bounds = []
    if low is not None:
        bounds.append(f"greater than {low:g}")
    if high is not None:
        bounds.append(f"less than {high:g}")
    explain(label, blurb, ", ".join(filter(None, [unit, " and ".join(bounds)])))

    while True:
        value = FloatPrompt.ask("  value", default=default, console=console)
        if low is not None and value <= low:
            console.print(f"  [red]needs to be greater than {low:g}")
        elif high is not None and value >= high:
            console.print(f"  [red]needs to be less than {high:g}")
        else:
            return value


def ask_text(label, blurb, default, hint=""):
    if not INTERACTIVE:
        return default
    explain(label, blurb, hint)
    return Prompt.ask("  value", default=default, console=console)


def normalise_color(raw):
    """Return `raw` as a valid SVG paint value, or None if it is not one.

    Bare hex gains the '#' it is missing, which is the mistake everyone makes.
    """
    text = raw.strip()
    if not text:
        return None

    lowered = text.lower()
    if lowered == "currentcolor":
        return "currentColor"
    if lowered in ("none", "transparent") or lowered in CSS_COLORS:
        return lowered
    if FUNC_COLOR.match(text):
        return text

    candidate = text if text.startswith("#") else f"#{text}"
    if HEX_COLOR.match(candidate):
        return "#" + candidate[1:].upper()
    return None


def ask_color(label, blurb, default):
    """Ask for a colour, re-prompting until it is one SVG will actually render."""
    if not INTERACTIVE:
        return default
    explain(label, blurb, "hex, a CSS name, rgb()/hsl(), currentColor or none")
    while True:
        raw = Prompt.ask("  colour", default=default, console=console)
        color = normalise_color(raw)
        if color is None:
            console.print(f"  [red]{raw!r} is not a colour SVG will render")
            continue
        if color != raw.strip():
            console.print(f"  [dim]using {color}")
        return color


def ask_name(label, blurb, default):
    """Ask for a bare file stem. Directories and a trailing .svg are stripped."""
    if not INTERACTIVE:
        return default
    explain(label, blurb, f"name only, written into {DIST}")
    while True:
        raw = Prompt.ask("  name", default=default, console=console)
        stem = Path(raw.strip()).name.removesuffix(".svg")
        if stem and stem not in (".", ".."):
            return stem
        console.print("  [red]needs a file name")


def ask_yes(label, blurb, default=False):
    if not INTERACTIVE:
        return default
    explain(label, blurb)
    return Confirm.ask("  render", default=default, console=console)


def summarise(ring, gap, sagitta, stroke, color, svg_path):
    """Echo the chosen geometry so the numbers behind the file are visible."""
    petal = arc_radius(2 * ring, sagitta)
    side = round(2 * (ring + stroke / 2 + SLACK))

    table = Table(show_header=False, box=None, padding=(0, 2, 0, 0))
    table.add_column(style="dim")
    table.add_column(overflow="fold")  # never truncate the path we just wrote
    table.add_row("ring radius", f"{ring:g}")
    table.add_row("gap", f"{gap:g}°")
    table.add_row("petal arc radius", f"{petal:.2f}  (derived from bow {sagitta:g})")
    table.add_row("stroke", f"{stroke:g}")
    table.add_row("colour", color)
    table.add_row("natural size", f"{side}×{side} px")
    table.add_row("written", str(svg_path.relative_to(DIST.parent)))
    console.print(
        Panel(table, title="[bold]result", title_align="left", border_style="green")
    )


def main():
    console.print(
        Panel(
            Text.from_markup(
                "Every segment is a true circular arc.\n"
                "[dim]Press Enter to accept the default shown in each prompt.[/dim]"
            ),
            title="[bold]Zelf mark, arc build",
            title_align="left",
            border_style="cyan",
        )
    )

    ring = ask_number(
        "Ring radius",
        "The circle everything hangs off. All four anchors sit on it at 45 degrees, "
        "so this scales the whole mark. 103 is the shipped value.",
        DEFAULT_RING,
        low=0,
        unit="units",
    )
    gap = ask_number(
        "Ring gap",
        "The opening at the lower right, measured from the bottom-right anchor upward. "
        "The hand-drawn lineages carry about 10; the arc mark ships 28. Past roughly 45 "
        "it stops reading as a ring and becomes a broken C.",
        DEFAULT_GAP,
        low=0,
        high=360,
        unit="degrees",
    )
    sagitta = ask_number(
        "Petal bow",
        "How far each petal arc bows off its chord at the midpoint, so how fat the X's "
        "lenses are. Smaller gives a thinner, sharper X; larger rounds the petals out "
        "toward the ring.",
        DEFAULT_SAGITTA,
        low=0,
        unit="units",
    )
    stroke = ask_number(
        "Stroke width",
        "Line weight, in the same units as the radius. The viewBox grows with it so the "
        "round caps never clip.",
        DEFAULT_STROKE,
        low=0,
        unit="units",
    )
    color = ask_color(
        "Stroke colour",
        "The mark ships white for dark backgrounds. A bare hex like 000000 is fine, the "
        "'#' gets added for you. Use currentColor to inherit from whatever embeds it.",
        DEFAULT_COLOR,
    )
    name = ask_name(
        "File name",
        "An existing file of this name is overwritten.",
        DEFAULT_NAME,
    )

    svg_path = DIST / f"{name}.svg"
    DIST.mkdir(parents=True, exist_ok=True)
    svg_path.write_text(build(ring, gap, sagitta, stroke, color))
    summarise(ring, gap, sagitta, stroke, color, svg_path)

    if not ask_yes(
        "Render PNGs?",
        "Rasterise the result with rsvg-convert so you can look at it. Previews only; "
        "they must never be committed.",
    ):
        return

    out_dir = Path(
        ask_text(
            "PNG directory",
            "Defaults to a temp directory, deliberately outside the repo. Renders are "
            "throwaway and do not belong in git.",
            str(Path(tempfile.gettempdir()) / "zelf-logo"),
        )
    )
    sizes = [
        int(float(s))
        for s in ask_text(
            "PNG sizes",
            "Comma-separated pixel widths. The mark holds down to 32; at 16 the centre "
            "muds into a blob.",
            DEFAULT_SIZES,
        ).split(",")
        if s.strip()
    ]
    background = ask_text(
        "PNG background",
        "Any CSS colour, or none for transparent. A white mark on transparent looks blank "
        "in most image viewers, so pass a dark colour to eyeball it.",
        "none",
    )

    for path in render_pngs(svg_path, out_dir, sizes, background):
        console.print(f"  wrote [green]{path}")


if __name__ == "__main__":
    main()
