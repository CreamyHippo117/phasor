"""Closed-form and small numeric checks for headphones.md (free field)."""
import numpy as np

c = 343.0
db = lambda x: 10 * np.log10(x)
k = lambda f: 2 * np.pi * f / c

print("== (ka+1)^2 ceilings ==")
for a in (0.09, 0.04):
    for f in (250, 500, 1000, 2000, 4000, 8000):
        ka = k(f) * a
        print(f"a={a*100:.0f}cm f={f} ka={ka:.2f} D={(ka+1)**2:.2f} DI={db((ka+1)**2):.1f} dB")

print("\n== cross-head pair, broadside, D = 2/(1+sinc(kd)) ==")
for d in (0.175, 0.18):
    for f in (250, 500, 1000, 1500, 2000, 4000):
        kd = k(f) * d
        D = 2 / (1 + np.sin(kd) / kd)
        print(f"d={d} f={f} kd={kd:.2f} D={D:.2f} ({db(D):.1f} dB)  2L/lam={2*d*f/c:.2f}")
    print(f"  c/(2d)={c/(2*d):.0f} Hz (lam/2=d), c/d={c/d:.0f} Hz (lam=d)")

print("\n== first-order pair, delay-and-subtract, closed forms ==")
# pattern a + (1-a) cos(theta); D = 1/(a^2 + (1-a)^2/3)
for name, a in (("omni", 1), ("cardioid", 0.5), ("supercardioid", 0.366), ("hypercardioid", 0.25), ("dipole", 0)):
    D = 1 / (a**2 + (1 - a) ** 2 / 3)
    print(f"{name:14s} a={a:.3f} D={D:.2f} DI={db(D):.2f} dB")

print("\n== cardioid on-axis signal |2 sin kd| (vs one mic) and noise gain 1/(2 sin^2 kd) ==")
for d in (0.01, 0.012, 0.015, 0.02, 0.03):
    for f in (200, 250, 500, 1000, 2000):
        kd = k(f) * d
        sig = 2 * np.sin(kd)
        ng = 1 / (2 * np.sin(kd) ** 2)
        # hypercardioid exact WNG for 2 mics with pattern target, compute numerically
        print(f"d={d*1000:.0f}mm f={f} kd={kd:.3f} signal={20*np.log10(sig):+.1f} dB  noise gain (cardioid)={db(ng):+.1f} dB")
    print(f"  cardioid first on-axis notch c/(2d)={c/(2*d):.0f} Hz")


def pair_wng(f, d, a):
    """Exact 2-mic weights reproducing a + (1-a)cos at two angles (0, pi/2) ... use LS fit over angles."""
    th = np.linspace(0, np.pi, 181)
    x = np.array([-d / 2, d / 2])
    A = np.exp(1j * k(f) * np.outer(np.cos(th), x))  # steering for source at angle th (from +x)
    target = a + (1 - a) * np.cos(th)
    w, *_ = np.linalg.lstsq(A, target.astype(complex), rcond=None)
    resp0 = A[0] @ w
    return abs(resp0) ** 2 / np.sum(abs(w) ** 2)


print("\n== exact WNG of two-mic first-order patterns (LS fit, normalised on-axis 1) ==")
for d in (0.012, 0.02):
    for f in (250, 500, 1000, 2000):
        kd = k(f) * d
        out = []
        for name, a in (("card", 0.5), ("hyper", 0.25)):
            out.append(f"{name} {db(pair_wng(f, d, a)):+.1f}")
        approx_h = db(kd**2 / (2 * 0.75**2))
        print(f"d={d*1000:.0f}mm f={f}: WNG " + ", ".join(out) + f"  (hyper small-kd formula {approx_h:+.1f})")

print("\n== fall-back frequency: where WNG hits a floor ==")
for d in (0.01, 0.015, 0.02, 0.03):
    for floor in (-10, -15, -20):
        g = 10 ** (floor / 10)
        kd_c = np.arcsin(np.sqrt(g / 2))  # cardioid: 2 sin^2 kd = g
        kd_h = np.sqrt(g * 2 * 0.75**2)  # hyper: kd^2/(2*0.5625) = g
        print(f"d={d*1000:.0f}mm floor {floor} dB: cardioid ok above {kd_c*c/(2*np.pi*d):.0f} Hz, hyper above {kd_h*c/(2*np.pi*d):.0f} Hz")

print("\n== spatial Nyquist c/(2d) ==")
for d in (0.012, 0.015, 0.02, 0.0214, 0.025, 0.0257, 0.03, 0.043, 0.05, 0.07, 0.08, 0.09, 0.175, 0.18):
    print(f"d={d*100:.2f}cm  c/(2d)={c/(2*d):.0f} Hz   c/d={c/d:.0f} Hz")
print("lam/2 at 8k:", c / 8000 / 2 * 100, "cm; at 10k:", c / 10000 / 2 * 100, "cm; at 4k:", c / 4000 / 2 * 100)

print("\n== head ka=1 frequency ==")
for a in (0.0875, 0.09):
    print(f"a={a}: f(ka=1)={c/(2*np.pi*a):.0f} Hz")

print("\n== far-field distance 2L^2/lambda ==")
for L in (0.02, 0.10, 0.15, 0.18, 0.20):
    print(f"L={L}: " + ", ".join(f"{f}Hz {2*L**2*f/c:.2f} m" for f in (1000, 2000, 4000, 8000)))

print("\n== delay quantisation ==")
for fs in (16000, 48000):
    print(f"fs={fs}: one sample = {c/fs*1000:.2f} mm; 2cm = {0.02/(c/fs):.2f} samples")

print("\n== latency comb: notch spacing and ripple ==")
for lat in (0.001, 0.002, 0.005, 0.010):
    print(f"latency {lat*1000:.0f} ms: notches every {1/lat:.0f} Hz")
for leak_db in (-6, -10, -20, -30):
    g = 10 ** (leak_db / 20)
    print(f"leak {leak_db} dB: peak-to-notch ripple {20*np.log10((1+g)/(1-g)):.1f} dB")
for N, fs in ((128, 16000), (256, 16000), (64, 16000), (32, 48000), (128, 48000)):
    print(f"frame {N} @ {fs}: {N/fs*1000:.1f} ms")

print("\n== MEMS EIN = 94 - SNR ==")
for snr in (60, 65, 70, 74):
    print(f"SNR {snr} dB(A) -> EIN {94-snr} dB(A) SPL")

print("\n== ITD ==")
a = 0.0875
print("Woodworth max ITD (a/c)(pi/2+1) =", a / c * (np.pi / 2 + 1) * 1e6, "us")
print("free-field 17.5 cm d/c =", 0.175 / c * 1e6, "us; 18cm", 0.18 / c * 1e6)

print("\n== critical distance scales sqrt(D) ==")
print("6 dB D -> r_c x", np.sqrt(10 ** 0.6))

print("\n== array gain, max order ==")
print("4 mics uncorrelated:", db(4), "; 8 mics lam/2 broadside:", db(8), "; 2nd order 9:", db(9), "; 1st order 4:", db(4))
