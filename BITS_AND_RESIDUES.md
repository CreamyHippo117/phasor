# Bits and residues: the objects the 2026-12-13 brainstorm survivors need

Owner, 2026-12-13: "build those things". "Those things" are the phasor gaps recorded on the five
survivors in `ideas/LEDGER.md` (`leftover_chords_after_fours`, `gray_code_is_counting_in_the_carry_basis`,
`slope_lattice_snaps_square`, `blind_sender_three_bits`, `lights_out_measure_is_invisible_move`).
This plan builds the objects. It does not build the videos: those go through `/scene-plan` when
the owner picks one.

Three work packages, each for one Sonnet subagent in its own worktree. They touch different
code files. The shared files (`docs/ai/API.md`, `kit/examples.toml`, `tests/test_final.py`) get
one block each, in the places named below, so merging is mechanical. **Do not touch**
`kit/WISHLIST.md`, `llms.txt`, `ideas/`, `CLAUDE.md` or `SPEC.md`. The coordinator does those at merge.

No contract changes. Every new type keeps contract 5 (`Params` + `draw`), and partner objects
read another object only through `state[id].impl`, the way `Tracer` and `Callout` do (contract 3
holds: everything is a pure function of the document and t). No GPU kernels.

## What every package must deliver (CLAUDE.md conventions)

For every new type:
- `Params` with validation (bad input raises `ValueError` in `Params(...)`), `draw`, `semantics`
  (plain data, `"kind"` first), and `world_bounds`/`features` where the type draws something
  findable. The inspector output is plain data.
- A Google-style class docstring that says what the viewer sees; style roles from existing
  roles only (`emphasis.*`, `stroke.*`, `text.*`, `glow.*`, `colormap.*`); a `glow` role so the
  prism look shines it.
- An entry in `docs/ai/API.md` with a ```python block that runs in CI (`tests/test_docs.py`);
  make it assert something from `inspect(...)["objects"][0]["semantic"]`.
- An example in `examples/` that builds a `Scene` called `s` with the default look (prism),
  anchors motion to markers with verbs, and passes `s.engine.lint(strict=True) == []`.
- A `kit/examples.toml` entry (`kind`, `tier`, `teaches`), as for `[examples.band]`.
- `tests/test_final.py`: add the type's fewest required params to `REQUIRED`. A partner type
  (one that points at another object) needs its partner in the test scene: add a set like
  `IN_ROOM`/`SWEPT` and the fixture code that adds the partner, following how those work.
- A test file with the numbers checked against known maths, run with `passes=None` and with
  OpenGL (`MODES` as in `tests/test_band.py`), plus a golden storyboard
  (`tests/golden/<software|gpu>/<name>.png`, made with `PHASOR_UPDATE_GOLDEN=1`). **Open the
  golden PNG with the Read tool and look at it before committing.** If it looks wrong, it is wrong.
- Numerics go in `domains/<name>_math.py` (pure NumPy, no drawing). Drawing goes through
  `domains/strokes.py` helpers and `ctx.triangles` / `ctx.text`. Grep before adding a helper.
- Files use `encoding="utf-8"`. No `subprocess`.

Gates before reporting done (each in the worktree):

```bash
uv sync --extra gl --extra encode
uv run ruff check . && uv run ruff format --check .
uv run lint-imports
uv run pytest tests/test_<yours>.py tests/test_final.py tests/test_docs.py tests/test_layers.py -q
```

Headless GL needs `libegl1 libgl1-mesa-dri` (already installed in this container). Report:
the files changed, the gate output (pass counts), the golden's path, and anything you could
not do. Commit on your worktree branch. Do not push. Do not merge.

---

## Package A: chords on a residue clock (`algebra`)

Serves `leftover_chords_after_fours`. Files: `phasor/domains/algebra.py`,
`phasor/domains/algebra_math.py`, `examples/leftover_chords.py`, `tests/test_chords.py`, a golden.

### A1. `ClockDiagram` grows three params (defaults draw exactly what it draws today)

- `show: Literal["all", "nonzero", "units"] = "all"`: which residues get a dot and a label.
  `"units"` means gcd(k, n) = 1. Hidden residues draw nothing. `semantics` adds `"shown"`
  (sorted list) and keeps every existing key unchanged.
- `orbit: float = Field(1.0, ge=0, le=1)`: the opacity of the subgroup highlighting (accent
  dots and the orbit polygon). 0 gives a plain ring of equal dots. Today `step=1` lights every
  dot and draws a polygon through all of them, which the chord picture must be able to turn off.
- A public method `point(self, state, k) -> np.ndarray` (world position of residue k, the
  same formula as `_pts`), for partner objects.
- Dots that a `Chord` has taken fade (see `take` below). The clock finds the chords that name it
  by scanning `state.objects` for `chord` objects with `clock == me.id`, and multiplies dot
  k's alpha by `1 - max(take of chords containing k)`. Its label fades with it.

Check: the existing tests in `tests/test_domains9.py` and `tests/test_life.py` and the
existing goldens that show a clock still pass bit-identical.

### A2. New type `algebra.Chord`

A chord (2 members) or a convex polygon (3+ members) joining residues on a `ClockDiagram`.

```python
class Params(ParamsBase):
    clock: str = Field(min_length=1)          # id of a ClockDiagram
    members: tuple[int, ...]                  # 2..12 distinct residues, drawn in ring order
    progress: float = Field(1.0, ge=0, le=1)  # draw-on along the outline (verb `create` style)
    fill: float = Field(0.0, ge=0, le=1)      # fill opacity of a polygon (3+ members)
    bend: float = 0.0                         # 2 members only: arc bulging toward the centre,
                                              # sagitta = bend * chord length (0 = straight)
    take: float = Field(0.0, ge=0, le=1)      # the chord and its members' dots fade out together
    label: str = ""                           # text at the chord's midpoint, on the side away
                                              # from the ring's centre
```

- Members are sorted by residue before drawing, so a family {x, -x, 1/x, -1/x} on a clock
  whose 0 is at the top draws as a convex isosceles trapezoid. Validation: at least 2,
  distinct, non-negative. At draw time a member outside the clock's n, a hidden member, or a
  missing clock draws nothing and does not raise. Find out how `Tracer`/`Callout` handle a
  missing partner (lint or not) and do the same.
- `semantics`: `kind`, `clock`, `members` (ring order), `closed` (3+ members), `progress`,
  `take`, `label`.
- Style: `color` → `emphasis.highlight`, `fill` uses the same colour, `stroke` →
  `stroke.regular`, `text`, `size` → `text.annotation`, `glow` → `glow.none`.

### A3. `algebra_math.unit_families(n) -> list[tuple[int, ...]]`

The orbits of {x, -x, 1/x, -1/x} on the units mod n, each sorted, the list sorted by first
element. Known values (test them):
- n = 13: `[(1, 12), (2, 6, 7, 11), (3, 4, 9, 10), (5, 8)]`
- n = 11: `[(1, 10), (2, 5, 6, 9), (3, 4, 7, 8)]`
- n = 15: `[(1, 14), (2, 7, 8, 13), (4, 11)]`
- For every prime 3 ≤ p < 500: the number of 2-element families is 2 if p ≡ 1 mod 4, else 1,
  and the second 2-element family {x, p-x} has x² ≡ -1.

### A4. Example `examples/leftover_chords.py`

Mod 11 (left) and mod 13 (right), `show="nonzero"`, `orbit=0`. Markers in order:
1. Horizontal chords {x, p-x} draw on (one `Chord` per pair).
2. The family trapezoids light (`fill` up), one at a time, then each is taken (`take` → 1).
   The negation chords inside a family are taken with it.
3. What is left: {1,10}; {1,12} and {5,8}. Label {5,8} with `"5 · 5 = 25 = -1"`.
4. A third clock: the units mod 15 (`n=15, show="units"`): trapezoid {2,7,8,13} is taken,
   {1,14} and {4,11} stay.
Use `algebra_math.unit_families` to build the chords. No narration needed.

### A5. API.md placement

In "## Domains, wave 2: pde, algebra, calc", directly after the block about
`CayleyGraph`/`CayleyTable` (around the `more.add(algebra.CayleyTable(...))` line): one
paragraph on `show`/`orbit`, one on `Chord`, one python block.

---

## Package B: binary arrays (`bits`, new domain)

Serves `gray_code_is_counting_in_the_carry_basis`, `blind_sender_three_bits` and
`lights_out_measure_is_invisible_move`. Files: `phasor/domains/bits_math.py`,
`phasor/domains/bits.py`, `phasor/domains/__init__.py` (import + `__all__`),
`phasor/__init__.py` (`_MODULES["bits"] = "phasor.domains.bits"`), `examples/gray_code.py`,
`examples/lights_out.py`, `tests/test_bits.py`, goldens. If `.importlinter` or
`tests/test_layers.py` list domain modules, add `bits` there the same way.

### B1. `bits_math.py` (pure NumPy; bits are uint8 arrays, rows read most significant first)

- `bits_of(n, width) -> np.ndarray` and `value_of(bits) -> int`
- `gray(n)` = n ^ (n >> 1); `gray_inverse(g)` (prefix XOR)
- `carry_mask(n, width)`: the bits of n XOR (n+1)
- `syndrome(bits) -> int`: XOR of the 1-based positions of the lit bits.
  `syndrome("1011001") == 0b001`, `syndrome("1011101") == 0b100`.
- `gf2_rank(M)`, `gf2_nullspace(M) -> np.ndarray` (rows = basis vectors)
- `plus(r, c, rows, cols) -> list[tuple[int, int]]`: a cell and its in-board neighbours
- `lights_out_matrix(rows, cols)`: (rows·cols)², column j = the press of cell j
- `chase(board, top) -> tuple[np.ndarray, np.ndarray]`: press the top-row pattern `top`, then
  press under every lit cell row by row. Return (presses, final bottom row).

Known values (test them): 5×5 `gf2_rank` = 23; the nullspace has 4 elements (zero, the
12-cell pattern of columns 1, 3, 5 without the middle row, its transpose, and their sum of
weight 16); exactly 4 of the 32 top rows chase a dark 5×5 board back to dark; every plus
covers 0 or 2 cells of either 12-cell pattern; `gray_inverse(gray(n)) == n` and
`gray(n) ^ gray(n+1)` has one bit for n < 2**12.

### B2. New type `bits.BitGrid`

A grid of on/off cells: a register, a counter's rows, a Lights Out board.

```python
class Params(ParamsBase):
    rows: tuple[str, ...]                    # each a string of '0'/'1', all the same length
    pos: Vec3 = (0.0, 0.0, 0.0)              # centre of the grid
    cell: float = Field(0.4, gt=0)           # cell pitch in world units
    gap: float = Field(0.15, ge=0, lt=1)     # share of the pitch left empty between cells
    reveal: float = Field(1.0, ge=0, le=1)   # share of rows shown, top row first
    col_labels: tuple[str, ...] = ()         # above the columns (e.g. "001".."111"), or empty
    row_labels: tuple[str, ...] = ()         # left of the rows, or empty
```

Validation: 1-64 rows and columns, only '0'/'1', equal lengths, label counts match or are
empty. Draw an on cell as a filled square (`accent`, emphasis.highlight) and an off cell as a
faint square outline (`color`, emphasis.muted), with `ctx.triangles` for fills (see how
`CayleyTable.draw` makes its quads). Public methods for partners: `cell_center(state, r, c)`
and `pitch(state)`. `semantics`: `kind`, `rows`, `n_rows`, `n_cols`, `values` (each row as an
int), `popcount` and `parity` per row. `features`: centres of the lit cells. A scene changes
bits with `s.at(m).set("id.rows", (...))`. Check that this works and that the change shows
in `state_at`.

### B3. New type `bits.Stencil`

A set of cells on a `BitGrid`, drawn as the outline of their union, optionally filled. It
serves a Lights Out stencil, a press (a plus), or a highlighted run of bits.

```python
class Params(ParamsBase):
    grid: str = Field(min_length=1)            # id of a BitGrid
    cells: tuple[tuple[int, int], ...]         # (row, col) pairs, at least one, distinct
    outline: float = Field(1.0, ge=0, le=1)    # outline opacity
    fill: float = Field(0.0, ge=0, le=1)       # fill opacity over the cells (a press flash)
    badge: bool = False                        # draw "k lit · even/odd" beside the stencil
```

The outline is the union's boundary: every cell edge that belongs to exactly one cell of
the set. `semantics` reads the grid's rows from `state[grid]`: `kind`, `grid`, `cells`,
`lit_inside` (count), `parity` ("even"/"odd"). A missing grid or out-of-range cells draw
nothing and do not raise (match `Tracer`/`Callout`). Style: `color` → emphasis.secondary,
`fill` the same colour, `stroke` → stroke.regular, `text`, `size` → text.annotation,
`glow` → glow.none.

### B4. Examples

- `examples/gray_code.py` (the card's frame): a 16-row BitGrid counting 0..15 revealed row
  by row; beside it the flipped bits of each step as 1-row BitGrids (or one 15-row grid);
  the four staircase masks gathered into a 4-row triangle; then the Gray column
  (`bits_math.gray`) and its one-cell steps. Build the rows with `bits_math`.
- `examples/lights_out.py`: a dark 5×5 board; the 12 cells of the first quiet pattern pressed
  one at a time (a `Stencil` plus flashes with `fill`, the board's `rows` set after each
  press) until the board is dark again; then the two quiet patterns as `Stencil`s with
  `badge=True` while random presses keep both parities even.

### B5. API.md placement

A new section `## Bits: binary arrays as vectors over GF(2) (bits)` directly before
`## Graphs and networks`, with a python block that builds a 7-cell register, asserts its
semantics, and asserts a Stencil's `lit_inside`.

---

## Package C: the quarter-turn lattice (`algebra`)

Serves `slope_lattice_snaps_square`. Files: `phasor/domains/algebra.py` (a new class
appended after `Permutation`; stay out of `ClockDiagram`), `phasor/domains/algebra_math.py`
(new functions appended at the end), `examples/two_squares_lattice.py`,
`tests/test_mod_lattice.py`, a golden. Package A edits the same two files in other places.
Keep your additions in one contiguous block at the end of each file.

### C1. `algebra_math`

- `sqrt_minus_one(p) -> int | None`: the smaller root of x² ≡ -1 mod p, or None
- `lattice_dots(p, a, half) -> np.ndarray`: integer points (x, y) with -half ≤ x, y < half
  (a half-open window, so every column holds exactly 2·half/p dots when p divides 2·half)
  and y ≡ a·x mod p
- `reduced_basis(p, a) -> tuple[np.ndarray, np.ndarray]`: Lagrange-Gauss reduction of the
  basis (1, a), (0, p); the first vector is a shortest one

Known values (test them): p = 13, a = 5: shortest squared length 13, (−2, 3) is a dot,
`lattice_dots(13, 5, 13)` (the 26×26 window from −13 to 12) holds 52 dots, one per 13 cells. a = 3: shortest (±1, ±3), squared
length 10, and its quarter turn is not a dot. For every prime p ≡ 1 mod 4 below 400 with
a = `sqrt_minus_one(p)`: the shortest squared length is p, and its quarter turn is in the
lattice. For p ≡ 3 mod 4: `sqrt_minus_one` is None.

### C2. New type `algebra.ModLattice`

```python
class Params(ParamsBase):
    p: int = Field(13, ge=2, le=97)
    a: int = 5
    half: int = Field(6, ge=1, le=40)         # window -half <= x, y < half (lattice units)
    pos: Vec3 = (0.0, 0.0, 0.0)               # where the origin sits
    unit: float = Field(0.25, gt=0)           # world units per lattice step
    turn: float = Field(0.0, ge=0, le=1)      # a ghost copy rotated by turn * 90 degrees
                                              # about the origin (0: no ghost)
    square: float = Field(0.0, ge=0, le=1)    # fade in the cells of the reduced basis (a
                                              # square grid when a^2 = -1 mod p)
    color_by: Literal["none", "column"] = "none"  # "column": hue by x mod p (colormap)
    grid: float = Field(0.0, ge=0, le=1)      # faint integer grid behind the dots
```

Dots via `strokes.disc_batch`. The ghost is drawn faint (`color` role), the real dots in
`accent`. `semantics`: `kind`, `p`, `a`, `a_squared_mod_p`, `quarter_turn_invariant`,
`shortest` (vector and squared length), `basis` (both reduced vectors), `dots` (count
shown), `density` (1/p), and `two_squares` ((u, v) with u² + v² = p) when invariant, else
None. `features`: the dot positions. `world_bounds`: the window.

### C3. Example `examples/two_squares_lattice.py`

p = 13. Slope 3 first: the ghost turns (`turn` 0 → 1) and lands between the dots. Then the
slope changes to 5 (`s.at(m).set`, or a second object crossfaded); the ghost turns and lands
on the dots; `square` fades in the tilted square grid of side (3, 2). Add one
`linalg.Arrow` for w = (3, 2) and one for its quarter turn (−2, 3).

### C4. API.md placement

In "## Domains, wave 2: pde, algebra, calc", after Package A's block if it is there, else
directly after the `CayleyTable` block: one paragraph and one python block that asserts
`two_squares == (3, 2)` (or (2, 3); say which in the docstring) for p = 13, a = 5.

---

## Merge (coordinator)

1. Merge A, then C (both touch `algebra.py` and `algebra_math.py` in different places), then B.
2. Full gates on the merged branch: `uv run ruff check . && uv run ruff format --check .`,
   `uv run lint-imports`, `uv run pytest -q` (record pass/skip counts).
3. Look at every new golden and the three example storyboards.
4. Add `kit/WISHLIST.md` entries marked **Built (2026-12-13)**. Regenerate `llms.txt`
   (`uv run python -m phasor.mcp.llms`). Note the new objects on each card in `ideas/LEDGER.md`
   ("Phasor gap: built").
5. Untested on Windows and CUDA (nothing here uses CUDA; the Windows CI job runs the
   `passes=None` tests).

Not in scope: the older ledger gaps (a heat map on grid sites, a cut-away 3D shell, a curve
on a twisted cylinder) and the killed card's value/log residue clock.
