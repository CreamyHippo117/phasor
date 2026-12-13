"""``bits``: binary arrays over GF(2): the maths, ``BitGrid``, ``Stencil`` and the examples."""

from __future__ import annotations

import itertools
import runpy
from pathlib import Path

import numpy as np
import pytest

from phasor import Scene, bits
from phasor.domains import bits_math as bm
from tests.conftest import gl_available
from tests.test_beauty import _golden

ROOT = Path(__file__).resolve().parent.parent
MODES = [None, pytest.param("auto", marks=[pytest.mark.gl, pytest.mark.skipif(
    not gl_available(), reason="needs OpenGL")])]  # fmt: skip


# ---------------------------------------------------------------- the maths


def test_bits_of_and_value_of_round_trip():
    assert bm.bits_of(6, 4).tolist() == [0, 1, 1, 0]
    assert bm.bits_of(0, 3).tolist() == [0, 0, 0]
    assert bm.value_of("0110") == 6 and bm.value_of([1, 0, 1]) == 5
    for n in range(64):
        assert bm.value_of(bm.bits_of(n, 6)) == n


def test_gray_code_steps_flip_one_bit_and_invert():
    for n in range(2**12):
        assert bm.gray_inverse(bm.gray(n)) == n
        assert bin(bm.gray(n) ^ bm.gray(n + 1)).count("1") == 1
    assert [bm.gray(n) for n in range(8)] == [0, 1, 3, 2, 6, 7, 5, 4]


def test_carry_mask_is_a_staircase_of_ones():
    assert bm.carry_mask(0, 4).tolist() == [0, 0, 0, 1]
    assert bm.carry_mask(1, 4).tolist() == [0, 0, 1, 1]
    assert bm.carry_mask(7, 4).tolist() == [1, 1, 1, 1]
    assert bm.carry_mask(11, 4).tolist() == [0, 1, 1, 1]
    for n in range(15):
        assert bm.value_of(bm.carry_mask(n, 4)) == n ^ (n + 1)


def test_syndrome_names_the_flipped_position():
    assert bm.syndrome("1011001") == 0b001
    assert bm.syndrome("1011101") == 0b100
    assert bm.syndrome("0000000") == 0
    word = "1011001"  # flip any one bit of a code word: the syndrome is that position
    for k in range(1, 8):
        flipped = word[: k - 1] + str(1 - int(word[k - 1])) + word[k:]
        assert bm.syndrome(flipped) == (bm.syndrome(word) ^ k)


def test_gf2_rank_and_nullspace_on_small_matrices():
    assert bm.gf2_rank(np.eye(4)) == 4
    assert bm.gf2_rank([[1, 1, 0], [0, 1, 1], [1, 0, 1]]) == 2  # rows sum to zero
    null = bm.gf2_nullspace([[1, 1, 0], [0, 1, 1], [1, 0, 1]])
    assert null.tolist() == [[1, 1, 1]]
    rng = np.random.default_rng(3)
    for _ in range(20):
        M = rng.integers(0, 2, (5, 8))
        N = bm.gf2_nullspace(M)
        assert len(N) + bm.gf2_rank(M) == 8
        assert not ((M @ N.T) % 2).any()


def test_plus_cuts_at_the_board_edge():
    assert sorted(bm.plus(2, 2, 5, 5)) == [(1, 2), (2, 1), (2, 2), (2, 3), (3, 2)]
    assert sorted(bm.plus(0, 0, 5, 5)) == [(0, 0), (0, 1), (1, 0)]
    assert len(bm.plus(4, 4, 5, 5)) == 3


def _quiet_patterns():
    first = np.zeros((5, 5), dtype=np.uint8)  # columns 1, 3, 5 without the middle row
    first[:, ::2] = 1
    first[2, :] = 0
    return first, first.T.copy()


def test_lights_out_5x5_has_rank_23_and_a_four_element_nullspace():
    A = bm.lights_out_matrix(5, 5)
    assert A.shape == (25, 25) and (A == A.T).all()
    assert bm.gf2_rank(A) == 23
    null = bm.gf2_nullspace(A)
    assert len(null) == 2  # 2**2 = 4 elements
    span = {tuple(((a * null[0] + b * null[1]) % 2).tolist()) for a, b in itertools.product((0, 1), repeat=2)}  # fmt: skip
    first, second = _quiet_patterns()
    both = (first + second) % 2
    assert span == {tuple([0] * 25), tuple(first.ravel()), tuple(second.ravel()),
                    tuple(both.ravel())}  # fmt: skip
    assert first.sum() == 12 and second.sum() == 12 and both.sum() == 16


def test_every_plus_covers_zero_or_two_cells_of_each_quiet_pattern():
    for pattern in _quiet_patterns():
        for r, c in itertools.product(range(5), repeat=2):
            assert sum(int(pattern[i, j]) for i, j in bm.plus(r, c, 5, 5)) in (0, 2)


def test_light_chasing_four_top_rows_clear_a_dark_board():
    dark = np.zeros((5, 5), dtype=np.uint8)
    good = [t for t in itertools.product((0, 1), repeat=5) if not bm.chase(dark, t)[1].any()]
    assert len(good) == 4
    presses, bottom = bm.chase(dark, good[1])
    assert not bottom.any()
    # the presses really clear the board: A @ presses flips exactly what is lit
    assert not ((bm.lights_out_matrix(5, 5) @ presses.ravel()) % 2).any()
    # and the all-zero top row (a press of nothing) is the trivial one
    assert (0, 0, 0, 0, 0) in good


def test_chase_solves_a_random_solvable_board():
    rng = np.random.default_rng(11)
    A = bm.lights_out_matrix(5, 5)
    x = rng.integers(0, 2, 25)
    board = ((A @ x) % 2).reshape(5, 5)  # made by pressing, so solvable
    solved = []
    for t in itertools.product((0, 1), repeat=5):
        presses, bottom = bm.chase(board, t)
        if not bottom.any():
            solved.append(presses)
    assert len(solved) == 4
    for presses in solved:
        assert (((A @ presses.ravel()) % 2).reshape(5, 5) == board).all()


# ---------------------------------------------------------------- the objects


def _scene(passes=None, **kw):
    s = Scene("b", passes=passes, look="none")
    s.add(bits.BitGrid(id="reg", rows=kw.pop("rows", ("1011001",)), **kw))
    return s


def test_bitgrid_semantics_and_features():
    e = _scene(rows=("1011001", "0000000", "1111111")).engine
    sem = e.inspect(0.0, id="reg")["objects"][0]["semantic"]
    assert next(iter(sem)) == "kind" and sem["kind"] == "bit_grid"
    assert sem["n_rows"] == 3 and sem["n_cols"] == 7
    assert sem["values"] == [0b1011001, 0, 127]
    assert sem["popcount"] == [4, 0, 7] and sem["parity"] == ["even", "even", "odd"]
    state = e.state_at(0.0)
    assert len(state["reg"].impl.features(state)["lit"]) == 11


def test_bitgrid_cell_centers_and_bounds():
    e = _scene(rows=("101", "010"), pos=(1.0, 2.0, 0.0), cell=0.5).engine
    st = e.state_at(0.0)
    g = st["reg"].impl
    assert g.pitch(st) == 0.5
    np.testing.assert_allclose(g.cell_center(st, 0, 0), [0.5, 2.25, 0])
    np.testing.assert_allclose(g.cell_center(st, 1, 2), [1.5, 1.75, 0])
    b = g.world_bounds(st)
    np.testing.assert_allclose(b.lo, [0.25, 1.5, 0])
    np.testing.assert_allclose(b.hi, [1.75, 2.5, 0])


def test_bitgrid_reveal_shows_rows_top_first():
    st = _scene(rows=("1", "1", "1", "1"), reveal=0.5).engine.state_at(0.0)
    assert st["reg"].impl.semantics(st)["shown"] == 2
    assert len(st["reg"].impl.features(st)["lit"]) == 2


def test_bitgrid_validation():
    bad = [dict(rows=()), dict(rows=("102",)), dict(rows=("10", "1")), dict(rows=("",)),
           dict(rows=("1",) * 65), dict(rows=("1" * 65,)),
           dict(rows=("10",), col_labels=("a",)), dict(rows=("10",), row_labels=("a", "b")),
           dict(rows=("10",), cell=0.0), dict(rows=("10",), gap=1.0),
           dict(rows=("10",), reveal=1.5)]  # fmt: skip
    for kw in bad:
        with pytest.raises(ValueError):
            bits.BitGrid.Params(**kw)
    assert bits.BitGrid.Params(rows=("10",), col_labels=("a", "b"), row_labels=("r",))


def test_setting_rows_at_a_marker_changes_the_bits():
    s = _scene(rows=("1011", "0000"))
    s.marker("m", 1.0)
    s.at("m").set("reg.rows", ("1111", "0000"))
    e = s.engine
    assert e.inspect(0.5, id="reg")["objects"][0]["semantic"]["rows"] == ["1011", "0000"]
    after = e.inspect(1.5, id="reg")["objects"][0]["semantic"]
    assert after["rows"] == ["1111", "0000"] and after["popcount"] == [4, 0]


def _board_with_stencil(cells, rows=("10100", "01010", "00000")):
    s = _scene(rows=rows)
    s.add(bits.Stencil(id="st", grid="reg", cells=cells, badge=True))
    return s.engine


def test_stencil_semantics_read_the_grid():
    e = _board_with_stencil(((0, 0), (0, 1), (0, 2), (1, 1)))
    sem = e.inspect(0.0, id="st")["objects"][0]["semantic"]
    assert sem["kind"] == "stencil" and sem["grid"] == "reg"
    assert sem["lit_inside"] == 3 and sem["parity"] == "odd"
    st = e.state_at(0.0)
    assert len(st["st"].impl.features(st)["cells"]) == 4


def test_stencil_outline_is_the_union_boundary():
    edges = bits.Stencil.boundary([(1, 1), (0, 1), (2, 1), (1, 0), (1, 2)])  # a plus
    assert len(edges) == 12  # the outline of a plus has 12 unit edges, none shared
    assert len(bits.Stencil.boundary([(0, 0), (0, 1)])) == 6  # a domino: 6, not 8
    assert len(bits.Stencil.boundary([(0, 0)])) == 4
    ring = [(r, c) for r in range(3) for c in range(3) if (r, c) != (1, 1)]
    assert len(bits.Stencil.boundary(ring)) == 16  # outer 12 and the hole's 4


def test_stencil_missing_grid_or_cells_off_the_board_draw_nothing():
    s = _scene()
    s.add(bits.Stencil(id="lost", grid="nowhere", cells=((0, 0),)))
    s.add(bits.Stencil(id="off", grid="reg", cells=((9, 9),)))
    e = s.engine
    for name in ("lost", "off"):
        sem = e.inspect(0.0, id=name)["objects"][0]["semantic"]
        assert sem["kind"] == "stencil" and sem["grid_missing"] is True
        st = e.state_at(0.0)
        assert st[name].impl.features(st) == {}
    assert [i for i in e.lint() if i.severity == "error"] == []


def test_stencil_validation():
    for kw in (dict(grid="g", cells=()), dict(grid="", cells=((0, 0),)),
               dict(grid="g", cells=((0, 0), (0, 0))), dict(grid="g", cells=((-1, 0),)),
               dict(grid="g", cells=((0, 0),), fill=2.0)):  # fmt: skip
        with pytest.raises(ValueError):
            bits.Stencil.Params(**kw)


def test_the_stencil_follows_a_moved_grid():
    s = _scene(pos=(0.0, 0.0, 0.0))
    s.add(bits.Stencil(id="st", grid="reg", cells=((0, 0),)))
    s.at(0.0).set("reg.pos", (3.0, 0.0, 0.0))
    st = s.engine.state_at(0.0)
    np.testing.assert_allclose(st["st"].impl.features(st)["center"][0],
                               st["reg"].impl.cell_center(st, 0, 0)[0])  # fmt: skip


@pytest.mark.parametrize("name", ["gray_code", "lights_out"])
def test_the_examples_lint_clean(name):
    e = runpy.run_path(str(ROOT / "examples" / f"{name}.py"), run_name="x")["s"].engine
    assert e.lint(strict=True) == []


def test_lights_out_example_returns_to_dark_and_keeps_parity_even():
    e = runpy.run_path(str(ROOT / "examples" / "lights_out.py"), run_name="x")["s"].engine
    mid = e.inspect(2.9, id="board")["objects"][0]["semantic"]
    assert sum(mid["popcount"]) > 0
    done = e.inspect(18.0, id="board")["objects"][0]["semantic"]
    assert done["popcount"] == [0] * 5
    end = e.state_at(30.0)  # after the six random presses
    for name in ("quiet_a", "quiet_b"):
        assert end[name].impl.semantics(end)["parity"] == "even"


def test_gray_code_example_counts_and_steps_one_cell():
    e = runpy.run_path(str(ROOT / "examples" / "gray_code.py"), run_name="x")["s"].engine
    sem = lambda i: e.inspect(16.9, id=i)["objects"][0]["semantic"]  # noqa: E731
    assert sem("counter")["values"] == list(range(16))
    assert sem("gray")["values"] == [bm.gray(n) for n in range(16)]
    assert sem("steps")["popcount"] == [1] * 15
    assert sem("flips")["values"] == [n ^ (n + 1) for n in range(15)]


@pytest.mark.gl
@pytest.mark.skipif(not gl_available(), reason="needs OpenGL")
@pytest.mark.parametrize("passes", MODES[1:])
def test_bits_golden_storyboard(passes):
    s = Scene("bits_golden", look="none")
    s.set("camera.center", (0.0, 0.0, 0.0))
    s.set("camera.height", 5.6)
    s.add(bits.BitGrid(id="board", rows=("10010", "01110", "00100", "01010", "10001"),
                       pos=(-2.3, 0.0, 0), cell=0.7, col_labels=tuple("abcde")))  # fmt: skip
    s.add(bits.Stencil(id="press", grid="board", cells=tuple(bm.plus(1, 2, 5, 5)), fill=0.3))
    s.add(bits.BitGrid(id="reg", rows=("1011001",), pos=(1.1, 1.2, 0), cell=0.4))
    s.add(bits.Stencil(id="run", grid="reg", cells=((0, 2), (0, 3), (0, 4)), badge=True))
    e = s.engine
    sheet = e.storyboard([0.0], size=(640, 360))["image"]
    _golden("bits", sheet, e.pass_runner().renderer_class())


@pytest.mark.gl
@pytest.mark.skipif(not gl_available(), reason="needs OpenGL")
@pytest.mark.parametrize("passes", MODES[1:])
@pytest.mark.parametrize("name,times", [("gray_code", [3.0, 7.0, 10.0, 16.0]),
                                        ("lights_out", [2.5, 6.5, 18.0, 25.0])])  # fmt: skip
def test_example_golden_storyboards(name, times, passes):
    e = runpy.run_path(str(ROOT / "examples" / f"{name}.py"), run_name="x")["s"].engine
    sheet = e.storyboard(times, size=(320, 180))["image"]
    _golden(name, sheet, e.pass_runner().renderer_class())
