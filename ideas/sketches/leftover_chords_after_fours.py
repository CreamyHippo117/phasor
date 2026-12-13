"""Throwaway still for the idea card `leftover_chords_after_fours` (scene-brainstorm).

The nonzero residues mod 11 (left) and mod 13 (right) on a ring with 0 at the top (left out),
so x and -x are mirror images. Each family {x, -x, 1/x, -1/x} is a trapezoid (faint: these are
the ones that get eaten four dots at a time). What is left is flat chords only: {1, 10} mod 11;
{1, 12} and {5, 8} mod 13, where 1/5 = 8 = -5, so 5 x 5 = -1.

Run:  uv run python ideas/sketches/leftover_chords_after_fours.py
"""

from pathlib import Path

import numpy as np

from phasor import Dot, Line, Scene, Text

R = 2.4

s = Scene("leftover_chords_after_fours", look="none")
s.set("camera.height", 8)


def at(p, x, cx):
    a = np.pi / 2 - 2 * np.pi * x / p
    return (cx + R * np.cos(a), -0.2 + R * np.sin(a))


def families(p):
    inv = {x: pow(x, -1, p) for x in range(1, p)}
    seen, out = set(), []
    for x in range(1, p):
        if x in seen:
            continue
        fam = sorted({x, p - x, inv[x], p - inv[x]})
        seen.update(fam)
        out.append(fam)
    return out


def ring(p, cx):
    tag = f"m{p}"
    top = at(p, 0, cx)
    s.add(Dot(id=f"{tag}_zero", pos=top, r=0.04, style={"color": "muted"}))
    for x in range(1, p):
        s.add(Dot(id=f"{tag}_dot_{x}", pos=at(p, x, cx), r=0.07, style={"color": "primary"}))
        lx, ly = at(p, x, cx)
        ox, oy = (lx - cx) * 0.13, (ly + 0.2) * 0.13
        s.add(
            Text(
                id=f"{tag}_lab_{x}",
                text=str(x),
                pos=(lx + ox, ly + oy),
                style={"size": "annotation"},
            )
        )
    for i, fam in enumerate(families(p)):
        if len(fam) == 4:  # trapezoid: a, b on top, then the mirror pair below, in ring order
            a, b, c, d = fam
            pts = [at(p, v, cx) for v in (a, b, c, d, a)]
            s.add(
                Line(
                    id=f"{tag}_trap_{i}", points=pts, style={"color": "muted", "stroke": "hairline"}
                )
            )
        else:
            a, b = fam
            s.add(
                Line(
                    id=f"{tag}_chord_{i}",
                    points=[at(p, a, cx), at(p, b, cx)],
                    style={"color": "highlight", "stroke": "bold"},
                )
            )
    s.add(
        Text(
            id=f"{tag}_title",
            text=f"mod {p}: {p - 1} dots",
            pos=(cx, 3.35),
            style={"size": "label"},
        )
    )


ring(11, -3.6)
ring(13, 3.6)
s.add(
    Text(
        id="m11_note",
        text="one chord left: {1, 10}",
        pos=(-3.6, -3.4),
        style={"size": "annotation"},
    )
)
s.add(
    Text(
        id="m13_note",
        text="two left: {1, 12} and {5, 8}   (1/5 = 8 = -5, so 5 x 5 = -1)",
        pos=(3.6, -3.4),
        style={"size": "annotation"},
    )
)

if __name__ == "__main__":
    from phasor.render.output import save_png

    save_png(Path(__file__).with_suffix(".png"), s.engine.still(0.0, (1600, 900)))
