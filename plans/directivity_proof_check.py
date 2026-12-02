"""Numerical checks for plans/directivity_proof.md.  Run: python3 directivity_proof_check.py

NumPy only. Every directivity marked "sphere" is computed by brute-force integration of
|AF|^2 over (theta, phi) on the whole sphere with true 3D element positions and the sin(theta)
area weight -- it does not use Lemma 3 or the matrix Gamma, so it checks them independently.
Lengths are in wavelengths (lambda = 1, k = 2*pi) unless stated.
"""

import numpy as np

K = 2 * np.pi  # wavenumber for lambda = 1
TRAPZ = getattr(np, "trapezoid", None) or np.trapz  # NumPy 2 renamed trapz
FAILS = []


def check(name, got, want, tol):
    ok = abs(got - want) <= tol
    print(f"  [{'ok' if ok else 'FAIL'}] {name}: got {got:.6g}, want {want:.6g} (tol {tol:g})")
    if not ok:
        FAILS.append(name)


# ---------- sphere grid (midpoint rule in theta and phi) ----------
NT, NP = 6000, 48
th = (np.arange(NT) + 0.5) * np.pi / NT
ph = (np.arange(NP) + 0.5) * 2 * np.pi / NP
TH, PH = np.meshgrid(th, ph, indexing="ij")
DIRS = np.stack([np.sin(TH) * np.cos(PH), np.sin(TH) * np.sin(PH), np.cos(TH)], -1)
DOMEGA = np.sin(TH) * (np.pi / NT) * (2 * np.pi / NP)


def sphere_mean(f_vals):
    return float((f_vals * DOMEGA).sum() / (4 * np.pi))


def af_points(g, z, dirs):
    """AF = sum g_n exp(i k  x_n . uhat), elements at (0, 0, z_n)."""
    pos = np.stack([np.zeros_like(z), np.zeros_like(z), z], -1)
    return np.exp(1j * K * dirs @ pos.T) @ g


def D_sphere(w, z, theta0):
    """Directivity of weights w in the w^H a convention: the gains applied are g = conj(w)."""
    g = np.conj(w)
    look = np.array([np.sin(theta0), 0.0, np.cos(theta0)])
    num = abs(af_points(g, z, look[None, :])[0]) ** 2
    return num / sphere_mean(abs(af_points(g, z, DIRS)) ** 2)


def Gamma(z):
    s = z[:, None] - z[None, :]
    return np.sinc(2 * s)  # np.sinc(x) = sin(pi x)/(pi x); k s = 2 pi s  =>  sin(ks)/(ks)


def steer(z, theta0):
    return np.exp(1j * K * z * np.cos(theta0))  # a0


def D_gamma(w, z, theta0):
    a0 = steer(z, theta0)
    return abs(np.vdot(w, a0)) ** 2 / np.real(np.vdot(w, Gamma(z) @ w))


def D_opt(z, theta0):
    a0 = steer(z, theta0)
    return float(np.real(np.vdot(a0, np.linalg.solve(Gamma(z), a0))))


def line(N, d):
    return (np.arange(N) - (N - 1) / 2) * d


print("Lemma 3 (Archimedes): sphere mean of f(cos theta) = (1/2) int_{-1}^{1} f(u) du")
for name, f, exact in [
    ("u^2", lambda u: u**2, 1 / 3),
    ("exp(u)", np.exp, np.sinh(1.0)),
    ("cos(5u)", lambda u: np.cos(5 * u), np.sin(5.0) / 5),
]:
    check(name, sphere_mean(f(np.cos(TH))), exact, 1e-6)

print("\nResult 1 (far field): r_n - (r - x cos th) vs x^2 sin^2 th /(2r), x=0.6, th=1.1 rad")
x, t = 0.6, 1.1
for r in [10.0, 100.0, 1000.0]:
    exact = np.sqrt(r**2 - 2 * r * x * np.cos(t) + x**2)
    resid = exact - (r - x * np.cos(t))
    pred = x**2 * np.sin(t) ** 2 / (2 * r)
    print(
        f"  r={r:6.0f}: residual {resid:.3e}, predicted {pred:.3e}, "
        f"left over {resid - pred:.1e} (O(x^3/r^2) = {x**3 / r**2:.1e})"
    )
    check(f"second-order term at r={r:g}", resid / pred, 1.0, 3 * x / r)
L_ap = 1.2  # max phase error k x^2/(2r) with |x| <= L/2 at r = 2L^2/lambda
r_f = 2 * L_ap**2
check("phase error at r = 2L^2/lambda is pi/8", K * (L_ap / 2) ** 2 / (2 * r_f), np.pi / 8, 1e-12)

print("\nResult 2 (array factor):")
N, d = 8, 0.5
psi = np.linspace(-7, 7, 2001) + 1e-7
direct = abs(np.exp(1j * np.outer(psi, np.arange(N))).sum(1))
closed = abs(np.sin(N * psi / 2) / np.sin(psi / 2))
check(
    "max |direct sum - |sin(N psi/2)/sin(psi/2)||", float(np.max(abs(direct - closed))), 0.0, 1e-9
)
for m in [1, 2, 3, 5, 7]:
    s = abs(np.exp(1j * 2 * np.pi * m * np.arange(N) / N).sum())
    check(f"N-th roots sum, m={m}", s, 0.0, 1e-12)
check(
    "first null of uniform broadside N=8,d=.5 at cos th = 1/(N d)",
    float(abs(af_points(np.ones(N), line(N, d), np.array([[np.sqrt(1 - 0.25**2), 0, 0.25]]))[0])),
    0.0,
    1e-12,
)
# grating lobes: d = 1 (lambda) broadside -> |AF| = N at endfire too
check(
    "grating lobe d=lambda broadside, |AF(endfire)|",
    float(abs(af_points(np.ones(N), line(N, 1.0), np.array([[0, 0, 1.0]]))[0])),
    N,
    1e-9,
)
# steered to th0, d just below/above lambda/(1+|cos th0|): largest |AF| outside the main lobe
th0 = np.deg2rad(50)
dc = 1 / (1 + abs(np.cos(th0)))
u = np.linspace(-1, 1, 200001)
for dd, label in [(0.98 * dc, "0.98"), (1.02 * dc, "1.02")]:
    ps = K * dd * (u - np.cos(th0))
    af = abs(np.exp(1j * np.outer(ps, np.arange(N))).sum(1))
    side = af[abs(ps) > 2 * np.pi / N * 1.01].max()
    print(
        f"  steer 40 deg off broadside, d = {label} * lambda/(1+|cos th0|): "
        f"largest |AF| outside main lobe = {side:.2f} (main = {N})"
    )

print("\nResult 4 (Gamma): (1/2) int e^{i k s u} du = sin(ks)/(ks)")
uu = np.linspace(-1, 1, 400001)
for s in [0.3, 0.5, 1.7]:
    num = TRAPZ(np.exp(1j * K * s * uu), uu).real / 2
    check(f"s={s}", num, np.sin(K * s) / (K * s), 1e-9)
z = line(8, 0.5)
check(
    "Gamma = I at d=lambda/2 (max off-diag)", float(np.max(abs(Gamma(z) - np.eye(8)))), 0.0, 1e-15
)
z = line(8, 0.4)
w = np.ones(8)
check(
    "D via Gamma == D via sphere (N=8, d=.4, broadside)",
    D_gamma(w, z, np.pi / 2),
    D_sphere(w, z, np.pi / 2),
    2e-4,
)
print(
    f"  eigenvalues of Gamma (N=8, d=0.4): min {np.linalg.eigvalsh(Gamma(z)).min():.3f}, "
    f"max {np.linalg.eigvalsh(Gamma(z)).max():.3f}"
)

print("\nTheorem 5: d = lambda/2 => D = N for delay-and-sum, every steering")
for label, d, th0 in [
    ("broadside", 0.5, np.pi / 2),
    ("steered 40 deg off broadside", 0.5, np.deg2rad(50)),
    ("endfire", 0.5, 0.0),
    ("d = lambda, broadside", 1.0, np.pi / 2),
    ("d = lambda, steered 40 deg", 1.0, np.deg2rad(50)),
]:
    z = line(8, d)
    check(f"N=8 {label} (sphere)", D_sphere(steer(z, th0), z, th0), 8.0, 2e-3)
z = line(8, 0.5)
rng = np.random.default_rng(0)
worst = max(
    D_gamma(rng.normal(size=8) + 1j * rng.normal(size=8), z, np.deg2rad(50)) for _ in range(2000)
)
print(f"  2000 random weights, N=8 d=lambda/2: largest D = {worst:.3f} (< 8)")
check("optimum a0^H Gamma^-1 a0 at d=lambda/2", D_opt(z, np.deg2rad(50)), 8.0, 1e-9)

print("\nN=8, d=0.4 lambda (Gamma != I)")
z = line(8, 0.4)
for label, th0 in [
    ("broadside", np.pi / 2),
    ("steered 40 deg off broadside", np.deg2rad(50)),
    ("endfire", 0.0),
]:
    a0 = steer(z, th0)
    wopt = np.linalg.solve(Gamma(z), a0)
    print(
        f"  {label}: delay-and-sum D = {D_sphere(a0, z, th0):.3f} (sphere), "
        f"{D_gamma(a0, z, th0):.3f} (Gamma); optimum a0^H G^-1 a0 = {D_opt(z, th0):.3f}, "
        f"sphere D of w_opt = {D_sphere(wopt, z, th0):.3f}; 2Nd/lambda = {2 * 8 * 0.4:.1f}"
    )
    check(f"sphere D(w_opt) == a0^H G^-1 a0 ({label})", D_sphere(wopt, z, th0), D_opt(z, th0), 3e-3)

print("\nCorollary 6: continuous uniform line, broadside")


def Si(x):
    t = np.linspace(0, x, 2_000_001)
    return TRAPZ(np.sinc(t / np.pi), t)


for Lw in [10.0, 3.0, 30.0]:
    ul = DIRS[..., 2]
    af = Lw * np.sinc(K * Lw * ul / 2 / np.pi)  # int_{-L/2}^{L/2} e^{ikxu} dx
    Dsph = Lw**2 / sphere_mean(af**2)
    kL = K * Lw
    Dexact = kL**2 / (2 * kL * Si(kL) - 2 * (1 - np.cos(kL)))
    print(
        f"  L = {Lw:g} lambda: sphere D = {Dsph:.4f}, closed form = {Dexact:.4f}, "
        f"2L/lambda = {2 * Lw:g}"
    )
    check(f"closed form vs sphere, L={Lw:g}", Dsph, Dexact, 2e-3 * Dexact)
    upper = 2 * Lw + (4 / np.pi**2) / (1 - 4 / (np.pi * kL))  # Corollary 6 bounds
    print(f"    bounds: {2 * Lw:g} <= D <= {upper:.4f}")
    check(
        f"2L/lambda <= D <= 2L/lambda + (4/pi^2)/(1-4/(pi kL)), L={Lw:g}",
        float(2 * Lw <= Dexact <= upper),
        1.0,
        0,
    )
    z = line(round(2 * Lw), 0.5)
    check(
        f"sampled at lambda/2, N=2L/lambda={len(z)} (sphere)",
        D_sphere(np.ones(len(z)), z, np.pi / 2),
        2 * Lw,
        2e-3 * 2 * Lw,
    )

print("\nResult 7: superdirectivity, endfire, d -> 0")
for N in [2, 3]:
    for d in [0.1, 0.05, 0.02, 0.01]:
        z = line(N, d)
        a0 = steer(z, 0.0)
        wopt = np.linalg.solve(Gamma(z), a0)
        wng = abs(np.vdot(wopt, a0)) ** 2 / np.real(np.vdot(wopt, wopt))
        mu = np.linalg.eigvalsh(Gamma(z))
        print(
            f"  N={N} d={d:5.2f}: D_opt = {D_opt(z, 0.0):.4f} "
            f"(sphere {D_sphere(wopt, z, 0.0):.4f}), "
            f"WNG = {wng:.3e} ({10 * np.log10(wng):6.1f} dB), mu_min = {mu.min():.2e}, "
            f"||w|| at unit response = {1 / np.sqrt(wng):.1f}"
        )
    z = line(N, 0.001)
    check(f"N={N} endfire limit N^2", D_opt(z, 0.0), N**2, 2e-3 * N**2)
z = line(2, 0.01)
wopt = np.linalg.solve(Gamma(z), steer(z, 0.0))
check("N=2 d=.01 sphere D of w_opt (hypercardioid -> 4)", D_sphere(wopt, z, 0.0), 4.0, 3e-3)
# hypercardioid pattern 1/4 + 3/4 cos th
check("hypercardioid 1/4+3/4 u: D", 1 / sphere_mean((0.25 + 0.75 * np.cos(TH)) ** 2), 4.0, 1e-5)
# broadside small-d limits (not N^2): Legendre sum sum (2j+1) P_j(0)^2
for N, want in [(2, 1.0), (3, 2.25)]:
    check(f"N={N} broadside limit d->0", D_opt(line(N, 0.001), np.pi / 2), want, 2e-3)

print("\nResult 7, N=2 endfire: closed forms and noise (eps = k d)")
for d in [0.2, 0.1, 0.05, 0.025, 0.0125]:
    e = K * d
    s = np.sin(e) / e
    z = line(2, d)
    a0 = steer(z, 0.0)
    wopt = np.linalg.solve(Gamma(z), a0)
    Dform = (1 + np.cos(e)) / (1 + s) + (1 - np.cos(e)) / (1 - s)
    wng_opt = abs(np.vdot(wopt, a0)) ** 2 / np.real(np.vdot(wopt, wopt))
    gdiff = np.array([1.0, -1.0])  # differential pair, AF = 1 - e^{ik d u}
    wng_diff = abs(af_points(gdiff, np.array([0.0, d]), np.array([[0, 0, 1.0]]))[0]) ** 2 / 2
    print(
        f"  kd={e:.4f}: D_opt {D_opt(z, 0.0):.4f} = formula {Dform:.4f}; "
        f"WNG_opt/(kd)^2 = {wng_opt / e**2:.4f} (-> 8/9 = 0.8889); "
        f"WNG_diff/(kd)^2 = {wng_diff / e**2:.4f} (-> 1/2)"
    )
    check(f"D formula kd={e:.3f}", Dform, D_opt(z, 0.0), 1e-6)
e1, e2 = K * 0.02, K * 0.01
z1, z2 = line(2, 0.02), line(2, 0.01)
w1 = np.linalg.solve(Gamma(z1), steer(z1, 0))
w2 = np.linalg.solve(Gamma(z2), steer(z2, 0))
g = [abs(np.vdot(w, steer(zz, 0))) ** 2 / np.real(np.vdot(w, w)) for w, zz in [(w1, z1), (w2, z2)]]
check("N=2 WNG drop per octave (dB)", 10 * np.log10(g[0] / g[1]), 6.02, 0.02)
z1, z2 = line(3, 0.02), line(3, 0.01)
g = [
    abs(np.vdot(np.linalg.solve(Gamma(zz), steer(zz, 0)), steer(zz, 0))) ** 2
    / np.real(np.vdot(*(2 * [np.linalg.solve(Gamma(zz), steer(zz, 0))])))
    for zz in (z1, z2)
]
print(
    f"  N=3 optimum: WNG drop per octave = {10 * np.log10(g[0] / g[1]):.2f} dB "
    "(observed; not claimed)"
)

print("\nSection 8: worked numbers (c = 343 m/s)")
c = 343.0
lam = c / 1000
print(f"  1 kHz: lambda = {lam * 100:.2f} cm, d = lambda/2 = {lam / 2 * 100:.3f} cm")
N = 8
dm = lam / 2
print(f"  N=8: L = N d = {N * dm:.3f} m, physical extent (N-1) d = {(N - 1) * dm:.3f} m")
print(f"  D = 8 -> {10 * np.log10(8):.2f} dB")
u1 = lam / (N * dm)
print(f"  first null: cos th = {u1:.3f} -> {np.degrees(np.arcsin(u1)):.2f} deg from broadside")
lo, hi = 1e-9, 2 * np.pi / N
f = lambda p: (np.sin(N * p / 2) / (N * np.sin(p / 2))) ** 2 - 0.5  # noqa: E731
for _ in range(200):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if f(mid) > 0 else (lo, mid)
u3 = lo / np.pi  # psi = k d u = pi u at d = lambda/2
print(
    f"  -3 dB half-width: psi = {lo:.4f} rad, cos th = {u3:.4f} -> "
    f"{np.degrees(np.arcsin(u3)):.2f} deg "
    f"(large-N rule 0.443 lambda/L -> {np.degrees(np.arcsin(0.443 / 4)):.2f} deg)"
)
th0 = np.deg2rad(50)
print(
    f"  steered 40 deg off broadside: first nulls at "
    f"{np.degrees(np.arccos(np.cos(th0) + u1)):.2f} and "
    f"{np.degrees(np.arccos(np.cos(th0) - u1)):.2f} deg from axis (look = 50 deg)"
)
print(
    f"  grating-lobe-free steering at 1 kHz up to |cos th0| < lambda/d - 1 = {lam / dm - 1:.2f}; "
    f"at 2 kHz d = lambda -> grating lobes even at broadside"
)
Lext = (N - 1) * dm
print(f"  far-field distance 2 L^2/lambda with L = extent: {2 * Lext**2 / lam:.2f} m")
for f_hz in [125, 250, 500, 1000, 2000]:
    lamf = c / f_hz
    z = line(N, dm / lamf)  # positions in wavelengths at this frequency
    print(
        f"  {f_hz:5d} Hz: d = {dm / lamf:.3f} lambda, delay-and-sum broadside D = "
        f"{D_sphere(np.ones(N), z, np.pi / 2):.2f} "
        f"({10 * np.log10(D_sphere(np.ones(N), z, np.pi / 2)):.1f} dB)"
    )

for f_hz in [125, 250]:
    z = line(N, dm / (c / f_hz))
    a0 = steer(z, np.pi / 2)
    wopt = np.linalg.solve(Gamma(z), a0)
    wng = abs(np.vdot(wopt, a0)) ** 2 / np.real(np.vdot(wopt, wopt))
    print(
        f"  {f_hz:5d} Hz broadside optimum: D = {D_opt(z, np.pi / 2):.2f}, "
        f"WNG = {10 * np.log10(wng):.1f} dB "
        f"(delay-and-sum WNG = {10 * np.log10(N):.1f} dB)"
    )

print("\n" + ("ALL CHECKS PASSED" if not FAILS else f"FAILED: {FAILS}"))
