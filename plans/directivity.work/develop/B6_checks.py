"""Checks for develop/B6.md (NumPy only, c = 343 m/s). Run: python3 B6_checks.py"""
import numpy as np

c = 343.0
N = 8
idx = np.arange(N)


def AF(w, psi):
    return np.exp(1j * np.outer(psi, np.arange(len(w)))) @ w


def D_line(w, kd, u0=0.0, M=200001):
    """Line array D by the hat box: u = sin(theta) uniform on [-1, 1]."""
    u = np.linspace(-1, 1, M)
    p = np.abs(AF(w, kd * u)) ** 2
    peak = np.abs(AF(w, np.array([kd * u0])))[0] ** 2
    return peak / (np.trapezoid(p, u) / 2)


print("== 1. polynomial")
z = np.exp(1j * np.linspace(0.1, 6, 7))
roots = np.exp(2j * np.pi * np.arange(1, N) / N)
print("geometric series and factorisation:",
      np.allclose(sum(z**n for n in range(N)), (z**N - 1) / (z - 1)),
      np.allclose(sum(z**n for n in range(N)), np.prod([z - r for r in roots], axis=0)))
print("product of distances from z=1 to the 7 roots:", np.prod(np.abs(1 - roots)))

print("== 2-5. the 1 kHz demo array (N = 8, d = 17.15 cm)")
lam = c / 1000; d = lam / 2; L = N * d
print("lambda", lam, "d", d, "L", L, "far field 2L^2/lam", 2 * L**2 / lam)
print("first null deg", np.degrees(np.arcsin(lam / L)), "beams on the arc 2L/lam", 2 * L / lam)
print("ghost at 3 kHz deg", np.degrees(np.arcsin((c / 3000) / d)))
kd100 = 2 * np.pi * 100 / c * d
print("100 Hz arc half-width deg", np.degrees(kd100),
      "endfire vs peak dB", 20 * np.log10(abs(AF(np.ones(N), [kd100]))[0] / N))
print("steer 30 deg: delay per speaker ms", d * 0.5 / c * 1e3)
lam_, R_, s_ = 1.0, None, 2.92
for R in [3, 10, 30]:
    th = np.linspace(0, np.pi / 2, 200001); x = R * np.sin(th); y = R * np.cos(th)
    r1 = np.hypot(x - s_ / 2, y); r2 = np.hypot(x + s_ / 2, y)
    i = np.argmin(abs(r2 - r1 - 0.5))
    p = abs(np.exp(2j * np.pi * r1) / r1 + np.exp(2j * np.pi * r2) / r2)
    print(f"two speakers 2.92 lam apart, dark river at {R} lam: {20*np.log10(p[i]*R/2):.1f} dB")

print("== 6. D on a line")
for fr in [100, 250, 500, 1000, 2000, 3000]:
    print(f"  {fr} Hz: D = {D_line(np.ones(N), 2*np.pi*fr/c*d):.3f}")
u0 = 0.5; print("  1 kHz steered 30 deg: D =", round(D_line(np.exp(-1j * idx * np.pi * u0), np.pi, u0), 3))

print("== 7. superdirective at 250 Hz (kd = pi/4)")
kd = np.pi / 4
G = np.sinc(kd * (idx[:, None] - idx[None, :]) / np.pi)
wo = np.linalg.solve(G, np.ones(N)); wo = wo / wo.sum() * N
psi = np.linspace(-np.pi, np.pi, 40001); A = np.abs(AF(wo, psi)); vis = np.abs(psi) <= kd
print("  D uniform", round(D_line(np.ones(N), kd), 2), "D max", round(D_line(wo, kd), 2))
print("  weights", np.round(wo, 0))
print("  root angles deg", np.round(np.sort(np.degrees(np.angle(np.roots(wo[::-1])))), 1),
      "|z|", np.round(np.abs(np.roots(wo[::-1])), 4))
print("  blaze off the arc over the arc's max, dB", 20 * np.log10(A[~vis].max() / A[vis].max()))
print("  hiss vs uniform (sum|w|^2 / 8 at the same peak), dB", 10 * np.log10(np.sum(wo**2) / N))
rng = np.random.default_rng(0)
Ds = [D_line(wo * (1 + 0.01 * rng.standard_normal(N)), kd, M=40001) for _ in range(300)]
print("  1% gain errors: median D", np.median(Ds))
q = np.round(wo / abs(wo).max() * 127); print("  8-bit weights: D", D_line(q, kd))
print("  headband (d = 2.14 cm) at 1 kHz: arc half-width deg", np.degrees(2*np.pi*1000/c*0.0214),
      "2L/lam", 2 * 8 * 0.0214 / lam)

print("== 9. robust nulls under 5% / 3 deg errors")
n2 = idx - 3.5
g = np.linspace(-1, 1, 801); U, V = np.meshgrid(g, g, indexing="ij")


def windings(W):
    Ex = np.exp(1j * np.pi * np.multiply.outer(U, n2)); Ey = np.exp(1j * np.pi * np.multiply.outer(V, n2))
    ph = np.angle(np.einsum("...i,ij,...j->...", Ex, W, Ey))
    dp = lambda a, b: np.angle(np.exp(1j * (b - a)))
    w = (dp(ph[:-1, :-1], ph[1:, :-1]) + dp(ph[1:, :-1], ph[1:, 1:]) + dp(ph[1:, 1:], ph[:-1, 1:])
         + dp(ph[:-1, 1:], ph[:-1, :-1])) / (2 * np.pi)
    return np.rint(w).astype(int)


rng = np.random.default_rng(3)
for t in range(3):
    W = (1 + 0.05 * rng.standard_normal((8, 8))) * np.exp(1j * np.radians(3) * rng.standard_normal((8, 8)))
    w = windings(W); print(f"  jittered 8x8, whole cell: +{(w>0).sum()} / -{(w<0).sum()} whirls")
r = [-.75, -.5, -.25, .25, .5, .75]; print("  crossings in the cell 49; inside the disc", sum(a*a+b*b <= 1 for a in r for b in r))
u = np.linspace(0.15, 0.35, 20001); deps = []
rng = np.random.default_rng(7)
for t in range(500):
    w = (1 + 0.05 * rng.standard_normal(N)) * np.exp(1j * np.radians(3) * rng.standard_normal(N))
    deps.append(20 * np.log10((np.abs(np.exp(1j * np.pi * np.outer(u, n2)) @ w) / abs(w.sum())).min()))
print("  line null fills to (median, 10-90%) dB", np.median(deps), np.percentile(deps, [10, 90]))
ds = []
uc = (U[:-1, :-1] + U[1:, 1:]) / 2; vc = (V[:-1, :-1] + V[1:, 1:]) / 2
for t in range(100):
    W = (1 + 0.05 * rng.standard_normal((8, 8))) * np.exp(1j * np.radians(3) * rng.standard_normal((8, 8)))
    m = windings(W) != 0
    ds.append(np.hypot(uc[m] - .25, vc[m] - .25).min())
print("  sheet: nearest exact zero to the old crossing (0.25, 0.25), median shift in u,v",
      np.median(ds), "~deg", np.degrees(np.median(ds)))

print("== 10-12. 3-D directivity (sphere quadrature)")
th = np.linspace(0, np.pi, 721); ph = np.linspace(0, 2 * np.pi, 1440, endpoint=False)
T, P = np.meshgrid(th, ph, indexing="ij")
dirs = np.stack([np.sin(T) * np.cos(P), np.sin(T) * np.sin(P), np.cos(T)], -1)
wts = np.sin(T) * (th[1] - th[0]) * (2 * np.pi / len(ph))


def D3(pos, k, look):
    pos = np.asarray(pos, float); w = np.exp(-1j * k * pos @ look)
    p = np.abs(np.exp(1j * k * np.tensordot(dirs, pos, axes=([2], [1]))) @ w) ** 2
    return 4 * np.pi * np.abs(np.exp(1j * k * pos @ look) @ w) ** 2 / np.sum(p * wts)


k = 2 * np.pi; h = 0.5; zz = np.array([0, 0, 1.0])
sheet = lambda n: [(i * h, j * h, 0) for i in range(n) for j in range(n)]
print("  4x4", round(D3(sheet(4), k, zz), 2), " 8x8", round(D3(sheet(8), k, zz), 2), " (pi/2)*64", round(np.pi / 2 * 64, 1))
for t in [30, 60]:
    look = np.array([np.sin(np.radians(t)), 0, np.cos(np.radians(t))])
    print(f"  8x8 steered {t}: {D3(sheet(8), k, look):.1f}  vs (pi/2)N cos = {np.pi/2*64*np.cos(np.radians(t)):.1f}")
print("  cube 4x4x4", round(D3([(i*h, j*h, l*h) for i in range(4) for j in range(4) for l in range(4)], k, zz), 2))
print("  line of 64", round(D3([(i * h, 0, 0) for i in range(64)], k, zz), 2))
uu = np.linspace(0, 0.3, 300001); a = np.abs(np.exp(1j * np.pi * np.outer(uu, n2)).sum(1)) ** 2 / 64
print("  8x8 half-power width deg", 2 * np.degrees(np.arcsin(uu[np.argmin(abs(a - 0.5))])))
print("  hemisphere / period cell", 2 * np.pi / 4, " corners outside disc", 1 - np.pi / 4)
kh = 2 * np.pi * 1000 / c
row = [(i * 0.0214, 0, 0) for i in range(8)]
ring = [(0.09 * np.cos(2 * np.pi * i / 8), 0.09 * np.sin(2 * np.pi * i / 8), 0) for i in range(8)]
print("  1 kHz: row broadside", round(D3(row, kh, np.array([0, 1.0, 0])), 2), "endfire",
      round(D3(row, kh, np.array([1.0, 0, 0])), 2), "ring in-plane", round(D3(ring, kh, np.array([1.0, 0, 0])), 2))
a = 0.0875
print("  open head-sized ball omni deaf at c/(2a) =", c / (2 * a), "Hz")
M = 32; i = np.arange(M) + 0.5; tt = np.arccos(1 - 2 * i / M); pp = np.pi * (1 + 5**0.5) * i
Pb = a * np.stack([np.sin(tt) * np.cos(pp), np.sin(tt) * np.sin(pp), np.cos(tt)], 1)
for fr in [1000, 1960]:
    kk = 2 * np.pi * fr / c
    print(f"  32 open mics, mean arrow at {fr} Hz: {abs(np.mean(np.exp(1j*kk*Pb@np.array([1,0,0.])))):.3f}"
          f"  sin(ka)/ka = {np.sin(kk*a)/(kk*a):.3f}")
x = np.linspace(0.05, 20, 4000); h0 = lambda t: (np.sin(t) - 1j * np.cos(t)) / t; e = 1e-6
rigid = np.abs(1j / (x**2 * (h0(x + e) - h0(x - e)) / (2 * e)))
print("  rigid omni |b0| min over ka 0.05-20:", rigid.min(), " equals 1/sqrt(1+x^2):", np.allclose(rigid, 1 / np.sqrt(1 + x**2), rtol=1e-4))

print("== 12b. ring of the head's radius: open (J0) vs on a rigid sphere (equator mean)")
from math import factorial
f = np.linspace(50, 8000, 8000); x = 2 * np.pi * f / c * a
hh = [-1j * np.exp(1j * x) / x, -np.exp(1j * x) * (x + 1j) / x**2]
for nn in range(1, 41):
    hh.append((2 * nn + 1) / x * hh[nn] - hh[nn - 1])
tot = 0
for nn in range(41):
    hp = hh[nn - 1] - (nn + 1) / x * hh[nn] if nn > 0 else -hh[1]
    p0 = 0.0 if nn % 2 else (-1) ** (nn // 2) * factorial(nn) / (2**nn * factorial(nn // 2) ** 2)
    tot = tot + (2 * nn + 1) * (1j**nn) * (1j / (x**2 * hp)) * p0**2
print("  rigid-head ring plain channel: min", np.abs(tot).min(), "(50 Hz-8 kHz)")
phis = np.linspace(0, 2 * np.pi, 2000, endpoint=False)
J0 = np.array([abs(np.mean(np.exp(1j * kk * a * np.cos(phis)))) for kk in 2 * np.pi * f / c])
print("  open ring, same radius, first deaf at", f[np.argmax(J0 < 1e-2)], "Hz")
