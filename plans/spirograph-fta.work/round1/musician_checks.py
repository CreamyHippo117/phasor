"""Numbers quoted in musician.md. Plain NumPy, a few seconds: python3 musician_checks.py"""
import numpy as np

M = 1 << 15
t = np.arange(M) * 2 * np.pi / M


def pen(c, R):  # c[k] = coefficient of z^k
    return np.polyval(c[::-1], R * np.exp(1j * t))


def wind(c, R):
    p = pen(c, R)
    return int(round(np.angle(np.roll(p, -1) / p).sum() / 2 / np.pi))


def swing(c, R, frac):  # turn of the pin->pen direction around the closest approach
    p = pen(c, R)
    p = np.roll(p, M // 2 - np.argmin(np.abs(p)))
    th = np.unwrap(np.angle(p))
    w = M // frac
    return (th[M // 2 + w] - th[M // 2 - w]) / np.pi


c = np.array([1, 0, 3, 0, 0, 1], complex)  # z^5 + 3z^2 + 1
r = np.abs(np.roots(c[::-1]))
print("zero radii", np.sort(r).round(3))
k = np.fft.fftfreq(M, 1 / M)
for R in [0.3, 0.8, 1.0, 1.2, 1.45, 2, 3]:
    A = np.abs(c) * R ** np.arange(6)
    u = pen(c, R) / np.abs(pen(c, R))
    U = np.abs(np.fft.fft(u) / M) ** 2
    print(f"R={R}: loops={wind(c, R)} arm lengths={A.real.round(3)} "
          f"full-chord centroid={(np.arange(6) * A**2).sum() / (A**2).sum():.2f} "
          f"fuzz centroid={(k * U).sum() / U.sum():.3f} fuzz loudest harmonic={np.argmax(U[:40])} "
          f"tilt={20 * np.log10(R):+.2f} dB/harmonic")

# Jensen: mean of 20log10|p| over the lap, slope per decade of R
Rs = np.exp(np.linspace(np.log(0.2), np.log(4), 400))
m = np.array([np.mean(np.log(np.abs(pen(c, R)))) for R in Rs])
pred = np.array([sum(np.log(max(R, z)) for z in r) for R in Rs])
print("Jensen error", np.abs(m - pred).max())
sl = np.gradient(m, np.log(Rs))
for R in [0.3, 1.0, 1.46, 2.5]:
    print(f"  slope at R={R}: {20 * sl[np.argmin(abs(Rs - R))]:.1f} dB per decade")
env = np.array([max(0, 20 * np.log10(3 * R * R), 100 * np.log10(R)) for R in Rs])
print("Jensen minus loudest-arm line, max dB", (20 * pred / np.log(10) - env).max().round(2))
print("tropical guesses", 3 ** -0.5, 3 ** (1 / 3))

# same arm lengths (same magnitude spectrum), different phases, different loop counts at R=1
amps = np.array([1, 1.3, 1.0, 0.6])
for a in [0, np.pi / 2, np.pi]:
    print(f"phase {a:.2f}: loops", wind(amps * np.exp(1j * np.array([0, a, 0, 2 * a])), 1))

# single-jump (complex) polynomial: the bugle
zs = np.array([0.5, 0.8, 1.15, 1.6, 2.2]) * np.exp(1j * np.array([0.3, 2.1, 4.0, 1.2, 5.3]))
b = np.poly(zs)[::-1]
print("bugle coeffs", b.round(3))
print("bugle loops", [wind(b, R) for R in [0.3, 0.65, 1.0, 1.4, 1.9, 3]])
for R in [1.149, 1.151]:
    print(f"swing over 1/40 lap around closest approach, R={R}: {swing(b, R, 40):+.3f} pi")
c3 = np.poly([1, 1, 1])[::-1]
print("(z-1)^3 swing at R=0.99 / 1.01:", swing(c3, 0.99, 200), swing(c3, 1.01, 200))

# random polynomial: drum roll near R = 1
rng = np.random.default_rng(1)
a = rng.standard_normal(31) + 1j * rng.standard_normal(31)
rr = np.abs(np.roots(a))
print("deg 30 random: zeros with 0.85<|z|<1.15:", ((rr > 0.85) & (rr < 1.15)).sum())

# DC: mean of the pen over a lap is the constant arm; a sound card (AC coupled) removes it
print("mean pen at R=0.3", pen(c, 0.3).mean().round(6), "; loops of p - a0 at R=0.3:",
      wind(c - np.array([1, 0, 0, 0, 0, 0]) + np.array([1e-12, 0, 0, 0, 0, 0]), 0.3))
# stereo: Im p is the Hilbert transform of Re p
p = pen(c, 1.0)
X = np.fft.fft(p.real)
print("Im p = Hilbert(Re p):", np.allclose(np.fft.ifft(-1j * np.sign(k) * X).real, p.imag))
# FIR filter: net phase lag over the band = zeros outside the unit circle
h = np.random.default_rng(3).standard_normal(8)
w = np.linspace(0, 2 * np.pi, 1 << 14, endpoint=False)
ph = np.unwrap(np.angle(np.polyval(h[::-1], np.exp(-1j * w))))
print("FIR lag turns", round(-(ph[-1] - ph[0] + ph[1] - ph[0]) / 2 / np.pi, 6),
      "zeros outside", (np.abs(np.roots(h)) > 1).sum())
# ODE reading: z^5+3z^2+1 as a characteristic polynomial; damped oscillator |root| = w0
print("ODE roots", np.roots([1, 0, 0, 3, 0, 1]).round(3))
print("|roots| of s^2+2*0.3*2s+4:", np.abs(np.roots([1, 1.2, 4])))
print("5th harmonic vs equal temperament, cents:", round(1200 * np.log2(5) - 2800, 1))
