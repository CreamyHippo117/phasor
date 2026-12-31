import sys
import numpy as np
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from arrays import coherence, db, metrics, steer
c = 343.0
front = np.array([1.0, 0, 0])
print("== textbook variant: 8 mics, spacing L/8 (aperture N d = 17 cm) ==")
for d in (0.17 / 8, 0.17 / 7):
    pos = np.zeros((8, 3)); pos[:, 1] = np.arange(8) * d
    out = []
    for f in (1000, 4000, 8000):
        k = 2 * np.pi * f / c
        a0 = steer(pos, front, k, False)
        D = metrics(a0, a0, coherence(pos, k, False))[0]
        out.append(f"{f}: D={D:.2f} ({db(D):.1f} dB)")
    print(f"d={d*100:.3f} cm: " + ", ".join(out))
print("== superdirective endfire limit, exact solve with mpmath-free high-precision via small kd series ==")
for N in (2, 3, 4):
    for kd in (0.5, 0.2, 0.1, 0.05):
        x = np.arange(N) * kd  # k*positions
        a0 = np.exp(-1j * x)
        G = np.sinc((x[:, None] - x[None]) / np.pi)
        w = np.linalg.lstsq(G, a0, rcond=1e-15)[0]
        D = abs(np.vdot(w, a0)) ** 2 / np.real(np.vdot(w, G @ w))
        print(f"N={N} kd={kd}: D_max={D:.2f} ({db(D):.1f} dB), cond(G)={np.linalg.cond(G):.1e}")
