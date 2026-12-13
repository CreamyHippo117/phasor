"""Throwaway still for the idea card `two_baselines_one_line_on_a_torus` (scene-brainstorm).

Each square is a torus (opposite edges glued): x is the phase of one antenna pair, y the
phase of the other, both mod 2pi. As the target direction sweeps across the field of view
(s = sin(theta) from -0.97 to 0.97) the phase pair draws a straight line of slope d2/d1 that
wraps through the edges. Directions left of boresight are drawn in one colour, right of it
in another.

Left, pairs 1 and 2 wavelengths apart: the right half of the sweep lies exactly on top of
the left half (gcd 1 wavelength), so every phase reading has two directions. Right, pairs
1.5 and 2 wavelengths apart (gcd 0.5): parallel strands that never touch, one direction
per point.

Run:  uv run python ideas/sketches/two_baselines_one_line_on_a_torus.py
"""

from pathlib import Path

import numpy as np

from phasor import Dot, Line, Scene, Text

L = 4.6  # side of each square
S_MAX = 0.97

s = Scene("two_baselines_one_line_on_a_torus", look="none")
s.set("camera.height", 8)


def to_xy(cx, u, v):
    return (cx - L / 2 + L * u, -0.3 - L / 2 + L * v)


def strands(d1, d2, s0, s1):
    """Pieces of the wrapped line (d1 s, d2 s) mod 1, cut where it leaves the square."""
    ss = np.linspace(s0, s1, 6000)
    u, v = np.mod(d1 * ss, 1.0), np.mod(d2 * ss, 1.0)
    cut = np.flatnonzero((np.abs(np.diff(u)) > 0.5) | (np.abs(np.diff(v)) > 0.5)) + 1
    for a, b in zip(np.r_[0, cut], np.r_[cut, len(ss)], strict=True):
        if b - a >= 2:
            yield u[a:b], v[a:b]


def panel(tag, cx, d1, d2, title, note):
    corners = [(0, 0), (1, 0), (1, 1), (0, 1), (0, 0)]
    s.add(
        Line(
            id=f"{tag}_edge",
            points=[to_xy(cx, a, b) for a, b in corners],
            style={"color": "muted"},
        )
    )
    for side, (s0, s1), color, stroke in (
        ("right", (0.0, S_MAX), "accent", "bold"),
        ("left", (-S_MAX, 0.0), "primary", "regular"),
    ):
        for i, (u, v) in enumerate(strands(d1, d2, s0, s1)):
            pts = [to_xy(cx, a, b) for a, b in zip(u[::40], v[::40], strict=True)]
            pts.append(to_xy(cx, u[-1], v[-1]))
            s.add(
                Line(
                    id=f"{tag}_{side}_{i}",
                    points=pts,
                    style={"color": color, "stroke": stroke},
                )
            )
    s.add(Text(id=f"{tag}_title", text=title, pos=(cx, 2.75), style={"size": "label"}))
    s.add(Text(id=f"{tag}_note", text=note, pos=(cx, -3.25), style={"size": "annotation"}))
    s.add(
        Text(
            id=f"{tag}_x",
            text="phase, pair 1",
            pos=(cx, -0.3 - L / 2 - 0.3),
            style={"size": "annotation", "color": "muted"},
        )
    )


def reading(tag, cx, d1, d2, s_val, label, dy):
    u, v = np.mod(d1 * s_val, 1.0), np.mod(d2 * s_val, 1.0)
    x, y = to_xy(cx, u, v)
    s.add(Dot(id=f"{tag}_dot", pos=(x, y), r=0.09, style={"color": "highlight"}))
    s.add(
        Text(
            id=f"{tag}_lab",
            text=label,
            pos=(x + 0.95, y + dy),
            style={"size": "annotation", "color": "highlight"},
        )
    )


def deg(s_val):
    return np.degrees(np.arcsin(s_val))


panel(
    "p12",
    -3.4,
    1.0,
    2.0,
    "pairs 1 and 2 wavelengths apart",
    "the right half retraces the left: two directions per reading",
)
panel(
    "p15",
    3.4,
    1.5,
    2.0,
    "pairs 1.5 and 2 wavelengths apart",
    "parallel strands never meet: one direction per reading",
)
reading("p12_a", -3.4, 1.0, 2.0, -0.3, f"{deg(-0.3):+.0f} or {deg(0.7):+.0f} deg", 0.25)
reading("p15_a", 3.4, 1.5, 2.0, -0.3, f"{deg(-0.3):+.0f} deg only", 0.25)

if __name__ == "__main__":
    from phasor.render.output import save_png

    save_png(Path(__file__).with_suffix(".png"), s.engine.still(0.0, (1600, 900)))
