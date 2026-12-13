"""Lights Out: a quiet pattern is an invisible move.

On a dark 5x5 board the 12 cells of the first quiet pattern (columns 1, 3 and 5, without the
middle row) are pressed one at a time. Each press is a plus-shaped stencil that flashes and
flips its cells; after the twelfth the board is dark again, so the whole sequence changed
nothing. Then the two quiet patterns are outlined with a badge: every plus covers an even
number of their cells, which is why a press can never tell them apart from nothing.

Run:  uv run python examples/lights_out.py      (prints the board after each press)
"""

import numpy as np

from phasor import Scene, Text, bits
from phasor.domains import bits_math as bm

R = C = 5
first = np.zeros((R, C), dtype=np.uint8)  # columns 1, 3, 5 without the middle row
first[:, ::2] = 1
first[2, :] = 0
quiet = [first, first.T.copy()]  # and its transpose: both lie in the nullspace
assert not (bm.lights_out_matrix(R, C) @ quiet[0].ravel() % 2).any()
assert not (bm.lights_out_matrix(R, C) @ quiet[1].ravel() % 2).any()
a_cells = tuple((int(r), int(c)) for r, c in zip(*np.nonzero(quiet[0]), strict=True))
b_cells = tuple((int(r), int(c)) for r, c in zip(*np.nonzero(quiet[1]), strict=True))


def rows_of(board):
    return tuple("".join(str(int(v)) for v in row) for row in board)


board = np.zeros((R, C), dtype=np.uint8)
s = Scene("lights_out")
s.set("camera.center", (0.0, 0.0, 0.0))
s.set("camera.height", 8.0)
s.add(bits.BitGrid(id="board", rows=rows_of(board), pos=(0.0, 0.0, 0), cell=0.9))  # centred
s.add(bits.Stencil(id="quiet_a", grid="board", cells=a_cells, badge=True, opacity=0.0,
                   style={"size": "label"}))  # fmt: skip
s.add(bits.BitGrid(id="board_b", rows=rows_of(board), pos=(2.0, 0.0, 0), cell=0.9, opacity=0.0))
s.add(bits.Stencil(id="quiet_b", grid="board_b", cells=b_cells, badge=True, opacity=0.0,
                   style={"size": "label"}))  # fmt: skip
s.add(Text(id="title", text="twelve presses, nothing changes", pos=(8 / 9, 0.07),
           layer="overlay", style={"size": "title"}))  # fmt: skip
s.add(Text(id="title_b", text="every press keeps both counts even", pos=(8 / 9, 0.07),
           layer="overlay", style={"size": "title"}))  # fmt: skip

s.marker("start", 0.3)
s.at("start").reveal("title")
t = 1.2
for r, c in a_cells:
    name = f"press_{r}_{c}"
    s.marker(name, t)
    after = board.copy()
    for i, j in bm.plus(r, c, R, C):
        after[i, j] ^= 1
    board = after
    pid = f"press_{r}_{c}"  # one stencil per press: a track keeps its shape
    s.add(bits.Stencil(id=pid, grid="board", cells=tuple(bm.plus(r, c, R, C)), fill=0.5,
                       opacity=0.0))  # fmt: skip
    s.at(name).reveal(pid).morph("board.rows", rows_of(board))
    s.at(name, 0.6).exit(pid)
    t += 1.3
assert not board.any()  # twelve presses and the board is dark again
s.marker("room", t + 0.3)  # the board slides left to make room for its twin
s.at("room").morph("board.pos", (-4.4, 0.0, 0.0)).exit("title")
s.marker("show", t + 1.8)
s.at("show").reveal("quiet_a", "board_b", "quiet_b", "title_b")
# six random presses on both boards: each plus covers 0 or 2 cells of either quiet pattern,
# so both badges keep reading "even"
rng = np.random.default_rng(7)
t += 3.3
for k in range(6):
    r, c = int(rng.integers(R)), int(rng.integers(C))
    for i, j in bm.plus(r, c, R, C):
        board[i, j] ^= 1
    s.marker(f"random_{k}", t)
    s.at(f"random_{k}").morph("board.rows", rows_of(board))
    s.at(f"random_{k}").morph("board_b.rows", rows_of(board))
    t += 1.3
s.marker("end", t + 1.0)

if __name__ == "__main__":
    e = s.engine
    for tt in (3.0, 16.5, t - 1.0):
        print(tt, e.inspect(tt, id="board")["objects"][0]["semantic"]["popcount"])
    for issue in e.lint(strict=True):
        print("lint:", issue)
