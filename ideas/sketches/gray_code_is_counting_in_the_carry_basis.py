"""Throwaway still for the idea card `gray_code_is_counting_in_the_carry_basis` (scene-brainstorm).

Left: 4-bit binary counting 0..15, and between each pair of rows the bits that flip (n XOR n+1),
always a run touching the right edge. Middle: the only four runs that ever appear, stacked into a
triangle (a basis of GF(2)^4). Right: each n written in that basis (its coordinates are the Gray
code), and between rows the step, now a single cell.

Run:  uv run python ideas/sketches/gray_code_is_counting_in_the_carry_basis.py
"""

from pathlib import Path

from phasor import Dot, Line, Scene, Text

N, BITS, DY, DX = 16, 4, 0.42, 0.42
TOP = 3.25

s = Scene("gray_code_is_counting_in_the_carry_basis", look="none")
s.set("camera.height", 8)


def bits(n):
    return [(n >> (BITS - 1 - j)) & 1 for j in range(BITS)]  # most significant first


def row_of_cells(prefix, x0, y, values):
    for j, b in enumerate(values):
        lit = bool(b)
        s.add(
            Dot(
                id=f"{prefix}_{j}",
                pos=(x0 + j * DX, y),
                r=0.13 if lit else 0.045,
                style={"color": "highlight" if lit else "muted"},
            )
        )


def bar(name, x0, y, values, color):
    lit = [j for j, b in enumerate(values) if b]
    a, b = x0 + min(lit) * DX - 0.12, x0 + max(lit) * DX + 0.12
    s.add(Line(id=name, points=[(a, y), (b, y)], style={"color": color, "stroke": "bold"}))


BIN_X, STEP_X, BASIS_X, GRAY_X, GSTEP_X = -6.6, -4.4, -1.2, 2.4, 4.6

for n in range(N):
    y = TOP - n * DY
    row_of_cells(f"bin_{n}", BIN_X, y, bits(n))
    g = n ^ (n >> 1)
    row_of_cells(f"gray_{n}", GRAY_X, y, bits(g))
    if n + 1 < N:
        ym = y - DY / 2
        bar(f"step_{n}", STEP_X, ym, bits(n ^ (n + 1)), "secondary")
        changed = g ^ ((n + 1) ^ ((n + 1) >> 1))
        bar(f"gray_step_{n}", GSTEP_X, ym, bits(changed), "secondary")

# The four staircase masks, stacked: the new basis.
for k in range(BITS):
    mask = (1 << (k + 1)) - 1
    y = 1.0 - k * 0.6
    bar(f"basis_{k}", BASIS_X, y, bits(mask), "secondary")
    s.add(
        Text(
            id=f"basis_label_{k}",
            text=f"step {k + 1}",
            pos=(BASIS_X + BITS * DX + 0.55, y),
            style={"size": "annotation"},
        )
    )

labels = {
    "lab_bin": ("n in binary", BIN_X + 0.6, TOP + 0.5),
    "lab_step": ("what flips", STEP_X + 0.6, TOP + 0.5),
    "lab_basis": ("the only four steps", BASIS_X + 0.9, 1.75),
    "lab_gray": ("n in the step basis", GRAY_X + 0.6, TOP + 0.5),
    "lab_gstep": ("what flips", GSTEP_X + 0.6, TOP + 0.5),
}
for key, (text, x, y) in labels.items():
    s.add(Text(id=key, text=text, pos=(x, y), style={"size": "annotation"}))

if __name__ == "__main__":
    from phasor.render.output import save_png

    save_png(Path(__file__).with_suffix(".png"), s.engine.still(0.0, (1600, 900)))
