"""Checks for weaves/senses.md (NumPy). Run: uv run python plans/spirograph-fta.work/weaves/senses_checks.py"""
import numpy as np

A = [1, 0, 0, 3, 0, 1]  # z^5 + 3z^2 + 1, highest power first


def pen(c, R, N=1 << 14, center=0):
    t = np.arange(N) * 2 * np.pi / N
    return t, np.polyval(c, center + R * np.exp(1j * t))


def wind(w):
    return int(np.round((np.sum(np.angle(w[1:] / w[:-1])) + np.angle(w[0] / w[-1])) / (2 * np.pi)))


def note(c, R, center=0):
    """The pin's note u = p/|p| (the needle). Power per harmonic of the complex signal."""
    t, w = pen(c, R, center=center)
    u = w / abs(w)
    P = abs(np.fft.fft(u) / len(u)) ** 2
    return wind(w), P


print("[1] A: power of the pin's note at harmonics 0, 2, 4, 5 (complex signal; sums to 1)")
for R in [0.3, 0.4, 0.5, 0.56, 0.58, 0.7, 1.0, 1.2, 1.38, 1.45, 1.5, 1.6, 2.0, 3.0]:
    W, P = note(A, R)
    k = np.fft.fftfreq(len(P), 1 / len(P))
    print(f"  R={R:4}: count {W}  centroid {np.sum(k * P):.3f}  P0,P2,P4,P5 = {[round(float(P[j]), 3) for j in (0, 2, 4, 5)]}")

print("[1b] mono speaker (Re u): share of AC power in the top partials")
for R in [1.0, 1.45, 3.0]:
    t, w = pen(A, R)
    r = np.real(w / abs(w))
    Pr = abs(np.fft.rfft(r) / len(r)) ** 2
    Pr[1:] *= 2
    ac = Pr[1:].sum()
    top = np.argsort(Pr[1:])[::-1][:3] + 1
    print(f"  R={R}: partials {list(map(int, top))} shares {[round(float(Pr[h] / ac), 2) for h in top]}")

print("[1c] bugle-style quintics: purity of the count's harmonic at geometric midpoints between zero radii")
for ratio in [1.45, 2, 3, 4, 6]:
    radii = [ratio ** (k - 2) for k in range(5)]
    c = np.poly([r * np.exp(1j * k * 2.39996) for k, r in enumerate(radii)])
    mids = [radii[0] / ratio**0.5] + [(radii[k] * radii[k + 1]) ** 0.5 for k in range(4)] + [radii[-1] * ratio**0.5]
    print(f"  spacing x{ratio}: " + ", ".join(f"{W}:{P[W % len(P)]:.2f}" for W, P in (note(c, R) for R in mids)))

print("[2] A: ticks on the positive real ray (t as a fraction of the lap; + anticlockwise, - clockwise)")
for R in [0.3, 0.56, 0.6, 1.0, 1.1, 1.2, 1.38, 1.42, 1.5, 1.52, 3.0]:
    t, w = pen(A, R, 1 << 16)
    im, re = w.imag, w.real
    ticks = {}
    for i in range(len(w)):
        j = (i + 1) % len(w)
        if im[i] == 0 and re[i] > 0:
            ticks[float(round(t[i] / (2 * np.pi), 4))] = "+" if im[j] > im[i - 1] else "-"
        elif im[i] * im[j] < 0:
            f = im[i] / (im[i] - im[j])
            if re[i] + f * (re[j] - re[i]) > 0:
                ticks[float(round(((t[i] + f * 2 * np.pi / len(t)) / (2 * np.pi)) % 1, 4))] = "+" if im[j] > im[i] else "-"
    s = sorted(ticks.items())
    net = sum(1 if v == "+" else -1 for _, v in s)
    print(f"  R={R}: count {wind(w)}, net ticks {net}, p(-R)={np.polyval(A, -R):+.3f}, ticks {s}")

print("[3] metal detector: the pin's note on small circles")
D = np.poly([1, 1, -2])  # (z-1)^2 (z+2)
for name, c, r, z0 in [
    ("A, r=0.05 round root 0.7727+1.1858i", A, 0.05, 0.7727 + 1.1858j),
    ("A, r=0.05 round 0.4 (no root)", A, 0.05, 0.4),
    ("A, r=0.1 round root -0.018+0.5748i", A, 0.1, -0.0180 + 0.5748j),
    ("(z-1)^2(z+2), r=0.2 round 1 (double)", D, 0.2, 1),
    ("(z-1)^2(z+2), r=0.2 round -2 (simple)", D, 0.2, -2),
    ("A, r=0.7 round 0 (the twins)", A, 0.7, 0),
]:
    W, P = note(c, r, z0)
    print(f"  {name}: count {W}, power at harmonic {W}: {P[W % len(P)]:.3f}")


def sqwind(c, x0, y0, s, N=4000):
    tt = np.linspace(0, 1, N, endpoint=False)
    corners = [(x0, y0), (x0 + s, y0), (x0 + s, y0 + s), (x0, y0 + s), (x0, y0)]
    z = np.concatenate([(a[0] + (b[0] - a[0]) * tt) + 1j * (a[1] + (b[1] - a[1]) * tt) for a, b in zip(corners, corners[1:])])
    return wind(np.polyval(c, z))


x0 = y0 = -1.97
s = 4
print("  quadtree: parent", sqwind(A, x0, y0, s), "children", [sqwind(A, x0 + i * s / 2, y0 + j * s / 2, s / 2) for j in (0, 1) for i in (0, 1)])

print("[7] AM: tremolo depth (max/min of |1 + m e^{it}|) for m and 1/m")
for m in [0.5, 0.9]:
    print(f"  m={m}: {(1 + m) / abs(1 - m):.3f}   m={1 / m:.3f}: {(1 + 1 / m) / abs(1 - 1 / m):.3f}")

print("[8] A at R=3 sampled N times a lap: count from the chord polygon")
for N in [8, 9, 10, 11, 12]:
    t = np.arange(N) * 2 * np.pi / N
    print(f"  N={N}: {wind(np.polyval(A, 3 * np.exp(1j * t)))}  (N=10: each chord is exactly half a turn, a coin toss)")
