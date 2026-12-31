"""Checks for round2/roots_motion.md (lens: roots in motion). Run: python3 roots_motion_checks.py

Every number quoted with a check mark in roots_motion.md is printed here.
Polynomials are coefficient lists, highest power first (NumPy order).
"""

import itertools

import numpy as np

np.set_printoptions(precision=4, suppress=True)


def hero(c=3.0, a0=1.0, a1=0.0):
    """z^5 + c z^2 + a1 z + a0."""
    return np.array([1, 0, 0, c, a1, a0], dtype=complex)


def winding(coefs, R, n=40000):
    t = np.linspace(0, 2 * np.pi, n + 1)
    w = np.polyval(coefs, R * np.exp(1j * t))
    ang = np.unwrap(np.angle(w))
    return (ang[-1] - ang[0]) / (2 * np.pi)


def track(coef_fn, s_values, start=None):
    """Follow roots continuously along a parameter path; returns array [len(s), n]."""
    r0 = np.roots(coef_fn(s_values[0])) if start is None else start
    out = [r0]
    for s in s_values[1:]:
        new = np.roots(coef_fn(s))
        prev = out[-1]
        # greedy nearest matching (steps are small)
        order = []
        avail = list(range(len(new)))
        for p in prev:
            j = min(avail, key=lambda k: abs(new[k] - p))
            order.append(j)
            avail.remove(j)
        out.append(new[order])
    return np.array(out)


def perm_of(paths):
    """Permutation: root i at start ends at the start position of root perm[i]."""
    start, end = paths[0], paths[-1]
    return [int(np.argmin(abs(start - e))) for e in end]


def cycles(perm):
    seen, cyc = set(), []
    for i in range(len(perm)):
        if i in seen:
            continue
        c, j = [], i
        while j not in seen:
            seen.add(j)
            c.append(j)
            j = perm[j]
        cyc.append(len(c))
    return sorted(cyc)


print("== 1. A's roots and the Newton-polygon guesses ==")
rA = np.roots(hero())
print("roots of A:", rA, "moduli", np.sort(abs(rA)))
print("guess small pair 3^(-1/2) =", 3 ** -0.5, " big trio 3^(1/3) =", 3 ** (1 / 3))
print("sum of roots", rA.sum().round(12), " product", np.prod(rA).round(12))
print("sum of log moduli", np.log(abs(rA)).sum().round(12))

print("\n== 2. The twist knob: c = 3 e^{i phi}, one lap and six laps ==")
N = 3000
phis = np.linspace(0, 2 * np.pi, N + 1)
P1 = track(lambda ph: hero(3 * np.exp(1j * ph)), phis)
perm1 = perm_of(P1)
print("one lap permutation", perm1, "cycle type", cycles(perm1))
phis6 = np.linspace(0, 12 * np.pi, 6 * N + 1)
P6 = track(lambda ph: hero(3 * np.exp(1j * ph)), phis6)
for k in range(1, 7):
    pk = perm_of(P6[: k * N + 1])
    print(f"  after {k} laps: perm {pk}  identity? {pk == list(range(5))}")
mod = abs(P1)
small = np.sort(mod, axis=1)[:, :2]
big = np.sort(mod, axis=1)[:, 2:]
print("cage of the small pair: min %.4f max %.4f" % (small.min(), small.max()))
print("cage of the big trio:  min %.4f max %.4f" % (big.min(), big.max()))
print("leash windows (settled): constant R<0.561, z^2 0.599<R<1.348, z^5 R>1.5094")
# winding of each root's own path round 0 over the full homecoming (6 laps)
for i in range(5):
    ang = np.unwrap(np.angle(P6[:, i]))
    print(f"  root starting at {P6[0, i]:.3f}: turns round 0 over 6 laps = {(ang[-1]-ang[0])/(2*np.pi):+.3f}")
print("centroid over the lap: max |sum| =", abs(P1.sum(axis=1)).max())
print("product over the lap: max |prod + 1| =", abs(np.prod(P1, axis=1) + 1).max())
# count at fixed R along the twist
for R in (0.58, 1.0, 1.40, 1.45, 1.50, 2.0):
    ws = [round(winding(hero(3 * np.exp(1j * ph)), R, 8000)) for ph in np.linspace(0, 2 * np.pi, 181)]
    print(f"  R={R}: counts seen over the twist lap = {sorted(set(ws))}")

print("\n== 3. Collisions in the c-plane for z^5 + c z^2 + 1 ==")
cmod = (3125 / 108) ** 0.2
print("|c| at collisions = (3125/108)^(1/5) =", cmod)
coll = [cmod * np.exp(1j * (np.pi + 2 * np.pi * k) / 5) for k in range(5)]
for c in coll:
    r = np.roots(hero(c))
    d = min(abs(a - b) for a, b in itertools.combinations(r, 2))
    print(f"  c = {c:.4f} (angle {np.degrees(np.angle(c)) % 360:.0f} deg): closest root pair distance {d:.2e}")
r = np.roots(hero(-cmod))
print("roots at c = -1.960:", r)
print("double root predicted at z = (2/3)^(1/5) =", (2 / 3) ** 0.2)
# window closing: min over R of (1 + R^5)/R^2
Rs = np.linspace(0.5, 1.5, 200001)
f = (1 + Rs ** 5) / Rs ** 2
print("min_R (1+R^5)/R^2 = %.5f at R = %.5f  (window for the z^2 arm closes at this |c|)" % (f.min(), Rs[f.argmin()]))

print("\n== 4. Monodromy group of the family (base c = 0, loops round each collision) ==")
base = 0.0


def loop_perm(cstar, rad=0.25, M=4000):
    # path: straight out from 0 to cstar*(1 - rad/|c|), circle round cstar, back
    u = cstar / abs(cstar)
    a = cstar - rad * u
    seg1 = np.linspace(0, 1, M) * a
    th = np.linspace(0, 2 * np.pi, M)
    circ = cstar - rad * u * np.exp(1j * th)
    seg2 = np.linspace(1, 0, M) * a
    path = np.concatenate([seg1, circ[1:], seg2[1:]])
    P = track(lambda c: hero(c), path)
    return perm_of(P), P[0]


gens = []
for c in coll:
    p, start = loop_perm(c)
    gens.append(tuple(p))
    print(f"  loop round {c:.3f}: perm {p} cycle type {cycles(p)}")
print("  base roots (fifth roots of -1):", start)
# group generated
G = {tuple(range(5))}
frontier = list(G)
while frontier:
    g = frontier.pop()
    for h in gens:
        gh = tuple(h[g[i]] for i in range(5))
        if gh not in G:
            G.add(gh)
            frontier.append(gh)
print("  size of group generated:", len(G), "(S5 has 120)")
# non-commuting: two adjacent loops in both orders
g0, g1 = gens[0], gens[1]
ab = tuple(g1[g0[i]] for i in range(5))
ba = tuple(g0[g1[i]] for i in range(5))
print("  loop0 then loop1:", ab, " loop1 then loop0:", ba, " equal?", ab == ba)

print("\n== 5. The starburst splits: z^5 + K z^2 + 1, K from 0 to 3 ==")
Ks = np.linspace(0, 3, 3001)
PK = track(lambda K: hero(K), Ks)
r0 = PK[0]
for i in range(5):
    vel = -r0[i] ** 2 / (5 * r0[i] ** 4)
    radial = (np.conj(r0[i]) * vel).real / abs(r0[i])
    print(f"  root {r0[i]:.3f} (angle {np.degrees(np.angle(r0[i])) % 360:.0f}): radial speed at K=0 {radial:+.3f}  -> ends at {PK[-1, i]:.3f} |.|={abs(PK[-1, i]):.3f}")
for K in (0.05, 0.5, 1.0, 3.0):
    print(f"  count at R=1 for K={K}: {winding(hero(K), 1.0):.3f}")
print("  z^5+1 at R=1 hits the pin: min |p| on |z|=1 =", abs(np.polyval(hero(0), np.exp(1j * np.linspace(0, 2 * np.pi, 100001)))).min().round(6))

print("\n== 6. Real K from 0 down to -3: breakaway on the real axis ==")
for K in (-1.9, -1.96, -2.0, -3.0):
    r = np.roots(hero(K))
    print(f"  K={K}: real roots {np.sort(r[abs(r.imag) < 1e-6].real)}")
print("  K -> infinity asymptote directions of the big trio: angles of (-1)^(1/3):",
      [round(np.degrees(np.angle(z)) % 360) for z in np.roots([1, 0, 0, 1])])

print("\n== 7. Coefficient's-eye view: count = 2 + winding of b_R round c ==")
for R in (0.3, 0.8, 1.2, 1.45, 3.0):
    t = np.linspace(0, 2 * np.pi, 40001)
    b = -(R ** 3 * np.exp(3j * t) + R ** -2 * np.exp(-2j * t))
    ang = np.unwrap(np.angle(b - 3))
    wb = (ang[-1] - ang[0]) / (2 * np.pi)
    print(f"  R={R}: winding of b round 3 = {wb:+.3f}, 2 + it = {2 + wb:.3f}, direct count {winding(hero(), R):.3f}")
# b passes through c=3 exactly at root radii
for R in (0.5751, 1.4154, 1.5094):
    t = np.linspace(0, 2 * np.pi, 400001)
    b = -(R ** 3 * np.exp(3j * t) + R ** -2 * np.exp(-2j * t))
    print(f"  R={R}: closest approach of b to 3 = {abs(b - 3).min():.4f}")
print("  shop toy with ring:wheel = 5:3 has arm speeds 1 and -2/3, i.e. 3 and -2 per 3 laps (hypotrochoid)")

print("\n== 8. Root velocity = -z^k / p'(z) (nudge a_k) ==")
rA = np.roots(hero())
dp = np.polyder(hero())
eps = 1e-7
rA2 = np.roots(hero(3 + eps))
for z in rA:
    pred = -z ** 2 / np.polyval(dp, z)
    num = (rA2[np.argmin(abs(rA2 - z))] - z) / eps
    print(f"  root {z:.4f}: |p'| = {abs(np.polyval(dp, z)):.3f}, predicted dz/dc {pred:.4f}, numeric {num:.4f}")

print("\n== 9. Root locus of the constant knob = arg p = pi curves (left half of the tripwire) ==")
# for K > 0, roots of p + K satisfy p(z) = -K (negative real)
for K in (0.5, 2.0, 10.0):
    for z in np.roots(hero() + np.array([0, 0, 0, 0, 0, K])):
        v = np.polyval(hero(), z)
        assert abs(v.imag) < 1e-8 and v.real < 0
print("  checked: every root of A + K (K = 0.5, 2, 10) has p(z) on the negative real axis")
# tripwire count on left half at R where locus crosses: count crossings of negative real axis at R=1.2
R = 1.2
t = np.linspace(0, 2 * np.pi, 200001)
w = np.polyval(hero(), R * np.exp(1j * t))
s = np.sign(w.imag)
idx = np.where((s[:-1] != s[1:]) & (w.real[:-1] < 0))[0]
print(f"  at R=1.2 the pen crosses the negative real axis {len(idx)} times, at t (deg) =",
      np.round(np.degrees(t[idx]), 1), " -> K values", np.round(-w.real[idx], 3))

print("\n== 10. Wilkinson: (x-1)...(x-20), nudge x^19 coefficient by -2^-23 ==")
W = np.poly(np.arange(1, 21)).astype(float)
print("  x^19 coefficient:", W[1])
try:
    import mpmath  # noqa: F401

    print("  mpmath available")
except ImportError:
    # NumPy's roots on degree 20 is not accurate enough; use a companion matrix in long double
    # via Newton polishing from numpy guesses with exact integer arithmetic for the coefficients.
    from fractions import Fraction

    Wf = [Fraction(int(round(c))) for c in np.poly(np.arange(1, 21))]
    # exact integer coefficients via Python ints
    coeffs = [1]
    for r in range(1, 21):
        coeffs = [a - r * b for a, b in zip(coeffs + [0], [0] + coeffs)]
    pert = list(map(Fraction, coeffs))
    pert[1] -= Fraction(1, 2 ** 23)

    def peval(cs, z):
        acc = 0j
        for c in cs:
            acc = acc * z + complex(c)
        return acc

    # high-precision eval with Python complex isn't enough either; use decimal-free trick:
    # Durand-Kerner with Fractions is too slow; instead polish with numpy longdouble Horner.
    cs_ld = np.array([np.longdouble(c.numerator) / np.longdouble(c.denominator) for c in pert])

    def horner(z):
        re = np.longdouble(0)
        im = np.longdouble(0)
        zr, zi = np.longdouble(z.real), np.longdouble(z.imag)
        dre = np.longdouble(0)
        dim = np.longdouble(0)
        for c in cs_ld:
            dre, dim = dre * zr - dim * zi + re, dre * zi + dim * zr + im
            re, im = re * zr - im * zi + c, re * zi + im * zr
        return complex(re, im), complex(dre, dim)

    guess = np.roots(cs_ld.astype(float))
    pol = []
    for z in guess:
        for _ in range(200):
            v, d = horner(z)
            z = z - v / d
        pol.append(z)
    pol = np.array(sorted(pol, key=lambda z: (round(z.real, 3), z.imag)))
    print("  perturbed roots (Newton-polished in long double):")
    for z in pol:
        print("    ", np.round(z, 4))

print("\n== 11. A smaller braid a viewer can check: z^3 - 3z + c ==")
cub = lambda c: np.array([1, 0, -3, c], dtype=complex)
for c in (2.0, -2.0):
    print(f"  c={c}: roots {np.roots(cub(c))}")


def loop_cub(cstar, rad=0.5, M=4000):
    a = cstar - rad * np.sign(cstar)
    seg1 = np.linspace(0, 1, M) * a
    th = np.linspace(0, 2 * np.pi, M)
    circ = cstar - rad * np.sign(cstar) * np.exp(1j * th)
    seg2 = np.linspace(1, 0, M) * a
    path = np.concatenate([seg1, circ[1:], seg2[1:]])
    P = track(cub, path)
    return perm_of(P), P[0]


pa, st = loop_cub(2.0)
pb, _ = loop_cub(-2.0)
print("  base c = 0 roots:", st)
print("  loop round c=+2:", pa, " loop round c=-2:", pb)
ab = [pb[pa[i]] for i in range(3)]
ba = [pa[pb[i]] for i in range(3)]
print("  +2 then -2:", ab, "  -2 then +2:", ba, " equal?", ab == ba)

print("\n== 12. Voices and drone: log2 moduli of A's roots (octaves above/below radius 1) ==")
print("  ", np.round(np.log2(np.sort(abs(np.roots(hero())))), 3))
q = np.array([1, 0, 0, 3, 0.4j, 1])
print("  q (A + 0.4iz) moduli:", np.round(np.sort(abs(np.roots(q))), 3),
      " log2:", np.round(np.log2(np.sort(abs(np.roots(q)))), 3))

print("\n== 13. Spaghetti chart: root moduli along real K in [0, 3] (z^5 + K z^2 + 1) ==")
Ks = np.linspace(0, 3, 30001)
PK = track(lambda K: hero(K), Ks)
M = abs(PK)
labels = ["single (180 deg)", "pair in (108/252)", "pair in", "pair out (36/324)", "pair out"]
order0 = np.argsort(np.degrees(np.angle(PK[0])) % 360)
for i in range(5):
    m = M[:, i]
    a0 = np.degrees(np.angle(PK[0, i])) % 360
    s = f"  root from angle {a0:5.0f}: modulus 1 -> {m[-1]:.3f}"
    for R in (0.8, 1.2, 1.45):
        cross = np.where((m[:-1] - R) * (m[1:] - R) < 0)[0]
        if len(cross):
            s += f"; crosses R={R} at K={Ks[cross[0]]:.3f}"
    print(s)
single = M[:, np.argmin(abs(PK[0] + 1))]
pairout = M[:, np.argmin(abs(PK[0] - np.exp(1j * np.pi / 5)))]
print("  single strand always above the outgoing pair for K>0?", bool(np.all(single[1:] > pairout[1:])))
for K in (0.5, 1.0, 2.0):
    print(f"  count at R=1.45 for K={K}: {winding(hero(K), 1.45):.3f}")

print("\n== 14. The tripwire crossings at R=1.2 sit on the root locus of A + K at K = 5 ==")
r5 = np.roots(hero() + np.array([0, 0, 0, 0, 0, 5]))
print("  roots of z^5 + 3z^2 + 6:", r5, " moduli", np.round(abs(r5), 4))
print("  angles (deg) of those with |z| ~ 1.2:", np.round(np.degrees(np.angle(r5[abs(abs(r5) - 1.2) < 0.01])), 1))

print("\n== 15. Cage walls are touched only when the arms fold flat (phi = pi, c = -3) ==")
for z in np.roots(hero(-3)):
    if abs(z.imag) < 1e-9:
        x = z.real
        print(f"  real root {x:+.4f}: arms z^5 = {x**5:+.4f}, -3z^2 = {-3*x*x:+.4f}, 1  -> all on the real line, sum {x**5-3*x*x+1:+.1e}")

print("\n== 16. Semitone cluster: A's outer roots as pitches over a drone at radius 1 ==")
mods = np.sort(abs(np.roots(hero())))
print("  semitones above radius 1:", np.round(12 * np.log2(mods), 2))
print("  gap between the outer pair and the real root: %.2f semitones" % (12 * np.log2(mods[4] / mods[2])))
