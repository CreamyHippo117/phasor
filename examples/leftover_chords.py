"""Chords on a residue clock: what is left after the families of fours are taken.

Mod 11 (left), mod 13 (middle) and the units mod 15 (right). A chord joins x and -x (a
horizontal line, since 0 sits at the top). The units split into families {x, -x, 1/x, -1/x}:
each family of four is a trapezoid that lights up and is taken, the negation chords inside it
with it. What stays is a family of two: {1, -1} always, and {x, -x} with x*x = -1 when there is
such an x (5 mod 13: 5 * 5 = 25 = -1). Mod 11 has none, and mod 15 keeps {1, 14} and {4, 11}.

Run:  uv run python examples/leftover_chords.py      (prints what each clock has left)
"""

from phasor import Scene, algebra
from phasor.domains import algebra_math as am

CLOCKS = {"c11": (11, -2.8), "c13": (13, 2.8), "c15": (15, 5.6)}  # two centred, then room for 15
ROOM = {"c11": -5.6, "c13": 0.0}  # where the first two slide when the third arrives

s = Scene("leftover_chords")
s.set("camera.center", (0.0, 0.0, 0.0))
s.set("camera.height", 9.5)

fams: dict[str, list[tuple[int, ...]]] = {}
made: dict[str, list[str]] = {cid: [] for cid in CLOCKS}  # the chords of each clock
for cid, (n, x) in CLOCKS.items():
    s.add(
        algebra.ClockDiagram(
            id=cid, n=n, pos=(x, 0.0, 0.0), r=1.9, show="units" if n == 15 else "nonzero", orbit=0.0
        )
    )
    fams[cid] = am.unit_families(n)
    for fam in fams[cid]:
        for a in fam:  # one chord per negation pair {a, n - a}
            if a < n - a and n - a in fam:
                root = cid == "c13" and a == 5  # 5 * 5 = -1: the chord the picture is about
                look = {"color": "accent"} if root else {}
                s.add(algebra.Chord(id=f"{cid}_neg_{a}", clock=cid, members=(a, n - a),
                                    progress=0.0, style=look))  # fmt: skip
                made[cid].append(f"{cid}_neg_{a}")
        if len(fam) == 4:
            s.add(algebra.Chord(id=f"{cid}_fam_{fam[0]}", clock=cid, members=fam, progress=0.0))
            made[cid].append(f"{cid}_fam_{fam[0]}")
s.set("c15.opacity", 0.0)  # the third clock arrives later

for name, t in [("negations", 1.0), ("fam1", 9.0), ("take1", 12.0), ("fam2", 15.0),
                ("take2", 18.0), ("left", 21.0), ("label", 23.0), ("room", 24.5), ("units15", 26.0),
                ("fam15", 33.0), ("take15", 36.0), ("end", 39.0)]:  # fmt: skip
    s.marker(name, t)


def four(cid: str, i: int) -> tuple[int, ...] | None:
    """The i-th family of four on a clock, if it has one."""
    fours = [f for f in fams[cid] if len(f) == 4]
    return fours[i] if i < len(fours) else None


def inside(cid: str, fam: tuple[int, ...]) -> list[str]:
    n = CLOCKS[cid][0]
    return [f"{cid}_neg_{a}" for a in fam if a < n - a and n - a in fam]


def together(marker: str, jobs: list[list[tuple[str, float]]]) -> None:
    """Morph the (path, value) pairs of each object, at most three objects at a time, one
    batch after the other (the clutter rule: few things move at once)."""
    at = s.at(marker)
    for i in range(0, len(jobs), 3):
        for job in jobs[i : i + 3]:
            for path, value in job:
                at.morph(path, value)
        at = at.then()


negs = [oid for cid in ("c11", "c13") for oid in made[cid] if "_neg_" in oid]
together("negations", [[(f"{oid}.progress", 1.0)] for oid in negs])
for i, (lit, gone) in enumerate([("fam1", "take1"), ("fam2", "take2")]):
    lights, takes = [], []
    for cid in ("c11", "c13"):
        fam = four(cid, i)
        fid = f"{cid}_fam_{fam[0]}"
        lights.append([(f"{fid}.progress", 1.0), (f"{fid}.fill", 0.18)])
        takes += [[(f"{oid}.take", 1.0)] for oid in [fid, *inside(cid, fam)]]
    together(lit, lights)
    together(gone, takes)

s.at("label").morph("c13_neg_5.label", "5 · 5 = 25 = -1")

for cid, x in ROOM.items():  # make room: the first two clocks slide left, their chords with them
    s.at("room").morph(f"{cid}.pos", (x, 0.0, 0.0))
s.at("units15").reveal("c15")
together("units15", [[(f"{oid}.progress", 1.0)] for oid in made["c15"] if "_neg_" in oid])
fam15 = four("c15", 0)
fid15 = f"c15_fam_{fam15[0]}"
together("fam15", [[(f"{fid15}.progress", 1.0), (f"{fid15}.fill", 0.18)]])
together("take15", [[(f"{oid}.take", 1.0)] for oid in [fid15, *inside("c15", fam15)]])

if __name__ == "__main__":
    for cid, (n, _) in CLOCKS.items():
        left = [f for f in fams[cid] if len(f) == 2]
        print(f"mod {n}: left {left}")
    for issue in s.engine.lint(strict=True):
        print("lint:", issue)
