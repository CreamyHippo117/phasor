"""Checks for develop/C1.md (the rootless-polynomial quest). Run: python3 C1_checks.py

Every number quoted in C1.md is printed here. NumPy only.
"""

import numpy as np

np.set_printoptions(precision=4, suppress=True)
TWO_PI = 2 * np.pi
A = [1, 0, 0, 3, 0, 1]  # z^5 + 3z^2 + 1, highest power first


def circle(R, N=200000, t0=0.0):
    t = np.linspace(0, TWO_PI, N, endpoint=False) + t0
    return t, R * np.exp(1j * t)


def wind(f, R, N=200000):
    """Net anticlockwise turns of the needle (pin -> pen) over one lap of |z| = R."""
    _, z = circle(R, N)
    w = f(z)
    d = np.angle(np.roll(w, -1) / w)
    return int(round(d.sum() / TWO_PI))


def poly(c):
    return lambda z: np.polyval(c, z)


def radii(c):
    return np.sort(np.abs(np.roots(c)))


def hdr(s):
    print("\n== " + s)


# ---------------------------------------------------------------- anim 1-3: x^2 + 1
hdr("1. x^2 + 1: circle of radius R^2 round 1, traced twice; caught at R = 1 at t = 90, 270 deg")
X = [1, 0, 1]
for R in [0.5, 0.9, 0.99, 1.01, 1.5]:
    print(f"  R={R}: count {wind(poly(X), R)}")
t, z = circle(1.0, 3600)
w = np.polyval(X, z)
print("  R=1: pen hits pin at t (deg) =", np.round(np.degrees(t[np.abs(w) < 1e-9]), 3))
for R in [0.5, 2.0]:
    _, z = circle(R, 4000)
    w = np.polyval(X, z)
    print(f"  R={R}: |pen - 1| = {np.abs(w - 1).min():.4f}..{np.abs(w - 1).max():.4f} (= R^2 = {R*R})")
print("  real probes p(+-R) = R^2 + 1 > 0 for all R; the line never hears the roots")

# ---------------------------------------------------------------- anim 3: continuity by the leash
hdr("3. Continuity: nudge the knob; each point moves less than its distance to the pin")
for R, dR in [(1.0, 0.01), (1.0, 0.05), (0.575, 0.001)]:
    _, z0 = circle(R, 20000)
    _, z1 = circle(R + dR, 20000)
    w0, w1 = np.polyval(A, z0), np.polyval(A, z1)
    move = np.abs(w1 - w0)
    gap = np.abs(w0)
    ang = np.degrees(np.abs(np.angle(w1 / w0))).max()
    ok = bool((move < gap).all())
    print(f"  A, R={R} -> {R+dR}: min dist to pin {gap.min():.4f}, max move {move.max():.4f}, "
          f"every point moves less than its distance: {ok}; max needle change {ang:.2f} deg")
print("  (if |new - old| < |old| the angle between them is < 90 deg: arcsin(|move|/|old|))")


hdr("3b. Continuity on x^2 + 1 (the numbers animation 3 uses)")
X = [1, 0, 1]
for R, dR in [(0.5, 0.01), (0.999, 0.01)]:
    _, z0 = circle(R, 20000)
    _, z1 = circle(R + dR, 20000)
    w0, w1 = np.polyval(X, z0), np.polyval(X, z1)
    move, gap = np.abs(w1 - w0), np.abs(w0)
    print(f"  x^2+1, R={R} -> {R+dR}: min dist to pin {gap.min():.4f}, max move {move.max():.4f}, "
          f"every point moves less than its distance: {bool((move < gap).all())}")

# ---------------------------------------------------------------- anim 4: A, the showcase
hdr("4. A = z^5 + 3z^2 + 1: zeros, radii, crank angles, counts")
r = np.roots(A)
for z0 in sorted(r, key=abs):
    print(f"  zero {z0.real:+.4f} {z0.imag:+.4f}i  |z| = {abs(z0):.4f}  angle {np.degrees(np.angle(z0)) % 360:.1f} deg")
print("  counts at R = 0.3, 0.8, 1.2, 1.45, 3:", [wind(poly(A), R) for R in [0.3, 0.8, 1.2, 1.45, 3]])
Rs = np.linspace(0.05, 3, 400)
Ws = [wind(poly(A), R, 40000) for R in Rs]
print("  count never decreases over 400 radii in 0.05..3:", bool(np.all(np.diff(Ws) >= 0)))
print("  arm lengths (1, 3R^2, R^5) at R=0.3:", [1, 3 * 0.09, 0.3**5], " at R=3:", [1, 27, 243])


def bisect(f, lo, hi, it=80):
    for _ in range(it):
        mid = (lo + hi) / 2
        if f(lo) * f(mid) <= 0:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


low = bisect(lambda R: 1 - 3 * R**2 - R**5, 0.1, 1)
high = bisect(lambda R: R**5 - 3 * R**2 - 1, 1, 3)
print(f"  constant arm beats the rest for R < {low:.4f}; top arm beats the rest for R > {high:.4f}")
print(f"  check 243 > 27 + 1: {243 > 28};  1 > 0.27 + 0.00243: {1 > 0.27 + 0.3**5}")

hdr("4b. The wedge (leash) on A")
for R in [3.0, 2.0, 0.3]:
    _, z = circle(R, 200000)
    pen = np.polyval(A, z)
    if R > 1:
        walker, leash = z**5, 3 * R**2 + 1
    else:
        walker, leash = np.ones_like(z), 3 * R**2 + R**5
    half = np.degrees(np.arcsin(leash / np.abs(walker[0])))
    dev = np.degrees(np.abs(np.angle(pen / walker))).max()
    print(f"  R={R}: walker {abs(walker[0]):.3f}, leash {leash:.4f}, wedge half-angle {half:.2f} deg, "
          f"pen's largest deviation {dev:.2f} deg")
print(f"  Venus (optional aside): arcsin(0.7233) = {np.degrees(np.arcsin(0.7233)):.2f} deg")

# ---------------------------------------------------------------- anim 5: honest cheats
hdr("5a. Huge constant arm: z^5 + 3z^2 + 100")
c = [1, 0, 0, 3, 0, 100]
print("  zero radii:", radii(c))
print("  counts at R = 1, 2.4, 2.6, 3:", [wind(poly(c), R) for R in [1, 2.4, 2.6, 3]])
lo100 = bisect(lambda R: 100 - 3 * R**2 - R**5, 0.1, 5)
hi100 = bisect(lambda R: R**5 - 3 * R**2 - 100, 1, 5)
print(f"  constant wins for R < {lo100:.3f}; top arm wins for R > {hi100:.3f}")

hdr("5b. Tiny top arm: eps z^5 + 3z^2 + 1 (zeros flee to (3/eps)^(1/3), never vanish)")
for eps in [1e-3, 1e-6]:
    c = [eps, 0, 0, 3, 0, 1]
    rr = radii(c)
    hi = bisect(lambda R: eps * R**5 - 3 * R**2 - 1, 1, 1e4)
    print(f"  eps={eps:g}: zero radii {rr}, (3/eps)^(1/3) = {(3/eps)**(1/3):.2f}; top arm wins past R = {hi:.2f}; "
          f"counts at R = 1, 10, {round(1.3*rr[-1])}: {[wind(poly(c), R) for R in [1, 10, round(1.3*rr[-1])]]}")

hdr("5c. Cut the constant wire: z^5 + 3z^2 (caught at the start line)")
c = [1, 0, 0, 3, 0, 0]
print("  zeros:", np.round(np.roots(c), 4), " radii:", radii(c), " 3^(1/3) =", round(3 ** (1 / 3), 4))
print("  pen at R = 0: p(0) =", np.polyval(c, 0), "; count at R = 1:", wind(poly(c), 1.0))

hdr("5d. Cut the middle wire: z^5 + 1 (a tie; caught five times on one circle)")
c = [1, 0, 0, 0, 0, 1]
print("  zero radii:", radii(c), " angles:", np.sort(np.round(np.degrees(np.angle(np.roots(c))) % 360, 2)))
print("  counts at R = 0.99, 1.01:", wind(poly(c), 0.99), wind(poly(c), 1.01))

# ---------------------------------------------------------------- anim 6: exactly n
hdr("6. Exactly n: near a zero the machine multiplies the small step by p'(z0)")
dA = np.polyder(A)
for z0 in sorted(r, key=abs):
    d = np.polyval(dA, z0)
    print(f"  z0={z0:.4f}: p'={d:.4f}, matrix [[{d.real:.3f}, {-d.imag:.3f}], [{d.imag:.3f}, {d.real:.3f}]], "
          f"det={abs(d)**2:.2f}")
z0 = r[np.argmin(np.abs(r - (-0.018 + 0.5748j)))]
for h in [1e-2, 1e-3]:
    hh = h * np.exp(1j * 0.7)
    print(f"  |p(z0+h) - p'(z0) h| / |h| at |h|={h:g}: {abs(np.polyval(A, z0 + hh) - np.polyval(dA, z0) * hh) / h:.4f}")
print("  binomial: (z0+h)^k = z0^k + k z0^(k-1) h + (terms with h^2 ...)")

print("  step of the count at each zero radius of A (just below -> just above):")
for rad in np.unique(np.round(radii(A), 6)):
    print(f"    R={rad:.4f}: {wind(poly(A), rad - 1e-4)} -> {wind(poly(A), rad + 1e-4)}")

print("  left/right: as R grows, a zero on the circle passes from the walker's right to its left;")
print("  check the sign of the step equals the sign of the local determinant, forward vs mirror:")
f_m = lambda z: z**2 + 2 * np.conj(z) ** 3
print("    z^2 + 2 conj(z)^3: counts at R = 0.3, 0.49, 0.51, 0.7:", [wind(f_m, R) for R in [0.3, 0.49, 0.51, 0.7]])
# its zeros on |z| = 0.5: z^2 = -2 conj(z)^3 -> with |z| = 1/2, angle: 2a = pi - 3a mod 2pi -> a = (pi + 2pi k)/5
zs = 0.5 * np.exp(1j * (np.pi + TWO_PI * np.arange(5)) / 5)
print("    |f| at its five zeros on |z| = 0.5:", np.round(np.abs(f_m(zs)), 12))
# local real Jacobian of z^2 + 2 zbar^3: f ~ (2z) h + (6 zbar^2) hbar ; det = |2z|^2 - |6 zbar^2|^2
print("    local det there = |2z|^2 - |6 zbar^2|^2 =", np.round(np.abs(2 * zs) ** 2 - np.abs(6 * np.conj(zs) ** 2) ** 2, 4))

hdr("6b. The technicality: z^5 + 3z^2 + c with a double zero ('only four roots!')")
zc = -(6 / 5) ** (1 / 3)
cc = -(zc**5 + 3 * zc**2)
c = [1, 0, 0, 3, 0, cc]
print(f"  z_c = {zc:.4f}, c = {cc:.4f}; p(z_c) = {np.polyval(c, zc):.2e}, p'(z_c) = {np.polyval(np.polyder(c), zc):.2e}")
print("  zeros:", np.round(np.roots(c), 4))
print("  radii:", np.round(radii(c), 4))
print("  counts at R = 1.0, 1.05, 1.08, 3:", [wind(poly(c), R) for R in [1.0, 1.05, 1.08, 3]])
print("  near the double zero p(z_c + h) ~ (p''(z_c)/2) h^2:", np.polyval(np.polyder(c, 2), zc) / 2)
print("  (z - 1)^2 for comparison, counts at R = 0.9 and 1.1 about 0:", wind(poly([1, -2, 1]), 0.9), wind(poly([1, -2, 1]), 1.1))
q, rem = np.polydiv(A, [1, -r[np.argmax(r.real)]])
print("  divide out a root of A: remainder", np.round(np.abs(rem), 12), "-> quotient of degree", len(q) - 1)

# ---------------------------------------------------------------- anim 7: painted plane
hdr("7. Painted plane: colour = direction of the pen from the pin; hue order round each zero")


def hue_turns_round(f, z0, eps=1e-4, N=4000):
    t = np.linspace(0, TWO_PI, N, endpoint=False)
    w = f(z0 + eps * np.exp(1j * t))
    return int(round(np.angle(np.roll(w, -1) / w).sum() / TWO_PI))


print("  A: hue turns round each zero (anticlockwise):", [hue_turns_round(poly(A), z0) for z0 in r])
print("  z^2 + 2 conj(z)^3: hue turns round its five zeros on |z| = 0.5:", [hue_turns_round(f_m, z0) for z0 in zs])
print("  double zero of 6b:", hue_turns_round(poly(c), zc))
print("  hue cycles round |z| = R equal the count, and the number of pinwheels inside (A):")
for R in [0.3, 0.8, 1.45, 3]:
    print(f"    R={R}: cycles {wind(poly(A), R)}, zeros inside {int((np.abs(r) < R).sum())}")

# ---------------------------------------------------------------- anim 8: constant and e^z
hdr("8. e^z: infinitely many arms, no last arm")
for R in [1, 3, 5, 8]:
    print(f"  e^z on |z|={R}: count {wind(np.exp, R)}")
for R in [3, 6.5]:
    k = np.arange(0, 30)
    from math import factorial
    lens = np.array([R**int(j) / factorial(int(j)) for j in k])
    top = np.sort(np.argsort(lens)[-2:])
    print(f"  R={R}: two longest arms are k = {top}, lengths {np.round(lens[top], 3)}")
from math import factorial
for N in [20, 30]:
    cN = [1 / factorial(k) for k in range(N, -1, -1)]
    rr = radii(cN)
    print(f"  first {N+1} terms (degree {N}): zero radii {rr.min():.2f}..{rr.max():.2f}; count at R=3: {wind(poly(cN), 3)}")
print("  |e^(x+iy)| = e^x > 0 always; colour = direction = y: horizontal stripes")

# ---------------------------------------------------------------- anim 9: backward arm
hdr("9. The rig z + conj(z) + i: equal arms, opposite ways, squash every circle flat")
for R in [0.5, 1, 3, 100]:
    _, z = circle(R, 4000)
    w = z + np.conj(z) + 1j
    print(f"  R={R}: Im(pen) in [{w.imag.min():.6f}, {w.imag.max():.6f}], Re in [{w.real.min():.3f}, {w.real.max():.3f}]")
print("  cos t = (e^{it} + e^{-it})/2 -> R e^{it} + R e^{-it} = 2R cos t")
for cw in [0.9, 0.99, 1.1]:
    zero = -1j / (1 - cw)
    f = lambda z, cw=cw: z + cw * np.conj(z) + 1j
    Rz = abs(zero)
    print(f"  worn rig z + {cw} conj(z) + i: zero at {zero:.1f}, |f(zero)| = {abs(f(zero)):.1e}; "
          f"count at R = {Rz*0.9:.1f}: {wind(f, Rz*0.9)}, at R = {Rz*1.1:.1f}: {wind(f, Rz*1.1)}; "
          f"hue turns round the zero: {hue_turns_round(f, zero)}")
print("  mirror matrix [[1, 0], [0, -1]] has det", np.linalg.det([[1, 0], [0, -1]]))
print("  rotation-and-stretch [[a, -b], [b, a]] has det a^2 + b^2, e.g. a=0.434, b=3.517:", 0.434**2 + 3.517**2)

hdr("9b. The shop toy: (Rr - r) e^{it} + d e^{-i (Rr - r) t / r}")


def toy(Rring, rg, d, laps):
    t = np.linspace(0, TWO_PI * laps, 400000 * laps, endpoint=False)
    w = (Rring - rg) * np.exp(1j * t) + d * np.exp(-1j * (Rring - rg) * t / rg)
    return int(round(np.angle(np.roll(w, -1) / w).sum() / TWO_PI))


print("  96-ring, 84-gear over 7 laps: d=6 ->", toy(96, 84, 6, 7), "; d=13 ->", toy(96, 84, 13, 7))
# half-size gear, pen on the rim: Tusi couple -> a straight line through the centre
t = np.linspace(0, TWO_PI, 1000)
w = 48 * np.exp(1j * t) + 48 * np.exp(-1j * t)
print("  ring 96, gear 48, pen on the rim (d = 48): max |Im| =", np.abs(w.imag).max().round(9),
      "; it is 96 cos t, the rig with the constant arm removed")
