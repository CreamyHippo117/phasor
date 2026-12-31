# Round 1: duality hunter (outsider)

Lens question: what other object is secretly the same as this one? The spirograph stays the
vehicle; each duality below is either a new costume the *same* toy can wear for one beat, a
case the toy is tested on, or a callback written beside a result.

The central sameness, said once:

    p(R e^{it}) = a_0 + a_1 R e^{it} + a_2 R^2 e^{2it} + ... + a_n R^n e^{int}

is a **finite Fourier series** in t with only the frequencies 0, 1, ..., n and coefficients
c_k = a_k R^k. Checked: at R = 1.2 for z^5 + 3z^2 + 1 the Fourier coefficients of the drawn
curve are 1, 0, 4.32, 0, 0, 2.488 = a_k R^k exactly (NumPy, `scratchpad/dual.py`). So the
spirograph is an epicycle drawing in which every arm spins forwards, and the radius knob tilts
the spectrum: arm k is scaled by R^k. Every duality below hangs off that line.

Numbers marked ✓ were checked with NumPy in this round.

---

## 1. Opening questions

1. **"Can a spirograph go round its pin backwards?"** Every gear in it turns forwards. Can the
   pen still end up circling the centre clockwise, net? (No: the net winding round *any*
   point is ≥ 0; ✓ on a grid, z^5 + 3z^2 + 1 at R = 1.2 gives only 0, 1, 2, 3.) Little
   backward curls happen all the time; net backward loops never do. Why?
2. **"You've seen circles draw a cat (Fourier epicycles). Here are circles drawing nothing in
   particular. Count how many times they loop the centre."** Predict from the arms alone.
3. **"Why is the answer always a whole number between 0 and the number of gears?"**
4. **"A tug of war between arms: who wins?"** Five arms of different lengths, each spinning
   at its own speed. Which one decides how often the pen loops the centre? (The longest, if
   it is longer than all the others put together: the dog-on-a-leash rule.)
5. **"What happens between 'the slow arm wins' and 'the fast arm wins'?"** The count has to
   get from 0 to n somehow, and it can only change by passing through the pin. What is
   sitting at those moments?
6. **"Why does every polynomial have a root, when x^2 + 1 doesn't?"** Asked *with* the toy
   on screen: x^2 + 1 on the real line misses zero; on a circle of radius 1 its spirograph
   pen goes straight through the pin twice (at z = ±i).
7. **"An engineer and a child are playing with the same toy."** The child's spirograph and
   the Nyquist plot on an engineer's screen: what does the engineer count, and why do they
   care? (Encirclements of −1; each one is an instability.)
8. **"Every square matrix has an eigenvalue. Who promised you that?"** In linear algebra you
   wrote det(A − λI) = 0 and assumed it had a solution. A spirograph is the guarantee.
9. **"If you turn a radio's treble knob all the way up, which note do you hear?"** (The R
   knob *is* a treble/brightness tilt on the arms' harmonics; which harmonic is loudest
   decides the loop count.)
10. **"Your ODE course said: guess e^{rt}, get a polynomial, find its roots. What if there
    weren't any?"** The fundamental theorem is why an n-th order linear ODE always has n
    exponential building blocks.
11. **"Planets do loop-the-loops seen from Earth. Does Mars ever go round us backwards?"**
    (Retrograde for about 10% of the time ✓, but over the years it goes round us exactly as
    often as it goes round the Sun: its arm, 1.52 AU, is longer than ours, 1 AU.)
12. **"How do you find where a polynomial is zero with a pencil and a set of gears?"** (Turn
    the knob until the drawing passes through the pin. Bell Labs reportedly built exactly
    this machine for filter design, the Isograph, 1937; see Connections, to verify.)

## 2. Destinations (obvious first, then past it)

1. **The obvious:** every polynomial of degree n has exactly n roots in the complex plane,
   because a degree-n spirograph loops the pin 0 times when small and n times when large,
   and each change in the count is the circle passing a root.
2. **"Longest arm wins."** The viewer owns a reusable lemma: if one arrow in a sum is longer
   than all the others combined, the sum turns exactly as that arrow turns. It is the whole
   engine of the proof's two ends, and it is also why Venus goes round Earth once a year
   (Earth–Sun arm 1 AU beats Venus's 0.72 AU) and Mars once every 1.88 years.
3. **The spectrum tilt picture (Newton polygon, no name needed).** Plot log of each arm's
   length against its speed k; the R knob tilts that picture. The loudest harmonic is
   whichever point sits on top; it hands over from k = 0 to k = 2 to k = 5 for
   z^5 + 3z^2 + 1, and the tilt at each handover predicts the root radii: 0.577 for two roots
   (true 0.575 ✓) and 1.442 for three roots (true 1.415, 1.415, 1.509 ✓). The width of each
   handover (2, then 3) is the number of roots at that size. The viewer can *estimate root
   sizes by eye* from the coefficients.
4. **The engineer's sameness.** The Nyquist criterion, the Mikhailov test for ODE stability,
   minimum-phase filters and notch filters are all "count loops round a pin". The person's
   EE class and this toy are the same theorem; the viewer leaves knowing that the loop count
   is a working tool, not a curiosity.
5. **Who moves: the circle or the roots.** In the toy the roots sit still and the circle grows
   over them; in Nyquist the contour sits still and the roots (closed-loop poles) move as the
   gain knob turns. The loop count changes in both only when something crosses the curve.
   The viewer feels the symmetry of "knob turns until the curve hits the pin".
6. **The plane is wound with multiplicity.** Paint every region of the plane with how many
   times the curve goes round it: that number is how many points inside the circle p sends
   there (✓ at w = 1 + 0.5i: winding 2, and p(z) = w has 2 solutions inside |z| < 1.2). A
   polynomial lays the disk over the plane like a stack of sheets, never folded backwards.
7. **"Every matrix has an eigenvalue" is a spirograph.** Companion matrix: its eigenvalues
   are the roots (✓ moduli 0.575, 0.575, 1.415, 1.415, 1.509). And sampling the spirograph at
   N evenly spaced times gives the eigenvalues of a circulant matrix (✓ N = 8).
8. **Forward-only means no backward winding.** Only positive frequencies → winding ≥ 0
   everywhere. Add one backward arm (a z^{-1} term, which is what a Fourier cat drawing has)
   and negative windings appear (✓ z^2 + 0.5 + 2z^{-1} on |z| = 1 has regions of winding −1):
   the backward arm is a pole, and loops count zeros minus poles.

## 3. Central pictures

Each: how it fills the frame / how it moves / what it proves.

**P1. The forward-only epicycle chain (the toy, Fourier-dressed).**
Frame: centre pin at frame centre, chain of n+1 arms tip to tail, pen trail glowing, radius
of the largest possible reach about 40% of frame height. Moves: all arms spin together, arm k
k times per lap; a faint "this is lap 1, lap 2" counter by the t dial; arm lengths breathe as
R changes. Proves: p on a circle *is* a sum of spinning arrows at speeds 0..n, so the viewer
can compute the pen position by tip-to-tail addition they already know.

**P2. Spectrum bars beside the chain (the R knob as a tilt).**
Frame: the chain takes the left 2/3; on the right, n+1 vertical bars, bar k = arm length
|a_k| R^k, coloured like its arm. Moves: as R grows, bars on the right (fast arms) shoot up and
the constant bar shrinks relatively; on a log axis the bar tops lie on a line whose tilt is
log R. Proves: R does nothing but tilt the spectrum; the loudest bar is the arm that is about
to win the tug of war.

**P3. Newton's roof (log-length vs speed, with a ruler tipping).**
Frame: points (k, log|a_k|) for z^5 + 3z^2 + 1: (0, 0), (2, 1.10), (5, 0); the upper convex
hull drawn as a roof. A straight ruler of slope −log R rests on the roof. Moves: as R grows
the ruler tips; it rests on corner 0, then rolls onto the edge 0–2 (at R ≈ 0.577), rests on
corner 2, rolls onto edge 2–5 (at R ≈ 1.442), rests on corner 5. Proves: which arm dominates
for each R, and that the handovers happen near the root radii, with the edge's width equal
to the number of roots there. Exact dominance windows ✓: constant arm wins outright for
R < 0.561, z^2 arm for 0.599 < R < 1.348, z^5 arm for R > 1.509; every root radius (0.575,
1.415, 1.415, 1.509) sits in a gap. The gaps are where the proof needs the "curve must cross
the pin" argument; outside them the leash rule alone gives the count.

**P4. The unrolled-phase staircase (from spirograph to phase plot).**
Frame: top half the spirograph; bottom half a strip, horizontal axis t from 0 to 2π, vertical
axis the pen's total angle (unwrapped). Moves: the pen's angle is drawn live as the pen
travels; at the end of the lap the graph has climbed 2π × (loop count). Then R sweeps and the
whole curve redraws; the end height snaps up in steps: 0, then 2 (at 0.575), then 4 then 5
(✓ staircase sampled every 0.1: 0 to R = 0.5, 2 from 0.6 to 1.4, 4 at 1.5, 5 from 1.6).
Proves: winding number = net angle ÷ 2π, an integer, so it can only change by a jump, and a
jump needs the angle to be undefined somewhere: the pen on the pin. Callback for EE viewers:
this *is* an unwrapped phase plot, the bottom half of a Bode plot.

**P5. The winding-number map (paint the plane).**
Frame: the spirograph curve at R = 1.2 drawn over the whole frame, every region filled with a
flat tint whose brightness is its winding number (0 dark, 1, 2, 3 brighter ✓). Moves: a probe
point drags around; at each place a small loop count reads off; then R sweeps and the
regions flow, merge and split; a region's number changes only when an edge of the curve
sweeps over the probe. Proves: no region is ever negative (forward gears), and the count at
the pin is the root count. Extra: drop the probe at w and show the solutions of p(z) = w
inside the circle light up, the same number.

**P6. Add one backward arm (the Fourier cat's secret).**
Frame: same as P5. Moves: a new arm appears spinning the *other* way (z^{-1}, 2 units long);
a region turns negative (−1 ✓) and gets a different hue. Proves: forward-only is why the
counts are never negative, and a backward arm is a pole at the centre; Fourier drawings with
negative frequencies count zeros minus poles. Tells the viewer why 3b1b's cat is not a
polynomial.

**P7. The Nyquist twin (gain knob, fixed curve, pin at −1).**
Frame: split, left the toy with its pin at 0, right a Nyquist plot of L(iω) = K/(iω + 1)^3
with a red pin at −1. Moves: the K knob turns; the Nyquist curve swells, and at K = 8 it
passes through −1 (L(i√3) = −1/8 ✓, so K = 8 makes it −1); past 8 it loops −1 twice, and
two closed-loop poles have walked into the right half-plane (✓ K = 10: poles −3.154,
0.077 ± 1.866i; K = 27: 0.5 ± 2.598i, two encirclements). A small inset shows those poles
crossing the imaginary axis at ±1.732i exactly when the curve touches −1. Proves: the same
rule (the count changes only when the curve crosses the pin) with the roles swapped: here the
roots move and the curve stays put.

**P8. The Mikhailov walk (walk the ODE polynomial up the imaginary axis).**
Frame: the viewer's own characteristic polynomial s^3 + 3s^2 + 3s + 1 + K of
y''' + 3y'' + 3y' + (1+K) y = 0; the pen draws p(iω) as ω runs from 0 to ∞ (a spirograph
whose "circle" is the imaginary axis). Moves: for K = 4 the curve sweeps counter-clockwise
through 3 quadrants ✓ (stable: three decaying e^{rt}); turn K past 8 and it swings back, net
−1 quadrant ✓ (two growing solutions). Proves: the loop count tells the viewer whether their
ODE blows up, without solving it. Same toy, different path.

**P9. Circles in z, lines in s (the log map).**
Frame: left the z-plane with concentric circles |z| = R; right the s-plane with vertical
lines Re s = σ, joined by z = e^s, R = e^σ. Moves: the radius knob's circle on the left and
a vertical line on the right move together. Proves: turning R is sliding the real part of the
exponent; a_k R^k e^{ikt} = a_k e^{k(σ + it)}, each arm is an e^{rt} from the ODE course
with r = k(σ + it). The knob is a growth rate.

**P10. The overmodulation pair (two arms only).**
Frame: one long fixed arm a and one short arm b R^n e^{int}; beside it, an oscilloscope
trace of the pen's distance from the pin. Moves: R grows; while the short arm is shorter the
pen's distance wobbles but never hits zero (AM below 100%), loop count 0; at R = (|a|/|b|)^{1/n}
the envelope touches zero (100% modulation); past it the pen circles the pin n times
(overmodulation). Proves: the smallest case of the whole theorem, for z^n − c, and every root
appearing at once at the same radius. In EE words: the zeros sit where the modulation index is
exactly 1.

**P11. z^5 − 1: every root at once.**
Frame: full frame, a single chain of two arms (−1 and z^5) with the five fifth roots of unity
marked faintly on a dashed circle. Moves: R creeps up through 1; at exactly R = 1 the pen
draws the circle of radius 1 round −1 five times and passes through the pin five times; the
count snaps 0 → 5 (✓ 0, 0, 5, 5 at R = 0.9, 0.99, 1.01, 1.1). Proves: a jump of k means k
roots on the circle; the roots of unity are the extreme case where all n arrive together.

**P12. The notch filter (pen through the pin = a frequency killed).**
Frame: the spirograph at R = 1 of 1 + z + z^2 + z^3 (a 4-tap moving average); beside it an
audio spectrum. Moves: the pen passes through the pin at t = π/2, π, 3π/2 (✓ zeros at i, −1,
−i); at those instants a tone sweeping up in the soundtrack falls silent. Proves: R = 1 walks
through every frequency; a root on the unit circle is a frequency the filter erases. The pen
touching the pin is something you can hear.

**P13. Ptolemy's sky (planets as two-arm spirographs).**
Frame: Earth at the pin, Sun on an arm of length 1, Mars on an arm of 1.524 from the Sun,
trail of Mars as seen from Earth. Moves: years pass; Mars's trail draws a big loop with small
retrograde curls (about 9.7% of the time going backwards ✓). Swap to Venus (0.723 < 1):
Venus's trail goes round Earth at the Sun's rate. Proves: little backward curls are not loops
round the pin, and "longest arm wins" decides the long-run count. (Planet speeds are not
whole-number multiples, so this is a cousin, not a polynomial: say so.)

**P14. The Isograph bench (the toy as a real machine).**
Frame: a stylised gear train, gears with tooth ratios 1 : 2 : ... : n, cranks of adjustable
length driving a pen; an engineer's hand turns the length screws. Moves: the operator adjusts
R until the pen grazes the centre, reads off R and t: a root. Proves: the theorem is
constructive enough to build: "turn the knob until it passes through the pin" is an
algorithm.

**P15. Domain colouring in log-polar (the sweep as a strip).**
Frame: the plane unrolled: horizontal axis log R, vertical axis t (0 to 2π, wrapping), each
pixel coloured by the phase of p (full colour wheel, which carries meaning). Moves: a vertical
line sweeps left to right (the R knob); reading up the line the colours cycle W times; the
points where all colours meet (the roots) sit at log 0.575, log 1.415 (twice), log 1.509.
Proves: the count is the number of colour cycles on the line; it changes only when the line
crosses a meeting point. Left edge: one colour band (constant wins); right edge: 5 cycles.

## 4. Ways of seeing each insight

**Insight A, "the count is a whole number that changes only at the pin":**
- Net angle ÷ 2π on the unrolled-phase strip (P4).
- Count signed crossings of a ray: each time the pen crosses the positive real axis going
  anticlockwise a high tick, clockwise a low tick; net ticks = loops (✓ 2 at R = 1.2).
- The colour cycles on a line in log-polar domain colouring (P15).
- Average instantaneous frequency: the pen's angle speed averaged over a lap is exactly the
  loop count (✓ 2.0 at R = 1.2). For EE: the analytic signal with harmonics 0..n has a mean
  instantaneous frequency equal to a whole number between 0 and n.

**Insight B, "the longest arm wins":**
- Dog on a leash (the person walks a fixed path round a tree; the dog's leash is shorter than
  the person's distance to the tree, so the dog goes round the tree as often).
- Spectrum bars: the loudest harmonic wins if it is louder than the rest combined (P2).
- Newton's roof with a ruler tipping (P3).
- Planets: Venus vs Mars (P13).
- AM modulation index < 1 vs > 1 (P10).

**Insight C, "small circle: 0; large circle: n":**
- Spectrum tilt from bass-heavy to treble-heavy.
- In s-plane terms (P9): far left, all exponentials die and the constant dominates; far
  right the fastest-growing exponential dominates.
- The leading coefficient is the last gear; only its speed matters at large R.

**Insight D, "so there are n roots":**
- Count the jumps of the staircase (P4).
- Count the colour meeting points crossed by the sweep (P15).
- Count the eigenvalues of the companion matrix, which are the same points.
- In Nyquist dress: count the poles crossing the axis (P7).

**Insight E, "a forward-only gear train never winds backwards":**
- Winding-number map with no negative region (P5); add one backward arm and one appears (P6).
- Multiplicity: the region's number is how many points of the disk land there.

## 5. The math

Named results (few, earned by pictures):
- **Finite Fourier series:** p(Re^{it}) = Σ_{k=0}^{n} (a_k R^k) e^{ikt}. Built term by term
  from the chain of arms (P1). Callback beside it: the viewer's Fourier series
  x(t) = Σ c_k e^{ikt}, and Euler's e^{iθ}.
- **Winding number** W(R) = (net change in the angle of p(Re^{it}) over one lap) / 2π. From P4.
- **Longest arm wins** (dog-on-a-leash; Rouché in plain clothes; name only if wanted): if
  |c_m| > Σ_{k≠m} |c_k| then W = m. Worked: for z^5 + 3z^2 + 1 the constant arm wins outright
  for R < 0.561, the z^2 arm for 0.599 < R < 1.348, the z^5 arm for R > 1.509 ✓.
- **Counting:** W(R) = number of roots inside |z| < R. Stated, then shown by the jumps.
- **Fundamental theorem of algebra**, as the ledger's last line: n roots, counted with
  multiplicity.

Worked numbers the viewer can check:
- z^5 + 3z^2 + 1: W = 0, 2, 2, 5 at R = 0.3, 0.8, 1.2, 3 ✓; root radii 0.575 (×2),
  1.415 (×2), 1.509 ✓; Fourier coefficients at R = 1.2: 1, 4.32, 2.488 ✓.
- Newton's roof estimates: 3^{−1/2} = 0.577 (two roots), 3^{1/3} = 1.442 (three roots) ✓.
- Single jumps with complex coefficients: roots 0.5e^{0.7i}, 1.0e^{2.5i}, 1.6e^{−1.2i} give
  p(z) = z^3 + (−0.161 + 0.571i) z^2 + (0.631 + 1.129i) z + (0.333 − 0.727i) ✓, W = 0, 1, 2, 3
  at R = 0.3, 0.7, 1.3, 2.0 ✓.
- z^5 − 1: W = 0 for R < 1, 5 for R > 1 ✓.
- Nyquist: K/(s+1)^3 crosses −1 at K = 8, ω = √3 ✓; K = 10 → 2 RHP poles and 2
  encirclements ✓.
- Mikhailov: (s+1)^3 + 4 gives +3 quarter-turns (stable) ✓; (s+1)^3 + 10 gives −1 ✓.

Results the viewer already knows (written beside new results as callbacks):
- Euler's formula; z^k turns k times as fast (given).
- Fourier series x(t) = Σ c_k e^{ikt}.
- Guess e^{rt}, get r^n + ... = 0 (characteristic polynomial) from ODEs.
- det(A − λI) = 0 from linear algebra; companion matrix optional.
- The quadratic formula: x^2 + 1 = 0 → ±i, shown as the two places R = 1 passes.

Off-screen or left out (for the weavers to decide): the argument principle as an integral,
Rouché by name, Toeplitz index (W is minus the index of a Toeplitz operator), Jensen's formula.

## 6. Cases to test it on

1. z^5 + 3z^2 + 1 (the double jumps: conjugate pairs) ✓.
2. The complex-coefficient cubic above (single jumps 0 → 1 → 2 → 3) ✓.
3. z^5 − 1 (all five roots at once, R = 1) ✓.
4. z^2 + 1 (x^2 + 1 with "no roots": the pen passes through the pin twice at R = 1).
5. 1 + z + z^2 + z^3 (moving average: zeros at i, −1, −i on the unit circle) ✓.
6. A repeated root, (z − 1)^3: jump of 3 at R = 1 with a pen that *touches* the pin with a
   cusp-like slow approach (multiplicity seen).
7. A Laurent drawing with one backward arm, z^2 + 0.5 + 2/z: regions of winding −1 ✓.
8. The characteristic polynomial of y''' + 3y'' + 3y' + (1+K)y = 0 at K = 4 and K = 10 ✓.
9. A "Fourier cat" truncated to positive frequencies only: what does the cat become, and
   how many times does it loop its centre? (Fun test of the sameness.)
10. A random degree-20 polynomial: predict the final count without looking (20), then watch
    the staircase with 20 steps (handover to the probabilist for where the roots sit: near
    the unit circle for random coefficients).

## 7. Connections

- **Fourier epicycles (3b1b's drawings).** Same machine; forward-only arms = polynomial;
  backward arms = poles. The viewer's likely first contact with spinning arrows.
- **Ptolemy and Copernicus.** Deferent plus epicycle; retrograde loops; geocentric Mars
  turns ≈ 7.93 times in 15 years vs heliocentric 7.97 ✓ (equal in the long run); Venus
  follows the Sun ✓. Not a polynomial (speeds not whole multiples): say where the costume
  stops.
- **Gear trains and spirographs.** A real spirograph is a two-arm hypotrochoid with fixed
  ratio; the idealised linkage has n gears at 1 : 2 : ... : n and screws for arm lengths.
- **The Isograph (Bell Telephone Laboratories, 1937; R. L. Dietzold).** As far as I recall, a
  mechanical root finder for polynomials up to about degree 10, built for filter design:
  gears turning cranks at speeds 1..n, the pen tracing p(Re^{it}), the operator adjusting R
  until the trace passes through the origin. **To verify** (archivist) before any claim.
- **Kelvin's tide-predicting machine (1870s).** Pulleys and gears summing cosines at tidal
  frequencies: a mechanical Fourier series, the toy's real-world cousin. Dates to verify.
- **Nyquist stability criterion (1932).** Encirclements of −1 by L(iω) count unstable
  closed-loop poles (with open-loop poles accounted). Same theorem; EE's daily use.
- **Mikhailov criterion (1938) / Routh–Hurwitz.** Walk the characteristic polynomial up
  the imaginary axis; n quarter-turns anticlockwise ⇔ stable. From the viewer's ODE course.
- **z-transform and FIR filters.** A filter's frequency response is the spirograph at R = 1
  with arms = filter taps (conventions: H(z) = Σ h_k z^{−k} is the polynomial with z ↦ 1/z,
  so the direction flips; say so). Zeros on the unit circle = notches; all zeros inside =
  minimum phase, the filter whose phase plot nets the most/least turns depending on
  convention.
- **Laplace / e^{rt}.** R = e^σ; the radius knob slides the real part of s (P9).
- **Linear algebra.** Companion matrix eigenvalues = roots ✓; circulant eigenvalues = the
  spirograph sampled at N roots of unity ✓ (sampling the curve is a DFT).
- **AM radio.** Modulation index 1 = a two-arm spirograph through the pin (P10).
- **Tropical geometry / Newton polygon.** The tipping ruler (P3) is the tropical
  polynomial max_k (log|a_k| + k log R); its corners approximate root radii.
- **Analytic signals.** One-sided spectrum = forward-only arms; mean instantaneous frequency
  = winding number.

## 8. Things that can be heard

1. **Each arm is a harmonic.** Arm k plays the k-th harmonic of a base pitch, its loudness
   the arm length |a_k| R^k. Turning R up is turning a treble tilt knob: the timbre slides
   from a low hum (constant arm, the "DC" drone) through a mid note (z^2) to a bright
   5th harmonic. The loudest note is the arm that wins.
2. **Loop ticks.** A high click each time the pen crosses the positive real ray anticlockwise,
   a low click clockwise; the net clicks per lap are the count. Retrograde curls give
   click-unclick pairs that cancel; you hear that they don't count.
3. **Silence at the pin.** Sonify |p| (distance pen–pin) as loudness of a drone; when the
   circle passes over a root the drone drops to silence for an instant. For P12 a swept tone
   through the 4-tap moving average goes silent at quarter, half and three-quarter sampling
   rate.
4. **Pitch = angle speed.** The pen's angular speed as an instantaneous pitch; averaged over
   a lap, the pitch is a whole number of base-pitch units (mean instantaneous frequency =
   W; ✓ 2.0 at R = 1.2). As R crosses a root the average pitch jumps up an octave-ish step.
5. **Beats to overmodulation.** Two-arm case (P10): the beating gets deeper as R grows, then
   at modulation index 1 the beat's trough hits silence and the phase flips: an AM radio
   overmodulating.
6. **Gears clattering.** For the costume: a mechanical whirr whose pitch is set by the
   fastest gear; a ratchet click each time the count steps up.

## 9. Transitions

1. **Fourier cat → strip the backward arms → the toy.** Start from the epicycle drawing the
   viewer may know; delete every backward arm; what remains is a polynomial on a circle.
   (Can also run the other way, at the end: add backward arms and negative regions appear.)
2. **Spirograph → unrolled angle (P4) → Bode phase plot.** The pen's angle drops out of the
   loop into a strip below; that strip is what engineers plot.
3. **Spirograph → spectrum bars (P2) → Newton's roof (P3).** The arm lengths lie down as bars,
   then take logs and become points with a ruler on top.
4. **z-plane circles → s-plane lines (P9).** The circle unrolls through z = e^s into a vertical
   line; the same lap becomes walking up the imaginary axis → Mikhailov (P8) → Nyquist (P7).
5. **Toy with pin at 0 → slide the pin to −1 → Nyquist.** Move the pin, rename the knob K;
   the counting rule is unchanged.
6. **Winding map (P5) → domain colouring (P15).** The flat tints grow into the colour wheel:
   instead of colouring the *output* plane by loop count, colour the *input* plane by angle.
7. **Gears to the Isograph bench (P14).** Zoom out from the idealised linkage to a machine on
   a table, crank turning.

## 10. Endings

1. **The Isograph reveal.** After the proof: "Bell Labs built this toy." The viewer sees the
   proof was always an algorithm (only if verified).
2. **The engineer's plot.** Close on a Nyquist plot looping −1: "you have now seen the most
   used piece of complex analysis in engineering, and it is a spirograph."
3. **Back to their courses.** Ledger reassembles with callbacks: e^{rt} (ODEs), det(A − λI)
   (linear algebra), Σ c_k e^{ikt} (Fourier), and the new line "W(R) = number of roots inside":
   every course they took quietly needed this.
4. **The backward gear.** Answer the opening question (P5/P6): a forward-only spirograph never
   loops the pin backwards; add one backward gear and it can, and that gear is a pole. A
   teaser for poles and zeros.
5. **Random degree 100.** Predict 100; watch the staircase climb 100 steps, clustered near
   R = 1, while a hundred gears whirr. Silence at each step.
6. **Newton's roof as a party trick.** Give the viewer a new polynomial's coefficients, ask
   them to guess root sizes from the roof before the knob turns; the knob confirms.

---

### Notes for the merge

- Most fertile here: the **spectrum tilt / Newton's roof** (P2–P3) because it turns "small R:
  0, large R: n" into a continuous story with checkable predictions, and the **Nyquist /
  Mikhailov twins** (P7–P8) because they meet the person's EE background and the viewer's ODE
  course with the same rule.
- Cleanest opening hook from this lens: question 1 ("can a forward-only spirograph go round
  backwards?"), answered only at the end.
- Claims needing the archivist: Isograph (Dietzold, Bell Labs, 1937, degree range, purpose);
  Kelvin tide predictor dates; Nyquist 1932, Mikhailov 1938.
- Script for every ✓: `/tmp/claude-0/s/941267601588/scratchpad/dual.py` (scratch, not kept).
