"""Round-two checks for the Linkages and machines lens (LM-).

Run: uv run python plans/spirograph-fta.work/round2/linkages_checks.py
Every number quoted in round2/linkages.md comes from a section below.
"""

import numpy as np
import mpmath as mp

A = np.array([1, 0, 0, 3, 0, 1], dtype=complex)  # z^5 + 3z^2 + 1, highest power first
A_low = A[::-1]  # a_0 .. a_5


def p_eval(coef_low, z):
    out = np.zeros_like(z, dtype=complex)
    for k, a in enumerate(coef_low):
        out = out + a * z**k
    return out


def winding(coef_low, R, N=20000):
    t = np.linspace(0, 2 * np.pi, N + 1)
    w = p_eval(coef_low, R * np.exp(1j * t))
    ang = np.unwrap(np.angle(w))
    return (ang[-1] - ang[0]) / (2 * np.pi)


def section(title):
    print("\n=== " + title + " ===")


# ---------------------------------------------------------------- 1
section("1. Spiral of powers / similar-triangle fan")
for z in [0.8 * np.exp(0.5j), 1.3 * np.exp(2.0j)]:
    pts = z ** np.arange(6)
    ratios = pts[1:] / pts[:-1]
    print("z =", np.round(z, 4), " consecutive ratios all equal z:", np.allclose(ratios, z))
    # all z^k on one log spiral r = exp(b*theta), b = ln R / t  (theta = k t unwrapped)
    R, t = abs(z), np.angle(z)
    b = np.log(R) / t
    theta = np.arange(6) * t
    print("  on log spiral r = e^(b theta), b =", round(b, 4), ":", np.allclose(np.abs(pts), np.exp(b * theta)))
# log-spiral cam: rotate by phi -> radius scales by e^(b phi)
b = 0.2
phi_knob = np.log(2.0) / b  # knob angle that means R = 2
for k in [0, 1, 2, 5]:
    print(f"  cam turned {k} x knob: follower radius = {np.exp(b * k * phi_knob):.4f} (R^k = {2.0**k:.4f})")

# ---------------------------------------------------------------- 2
section("2. Elbow ratios: relative turn of each joint per lap")
exps_power_order = [0, 2, 5]
print("power order 0,2,5: elbow ratios", np.diff(exps_power_order).tolist())
exps_rev = [5, 2, 0]
print("reversed 5,2,0:    elbow ratios", np.diff(exps_rev).tolist(), "(pen identical: addition commutes)")
print("full chain 0..5:   elbow ratios", np.diff(range(6)).tolist())
# gear train for absolute rates 1, 2, 5 from a 60-tooth driver
for rate, teeth in [(1, 60), (2, 30), (5, 12)]:
    print(f"  driver 60 teeth -> follower {teeth} teeth: rate {60 / teeth:g} (want {rate})")

# ---------------------------------------------------------------- 3
section("3. Slipped gear: mean motion with a non-integer top gear")


def mean_motion(amps, freqs, T_laps=4000, steps_per_lap=400):
    t = np.linspace(0, 2 * np.pi * T_laps, T_laps * steps_per_lap + 1)
    w = np.zeros_like(t, dtype=complex)
    for a, f in zip(amps, freqs):
        w += a * np.exp(1j * f * t)
    ang = np.unwrap(np.angle(w))
    return (ang[-1] - ang[0]) / (2 * np.pi * T_laps)


def triangle_formula(amps, freqs):
    """Mean motion for 3 terms with independent frequencies (Jessen-type formula
    to test): if one amplitude beats the other two together, its frequency;
    otherwise the angle-weighted average sum(freq_k * angle_opposite_k) / pi."""
    r = np.array(amps, float)
    f = np.array(freqs, float)
    i = np.argmax(r)
    if r[i] > r.sum() - r[i]:
        return f[i]
    # angle opposite side r_k in the triangle with sides r0, r1, r2
    ang = []
    for k in range(3):
        o = [j for j in range(3) if j != k]
        c = (r[o[0]] ** 2 + r[o[1]] ** 2 - r[k] ** 2) / (2 * r[o[0]] * r[o[1]])
        ang.append(np.arccos(np.clip(c, -1, 1)))
    ang = np.array(ang)
    return float((f * ang).sum() / np.pi)


omega = 5 + (np.sqrt(5) - 1) / 20  # 5.0618..., an irrational slip of ~1.2%
print("slipped top-gear ratio omega =", round(omega, 5))
print("   R    exact gears(5)   slipped(sim)  triangle formula")
for R in [0.3, 0.56, 0.57, 0.575, 0.58, 0.59, 0.6, 0.8, 1.2, 1.35, 1.38, 1.415, 1.45, 1.48, 1.5, 1.51, 1.6, 3.0]:
    amps = [1, 3 * R**2, R**5]
    ex = winding(A_low, R)
    sl = mean_motion(amps, [0, 2, omega])
    tf = triangle_formula(amps, [0, 2, omega])
    print(f"{R:6.3f}  {ex:10.3f}   {sl:12.4f}   {tf:12.4f}")
print("note: the 0->2 step at 0.575 also melts: for 0.561 < R < 0.599 no arm wins (amber ring).")

# ---------------------------------------------------------------- 4
section("4. Tolerance: near-miss distance m(R) and bands where slop could misread")
Rs = np.linspace(0.05, 3.0, 5901)
t = np.linspace(0, 2 * np.pi, 4001)
m = np.array([np.min(np.abs(p_eval(A_low, R * np.exp(1j * t)))) for R in Rs])
for eps in [0.01, 0.05, 0.1, 0.25]:
    bad = m < eps
    # contiguous bands
    edges = np.flatnonzero(np.diff(bad.astype(int)))
    bands = []
    start = Rs[0] if bad[0] else None
    for e in edges:
        if bad[e + 1]:
            start = Rs[e + 1]
        else:
            bands.append((start, Rs[e]))
    if bad[-1]:
        bands.append((start, Rs[-1]))
    sel = (Rs >= 0.3) & (Rs <= 3.0)
    frac = bad[sel].mean()
    print(f"eps = {eps:5.2f}: uncertain bands {[(round(a, 3), round(b, 3)) for a, b in bands]}; "
          f"{100 * frac:.1f}% of the knob 0.3-3")
print("leash margins: R=3 big arm 243 vs others 28 -> others could be", round(243 / 28, 2), "x longer;"
      " R=0.3 constant 1 vs 0.272 ->", round(1 / (3 * 0.09 + 0.3**5), 2), "x")
print("m(3) =", round(m[np.argmin(abs(Rs - 3))], 2), " m(0.3) =", round(m[np.argmin(abs(Rs - 0.3))], 3))

# ---------------------------------------------------------------- 5
section("5. Back-driving: drag the pen, the input (knob, crank) follows")


def track(coef_low, w_path, z0):
    """Follow a preimage z(s) with p(z(s)) = w(s) by Newton steps."""
    d = np.polyder(coef_low[::-1])
    P = coef_low[::-1]
    z = z0
    zs = [z]
    for w in w_path[1:]:
        for _ in range(30):
            f = np.polyval(P, z) - w
            z = z - f / np.polyval(d, z)
            if abs(f) < 1e-13 * max(1, abs(w)):
                break
        zs.append(z)
    return np.array(zs)


P = A_low[::-1]
W = 1000.0
s = np.linspace(0, 2 * np.pi, 20001)
w_path = W * np.exp(1j * s)
z0 = np.roots(P - np.r_[np.zeros(5), W])  # preimages of w = W
z0 = z0[np.argmin(np.abs(np.angle(z0)))]
zs = track(A_low, w_path, z0)
crank = (np.unwrap(np.angle(zs))[-1] - np.angle(zs[0])) / (2 * np.pi)
print(f"pen once round |w| = {W:g}: input angle moved {crank:.4f} turns (1/5 = 0.2)")
w5 = W * np.exp(1j * np.linspace(0, 10 * np.pi, 100001))
zs5 = track(A_low, w5, z0)
print("pen five times round: input back home:", np.isclose(zs5[-1], z0, atol=1e-8),
      " input turns:", round((np.unwrap(np.angle(zs5))[-1] - np.angle(zs5[0])) / (2 * np.pi), 4))
# pen around 0 in a small circle: input loops round one root, comes home
r0 = np.roots(P)
rt = r0[np.argmin(abs(r0 - (-1.5094)))]
wsmall = 0.05 * np.exp(1j * s)
z_start = rt + 0.05 / np.polyval(np.polyder(P), rt)
z_start = track(A_low, np.array([np.polyval(P, z_start), 0.05]), z_start)[-1]
zsm = track(A_low, wsmall, z_start)
print("pen round a small circle about the pin: input loops round root", np.round(rt, 4),
      "and returns:", np.isclose(zsm[-1], zsm[0], atol=1e-8))
# pen round the critical value 1 = p(0) (z = 0 is a critical point, p ~ 1 + 3 z^2)
wc = 1 + 0.05 * np.exp(1j * s)
zc0 = np.sqrt(0.05 / 3)  # preimage near 0 of w = 1.05
zc0 = track(A_low, np.array([np.polyval(P, zc0), 1.05]), zc0)[-1]
zcs = track(A_low, wc, zc0)
print(f"pen round the critical value w = 1 (= p(0)): start z = {zc0:.6f}, end z = {zcs[-1]:.6f} "
      f"(swapped: {abs(zcs[-1] + zc0) < 1e-4}, |end + start| = {abs(zcs[-1] + zc0):.1e})")
# drag the pen straight in from far away along a ray: the five assembly modes land on the five roots
w_far = 1000 * np.exp(0.3j)  # a ray direction that avoids the critical values
starts = np.roots(P - np.r_[np.zeros(5), w_far])
ray = w_far * np.linspace(1, 0, 40001)
crit_vals = np.polyval(P, np.roots(np.polyder(P)))
print("critical values (the pen positions where assembly modes meet):", np.round(crit_vals, 3))
landed = [track(A_low, ray, z) for z in starts]
ends = np.array([L[-1] for L in landed])
print("five starts land on:", np.round(np.sort_complex(ends), 4))
match = [int(np.argmin(np.abs(r0 - e))) for e in ends]
print("all five roots reached once:", sorted(match) == list(range(5)),
      " worst miss:", f"{max(np.min(np.abs(r0 - e)) for e in ends):.1e}")

# ---------------------------------------------------------------- 6
section("6. Local machine = rotation-scaling matrix, det = |p'|^2")
z0 = 0.3 + 0.4j
h = 1e-6
J = np.array([[(p_eval(A_low, np.array([z0 + h])) - p_eval(A_low, np.array([z0 - h])))[0].real / (2 * h),
               (p_eval(A_low, np.array([z0 + 1j * h])) - p_eval(A_low, np.array([z0 - 1j * h])))[0].real / (2 * h)],
              [(p_eval(A_low, np.array([z0 + h])) - p_eval(A_low, np.array([z0 - h])))[0].imag / (2 * h),
               (p_eval(A_low, np.array([z0 + 1j * h])) - p_eval(A_low, np.array([z0 - 1j * h])))[0].imag / (2 * h)]])
dp = np.polyval(np.polyder(P), z0)
print("Jacobian at 0.3+0.4i:\n", np.round(J, 5))
print("form [[a,-b],[b,a]]:", np.isclose(J[0, 0], J[1, 1]) and np.isclose(J[0, 1], -J[1, 0]),
      " det =", round(np.linalg.det(J), 5), " |p'|^2 =", round(abs(dp) ** 2, 5))
for zc in np.roots(np.polyder(P)):
    print("  critical point", np.round(zc, 4), " |p'|^2 =", round(abs(np.polyval(np.polyder(P), zc)) ** 2, 12))

# ---------------------------------------------------------------- 7
section("7. Two-arm sub-machines = arm-race corners; Graeffe root squaring")
print("1 + 3z^2 zeros radius:", np.round(np.abs(np.roots([3, 0, 1])), 4), " (corner 3^-1/2 =", round(3**-0.5, 4), ")")
print("3z^2 + z^5 nonzero zeros radius:", np.round(np.abs(np.roots([1, 0, 0, 3])), 4), " (corner 3^1/3 =", round(3 ** (1 / 3), 4), ")")
true_r = np.sort(np.abs(np.roots(P)))
print("true radii:", np.round(true_r, 4))


def graeffe(c_high):
    n = len(c_high) - 1
    c = c_high[::-1]  # low first
    pz = np.polynomial.polynomial.polymul(c, c * np.array([(-1) ** k for k in range(n + 1)]))
    q = pz[::2] * (-1) ** n
    return q[::-1]


def newton_radii(c_high):
    """Root radii predicted by the upper hull of (k, log|c_k|) (low index = power)."""
    c = np.abs(np.asarray(c_high)[::-1])
    k = np.flatnonzero(c > 0)
    L = np.log(c[k])
    hull = [0]
    for i in range(1, len(k)):
        hull.append(i)
        while len(hull) >= 3:
            a, b_, cc = hull[-3], hull[-2], hull[-1]
            if (L[b_] - L[a]) * (k[cc] - k[a]) <= (L[cc] - L[a]) * (k[b_] - k[a]):
                hull.pop(-2)
            else:
                break
    out = []
    for a, b_ in zip(hull[:-1], hull[1:]):
        rad = np.exp((L[a] - L[b_]) / (k[b_] - k[a]))
        out += [rad] * int(k[b_] - k[a])
    return np.array(out)


mp.mp.dps = 400
cm = [mp.mpf(int(x)) for x in P.real]  # high first
for it in range(0, 10):
    logs = [float(mp.log(abs(x))) if x != 0 else -np.inf for x in cm]
    # reuse newton_radii on exp(logs - max) is unsafe for huge spreads; do the hull in log space
    c_low = np.array(logs[::-1])
    k = np.flatnonzero(np.isfinite(c_low))
    L = c_low[k]
    hull = [0]
    for i in range(1, len(k)):
        hull.append(i)
        while len(hull) >= 3:
            a, b_, cc = hull[-3], hull[-2], hull[-1]
            if (L[b_] - L[a]) * (k[cc] - k[a]) <= (L[cc] - L[a]) * (k[b_] - k[a]):
                hull.pop(-2)
            else:
                break
    pred = []
    for a, b_ in zip(hull[:-1], hull[1:]):
        pred += [np.exp((L[a] - L[b_]) / (k[b_] - k[a]) / 2**it)] * int(k[b_] - k[a])
    pred = np.sort(pred)
    gm = np.sqrt(pred[2] * pred[3])
    print(f"Graeffe x{it}: predicted radii {np.round(pred, 4)}; geometric mean of middle two {gm:.4f}")
    n_ = len(cm) - 1
    lo = cm[::-1]
    alt = [x * (-1) ** j for j, x in enumerate(lo)]
    prod = [mp.mpf(0)] * (2 * n_ + 1)
    for i, x in enumerate(lo):
        for j, y in enumerate(alt):
            prod[i + j] += x * y
    q_low = [prod[2 * j] * (-1) ** n_ for j in range(n_ + 1)]
    cm = q_low[::-1]

# ---------------------------------------------------------------- 8
section("8. Planimeter: signed area = pi * sum k |a_k|^2 R^(2k)")
for R in [0.3, 1.0, 3.0]:
    tt = np.linspace(0, 2 * np.pi, 200001)
    w = p_eval(A_low, R * np.exp(1j * tt))
    shoelace = 0.5 * np.sum(w.real[:-1] * w.imag[1:] - w.real[1:] * w.imag[:-1])
    formula = np.pi * sum(k * abs(a) ** 2 * R ** (2 * k) for k, a in enumerate(A_low))
    big = max(abs(a) ** 2 * R ** (2 * k) for k, a in enumerate(A_low))
    print(f"R={R}: shoelace {shoelace:.4f}, formula {formula:.4f}, area / (pi * biggest arm^2) = {formula / (np.pi * big):.4f}")

# ---------------------------------------------------------------- 9
section("9. Size and speed: a 10 cm constant arm, crank once per second, R = 3")
unit = 0.10  # m
w_crank = 2 * np.pi  # rad/s
for k, a in [(2, 3), (5, 1)]:
    L = a * 3**k * unit
    v = k * w_crank * L
    acc = (k * w_crank) ** 2 * L
    print(f"arm z^{k}: length {L:.2f} m, tip speed about its pivot {v:.0f} m/s (Mach {v / 343:.2f}), "
          f"centripetal {acc:.0f} m/s^2 = {acc / 9.81:.0f} g")
tt = np.linspace(0, 2 * np.pi, 100001)
z = 3 * np.exp(1j * tt)
pen_v = np.abs(np.polyval(np.polyder(P), z) * 1j * z) * unit * w_crank
print(f"pen speed range at R = 3: {pen_v.min():.0f} to {pen_v.max():.0f} m/s")
print(f"slowest crank that keeps the z^5 tip subsonic: one turn per {5 * 2 * np.pi * 24.3 / 343:.2f} s")

# ---------------------------------------------------------------- 10
section("10. Wilkinson's 20-gear machine (mpmath, 60 digits)")
mp.mp.dps = 60
wil = [mp.mpf(1)]
for r in range(1, 21):
    wil = [a - r * b for a, b in zip(wil + [0], [0] + wil)]  # multiply by (z - r), high first
print("coefficient of z^19:", wil[1], "; largest |coeff|:", mp.nstr(max(abs(x) for x in wil), 5))
pert = list(wil)
pert[1] = pert[1] - mp.mpf(2) ** -23
roots = mp.polyroots(pert, maxsteps=400, extraprec=400)
roots = sorted(roots, key=lambda r: (float(abs(r))))
cplx = [r for r in roots if abs(mp.im(r)) > 1e-10]
print("perturbed by 2^-23 (about 1.2e-7) in one coefficient:")
print("  complex roots:", [mp.nstr(r, 6) for r in cplx if mp.im(r) > 0])
radii = sorted(float(abs(r)) for r in roots)
print("  radii:", [round(x, 3) for x in radii])
# staircase: count roots inside R for R = k + 0.5
print("  counts at R = 0.5..20.5 (unperturbed steps 1 at each integer):",
      [sum(1 for x in radii if x < k + 0.5) for k in range(0, 21)])

# ---------------------------------------------------------------- 11
section("11. Lill's path = the arm chain frozen at z = -i (rotated by i^n)")
n = 5
coef_high = A.copy()
end = sum(a * 1j ** j for j, a in enumerate(coef_high))
print("Lill endpoint:", end, "  i^n p(-i):", 1j**n * np.polyval(coef_high, -1j))


def lill_hits(coef_high, theta, turn):
    """Shoot from the start at angle theta to segment 0; return distance of the
    last hit from the path's end."""
    d = [turn ** j for j in range(len(coef_high))]
    S = [0j]
    for a, dj in zip(coef_high, d):
        S.append(S[-1] + a * dj)
    Q = 0j
    for j in range(1, len(coef_high)):
        u = d[j - 1] * np.exp(1j * theta)
        # intersect Q + s u with line through S[j] along d[j]
        M = np.array([[u.real, -d[j].real], [u.imag, -d[j].imag]])
        rhs = np.array([(S[j] - Q).real, (S[j] - Q).imag])
        s_, _ = np.linalg.solve(M, rhs)
        Q = Q + s_ * u
    return abs(Q - S[-1])


x = -1.5094159  # A's real root, to 7 places
x = np.roots(P)[np.argmin(abs(np.roots(P) - x))].real
for turn, name in [(1j, "left turns"), (-1j, "right turns")]:
    best = min((lill_hits(A, th, turn), th) for th in [np.arctan(x), np.arctan(-x)])
    print(f"{name}: shot at theta = {best[1]:.4f} rad ends {best[0]:.2e} from the path's end")
print("tan(theta) relation: theta = arctan(-x) with x =", round(x, 7))

# ---------------------------------------------------------------- 12
section("12. Toddler crank: jerky, back-and-forth cranking, same net count")
rng = np.random.default_rng(7)
u = np.linspace(0, 1, 20001)
jerky = 2 * np.pi * u + 1.5 * np.sin(23 * u * 2 * np.pi) * np.sin(np.pi * u) + 0.8 * np.sin(7 * np.pi * u) ** 3
wj = p_eval(A_low, 1.45 * np.exp(1j * jerky))
angj = np.unwrap(np.angle(wj))
print("jerky crank at R=1.45: net count", round((angj[-1] - angj[0]) / (2 * np.pi), 6),
      "; counter's running min/max", round(angj.min() / (2 * np.pi), 2), round(angj.max() / (2 * np.pi), 2))
wb = p_eval(A_low, 1.45 * np.exp(-1j * 2 * np.pi * u))
angb = np.unwrap(np.angle(wb))
print("crank backwards: net count", round((angb[-1] - angb[0]) / (2 * np.pi), 6))

# ---------------------------------------------------------------- 13
section("13. Differential tree: per-root angle sums at R = 1 and R = 1.45")
r0 = np.roots(P)
for R in [1.0, 1.45]:
    zz = R * np.exp(1j * np.linspace(0, 2 * np.pi, 20001))
    per = [(np.unwrap(np.angle(zz - r))[-1] - np.angle(zz[0] - r)) / (2 * np.pi) for r in r0]
    print(f"R={R}: per-root turns {np.round(per, 3)} (|root| {np.round(np.abs(r0), 3)}), sum {sum(per):.3f}")
    # swing of an outside root's rod: max minus min angle
    for r in r0:
        if abs(r) > R:
            a = np.unwrap(np.angle(zz - r))
            print(f"    outside root {np.round(r, 3)} rod rocks through {np.degrees(a.max() - a.min()):.1f} deg")

# ---------------------------------------------------------------- 14
section("14. A real slipped gear is rational: 61 teeth on a 12-tooth pinion (ratio 61/12 = 5.0833)")
# the curve closes after 12 laps; winding over those 12 laps is an integer (a polynomial of
# degree 61 in u = e^(it/12) at each frozen R); per lap it moves in steps of 1/12.
def w12(R, N=12 * 6000):
    tt = np.linspace(0, 2 * np.pi * 12, N + 1)
    w = 1 + 3 * R**2 * np.exp(2j * tt) + R**5 * np.exp(1j * 61 / 12 * tt)
    a = np.unwrap(np.angle(w))
    return (a[-1] - a[0]) / (2 * np.pi)


for lo_, hi_ in [(0.55, 0.61), (1.33, 1.53)]:
    Rg = np.linspace(lo_, hi_, 1201)
    W = np.array([w12(R) for R in Rg])
    Wr = np.round(W).astype(int)
    print(f"R in [{lo_}, {hi_}]: 12-lap winding from {Wr[0]} to {Wr[-1]}; "
          f"max distance from an integer {np.max(np.abs(W - Wr)):.3f}; "
          f"distinct values {len(np.unique(Wr))}; ever decreases: {bool(np.any(np.diff(Wr) < 0))}")
    for R in [lo_ + (hi_ - lo_) * f for f in (0.25, 0.5, 0.75)]:
        print(f"    R = {R:.3f}: 12-lap winding {w12(R):.3f} -> per lap {w12(R) / 12:.3f}; "
              f"triangle formula {triangle_formula([1, 3 * R**2, R**5], [0, 2, 61 / 12]):.3f}")
