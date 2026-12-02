"""Physical shapes as point clouds, colormaps written in place, spacing after big operators."""

from __future__ import annotations

import numpy as np
import pytest

from phasor import Scene, cloud
from phasor.core.rng import rng
from phasor.core.texconv import to_mathtext
from phasor.domains import cloud_math as clm
from phasor.style.theme import ThemeError, literal_colormap, load_theme


@pytest.mark.parametrize("shape", clm.SHAPES)
def test_shape_is_pure_and_moves_with_phase(shape):
    a, va = clm.shape_points(shape, 500, rng("s", 0), 0.0)
    b, vb = clm.shape_points(shape, 500, rng("s", 0), 0.0)
    c, _ = clm.shape_points(shape, 500, rng("s", 0), 0.4)
    assert np.array_equal(a, b) and np.array_equal(va, vb)  # the same seed, the same points
    assert not np.allclose(a, c)  # phase moves them
    assert np.all((va >= 0) & (va <= 1))
    assert np.abs(a.real).max() < 1.5 and np.abs(a.imag).max() < 1.5


@pytest.mark.parametrize("shape", clm.SHAPES)
def test_trail_makes_streaks_that_end_at_the_tracer(shape):
    z, v = clm.shape_points(shape, 300, rng("s", 0), 0.5, trail=0.1)
    assert len(z) == len(v) == 300 * clm.TRAIL_SAMPLES
    head, _ = clm.shape_points(shape, 300, rng("s", 0), 0.5)
    assert np.allclose(z[:300], head)  # the first sample is the tracer itself
    assert np.abs(z - np.tile(head, clm.TRAIL_SAMPLES)).max() < 0.5  # a streak is short


def test_ocean_points_stay_near_home():
    # a swell moves the surface, not the water: a point's x never strays far from its start
    a, _ = clm.shape_points("ocean", 400, rng("s", 0), 0.0)
    b, _ = clm.shape_points("ocean", 400, rng("s", 0), 3.0)
    assert np.abs(a.real - b.real).max() < 0.12


def test_point_cloud_shape_inspects_and_animates():
    s = Scene("t")
    s.add(cloud.PointCloud(id="sea", source="shape", shape="flame", count=2000, size=(4, 3)))
    s.marker("go", 0.0)
    s.at("go").to("sea.phase", 2.0, duration=1.0)
    sem = lambda t: s.engine.inspect(t, id="sea")["objects"][0]["semantic"]  # noqa: E731
    assert sem(0.0)["shape"] == "flame" and sem(0.0)["points"] == 2000
    assert sem(1.0)["phase"] == pytest.approx(2.0)


def test_literal_colormap():
    lut = literal_colormap("#ff0000 #00ff00 #0000ff")
    assert lut is not None and len(lut) == 256
    assert literal_colormap("oklch 0.7 0.1") is not None
    assert literal_colormap("nonsense") is None and literal_colormap("#ff0000") is None
    theme = load_theme("midnight_glow")
    assert theme.resolve("colormap", "#ff0000, #0000ff") is not None
    with pytest.raises(ThemeError):
        theme.resolve("colormap", "no_such_role")
    with pytest.raises(ThemeError):  # only colormaps may be written in place
        theme.resolve("glow", "#ff0000 #0000ff")


def test_scene_takes_a_literal_colormap():
    s = Scene("t")
    s.add(cloud.PointCloud(id="c", source="shape", count=100,
                           style={"colormap": "#ff0000 #0000ff"}))  # fmt: skip
    assert s.engine.document.object("c").style["colormap"] == "#ff0000 #0000ff"


def test_big_operators_get_a_thin_space():
    assert to_mathtext(r"$\int_0^1 x^2\,dx$") == r"$\int_0^1\, x^2\,dx$"
    assert to_mathtext(r"$\sum_{n=1}^{\infty}\frac1n$") == r"$\sum_{n=1}^{\infty}\,\frac1n$"
    assert to_mathtext(r"$\oint_C f(z)$") == r"$\oint_C\, f(z)$"
    assert to_mathtext(r"$\int_a^b\,f$") == r"$\int_a^b\,f$"  # already spaced: left alone
    assert to_mathtext(r"$\int$") == r"$\int$"  # nothing follows
    assert to_mathtext(r"$(\sum_k a_k)$") == r"$(\sum_k\, a_k)$"
    assert to_mathtext(r"$\integer$") == r"$\integer$"  # not an operator
