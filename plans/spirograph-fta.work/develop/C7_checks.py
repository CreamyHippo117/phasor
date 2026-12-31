"""Checks for develop/C7.md (the gear train is your ODE's matrix).

Run: uv run python plans/spirograph-fta.work/develop/C7_checks.py
Every number quoted in C7.md is printed here, numbered by section.
"""

import time

import numpy as np

np.set_printoptions(precision=4, suppress=True)


def wind_f(f, R, N=400_000, center=0j):
    """Loops of f(R e^{it}) round `center`: total turn of the needle / 2 pi."""
    t = np.linspace(0, 2 * np.pi, N, endpoint=False)
    p = f(R * np.exp(1j * t)) - center
    return int(round(np.angle(np.roll(p, -1) / p).sum() / (2 * np.pi)))


def wind_poly(c_high_first, R, **kw):
    return wind_f(lambda z: np.polyval(c_high_first, z), R, **kw)


A = [1, 0, 0, 3, 0, 1]  # z^5 + 3z^2 + 1, highest power first
pA = lambda z: z**5 + 3 * z**2 + 1
dA = lambda z: 5 * z**4 + 6 * z

print("[1] opening: y'' + y = 0 -> r^2 + 1 = 0")
print("  roots", np.roots([1, 0, 1]))

print("[2] the toy: z^2 + 1 is a circle of radius R^2 round 1, drawn twice")
t = np.linspace(0, 2 * np.pi, 3601)
pen = (np.exp(1j * t)) ** 2 + 1
k = np.argsort(abs(pen))[:2]
print("  R = 1: pen hits pin at crank angles (deg)", np.round(np.degrees(t[k]) % 360, 2))
print("  counts at R = 0.5, 1.5:", wind_poly([1, 0, 1], 0.5), wind_poly([1, 0, 1], 1.5))
print("  A's zeros", np.round(np.roots(A), 4))
print("  zero radii", np.round(np.sort(abs(np.roots(A))), 4))

print("[3] arms, leash and wedge")
for R in (0.3, 3.0):
    arms = np.array([1, 3 * R**2, R**5])
    print(f"  R={R}: arm lengths {np.round(arms, 5)}")
# leash thresholds
from numpy.polynomial import polynomial as P

lo = [r.real for r in np.roots([1, 0, 0, 3, 0, -1]) if abs(r.imag) < 1e-12 and r.real > 0][0]
hi = [r.real for r in np.roots([1, 0, 0, -3, 0, -1]) if abs(r.imag) < 1e-12 and r.real > 0][0]
print(f"  constant arm beats the rest for R < {lo:.4f}; z^5 arm beats the rest for R > {hi:.4f}")
for R, walker, leash, wdir in ((3.0, None, None, None), (0.3, None, None, None)):
    tt = np.linspace(0, 2 * np.pi, 200_000, endpoint=False)
    z = R * np.exp(1j * tt)
    if R > 1:
        W = z**5
        L = 3 * R**2 + 1
    else:
        W = np.ones_like(z)
        L = 3 * R**2 + R**5
    dev = np.degrees(np.max(abs(np.angle(pA(z) / W))))
    half = np.degrees(np.arcsin(L / abs(W[0])))
    near = np.min(abs(pA(z)))
    print(f"  R={R}: walker {abs(W[0]):.4g}, leash {L:.4g}, wedge half-angle {half:.2f} deg,"
          f" pen's largest deviation {dev:.2f} deg, nearest approach to pin {near:.4g},"
          f" count {wind_f(pA, R)}")
print(f"  Venus: arcsin(0.7233) = {np.degrees(np.arcsin(0.7233)):.2f} deg")
r_real = hi
print("  closed flat triangle at z = -1.5094: arms", np.round([1, 3 * r_real**2, -r_real**5], 3),
      "sum", f"{1 + 3 * r_real**2 - r_real**5:.1e}")

print("[4] knob sweep")
for R in (0.3, 0.8, 1.2, 1.45, 3.0):
    print(f"  count at R={R}: {wind_f(pA, R)}")
Rs = np.linspace(0.05, 3, 300)
cs = [wind_f(pA, R, N=60_000) for R in Rs]
print("  nondecreasing over 300 radii:", bool(np.all(np.diff(cs) >= 0)), " values", sorted(set(cs)))
# continuity step: if every pen point moves less than the nearest distance, count is unchanged
for R0, R1 in ((1.0, 1.05), (0.5, 0.52)):
    tt = np.linspace(0, 2 * np.pi, 200_000, endpoint=False)
    p0 = pA(R0 * np.exp(1j * tt))
    p1 = pA(R1 * np.exp(1j * tt))
    print(f"  step R {R0}->{R1}: largest pen move {np.max(abs(p1 - p0)):.4f} <"
          f" nearest distance {np.min(abs(p0)):.4f}; counts {wind_f(pA, R0)} -> {wind_f(pA, R1)}")
z0s = np.roots(A)
z_first = z0s[np.argmin(abs(abs(z0s) - 0.575) + 10 * (z0s.imag < 0))]
print("  first zero", np.round(z_first, 4), "angle", np.round(np.degrees(np.angle(z_first)), 1),
      "and its mirror", np.round(np.degrees(np.angle(np.conj(z_first))) % 360, 1))
print("  the 4 lives only on", np.round(sorted(set(np.round(abs(z0s), 4)))[1:], 4))

print("[5] the passage: local matrix, det, crescent, impostor")
c = dA(z_first)
J = np.array([[c.real, -c.imag], [c.imag, c.real]])
print("  p'(z0) =", np.round(c, 4), " matrix", np.round(J, 3).tolist(), " det", round(np.linalg.det(J), 2))


def jac(f, z, h=1e-6):
    fx = (f(z + h) - f(z - h)) / (2 * h)
    fy = (f(z + 1j * h) - f(z - 1j * h)) / (2 * h)
    return np.array([[fx.real, fy.real], [fx.imag, fy.imag]])


print("  numerical Jacobian of the machine at z0", np.round(jac(pA, z_first), 3).tolist())
h = 1e-3 * np.exp(1j * 0.7)
print("  p(z0 + h) vs p'(z0) h (|h| = 1e-3):", np.round(pA(z_first + h), 7), np.round(c * h, 7))
for eps in (1e-2, 1e-3):
    print(f"  tiny circle radius {eps} round z0: loops {wind_f(lambda w: pA(z_first + w), eps)}")
print("  count just before / after 0.5751:", wind_f(pA, 0.574), wind_f(pA, 0.5765))
print("  (z-1)^2 tiny circle round 1: loops", wind_f(lambda w: w**2, 1e-3))
print("  real root: p'(-1.5094) =", round(dA(-r_real), 3))
g = lambda z: z**2 + 2 * np.conj(z) ** 3
zz = 0.5 * np.exp(1j * np.pi * (2 * np.arange(5) + 1) / 5)
print("  impostor z^2 + 2 conj(z)^3: |g| at its 5 zeros on |z|=0.5 <=", f"{abs(g(zz)).max():.1e}",
      " det there", np.round([np.linalg.det(jac(g, z)) for z in zz], 4))
print("  impostor counts at R = 0.3, 0.7:", wind_f(g, 0.3), wind_f(g, 0.7))
print("  conj as matrix [[1,0],[0,-1]] det", np.linalg.det(np.array([[1, 0], [0, -1]])))
print("  impostor at R=0.5 hits the pin:", f"{np.min(abs(g(0.5 * np.exp(1j * np.linspace(0, 2*np.pi, 100001))))):.1e}")

print("[6] spring r^2 + 2 zeta r + 1 on the knob")
for zeta in (0, 0.25, 0.5, 0.99, 1.0, 1.25):
    rts = np.roots([1, 2 * zeta, 1])
    counts = [wind_poly([1, 2 * zeta, 1], R) for R in (0.4, 0.9, 1.1, 2.5)]
    print(f"  zeta={zeta}: roots {np.round(rts, 4)} radii {np.round(abs(rts), 4)} counts R=.4,.9,1.1,2.5 {counts}")
print("  ringing frequency at zeta=0.5:", round(np.sqrt(1 - 0.25), 4))
q = np.polymul([1, 0.2, 1], [1, 0.4, 4])
print("  two springs (r^2+.2r+1)(r^2+.4r+4): radii", np.round(np.sort(abs(np.roots(q))), 4),
      "counts R=.5,1.5,3:", [wind_poly(q, R) for R in (0.5, 1.5, 3)])
print("  cos identity at theta=0.7:", np.cos(0.7), ((np.exp(0.7j) + np.exp(-0.7j)) / 2).real)

print("[7] the ODE's matrix")
S2 = np.array([[0, 1], [-1, 0]])
print("  2x2 S =", S2.tolist(), " eig", np.linalg.eigvals(S2), " S@(1,0) =", S2 @ [1, 0],
      " char poly", np.poly(S2))
S = np.diag(np.ones(4), 1)
S[4] = [-1, 0, -3, 0, 0]
print("  5x5 S =\n", S)
ev = np.linalg.eigvals(S)
print("  eigenvalues", np.round(np.sort_complex(ev), 4))
print("  same as A's roots:", np.allclose(np.sort_complex(ev), np.sort_complex(np.roots(A))))
res = []
for r in ev:
    v = r ** np.arange(5)
    res.append(np.linalg.norm(S @ v - r * v))
print("  max |S v - r v| over the five roots:", f"{max(res):.1e}")
r = 0.3 + 0.8j
v = r ** np.arange(5)
print("  at a non-root r = 0.3+0.8i: rows 1-4 of Sv - rv", np.round((S @ v - r * v)[:4], 12),
      " row 5", np.round((S @ v - r * v)[4], 4), " = -p(r)", np.round(-pA(r), 4))
print("  A as an ODE: largest real part", round(ev.real.max(), 3))
for r in ev:
    tri = np.array([1, 3 * r**2, r**5])
    print(f"    r={np.round(r, 3)}: arms 1, 3r^2, r^5 = {np.round(tri, 3)}  sum {abs(tri.sum()):.1e}")

print("[8] every square matrix: det(M - lam I) is a degree-n polynomial")
print("  det(S2 - lam I) coefficients:", np.poly(S2), "(lam^2 + 1)")
print("  det(lam I - S) coefficients:", np.round(np.poly(S), 10), "(= A)")
lam = 0.4 - 1.1j
print("  det(S - lam I) =", np.round(np.linalg.det(S - lam * np.eye(5)), 6),
      " -p(lam) =", np.round(-pA(lam), 6))
M = np.array([[1, 0, 0, 1], [-1, 2, -1, 0], [-2, 0, 1, 0], [0, -2, 0, 0]])
cp = np.poly(M)
evM = np.linalg.eigvals(M)
print("  homework M =", M.tolist())
print("  char poly", np.round(cp, 10), " eigenvalues", np.round(evM, 4), " moduli", np.round(abs(evM), 4))
print("  real eigenvalues:", [e for e in evM if abs(e.imag) < 1e-9])
print("  toy counts for det(lam I - M) at R = 0.5, 1.5, 3:", [wind_poly(cp, R) for R in (0.5, 1.5, 3)])
print("  np.roots(char poly) == eigvals(M):", np.allclose(np.sort_complex(np.roots(cp)), np.sort_complex(evM)))

print("[9] inside np.roots")
p = np.array(A, float)
Cnp = np.diag(np.ones(4), -1)
Cnp[0, :] = -p[1:] / p[0]
F = np.fliplr(np.eye(5))
print("  numpy's companion matrix:\n", Cnp)
print("  equals S with rows and columns read backwards (F S F):", np.allclose(Cnp, F @ S @ F))
print("  equals S transposed?", np.allclose(Cnp, S.T))
ts = []
for _ in range(2000):
    t0 = time.perf_counter()
    np.roots(A)
    ts.append(time.perf_counter() - t0)
print(f"  np.roots(A) median time {np.median(ts) * 1e3:.3f} ms (this machine)")
print("  np.roots(A) =", np.round(np.roots(A), 4))
