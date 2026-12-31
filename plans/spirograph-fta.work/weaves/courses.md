# Weaves: across the viewer's own courses

Pairing: an object from this video that is secretly an object the viewer already owns from intro
ODEs, intro linear algebra or signals, so that seeing one is seeing the other. Ids are `map.md`'s.
Numbers marked ✓ are printed by `weaves/courses_checks.py`
(`uv run python plans/spirograph-fta.work/weaves/courses_checks.py`); other numbers are the map's
own ✓ or settled facts.

No spine has been chosen yet, so "serves" names the candidate spine sentences that the map's
three-sentence proof (M29) and D14 point to:

- **S1** A tiny circle loops 0 times and a huge one loops n times (the biggest arm wins).
- **S2** The count can only change when the pen crosses the pin, and that is a zero.
- **S3** So a degree-n polynomial has n zeros, counted with multiplicity.
- **S4** (optional) Your courses stood on this: the roots your ODE and matrix courses took for
  granted are these snags.

Text on screen follows `text_on_screen.md`: the matrix or equation appears as an object and is
built while the voice talks, each weave writes at most one small callback beside the new result, and
named terms ("eigenvalue", "natural frequency", "aliasing") are spoken, not carded.

Ranked. The first two are the strongest, and they share a first case (y'' + y = 0, which is
x^2 + 1). If both are used they make one segment, and Q34 returns only once (see W1).

---

## W1. The gear train is your ODE's matrix

**The one object.** The matrix S with ones just above the diagonal and A's arm list, negated, in its
bottom row (−1, 0, −3, 0, 0) (CS-P8). Read three ways at once:
(a) the toy's gear train. Row k says "the next entry is r times this one", which is how each arm
turns z times as fast as the one before (z^{k+1} = z · z^k).
(b) the first-order system for y^(5) + 3y'' + y = 0 with state (y, y', y'', y''', y''''). Row k says
"the derivative of y^(k) is y^(k+1)", and the bottom row is the ODE itself.
(c) a matrix from their linear algebra course, with eigenvalues.

**Idea 1 (video):** a root is where the arm chain closes onto the pin (P6, P27; CS-P8): at
z = −1.5094 the arms 1, 6.835, −7.835 add to 0 ✓.
**Idea 2 (courses):** Q43 / X2: guess e^{rt}, get a polynomial, take its n roots ("who promised?").
Q44 / X3: every square matrix has an eigenvalue once complex ones are allowed.

**Why the second follows from the first.** Multiply S by the column of powers (1, r, r^2, r^3, r^4).
Rows 1 to 4 just shift, for every r. That is the gear train, and it is also d/dt e^{rt} = r e^{rt}:
the column is the list of derivatives of e^{rt} at t = 0. Row 5 holds exactly when 1 + 3r^2 + r^5 = 0,
which is when the arm chain at z = r closes on the pin. So "the column is an eigenvector", "the chain
is closed" and "e^{rt} solves the ODE" are **one equation** (residuals ≤ 1.8e−14 for all five roots ✓).
The toy's n snags therefore give the ODE its n modes and give S its n eigenvalues. The other way
round: for any matrix M, det(M − λI) is a degree-n polynomial (their course), so the toy guarantees M
an eigenvalue. That answers Q44's "who promised?" with the video's own proof.

**What the viewer sees.** First 2 × 2: y'' = −y written as (y, y')' = [[0, 1], [−1, 0]](y, y'). This
matrix turns the plane a quarter turn (they know that; it sends (1, 0) to (0, −1) ✓), and its
eigenvalues are ±i ✓. On the same frame, x^2 + 1's toy at R = 1 hits the pin at crank angles ±90°,
z = ±i (Q34). Then 5 × 5: the arm bars rotate down into the bottom row (CS-T3). A glowing column of
powers slides r over the plane and locks at the five gems (CS-P8). At each lock the column's
entries are drawn as A's three arms frozen at that r, and they close: a genuine triangle at each
complex root, and P27's flat one at −1.509. Callback, written once beside the matrix: `S v = r v`
next to `p(r) = 0`.

**Serves** S4, and S3 read in their courses' language.

**Returns, and what each adds:**
- **Q34, x^2 + 1 at R = 1.** The rotation they found ±i for in linear algebra is the frictionless
  spring's own matrix, and the "missing" roots of x^2 + 1 are its eigenvalues: the same two flashes,
  now known as cos t and sin t. (If W2 has already brought Q34 back, skip this return and start at
  the 2 × 2 matrix. W2's return is the stronger one.)
- **P27, the closed arms at −1.509.** The "not a coincidence" flat triangle is now one of five
  closed triangles, one per eigenvector. Each closed chain of arms *is* a mode e^{rt}, which the
  viewer could not have read from P27 alone.
- **P6, the gems.** The points the knob found without solving are the points where a matrix
  from their course locks. Seeing the knob is seeing an eigenvalue routine (CS-X1: `np.roots` builds
  this matrix).

**Cautions.** Use only after the theorem (S3). Bridge: the viewer's own eigenvector definition,
about 30 s (CS-P8). Conventions differ: numpy calls the transpose "the companion matrix", so call
S "the ODE's matrix" on screen. Say "every square matrix has at least one eigenvalue, possibly
complex". y^(5) + 3y'' + y = 0 is unstable (real part +0.773), which is fine for this beat, but
don't let it ring as a sound. CS-D3's "so no eigenvalue routine can finish in fixed steps" leans on
Abel–Ruffini, which the video never proves: one spoken aside at most.

---

## W2. The spring on the knob

**The one object.** The toy for a spring's characteristic polynomial r^2 + 2ζr + 1 (ω_0 = 1): arms
1, 2ζR, R^2 spinning 0, 1, 2 times a lap, with the staircase strip under it and a **damping slider**
ζ. A small mass on a spring rings beside it.

**Idea 1 (video):** count = zeros inside the circle (P5, M8). Real coefficients make mirrored
pairs, so the riser is double (P34, M7, W35). An m-fold zero is m steps, because the local arm spins m
times (K6, P36).
**Idea 2 (ODE course):** m y'' + c y' + k y = 0. Complex roots give a ringing e^{−ζt}cos(ω_d t); a
repeated root needs t e^{rt}; overdamped gives two decaying exponentials. Natural frequency ω_0 is
not the ringing frequency ω_d (M24).

**Why the second follows from the first.** The pair is mirrored, so both roots share one radius.
Their product is the constant arm, 1 (Vieta for a quadratic, which they know), so |r|^2 = 1. **For
every ζ < 1 the double riser sits at R = ω_0 = 1 and does not move**, while the ringing frequency
drifts (√(1 − ζ^2) = 0.866 at ζ = 0.5 ✓; counts 0, 0, 2, 2 at R = 0.4, 0.9, 1.1, 2.5 for ζ = 0, 0.25,
0.5, 0.99 ✓). At ζ = 1 the pair meets on the circle at −1. The riser is still 2 (the cusp of P36,
the local arm spinning twice), so the counter insists on two solutions there, and the course's
"trick" second solution t e^{−t} is that insistence. For ζ > 1 the roots go real with product 1:
one inside the circle, one outside. The double riser tears into two single risers placed around
1 (ζ = 1.25: radii 0.5 and 2, counts 0, 1, 1, 2 ✓). The double jump the brief treated as a nuisance
becomes a fact about springs: a ringing mode is two counter-spinning arrows,
cos = (e^{iθ} + e^{−iθ})/2, so it costs two steps.

**What the viewer sees.** The damping slider moves. The middle arm grows from nothing. The mass's
ringing slows and dies faster, yet the double riser on the staircase stays nailed at 1 (predict
first: "more friction, where does the step go?"). At critical damping the curve touches the pin with
a cusp, and the riser is still two high. Then the riser splits and the halves slide apart as a
mirrored pair around 1 on a log scale. Callback, written once: `r^2 + 2ζr + 1 = 0 ⇒ |r|^2 = 1`. Case
(the same stage, a new question): two coupled springs (r^2 + 0.2r + 1)(r^2 + 0.4r + 4) climb 0, 2, 4
at R = 0.5, 1.5, 3 ✓, with double risers at ω_0 = 1 and 2: the knob reads off the instrument's
natural frequencies.

**Serves** S2 and S3 (with multiplicity), and S4.

**Returns, and what each adds:**
- **Q34, x^2 + 1.** At ζ = 0 the toy *is* x^2 + 1's circle of radius R^2 round 1. The polynomial
  "with no roots" is the first ODE they ever solved, y'' + y = 0, and its two pin touches at ±i are
  the cos t and sin t they wrote down. The "where did they go?" question gets a physical answer.
- **P34, the double snag.** The double jump now has a meaning (one real ringing mode is two
  complex arrows), and a dial the viewer controls can break it. The outcome, that the riser stays put
  through the whole ringing range and then splits, is one they could not predict.
- **K6 / P36, the cusp.** Multiplicity 2 turns out to be t e^{rt}. The count's "a double zero is
  worth two" and the course's "a repeated root needs a second solution" are the same fact.

**Cautions.** The roots come from the quadratic formula, so this can run as a test case *before*
the theorem without the M8 trap. Pick a stable polynomial: A is not one. H31 and E36 (modes as a
final chord) belong to the across-senses weaver. If both W1 and W2 are used, W2 comes first and
W1 opens on the same spring's 2 × 2 matrix.

---

## W3. The determinant that makes the staircase climb

**The one object.** The slow-motion passage through the pin (P7), with a small lattice square
carried by the machine from the input plane to the pen plane, and the machine's local 2 × 2
matrix beside it (LM-P12, LM-M4).

**Idea 1 (video):** each simple zero adds exactly +1, never −1, and the staircase only climbs (P7,
W33, Q28).
**Idea 2 (linear algebra):** multiplying by a + bi is the matrix [[a, −b], [b, a]], a rotation and
scaling with det = a^2 + b^2 ≥ 0. A negative determinant means a mirror.

**Why the second follows from the first.** Near a root z_0 the machine multiplies the hand's small
move by one complex number c = p'(z_0). That comes from the binomial expansion
(z_0 + h)^k ≈ z_0^k + k z_0^{k−1} h, which they have. So locally the machine is that matrix, with
det |c|^2 > 0. It cannot mirror, so the anticlockwise little circle round z_0 comes out as an
anticlockwise little loop round the pin: +1. The sign of each jump is the sign of a determinant.
The breaker shows the converse. Conjugation is the mirror [[1, 0], [0, −1]], and in z^2 + 2·conj(z)^3
(M38, settled) the mirror part wins at its five zeros on |z| = 0.5, where det = |2z|^2 − |6z̄^2|^2 =
−1.25 ✓. Each zero counts −1, and the count falls 2 → −3 ✓.

**What the viewer sees.** The filament at R = 0.5751 (P7), with a small square riding through it.
Beside it the matrix [[0.434, −3.517], [3.517, 0.434]] at the zero −0.018 + 0.5748i, det 12.56 ✓. The
square arrives turned and stretched, never flipped. Then the breaker: the square arrives mirrored
(an arrowhead on it flips), and the counter steps down by five. Callback, written: the 2 × 2 matrix
and `det = a^2 + b^2`.

**Serves** S2 (and why the jumps add up to n rather than cancelling, S3).

**Returns, and what each adds:**
- **P7, the passage.** "+1, never −1" stops being an observation and becomes a determinant the
  viewer can compute.
- **M38's conj breaker.** From the matrix alone the viewer can predict −1 per zero *before* the
  counter moves. The one thing that breaks the climb is a mirror, and a mirror is det < 0.

**Cautions.** At a multiple zero, p' = 0 and det = 0, so the matrix argument is silent. There K6
(the local arm z^m, still forward) carries it. Cusps away from roots are also det = 0 (LM-W7), which
fits the "curls are not loops" point of P39.

---

## W4. Degree is bandwidth: the aliased count

**The one object.** A's drawing at R = 3 seen through N dots a lap (CS-P1), with its blueprint
Σ a_k R^k e^{ikt} (M1) shown as bars at harmonics 0, 2 and 5 (P30).

**Idea 1 (video):** p on a circle is a finite one-sided Fourier series whose top harmonic is n (M1).
On a huge circle the top arm leads, so the count is n (D4, P27). A polynomial's count is never
negative (W33, Q28).
**Idea 2 (signals):** sampling N times a period folds harmonic k onto k − N (aliasing, the wagon
wheel). The Nyquist rate is twice the bandwidth.

**Why the second follows from the first.** The polynomial's spectrum stops at harmonic n, so the
degree *is* the bandwidth. More than 2n samples a lap pin the curve down, and A's count from dots is
right from N = 11 ✓. With fewer, harmonic 5 masquerades as 5 − N, and because the z^5 arm dominates at
R = 3, the dot count *is* that alias: 1, 0, −1, −2, −3, −4 for N = 4 to 9 ✓ (CS-M3). A forward-only
machine "loops four times backwards", the one thing the theorem forbids, and only by being sampled.

**What the viewer sees.** CS-P1. N steps down, the chord polygon cuts corners while the count
holds, then flickers at N = 10, then winds visibly backwards while every arm still turns forwards.
The harmonic-5 bar slides off the end of a folded axis and lands at −4. Written once: `N > 2n`, and
`5 − 9 = −4` under the backward polygon.

**Serves** S1: on a huge circle the count is the frequency of the fastest arm, and the miscount
proves it.

**Returns, and what each adds:**
- **P69, the shop toy's backward arm.** A backward arm turns out to be what a forward arm looks
  like when it is sampled too slowly. "Forward-only" now means "one-sided spectrum", which says
  exactly what the shop toy lacks.
- **W33, the count only climbs.** A negative count from a polynomial becomes a diagnosis
  (undersampled), not a paradox. The viewer leaves able to spot the error.

**Cautions.** 2n + 1 samples is enough only far from roots. Near one, a certified count needs far
more (3,778 at R = 0.574, CS-D4). Bridge: the wagon wheel (CS-P2), about 10 s. CS-K2 (hearing the
alias) belongs to the across-senses weaver.

---

## W5. The last riser rules the repeat

**The one object.** W1's matrix S run as a repeated rule, x_{k+5} = −3x_{k+2} − x_k (CS-Q10, CS-P9),
beside A's staircase.

**Idea 1 (video):** A's staircase has risers at 0.575, 1.415 and 1.509 (P5, settled), and the count
at R = 1 is 2.
**Idea 2 (ODE course):** in the long run the fastest-growing e^{rt} dominates. In discrete form, r^k
(and the power method, if their linear algebra reached it).

**Why the second follows from the first.** With W1's eigenvectors, x_k = Σ c_j r_j^k, one term per
root. So the repeat is ruled by the largest |r|, which is the knob's **last** riser: the ratio of
successive terms tends to −1.50941 ✓ (CS-D5). The count at R = 1 says how many of the five modes die
(2 ✓) and how many grow (3), read off the knob without solving. With x^2 + 1 the repeat 1, 0, −1, 0, 1
never settles ✓ (CS-C3), because its two roots tie on one circle, the same tie that made its riser
double.

**What the viewer sees.** Bars x_k growing and flipping sign. A ratio trace wobbles with a
period of about 3 steps (the 1.415 pair) and settles on a dashed line drawn level with the
staircase's last riser. The R = 1 line on the staircase lights up as the border between dying and
growing. Callback: `x_k ≈ c r^k` beside `e^{rt}`.

**Serves** S4.

**Returns, and what each adds:**
- **P5, the staircase at R = 1.** R = 1 gains a meaning (die versus grow) and makes a prediction
  about a rule they can run on a calculator.
- **The last riser at 1.509.** The last root the knob meets is the one that runs the long-term
  behaviour.
- (Optional) **x^2 + 1's tie.** A tie on one circle means no winner. Drop this if Q34 has already
  come back in W1 or W2, since a third return restates.

**Cautions.** It needs W1 first. Convergence is slow (about 240 steps for six digits, ratio
0.938 a step, CS-M5), so show it sped up. The leash threshold also being 1.5094 (CS-K3) is
special to A, so don't claim it in general.

---

## W6. Stability is lost through a pure tone

**The one object.** The curve p(iω) for the characteristic polynomial (s + 1)^3 + K of
y''' + 3y'' + 3y' + (1 + K)y = 0, with gain K on a slider (P76, X6, Q45).

**Idea 1 (video):** the count changes only when the curve passes the pin (M3). It makes no
difference who moves, the circle or the roots (RM-D1, K10).
**Idea 2 (ODE course):** all solutions decay when every root has negative real part. A root on
the imaginary axis is an undamped pure oscillation e^{iωt}.

**Why the second follows from the first.** A root crossing the imaginary axis is the curve passing
through the pin at that ω. So the ODE cannot go from all-decaying to growing except through a K at
which it rings forever at one pitch: K = 8, ω = √3 ✓, since (1 + i√3)^3 = −8. K = 4 gives about 3
anticlockwise quarter turns, and all modes decay ✓. K = 10 gives −1, with roots 0.077 ± 1.866i ✓.

**What the viewer sees.** The curve walked up the axis while K rises. At K = 8 it passes the pin
at ω = √3, and a small oscillator beside it holds a steady ring. Past 8 the ring grows. Written
once: `(s + 1)^3 + 8 = 0 at s = i√3`.

**Serves** S2, in the ODE's costume.

**Return:** **the flash at a touch (P6, P7).** The flash now means "rings forever at this pitch", a
new sense for the video's central event.

**Cautions, and why it ranks low.** The vehicle breaks here. On a line the arms do not spin: arm
k points along i^k and only grows. Say so (B). The quarter-turn counting rule for stability is
stated, not derived. The Nyquist version (P75, X4) is the person's EE route, not the viewer's.

---

## W7. The notched crank (for the person or a coda)

**The one object.** The N × N cyclic shift P ("turn the crank one notch") put into the machine:
C = Σ a_k R^k P^k, a circulant matrix.

**Idea 1 (video):** CS-P1's N dots, which are the pen at N evenly spaced crank angles (M1).
**Idea 2 (linear algebra and signals):** eigenvalues and matrix powers. The eigenvectors of P are the
Fourier vectors (CS-X7, X3's circulant).

**Why the second follows from the first.** P^N = I, so its eigenvalues satisfy λ^N = 1: the N
notches on the unit circle ✓. p(P) shares P's eigenvectors, so its eigenvalues are p at R times each
notch, which are **exactly the N dots** ✓. det C is the product of the dots' distances to the pin ✓,
so C is singular exactly when a dot lands on the pin. And P^9 = I forces P^5 = P^{−4} ✓: with nine
notches the matrix cannot tell a forward gear of 5 from a backward gear of 4. Aliasing (W4) is a
matrix identity.

**What the viewer sees.** A 9 × 9 grid filling with diagonal stripes in the arm colours. Its nine
eigenvalues drop as dots onto the dotted spirograph. The P^5 and P^{−4} grids appear side by side,
identical. Written: `P^9 = I`, `P^5 = P^{−4}`.

**Return:** **CS-P1's dots.** The dots are eigenvalues, and the miscount is P^N = I.

**Cautions.** The bridge is heavy (a polynomial of a matrix, a shift matrix). It is worth it only if
both W1 and W4 are in the video, and otherwise it belongs to the person's coda.

---

## W8. The needle's average frequency is the count (coda)

**The one object.** The needle's direction u(t) = p/|p| (P14), taken as a signal with a spectrum.

**Idea 1 (video):** the count is the needle's full turns (M2, P14).
**Idea 2 (signals):** Fourier series and Parseval: the power of a periodic signal spread over its
harmonics.

**Why the second follows from the first.** u = e^{iθ(t)} and u' = iθ'u, so u' has coefficients
ik·û_k, and Parseval gives the lap average of θ'/2π = Σ k|û_k|^2 (M22). The left side is the count.
So the needle's spectrum spreads over many harmonics (its biggest bar holds only 79% of the power
at R = 1.2 ✓), yet always balances on a whole number: 0, 2, 2, 5 at R = 0.3, 0.8, 1.2, 3, to six
digits ✓. The pen's own spectrum (P30) does not do this: its centroid is 1.65 where the count is 2
(M34).

**What the viewer sees.** Spectrum bars under the needle, with a fulcrum at their balance point
that sits on an integer and jumps only at the roots.

**Return:** **P30's spectrum bars.** The pen's bars don't count, but the needle's do. This shows
why the pin's ear has to hear direction only (H3), which the viewer could not have guessed from
the bars.

**Cautions.** This is the exact statement under the across-senses weaver's bugle, and the right
place for it is a coda or the person's notes, not the main path.

---

## Considered and left out

- **D14 / E2 "your courses re-floored", said alone.** That is a staple (pointing at the courses).
  It becomes real only inside W1 and W2, where the same object does both jobs.
- **z = e^s, one exponent twice (P77, LM-D1, X12).** "Its speed is its slope" (P29) follows from
  arm k = a_k e^{k(ln R + it)}, but that is an identity, not a consequence, and the arm race does not
  weaken without it. Use it as W5's one-sentence bridge (R = e^σ is a growth rate), not as a weave.
- **P13, the constant-Q harmonograph.** Its input really is the ODE spiral e^{rt}, but its per-turn
  counts are not root radii (the map's FLAG), so a weave built on it would mislead.
- **FIR notch (P78, X8).** Pen-to-pin distance at R = 1 is |H|, so the notch is a root on the
  circle. That is the same fact restated, and its value is being *heard*, which is the across-senses
  weaver's job.
- **Eigenvalue braiding (RM-X3).** 2swap's *Quintic* owns that motion, so it would be a staple
  callback, not a weave.
- **Nyquist K/(s + 1)^3 (P75, X4), Jensen as Bode (P74).** These are the person's EE courses, not the
  viewer's. W6 takes the viewer's ODE version of the same event.
- **"No eigenvalue routine is finite" (CS-D3).** It needs Abel–Ruffini, which the video doesn't
  build, so it would be used before it is introduced.
