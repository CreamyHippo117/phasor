"""Checks for round2/games.md (game-designer lens). Run: python3 games_checks.py"""

import numpy as np

A = [1, 0, 0, 3, 0, 1]  # z^5 + 3z^2 + 1, highest power first (np.roots order)


def wind_coeffs(c, R, N=40000, centre=0.0):
    """Winding of the pen round the pin for polynomial c (highest first) on |z - centre| = R."""
    t = np.linspace(0, 2 * np.pi, N, endpoint=False)
    z = centre + R * np.exp(1j * t)
    w = np.polyval(c, z)
    d = np.angle(np.roll(w, -1) / w)
    return int(round(d.sum() / (2 * np.pi)))


def wind_fn(f, R, N=40000):
    t = np.linspace(0, 2 * np.pi, N, endpoint=False)
    w = f(R * np.exp(1j * t))
    d = np.angle(np.roll(w, -1) / w)
    return int(round(d.sum() / (2 * np.pi)))


def wind_sampled(w):
    """Winding as a computer (or a frame-sampled film) would count it from samples."""
    d = np.angle(np.roll(w, -1) / w)
    return int(round(d.sum() / (2 * np.pi)))


print("== 1. 50:50 lifeline: real coefficients => parity of count = [sign p(R) != sign p(-R)]")
for R in [0.3, 0.8, 1.2, 1.45, 3.0]:
    W = wind_coeffs(A, R)
    pR, pm = np.polyval(A, R), np.polyval(A, -R)
    print(f"  A  R={R}: count {W}, p(R)={pR:.3f}, p(-R)={pm:.3f}, parity says {'odd' if pR * pm < 0 else 'even'}")
rng = np.random.default_rng(7)
bad = 0
for _ in range(2000):
    n = rng.integers(2, 9)
    c = rng.normal(size=n + 1)
    R = rng.uniform(0.2, 2.5)
    rr = np.abs(np.roots(c))
    if np.min(np.abs(rr - R)) < 1e-3:
        continue
    W = int(np.sum(rr < R))
    odd = np.polyval(c, R) * np.polyval(c, -R) < 0
    bad += (W % 2 == 1) != odd
print(f"  2000 random real polys: parity rule failures = {bad}")

print("\n== 2. Rigged claw machine: f = z + c*conj(z) + i")
for R in [0.5, 2, 10]:
    t = np.linspace(0, 2 * np.pi, 2001)
    z = R * np.exp(1j * t)
    w = z + np.conj(z) + 1j
    print(f"  c=1 R={R}: min |pen - pin| = {np.min(np.abs(w)):.4f} (pen on segment Im=1)")
for eps in [0.1, 0.01]:
    c = 1 - eps
    zero = -1j / eps
    f = lambda z: z + c * np.conj(z) + 1j
    print(f"  c=1-{eps}: f(-i/eps) = {abs(f(zero)):.2e}; winding R=0.5*|zero|: {wind_fn(f, 0.5 / eps)}, R=2*|zero|: {wind_fn(f, 2 / eps)}")
f = lambda z: z + 1.1 * np.conj(z) + 1j
print(f"  c=1.1 (backward arm longer): zero at {(1j / -0.1)}: f={abs(f(10j)):.1e}; winding at R=20: {wind_fn(f, 20)}")

print("\n== 3. Hide a zero at infinity: eps z^5 + 3z^2 + 1")
for eps in [1, 1e-3, 1e-6]:
    r = np.sort(np.abs(np.roots([eps, 0, 0, 3, 0, 1])))
    print(f"  eps={eps:g}: radii {np.round(r, 3)}; (3/eps)^(1/3) = {(3 / eps) ** (1 / 3):.3f}")

print("\n== 4. Boss: e^z and e^z - 1; truncations scaled by N vs Szego curve |z e^(1-z)| = 1")
for R in [1, 4, 7, 10, 13]:
    print(f"  R={R}: winding e^z {wind_fn(np.exp, R)}, e^z - 1 {wind_fn(lambda z: np.exp(z) - 1, R)}")
from math import factorial

try:
    import mpmath  # high precision: np.roots is useless here past N ~ 40 (coefficients span 100+ orders)

    mpmath.mp.dps = 120
    for N in [10, 20, 40, 80]:
        cs = [mpmath.mpf(N) ** k / mpmath.factorial(k) for k in range(N, -1, -1)]
        zs = np.array([complex(r) for r in mpmath.polyroots(cs, maxsteps=400, extraprec=600)])
        g = np.abs(zs * np.exp(1 - zs))
        print(f"  N={N}: |z e^(1-z)| over scaled zeros: min {g.min():.3f} max {g.max():.3f}; |z| {np.abs(zs).min():.3f}-{np.abs(zs).max():.3f}; nearest to 1: {zs[np.argmin(np.abs(zs - 1))]:.3f}")
except ImportError:
    print("  (install mpmath for the Szego check)")

print("\n== 5. Wagon wheel: count from N frames per lap")
for N in [6, 8, 9, 10, 11, 12, 16]:
    t = 2 * np.pi * np.arange(N) / N
    z = np.exp(1j * t)
    print(f"  z^5, {N} frames/lap -> reads {wind_sampled(z ** 5)}")
for R in [1.2, 3.0]:
    res = []
    for N in range(4, 40):
        t = 2 * np.pi * np.arange(N) / N
        res.append((N, wind_sampled(np.polyval(A, R * np.exp(1j * t)))))
    good = [N for N, w in res if w == wind_coeffs(A, R)]
    # smallest N from which every larger N up to 39 is right
    first_safe = next(N for N in range(4, 40) if all(w == wind_coeffs(A, R) for M, w in res if M >= N))
    print(f"  A R={R}: true {wind_coeffs(A, R)}; reads " + ", ".join(f"{N}:{w}" for N, w in res[:10]) + f" ...; right for every N >= {first_safe}")

print("\n== 6. Speedrun 100%: box in A's 5 zeros with square lassos (count on the boundary)")


def square_count(c, x0, y0, s, N=4000):
    k = np.linspace(0, 1, N, endpoint=False)
    edges = [x0 + s * k + 1j * y0, x0 + s + 1j * (y0 + s * k), x0 + s * (1 - k) + 1j * (y0 + s), x0 + 1j * (y0 + s * (1 - k))]
    z = np.concatenate(edges)
    return wind_sampled(np.polyval(c, z))


def speedrun(c, tol, skip_fourth):
    laps = 1
    boxes = [(-2.0, -2.0, 4.0, square_count(c, -2, -2, 4))]
    done = []
    while boxes:
        x, y, s, n = boxes.pop()
        if s <= tol:
            done.append((x, y, s, n))
            continue
        h = s / 2
        kids = [(x, y), (x + h, y), (x, y + h), (x + h, y + h)]
        counts = []
        for i, (a, b) in enumerate(kids):
            if skip_fourth and i == 3:
                counts.append(n - sum(counts))
            else:
                counts.append(square_count(c, a, b, h))
                laps += 1
        for (a, b), m in zip(kids, counts):
            if m > 0:
                boxes.append((a, b, h, m))
    return laps, done


for tol in [0.0625, 0.0078125]:
    l1, d1 = speedrun(A, tol, False)
    l2, d2 = speedrun(A, tol, True)
    print(f"  box side {tol}: {l1} laps counting all four quarters, {l2} laps with 'fourth quarter is free'; boxes found {len(d2)}, counts {[b[3] for b in d2]}")
print(f"  A's roots: {np.round(np.roots(A), 4)}")

print("\n== 7. Lengths vs phases: arms 0, 2, 5 of lengths 1, 3R^2, R^5; one secret dial psi")
R = 1.45
L0, L2, L5 = 1, 3 * R**2, R**5
print(f"  at R={R}: lengths {L0}, {L2:.3f}, {L5:.3f} (no arm beats the other two)")
psis = np.linspace(0, 2 * np.pi, 720, endpoint=False)
counts = []
for psi in psis:
    c = [L5 * np.exp(1j * psi), 0, 0, L2, 0, L0]  # phases 0,0 on arms 0,2; psi on arm 5 (z -> z R scaled out)
    # count zeros of a5 w^5 + a2 w^2 + a0 inside |w|<1 (w = z/R)
    counts.append(int(np.sum(np.abs(np.roots(c)) < 1)))
vals, freq = np.unique(counts, return_counts=True)
print("  count -> share of the dial: " + ", ".join(f"{v}: {f / len(psis):.3f}" for v, f in zip(vals, freq)))
# the dial invariant: rotating z by alpha multiplies a2 by e^{2i alpha}, a5 by e^{5i alpha}; output rotation multiplies all
# so only psi = phase(a5) + 3 phase(a0) - ... matters; check: random phases give the same count as the reduced dial
ok = 0
for _ in range(300):
    ph = rng.uniform(0, 2 * np.pi, 3)
    c = [L5 * np.exp(1j * ph[2]), 0, 0, L2 * np.exp(1j * ph[1]), 0, L0 * np.exp(1j * ph[0])]
    n_full = int(np.sum(np.abs(np.roots(c)) < 1))
    # invariant: divide by a0 phase, rotate input so a2 phase 0: alpha = -(ph1-ph0)/2 ; a5 phase becomes ph2-ph0+5 alpha
    alpha = -(ph[1] - ph[0]) / 2
    psi = ph[2] - ph[0] + 5 * alpha
    c2 = [L5 * np.exp(1j * psi), 0, 0, L2, 0, L0]
    ok += n_full == int(np.sum(np.abs(np.roots(c2)) < 1))
print(f"  reduced dial agrees with random full phases: {ok}/300")
print("  (true A has psi = 0: count", int(np.sum(np.abs(np.roots([L5, 0, 0, L2, 0, L0])) < 1)), ")")

print("\n== 8. Which counts can arms 0, 2, 5 make at R = 1? (random lengths and phases)")
seen = {}
for _ in range(200000):
    m = np.exp(rng.normal(0, 1.5, 3)) * np.exp(1j * rng.uniform(0, 2 * np.pi, 3))
    k = int(np.sum(np.abs(np.roots([m[2], 0, 0, m[1], 0, m[0]])) < 1))
    seen[k] = seen.get(k, 0) + 1
print("  counts seen:", dict(sorted(seen.items())))
seen = {}
for _ in range(100000):
    m = np.exp(rng.normal(0, 1.5, 3)) * np.exp(1j * rng.uniform(0, 2 * np.pi, 3))
    k = int(np.sum(np.abs(np.roots([m[2], 0, 0, m[1], 0, m[0]])) < 1))
    seen[k] = seen.get(k, 0) + 1
print("  repeat:", dict(sorted(seen.items())))

print("\n== 9. Shell game: spin A's constant arm a0 = e^{i phi} once round the pin")


def track(path_c):
    roots = np.roots([1, 0, 0, 3, 0, path_c[0]])
    order = roots.copy()
    hist = [order.copy()]
    for c0 in path_c[1:]:
        new = np.roots([1, 0, 0, 3, 0, c0])
        # match each tracked root to the nearest new root
        out = np.empty_like(order)
        used = set()
        for i, r in enumerate(order):
            j = min((j for j in range(5) if j not in used), key=lambda j: abs(new[j] - r))
            used.add(j)
            out[i] = new[j]
        order = out
        hist.append(order.copy())
    return np.array(hist)


for rad in [1.0, 3.0]:
    ph = np.linspace(0, 2 * np.pi, 20001)
    h = track(rad * np.exp(1j * ph))
    start, end = h[0], h[-1]
    perm = [int(np.argmin(np.abs(start - e))) for e in end]
    print(f"  |a0|={rad}: start {np.round(start, 3)}")
    print(f"           tracked root i ends where root perm[i] started: perm = {perm}")
    if rad == 1.0:
        mods = np.abs(h)
        small = np.sort(mods, axis=1)[:, :2]
        print(f"           smallest two moduli along the loop: phi=0 {np.round(small[0], 4)}, phi=pi/2 {np.round(small[5000], 4)}, phi=pi {np.round(small[10000], 4)}")
        print(f"           max gap between the two small moduli along the loop: {np.max(small[:, 1] - small[:, 0]):.4f}")
# branch points: c where z^5 + 3z^2 + c has a double root
zc = np.roots([5, 0, 0, 6])
cs = -(zc**5 + 3 * zc**2)
print(f"  branch points c: 0 and {np.round(cs, 3)} (|c| = {np.abs(cs).round(4)})")

print("\n== 10. Price is Right bids for A's smallest and largest zero radii")
f_lo = lambda R: 1 - (3 * R**2 + R**5)
lo, hi = 0.1, 1.0
for _ in range(60):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if f_lo(mid) > 0 else (lo, mid)
f_hi = lambda R: R**5 - (3 * R**2 + 1)
a, b = 1.0, 3.0
for _ in range(60):
    mid = (a + b) / 2
    a, b = (a, mid) if f_hi(mid) > 0 else (mid, b)
rr = np.sort(np.abs(np.roots(A)))
print(f"  safe low bid (constant arm wins) {lo:.4f} vs smallest zero {rr[0]:.4f} ({100 * (rr[0] - lo) / rr[0]:.1f}% under)")
print(f"  safe high bid (top arm wins) {b:.4f} vs largest zero {rr[-1]:.4f}; Cauchy's bid 1 + max|a_k/a_n| = 4")

print("\n== 11. Lap counter: finish line = ray from the pin, A at R = 1.2")
print("  (the +x ray is a bad finish line for real coefficients: the pen starts ON it, p(R) is real)")
t = np.linspace(0, 2 * np.pi, 200001)
w = np.polyval(A, 1.2 * np.exp(1j * t))
y = w.imag
crossings = np.where((np.sign(y[:-1]) != np.sign(y[1:])) & (w.real[:-1] > 0))[0]
ticks = sum(1 for i in crossings if y[i] < 0 < y[i + 1])
tocks = sum(1 for i in crossings if y[i] > 0 > y[i + 1])
print(f"  +x ray: forward {ticks}, WRONG WAY {tocks}, net {ticks - tocks} (count {wind_coeffs(A, 1.2)})")
for ang in [np.pi / 2, np.pi, 3 * np.pi / 2]:
    ww = w * np.exp(-1j * ang)
    yy = ww.imag
    cr = np.where((np.sign(yy[:-1]) != np.sign(yy[1:])) & (ww.real[:-1] > 0))[0]
    tk = sum(1 for i in cr if yy[i] < 0 < yy[i + 1])
    tc = sum(1 for i in cr if yy[i] > 0 > yy[i + 1])
    print(f"  ray at {np.degrees(ang):.0f} deg: forward {tk}, wrong way {tc}, net {tk - tc}")

print("\n== 12. Bomb: cut one wire of A, count at R = 1")
for name, c in [("cut constant: z^5+3z^2", [1, 0, 0, 3, 0, 0]), ("cut middle: z^5+1", [1, 0, 0, 0, 0, 1]), ("cut top: 3z^2+1", [3, 0, 1])]:
    print(f"  {name}: zero moduli {np.round(np.sort(np.abs(np.roots(c))), 4)}")
for R in [0.99, 1.01]:
    print(f"  z^5+1 at R={R}: count {wind_coeffs([1, 0, 0, 0, 0, 1], R)}")

print("\n== 13. Operation: a wiggly sweep (circle centre wanders, radius grows and shrinks)")
s = np.linspace(0, 1, 4001)
centre = 0.4 * np.sin(7 * s) + 0.3j * np.cos(5 * s) - 0.2
radius = 0.02 + 2.6 * s + 0.35 * np.sin(23 * s)
counts = np.array([wind_coeffs(A, r, N=3000, centre=c) for c, r in zip(centre, radius)])
jumps = np.diff(counts)
print(f"  start {counts[0]}, end {counts[-1]}, buzzes {np.count_nonzero(jumps)}, up-steps {jumps[jumps > 0].sum()}, down-steps {-jumps[jumps < 0].sum()}, net {jumps.sum()}")

print("\n== 14. Bot's lookup table for A (green zones from the settled facts)")
for R in [0.3, 0.5, 0.58, 0.8, 1.2, 1.4, 1.45, 1.6, 3]:
    arms = np.array([1, 3 * R**2, R**5])
    k = np.argmax(arms)
    win = arms[k] > arms.sum() - arms[k]
    print(f"  R={R}: {'bot answers ' + str([0, 2, 5][k]) + ' without drawing' if win else 'bot must draw'}; true {wind_coeffs(A, R)}")
