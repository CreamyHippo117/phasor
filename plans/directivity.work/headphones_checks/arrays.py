"""Directivity of headset geometries: free field and rigid-sphere head model.

Convention: plane wave from a source in direction s gives exp(-i k s.r) at r (e^{-i w t}).
Rigid sphere radius A at origin: p(r, s) = sum (2n+1) i^n b_n(kr) P_n(s.rhat),
b_n = j_n(kr) - j_n'(kA)/h_n'(kA) h_n(kr), h_n = j_n + i y_n.
Diffuse coherence (addition theorem): G_ij = sum (2n+1) b_n(kr_i) conj(b_n(kr_j)) P_n(rhat_i.rhat_j).
D = |w^H a0|^2 / (w^H G w); WNG = |w^H a0|^2 / ||w||^2 (relative to one free-field omni).
"""
import numpy as np
from scipy.special import eval_legendre, spherical_jn, spherical_yn

c = 343.0
A = 0.0875
db = lambda x: 10 * np.log10(np.real(x))
FREQS = (250, 500, 1000, 2000, 4000, 8000)


def bn(n, kr, ka, sphere):
    j = spherical_jn(n, kr)
    if not sphere:
        return j
    h = j + 1j * spherical_yn(n, kr)
    jp = spherical_jn(n, ka, derivative=True)
    hp = jp + 1j * spherical_yn(n, ka, derivative=True)
    return j - jp / hp * h


def steer(pos, s, k, sphere):
    """Response of mics at pos (M,3) to a plane wave from a source in direction s (3,).
    The wave travels along -s, so the incident field is exp(-i k s.r) = exp(i k (-s).r)."""
    s = -np.asarray(s, float)
    if not sphere:
        return np.exp(1j * k * pos @ s)
    r = np.linalg.norm(pos, axis=1)
    cosg = (pos / r[:, None]) @ s
    nmax = int(k * r.max()) + 25
    out = np.zeros(len(pos), complex)
    for n in range(nmax):
        out += (2 * n + 1) * 1j**n * bn(n, k * r, k * A, True) * eval_legendre(n, cosg)
    return out


def coherence(pos, k, sphere):
    if not sphere:
        d = np.linalg.norm(pos[:, None] - pos[None], axis=2)
        return np.sinc(k * d / np.pi).astype(complex)
    r = np.linalg.norm(pos, axis=1)
    u = pos / r[:, None]
    cosg = np.clip(u @ u.T, -1, 1)
    nmax = int(k * r.max()) + 25
    G = np.zeros((len(pos), len(pos)), complex)
    for n in range(nmax):
        b = bn(n, k * r, k * A, True)
        G += (2 * n + 1) * np.outer(b, b.conj()) * eval_legendre(n, cosg)
    return G


def metrics(w, a0, G):
    s = abs(np.vdot(w, a0)) ** 2
    return s / np.real(np.vdot(w, G @ w)), s / np.real(np.vdot(w, w))


def design(a0, G, floor_db=None):
    """Superdirective w = (G + mu I)^-1 a0; smallest mu with WNG >= floor."""
    M = len(a0)
    solve = lambda mu: np.linalg.solve(G + mu * np.eye(M), a0)
    if floor_db is None:
        return solve(1e-12 * np.real(np.trace(G)) / M)
    lo, hi = -14, 6
    if db(metrics(solve(10.0**lo), a0, G)[1]) >= floor_db:
        return solve(10.0**lo)
    for _ in range(80):
        mid = (lo + hi) / 2
        if db(metrics(solve(10.0**mid), a0, G)[1]) >= floor_db:
            hi = mid
        else:
            lo = mid
    return solve(10.0**hi)


R = A + 0.02  # earcup shell radius (cups not modelled as scatterers)
geoms = {
    "one cup mic (ear side)": np.array([[0, R, 0]]),
    "cup endfire pair 2 cm": np.array([[0.01, R, 0], [-0.01, R, 0]]),
    "cross-head pair": np.array([[0, R, 0], [0, -R, 0]]),
    "4 mics: 2 per cup": np.array([[0.01, R, 0], [-0.01, R, 0], [0.01, -R, 0], [-0.01, -R, 0]]),
    "headband arc 6 (over top)": np.array(
        [[0, (A + 0.01) * np.cos(t), (A + 0.01) * np.sin(t)] for t in np.radians(np.linspace(20, 160, 6))]
    ),
    "glasses 2x4 (8 cm temples)": np.array(
        [[x, sgn * 0.095, 0.03] for sgn in (1, -1) for x in (0.005, 0.03, 0.055, 0.08)]
    ),
}

front = np.array([1.0, 0, 0])

if __name__ == "__main__":
    # sanity: tiny sphere == free field; single mic on sphere at low f has D ~ 1
    pos = geoms["4 mics: 2 per cup"]
    k = 2 * np.pi * 1000 / c
    Gf = coherence(pos, k, False)
    A_save = A
    A = 1e-5
    Gs = coherence(pos, k, True)
    print("tiny-sphere vs free-field coherence max diff:", np.abs(Gs - Gf).max(),
          " steer diff:", np.abs(steer(pos, front, k, True) - steer(pos, front, k, False)).max())
    A = A_save
    # sanity: Gamma by quadrature equals addition-theorem Gamma on the sphere
    k = 2 * np.pi * 2000 / c
    mu, wmu = np.polynomial.legendre.leggauss(40)
    phis = np.linspace(0, 2 * np.pi, 80, endpoint=False)
    Gq = np.zeros((4, 4), complex)
    for cm, wm in zip(mu, wmu):
        sm = np.sqrt(1 - cm**2)
        for ph in phis:
            s = np.array([sm * np.cos(ph), sm * np.sin(ph), cm])
            a = steer(pos, s, k, True)
            Gq += wm * (2 * np.pi / len(phis)) * np.outer(a, a.conj())
    Gq /= 4 * np.pi
    print("quadrature vs addition-theorem Gamma (sphere, 2 kHz) max diff:", np.abs(Gq - coherence(pos, k, True)).max())

    print("\n== ear on rigid sphere (a=8.75 cm): ILD source at +90 vs ear at -90; DI of a surface point ==")
    for f in FREQS + (1500, 3000):
        k = 2 * np.pi * f / c
        ear = np.array([[0, A, 0]])
        pi = steer(ear, np.array([0, 1.0, 0]), k, True)[0]
        pc = steer(ear, np.array([0, -1.0, 0]), k, True)[0]
        pf = steer(ear, front, k, True)[0]
        G = coherence(ear, k, True)
        print(f"f={f}: ILD(90deg)={20*np.log10(abs(pi)/abs(pc)):5.1f} dB, ipsi gain {20*np.log10(abs(pi)):+.1f} dB,"
              f" front gain {20*np.log10(abs(pf)):+.1f} dB, DI(lateral axis)={db(abs(pi)**2/G[0,0].real):.1f} dB,"
              f" DI toward front={db(abs(pf)**2/G[0,0].real):+.1f} dB")

    for sphere in (False, True):
        print(f"\n== target FRONT, {'RIGID SPHERE head' if sphere else 'FREE FIELD'}; DI dB: DAS | WNG>=0 | WNG>=-10 | unconstrained (its WNG) ==")
        print("geometry".ljust(28) + "".join(f"{f:>26d}" for f in FREQS))
        for name, pos in geoms.items():
            row = name.ljust(28)
            for f in FREQS:
                k = 2 * np.pi * f / c
                a0 = steer(pos, front, k, sphere)
                G = coherence(pos, k, sphere)
                d_das = db(metrics(a0, a0, G)[0])
                d0 = db(metrics(design(a0, G, 0), a0, G)[0])
                d10 = db(metrics(design(a0, G, -10), a0, G)[0])
                Dm, Wm = metrics(design(a0, G), a0, G)
                row += f"  {d_das:4.1f}|{d0:4.1f}|{d10:4.1f}|{db(Dm):4.1f}({db(Wm):+4.0f})"
            print(row)
