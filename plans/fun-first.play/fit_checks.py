"""Fit-test checks for plans/fun-first.play (step 3 of /scene-play, deep run, 2026-12-31).

Written by the fit tester, independently of the hunters' scripts: every number a surviving
card relies on is recomputed here. Plain NumPy, no scipy (J1 is done by quadrature).
Run:  python3 plans/fun-first.play/fit_checks.py      (about 30-60 s; Langton is the slow part)
"""

import numpy as np

rng = np.random.default_rng(20261231)
C = 343.0  # speed of sound, m/s


def hdr(s):
    print("\n== " + s)


def winding(z):
    """Turns of a closed sampled complex curve z (last point need not repeat the first)."""
    z = np.append(z, z[0])
    return np.sum(np.angle(z[1:] / z[:-1])) / (2 * np.pi)


def j1(x):
    """Bessel J1 by its integral (1/pi) int_0^pi cos(t - x sin t) dt."""
    t = np.linspace(0, np.pi, 4001)
    x = np.atleast_1d(np.asarray(x, float))[:, None]
    return np.trapezoid(np.cos(t - x * np.sin(t)), t, axis=1) / np.pi


# ---------------------------------------------------------------- E1 DFT beams, conga line
hdr("E1 conga line / DFT beams (N=8, half-wavelength spacing, one tone)")
N = 8
n = np.arange(N)
u = np.arange(N) / (N * 0.5)  # sin(theta) of beam m
u = np.where(u > 1, u - 2, u)
W = np.exp(-2j * np.pi * np.outer(n, n) / N)  # row m: beam m weights
A = np.exp(1j * np.pi * np.outer(n, u))  # element n toward beam direction j
X = np.abs(W @ A) / N
print("crosstalk matrix == identity:", np.allclose(X, np.eye(N), atol=1e-12),
      " max off-diagonal %.1e" % (X - np.eye(N)).max())
# the conga line: steps e^{i n psi}; at a null it closes into a polygon
steps = np.exp(1j * n * (2 * np.pi * 3 / N))  # beam 0 heard in beam 3's seat
path = np.cumsum(steps)
print("beam 0 in seat 3: conga line ends at |%.1e| from start (closed 8/3 star)" % abs(path[-1]))

hdr("E1 party map: how much of the floor hears one song 10 dB above the rest")
f = 1000.0
lam = C / f
k = 2 * np.pi / lam
xs = (n - 3.5) * lam / 2
gx, gy = np.meshgrid(np.linspace(-3, 3, 241), np.linspace(0.3, 5.8, 221))
r = np.sqrt((gx[..., None] - xs) ** 2 + gy[..., None] ** 2)  # near field included
G = np.exp(1j * k * r) / r  # element n -> floor point
P = np.abs(G @ W.T) ** 2  # power of each beam at each point
best = P.max(-1)
rest = P.sum(-1) - best
sir = 10 * np.log10(best / rest)
print("floor fraction with one song >= 10 dB over all others: %.0f %%" % (100 * (sir >= 10).mean()))
print("                                  >= 20 dB:             %.1f %%" % (100 * (sir >= 20).mean()))

hdr("E1 phone choir timing tolerance (1/16 period at 1 kHz) and table length")
print("tolerance %.1f us, 8 phones at lambda/2 span %.2f m" % (1e6 / 1000 / 16, 7 * lam / 2))

hdr("E1 ripple tank with eight dippers (capillary-gravity waves)")
sig_rho = 7.3e-5  # surface tension / density of water, m^3/s^2
for fq in (10.0, 20.0, 30.0):
    kq = np.linspace(10, 3000, 200001)
    om = np.sqrt(9.81 * kq + sig_rho * kq**3)
    kf = kq[np.argmin(abs(om - 2 * np.pi * fq))]
    print("%g Hz: wavelength %.1f mm, phase speed %.1f cm/s" % (fq, 2000 * np.pi / kf, 100 * 2 * np.pi * fq / kf))
lw = 0.0119
print("8 dippers at lambda/2 span %.1f cm; far field from about L^2/lambda = %.0f cm"
      % (100 * 7 * lw / 2, 100 * (8 * lw / 2) ** 2 / lw))

# ---------------------------------------------------------------- E15 big sources beam
hdr("E15 ear trumpet: baffled-piston directivity factor Q = (ka)^2 / (1 - J1(2ka)/ka)")


def Q(a, f):
    ka = 2 * np.pi * f / C * a
    return float(ka**2 / (1 - j1(2 * ka)[0] / ka))


for name, a, fs in [("cupped hand d=10 cm", 0.05, (300, 3400, 10000)),
                    ("traffic cone mouth d=70 cm", 0.35, (200, 300, 1000, 4000)),
                    ("earbud d=4 cm", 0.02, (1000, 8000))]:
    print(name, ", ".join("Q(%g Hz)=%.1f (%.1f dB)" % (f, Q(a, f), 10 * np.log10(Q(a, f))) for f in fs))
# check Q by integrating the far-field pattern directly (independent of the closed form)
a, f = 0.35, 1000.0
ka = 2 * np.pi * f / C * a
th = np.linspace(1e-6, np.pi / 2, 20001)
D = (2 * j1(ka * np.sin(th)) / (ka * np.sin(th))) ** 2
Qint = 2 / np.trapezoid(D * np.sin(th), th)  # Q = 4pi / int over hemisphere (front only)
print("cone at 1 kHz by direct pattern integral: Q = %.1f" % Qint)
# beam width of a piston: first null at sin(theta) = 3.83/ka
for f in (300, 1000, 4000):
    ka = 2 * np.pi * f / C * 0.35
    s = 3.8317 / ka
    print("cone first null at %g Hz: %s" % (f, "%.0f deg" % np.degrees(np.arcsin(s)) if s < 1 else "none (no beam)"))

hdr("E1/E15 the head as a two-element array")
d = 0.18
print("ears 18 cm: max ITD %.0f us; d = lambda/2 at %.0f Hz; d/lambda at 1 kHz %.2f, 2 kHz %.2f"
      % (1e6 * d / C, C / (2 * d), d * 1000 / C, d * 2000 / C))

hdr("E15 escalation: small ears can still point, by subtracting (differential pair)")
# two omni mics d apart on the axis; delay the rear one by d/c and subtract -> cardioid
d = 0.015
thg = np.linspace(0, np.pi, 4001)
for f in (200.0, 1000.0, 4000.0):
    kd = 2 * np.pi * f / C * d
    resp = np.abs(1 - np.exp(-1j * kd * (1 + np.cos(thg))))  # front at theta = 0
    pat = (resp / resp.max()) ** 2
    Qd = 2 / np.trapezoid(pat * np.sin(thg), thg)  # full sphere: 4pi / int = 2 / int_0^pi
    print("pair 1.5 cm apart at %g Hz: Q = %.2f (cardioid is 3); on-axis level vs one mic %.1f dB"
          % (f, Qd, 20 * np.log10(resp.max())))
print("Mexican wave: real ~12 m/s; to beam its shout it needs >= 343 m/s, %.0f x faster" % (343 / 12))

# ---------------------------------------------------------------- pendulum wave (E1 x E5)
hdr("Pendulum wave: palindrome, phase ramp, and the lighthouse")
N0, T, NP = 51, 60.0, 15
kk = np.arange(NP)
for t in (7.3, 19.0, 26.1):
    x1 = np.cos(2 * np.pi * (N0 + kk) * t / T)
    x2 = np.cos(2 * np.pi * (N0 + kk) * (T - t) / T)
    v1 = -np.sin(2 * np.pi * (N0 + kk) * t / T)
    v2 = -np.sin(2 * np.pi * (N0 + kk) * (T - t) / T)
    print("t=%.1f: positions equal %s, velocities opposite %s" % (t, np.allclose(x1, x2), np.allclose(v1, -v2)))
print("neighbour phase step at t = T/2, T/3: %.3f, %.3f turns (two rows, three rows)" % (0.5, 1 / 3))
# lighthouse: speakers at lambda/2 play one carrier, phase taken from pendulum k
ts = np.linspace(0, T, 6001)
ramp = 2 * np.pi * ts / T  # neighbour phase difference
for deg in (20.0, -50.0):
    psi = np.pi * np.sin(np.radians(deg))
    af = np.abs(np.exp(1j * np.outer(ramp, np.ones(NP)) * 0 + 1j * np.outer(psi - ramp, kk)).sum(1)) / NP
    peaks = ts[(af > 0.99)]
    print("mic at %+.0f deg hears the beam at t = %s s (one beep per show)"
          % (deg, np.unique(np.round(peaks, 0))))

hdr("CD rainbow = a grating lobe of an unsteered array (track pitch 1.6 um)")
print("first-order angles: " + ", ".join("%d nm %.1f deg" % (w, np.degrees(np.arcsin(w / 1600))) for w in (400, 550, 700)))

hdr("Green-wave jogger (grating lobe in running shoes)")
dL, Tc, v = 200.0, 60.0, 12.5
tau = dL / v
for spd in (12.5, dL / (tau + Tc), 7.0):
    arrive = np.arange(10) * dL / spd
    lag = (arrive - np.arange(10) * tau + 1e-6) % Tc
    print("speed %.2f m/s: arrival lag mod cycle at the 10 lights (s):" % spd, np.round(lag, 1))
print("stadium wave: a lag of 300 deg per seat looks like %.0f deg per seat" % (((300 + 180) % 360) - 180))

# ---------------------------------------------------------------- E2 Nim
hdr("E2 Nim: losing positions are XOR 0; winning moves always 1 or 3 (three piles)")
M = 8
lose = np.zeros((M, M, M), bool)
for s in range(3 * (M - 1) + 1):
    for a in range(M):
        for b in range(M):
            c = s - a - b
            if 0 <= c < M:
                moves = [lose[x, b, c] for x in range(a)] + [lose[a, x, c] for x in range(b)] + \
                        [lose[a, b, x] for x in range(c)]
                lose[a, b, c] = not any(moves)
xor0 = np.array([[[a ^ b ^ c == 0 for c in range(M)] for b in range(M)] for a in range(M)])
print("brute force losing == XOR 0 for piles < 8:", np.array_equal(lose, xor0))
M = 32
cnt = {}
for a in range(M):
    for b in range(M):
        for c in range(M):
            if a ^ b ^ c:
                w = sum(p ^ (a ^ b ^ c) < p for p in (a, b, c))
                cnt[w] = cnt.get(w, 0) + 1
print("piles < 32, number of winning moves -> positions:", dict(sorted(cnt.items())))
print("Nim(3,4,5) positions %d, losing %d" % (4 * 5 * 6, sum(a ^ b ^ c == 0 for a in range(4) for b in range(5) for c in range(6))))
# Kayles Grundy values
G = [0] * 201
for m in range(1, 201):
    opts = set()
    for take in (1, 2):
        for left in range(0, m - take + 1):
            opts.add(G[left] ^ G[m - take - left])
    g = 0
    while g in opts:
        g += 1
    G[m] = g
last_break = max(m for m in range(12, 201) if G[m] != G[m - 12])
print("Kayles G(0..24):", G[:25], " last value off the period-12 pattern at n =", last_break - 12, "(checked to 200)")
# polarisers: half-wave plates at 45 deg between crossed polarisers count parity
H = np.array([1, 0])
hwp = np.array([[0, 1], [1, 0]])  # half-wave plate at 45 deg (up to a global phase)
print("crossed-analyser transmission for 0..4 plates:",
      [float(abs(np.linalg.matrix_power(hwp, m) @ H)[1] ** 2) for m in range(5)])
# the white-light break: cellophane retardance ~ half a wave only at one colour
lamb = np.array([450, 550, 650])
gamma = np.pi * 550 / lamb  # half-wave at 550 nm
print("two sheets, crossed analyser, transmission at 450/550/650 nm:",
      np.round(np.sin(gamma) ** 2, 2), "(not dark: the colours are the break)")
print("billiard-ball computer: error x20 per collision, 1e-9 after 7 collisions -> %.1f" % (1e-9 * 20**7))
print("hallway multiway switching: lamp = XOR of switches (by construction); 3 piles < 16 -> 4 lamps x 3 switches")
print("finger binary nim-sum 4 = middle finger only:", [i for i in range(5) if (4 >> i) & 1] == [2])

# ---------------------------------------------------------------- E3 winding
hdr("E3 football polynomial: winding along the touchline counts players")
Lp, Wp = 105.0, 68.0
home = rng.uniform([2, 2], [Lp - 2, Wp - 2], (11, 2)) @ [1, 1j]
away = rng.uniform([2, 2], [Lp - 2, Wp - 2], (11, 2)) @ [1, 1j]
s = np.linspace(0, 1, 40001)[:-1]
per = 2 * (Lp + Wp)
d_ = s * per
edge = np.where(d_ < Lp, d_, np.where(d_ < Lp + Wp, Lp + 1j * (d_ - Lp),
                np.where(d_ < 2 * Lp + Wp, (2 * Lp + Wp - d_) + 1j * Wp, 1j * (per - d_))))


def turns(zeros, poles=()):
    # sum the turns of each pointing arm (stable even though |f| ~ 1e40)
    return sum(winding(edge - z) for z in zeros) - sum(winding(edge - p) for p in poles)


allp = np.concatenate([home, away])
print("22 players: %.3f turns; red card (one walks off): %.3f; home zeros / away poles: %.3f"
      % (turns(allp), turns(allp[1:]), turns(home, away)))
print("one player on the touchline at mid-halfway: |f| along the edge drops to %.1e (count undefined)"
      % np.abs(edge - (Lp / 2)).min())

hdr("E3 radius knob (spirograph of z^5 + 3z^2 + 1): turns of f on |z| = R")
coef = np.array([1, 0, 0, 3, 0, 1])
th = np.linspace(0, 2 * np.pi, 20001)[:-1]
for R in (0.3, 0.8, 1.2, 3.0):
    print("R=%.1f -> %.0f turns" % (R, winding(np.polyval(coef, R * np.exp(1j * th)))), end="; ")
print("zero radii:", np.round(np.sort(np.abs(np.roots(coef))), 3))

hdr("E3 compass round magnets (net index: sources and sinks +1, saddles -1)")
phi = np.linspace(0, 2 * np.pi, 20001)[:-1]
dip = (3 * np.cos(phi) ** 2 - 1) + 1j * (3 * np.cos(phi) * np.sin(phi))
print("point dipole in its own plane: needle turns %.2f per lap" % winding(dip))


def field(z, charges):
    # 3D Coulomb field of point poles, evaluated in their plane
    return sum(q * (z - p) / np.abs(z - p) ** 3 for p, q in charges)


bar = [(0.5, 1), (-0.5, -1)]
loop = lambda c, r: c + r * np.exp(1j * phi)
print("bar magnet (poles at +-0.5): round both %.2f, round N pole alone %.2f"
      % (winding(field(loop(0, 2), bar)), winding(field(loop(0.5, 0.2), bar))))
two_n = [(0.4, 1), (-0.4, 1), (3.4, -1), (-3.4, -1)]  # two bars, north poles facing
print("two bars, north poles 0.8 apart: loop round both N poles %.2f, round the null between %.2f"
      % (winding(field(loop(0, 1.0), two_n)), winding(field(loop(0, 0.1), two_n))))

hdr("E3 silent spots of three speakers (one tone): local vortices vs the fence")
lam = 1.0
kw = 2 * np.pi / lam
src = np.array([-1.3 + 0.2j, 0.9 - 1.1j, 0.4 + 1.6j])
amp = np.array([1.0, 0.8, 1.2])


def pressure(z):
    return sum(a_ * np.exp(1j * kw * np.abs(z - s_)) / np.abs(z - s_) for a_, s_ in zip(amp, src))


xs_ = np.linspace(2.2, 6.2, 801)
Xg, Yg = np.meshgrid(xs_, np.linspace(-2, 2, 801))
ph = np.angle(pressure(Xg + 1j * Yg))
dphi = lambda a_, b_: np.angle(np.exp(1j * (b_ - a_)))
circ = (dphi(ph[:-1, :-1], ph[:-1, 1:]) + dphi(ph[:-1, 1:], ph[1:, 1:]) +
        dphi(ph[1:, 1:], ph[1:, :-1]) + dphi(ph[1:, :-1], ph[:-1, :-1])) / (2 * np.pi)
pos, neg = int((np.round(circ) == 1).sum()), int((np.round(circ) == -1).sum())
sq = np.concatenate([xs_ - 2j, 6.2 + 1j * np.linspace(-2, 2, 801), xs_[::-1] + 2j,
                     2.2 + 1j * np.linspace(2, -2, 801)])
print("4x4 wavelength square beside the speakers: %d vortices +, %d -, net %d; fence winding %.2f"
      % (pos, neg, pos - neg, winding(pressure(sq))))

# ---------------------------------------------------------------- E4 Langton's ant
hdr("E4 Langton's ant: onset of the highway, footprint, and a wall of random starts")
DX = np.array([0, 1, 0, -1])
DY = np.array([-1, 0, 1, 0])


def ant(seed_grid=None, steps=60000, size=2600):
    g = np.zeros((size, size), np.uint8)
    x = y = size // 2
    if seed_grid is not None:
        h = seed_grid.shape[0]
        g[y - h // 2:y - h // 2 + h, x - h // 2:x - h // 2 + h] = seed_grid
    dirn = 0
    turns = np.empty(steps, np.int8)
    xs_l = np.empty(steps, np.int32)
    ys_l = np.empty(steps, np.int32)
    for i in range(steps):
        c = g[y, x]
        dirn = (dirn + (1 if c == 0 else 3)) % 4  # white: right, black: left
        turns[i] = c
        g[y, x] = 1 - c
        xs_l[i], ys_l[i] = x, y
        x += DX[dirn]
        y += DY[dirn]
    mism = np.nonzero(turns[:-104] != turns[104:])[0]
    onset = int(mism[-1] + 1) if len(mism) else 0
    if steps - onset < 3000:
        return None, g, xs_l, ys_l
    return onset, g, xs_l, ys_l


onset, g, xs_l, ys_l = ant(steps=14000)
xo, yo = xs_l[:onset], ys_l[:onset]
visited = len(set(zip(xo.tolist(), yo.tolist())))
print("blank grid: periodic (period 104) from step %d; box %d x %d; %d cells visited before it"
      % (onset, np.ptp(xo) + 1, np.ptp(yo) + 1, visited))
print("displacement per period after onset:", (xs_l[onset + 1040] - xs_l[onset]) // 10,
      (ys_l[onset + 1040] - ys_l[onset]) // 10)
print("at 2 s a step: %.1f h of chaos" % (onset * 2 / 3600))
ons = []
for i in range(60):
    o, *_ = ant(rng.integers(0, 2, (4, 4)).astype(np.uint8), steps=40000)
    ons.append(o)
fin = np.array([o for o in ons if o is not None])
print("60 random 4x4 starts (40k-step cap): %d found a highway; onset min %d, median %d, max %d; "
      "%d slower than the blank grid" % (len(fin), fin.min(), np.median(fin), fin.max(), (fin > onset).sum()))

# ---------------------------------------------------------------- E5 sampling
hdr("E5 a clock photographed every 59 / 61 / 55 minutes (degrees per frame)")
for m in (59, 61, 55):
    mn = ((m * 6 + 180) % 360) - 180
    hr = ((m * 0.5 + 180) % 360) - 180
    print("%d min: minute hand %+.1f, hour hand %+.1f" % (m, mn, hr))
hdr("E5 a rising run into a 6 kHz sampler")
names = "C C# D D# E F F# G G# A A# B".split()
for midi in (102, 104, 106, 108):
    fq = 440 * 2 ** ((midi - 69) / 12)
    fa = abs(fq - 6000 * round(fq / 6000))
    m2 = 69 + 12 * np.log2(fa / 440)
    nm = int(round(m2))
    print("%s%d %.0f Hz -> heard %.0f Hz = %s%d %+d cents" % (names[midi % 12], midi // 12 - 1, fq, fa,
                                                            names[nm % 12], nm // 12 - 1, round(100 * (m2 - nm))))
print("birthday weekday creep: 365 %% 7 = %d, 366 %% 7 = %d, 364 %% 7 = %d" % (365 % 7, 366 % 7, 364 % 7))
for fr in (4.6, 4.8, 5.0):
    print("5-blade fan %.1f rps at 24 fps: apparent %+.1f blade-steps/s" % (fr, ((5 * fr + 12) % 24) - 12))
print("turntable: 180 dots x 33 1/3 rpm = %.1f per s (50 Hz mains flashes 100/s); 45 rpm needs %.2f dots"
      % (180 * (100 / 3) / 60, 100 / (45 / 60)))
print("rolling shutter, 1/30 s readout: low E %.2f, A %.2f, high E %.2f waves down the frame"
      % (82.41 / 30, 110 / 30, 329.63 / 30))

# ---------------------------------------------------------------- E7 Slinky
hdr("E7 dropped Slinky (ideal zero-rest-length chain, M = 1 kg, K = 30 N/m)")
Mtot, K = 1.0, 30.0
for Nm, g0 in ((60, 9.81), (200, 9.81), (200, 1.62)):
    m_ = Mtot / Nm
    ks = K * (Nm - 1)  # Nm-1 springs in series give K
    # hanging equilibrium: spring i (between i and i+1) carries the weight below it
    ext = np.array([(Nm - 1 - i) * m_ * g0 / ks for i in range(Nm - 1)])
    y = -np.concatenate([[0], np.cumsum(ext)])
    v = np.zeros(Nm)
    dt = 2e-6 if Nm == 200 else 1e-5
    t, y0b, cm0, start, rec = 0.0, y[-1], y.mean(), None, {}
    while t < 0.2:
        st = y[:-1] - y[1:]  # spring stretch (zero rest length)
        F = -m_ * g0 * np.ones(Nm)
        F[:-1] -= ks * st
        F[1:] += ks * st
        v += F / m_ * dt
        y += v * dt
        t += dt
        if start is None and abs(y[-1] - y0b) > 1e-4 * g0 / 9.81:
            start = t
        if abs(t - 0.1) < dt / 2:
            rec["cm"] = cm0 - y.mean()
    print("N=%d, g=%.2f: bottom moves (>0.1 mm x g/9.81) at t = %.3f s; sqrt(M/K) = %.3f s; centre of mass fell %.4f m in 0.1 s (g t^2/2 = %.4f)"
          % (Nm, g0, start, np.sqrt(Mtot / K), rec["cm"], 0.5 * g0 * 0.01))

# ---------------------------------------------------------------- E8 shuffles
hdr("E8 perfect shuffles of 52 cards")
deck = np.arange(52)
out = lambda d: np.ravel(np.column_stack([d[:26], d[26:]]))
inn = lambda d: np.ravel(np.column_stack([d[26:], d[:26]]))


def order(fn):
    d, c = fn(deck), 1
    while not np.array_equal(d, deck):
        d, c = fn(d), c + 1
    return c


print("out-shuffle order %d, in-shuffle order %d" % (order(out), order(inn)))
ok = True
for target in range(52):
    d = deck.copy()
    for bit in bin(target)[2:] if target else "":
        d = inn(d) if bit == "1" else out(d)
    ok &= int(np.nonzero(d == 0)[0][0]) == target
print("binary trick (1 = in, 0 = out, most significant first) sends the top card to every depth 0-51:", ok)

hdr("E9 (folded into E8) Rubik's cube: order of R U, R U', R U R' U' (54-sticker model)")
cubies = [np.array(p_) for p_ in np.ndindex(3, 3, 3)]
stickers = []  # (position, normal) for every outward face of every cubie
for p_ in cubies:
    p_ = p_ - 1
    for ax in range(3):
        if p_[ax] != 0:
            nrm = np.zeros(3, int)
            nrm[ax] = p_[ax]
            stickers.append((tuple(p_), tuple(nrm)))
index = {s_: i for i, s_ in enumerate(stickers)}
print("stickers:", len(stickers))


def turn(axis, layer, sign):
    """Quarter turn of the layer where coordinate `axis` == layer, as a sticker permutation."""
    a_, b_ = [i for i in range(3) if i != axis]
    R = np.eye(3, dtype=int)
    R[a_, a_] = R[b_, b_] = 0
    R[a_, b_], R[b_, a_] = -sign, sign
    perm = np.arange(len(stickers))
    for i, (p_, n_) in enumerate(stickers):
        if p_[axis] == layer:
            perm[i] = index[(tuple(R @ p_), tuple(R @ n_))]
    return perm


Rm, Um = turn(0, 1, 1), turn(2, 1, 1)
inv = lambda q: np.argsort(q)
comp = lambda *qs: __import__("functools").reduce(lambda acc, q: q[acc], qs, np.arange(len(stickers)))


def perm_order(q):
    cur, c = q.copy(), 1
    while not np.array_equal(cur, np.arange(len(q))):
        cur, c = q[cur], c + 1
    return c


def cycles(q):
    seen, out_ = set(), []
    for i in range(len(q)):
        if i not in seen:
            j, L = i, 0
            while j not in seen:
                seen.add(j)
                j, L = q[j], L + 1
            if L > 1:
                out_.append(L)
    return sorted(out_)


print("R U: order %d, sticker cycles %s" % (perm_order(comp(Rm, Um)), cycles(comp(Rm, Um))))
print("R U': order %d; R U R' U': order %d" % (perm_order(comp(Rm, inv(Um))), perm_order(comp(Rm, Um, inv(Rm), inv(Um)))))

# ---------------------------------------------------------------- E13 Newton's cradle
hdr("E13 Newton's cradle, five balls touching, ball 1 arrives at 1 m/s")


def cradle(p, nb=5, dt=2e-5, gap=0.0):
    x = np.arange(nb, dtype=float) * (1 + gap)  # touching, unit spacing = diameter
    x[0] -= 0.05
    v = np.zeros(nb)
    v[0] = 1.0
    for _ in range(int(3.0 / dt)):
        sq = np.maximum(0.0, (x[:-1] + 1.0) - x[1:])  # overlap of neighbours
        Fc = 1e3 * sq**p
        a_ = np.zeros(nb)
        a_[:-1] -= Fc
        a_[1:] += Fc
        v += a_ * dt
        x += v * dt
    return v


for p in (1.0, 1.5):
    vv = cradle(p)
    print("contact force ~ squeeze^%.1f: final velocities %s; momentum %.4f, energy %.4f"
          % (p, np.round(vv, 2), vv.sum(), (vv**2).sum()))
for gp in (0.002, 0.1):
    print("linear contacts, gap %.3f diameters between balls (a contact lasts ~0.07 time units, squeeze ~0.02):" % gp,
          np.round(cradle(1.0, gap=gp), 3))

# ---------------------------------------------------------------- E16 Chladni
hdr("E16 equal-frequency membrane modes mix into a diagonal line")
xg, yg = np.meshgrid(np.linspace(0, 1, 201), np.linspace(0, 1, 201))
mix = np.sin(np.pi * xg) * np.sin(2 * np.pi * yg) - np.sin(2 * np.pi * xg) * np.sin(np.pi * yg)
print("max |mix| on the diagonal x = y: %.1e (a nodal line); off it max %.2f" %
      (np.abs(np.diag(mix)).max(), np.abs(mix).max()))
print("both modes have frequency ~ sqrt(1^2 + 2^2): equal, so any mix is a mode")

# ---------------------------------------------------------------- E11 soap
hdr("E11 soap film between pegs (Steiner trees)")
print("unit square: spanning tree 3, the X %.3f, soap (1 + sqrt3) %.3f" % (2 * np.sqrt(2), 1 + np.sqrt(3)))
for w, h in ((2.0, 1.0), (1.5, 1.0), (1.2, 1.0)):
    a1 = w + np.sqrt(3) * h  # bar along the long side
    mid2 = h - w / np.sqrt(3)  # length of the bar for the other shape
    b = h + np.sqrt(3) * w
    print("%gx%g: short shape %.3f; the long one %s" % (w, h, a1, "%.3f (%.0f%% longer)" % (b, 100 * (b / a1 - 1))
                                                        if mid2 > 0 else "does not exist (its bar would be %.3f)" % mid2))

# ---------------------------------------------------------------- E12 paper dragon
hdr("E12 folded strip: dragon curve")
seq = []
for _ in range(14):
    seq = seq + [1] + [-t for t in seq[::-1]]
dirs = np.cumsum([0] + seq) % 4
step = np.array([1, 1j, -1, -1j])[dirs]
pts = np.concatenate([[0], np.cumsum(step)])
edges = {(min(a_, b_, key=lambda q: (q.real, q.imag)), max(a_, b_, key=lambda q: (q.real, q.imag)))
         for a_, b_ in zip(np.round(pts[:-1]), np.round(pts[1:]))}
print("14 folds: %d segments, %d distinct edges (no edge twice: %s)" % (len(step), len(edges), len(edges) == len(step)))
print("42 folds of 0.1 mm: %.0f km" % (2**42 * 1e-4 / 1e3))

print("\nDone.")
