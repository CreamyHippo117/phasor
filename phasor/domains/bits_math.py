"""Binary arrays as vectors over GF(2): counting, Gray code, syndromes and Lights Out.

Pure NumPy, no drawing. Bits are ``uint8`` arrays whose first entry is the most significant
bit (so ``bits_of(6, 4)`` is ``[0, 1, 1, 0]``). The objects that draw them are in ``bits``.
"""

from __future__ import annotations

import numpy as np


def bits_of(n: int, width: int) -> np.ndarray:
    """``n`` as ``width`` bits, most significant first (``n`` is taken modulo 2**width)."""
    if width < 0:
        raise ValueError("width must be at least 0")
    n = int(n) % (1 << width) if width else 0
    return np.array([(n >> (width - 1 - k)) & 1 for k in range(width)], dtype=np.uint8)


def value_of(bits) -> int:
    """The integer a row of bits (or a '0'/'1' string) reads as, most significant first."""
    out = 0
    for b in _as_bits(bits):
        out = (out << 1) | int(b)
    return out


def _as_bits(bits) -> np.ndarray:
    if isinstance(bits, str):
        if set(bits) - {"0", "1"}:
            raise ValueError(f"bits must be '0' or '1', got {bits!r}")
        return np.array([int(c) for c in bits], dtype=np.uint8)
    return (np.asarray(bits).astype(np.int64) & 1).astype(np.uint8)


def gray(n: int) -> int:
    """The reflected Gray code of ``n``: ``n ^ (n >> 1)``."""
    return int(n) ^ (int(n) >> 1)


def gray_inverse(g: int) -> int:
    """The ``n`` whose Gray code is ``g`` (the prefix XOR of its bits)."""
    n, g = 0, int(g)
    while g:
        n ^= g
        g >>= 1
    return n


def carry_mask(n: int, width: int) -> np.ndarray:
    """The bits that flip when ``n`` counts up to ``n + 1``: the bits of ``n ^ (n + 1)``, a
    staircase of ones from the last place up to and including the first 0 bit."""
    return bits_of(int(n) ^ (int(n) + 1), width)


def syndrome(bits) -> int:
    """The XOR of the 1-based positions of the lit bits (the Hamming-code syndrome: 0 when the
    parities all agree, otherwise the position of the flipped bit)."""
    out = 0
    for k, b in enumerate(_as_bits(bits), start=1):
        if b:
            out ^= k
    return out


def _gf2(M) -> np.ndarray:
    return (np.atleast_2d(np.asarray(M)).astype(np.int64) & 1).astype(np.uint8)


def _rref(M: np.ndarray) -> tuple[np.ndarray, list[int]]:
    A, pivots, r = M.copy(), [], 0
    for c in range(A.shape[1]):
        if r >= A.shape[0]:
            break
        hit = np.nonzero(A[r:, c])[0]
        if len(hit) == 0:
            continue
        k = r + int(hit[0])
        A[[r, k]] = A[[k, r]]
        rows = np.nonzero(A[:, c])[0]
        for i in rows[rows != r]:
            A[i] ^= A[r]
        pivots.append(c)
        r += 1
    return A, pivots


def gf2_rank(M) -> int:
    """The rank of a 0/1 matrix over GF(2)."""
    return len(_rref(_gf2(M))[1])


def gf2_nullspace(M) -> np.ndarray:
    """A basis of ``{x : M x = 0}`` over GF(2), one vector per row (shape (k, columns))."""
    A = _gf2(M)
    R, pivots = _rref(A)
    n = A.shape[1]
    free = [c for c in range(n) if c not in pivots]
    basis = np.zeros((len(free), n), dtype=np.uint8)
    for k, f in enumerate(free):
        basis[k, f] = 1
        for row, c in enumerate(pivots):
            basis[k, c] = R[row, f]
    return basis


def plus(r: int, c: int, rows: int, cols: int) -> list[tuple[int, int]]:
    """A cell and its neighbours that are on the board: what one Lights Out press flips."""
    cells = [(r, c), (r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)]
    return [(i, j) for i, j in cells if 0 <= i < rows and 0 <= j < cols]


def lights_out_matrix(rows: int, cols: int) -> np.ndarray:
    """The (rows*cols) x (rows*cols) matrix of Lights Out over GF(2): column ``j`` is the press
    of cell ``j`` (cells numbered row by row), so ``A @ presses % 2`` is what the presses flip."""
    n = rows * cols
    A = np.zeros((n, n), dtype=np.uint8)
    for r in range(rows):
        for c in range(cols):
            for i, j in plus(r, c, rows, cols):
                A[i * cols + j, r * cols + c] = 1
    return A


def chase(board, top) -> tuple[np.ndarray, np.ndarray]:
    """Light chasing: press the cells of the top-row pattern ``top``, then, row by row, press
    the cell under every lit cell. Returns (presses, the bottom row left over): the board is
    solved when that row is dark. ``board`` is (rows, cols) of 0/1; ``top`` has ``cols`` bits."""
    b = _gf2(board).copy()
    rows, cols = b.shape
    top = _as_bits(top)
    if len(top) != cols:
        raise ValueError(f"top has {len(top)} bits for {cols} columns")
    presses = np.zeros((rows, cols), dtype=np.uint8)
    presses[0] = top
    for r in range(rows):
        if r > 0:
            presses[r] = b[r - 1]
        for c in np.nonzero(presses[r])[0]:
            for i, j in plus(r, int(c), rows, cols):
                b[i, j] ^= 1
    return presses, b[-1].copy()
