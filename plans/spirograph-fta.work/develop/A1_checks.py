"""Checks for develop/A1.md (the shop toy that can't, the toy it should have been, the toy that counts).

Run: uv run python plans/spirograph-fta.work/develop/A1_checks.py
Every number quoted in A1.md is asserted here; the script prints them as it goes.
"""

import numpy as np

T = np.linspace(0.0, 2 * np.pi, 200_001)


def winding(w, about=0.0):
    """Signed turns of the closed sampled curve w round the point `about`."""
    a = np.unwrap(np.angle(w - about))
    return (a[-1] - a[0]) / (2 * np.pi)


def wind_poly(coeffs, R, about=0.0, laps=1):
    t = np.linspace(0, 2 * np.pi * laps, 200_001 * laps)
    return winding(np.polyval(coeffs, R * np.exp(1j * t)), about)


def zeros_inside(coeffs, R):
    return int(np.sum(np.abs(np.roots(coeffs)) < R))


def bisect(f, lo, hi, n=200):
    flo = f(lo)
    for _ in range(n):
        mid = 0.5 * (lo + hi)
        if (f(mid) > 0) == (flo > 0):
            lo, flo = mid, f(mid)
        else:
            hi = mid
    return 0.5 * (lo + hi)


def ok(name, cond):
    assert cond, name
    print("ok  ", name)


# ---------------------------------------------------------------- A, the hero
A = [1, 0, 0, 3, 0, 1]  # z^5 + 3z^2 + 1
rA = np.roots(A)
radii = np.sort(np.abs(rA))
print("A zero radii", np.round(radii, 4))
ok("A radii 0.575 x2, 1.415 x2, 1.509",
   np.allclose(radii, [0.5751, 0.5751, 1.4154, 1.4154, 1.5094], atol=1e-4))
real_root = rA[np.argmin(np.abs(rA.imag))].real
ok("real root -1.5094", abs(real_root + 1.5094) < 1e-4)
for R, want in [(0.3, 0), (0.8, 2), (1.2, 2), (1.45, 4), (3.0, 5)]:
    w = round(wind_poly(A, R))
    ok(f"A loops {want} at R={R} (= zeros inside)", w == want == zeros_inside(A, R))

# arm lengths
ok("arms at R=3: 1, 27, 243", np.allclose([1, 3 * 9, 3**5], [1, 27, 243]))
ok("arms at R=0.3: 1, 0.27, 0.00243", np.allclose([3 * 0.09, 0.3**5], [0.27, 0.00243]))
ok("arms at R=1: 1, 3, 1", True)
ok("leash at R=3: 243 > 27 + 1", 243 > 27 + 1)

# wedge (dog on a leash seen from the pin)
w3 = np.degrees(np.arcsin(28 / 243))
z = 3 * np.exp(1j * T)
pen = np.polyval(A, z)
dev3 = np.degrees(np.max(np.abs(np.angle(pen / z**5))))
print(f"R=3 wedge half-angle {w3:.2f} deg, actual max deviation {dev3:.2f} deg")
ok("wedge 6.62, actual 6.52", abs(w3 - 6.62) < 0.01 and abs(dev3 - 6.52) < 0.01)
w03 = np.degrees(np.arcsin(0.27 + 0.3**5))
pen = np.polyval(A, 0.3 * np.exp(1j * T))
dev03 = np.degrees(np.max(np.abs(np.angle(pen))))
print(f"R=0.3 wedge {w03:.2f}, actual {dev03:.2f}")
ok("wedge 15.8 at R=0.3", abs(w03 - 15.8) < 0.05 and abs(dev03 - 15.8) < 0.05)

# thresholds where one arm beats the other two together
t_low = bisect(lambda R: 1 - 3 * R**2 - R**5, 0.1, 1.0)
t_mid_lo = bisect(lambda R: 3 * R**2 - 1 - R**5, 0.3, 1.0)
t_mid_hi = bisect(lambda R: 3 * R**2 - 1 - R**5, 1.0, 1.45)
t_high = bisect(lambda R: R**5 - 3 * R**2 - 1, 1.2, 3.0)
print("thresholds", round(t_low, 4), round(t_mid_lo, 4), round(t_mid_hi, 4), round(t_high, 4))
ok("thresholds 0.561 / 0.599-1.348 / 1.5094",
   abs(t_low - 0.5611) < 1e-3 and abs(t_mid_lo - 0.599) < 1e-3
   and abs(t_mid_hi - 1.348) < 1e-3 and abs(t_high - 1.5094) < 1e-4)
ok("at the real root the three arms close flat: -7.835 + 6.835 + 1 = 0",
   abs(real_root**5 + 3 * real_root**2 + 1) < 1e-9
   and abs(real_root**5 + 7.835) < 1e-3 and abs(3 * real_root**2 - 6.835) < 1e-3)
ok("count nondecreasing in R (300 radii 0.05-3)",
   np.all(np.diff([zeros_inside(A, R) for R in np.linspace(0.05, 3, 300)]) >= 0))
# drawing size range (the camera has to rescale)
print("A |p| range at R=0.3:", np.round([np.min(np.abs(np.polyval(A, 0.3 * np.exp(1j * T)))),
                                         np.max(np.abs(np.polyval(A, 0.3 * np.exp(1j * T))))], 3),
      " at R=3:", np.round([np.min(np.abs(np.polyval(A, 3 * np.exp(1j * T)))),
                             np.max(np.abs(np.polyval(A, 3 * np.exp(1j * T))))], 1))

# real coefficients mirror the drawing: p(conj z) = conj p(z)
zz = 1.2 * np.exp(1j * T)
ok("mirror: A(conj z) = conj A(z)", np.allclose(np.polyval(A, zz.conj()), np.polyval(A, zz).conj()))

# continuity sentence: a small knob step moves every point less than the old curve's distance to the pin
for R in [0.4, 1.0, 2.0]:
    old = np.polyval(A, R * np.exp(1j * T))
    new = np.polyval(A, (R + 0.01) * np.exp(1j * T))
    ok(f"knob step 0.01 at R={R}: max move {np.max(np.abs(new - old)):.3f} < min distance "
       f"{np.min(np.abs(old)):.3f}, counts equal",
       np.max(np.abs(new - old)) < np.min(np.abs(old)) and round(winding(old)) == round(winding(new)))

# np.roots: eigenvalues of the companion matrix (not the other way round)
C = np.zeros((5, 5))
C[0, :] = -np.array(A[1:], float)
C[1:, :-1] = np.eye(4)
ok("np.roots = companion eigenvalues", np.allclose(np.sort_complex(np.linalg.eigvals(C)), np.sort_complex(rA)))

# ---------------------------------------------------------------- the shop toy
def toy(Rr, r, d, laps):
    t = np.linspace(0, 2 * np.pi * laps, 400_001)
    return (Rr - r) * np.exp(1j * t) + d * np.exp(-1j * (Rr - r) * t / r)


for d, want in [(6, 7), (11, 7), (13, -1), (30, -1)]:
    w = round(winding(toy(96, 84, d, 7)))
    ok(f"96/84 toy, pen hole d={d}: {want} after 7 laps", w == want)
w = toy(96, 84, 30, 7)
ok("96/84 closes after 7 laps", abs(w[0] - w[-1]) < 1e-9)
ok("backward arm speed -12/84 = -1/7 turn per lap", np.isclose(-(96 - 84) / 84, -1 / 7))
# per lap of the driving arm the forward count is at most 1 (the toy can never give 5 in a lap)
for Rr, r, d in [(96, 36, 24), (96, 84, 6), (96, 64, 50), (105, 63, 10)]:
    laps = r // np.gcd(Rr, r)
    wtot = winding(toy(Rr, r, d, laps))
    ok(f"toy {Rr}/{r}/{d}: {wtot:+.0f} over {laps} laps, <= 1 per lap", wtot / laps <= 1 + 1e-9)

# Tusi couple: ring 2r, pen on the rim draws a diameter (= the rig z + conj z)
tt = np.linspace(0, 2 * np.pi, 1001)
ok("Tusi: ring 2r, pen on rim = 2r cos t (a straight line)",
   np.allclose(toy(2, 1, 1, 1)[::400], 2 * np.cos(np.linspace(0, 2 * np.pi, 400_001)[::400])))

# ---------------------------------------------------------------- the steps cubic
S = np.poly([1, 2j, -3])
print("steps cubic coefficients", np.round(S, 6))
ok("(z-1)(z-2i)(z+3) = z^3 + (2-2i)z^2 + (-3-4i)z + 6i",
   np.allclose(S, [1, 2 - 2j, -3 - 4j, 6j]))
ok("arm lengths 1, 2.83, 5, 6", np.allclose(np.abs(S), [1, 2 * np.sqrt(2), 5, 6]))
for R, want in [(0.5, 0), (1.5, 1), (2.5, 2), (3.5, 3), (0.99, 0), (1.01, 1), (1.99, 1), (2.01, 2), (2.99, 2), (3.01, 3)]:
    ok(f"steps cubic loops {want} at R={R}", round(wind_poly(S, R)) == want)
lo = bisect(lambda R: 6 - 5 * R - 2 * np.sqrt(2) * R**2 - R**3, 0.1, 2)
hi = bisect(lambda R: R**3 - 2 * np.sqrt(2) * R**2 - 5 * R - 6, 1, 10)
print("steps cubic leash bounds", round(lo, 3), round(hi, 3))
ok("leash bounds 0.771 and 4.311 (loose)", abs(lo - 0.771) < 1e-3 and abs(hi - 4.311) < 1e-3)

# turns add when you multiply
for R in [0.5, 1.5, 2.5, 3.5]:
    parts = [round(wind_poly([1, -r0], R)) for r0 in (1, 2j, -3)]
    ok(f"R={R}: factor turns {parts} add to {sum(parts)} = cubic's turns",
       sum(parts) == round(wind_poly(S, R)))
# a two-arm machine z - z0 loops once iff R > |z0|
ok("z - z0 loops 1 for R > |z0|, 0 for R < |z0|",
   round(wind_poly([1, -2j], 2.1)) == 1 and round(wind_poly([1, -2j], 1.9)) == 0)
# multiplicity: (z-1)^2 jumps by 2 at R = 1
D = np.poly([1, 1])
ok("(z-1)^2: 0 at R=0.9, 2 at R=1.1", round(wind_poly(D, 0.9)) == 0 and round(wind_poly(D, 1.1)) == 2)

# divide out a found zero of A and the turns still add across the click at 0.575
z0 = rA[np.argmin(np.abs(np.abs(rA) - 0.5751) + (rA.imag < 0))]  # the upper one of the inner pair
q, rem = np.polydiv(A, [1, -z0])
ok("A = (z - z0) q(z), remainder 0", np.allclose(rem, 0, atol=1e-9))
for R in [0.55, 0.60]:
    a, b, c = round(wind_poly(A, R)), round(wind_poly([1, -z0], R)), round(wind_poly(q, R))
    print(f"   R={R}: turns(A)={a}, turns(z-z0)={b}, turns(q)={c}")
    ok(f"R={R}: turns(A) = turns(z-z0) + turns(q)", a == b + c)
ok("across 0.575 A goes 0 -> 2, two zeros (a mirror pair) on that circle",
   round(wind_poly(A, 0.57)) == 0 and round(wind_poly(A, 0.58)) == 2)

# ---------------------------------------------------------------- escape attempts
X = [1, 0, 1]
ok("x^2+1: 0 loops at R=0.99, 2 at R=1.01", round(wind_poly(X, 0.99)) == 0 and round(wind_poly(X, 1.01)) == 2)
ok("x^2+1 on |z|=R is the circle of radius R^2 round 1 (traced twice)",
   np.allclose(np.abs(np.polyval(X, 0.7 * np.exp(1j * T)) - 1), 0.49))
ok("x^2+1 hits the pin at R=1, t = +-90 deg (z = +-i)", np.allclose(np.polyval(X, [1j, -1j]), 0))
ok("x^2+1 real line probes p(+-R) = R^2+1 > 0", all(np.polyval(X, s * R) > 0 for R in [0.5, 1, 3] for s in (1, -1)))

for eps, want in [(1e-3, 14.42), (1e-6, 144.2)]:
    P = [eps, 0, 0, 3, 0, 1]
    rr = np.sort(np.abs(np.roots(P)))
    print(f"tiny top arm {eps}: radii {np.round(rr, 3)}")
    ok(f"tiny top arm {eps}: three zeros flee to {want}", np.allclose(rr[2:], want, rtol=2e-3))
    ok(f"tiny top arm {eps}: two stay near 0.577", np.allclose(rr[:2], 0.577, atol=2e-3))
    ok(f"tiny top arm {eps}: loops 5 on a big enough circle", round(wind_poly(P, 3 * want)) == 5)

# the rig z + conj z + i  (the Tusi couple with the pin moved off the line)
for R in [0.3, 1, 5, 100]:
    f = R * np.exp(1j * T) + R * np.exp(-1j * T) + 1j
    ok(f"rig at R={R}: flat stroke 2R cos t + i, never closer than 1, 0 loops",
       np.allclose(f, 2 * R * np.cos(T) + 1j) and np.min(np.abs(f)) >= 1 - 1e-12 and round(winding(f)) == 0)
ok("cos t = (e^it + e^-it)/2", np.allclose(np.cos(T), (np.exp(1j * T) + np.exp(-1j * T)) / 2))
for k, zero, outside in [(0.9, -10j, 1), (0.99, -100j, 1), (1.1, 10j, -1)]:
    ok(f"worn rig z + {k} conj z + i: zero at {zero}",
       abs(zero + k * np.conj(zero) + 1j) < 1e-9)
    R_big = 1.2 * abs(zero)
    f = R_big * np.exp(1j * T) + k * R_big * np.exp(-1j * T) + 1j
    g = 0.8 * abs(zero) * np.exp(1j * T) + k * 0.8 * abs(zero) * np.exp(-1j * T) + 1j
    ok(f"   count 0 inside, {outside:+d} outside", round(winding(g)) == 0 and round(winding(f)) == outside)

# ---------------------------------------------------------------- the coda: divide A by z^2
def toy_curve(R, t=T):
    z = R * np.exp(1j * t)
    return z**3 + z**-2


toy_counts = []
for R, zin in [(0.3, 0), (0.8, 2), (1.2, 2), (1.45, 4), (3.0, 5)]:
    w = round(winding(toy_curve(R), about=-3))
    toy_counts.append(w)
    zz = R * np.exp(1j * T)
    ok(f"R={R}: A/z^2 = z^3 + 3 + z^-2", np.allclose(np.polyval(A, zz) / zz**2, zz**3 + 3 + zz**-2))
    ok(f"R={R}: zeros inside {zin} = 2 + toy loops round -3 ({w:+d})", zin == 2 + w)
print("toy counts round the pin at -3:", toy_counts)
ok("toy counts -2, 0, 0, 2, 3", toy_counts == [-2, 0, 0, 2, 3])
ok("turns of z^2 = 2", round(winding((0.7 * np.exp(1j * T)) ** 2)) == 2)
ok("1/z turns backwards: z^-2 loops -2", round(winding((0.7 * np.exp(1j * T)) ** -2)) == -2)
# the toy's thresholds are A's thresholds (divide each arm by R^2)
ok("backward arm R^-2 beats R^3 + 3 exactly when 1 > 3R^2 + R^5 (R < 0.561)",
   all((R**-2 > R**3 + 3) == (1 > 3 * R**2 + R**5) for R in np.linspace(0.05, 3, 600)))
# the toy curve touches the pin at the same chimes
for r0 in [0.5751, 1.4154, 1.5094]:
    d = np.min(np.abs(toy_curve(r0) + 3))
    ok(f"toy curve passes (within 1e-3) through the pin at R={r0}", d < 1e-3)
# it is a 5:3 hypotrochoid: speeds 3 and -2 are the toy's 1 and -2/3, three laps sped up
ok("5:3 toy speed ratio -(5-3)/3 = -2/3 = -2/3 of z^3 + z^-2", np.isclose(-(5 - 3) / 3, -2 / 3))
t3 = np.linspace(0, 6 * np.pi, 3001)
R = 1.2
hyp = (5 - 3) * np.exp(1j * t3) + (2 * R**-5) * np.exp(-1j * (5 - 3) * t3 / 3)
ok("hypotrochoid 5:3 with pen hole d = 2R^-5, scaled by R^3/2, equals z^3 + z^-2 (t -> t/3)",
   np.allclose(hyp * R**3 / 2, toy_curve(R, t3 / 3)))
r_min = 1.5 ** (-1 / 5)
print(f"pen hole inside the wheel (d <= r) needs R >= {r_min:.3f}; backward arm wins needs R < 1")
ok("pen hole inside the wheel only for R >= 0.922", abs(r_min - 0.922) < 1e-3)
ok("ratio of backward to forward arm is R^-5", np.isclose((1.3**-2) / 1.3**3, 1.3**-5))
ok("105/63 = 5/3", 105 * 3 == 63 * 5)

# ---------------------------------------------------------------- arm-only predictions
ok("A at R=0.8: 3R^2 = 1.92 > 1 + R^5 = 1.33 -> 2",
   np.isclose(3 * 0.64, 1.92) and abs(1 + 0.8**5 - 1.33) < 0.005 and round(wind_poly(A, 0.8)) == 2)
ok("A at R=2: 32 > 12 + 1 -> 5", 32 > 13 and round(wind_poly(A, 2.0)) == 5)
ok("tiny top arm 0.001 at R=3: arms 1, 27, 0.243 -> counts 2",
   np.isclose(0.001 * 243, 0.243) and round(wind_poly([1e-3, 0, 0, 3, 0, 1], 3.0)) == 2)

# ---------------------------------------------------------------- Venus aside
ven = np.degrees(np.arcsin(0.7233))
print(f"Venus max elongation (circular orbits) {ven:.2f} deg")
ok("Venus about 46 deg", abs(ven - 46.33) < 0.01)

print("\nall A1 checks passed")
