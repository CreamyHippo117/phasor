"""``algebra.ModLattice`` and the numbers under it: square roots of -1, lattice dots and the
reduced basis; the lattice survives a quarter turn exactly when a^2 = -1 (mod p)."""

from __future__ import annotations

import runpy
from pathlib import Path

import numpy as np
import pytest

from phasor import Scene
from phasor.domains import algebra
from phasor.domains import algebra_math as am
from tests.conftest import gl_available
from tests.test_beauty import _golden

ROOT = Path(__file__).resolve().parent.parent
MODES = [None, pytest.param("auto", marks=[pytest.mark.gl, pytest.mark.skipif(
    not gl_available(), reason="needs OpenGL")])]  # fmt: skip


def _primes(limit, residue):
    return [p for p in range(2, limit) if p % 4 == residue and all(p % q for q in range(2, p))]


def _in(p, a, v):
    return (v[1] - a * v[0]) % p == 0


def test_sqrt_minus_one_known_values():
    assert am.sqrt_minus_one(13) == 5
    assert am.sqrt_minus_one(5) == 2
    assert am.sqrt_minus_one(2) == 1
    assert am.sqrt_minus_one(7) is None
    assert all(am.sqrt_minus_one(p) is None for p in _primes(400, 3))
    for p in _primes(400, 1):
        a = am.sqrt_minus_one(p)
        assert (a * a + 1) % p == 0 and a <= p // 2


def test_lattice_dots_window_and_count():
    d = am.lattice_dots(13, 5, 13)  # the 26 x 26 window from -13 to 12
    assert len(d) == 52 and d.min() == -13 and d.max() <= 12
    assert all(_in(13, 5, v) for v in d)
    assert np.bincount(d[:, 0] + 13).tolist() == [2] * 26  # two dots in every column
    assert len(am.lattice_dots(13, 5, 6)) == 11  # the 12 x 12 window: 144 / 13, rounded


def test_reduced_basis_known_values():
    u, v = am.reduced_basis(13, 5)
    assert u.tolist() == [3, 2] and v.tolist() == [-2, 3]
    assert int(u @ u) == 13 and _in(13, 5, (-2, 3))  # (-2, 3) is a dot
    u, v = am.reduced_basis(13, 3)
    assert int(u @ u) == 10 and sorted(map(abs, u)) == [1, 3]
    assert not _in(13, 3, (-u[1], u[0]))  # its quarter turn is not a dot
    assert u[0] * v[1] - u[1] * v[0] == 13


def test_every_prime_one_mod_four_below_400_gives_a_square_lattice():
    for p in _primes(400, 1):
        a = am.sqrt_minus_one(p)
        u, v = am.reduced_basis(p, a)
        assert int(u @ u) == p, p
        assert _in(p, a, (-u[1], u[0])) and v.tolist() == [-u[1], u[0]]
        assert u[0] > 0 and u[1] >= 0
        # no shorter nonzero dot exists in a small window
        d = am.lattice_dots(p, a, 21)
        sq = (d**2).sum(1)
        assert sq[sq > 0].min() == p


def test_reduced_basis_is_a_basis_for_any_slope():
    for p in (7, 13, 25, 30):
        for a in range(p):
            u, v = am.reduced_basis(p, a)
            assert u[0] * v[1] - u[1] * v[0] == p
            assert _in(p, a, u) and _in(p, a, v) and int(u @ u) <= int(v @ v)


def _scene(passes=None, **kw):
    s = Scene("m", passes=passes, look="none")
    s.add(algebra.ModLattice(id="m", **kw))
    return s


def _sem(e, t=0.0):
    return e.inspect(t, id="m")["objects"][0]["semantic"]


def test_semantics_for_a_square_lattice():
    sem = _sem(_scene(p=13, a=5, half=13).engine)
    assert sem["kind"] == "mod_lattice" and next(iter(sem)) == "kind"
    assert sem["quarter_turn_invariant"] and sem["a_squared_mod_p"] == 12
    assert sem["two_squares"] == (3, 2)  # u > v > 0, u^2 + v^2 = 13
    assert sem["shortest"] == {"vector": [3, 2], "squared_length": 13}
    assert sem["basis"] == [[3, 2], [-2, 3]] and sem["dots"] == 52
    assert sem["density"] == pytest.approx(1 / 13)


def test_semantics_for_a_slope_that_does_not_turn():
    sem = _sem(_scene(p=13, a=3).engine)
    assert not sem["quarter_turn_invariant"] and sem["two_squares"] is None
    assert sem["shortest"]["squared_length"] == 10


def test_ghost_lands_on_the_dots_for_five_and_between_for_three():
    for a, lands in ((5, True), (3, False)):
        e = _scene(a=a, half=6, turn=1.0).engine
        me = e.state_at(0.0).objects[0].impl
        p = e.state_at(0.0).objects[0].params
        ghost = np.rint(me._ghost(p)).astype(int)
        dots = {tuple(v) for v in me._dots(p)}
        assert len(ghost) > 0
        assert (all(tuple(g) in dots for g in ghost)) is lands


def test_bounds_and_features_follow_pos_and_unit():
    e = _scene(half=4, unit=0.5, pos=(1.0, 2.0, 0.0)).engine
    state = e.state_at(0.0)
    b = state.objects[0].impl.world_bounds(state)
    assert np.asarray(b.lo)[:2] == pytest.approx([1.0 - 2.0 - 0.1, 2.0 - 2.0 - 0.1])
    assert np.asarray(b.hi)[:2] == pytest.approx([1.0 + 2.0 + 0.1, 2.0 + 2.0 + 0.1])
    assert state.objects[0].impl.features(state)["dots"].shape == (_sem(e)["dots"], 3)


def test_validation_refuses_bad_input():
    for kw in (dict(p=1), dict(p=98), dict(half=0), dict(unit=0.0), dict(turn=1.5),
               dict(color_by="row")):  # fmt: skip
        with pytest.raises(ValueError):
            algebra.ModLattice.Params(**kw)


def test_draws_every_option(monkeypatch):
    e = _scene(p=13, a=5, turn=0.5, square=1.0, grid=1.0, color_by="column").engine
    assert e.lint() == []
    assert e.inspect(0.0, id="m")["objects"][0]["semantic"]["dots"] == 11


def test_the_example_lints_clean():
    e = runpy.run_path(str(ROOT / "examples" / "two_squares_lattice.py"), run_name="x")["s"].engine
    assert e.lint(strict=True) == []
    assert e.inspect(12.0, id="lat5")["objects"][0]["semantic"]["two_squares"] == (3, 2)


@pytest.mark.gl
@pytest.mark.skipif(not gl_available(), reason="needs OpenGL")
@pytest.mark.parametrize("passes", MODES[1:])
def test_mod_lattice_golden_storyboard(passes):
    e = runpy.run_path(str(ROOT / "examples" / "two_squares_lattice.py"), run_name="x")["s"].engine
    sheet = e.storyboard([3.5, 7.0, 7.9, 11.0], size=(320, 180))["image"]
    _golden("mod_lattice", sheet, e.pass_runner().renderer_class())
