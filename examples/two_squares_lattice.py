"""The quarter-turn test for a slope mod 13: the lattice y = a*x (mod 13) and its ghost, turned
a quarter turn. With slope 3 the ghost lands between the dots; with slope 5 (5^2 = -1 mod 13)
it lands on them, and the lattice is a grid of tilted squares of side (3, 2): 3^2 + 2^2 = 13.

Run:  uv run python examples/two_squares_lattice.py     (prints the semantics at the end)
"""

from phasor import Scene, Text, linalg
from phasor.domains import algebra

UNIT, ORIGIN = 0.4, (0.0, -0.4, 0.0)


def at(x: float, y: float):
    return (ORIGIN[0] + UNIT * x, ORIGIN[1] + UNIT * y, 0.0)


s = Scene("two_squares_lattice")
s.set("camera.center", (0.0, 0.0, 0.0))
s.set("camera.height", 8.5)
for k in (3, 5):  # two lattices in the same place, crossfaded when the slope changes
    s.add(algebra.ModLattice(id=f"lat{k}", p=13, a=k, half=8, unit=UNIT, pos=ORIGIN, grid=1.0))
s.add(Text(id="title3", text="slope 3 mod 13", pos=(0.0, 3.75, 0.0)))
s.add(Text(id="title5", text="slope 5:  5 · 5 = 25 = -1 (mod 13)", pos=(0.0, 3.75, 0.0)))
s.add(
    linalg.Arrow(id="w", start=at(0, 0), end=at(3, 2), style={"color": "accent", "stroke": "bold"})
)
s.add(
    linalg.Arrow(
        id="w_turned", start=at(0, 0), end=at(-2, 3), style={"color": "accent", "stroke": "bold"}
    )
)
s.marker("slope3", 0.0)
s.marker("turn3", 1.0)
s.marker("landed3", 3.0)
s.marker("slope5", 4.0)
s.marker("show5", 4.8)
s.marker("turn5", 5.5)
s.marker("landed5", 7.5)
s.marker("cells", 8.0)
s.marker("arrows", 10.0)
s.marker("end", 12.0)
s.at("slope3").reveal("lat3", "title3")
s.at("turn3").morph("lat3.turn", 1.0, until="landed3")
s.at("slope5").exit("lat3", "title3")
s.at("show5").reveal("lat5", "title5")
s.at("turn5").morph("lat5.turn", 1.0, until="landed5")
s.at("cells").morph("lat5.square", 1.0)
s.at("arrows").reveal("w", "w_turned")

if __name__ == "__main__":
    e = s.engine
    print(e.inspect(12.0, id="lat5")["objects"][0]["semantic"])
    for issue in e.lint(strict=True):
        print("lint:", issue)
