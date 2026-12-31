"""Checks for develop/A2.md (spirograph proves the fundamental theorem of algebra, path A2).

Plain NumPy. Run from the repo root:
    uv run python plans/spirograph-fta.work/develop/A2_checks.py
Every number quoted in A2.md is printed here (or asserted) under the animation that uses it.
"""

import numpy as np

np.set_printoptions(precision=4, suppress=True)
TAU = 2 * np.pi


def A(z):  # the hero, z^5 + 3z^2 + 1
    return z**5 + 3 * z**2 + 1


def dA(z):
    return 5 * z**4 + 6 * z


def q(z):  # A with one complex coefficient
    return z**5 + 3 * z**2 + 0.4j * z + 1


def wind_curve(w):
    """Net turns of the needle (pin at 0) round a closed sampled curve w[0..N], w[N] == w[0]."""
    return np.sum(np.angle(w[1:] / w[:-1])) / TAU


def wind(f, R, N=200_000, centre=0.0):
    t = np.linspace(0, TAU, N + 1)
    return wind_curve(f(R * np.exp(1j * t)) - centre)


def section(title):
    print("\n== " + title)


# ---------------------------------------------------------------- the hero
section("A = z^5 + 3z^2 + 1: zeros, radii, angles")
roots = np.roots([1, 0, 0, 3, 0, 1])
roots = roots[np.argsort(np.abs(roots))]
for r in roots:
    print(f"  zero {r:.4f}  radius {abs(r):.4f}  angle {np.degrees(np.angle(r)) % 360:.1f} deg")
print("  product of radii", round(float(np.prod(np.abs(roots))), 4))
for R in [0.3, 0.8, 1.2, 1.45, 1.6, 2.0, 3.0]:
    print(f"  count at R = {R}: {wind(A, R):.3f}")

# ---------------------------------------------------------------- animation 1-2: trap and needle
section("Anim 1-2: the trap drawing R = 1.2 (count 2, three petals, three curls)")
R = 1.2
N = 40_000
t = np.linspace(0, TAU, N + 1)
w = A(R * np.exp(1j * t))
vel = 1j * R * np.exp(1j * t) * dA(R * np.exp(1j * t))  # d/dt of the pen
print("  needle turns (count):", round(wind_curve(w), 3))
print("  tangent turns (heading):", round(wind_curve(vel), 3), "-> extra turns = curls")
dphase = np.angle(w[1:] / w[:-1])
print("  needle ever swings back (clockwise)?", bool((dphase < 0).any()),
      " fraction of lap swinging back:", round(float((dphase < 0).mean()), 3))
# self-crossings (segment intersection, coarse)
M = 3000
tt = np.linspace(0, TAU, M + 1)
P = A(R * np.exp(1j * tt))
a, b = P[:-1], P[1:]


def crosses(p1, p2, p3, p4):
    d1, d2 = p2 - p1, p4 - p3
    den = d1.real * d2.imag - d1.imag * d2.real
    with np.errstate(divide="ignore", invalid="ignore"):
        s = ((p3 - p1).real * d2.imag - (p3 - p1).imag * d2.real) / den
        u = ((p3 - p1).real * d1.imag - (p3 - p1).imag * d1.real) / den
    return (s > 0) & (s < 1) & (u > 0) & (u < 1)


count_x = 0
for i in range(M):
    j = np.arange(i + 2, M)
    if i == 0:
        j = j[j != M - 1]
    count_x += int(crosses(a[i], b[i], a[j], b[j]).sum())
print("  self-crossings at R = 1.2:", count_x)
print("  opening pair: count at 0.3 =", round(wind(A, 0.3), 3), "; at 1.6 =", round(wind(A, 1.6), 3))

# ---------------------------------------------------------------- animation 3: arms
section("Anim 3: arm lengths |a_k| R^k (constant, 3z^2, z^5)")
for R in [0.3, 1.0, 1.6, 3.0]:
    print(f"  R = {R}: {1:.4g}, {3*R**2:.4g}, {R**5:.4g}")
print("  z^5 arm grows", round(3**5 / 0.3**5), "fold from R = 0.3 to R = 3")

# ---------------------------------------------------------------- animation 4: leash and wedge
section("Anim 4: the wedge (half-angle arcsin(leash/walker)) vs the pen's real deviation")


def wedge(R, walker="top"):
    t = np.linspace(0, TAU, 200_001)
    z = R * np.exp(1j * t)
    if walker == "top":
        W = z**5
        L = 3 * R**2 + 1
    else:
        W = np.ones_like(z)
        L = 3 * R**2 + R**5
    half = np.degrees(np.arcsin(min(L / np.abs(W[0]), 1.0)))
    dev = np.degrees(np.max(np.abs(np.angle(A(z) / W))))
    return half, dev, L, abs(W[0])


for R in [3.0, 2.0, 1.6]:
    h, d, L, Wl = wedge(R)
    print(f"  R = {R}: walker {Wl:.4g}, leash <= {L:.4g}, wedge half-angle {h:.2f} deg, pen strays {d:.2f} deg")
h, d, L, Wl = wedge(0.3, "const")
print(f"  R = 0.3: walker 1 (still), leash <= {L:.4f}, wedge half-angle {h:.2f} deg, pen strays {d:.2f} deg")
f_top = lambda R: R**5 - 3 * R**2 - 1
f_low = lambda R: 1 - 3 * R**2 - R**5


def bisect(f, lo, hi):
    for _ in range(200):
        mid = (lo + hi) / 2
        if np.sign(f(mid)) == np.sign(f(lo)):
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


print("  wedge flat (top arm stops winning) at R =", round(bisect(f_top, 1.0, 2.0), 4))
print("  wedge flat (constant stops winning) at R =", round(bisect(f_low, 0.1, 1.0), 4))
z = -1.5094
print(f"  at z = -1.5094 the arms are z^5 = {z**5:.3f}, 3z^2 = {3*z**2:.3f}, 1  (sum {A(z):.4f})")
print("  243 > 27 + 1:", 243 > 28, "; at R = 0.3: 1 >", round(3 * 0.09 + 0.3**5, 4))
print("  Venus wedge: arcsin(0.7233) =", round(np.degrees(np.arcsin(0.7233)), 2), "deg")
print("  needle total angle at R = 3:", round(wind(A, 3.0) * 360), "deg")

# ---------------------------------------------------------------- animation 5: only at the pin
section("Anim 5: a nudge shorter than the distance to the pin can't change the count")
t = np.linspace(0, TAU, 100_001)
for R, dR in [(0.50, 0.02), (0.55, 0.01), (0.57, 0.004), (1.0, 0.1)]:
    z0 = R * np.exp(1j * t)
    z1 = (R + dR) * np.exp(1j * t)
    near = np.min(np.abs(A(z0)))
    move = np.max(np.abs(A(z1) - A(z0)))
    pointwise = bool(np.all(np.abs(A(z1) - A(z0)) < np.abs(A(z0))))
    print(f"  R = {R} -> {R+dR}: closest approach {near:.4f}, largest pen move {move:.4f}, "
          f"move < distance at every instant: {pointwise}; counts {wind(A,R):.0f} -> {wind(A,R+dR):.0f}")
for R in [0.574, 0.5751, 0.5755]:
    print(f"  closest approach at R = {R}: {np.min(np.abs(A(R*np.exp(1j*t)))):.5f}")

# ---------------------------------------------------------------- animation 6: bets on the dial
section("Anim 6: the tiny circle predicts the touches")
print("  1 + 3R^2 e^{2it}: z^2 arm as long as the constant at R =", round(np.sqrt(1 / 3), 4),
      "; points back when 2t = 180, 540 -> t = 90, 270")
print("  3R^2 + R^5 (z^5 arm opposite z^2 arm when 3t = 180, 540, 900 -> 60, 180, 300) equal at R =",
      round(3 ** (1 / 3), 4))
print("  |A(0.1i)| =", round(abs(A(0.1j)), 3), " |A(0.1)| =", round(abs(A(0.1)), 3))

# ---------------------------------------------------------------- animation 7: tower
section("Anim 7: the tower, scaled by 1/(1 + R^5)")
zs = np.linspace(-3, 3, 7) + 1j * np.linspace(-2, 2, 7)[:, None]
print("  mirror: max |A(conj z) - conj A(z)| =", np.max(np.abs(A(np.conj(zs)) - np.conj(A(zs)))))
t = np.linspace(0, TAU, 20_001)
for R in [0.3, 0.6, 1.0, 1.5, 2.0]:
    w = A(R * np.exp(1j * t))
    s = 1 / (1 + R**5)
    print(f"  R = {R}: drawing reaches {np.max(np.abs(w)):.3f} from the pin, scaled {np.max(np.abs(w))*s:.3f};"
          f" count raw {wind_curve(w):.0f}, scaled {wind_curve(w*s):.0f}")
print("  real root is the bead on the 180 deg strand:", np.round(roots[-1], 4))

# ---------------------------------------------------------------- animation 8: up close
section("Anim 8: multiplying by a + bi is [[a, -b], [b, a]]; near a zero the machine is p'(z0)")
z0 = roots[0] if roots[0].imag > 0 else roots[1]
c = dA(z0)
Mtx = np.array([[c.real, -c.imag], [c.imag, c.real]])
print(f"  z0 = {z0:.4f}, p'(z0) = {c:.4f}, |p'| = {abs(c):.3f}, turns by {np.degrees(np.angle(c)):.2f} deg")
print("  matrix", Mtx.round(3).tolist(), " det =", round(float(np.linalg.det(Mtx)), 2),
      "= a^2 + b^2 =", round(abs(c) ** 2, 2))
h = 0.3 - 0.7j
print("  (a+bi)(x+iy) == M @ (x, y):", np.allclose([(c * h).real, (c * h).imag], Mtx @ [h.real, h.imag]))
print("  mirror [[1,0],[0,-1]] det =", np.linalg.det(np.array([[1, 0], [0, -1]])))
for eps in [0.1, 0.01, 0.001]:
    hh = eps * np.exp(1j * 0.7)
    print(f"  |h| = {eps}: |A(z0+h) - p'(z0)h| = {abs(A(z0+hh) - c*hh):.2e} vs |p'(z0)h| = {abs(c*hh):.2e}")
zz = 0.6 + 0.2j
hh = 0.01
print("  (z0+h)^2 - (z0^2 + 2 z0 h) =", (zz + hh) ** 2 - (zz**2 + 2 * zz * hh), "(= h^2)")
print(f"  at the real root: p' = {dA(roots[-1]).real:.3f} (pure stretch)")

# ---------------------------------------------------------------- animation 9: crescent, multiplicity, q
section("Anim 9: the crescent at the first chime")
print("  counts either side:", round(wind(A, 0.574), 3), "->", round(wind(A, 0.5765), 3))
for eps in [0.01, 0.001]:
    th = np.linspace(0, TAU, 20_001)
    loop = z0 + eps * np.exp(1j * th)
    hh = loop - z0
    leash_ok = bool(np.all(np.abs(A(loop) - c * hh) < np.abs(c * hh)))
    print(f"  tiny loop round z0, eps {eps}: count {wind_curve(A(loop)):.3f}; leash shorter than walker: {leash_ok}")


def lollipop_path(r_in, zeros, eps, n=40_000):
    """Inner circle radius r_in, with a corridor out to and a tiny anticlockwise loop round each zero."""
    pts = []
    th = np.linspace(0, TAU, n, endpoint=False)
    angs = sorted((np.angle(zr) % TAU, zr) for zr in zeros)
    k = 0
    for a_ in th:
        while k < len(angs) and a_ >= angs[k][0]:
            zr = angs[k][1]
            base = r_in * np.exp(1j * angs[k][0])
            near = zr - eps * zr / abs(zr)
            pts += list(np.linspace(base, near, 400))  # corridor out
            pts += list(zr + (near - zr) * np.exp(1j * np.linspace(0, TAU, 2000)))  # loop
            pts += list(np.linspace(near, base, 400))  # corridor back
            k += 1
        pts.append(r_in * np.exp(1j * a_))
    pts.append(pts[0])
    return np.array(pts)


pair = [zr for zr in roots if abs(abs(zr) - 0.5751) < 1e-3]
lp = lollipop_path(0.574, pair, 0.0006)
print("  inner circle + two lollipops: count", round(wind_curve(A(lp)), 3), "(same as the outer circle, 2)")
print("  touch angles", [round(np.degrees(np.angle(zr)) % 360, 1) for zr in pair])

section("Anim 9: a double zero, (z - 1)^2")
D = lambda z: (z - 1) ** 2
print("  counts at R = 0.9, 1.1:", round(wind(D, 0.9), 3), round(wind(D, 1.1), 3))
th = np.linspace(0, TAU, 20_001)
print("  tiny loop round 1: count", round(wind_curve(D(1 + 0.01 * np.exp(1j * th))), 3), "; p'(1) = 0 (det 0)")

section("Anim 9: q = A + 0.4iz, the mirror broken")
rq = np.roots([1, 0, 0, 3, 0.4j, 1])
rq = rq[np.argsort(np.abs(rq))]
print("  q zero radii", np.round(np.abs(rq), 3))
print("  q counts at 0.4, 0.6, 1.0, 1.42, 1.48, 2.0:",
      [round(wind(q, R)) for R in [0.4, 0.6, 1.0, 1.42, 1.48, 2.0]])
dq = lambda z: 5 * z**4 + 6 * z + 0.4j
print("  det = |q'|^2 at each zero:", np.round(np.abs(dq(rq)) ** 2, 2))

section("Anim 9: no zero outside the top arm's reach")
for R in [1.52, 2.0, 3.0]:
    tt = np.linspace(0, TAU, 50_001)
    print(f"  R = {R}: R^5 - (3R^2 + 1) = {R**5 - 3*R**2 - 1:.3f} > 0, min |A| on circle {np.min(np.abs(A(R*np.exp(1j*tt)))):.3f}")
# every zero of A lies inside 1.5094
print("  all zeros inside 1.5095:", bool(np.all(np.abs(roots) < 1.5095)))

# ---------------------------------------------------------------- animation 10: impostors
section("Anim 10: the gallery")
print("  q at R = 1.42: count", round(wind(q, 1.42), 3))
shop = lambda s: 30 * np.exp(-1j * s) + 12 * np.exp(7j * s)
s = np.linspace(0, TAU, 200_001)
w = shop(s)
print("  shop drawing 30e^{-is} + 12e^{7is}: count", round(wind_curve(w), 3))
vel = -30j * np.exp(-1j * s) + 84j * np.exp(7j * s)
print("  its tangent turns", round(wind_curve(vel), 3), "(curls = tangent turns - needle turns)")
# the same curve from the toy's own gears: ring 96, wheel 84, pen d = 30, seven laps
Rr, r, d = 96, 84, 30
t7 = np.linspace(0, 7 * TAU, 700_001)
toy = (Rr - r) * np.exp(1j * t7) + d * np.exp(-1j * (Rr - r) * t7 / r)
print("  96/84 toy, d = 30, 7 laps: count", round(wind_curve(toy), 3),
      "; same curve:", np.allclose(toy[::100], shop(t7[::100] / 7)))
F = lambda z: z**2 + 2 * np.conj(z) ** 3
print("  z^2 + 2 conj(z)^3: count at 0.3 =", round(wind(F, 0.3), 3), "; at 0.7 =", round(wind(F, 0.7), 3))
# zeros: z^2 = -2 conj(z)^3 -> |z| = 1/2, angle: 2a = pi - 3a  (mod 2pi) -> 5a = pi mod 2pi
angs = (np.pi + TAU * np.arange(5)) / 5
zF = 0.5 * np.exp(1j * angs)
print("  its zeros on |z| = 0.5 at", np.round(np.degrees(angs), 1), "deg; |F| there:", np.max(np.abs(F(zF))))


def jac_det(f, z, h=1e-6):
    fx = (f(z + h) - f(z - h)) / (2 * h)
    fy = (f(z + 1j * h) - f(z - 1j * h)) / (2 * h)
    return fx.real * fy.imag - fx.imag * fy.real


print("  local det at those zeros:", np.round(jac_det(F, zF), 4),
      " formula |2z|^2 - |6 conj(z)^2|^2 =", 1 - 2.25)
print("  tiny loop round one of them: count", round(wind_curve(F(zF[0] + 0.005 * np.exp(1j * th))), 3))
print("  count change across 0.5: -5 =", round(wind(F, 0.55) - wind(F, 0.45)))
print("  conj as a matrix", [[1, 0], [0, -1]], "det -1; e^{-it} turns backwards: conj(e^{it}) = e^{-it}")
print("\nall checks printed.")
