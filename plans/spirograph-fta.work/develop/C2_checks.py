"""Checks for develop/C2.md (five roots, no formula, one toy).

Run: uv run python plans/spirograph-fta.work/develop/C2_checks.py
Every number quoted in C2.md is printed here, in the order the plan uses it.

The counter used throughout is the plan's own "safe step" program: walk the loop in steps so
short that the pen cannot move further than its current distance to the pin. The pen's speed is
at most the sum of the arms' tip speeds (sum of k|a_k|rho^(k-1) per unit of z-step, rho the
largest |z| on the loop), so a z-step of |p(z)| / L is safe. Each step then turns the needle by
less than a quarter turn, which is read without ambiguity, and the count is exact. Near a zero on
the loop the safe step shrinks to nothing: that is the stall (softlock) of animation 8.
"""

import numpy as np
import mpmath as mp

A = np.array([1, 0, 0, 3, 0, 1], dtype=complex)  # z^5 + 3z^2 + 1, highest power first


def P(c, z):
    return np.polyval(c, z)


def speed_bound(c, rho):
    """Upper bound on |p'(z)| for |z| <= rho: sum of k|a_k| rho^(k-1)."""
    n = len(c) - 1
    return sum(k * abs(c[n - k]) * rho ** (k - 1) for k in range(1, n + 1))


def local_speed_bound(c, centre, r):
    """Upper bound on |p'(z)| for |z - centre| <= r, from the toy re-centred at centre."""
    b = recentre(c, centre)
    return sum(k * abs(b[k]) * r ** (k - 1) for k in range(1, len(b)))


def safe_count(c, path, length, rho, max_steps=2_000_000, safety=0.9, local=None):
    """Count turns of p along path(s), s in [0, length), with safe steps. Returns (count, steps).

    Returns (None, steps) if the safe step falls below 1e-12 (the pen is on the pin).
    local = (centre, r) uses the re-centred toy for a tighter speed limit."""
    L = speed_bound(c, rho) if local is None else local_speed_bound(c, *local)
    s, steps, total = 0.0, 0, 0.0
    w = P(c, path(0.0))
    while s < length:
        ds = safety * abs(w) / L
        if ds < 1e-12:
            return None, steps
        s2 = min(s + ds, length)
        w2 = P(c, path(s2 % length))
        total += np.angle(w2 / w)
        w, s = w2, s2
        steps += 1
        if steps > max_steps:
            return None, steps
    return int(round(total / (2 * np.pi))), steps


def circle(R, centre=0.0):
    return (lambda s: centre + R * np.exp(1j * s / R)), 2 * np.pi * R, abs(centre) + R


def square(x0, y0, side):
    def path(s):
        e, u = divmod(s, side)
        e = int(e) % 4
        return [complex(x0 + u, y0), complex(x0 + side, y0 + u),
                complex(x0 + side - u, y0 + side), complex(x0, y0 + side - u)][e]
    rho = max(abs(complex(x, y)) for x in (x0, x0 + side) for y in (y0, y0 + side))
    return path, 4 * side, rho


def count_circle(c, R, centre=0.0):
    return safe_count(c, *circle(R, centre))


def count_square(c, x0, y0, side, local=False):
    loc = (complex(x0 + side / 2, y0 + side / 2), side / np.sqrt(2)) if local else None
    return safe_count(c, *square(x0, y0, side), local=loc)


def recentre(c, z0):
    """Coefficients b_k of p(z0 + h) = sum b_k h^k (lowest first)."""
    from math import comb
    n = len(c) - 1
    a = c[::-1]  # lowest first
    b = np.zeros(n + 1, dtype=complex)
    for k in range(n + 1):
        for j in range(k + 1):
            b[j] += a[k] * comb(k, j) * z0 ** (k - j)
    return b


def dense_count(c, path, length, N=200_000):
    s = np.linspace(0, length, N, endpoint=False)
    w = np.array([P(c, path(x)) for x in s])
    return int(round(np.sum(np.angle(np.roll(w, -1) / w)) / (2 * np.pi)))


print("== 1. The challenge: A's roots, the real graph")
r = np.roots(A)
r = r[np.argsort(np.abs(r))]
for z in r:
    print(f"  root {z.real:+.4f} {z.imag:+.4f}i   |z| = {abs(z):.4f}   angle = {np.degrees(np.angle(z)):7.2f} deg")
x = np.linspace(-3, 3, 600001)
y = np.polyval(A.real, x)
print(f"  real sign changes on [-3, 3]: {int(np.sum(np.diff(np.sign(y)) != 0))}")
xc = -(6 / 5) ** (1 / 3)
print(f"  real graph: bump at x = {xc:.4f}, height {np.polyval(A.real, xc):.3f}; dip at x = 0, height 1")
print(f"  real root by bisection: {float(mp.findroot(lambda t: t**5 + 3*t**2 + 1, -1.5)):.6f}")

print("\n== 2. The toy: arm lengths 1, 3R^2, R^5 and tip speeds k|a_k|R^k")
for R in (0.3, 1.0, 1.2, 3.0):
    print(f"  R = {R}: arms 1, {3*R**2:.4g}, {R**5:.4g}; tip speeds 0, {6*R**2:.4g}, {5*R**5:.4g}")

print("\n== 3. Compass: the count at R = 1.2, curls are not the count, the 'count the reds' ray")
R = 1.2
t = np.linspace(0, 2 * np.pi, 20001)
w = P(A, R * np.exp(1j * t))
print(f"  count at R = 1.2: {count_circle(A, 1.2)[0]}")
# self-crossings of the drawing at R = 1.2 (segment intersection, coarse polyline)
tt = np.linspace(0, 2 * np.pi, 4001)[:-1]
ww = P(A, R * np.exp(1j * tt))
seg = np.stack([ww, np.roll(ww, -1)], 1)


def crosses(a, b, c_, d):
    def orient(p, q, r_):
        return np.sign((q - p).real * (r_ - p).imag - (q - p).imag * (r_ - p).real)
    return orient(a, b, c_) != orient(a, b, d) and orient(c_, d, a) != orient(c_, d, b)


nx = 0
M = len(seg)
xs = seg[:, 0].real
for i in range(M):
    a, b = seg[i]
    lo, hi = min(a.real, b.real), max(a.real, b.real)
    for j in range(i + 2, M):
        if i == 0 and j == M - 1:
            continue
        c_, d = seg[j]
        if max(c_.real, d.real) < lo or min(c_.real, d.real) > hi:
            continue
        if crosses(a, b, c_, d):
            nx += 1
print(f"  self-crossings of the drawing at R = 1.2: {nx}")
for ray_deg in (90.0, 30.0, 135.0):
    ang = np.radians(ray_deg)
    rot = w * np.exp(-1j * ang)          # ray becomes the positive real axis
    hits = 0
    net = 0
    for a, b in zip(rot[:-1], rot[1:]):
        if (a.imag < 0) != (b.imag < 0):
            xcross = a.real - a.imag * (b.real - a.real) / (b.imag - a.imag)
            if xcross > 0:
                hits += 1
                net += 1 if b.imag > a.imag else -1
    print(f"  ray at {ray_deg:5.1f} deg: {hits} crossings, net {net}")
half = np.unwrap(np.angle(P(A, 3 * np.exp(1j * np.linspace(0, np.pi, 5001)))))
print(f"  stop the crank at half a lap (R = 3): the needle has turned {(half[-1]-half[0])/(2*np.pi):.3f} turns, pen not home")

print("\n== 4. The wedge (biggest arm wins), Venus")
print(f"  Venus: arcsin(0.7233) = {np.degrees(np.arcsin(0.7233)):.2f} deg")
for R, big in ((3.0, 'z^5'), (0.3, 'const')):
    arms = np.array([1, 3 * R**2, R**5])
    walker = R**5 if big == 'z^5' else 1.0
    leash = arms.sum() - walker
    t = np.linspace(0, 2 * np.pi, 200001)
    z = R * np.exp(1j * t)
    wk = z**5 if big == 'z^5' else np.ones_like(z)
    dev = np.degrees(np.max(np.abs(np.angle(P(A, z) / wk))))
    print(f"  R = {R}: walker {walker:.4g}, leash {leash:.4g}, wedge half-angle {np.degrees(np.arcsin(leash/walker)):.2f} deg, "
          f"largest actual deviation {dev:.2f} deg, count {count_circle(A, R)[0]}")
lo = float(mp.findroot(lambda R: 3 * R**2 + R**5 - 1, 0.5))
hi = float(mp.findroot(lambda R: R**5 - 3 * R**2 - 1, 1.5))
print(f"  wedge goes flat (walker = leash): R = {lo:.4f} (low end), R = {hi:.4f} (high end)")
print(f"  243 > 27 + 1: {243 > 28};  1 > 0.27 + 0.00243: {1 > 0.27 + 0.3**5}")

print("\n== 5. The knob: counts, the moat (closest approach) and the safe nudge")
for R in (0.3, 0.5, 0.8, 1.0, 1.2, 1.45, 3.0):
    print(f"  R = {R}: count {count_circle(A, R)[0]}")
for R0, R1 in ((0.5, 0.52), (0.5, 0.55), (0.56, 0.57)):
    tt = np.linspace(0, 2 * np.pi, 100001)
    w0 = P(A, R0 * np.exp(1j * tt))
    w1 = P(A, R1 * np.exp(1j * tt))
    moat = np.min(np.abs(w0))
    move = np.max(np.abs(w1 - w0))
    print(f"  nudge {R0} -> {R1}: moat (closest approach) {moat:.3f}, largest pen move {move:.3f}, safe: {move < moat}")
print("  safe nudges chained from 0.3 upward (each nudge = the largest step the moat allows):")
R = 0.3
nudges = 0
tt = np.linspace(0, 2 * np.pi, 20001)
while R < 0.575 and nudges < 100000:
    w0 = np.abs(P(A, R * np.exp(1j * tt)))
    moat = w0.min()
    # pen moves at most d/dR of the arms' lengths times dR: 6R dR + 5R^4 dR (lengths 3R^2, R^5)
    dR = 0.01
    for _ in range(50):  # speed bound taken at the far end R + dR, so the bound holds over the nudge
        dR = 0.9 * moat / (6 * (R + dR) + 5 * (R + dR) ** 4)
    R += dR
    nudges += 1
    if nudges in (1, 2, 3, 5, 10, 20, 40, 80):
        print(f"    after {nudges} nudges R = {R:.5f}, moat {moat:.4f}")
print(f"    reaching R = 0.575 takes {nudges} nudges (root at 0.575075); moat at 0.5745: {np.abs(P(A, 0.5745*np.exp(1j*tt))).min():.5f}")
z0 = r[0] if r[0].imag > 0 else r[1]
print(f"  first zero z0 = {z0:.4f}: |z0| = {abs(z0):.6f}, angle {np.degrees(np.angle(z0)):.2f} deg")

print("\n== 6. Binary search on the knob, and how many samples a lap")


def bsearch(lo, hi, lo_count, digits):
    n = 0
    while hi - lo > 0.5 * 10 ** (-digits):
        mid = (lo + hi) / 2
        n += 1
        if count_circle(A, mid)[0] > lo_count:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2, n


b1, n1 = bsearch(1.45, 3.0, 4, 6)
print(f"  bracket [1.45, 3] (counts 4, 5): {n1} counts -> {b1:.6f}")
b0, n0 = bsearch(0.0001, 3.0, 0, 6)
print(f"  bracket [0, 3] (counts 0, 5), first jump: {n0} counts -> {b0:.6f}")
print(f"  first three guesses from [1.45, 3]: {(1.45+3)/2:.4f}, {(1.45+2.225)/2:.4f}, {(1.45+1.8375)/2:.4f}")
for R in (0.3, 1.0, 3.0, 1.52, 1.51, 1.5095):
    cnt, steps = count_circle(A, R)
    print(f"  R = {R}: count {cnt}, safe samples in the lap {steps}")
print(f"  2n = 10: the z^5 arm needs > 10 samples a lap just to be read (half a turn per step);"
      f" necessary, not sufficient")
# a fixed 11-sample lap that gets it wrong near a zero
for N in (11, 12, 40, 200):
    for R in (3.0, 1.52):
        tt = np.linspace(0, 2 * np.pi, N, endpoint=False)
        ww = P(A, R * np.exp(1j * tt))
        cnt = int(round(np.sum(np.angle(np.roll(ww, -1) / ww)) / (2 * np.pi)))
        print(f"  fixed {N:3d} samples at R = {R}: reads {cnt} (true {count_circle(A, R)[0]})")

print("\n== 7. Free the loop: off-centre circles, squares, counts add")
print(f"  circle radius 0.1 round z0: {count_circle(A, 0.1, z0)[0]}; round conj(z0): {count_circle(A, 0.1, np.conj(z0))[0]}")
print(f"  circle radius 0.3 round 0.6i: {count_circle(A, 0.3, 0.6j)[0]}")
big = (-1.97, -1.97, 4.0)
print(f"  big square [-1.97, 2.03]^2: closest edge point to 0 at |z| = 1.97 > 1.5094; "
      f"1.97^5 = {1.97**5:.2f} vs 3*1.97^2 + 1 = {3*1.97**2+1:.2f}")
print(f"  big square count: {count_square(A, *big)}  (dense check {dense_count(A, *square(*big)[:2])})")
h = 2.0
kids = {'lower-left': (-1.97, -1.97), 'lower-right': (0.03, -1.97), 'upper-left': (-1.97, 0.03), 'upper-right': (0.03, 0.03)}
for k, (a, b) in kids.items():
    print(f"  {k:12s} child: {count_square(A, a, b, h)[0]}")
# the shared edge walked both ways: winding of a path out and back is zero
print("  corridor out and back adds 0 (by construction: the two angle sums are negatives)")

print("\n== 8. The speedrun: the softlock at -1.5094, the jiggle, laps to 1/16 and 1/128")
print(f"  [-2, 2]^2: edge y = 0 runs through the real root; |p(-1.509410)| = {abs(P(A, -1.509410)):.2e}")
cnt, steps = count_square(A, -2, -2, 2)  # lower-left child shares the edge y = 0
print(f"  lower-left child of [-2, 2]^2 with safe steps: count {cnt} (None = stalled) after {steps} steps")


def speedrun(x0, y0, side, tol, skip_fourth):
    laps = 1
    samples = 0
    n, s0 = count_square(A, x0, y0, side)
    samples += s0
    boxes = [(x0, y0, side, n)]
    done = []
    while boxes:
        x, y, s, n = boxes.pop()
        if s <= tol + 1e-15:
            done.append((x, y, s, n))
            continue
        hh = s / 2
        kk = [(x, y), (x + hh, y), (x, y + hh), (x + hh, y + hh)]
        counts = []
        for i, (a, b) in enumerate(kk):
            if skip_fourth and i == 3:
                counts.append(n - sum(counts))
            else:
                m, st = count_square(A, a, b, hh)
                if m is None:
                    raise RuntimeError("stall")
                counts.append(m)
                laps += 1
                samples += st
        for (a, b), m in zip(kk, counts):
            if m > 0:
                boxes.append((a, b, hh, m))
    return laps, done, samples


for tol in (1 / 16, 1 / 128):
    l1, d1, s1 = speedrun(-1.97, -1.97, 4.0, tol, False)
    l2, d2, s2 = speedrun(-1.97, -1.97, 4.0, tol, True)
    print(f"  side {tol}: {l1} laps counting all four, {l2} with the free fourth; leaves {len(d2)}, "
          f"counts {[b[3] for b in d2]}; safe samples (free-fourth run) {s2}")
    if tol == 1 / 16:
        for (x, y, s, n) in sorted(d2):
            inside = [z for z in r if x <= z.real <= x + s and y <= z.imag <= y + s]
            print(f"    leaf [{x:.4f}, {x+s:.4f}] x [{y:.4f}, {y+s:.4f}] count {n} holds {np.round(inside, 4)}")
# level by level lit squares
lit = [(-1.97, -1.97, 4.0)]
for level in range(1, 4):
    new = []
    for (x, y, s) in lit:
        hh = s / 2
        for (a, b) in [(x, y), (x + hh, y), (x, y + hh), (x + hh, y + hh)]:
            if count_square(A, a, b, hh)[0] > 0:
                new.append((a, b, hh))
    lit = new
    print(f"  level {level}: {len(lit)} lit squares of side {lit[0][2]}")
print("  laps per extra binary digit once five leaves are separate: 5 leaves x 3 laps = 15")

print("\n== 9. Dive into a leaf: the toy re-centred at a point")




b = recentre(A, z0)
print(f"  at the root z0 = {z0:.4f}: arms b0..b5 = {np.round(b, 3)}")
print(f"  |b|: {np.round(np.abs(b), 4)}")
eps = 0.01
lens = np.abs(b) * eps ** np.arange(6)
print(f"  on a circle of radius 0.01: arm lengths {lens}; b1 arm {lens[1]:.4f} vs rest {lens[2:].sum():.2e}")
print(f"  tiny square of side 0.02 round z0: count {count_square(A, z0.real-0.01, z0.imag-0.01, 0.02)[0]}")
zq = 0.3 + 0.3j
bq = recentre(A, zq)
print(f"  at 0.3+0.3i (no root): b0 = p = {bq[0]:.4f} (|b0| = {abs(bq[0]):.4f}); arms {np.round(np.abs(bq), 3)}")
for s in (0.6, 0.2, 0.02):
    lens = np.abs(bq) * (s / 2 * np.sqrt(2)) ** np.arange(6)
    print(f"    square of side {s} round it: fixed arm {lens[0]:.4f} vs rest at the corners {lens[1:].sum():.4f};"
          f" count {count_square(A, zq.real-s/2, zq.imag-s/2, s)[0]}")
zr = r[np.argmin(np.abs(r + 1.5094))]
br = recentre(A, zr)
print(f"  at the real root {zr.real:.4f}: b1 = p'(z0) = {br[1].real:.3f} (a pure stretch)")
print(f"  at z0: b1 = p'(z0) = {b[1]:.3f}, as a matrix [[a, -b],[b, a]] det = {abs(b[1])**2:.2f}")
# the jump of 2 at 0.575 explained: the circle at 0.58 holds the two roots z0, conj z0
print(f"  knob circle R = 0.58 count {count_circle(A, 0.58)[0]} = leaves on z0 and conj(z0)")

print("\n== 10. Lift the fog: domain colouring; the checksum")
# hue = direction of p(z): along a leaf edge, the hue runs the wheel count times
for (x, y, s, n) in sorted(d2):
    path, length, rho = square(x, y, s)
    ss = np.linspace(0, length, 4001)
    ph = np.unwrap(np.angle([P(A, path(v)) for v in ss]))
    print(f"    leaf count {n}: hue turns {(ph[-1]-ph[0])/(2*np.pi):.3f} times round its edge")
prod = np.poly(r)
print(f"  (z - r1)...(z - r5) = {np.round(prod.real, 10)} (imag max {np.max(np.abs(prod.imag)):.1e})")
print(f"  product of radii {np.prod(np.abs(r)):.6f} (= |a0/a5| = 1)")
print(f"  sum of roots {np.sum(r).real:.2e} (minus the z^4 arm, which is 0)")
print(f"  pair products: (z - z0)(z - conj z0) = z^2 {-2*z0.real:+.4f} z {abs(z0)**2:+.4f}")

print("\n== 11. Coda: the nastiest five zeros; Wilkinson")
C5 = np.poly([1, 1, 1, 1, 1]).astype(complex)
C5n = C5.copy()
C5n[-1] -= 1e-10
print(f"  (z - 1)^5 coefficients {np.poly([1]*5).astype(int)}")
rn = [complex(v) for v in mp.polyroots([mp.mpf(v.real) for v in C5n], maxsteps=200, extraprec=200)]
print(f"  constant arm nudged by -1e-10: roots at distance {np.round([abs(v-1) for v in rn], 6)} from 1; (1e-10)^(1/5) = {1e-10**0.2}")
for C, name in ((C5, 'before'), (C5n, 'after')):
    print(f"  {name}: square of side 0.2 round 1 reads {count_square(C, 0.9, -0.1, 0.2, local=True)[0]};"
          f" side 0.005 round 1 reads {count_square(C, 1-0.0025, -0.0025, 0.005, local=True)[0]}")
print(f"  np.roots in double on (z - 1)^5 (no nudge): distances from 1 {np.round(np.abs(np.roots(np.poly([1]*5)) - 1), 5)}")
print(f"  double rounding 2^-52 = {2.0**-52:.2e}; its fifth root {(2.0**-52)**0.2:.2e}")
mp.mp.dps = 60
W = [mp.mpf(1)]
for k in range(1, 21):
    W = [a - k * b for a, b in zip(W + [0], [0] + W)]
Wn = list(W)
Wn[1] = Wn[1] - mp.mpf(2) ** -23
roots_w = mp.polyroots(Wn, maxsteps=500, extraprec=500)
cpx = sorted([complex(v) for v in roots_w if abs(mp.im(v)) > 1e-6], key=lambda v: (v.real, v.imag))
print(f"  Wilkinson nudge a19 = -210 - 2^-23: complex roots {[f'{v.real:.2f}{v.imag:+.2f}i' for v in cpx if v.imag > 0]}")


def wcount(coeffs, R, N=200000):
    t = np.linspace(0, 2 * np.pi, N, endpoint=False)
    z = R * np.exp(1j * t)
    zz = [mp.mpc(v) for v in z[::50]]
    w = [mp.polyval(coeffs, v) for v in zz]
    tot = 0
    for a, b_ in zip(w, w[1:] + w[:1]):
        tot += mp.arg(b_ / a)
    return int(mp.nint(tot / (2 * mp.pi)))


print(f"  Wilkinson count on |z| = 30: before {wcount(W, 30)}, after {wcount(Wn, 30)}")
