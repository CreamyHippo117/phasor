"""Binary arrays as vectors over GF(2) (SPEC "Domain modules": bits).

    from phasor import bits

    s.add(bits.BitGrid(id="reg", rows=("1011001",)))
    s.add(bits.Stencil(id="press", grid="reg", cells=((0, 0), (0, 1)), badge=True))
    s.at("go").set("reg.rows", ("1111001",))   # a bit flips: the grid shows it from then on

``BitGrid`` is a register, a counter's rows or a Lights Out board; ``Stencil`` outlines a set
of its cells (a press, a mask, a run of bits). A stencil points at its grid by id, the way
``Tracer`` points at a curve. The numerics are in ``bits_math``.
"""

from __future__ import annotations

import math
from typing import Any, ClassVar

import numpy as np
from pydantic import Field, field_validator, model_validator

from phasor.core.objects import Bounds, DrawContext, ObjectBase, ParamsBase, Pass, register
from phasor.core.state import SceneState
from phasor.core.values import Vec3
from phasor.domains.strokes import polylines, segment_batch, with_alpha

_MAX = 64
_SQUARE = np.array([[0, 1, 2], [0, 2, 3]])


def _rect_corners(c: np.ndarray, half: float) -> np.ndarray:
    """Four corners of an axis-aligned square of half-side ``half`` about ``c``, in the plane
    z = c[2], counter-clockwise from the lower left."""
    dx, dy = np.array([half, 0.0, 0.0]), np.array([0.0, half, 0.0])
    return np.array([c - dx - dy, c + dx - dy, c + dx + dy, c - dx + dy])


@register
class BitGrid(ObjectBase):
    """A grid of on and off cells: a register, a counter's rows, a Lights Out board. A lit
    cell is a filled square in the accent colour; a dark cell is a faint square outline, so
    the whole grid stays visible. Row 0 is the top row and each row reads most significant
    bit first. ``reveal`` shows the rows top first (a counter filling in), ``col_labels`` sit
    above the columns and ``row_labels`` left of the rows. Change the bits with
    ``s.at(marker).set("id.rows", (...))``. A backdrop: labels may sit on it."""

    type: ClassVar[str] = "bit_grid"
    Style: ClassVar = {
        "color": ("emphasis", "muted"),
        "accent": ("emphasis", "highlight"),
        "stroke": ("stroke", "hairline"),
        "text": ("emphasis", "primary"),
        "size": ("text", "annotation"),
        "glow": ("glow", "none"),  # the prism look: lit cells shine
    }

    class Params(ParamsBase):
        rows: tuple[str, ...]  # each a string of '0'/'1', all the same length
        pos: Vec3 = (0.0, 0.0, 0.0)  # centre of the grid
        cell: float = Field(0.4, gt=0)  # cell pitch in world units
        gap: float = Field(0.15, ge=0, lt=1)  # share of the pitch left empty between cells
        reveal: float = Field(1.0, ge=0, le=1)  # share of rows shown, top row first
        col_labels: tuple[str, ...] = ()  # above the columns, or empty
        row_labels: tuple[str, ...] = ()  # left of the rows, or empty

        @field_validator("rows", mode="before")
        @classmethod
        def _rows(cls, v):
            return (v,) if isinstance(v, str) else tuple(v)

        @model_validator(mode="after")
        def _check(self):
            n = len(self.rows)
            if not 1 <= n <= _MAX:
                raise ValueError(f"rows: 1 to {_MAX} rows, got {n}")
            width = len(self.rows[0])
            for r in self.rows:
                if not isinstance(r, str) or set(r) - {"0", "1"}:
                    raise ValueError(f"rows: only '0' and '1', got {r!r}")
                if len(r) != width:
                    raise ValueError("rows: every row must have the same length")
            if not 1 <= width <= _MAX:
                raise ValueError(f"rows: 1 to {_MAX} columns, got {width}")
            if self.col_labels and len(self.col_labels) != width:
                raise ValueError("col_labels: one per column, or none")
            if self.row_labels and len(self.row_labels) != n:
                raise ValueError("row_labels: one per row, or none")
            return self

    # -- geometry (world axes: the grid lies in the plane z = pos[2]; row 0 on top)

    def cell_center(self, state: SceneState, r: int, c: int) -> np.ndarray:
        """World position of the centre of cell (row ``r``, column ``c``)."""
        p = self.me(state).params
        n, w = len(p.rows), len(p.rows[0])
        return np.asarray(p.pos, dtype=np.float64) + np.array(
            [(c - (w - 1) / 2) * p.cell, -(r - (n - 1) / 2) * p.cell, 0.0]
        )

    def pitch(self, state: SceneState) -> float:
        """The distance between neighbouring cell centres."""
        return float(self.me(state).params.cell)

    def _shown(self, p) -> int:
        return max(0, min(len(p.rows), math.ceil(p.reveal * len(p.rows) - 1e-9)))

    def world_bounds(self, state: SceneState) -> Bounds:
        p = self.me(state).params
        n, w = len(p.rows), len(p.rows[0])
        c = np.asarray(p.pos, dtype=np.float64)
        hx, hy = w * p.cell / 2, n * p.cell / 2
        lo = c - np.array([hx + (p.cell if p.row_labels else 0.0), hy, 0.0])
        hi = c + np.array([hx, hy + (p.cell if p.col_labels else 0.0), 0.0])
        return Bounds.of_points([lo, hi])

    def features(self, state: SceneState) -> dict[str, np.ndarray]:
        p = self.me(state).params
        lit = [
            self.cell_center(state, r, c)
            for r in range(self._shown(p))
            for c, ch in enumerate(p.rows[r])
            if ch == "1"
        ]
        out = {"center": np.asarray(p.pos, dtype=np.float64)}
        if lit:
            out["lit"] = np.array(lit)
        return out

    def semantics(self, state: SceneState) -> dict[str, Any]:
        p = self.me(state).params
        counts = [r.count("1") for r in p.rows]
        return {
            "kind": "bit_grid",
            "backdrop": True,
            "rows": list(p.rows),
            "n_rows": len(p.rows),
            "n_cols": len(p.rows[0]),
            "values": [int(r, 2) for r in p.rows],
            "popcount": counts,
            "parity": ["odd" if k % 2 else "even" for k in counts],
            "shown": self._shown(p),
        }

    def draw(self, ctx: DrawContext, state: SceneState, pass_: Pass) -> None:
        me = self.me(state)
        p = me.params
        if p.opacity <= 0:
            return
        cam = state.camera_for(me)
        glow = float(me.style["glow"])
        half = p.cell * (1 - p.gap) / 2
        on, off = [], []
        for r in range(self._shown(p)):
            for c, ch in enumerate(p.rows[r]):
                (on if ch == "1" else off).append(self.cell_center(state, r, c))
        if on:
            quads = np.concatenate([_rect_corners(c, half) for c in on])
            idx = np.concatenate([_SQUARE + 4 * k for k in range(len(on))])
            ctx.triangles(quads, idx, color=with_alpha(me.style["accent"], p.opacity), glow=glow)
        if off:
            loops = np.array([np.vstack([_rect_corners(c, half), _rect_corners(c, half)[:1]])
                              for c in off])  # fmt: skip
            w = me.style["stroke"] * float(cam.units_per_height(loops.reshape(-1, 3)[0]))
            polylines(ctx, cam, loops, w, color=with_alpha(me.style["color"], 0.55 * p.opacity),
                      glow=1.0)  # fmt: skip
        size = me.style["size"] * float(cam.units_per_height(np.asarray(p.pos)))
        size = min(size, 0.8 * p.cell)
        text = with_alpha(me.style["text"], p.opacity)
        for c, label in enumerate(p.col_labels):
            at = self.cell_center(state, 0, c) + np.array([0.0, p.cell, 0.0])
            ctx.text(label, at, size, color=text)
        for r, label in enumerate(p.row_labels[: self._shown(p)]):
            at = self.cell_center(state, r, 0) - np.array([p.cell * 0.6, 0.0, 0.0])
            ctx.text(label, at, size, color=text, anchor="right")


@register
class Stencil(ObjectBase):
    """A set of cells on a ``BitGrid`` (``grid``: its id), drawn as the outline of their
    union: only the cell edges that belong to exactly one cell of the set, so a plus shape
    is one outline and not five squares. ``fill`` washes the cells with the same colour (a
    press flash, animate it up and down); ``outline`` is the outline's opacity. With
    ``badge`` a label beside the stencil reads how many of its cells are lit and whether that
    count is even or odd. A missing grid, or cells off the grid, draw nothing."""

    type: ClassVar[str] = "stencil"
    Style: ClassVar = {
        "color": ("emphasis", "secondary"),
        "stroke": ("stroke", "regular"),
        "text": ("emphasis", "primary"),
        "size": ("text", "annotation"),
        "glow": ("glow", "none"),  # the prism look: the outline shines
    }

    class Params(ParamsBase):
        grid: str = Field(min_length=1)  # id of a BitGrid
        cells: tuple[tuple[int, int], ...]  # (row, col) pairs, at least one, distinct
        outline: float = Field(1.0, ge=0, le=1)  # outline opacity
        fill: float = Field(0.0, ge=0, le=1)  # fill opacity over the cells (a press flash)
        badge: bool = False  # draw "k lit · even/odd" beside the stencil

        @model_validator(mode="after")
        def _check(self):
            if not self.cells:
                raise ValueError("cells: at least one (row, col) pair")
            if len(set(self.cells)) != len(self.cells):
                raise ValueError("cells: every cell once")
            if any(r < 0 or c < 0 for r, c in self.cells):
                raise ValueError("cells: rows and columns count from 0")
            return self

    def _grid(self, state: SceneState):
        """(the BitGrid's state, its params) or (None, None) when there is no such grid."""
        p = self.me(state).params
        if p.grid not in state:
            return None, None
        g = state[p.grid]
        if not isinstance(g.impl, BitGrid):
            return None, None
        return g, g.params

    def _cells(self, state: SceneState) -> list[tuple[int, int]]:
        g, gp = self._grid(state)
        if g is None:
            return []
        n, w = len(gp.rows), len(gp.rows[0])
        cells = self.me(state).params.cells
        if any(not (0 <= r < n and 0 <= c < w) for r, c in cells):
            return []
        return list(cells)

    def _extent(self, state: SceneState):
        cells = self._cells(state)
        if not cells:
            return None
        g, _ = self._grid(state)
        pts = np.array([g.impl.cell_center(state, r, c) for r, c in cells])
        return pts, g.impl.pitch(state)

    def world_bounds(self, state: SceneState) -> Bounds:
        ext = self._extent(state)
        if ext is None:
            return Bounds.of_points([(0.0, 0.0, 0.0)])
        pts, pitch = ext
        return Bounds.of_points(pts, pad=pitch / 2)

    def features(self, state: SceneState) -> dict[str, np.ndarray]:
        ext = self._extent(state)
        if ext is None:
            return {}
        pts, _ = ext
        return {"center": pts.mean(axis=0), "cells": pts}

    def semantics(self, state: SceneState) -> dict[str, Any]:
        p = self.me(state).params
        out: dict[str, Any] = {"kind": "stencil", "grid": p.grid,
                               "cells": [list(c) for c in p.cells]}  # fmt: skip
        cells = self._cells(state)
        if not cells:
            out["grid_missing"] = True  # no such grid, or cells off its edge
            return out
        _, gp = self._grid(state)
        lit = sum(gp.rows[r][c] == "1" for r, c in cells)
        out["lit_inside"] = lit
        out["parity"] = "odd" if lit % 2 else "even"
        return out

    @staticmethod
    def boundary(cells) -> list[tuple[tuple[int, int], tuple[int, int]]]:
        """Edges (as pairs of lattice corners (row, col)) that belong to exactly one cell."""
        count: dict = {}
        for r, c in cells:
            for e in (((r, c), (r, c + 1)), ((r + 1, c), (r + 1, c + 1)),
                      ((r, c), (r + 1, c)), ((r, c + 1), (r + 1, c + 1))):  # fmt: skip
                count[e] = count.get(e, 0) + 1
        return [e for e, k in count.items() if k == 1]

    def draw(self, ctx: DrawContext, state: SceneState, pass_: Pass) -> None:
        me = self.me(state)
        p = me.params
        ext = self._extent(state)
        if ext is None or p.opacity <= 0:
            return
        pts, pitch = ext
        g, _ = self._grid(state)
        impl = g.impl
        cam = state.camera_for(me)
        glow = float(me.style["glow"])
        color = me.style["color"]
        if p.fill > 0:
            quads = np.concatenate([_rect_corners(c, pitch / 2) for c in pts])
            idx = np.concatenate([_SQUARE + 4 * k for k in range(len(pts))])
            # the fill takes a quarter of the outline's glow: a lit pane, not a slab
            fill_glow = 1.0 + (glow - 1.0) * 0.25  # glow 1 is plain paint
            ctx.triangles(quads, idx, color=with_alpha(color, p.fill * p.opacity), glow=fill_glow)
        if p.outline > 0:
            origin = impl.cell_center(state, 0, 0) + np.array([-pitch / 2, pitch / 2, 0.0])

            def corner(rc):  # lattice corner (row, col) -> world
                return origin + np.array([rc[1] * pitch, -rc[0] * pitch, 0.0])

            edges = self.boundary(self._cells(state))
            a = np.array([corner(e[0]) for e in edges])
            b = np.array([corner(e[1]) for e in edges])
            w = me.style["stroke"]
            grow = (w * float(cam.units_per_height(a[0]))) / 2  # square the corners off
            d = (b - a) / np.maximum(np.linalg.norm(b - a, axis=1, keepdims=True), 1e-12)
            segment_batch(ctx, cam, a - d * grow, b + d * grow, w,
                          colors=with_alpha(color, p.outline * p.opacity), glow=glow)  # fmt: skip
        if p.badge:
            sem = self.semantics(state)
            size = min(me.style["size"] * float(cam.units_per_height(pts[0])), 0.8 * pitch)
            edge = impl.world_bounds(state).hi[0]  # clear of the grid: beside its right edge
            at = np.array([edge + pitch * 0.4, pts[:, 1].mean(), pts[0, 2]])
            ctx.text(f"{sem['lit_inside']} lit · {sem['parity']}", at, size,
                     color=with_alpha(me.style["text"], p.opacity), anchor="left")  # fmt: skip
