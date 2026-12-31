"""Round-two computer-scientist checks for the spirograph FTA map.

Run: uv run python plans/spirograph-fta.work/round2/computer_checks.py
Every number quoted in round2/computer.md comes from this script.
"""
import time
import numpy as np
import mpmath as mp

A = np.array([1, 0, 0, 3, 0, 1], dtype=complex)  # z^5 + 3z^2 + 1, highest power first


def pv(c, z):
    return np.polyval(c, z)


def wind_dense(c, R, N=200_000):
    t = np.linspace(0, 2 * np.pi, N, endpoint=False)
    w = pv(c, R * np.exp(1j * t))
    d = np.angle(np.roll(w, -1) / w)
    return int(round(d.sum() / (2 * np.pi)))


def wind_sampled(c, R, N, phase=0.0):
    t = phase + 2 * np.pi * np.arange(N) / N
    w = pv(c, R * np.exp(1j * t))
    d = np.angle(np.roll(w, -1) / w)
    return int(round(d.sum() / (2 * np.pi)))


def quadrant_fsm(c, R, N, phase=0.0):
    """2-bit counter: state = quadrant of p; count steps; a jump of 2 is ambiguous."""
    t = phase + 2 * np.pi * np.arange(N) / N
    w = pv(c, R * np.exp(1j * t))
    q = ((np.angle(w) % (2 * np.pi)) // (np.pi / 2)).astype(int)  # 0..3
    steps = (np.roll(q, -1) - q) % 4  # 0,1,2,3 ; 3 means -1
    skips = int((steps == 2).sum())
    net = int((steps == 1).sum() - (steps == 3).sum())
    return net / 4, skips


def speed_bound(c, R):
    """max |d/dt p(Re^{it})| <= sum k |a_k| R^k."""
    a = c[::-1]
    return sum(k * abs(a[k]) * R**k for k in range(len(a)))


def min_modulus(c, R, N=200_000):
    t = np.linspace(0, 2 * np.pi, N, endpoint=False)
    return np.abs(pv(c, R * np.exp(1j * t))).min()


print("=== 1. Aliasing: smallest N with the sampled count right (and right for all N up to 400) ===")
for R in [0.3, 0.5, 0.56, 0.58, 0.6, 0.8, 1.2, 1.45, 1.6, 3.0]:
    true = wind_dense(A, R)
    ok_from = None
    for N in range(3, 401):
        if all(wind_sampled(A, R, M) == true for M in range(N, 401)):
            ok_from = N
            break
    first_ok = next(N for N in range(3, 401) if wind_sampled(A, R, N) == true)
    print(f"R={R:5}: true {true}; first right N={first_ok}; right for all N>= {ok_from}")
print("A at R=3, counts for N=4..14:", [wind_sampled(A, 3, N) for N in range(4, 15)])
z5 = np.array([1, 0, 0, 0, 0, 0], dtype=complex)
print("z^5 alone, R=1, counts N=8..12 (phase 0.1):", [wind_sampled(z5, 1, N, 0.1) for N in range(8, 13)])

print("\n=== 2. Certified samples: N_cert = ceil(2*pi*M/m), M = sum k|a_k|R^k, m = min|p| ===")
for R in [0.3, 0.5, 0.56, 0.57, 0.574, 0.58, 0.6, 0.8, 1.0, 1.2, 1.4, 1.45, 1.5, 1.6, 2, 3]:
    M = speed_bound(A, R)
    m = min_modulus(A, R)
    print(f"R={R:6}: M={M:9.3f}  min|p|={m:.5f}  N_cert={int(np.ceil(2*np.pi*M/m))}")

print("\n=== 3. Quadrant 2-bit counter ===")
for R, N in [(3, 400), (3, 12), (3, 11), (3, 10), (3, 8), (3, 6), (1.2, 400), (0.3, 400)]:
    net, skips = quadrant_fsm(A, R, N, phase=0.05)
    print(f"R={R}, N={N}: net quarter-turns/4 = {net}, ambiguous 2-quadrant jumps = {skips}")
for N in range(5, 41):
    _, s = quadrant_fsm(A, 3, N, 0.05)
    if s == 0 and all(quadrant_fsm(A, 3, M, 0.05)[1] == 0 for M in range(N, 200)):
        print("A at R=3: no skips for all N >=", N)
        break

print("\n=== 4. Companion matrix ===")
a = A[1:] / A[0]
n = len(a)
C = np.zeros((n, n), dtype=complex)
C[1:, :-1] = np.eye(n - 1)
C[:, -1] = -a[::-1]
print("companion of A (last column = -a_0..-a_4):\n", C.real)
ev = np.linalg.eigvals(C)
print("eigenvalues:", np.round(np.sort_complex(ev), 4), "moduli", np.round(np.sort(abs(ev)), 4))
print("np.roots agrees:", np.allclose(np.sort_complex(np.roots(A)), np.sort_complex(ev)))
rows = [(C[i, i], np.abs(C[i]).sum() - abs(C[i, i])) for i in range(n)]
cols = [(C[i, i], np.abs(C[:, i]).sum() - abs(C[i, i])) for i in range(n)]
print("Gershgorin rows (centre, radius):", [(c.real, r) for c, r in rows])
print("Gershgorin cols (centre, radius):", [(c.real, r) for c, r in cols])
print("companion of x^2+1:", np.array([[0, -1], [1, 0]]), "eigs", np.linalg.eigvals(np.array([[0, -1], [1, 0]])))

print("\n=== 5. Bernoulli / power method (recurrence x_{k+5} = -3 x_{k+2} - x_k) ===")
x = [1.0, 0.3, -0.7, 0.2, 0.5]  # any start with a part along the top root
ratios = []
for k in range(400):
    x.append(-3 * x[-3] - x[-5])
    ratios.append(x[-1] / x[-2] if x[-2] != 0 else np.nan)
    if abs(x[-1]) > 1e200:
        x = [v / 1e200 for v in x]
r1 = -1.5094
true_r1 = np.roots(A)[np.argmax(abs(np.roots(A)))].real
err = [abs(r - true_r1) if r == r else 1.0 for r in ratios]
k6 = next(k for k in range(len(err)) if all(e < 1e-6 for e in err[k:]))
print("dominant root", true_r1, "ratios at k=10,50,100,200:", [round(ratios[k], 5) for k in (10, 50, 100, 200)])
print("steps until ratio within 1e-6 and stays:", k6, " predicted rate |r2/r1| =", round(1.41544 / 1.50944, 4))
print("predicted steps for 1e-6:", np.log(1e-6) / np.log(1.41544 / 1.50944))
print("x_k signs first 12:", np.sign(x[5:17]))

print("\n=== 6. Durand-Kerner ===")
def durand_kerner(c, tol=1e-12, maxit=500, record=False):
    c = c / c[0]
    n = len(c) - 1
    z = (0.4 + 0.9j) ** np.arange(n)
    hist = [z.copy()]
    for it in range(1, maxit + 1):
        znew = z.copy()
        for i in range(n):  # every guess moves at once, using the old positions
            den = np.prod([z[i] - z[j] for j in range(n) if j != i])
            znew[i] = z[i] - pv(c, z[i]) / den
        hist.append(znew.copy())
        if np.max(abs(znew - z)) < tol:
            return znew, it, hist
        z = znew
    return z, maxit, hist

zs, its, hist = durand_kerner(A)
print("A: iterations", its, "roots", np.round(np.sort_complex(zs), 4))
pathlen = [sum(abs(hist[k + 1][i] - hist[k][i]) for k in range(len(hist) - 1)) for i in range(5)]
print("start points", np.round(hist[0], 3), "path lengths", np.round(pathlen, 2))
mind = min(abs(h[i] - h[j]) for h in hist for i in range(5) for j in range(i + 1, 5))
print("closest approach between two guesses over the run:", round(mind, 4))
for k in [k for k in (1, 2, 3, 4, 5, 6, 8, 10, 12) if k < len(hist)]:
    print(f"  after {k} steps max |p(z_i)| = {max(abs(pv(A, hist[k]))):.2e}")
q = np.array([1, 0, 0, 3, 0.4j, 1])
zq, itq, _ = durand_kerner(q)
print("q: iterations", itq, "radii", np.round(np.sort(abs(zq)), 3))

print("\n=== 7. Wilkinson (mpmath, 60 digits) ===")
mp.mp.dps = 60
W = [mp.mpf(1)]
for k in range(1, 21):
    W = [W[0]] + [W[i] - k * W[i - 1] for i in range(1, len(W))] + [-k * W[-1]]
print("a_19 =", W[1], " a_0 = 20! =", W[-1])
Wp = list(W)
Wp[1] = W[1] - mp.mpf(2) ** -23
rts = mp.polyroots(Wp, maxsteps=400, extraprec=400)
rts = sorted(rts, key=lambda r: (float(mp.re(r)), float(mp.im(r))))
for r in rts:
    print("   ", mp.nstr(r, 8))
print("largest imaginary part:", max(abs(float(mp.im(r))) for r in rts))
Wf = np.array([float(w) for w in W])
Wpf = np.array([float(w) for w in Wp])
print("float64 cannot even store the change? a19 vs a19-2^-23 equal in float64:", Wf[1] == Wpf[1])
def wind_mp(coeffs, R, N=4000):
    tot = mp.mpf(0)
    prev = None
    first = None
    for j in range(N + 1):
        z = R * mp.expj(2 * mp.pi * j / N)
        w = mp.polyval(coeffs, z)
        if prev is not None:
            tot += mp.arg(w / prev)
        prev = w
    return int(mp.nint(tot / (2 * mp.pi)))
mp.mp.dps = 40
for R in [10.5, 12.5, 15.5, 30]:  # never an integer radius: the circle would pass through a root
    print(f"  |z|={R}: winding original {wind_mp(W, R, 3000)}, perturbed {wind_mp(Wp, R, 3000)}")
# float64 evaluation on |z| = 10.5: cancellation
Rr = 10.5
t = np.linspace(0, 2 * np.pi, 4000, endpoint=False)
zz = Rr * np.exp(1j * t)
exact_min = min(abs(np.prod([z - k for k in range(1, 21)])) for z in zz)
arms = np.abs(Wf[::-1]) * Rr ** np.arange(21)
print(f"  |z|=10.5: biggest arm {arms.max():.3e}, sum of arms {arms.sum():.3e}, smallest |W| on circle {exact_min:.3e}")
print(f"  float64 rounding scale eps*sum = {np.finfo(float).eps*arms.sum():.3e}  (ratio to min|W| {np.finfo(float).eps*arms.sum()/exact_min:.2e})")
print("  float64 sampled winding at 10.5 from coefficients:", wind_sampled(Wf.astype(complex), 10.5, 4000))
print("  float64 np.roots of Wilkinson:", np.round(np.sort(np.roots(Wf).real)[-6:], 4))
for R in [15, 20.5]:
    arms = np.abs(Wf[::-1]) * R ** np.arange(21)
    print(f"  R={R}: largest arm {arms.max():.3e} at k={arms.argmax()}, |W| ~ {abs(np.prod([R-k for k in range(1,21)])):.3e}")

print("\n=== 8. Multiple root: (z-1)^5 - 1e-10 ===")
c = np.poly(np.ones(5)).astype(complex)
c[-1] -= 1e-10
rr = np.roots(c)
print("distances from 1:", np.round(abs(rr - 1), 5), "predicted 1e-10^(1/5) =", 1e-10 ** 0.2)
# winding about 1 on circle |z-1| = 0.1, exact (shift)
cs = np.array([1, 0, 0, 0, 0, -1e-10], dtype=complex)  # in w = z-1
print("winding on |z-1|=0.1:", wind_dense(cs, 0.1), " on |z-1|=0.005:", wind_dense(cs, 0.005))

print("\n=== 9. Newton trap z^3 - 2z + 2 ===")
p3 = np.array([1, 0, -2, 2.0], dtype=complex)
dp3 = np.polyder(p3)
z = 0.0
orbit = [z]
for _ in range(6):
    z = z - pv(p3, z) / pv(dp3, z)
    orbit.append(z)
print("orbit from 0:", np.round(orbit, 6))
trapped = 0
rng = np.random.default_rng(0)
starts = 0.1 * (rng.random(1000) - 0.5) + 0.1j * (rng.random(1000) - 0.5)
for z0 in starts:
    z = z0
    for _ in range(200):
        z = z - pv(p3, z) / pv(dp3, z)
    if abs(pv(p3, z)) > 1e-3:
        trapped += 1
print("starts within 0.05 of 0 that never find a root (200 hops):", trapped, "/ 1000")
print("winding of z^3-2z+2 on |z|=2:", wind_dense(p3, 2), " roots", np.round(np.roots(p3), 4))

print("\n=== 10. Quadtree of loops (Weyl-style exclusion) on A ===")
def wind_square(c, x0, y0, s, N=None):
    """winding of p round the square's edge; sample density adapts (dense)."""
    N = N or 4000
    u = np.linspace(0, 1, N, endpoint=False)
    edges = np.concatenate([
        x0 + s * u + 1j * y0,
        x0 + s + 1j * (y0 + s * u),
        x0 + s * (1 - u) + 1j * (y0 + s),
        x0 + 1j * (y0 + s * (1 - u)),
    ])
    w = pv(c, edges)
    return int(round(np.angle(np.roll(w, -1) / w).sum() / (2 * np.pi))), np.abs(w).min()

def quadtree(c, x0, y0, s, eps):
    tested = 0
    live = [(x0, y0, s)]
    levels = []
    while live and live[0][2] > eps:
        nxt = []
        for (x, y, sz) in live:
            h = sz / 2
            for (dx, dy) in [(0, 0), (h, 0), (0, h), (h, h)]:
                k, mn = wind_square(c, x + dx, y + dy, h)
                tested += 1
                if k:
                    nxt.append((x + dx, y + dy, h))
        live = nxt
        levels.append(len(live))
    return tested, live, levels

k_un, mn_un = wind_square(A, -2, -2, 4)
print("unshifted square [-2,2]^2: count", k_un)
# the first cut y=0 passes through the real root -1.509: check the half-squares
for name, (x, y, s) in {"lower-left [-2,0]x[-2,0]": (-2, -2, 2), "upper-left [-2,0]x[0,2]": (-2, 0, 2)}.items():
    k, mn = wind_square(A, x, y, s)
    print(f"  {name}: count {k}, min|p| on edge {mn:.2e}  (root on the edge!)")
for eps in [1e-1, 1e-3, 1e-6]:
    tested, live, levels = quadtree(A, -2.03, -1.98, 4.0, eps)
    print(f"eps={eps}: squares tested {tested}, final live squares {len(live)}, live per level {levels[:8]}...")
    if eps == 1e-3:
        cen = [complex(x + s / 2, y + s / 2) for x, y, s in live]
        print("   live square centres (first few):", np.round(cen[:12], 4))

print("\n=== 11. Bisection on the knob for the outermost radius ===")
lo, hi = 1.45, 3.0  # count 4 at lo, 5 at hi
counts = 0
while hi - lo > 1e-6:
    mid = (lo + hi) / 2
    counts += 1
    if wind_dense(A, mid, 20000) >= 5:
        hi = mid
    else:
        lo = mid
print("outer radius", (lo + hi) / 2, "after", counts, "counts")
lo, hi, counts = 0.0, 3.0, 0
while hi - lo > 1e-6:
    mid = (lo + hi) / 2
    counts += 1
    if wind_dense(A, mid, 20000) >= 1:
        hi = mid
    else:
        lo = mid
print("first radius", (lo + hi) / 2, "after", counts, "counts from [0,3]")

print("\n=== 12. Wagon wheel / frame sampling ===")
fps = 30
for f in [1, 2, 3, 5, 6]:
    app = [((k * f + fps / 2) % fps) - fps / 2 for k in range(6)]
    print(f"lap rate {f}/s: apparent arm turns per second k=0..5:", app)
print("A at R=3 drawn with one point per frame, lap in 6 frames: count", wind_sampled(A, 3, 6, 0.0),
      "; lap in 10 frames:", wind_sampled(A, 3, 10, 0.0), "; 11 frames:", wind_sampled(A, 3, 11, 0.0))
print("phase sweep, 6 frames: counts seen", sorted(set(wind_sampled(A, 3, 6, ph) for ph in np.linspace(0, 1.3, 200))))

print("\n=== 13. Is 160 trail samples enough? (Epicycles keeps 160) ===")
for r0 in [0.57510, 1.41544, 1.50944]:
    bad = [R for R in r0 + np.linspace(-0.02, 0.02, 4001)
           if wind_sampled(A, R, 160, 0.013) != wind_dense(A, R, 40000)]
    if bad:
        print(f"near {r0}: 160 samples miscount for R in [{min(bad):.5f}, {max(bad):.5f}] (width {max(bad)-min(bad):.5f})")
    else:
        print(f"near {r0}: no miscount on this grid")

print("\n=== 14. Log sweep timing for the 4 ===")
T = 40.0
span = np.log(3 / 0.1)
print("seconds showing 4 in a 40 s log sweep 0.1->3:", T * np.log(1.50944 / 1.41544) / span,
      " frames at 30 fps:", 30 * T * np.log(1.50944 / 1.41544) / span)

print("\n=== 15. Horner vs naive op counts, degree n ===")
for n in [5, 20, 100]:
    print(f"n={n}: naive powers {n*(n+1)//2} mults (or {2*n-1} with running power), Horner {n} mults + {n} adds")

print("\n=== 16. roots -> arms (convolution) ===")
r = np.roots(A)
print("multiplying the 5 factors back:", np.round(np.poly(r), 10).real)

print("\n=== 17. np.roots timing (this machine; illustrative) ===")
rng = np.random.default_rng(1)
for n in [5, 100, 1000]:
    c = rng.standard_normal(n + 1) + 1j * rng.standard_normal(n + 1)
    t0 = time.perf_counter()
    for _ in range(3):
        np.roots(c)
    print(f"degree {n}: {1000*(time.perf_counter()-t0)/3:.2f} ms")

print("\n=== 18. Shift matrix (recurrence stepper) and the powers eigenvector ===")
S = np.zeros((5, 5))
S[:-1, 1:] = np.eye(4)
S[-1] = [-1, 0, -3, 0, 0]  # next power: r^5 = -1 - 3 r^2
for r in np.roots(A):
    v = r ** np.arange(5)
    print(f"r={np.round(r,4)}: |S v - r v| = {np.linalg.norm(S @ v - r * v):.1e}")
print("S is the transpose of the companion:", np.allclose(S, C.T.real))

print("\n=== 19. Bernoulli wobble ===")
rts = np.roots(A)
r1 = rts[np.argmax(abs(rts))]
r2 = [r for r in rts if abs(abs(r) - 1.41544) < 1e-3][0]
print("|r2/r1| =", abs(r2 / r1), " angle of r2/r1 (deg) =", np.degrees(np.angle(r2 / r1)),
      " wobble period (steps) =", 360 / abs(np.degrees(np.angle(r2 / r1))))
print("x^2+1 recurrence x_{k+2} = -x_k from (1,0):", [1, 0, -1, 0, 1, 0, -1], "(never settles: two roots tie)")

print("\n=== 20. Wilkinson's arm race: does any arm ever beat all the others together? ===")
Wa = np.abs(Wf[::-1])
wins = {}
for R in np.geomspace(0.01, 1000, 20001):
    arms = Wa * R ** np.arange(21)
    k = arms.argmax()
    if arms[k] > arms.sum() - arms[k]:
        wins.setdefault(k, []).append(R)
print({k: (round(min(v), 4), round(max(v), 3)) for k, v in wins.items()})
for R in [1.5, 5, 10.5, 15.5]:
    arms = Wa * R ** np.arange(21)
    top = np.sort(arms)[::-1]
    print(f"R={R}: top three arms {top[:3]/top[0]} (relative), leader k={arms.argmax()}")

print("\n=== 21. Recurrence on A's reversed arm list (1 + 3z^3 + z^5): finds 1/smallest roots? ===")
rev = np.array([1, 0, 3, 0, 0, 1], dtype=complex)
print("roots of reversed:", np.round(np.sort(abs(np.roots(rev))), 4), " 1/0.5751 =", 1 / 0.5751)
x = [1.0, 0.3, -0.7, 0.2, 0.5]
rat = []
for k in range(2000):
    x.append(-3 * x[-2] - x[-5])  # z^5 = -3 z^3 - 1  ->  x_{k+5} = -3 x_{k+3} - x_k
    rat.append(x[-1] / x[-2] if x[-2] else np.nan)
    if abs(x[-1]) > 1e100:
        x = [v / 1e100 for v in x]
print("ratios at k=1990..1999:", np.round(rat[-10:], 3), "(no convergence: top pair ties)")
