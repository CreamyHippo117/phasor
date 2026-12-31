"""Robustness: DI of the 4-mic sphere design with random mic errors (0.5 dB, 3 deg rms per mic)."""
import sys
import numpy as np
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from arrays import coherence, db, design, geoms, steer
c = 343.0
front = np.array([1.0, 0, 0])
rng = np.random.default_rng(0)
pos = geoms["4 mics: 2 per cup"]
for sg, sp in ((0.5, 3.0), (1.0, 5.0)):
    print(f"-- errors {sg} dB / {sp} deg rms per mic --")
    for f in (250, 500, 1000, 2000, 4000):
        k = 2 * np.pi * f / c
        a0 = steer(pos, front, k, True)
        G = coherence(pos, k, True)
        row = []
        for floor in (None, -20, -10, 0):
            w = design(a0, G, floor)
            Ds = []
            for _ in range(500):
                e = 10 ** (rng.normal(0, sg, 4) / 20) * np.exp(1j * np.radians(rng.normal(0, sp, 4)))
                ae = e * a0
                Ge = np.outer(e, e.conj()) * G
                Ds.append(abs(np.vdot(w, ae)) ** 2 / np.real(np.vdot(w, Ge @ w)))
            ideal = abs(np.vdot(w, a0)) ** 2 / np.real(np.vdot(w, G @ w))
            row.append(f"{'none' if floor is None else floor}: {db(ideal):5.1f}->{db(np.median(Ds)):5.1f}")
        print(f"{f:5d} Hz  " + " | ".join(row))
# (ka+1)^2 with the enclosing radius of the cup mics
for f in (500, 1000, 2000, 4000):
    ka = 2 * np.pi * f / c * 0.1075
    print(f"(ka+1)^2, a=10.75 cm, {f} Hz: {db((ka+1)**2):.1f} dB")
