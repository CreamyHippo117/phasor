"""Gray code is counting in the carry basis.

A 4-bit counter runs 0 to 15 row by row. Beside it, the bits that flip on each step
(n XOR n+1) are a staircase of ones from the last place up to the first 0: a run of 1, 2, 1,
3, 1, 2, 1, 4 ... The four staircases 0001, 0011, 0111, 1111 gather into a triangle, and
reading the counter in that basis (g = n XOR n>>1) gives the Gray column, where every step
flips exactly one cell.

Run:  uv run python examples/gray_code.py      (prints the counter and the Gray steps)
"""

from phasor import Scene, Text, bits
from phasor.domains import bits_math as bm

W, N = 4, 16
counter = tuple("".join(map(str, bm.bits_of(n, W))) for n in range(N))
flips = tuple("".join(map(str, bm.carry_mask(n, W))) for n in range(N - 1))
stairs = ("0001", "0011", "0111", "1111")
code = tuple("".join(map(str, bm.bits_of(bm.gray(n), W))) for n in range(N))
steps = tuple("".join(map(str, bm.bits_of(bm.gray(n) ^ bm.gray(n + 1), W))) for n in range(N - 1))

# Column centres, the picture centred in the frame (camera height 8, so 1 unit = 1/8 height).
X = {"counter": -4.7, "flips": -2.7, "stairs": -0.2, "gray": 2.7, "steps": 4.7}
COLUMN = {"count": "counter", "flip": "flips", "gray": "gray", "step": "steps"}


def over(x: float) -> float:
    """The overlay position (frame heights from the left) above world x."""
    return 8 / 9 + x / 8


s = Scene("gray_code")
s.set("camera.center", (0.0, 0.0, 0.0))
s.set("camera.height", 8.0)
cell = 0.4
s.add(bits.BitGrid(id="counter", rows=counter, pos=(X["counter"], -0.3, 0), cell=cell, reveal=0.0,
                   col_labels=("8", "4", "2", "1")))  # fmt: skip
s.add(bits.BitGrid(id="flips", rows=flips, pos=(X["flips"], -0.3, 0), cell=cell, reveal=0.0))
s.add(bits.BitGrid(id="stairs", rows=stairs, pos=(X["stairs"], 0.6, 0), cell=0.5, opacity=0.0))
s.add(bits.BitGrid(id="gray", rows=code, pos=(X["gray"], -0.3, 0), cell=cell, reveal=0.0))
s.add(bits.BitGrid(id="steps", rows=steps, pos=(X["steps"], -0.3, 0), cell=cell, reveal=0.0))
for key, text in (
    ("count", "count"),
    ("flip", "what flips"),
    ("gray", "Gray code"),
    ("step", "what flips"),
):  # one caption over each column
    s.add(Text(id=f"t_{key}", text=text, pos=(over(X[COLUMN[key]]), 0.07), layer="overlay"))

s.marker("count", 0.3)
s.marker("flip", 5.0)
s.marker("gather", 9.0)
s.marker("code", 12.0)
s.marker("end", 17.0)
s.at("count").reveal("t_count").sweep("counter.reveal", 1.0, show=False)
s.at("flip").reveal("t_flip").sweep("flips.reveal", 1.0, show=False)
s.at("gather").reveal("stairs").flash("stairs")
s.at("code").reveal("t_gray").sweep("gray.reveal", 1.0, show=False)
s.at("end", -2.0).reveal("t_step").sweep("steps.reveal", 1.0, show=False)

if __name__ == "__main__":
    e = s.engine
    for t in (4.0, 16.9):
        for name in ("counter", "gray", "steps"):
            sem = e.inspect(t, id=name)["objects"][0]["semantic"]
            print(t, name, sem["values"][:8], sem["popcount"][:8])
    for issue in e.lint(strict=True):
        print("lint:", issue)
