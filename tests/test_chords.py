"""``algebra.Chord`` and the new ``ClockDiagram`` params (show, orbit, point, fading dots)."""

from __future__ import annotations

import math
import runpy
from pathlib import Path

import numpy as np
import pytest

from phasor import Scene, algebra
from phasor.domains import algebra_math as am
from tests.conftest import gl_available
from tests.test_beauty import _golden

ROOT = Path(__file__).resolve().parent.parent
MODES = [None, pytest.param("auto", marks=[pytest.mark.gl, pytest.mark.skipif(
    not gl_available(), reason="needs OpenGL")])]  # fmt: skip


def _scene(passes=None, n=13, **kw):
    s = Scene("c", passes=passes, look="none")
    s.add(algebra.ClockDiagram(id="k", n=n, **{"show": "nonzero", "orbit": 0.0, **kw}))
    return s


def sem(e, oid, t=0.0):
    return e.inspect(t, id=oid)["objects"][0]["semantic"]


class _Rec:
    """A drawing context that records what the object asks for."""

    def __init__(self):
        self.tris, self.texts, self.lines = [], [], []

    def triangles(self, positions, indices, *, color, glow=1.0, **_):
        self.tris.append((np.asarray(positions), np.asarray(color)))

    def text(self, text, origin, height, *, color, **_):
        self.texts.append((text, np.asarray(origin), color))

    def __getattr__(self, name):  # strokes go through other calls: ignore them
        return lambda *a, **k: None


def _draw(e, oid, t=0.0):
    st = e.state_at(t)
    rec = _Rec()
    st[oid].impl.draw(rec, st, "color")
    return rec


def _fills(rec, pts):
    """The colours of the triangle batches drawn on exactly ``pts`` (a polygon fill)."""
    return [c for p, c in rec.tris if p.shape == pts.shape and np.allclose(p, pts)]


# ---------------------------------------------------------------- unit_families


@pytest.mark.parametrize(
    "n, want",
    [(13, [(1, 12), (2, 6, 7, 11), (3, 4, 9, 10), (5, 8)]),
     (11, [(1, 10), (2, 5, 6, 9), (3, 4, 7, 8)]),
     (15, [(1, 14), (2, 7, 8, 13), (4, 11)])],
)  # fmt: skip
def test_unit_families_known_values(n, want):
    assert am.unit_families(n) == want


def test_unit_families_primes():
    for p in range(3, 500):
        if any(p % d == 0 for d in range(2, int(p**0.5) + 1)):
            continue
        fams = am.unit_families(p)
        assert sorted(x for f in fams for x in f) == list(range(1, p))  # a partition
        twos = [f for f in fams if len(f) == 2]
        assert len(twos) == (2 if p % 4 == 1 else 1)
        assert (1, p - 1) in twos
        if p % 4 == 1:
            x = next(f for f in twos if f != (1, p - 1))[0]
            assert (x * x) % p == p - 1
        assert all(len(f) in (2, 4) for f in fams)


# ---------------------------------------------------------------- the clock's new params


def test_defaults_keep_the_old_semantics_and_add_shown():
    e = _scene(show="all", orbit=1.0, step=4, n=12).engine
    c = sem(e, "k")
    assert c["subgroup"] == [0, 4, 8] and c["shown"] == list(range(12))
    assert c["index"] == 4 and c["generator_order"] == 3


def test_show_picks_the_residues():
    for show, want in [("all", list(range(15))), ("nonzero", list(range(1, 15))),
                       ("units", [1, 2, 4, 7, 8, 11, 13, 14])]:  # fmt: skip
        e = _scene(n=15, show=show).engine
        assert sem(e, "k")["shown"] == want
        assert [t for t, *_ in _draw(e, "k").texts] == [str(k) for k in want]


def test_point_is_on_the_ring_with_zero_on_top():
    s = _scene(n=12, pos=(1.0, 2.0, 0.0), r=3.0)
    st = s.engine.state_at(0.0)
    imp = st["k"].impl
    np.testing.assert_allclose(imp.point(st, 0), [1.0, 5.0, 0.0], atol=1e-12)
    np.testing.assert_allclose(imp.point(st, 3), [4.0, 2.0, 0.0], atol=1e-12)  # clockwise
    np.testing.assert_allclose(imp.point(st, 6), [1.0, -1.0, 0.0], atol=1e-12)


def test_orbit_zero_makes_every_dot_alike():
    e = _scene(n=8, step=2, orbit=0.0).engine
    sub = _draw(e, "k")
    plain = _scene(n=8, step=1, orbit=0.0).engine
    # with no highlight the picture does not depend on the step at all
    a = [(np.round(p.max(0) - p.min(0), 6).tolist(), c.round(6).tolist()) for p, c in sub.tris]
    b = [(np.round(p.max(0) - p.min(0), 6).tolist(), c.round(6).tolist())
         for p, c in _draw(plain, "k").tris]  # fmt: skip
    assert a == b


# ---------------------------------------------------------------- Chord


def test_chord_validation():
    P = algebra.Chord.Params
    for bad in [dict(members=(1,)), dict(members=(1, 1)), dict(members=(-1, 2)),
                dict(members=tuple(range(13))), dict(clock="")]:  # fmt: skip
        with pytest.raises(ValueError):
            P(**{"clock": "k", "members": (1, 2), **bad})
    assert P(clock="k", members=(5, 2, 9)).members == (2, 5, 9)  # ring order


def test_the_family_is_an_isosceles_trapezoid():
    s = _scene()
    s.add(algebra.Chord(id="f", clock="k", members=(11, 2, 7, 6), fill=0.5))
    e = s.engine
    st = e.state_at(0.0)
    c = st["k"].impl
    q = np.array([c.point(st, k) for k in (2, 6, 7, 11)])
    top, bottom = q[3] - q[0], q[2] - q[1]  # (2, 11) is the top edge, (6, 7) the bottom
    assert top[1] == pytest.approx(0, abs=1e-9) and bottom[1] == pytest.approx(0, abs=1e-9)
    assert q[0, 1] == pytest.approx(q[3, 1]) and q[1, 1] == pytest.approx(q[2, 1])
    assert q[0, 0] == pytest.approx(-q[3, 0]) and q[1, 0] == pytest.approx(-q[2, 0])  # mirror
    sm = sem(e, "f")
    assert sm["kind"] == "chord" and sm["members"] == [2, 6, 7, 11] and sm["closed"] is True
    fills = _fills(_draw(e, "f"), q)  # the filled quad, drawn on exactly the four dots
    assert len(fills) == 1
    assert fills[0][3] == pytest.approx(0.5 * st["f"].style["color"][3])


def test_negation_chord_is_horizontal_and_labelled_below():
    s = _scene()
    s.add(algebra.Chord(id="h", clock="k", members=(8, 5), label="5 · 5 = 25 = -1"))
    rec = _draw(s.engine, "h")
    ((txt, at, _),) = [t for t in rec.texts]
    st = s.engine.state_at(0.0)
    a, b = (st["k"].impl.point(st, k) for k in (5, 8))
    assert a[1] == pytest.approx(b[1])
    assert at[1] < a[1]  # 5 and 8 sit below the centre: "away from the centre" is down
    assert txt == "5 · 5 = 25 = -1"


def test_take_fades_the_chord_and_the_members_dots():
    s = _scene()
    s.add(algebra.Chord(id="c", clock="k", members=(1, 12), take=0.0))
    s.add(algebra.Chord(id="d", clock="k", members=(3, 4, 9, 10), take=0.25))
    s.add(algebra.Chord(id="e", clock="k", members=(3, 5), take=0.6))
    e = s.engine
    st = e.state_at(0.0)
    rec = _Rec()
    st["k"].impl.draw(rec, st, "color")
    labels = {t: c[3] for t, _, c in rec.texts}
    base = st["k"].style["text"][3] * st["k"].params.opacity
    assert labels["1"] == pytest.approx(base)  # an untaken chord does not fade its dots
    assert labels["4"] == pytest.approx(base * 0.75)
    assert labels["3"] == pytest.approx(base * 0.4)  # the largest take wins
    assert labels["2"] == pytest.approx(base)
    # a fully taken chord draws nothing, not even its label
    s2 = _scene()
    s2.add(algebra.Chord(id="c", clock="k", members=(1, 12), take=1.0, label="gone"))
    rec = _draw(s2.engine, "c")
    assert rec.tris == [] and rec.texts == []


def test_progress_draws_on_and_bend_curves_toward_the_centre():
    s = _scene()
    s.add(algebra.Chord(id="b", clock="k", members=(1, 12), bend=0.25))
    e = s.engine
    st = e.state_at(0.0)
    imp = st["b"].impl
    c = st["k"].impl
    a, b = c.point(st, 1), c.point(st, 12)
    pts = imp._outline(st["b"].params, st["k"].params, np.array([a, b]))
    mid = pts[len(pts) // 2]
    chord = np.linalg.norm(b - a)
    assert abs(mid[1] - a[1]) == pytest.approx(0.25 * chord, rel=1e-6)  # sagitta
    assert mid[1] < a[1]  # the arc bulges toward the centre (down from the top chord)
    bounds = imp.world_bounds(st)
    assert bounds.lo[1] <= mid[1]


def test_a_missing_clock_or_hidden_member_draws_nothing():
    s = _scene()
    s.add(algebra.Chord(id="gone", clock="nope", members=(1, 2)))
    s.add(algebra.Chord(id="zero", clock="k", members=(0, 5)))  # 0 is hidden by "nonzero"
    s.add(algebra.Chord(id="far", clock="k", members=(2, 40)))  # outside n
    e = s.engine
    for oid in ("gone", "zero", "far"):
        rec = _draw(e, oid)
        assert rec.tris == [] and rec.texts == []
        assert sem(e, oid)["clock_missing"] is True
        st = e.state_at(0.0)
        st[oid].impl.world_bounds(st)  # does not raise
    assert {i.code for i in e.lint()} <= {"orphan"}  # nothing to see: lint says so


def test_the_family_numbers_on_a_clock():
    """The chord picture's claim: mod 13 the leftover 2-families are {1, 12} and {5, 8}."""
    left = [f for f in am.unit_families(13) if len(f) == 2]
    assert left == [(1, 12), (5, 8)] and (5 * 5) % 13 == 12
    assert math.gcd(2, 15) == 1


def test_the_example_lints_clean_and_leaves_the_right_chords():
    e = runpy.run_path(str(ROOT / "examples" / "leftover_chords.py"), run_name="x")["s"].engine
    assert e.lint(strict=True) == []
    end = e.state_at(38.0)
    taken = {o.id for o in end.objects if o.type == "chord" and o.params.take >= 1.0}
    kept = {o.id for o in end.objects if o.type == "chord" and o.params.take < 1.0}
    assert kept == {"c11_neg_1", "c13_neg_1", "c13_neg_5", "c15_neg_1", "c15_neg_4"}
    assert {"c13_fam_2", "c13_neg_2", "c13_neg_6", "c15_fam_2", "c15_neg_7"} <= taken
    assert sem(e, "c13_neg_5", 38.0)["label"] == "5 · 5 = 25 = -1"
    assert sem(e, "c13_neg_5", 20.0)["label"] == ""


@pytest.mark.gl
@pytest.mark.skipif(not gl_available(), reason="needs OpenGL")
@pytest.mark.parametrize("passes", MODES[1:])
def test_chords_golden_storyboard(passes):
    e = runpy.run_path(str(ROOT / "examples" / "leftover_chords.py"), run_name="x")["s"].engine
    sheet = e.storyboard([8.0, 11.0, 20.0, 24.0, 34.0, 38.0], size=(320, 180))["image"]
    _golden("chords", sheet, e.pass_runner().renderer_class())
