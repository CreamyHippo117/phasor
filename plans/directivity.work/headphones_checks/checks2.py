"""Line arrays, endfire vs broadside, nulls, steering, mismatch, own voice."""
import itertools
import sys

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from arrays import coherence, db, design, geoms, metrics, steer  # noqa: E402

c = 343.0


def line(N, L, axis):
    x = np.linspace(-L / 2, L / 2, N)
    pos = np.zeros((N, 3))
    pos[:, axis] = x
    return pos


front = np.array([1.0, 0, 0])

print("== 8-mic line, 17 cm, broadside (line along y), delay-and-sum ==")
for L in (0.17, 0.18, 0.20):
    pos = line(8, L, 1)
    out = []
    for f in (1000, 2000, 4000, 8000):
        k = 2 * np.pi * f / c
        a0 = steer(pos, front, k, False)
        G = coherence(pos, k, False)
        D, _ = metrics(a0, a0, G)
        Dm, Wm = metrics(design(a0, G), a0, G)
        out.append(f"{f}Hz D={D:.2f} ({db(D):.1f} dB) [2L/lam={2*L*f/c:.2f}] unreg WNG={db(Wm):.0f} dB")
    print(f"L={L}: " + "; ".join(out))

print("\n== continuous line exact D vs 2L/lambda (broadside) ==")
u = np.linspace(-1, 1, 200001)
for L in (0.18, 0.20):
    for f in (500, 1000, 2000, 4000, 8000):
        kL = 2 * np.pi * f / c * L
        af = np.sinc(kL * u / 2 / np.pi) ** 2
        D = 2 / np.trapezoid(af, u)
        print(f"L={L} f={f}: exact D={D:.2f}, 2L/lam={2*L*f/c:.2f}")

print("\n== endfire vs broadside, same 15 cm, 8 mics (free field) ==")
pos_e = line(8, 0.15, 0)
pos_b = line(8, 0.15, 1)
for f in (500, 1000, 2000, 4000):
    k = 2 * np.pi * f / c
    row = []
    for name, pos in (("endfire", pos_e), ("broadside", pos_b)):
        a0 = steer(pos, front, k, False)
        G = coherence(pos, k, False)
        das = db(metrics(a0, a0, G)[0])
        d0 = db(metrics(design(a0, G, 0), a0, G)[0])
        d10 = db(metrics(design(a0, G, -10), a0, G)[0])
        Dm, Wm = metrics(design(a0, G), a0, G)
        row.append(f"{name}: DAS {das:.1f}, WNG>=0 {d0:.1f}, WNG>=-10 {d10:.1f}, max {db(Dm):.1f} (WNG {db(Wm):.0f})")
    print(f"{f} Hz  " + " | ".join(row) + f"  [4L/lam={4*0.15*f/c:.2f} -> {db(4*0.15*f/c):.1f} dB]")

print("\n== ordinary endfire delay-and-sum D at d = lam/4 and lam/2 ==")
for N in (2, 4, 8):
    for frac in (0.25, 0.5):
        f = 1000.0
        lam = c / f
        pos = line(N, (N - 1) * frac * lam, 0)
        k = 2 * np.pi / lam
        a0 = steer(pos, front, k, False)
        D = metrics(a0, a0, coherence(pos, k, False))[0]
        print(f"N={N} d={frac}lam: D={D:.2f}")

print("\n== superdirective limit N^2 for endfire, kd -> 0 ==")
for N in (2, 3, 4):
    pos = line(N, 0.002 * (N - 1), 0)
    k = 2 * np.pi * 500 / c
    a0 = steer(pos, front, k, False)
    G = coherence(pos, k, False)
    Dm, Wm = metrics(design(a0, G), a0, G)
    print(f"N={N}: D_max={Dm:.2f} ({db(Dm):.1f} dB), N^2={N*N}, WNG={db(Wm):.0f} dB")

print("\n== uniform N-element broadside first null: sin = lam/(N d) vs lam/L ==")
for N, L in ((8, 0.18), (2, 0.18), (8, 0.20), (2, 0.20)):
    d = L / (N - 1)
    for f in (1000, 2000, 8000):
        lam = c / f
        s1 = lam / (N * d)
        s2 = lam / L
        th1 = np.degrees(np.arcsin(s1)) if s1 <= 1 else float("nan")
        th2 = np.degrees(np.arcsin(s2)) if s2 <= 1 else float("nan")
        print(f"N={N} L={L} f={f}: exact first null {th1:.1f} deg, lam/L estimate {th2:.1f} deg;"
              f" first null exists above {c/(N*d):.0f} Hz")

print("\n== Golomb check 0,1,4,6 ==")
m = [0, 1, 4, 6]
diffs = sorted(b - a for a, b in itertools.combinations(m, 2))
print(diffs, "distinct:", len(set(diffs)) == len(diffs))

print("\n== steering a small array off its axis (rigid sphere, WNG >= -10 dB) ==")
for name in ("cup endfire pair 2 cm", "4 mics: 2 per cup"):
    pos = geoms[name]
    for f in (500, 1000, 2000, 4000):
        k = 2 * np.pi * f / c
        G = coherence(pos, k, True)
        row = []
        for deg in (0, 45, 90, 180):
            t = np.radians(deg)
            s = np.array([np.cos(t), np.sin(t), 0])  # 90 = left, the side of the first cup
            a0 = steer(pos, s, k, True)
            row.append(f"{deg:3d}deg {db(metrics(design(a0, G, -10), a0, G)[0]):4.1f}")
        print(f"{name:24s} {f:5d} Hz: " + ", ".join(row))

print("\n== cardioid pair: mismatch vs front-to-back ratio (free field, Monte Carlo) ==")
rng = np.random.default_rng(1)
for d, f in ((0.012, 500), (0.02, 500), (0.02, 250), (0.02, 1000), (0.01, 500)):
    k = 2 * np.pi * f / c
    tau = d / c
    w_ideal = np.array([1, -np.exp(1j * 2 * np.pi * f * tau)])  # front mic minus delayed rear
    pos = np.array([[d / 2, 0, 0], [-d / 2, 0, 0]])
    a_f = steer(pos, front, k, False)
    a_b = steer(pos, -front, k, False)
    G = coherence(pos, k, False)
    wng = metrics(w_ideal.conj(), a_f, G)[1]
    for label, gdb, ph, dt in (("0.5 dB gain", 0.5, 0, 0), ("1 dB gain", 1.0, 0, 0), ("2 deg phase", 0, 2, 0), ("3 us delay", 0, 0, 3e-6)):
        g = 10 ** (gdb / 20) * np.exp(1j * np.radians(ph)) * np.exp(1j * 2 * np.pi * f * dt)
        # error on the rear mic's response
        err = np.array([1, g])
        resp = lambda a: abs(np.vdot(w_ideal.conj(), err * a))
        fb = 20 * np.log10(resp(a_f) / max(resp(a_b), 1e-12))
        D = abs(np.vdot(w_ideal.conj(), err * a_f)) ** 2 / np.real(
            np.vdot(w_ideal.conj(), (np.outer(err, err.conj()) * G) @ w_ideal.conj()))
        print(f"d={d*1000:.0f}mm f={f}: {label:12s} front/back {fb:5.1f} dB, DI {db(D):4.1f} dB (ideal 4.8)")
    # random errors, sigma 0.5 dB / 3 deg: average rear leakage vs sigma^2/WNG rule
    sg, sp = 0.5, 3.0
    sig2 = (np.log(10) / 20 * sg) ** 2 + np.radians(sp) ** 2
    leak = []
    for _ in range(4000):
        e = 10 ** (rng.normal(0, sg, 2) / 20) * np.exp(1j * np.radians(rng.normal(0, sp, 2)))
        leak.append(abs(np.vdot(w_ideal.conj(), e * a_b)) ** 2 / abs(np.vdot(w_ideal.conj(), a_f)) ** 2)
    print(f"   random 0.5 dB/3 deg per mic: mean rear leakage {db(np.mean(leak)):.1f} dB rel. front;"
          f" rule sigma^2/WNG = {db(sig2 / wng):.1f} dB (WNG {db(wng):.1f} dB)")
print("phase 2 deg at 500 Hz in time:", 2 / 360 / 500 * 1e6, "us; cardioid internal delay 12 mm:", 0.012 / c * 1e6, "us")
print("kd at 500 Hz, 12 mm:", 2 * np.pi * 500 / c * 0.012, "rad =", np.degrees(2 * np.pi * 500 / c * 0.012), "deg")

print("\n== own voice: cardioid pair (2 cm, along x) response to a near point source vs a far frontal source ==")
cup = np.array([[0.01, 0.1075, 0], [-0.01, 0.1075, 0]])
mouth = np.array([0.08, 0.0, -0.08])
for f in (200, 500, 1000, 2000):
    k = 2 * np.pi * f / c
    w = np.array([1, -np.exp(1j * k * 0.02)])  # rear delayed by d/c, front-facing cardioid
    r = np.linalg.norm(cup - mouth, axis=1)
    # e^{-iwt}: a delay tau multiplies by e^{+i w tau}; a point source gives e^{ikr}/r (matches steer())
    a_m = np.exp(1j * k * (r - r.mean())) * (r.mean() / r)
    a_p = steer(cup, (mouth - cup.mean(0)) / np.linalg.norm(mouth - cup.mean(0)), k, False)
    a_f = steer(cup, front, k, False)
    om = abs(np.vdot(w.conj(), a_m)) / abs(np.vdot(w.conj(), a_f))
    op = abs(np.vdot(w.conj(), a_p)) / abs(np.vdot(w.conj(), a_f))
    print(f"{f} Hz: mouth (near, r={r.mean()*100:.1f} cm, level diff {20*np.log10(r.max()/r.min()):.1f} dB) {20*np.log10(om):+.1f} dB;"
          f" same direction as a plane wave {20*np.log10(op):+.1f} dB (re frontal plane wave)")
