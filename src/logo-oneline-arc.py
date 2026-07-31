#!/usr/bin/env python3
"""Generate the Zelf one-line mark from true circular arcs.

Every segment of the output path is an SVG `A` command -- no Beziers, no straight
line. draw.io cannot express this: a `curved=1` edge interpolates quadratics
through waypoints, which is why the hand-drawn lineages have a lumpy ring and
four kinks at the old weave crossings.

    python3 src/logo-oneline-arc.py > dist/logo-oneline-arc.svg

Geometry is in `.claude/skills/logo-geometry/SKILL.md`; the trade against the
other two lineages is in `.claude/docs/brand.md`.
"""

import math
import sys

# --- the whole mark, in six numbers ------------------------------------------

CX, CY = 273.0, 320.5   # ring centre
RING = 103.0            # ring radius; the four anchors sit on it at 45 deg
GAP = 28.0              # ring opening in degrees, anchored at BR, opening upward
SAGITTA = 22.0          # how far a petal arc bows off its chord at midpoint
STROKE = 6.0
COLOR = "#FFFFFF"

SLACK = 1.0             # extra viewBox margin beyond the stroke halo


def on_ring(deg):
    """Point on the ring at `deg`, measured in screen angles (y grows down)."""
    a = math.radians(deg)
    return CX + RING * math.cos(a), CY + RING * math.sin(a)


def arc_radius(chord, sagitta):
    """Radius of the circle cutting `chord` with the given bow height."""
    return (chord * chord / 4 + sagitta * sagitta) / (2 * sagitta)


def build():
    # Anchors on the diagonals. Opposite pairs are a diameter apart, so each
    # petal chord is exactly 2 * RING.
    tr, tl, bl, br = on_ring(-45), on_ring(-135), on_ring(135), on_ring(45)
    tail = on_ring(45 - GAP)
    petal = arc_radius(2 * RING, SAGITTA)

    def arc(radius, sweep, point):
        return f"A {radius:.2f} {radius:.2f} 0 0 {sweep} {point[0]:.2f} {point[1]:.2f}"

    # One unbroken stroke: an Eulerian path whose only degree-1 vertices are the
    # two ends of the gap. Reordering these breaks that, and the mark stops being
    # drawable in a single motion.
    d = " ".join([
        f"M {tail[0]:.2f} {tail[1]:.2f}",
        arc(RING, 0, tr),    # ring, right stub -- from the free tail up to TR
        arc(RING, 0, tl),    # ring, top
        arc(RING, 0, bl),    # ring, left
        arc(petal, 1, tr),   # petal BL->TR, bowing out to the lower right
        arc(petal, 1, bl),   # petal TR->BL, bowing out to the upper left
        arc(RING, 0, br),    # ring, bottom -- closes onto BR
        arc(petal, 1, tl),   # petal BR->TL, bowing out to the upper right
        arc(petal, 1, br),   # petal TL->BR, bowing out to the lower left
    ])

    # Petals bow only SAGITTA off the centre, so they stay well inside the ring:
    # the bounds are the circle's, plus half a stroke for the round cap.
    edge = RING + STROKE / 2 + SLACK
    side = round(2 * edge)
    view_box = f"{CX - edge:.2f} {CY - edge:.2f} {2 * edge:.2f} {2 * edge:.2f}"

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{side}" height="{side}"'
        f' viewBox="{view_box}">\n'
        f'  <path d="{d}" fill="none" stroke="{COLOR}" stroke-width="{STROKE:.0f}"'
        f' stroke-linecap="round" stroke-linejoin="round"/>\n'
        f"</svg>\n"
    )


if __name__ == "__main__":
    sys.stdout.write(build())
