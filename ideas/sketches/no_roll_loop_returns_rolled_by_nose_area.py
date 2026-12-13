"""Throwaway still for the idea card `no_roll_loop_returns_rolled_by_nose_area` (scene-brainstorm).

Right: a flight of three roll-free quarter turns (y is North, x East, z Up). Pull up (nose
North to Up, about the wing's own axis: the wing stays West), yaw (nose Up to East, about
North: the wing swings to Up), level turn (nose East to North, about Up: the wing stays Up).
Nose arrows and wing bars at stations along the path; at the finish the plane heads North
again with its wing Up, 90 degrees from the ghost of its starting wing (West).
Left: the nose direction on the unit sphere traces the octant triangle (hue is time, the
same on the path and on the track); its area (the angle
excess, 270 - 180 = 90 degrees) is the wing gap. Not a corner angle: every corner is 90.

Run:  uv run python ideas/sketches/no_roll_loop_returns_rolled_by_nose_area.py
"""

from pathlib import Path

import numpy as np

from phasor import Line, Scene, Text, geo
from phasor.domains.linalg import Arrow

R = 2.0  # turn radius of each leg
ORIGIN = np.array([-7.2, -2.0, -1.2])  # where the flight starts
BALL = np.array([4.2, 0.4, 1.0])  # centre of the sphere of directions
RB = 2.0  # its radius
SPAN = 0.8  # share of the hue wheel the flight covers: hue is time, the same on both sides

s = Scene("no_roll_loop_returns_rolled_by_nose_area", look="prism")
s.use_camera("orbit")
s.set("camera.target", (-0.8, 0.0, 1.0))
s.set("camera.distance", 21.0)
s.set("camera.elevation", 30.0)
s.set("camera.azimuth", 80.0)


def leg(k, a):
    """Position, nose and wing on leg k at turn angle a (0..pi/2)."""
    c, sn = np.cos(a), np.sin(a)
    if k == 0:  # pull up: nose N -> Up about the wing (x); wing stays West
        p = np.array([0, R * sn, R * (1 - c)])
        return p, np.array([0, c, sn]), np.array([-1.0, 0, 0])
    if k == 1:  # yaw: nose Up -> East about North (y); wing West -> Up
        p = np.array([0, R, R]) + np.array([R * (1 - c), 0, R * sn])
        return p, np.array([sn, 0, c]), np.array([-c, 0, sn])
    # level turn: nose East -> North about Up (z); wing stays Up
    p = np.array([R, R, 2 * R]) + np.array([R * sn, R * (1 - c), 0])
    return p, np.array([c, sn, 0]), np.array([0, 0, 1.0])


def tup(v):
    return tuple(float(x) for x in v)


path = [ORIGIN + leg(k, a)[0] for k in range(3) for a in np.linspace(0, np.pi / 2, 40)]
s.add(
    Line(
        id="path",
        points=[tup(p) for p in path],
        hue=0.0,
        hue_along=SPAN,
        style={"stroke": "bold"},
    )
)

for k in range(3):
    for j, a in enumerate((0.0, np.pi / 4) if k < 2 else (0.0, np.pi / 4, np.pi / 2)):
        p, nose, wing = leg(k, a)
        p = ORIGIN + p
        tag = f"leg{k}_{j}"
        s.add(Arrow(id=f"{tag}_nose", start=tup(p), end=tup(p + 0.75 * nose)))
        s.add(
            Line(
                id=f"{tag}_wing",
                points=[tup(p - 0.55 * wing), tup(p + 0.55 * wing)],
                hue_along=0.0,
                style={"color": "primary", "stroke": "bold"},
            )
        )

end = ORIGIN + leg(2, np.pi / 2)[0]
s.add(
    Line(
        id="ghost_wing",
        points=[tup(end - 0.55 * np.array([-1, 0, 0])), tup(end + 0.55 * np.array([-1, 0, 0]))],
        hue_along=0.0,
        style={"color": "secondary", "stroke": "bold", "glow": "soft"},
    )
)


# the sphere of directions drawn as a few faint circles of light, its octant patch, and the
# nose track in the same hues as the path (same moment, same colour)
def ring(oid, pts):
    s.add(
        Line(
            id=oid,
            points=[tup(BALL + q) for q in pts],
            hue_along=0.0,
            style={"color": "muted", "glow": "none", "stroke": "hairline"},
        )
    )


ang = np.linspace(0, 2 * np.pi, 97)
for i, lon in enumerate(np.radians([0, 45, 90, 135])):
    ring(
        f"meridian_{i}",
        [RB * np.array([np.cos(a) * np.cos(lon), np.cos(a) * np.sin(lon), np.sin(a)]) for a in ang],
    )
for i, lat in enumerate(np.radians([-45, 0, 45])):
    ring(
        f"parallel_{i}",
        [
            RB * np.array([np.cos(lat) * np.cos(a), np.cos(lat) * np.sin(a), np.sin(lat)])
            for a in ang
        ],
    )
s.add(
    geo.ParametricSurface(
        id="octant",
        fx=f"{RB * 1.01}*sin(u)*cos(v)",
        fy=f"{RB * 1.01}*sin(u)*sin(v)",
        fz=f"{RB * 1.01}*cos(u)",
        u_range=(0, np.pi / 2),
        v_range=(0, np.pi / 2),
        res=(16, 16),
        pos=tup(BALL),
    )
)
track = [RB * 1.02 * leg(k, a)[1] for k in range(3) for a in np.linspace(0, np.pi / 2, 40)]
s.add(
    Line(
        id="track",
        points=[tup(BALL + q) for q in track],
        hue=0.0,
        hue_along=SPAN,
        style={"stroke": "bold"},
    )
)

for oid, text, pos, color in (
    ("t_flight", "three turns, none about the nose", (1.33, 0.08), "primary"),
    ("t_ball", "nose direction: an octant, area 270 - 180 = 90 deg", (0.42, 0.08), "primary"),
    ("t_gap", "home heading North, wing 90 deg from its start (ghost)", (1.3, 0.92), "highlight"),
):
    look = {"size": "label", "color": color}
    s.add(Text(id=oid, text=text, pos=pos, layer="overlay", style=look))

if __name__ == "__main__":
    from phasor.render.output import save_png

    save_png(Path(__file__).with_suffix(".png"), s.engine.still(0.0, (1600, 900)))
