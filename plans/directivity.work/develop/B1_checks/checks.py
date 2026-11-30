"""NumPy checks for develop/B1.md (c = 343 m/s)."""
import numpy as np
from scipy.special import j0
c = 343.0
def lam(f): return c / f
f = 1000.0; L1 = lam(f); k = 2*np.pi/L1
print("lambda 1k", L1, "k", k)
# pair 1 m: rivers and fringes
d = 1.0
riv = [np.degrees(np.arcsin((m+.5)*L1/d)) for m in range(3)]
fr = [np.degrees(np.arcsin(m*L1/d)) for m in range(3)]
print("rivers", np.round(riv, 2), "fringes", np.round(fr, 2), "next fringe sin", 3*L1/d)
print("far field pair 2L^2/lam", 2*d**2/L1)
# river depth at R = 10 lam on the m=0 hyperbola (finite distance, 1/r)
for Rl in [3, 10, 30]:
    R = Rl*L1
    th = np.linspace(0, np.radians(25), 200001)
    x, y = R*np.sin(th), R*np.cos(th)
    r1 = np.hypot(x-d/2, y); r2 = np.hypot(x+d/2, y)
    p = np.exp(-1j*k*r1)/r1 + np.exp(-1j*k*r2)/r2
    print(" river depth at", Rl, "lam:", round(20*np.log10(np.abs(p).min()/(2/R)), 1), "dB; lam/4R", L1/(4*R))
# chain identities
def S(psi, N, w=None):
    n = np.arange(N); w = np.ones(N) if w is None else w
    return np.sum(w[:,None]*np.exp(1j*np.outer(n, np.atleast_1d(psi))), axis=0)
N = 8
for m in range(1, 8):
    print(" null m", m, "psi deg", 360*m/N, "|S|", abs(S(2*np.pi*m/N, N)[0]).round(12))
psi = np.linspace(0.01, 2*np.pi-0.01, 1000)
af = np.abs(np.sin(N*psi/2)/np.sin(psi/2)); assert np.allclose(af, np.abs(S(psi, N)))
R = 1/(2*np.sin(psi/2)); assert np.all(np.abs(S(psi, N)) <= 2*R+1e-9)
print("trapped radius at psi=pi", 1/(2*np.sin(np.pi/2)), "at psi=pi/4:", 1/(2*np.sin(np.pi/8)))
# sidelobe N=8
pp = np.linspace(2*np.pi/8, 4*np.pi/8, 100001); sl = np.abs(S(pp, 8)).max()/8
print("sidelobe N=8", sl, 20*np.log10(sl))
# demo row 8 x lam/2
dd = L1/2; Lr = N*dd
print("d", dd, "L", Lr, "first null deg", np.degrees(np.arcsin(L1/Lr)), "far field", 2*Lr**2/L1)
for NN in [16, 32, 128]:
    print(" N", NN, "first null", np.degrees(np.arcsin(1/(NN/2))))
# steering 30 deg
print("steer 30deg: psi0", k*dd*np.sin(np.radians(30)), "tau per element ms", 1e3*dd*np.sin(np.radians(30))/c)
# D for line array via u-average
u = np.linspace(-1, 1, 400001)
def D_line(N, d_over_lam, u0=0.0, w=None):
    kd = 2*np.pi*d_over_lam
    n = np.arange(N); w = np.ones(N) if w is None else w
    P = np.abs(np.exp(1j*kd*np.outer(u-u0, n)) @ w)**2
    return P.max()/np.trapezoid(P, u)*2, np.trapezoid(P, u)/2
for dl in [0.5, 0.25, 1.0]:
    D, m = D_line(8, dl); print("D N=8 d/lam", dl, "D", round(D, 3), "mean |S|^2", round(m, 3))
print("steered 30:", D_line(8, .5, .5)[0], "endfire:", D_line(8, .5, 1.0)[0])
print("neighbour alignment at lam/4", np.sin(np.pi/2)/(np.pi/2))
# flatland: directions uniform on a circle, u = cos phi
ph = np.linspace(0, 2*np.pi, 2000001)[:-1]; uf = np.cos(ph)
Pf = np.abs(np.exp(1j*np.pi*np.outer(uf, np.arange(8))).sum(1))**2
print("flatland N=8 lam/2: mean", Pf.mean(), "D", Pf.max()/Pf.mean(), "J0(pi)", j0(np.pi))
# flatland closed form
mf = 8 + 2*sum((8-m)*j0(m*np.pi) for m in range(1, 8)); print(" closed form mean", mf, 64/mf)
# u density on circle: share of darts in |u|>0.9 (sphere: 10%)
print("circle share |u|>0.9", np.mean(np.abs(uf) > 0.9), "sphere share", 0.1)
# darts Monte Carlo on sphere
rng = np.random.default_rng(1)
ud = rng.uniform(-1, 1, 200000)
Pd = np.abs(np.exp(1j*np.pi*np.outer(ud, np.arange(8))).sum(1))**2
print("darts mean after 200k", Pd.mean(), "after 100:", Pd[:100].mean(), "after 1000:", Pd[:1000].mean())
# check uniform-on-sphere gives uniform u
v = rng.normal(size=(200000, 3)); v /= np.linalg.norm(v, axis=1)[:, None]
print("sphere z share |z|>0.9", np.mean(np.abs(v[:,2]) > 0.9))
# independent sources
ph = rng.uniform(0, 2*np.pi, (200000, 8))
print("independent mean |S|^2", np.mean(np.abs(np.exp(1j*ph).sum(1))**2), "rms", np.sqrt(8))
print("dB: 20log8", 20*np.log10(8), "10log8", 10*np.log10(8))
# area picture: mean of |S|^2 over u equals N -> area under curve over [-1,1] = 2N
# coda: two mics 2 cm, delay-and-subtract (cardioid), endfire
def pair(dm, f, w2):
    kd = 2*np.pi*f/c*dm
    P = np.abs(1 + w2(kd)*np.exp(1j*kd*u))**2
    on = np.abs(1 + w2(kd)*np.exp(1j*kd))**2
    Dv = on/(np.trapezoid(P, u)/2)
    wng = on/(1+np.abs(w2(kd))**2)
    return kd, Dv, wng
for fq in [2000, 1000, 500, 250, 125]:
    kd, Dc, wc = pair(0.02, fq, lambda kd: -np.exp(1j*kd))
    _, Ds, ws = pair(0.02, fq, lambda kd: 1.0+0j)
    print(f"2cm {fq} Hz kd {kd:.4f}: cardioid D {Dc:.3f} hiss-ratio vs 1 mic {10*np.log10(wc):.1f} dB (2sin^2 {10*np.log10(2*np.sin(kd)**2):.1f}); plain pair D {Ds:.3f} {10*np.log10(ws):.1f} dB")
print("cardioid D formula check", [4*np.sin(x)**2/(2-np.sin(2*x)/x) for x in [0.01, 0.3664, np.pi/2]])
# max-D weights: D = a^H G^-1 a ; N^2 ceiling and hiss slope
def maxD(N, kd):
    n = np.arange(N); dn = np.subtract.outer(n, n)*kd
    G = np.sinc(dn/np.pi); a = np.exp(1j*kd*n)  # look endfire
    w = np.linalg.solve(G, a)
    Dv = np.real(a.conj()@w); wng = np.abs(w.conj()@a)**2/np.real(w.conj()@w)
    return Dv, 10*np.log10(wng)
for N_ in [2, 3]:
    for kd in [0.4, 0.2, 0.1, 0.05]:
        print(" maxD N", N_, "kd", kd, maxD(N_, kd))
# quasi-random darts (golden-ratio sequence in u) converge much faster
g = (np.sqrt(5)-1)/2; uq = 2*((np.arange(1, 5001)*g) % 1) - 1
Pq = np.abs(np.exp(1j*np.pi*np.outer(uq, np.arange(8))).sum(1))**2
cm = np.cumsum(Pq)/np.arange(1, 5001)
print("golden darts running mean at 50,200,1000,5000:", cm[[49,199,999,4999]].round(3))
cmr = np.cumsum(Pd)/np.arange(1, len(Pd)+1)
print("random darts running mean at 50,200,1000,5000:", cmr[[49,199,999,4999]].round(3))
for x in [0.3664, 0.0916]:
    print("plain pair D (broadside peak) kd", x, 4/(2+2*np.sin(x)/x))
# river listener: chain of N at psi = pi
print("psi=pi |S| for N=1..8", [round(abs(S(np.pi, n)[0]), 6) for n in range(1, 9)])
# far-field null depth for the 8-row walking listener: first null cone at 20 lam (from TP-M7 -18.2)
