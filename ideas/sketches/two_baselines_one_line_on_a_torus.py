"""Throwaway still for the idea card `two_baselines_one_line_on_a_torus` (scene-brainstorm).

Each square is a torus (opposite edges glued): x is the phase of one antenna pair, y the
phase of the other, both mod 2pi. As the target direction sweeps across the field of view
(s = sin(theta) from -0.97 to 0.97) the phase pair draws a straight line of slope d2/d1 that
wraps through the edges. Hue is the target direction (the dial under each square): where
two hues share one line, one reading has two directions.

Left, pairs 1 and 2 wavelengths apart: the right half of the sweep lies exactly on top of
the left half (gcd 1 wavelength), so every phase reading has two directions. Right, pairs
1.5 and 2 wavelengths apart (gcd 0.5): parallel strands that never touch, one direction
per point.

Prism look; the square's edge is a quiet grey so that only direction is coloured.

Run:  uv run python ideas/sketches/two_baselines_one_line_on_a_torus.py
"""

from pathlib import Path

import numpy as np

from phasor import Dot, Line, Scene, Text

L = 4.2  # side of each square
Y0 = 0.15  # height of the squares' centres
S_MAX = 0.97
RAIL = 0.045  # half the gap between twin rails (world units)
SPAN = 0.8  # share of the hue wheel the sweep covers, so its two ends never look alike


def hue_of(s_val):
    return SPAN * (s_val + S_MAX) / (2 * S_MAX)


s = Scene("two_baselines_one_line_on_a_torus", look="prism")
s.set("camera.height", 8)


def to_xy(cx, u, v):
    return (cx - L / 2 + L * u, Y0 - L / 2 + L * v)


def strands(d1, d2, s0, s1):
    """Pieces of the wrapped line (d1 s, d2 s) mod 1, cut where it leaves the square,
    with the direction (s) at each end of the piece."""
    ss = np.linspace(s0, s1, 6000)
    u, v = np.mod(d1 * ss, 1.0), np.mod(d2 * ss, 1.0)
    cut = np.flatnonzero((np.abs(np.diff(u)) > 0.5) | (np.abs(np.diff(v)) > 0.5)) + 1
    for a, b in zip(np.r_[0, cut], np.r_[cut, len(ss)], strict=True):
        if b - a >= 2:
            yield u[a:b], v[a:b], ss[a], ss[b - 1]


def panel(tag, cx, d1, d2, title, note):
    corners = [(0, 0), (1, 0), (1, 1), (0, 1), (0, 0)]
    s.add(
        Line(
            id=f"{tag}_edge",
            points=[to_xy(cx, a, b) for a, b in corners],
            hue_along=0.0,
            style={"color": "muted", "glow": "none"},
        )
    )
    # the two halves of the sweep as twin rails a hair apart: where they share a line
    # (one reading, two directions) both hues show side by side; glow would add them to white
    nrm = np.array([-d2, d1]) / np.hypot(d1, d2)
    for side, (s0, s1), shift in (("right", (0.0, S_MAX), 1.0), ("left", (-S_MAX, 0.0), -1.0)):
        off = RAIL * shift * nrm
        for i, (u, v, sa, sb) in enumerate(strands(d1, d2, s0, s1)):
            pts = [to_xy(cx, a, b) for a, b in zip(u[::40], v[::40], strict=True)]
            pts.append(to_xy(cx, u[-1], v[-1]))
            s.add(
                Line(
                    id=f"{tag}_{side}_{i}",
                    points=[(x + off[0], y + off[1]) for x, y in pts],
                    hue=hue_of(sa),
                    hue_along=hue_of(sb) - hue_of(sa),
                )
            )
    dial(tag, cx)
    s.add(Text(id=f"{tag}_title", text=title, pos=(cx, 2.75), style={"size": "label"}))
    s.add(Text(id=f"{tag}_note", text=note, pos=(cx, -3.8), style={"size": "annotation"}))
    s.add(
        Text(
            id=f"{tag}_x",
            text="phase, pair 1",
            pos=(cx, Y0 - L / 2 - 0.3),
            style={"size": "annotation", "color": "muted"},
        )
    )


def dial(tag, cx, n=48, r=0.5):
    """The direction key: a half ring from -90 to +90 deg in the strands' hues."""
    c = np.array([cx, Y0 - L / 2 - 1.25])
    ss = np.linspace(-S_MAX, S_MAX, n + 1)
    for i in range(n):
        a0, a1 = np.arcsin(ss[i]), np.arcsin(ss[i + 1])  # angle from boresight (up)
        p0 = c + r * np.array([np.sin(a0), np.cos(a0)])
        p1 = c + r * np.array([np.sin(a1), np.cos(a1)])
        s.add(
            Line(
                id=f"{tag}_dial_{i}",
                points=[tuple(p0), tuple(p1)],
                hue=hue_of(ss[i]),
                hue_along=hue_of(ss[i + 1]) - hue_of(ss[i]),  # 0 would mean one plain colour
                style={"stroke": "bold"},
            )
        )
    for side, sv in (("l", -S_MAX), ("r", S_MAX)):
        a = np.arcsin(sv)
        q = c + (r + 0.32) * np.array([np.sin(a), np.cos(a)])
        s.add(
            Text(
                id=f"{tag}_dial_{side}",
                text=f"{np.degrees(a):+.0f}",
                pos=tuple(q),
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
