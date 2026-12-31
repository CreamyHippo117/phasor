# Round two: computer scientist (fresh outsider)

Lens tag **CS**. Question: *what computes this?* How do computers actually find and count roots,
how many samples a machine needs before it can trust a loop count, where floating point lies, and
whether the proof is a program. Only additions not already in `map.md`. Where an idea touches a map
entry, the id is cited and the new part is said.

Already in the map and **not repeated** here: Newton's flow and fractal (P55, P56, M15, H18),
homotopy continuation (W30, X14), "companion-matrix eigenvalues" as a one-line callback (D14, W31,
M40), the lasso root hunter (P57, K14, E21), the near-miss meter (P8), strobing the top arm (P3).

Every number below comes from `round2/computer_checks.py` (NumPy 2.x, mpmath for Wilkinson; run
`uv run python plans/spirograph-fta.work/round2/computer_checks.py`). "✓" = printed by that script.
History and attributions are marked **(check)**.

### The three findings worth the most

1. **A computer sampling the lap too coarsely reports the alias of harmonic n as the loop count.** A
   at R = 3 sampled N times a lap gives 1, 0, −1, −2, −3, −4, 1, 5, 5, ... for N = 4 ... 14 ✓: at 9
   samples it says the pen went round the pin **four times backwards**, the one thing a polynomial
   can never do (Q28). −4 is exactly where harmonic 5 lands when sampled 9 times (5 − 9). The count
   is right from N = 11 = 2n + 1 on, which is the Nyquist rate ✓. This is the wagon-wheel effect,
   which every viewer has seen on film.
2. **One matrix does three jobs, all in the viewer's linear algebra.** The "next power" matrix S
   (shift a list of numbers up one place; the last row works out the next one from the polynomial)
   (a) steps the recurrence x_{k+5} = −3x_{k+2} − x_k, (b) has the five roots as eigenvalues, with
   eigenvector (1, r, r^2, r^3, r^4) (✓ residuals ≤ 1.4e−14), and (c) under repeated multiplication
   (the power method) is Bernoulli's root finder: the ratio x_{k+1}/x_k creeps to −1.5094. **The
   biggest root wins a long recurrence just as the biggest arm wins a huge circle** (D4), and it is
   the discrete twin of "e^{rt} with the largest r wins" from their ODE course. S is the transpose
   of the companion matrix ✓, and `np.roots` works this way: its source reads `roots =
   eigvals(A)` ✓.
3. **Counting is digital and finding is analog.** Change one coefficient of Wilkinson's polynomial
   (z − 1)(z − 2)...(z − 20) by 2^−23 ≈ 0.00000012 and ten of its roots leave the real line (the root
   at 16 or 17 becomes 16.73 ± 2.81i) ✓. Yet the loop count on |z| = 30 reads 20 before and after ✓.
   An integer answer is a checksum: it survives rounding that wrecks the roots themselves.

---

## Q. Opening questions (12)

- **CS-Q1** Type `np.roots([1, 0, 0, 3, 0, 1])`: five numbers come back in 0.05 ms (this machine
  ✓). There is no formula for degree 5 (Q37). **So what did the computer do?** (It built a 5 × 5
  matrix and found its eigenvalues. The viewer has done that by hand.)
- **CS-Q2** **What is the dumbest machine that can count roots?** It needs only two bits of the pen's
  position (is it left or right of the pin? above or below?) and a counter. Could you build it out of
  lamps and switches? (2swap's redstone, this video's version.)
- **CS-Q3** **How many dots per lap before you can trust the count?** Draw the 5-loop curve with 9
  dots joined by straight lines and count: −4 ✓. With 11 dots: 5. Predict the threshold.
- **CS-Q4** Film a car wheel and it can look as if it turns backwards. **Can a film of a spirograph
  make a forward-only machine look as if it loops backwards?** (Yes, at 5 laps a second at 30 fps
  the z^5 arm appears to turn backwards at 5 turns a second ✓.)
- **CS-Q5** **Change one number in a polynomial by a ten-millionth: how far can the roots move?**
  (Wilkinson: from the real line to 2.8 off it ✓.) And how far can the loop count move? (Not at all,
  unless the circle was already close to a root.)
- **CS-Q6** A computer can never check that p(z) = 0 exactly: every number it holds is rounded. **So
  how can a computer ever be sure that a root exists?** (It counts loops, and a whole number has no
  rounding.)
- **CS-Q7** **Is "there is a root" a program?** Can the proof be turned into code that always halts
  with the roots to any number of digits you ask for? (Yes: the knob proof is a binary search, and a
  grid of squares makes it two-dimensional.)
- **CS-Q8** **Five guesses, five roots: what if every guess knew where the others were?** Can all
  five be found at once, like particles settling? (Durand–Kerner: 9 steps for A ✓.)
- **CS-Q9** In linear algebra you found eigenvalues by solving det(A − λI) = 0, a polynomial.
  **Your computer does it the other way round: to solve a polynomial it builds a matrix.** Why would
  anyone go that way?
- **CS-Q10** Iterate the rule "next = −3 × (the number three back) − (the number five back)" from
  any start and divide each term by the one before. **What number do the ratios settle on?**
  (−1.5094, A's real root, after about 240 steps to six digits ✓.)
- **CS-Q11** **Can a root finder get stuck forever?** Newton's method on z^3 − 2z + 2 from 0 hops
  0, 1, 0, 1, ... forever ✓, and so does every start within 0.05 of 0 (1000 of 1000 ✓). Can the
  loop counter be trapped like that? (No: it always halts with 3.)
- **CS-Q12** **How many yes/no questions does it take to pin down a root to six digits?** ("Are
  there 5 loops at this radius?") About 21 for A's outer radius ✓, the same as guessing a number
  between one and a million.

## D. Destinations (6)

- **CS-D1** **Counting is digital, finding is analog.** The loop count is a whole number, so small
  errors cannot nudge it; it changes only when an error is big enough to drag the curve across the
  pin. Roots are real numbers and can be wildly sensitive (Wilkinson; a fivefold root moves by 0.01
  when a coefficient moves by 1e−10 ✓). That is why the count is the trustworthy tool and why proofs
  and software both lean on it.
- **CS-D2** **The proof is an algorithm.** Knob proof = binary search on R (21 counts give 1.509410
  ✓); squares instead of circles give a 2-D binary search that corners all five roots of A to 10^−6
  after testing 416 squares, about 4 squares per root per binary digit ✓ (Weyl 1924 gave a
  constructive proof of this kind, check). No formula, and still a program that always halts. 2swap's
  Connect 4 point exactly: not an unbounded search, a procedure with a guaranteed end.
- **CS-D3** **The fundamental theorem and "every matrix has an eigenvalue" are one fact, read both
  ways.** det(A − λI) turns a matrix into a polynomial (the viewer's course); the companion / next-
  power matrix turns any polynomial into a matrix (what `np.roots` does). Corollary for a viewer of
  linear algebra: **since degree 5 has no formula, no eigenvalue routine can finish in a fixed number
  of steps for 5 × 5 matrices; every one of them iterates** (a standard numerical linear algebra
  fact, e.g. Trefethen & Bau, check wording).
- **CS-D4** **To count, sample faster than the fastest arm, and near a root faster still.** Far from
  roots, 2n + 1 samples per lap suffice (the Nyquist rate; A at R = 3 right from N = 11 ✓). Near a
  root the guaranteed number blows up: 38 samples at R = 3, 3,778 at R = 0.574, a hair inside the
  first root ✓. **How hard the counter has to work tells you how close a root is**: the effort map
  is a root map.
- **CS-D5** **The biggest root wins a recurrence as the biggest arm wins a circle.** Repeating a
  step (S, the recurrence, an ODE run forward) is dominated by the largest-modulus root; a huge
  circle is dominated by the top-power arm. Two "biggest wins" rules, one on each side of the
  polynomial: coefficients (arms) and roots (modes). Equal-modulus ties defeat both (the conjugate
  pair; x^2 + 1's recurrence 1, 0, −1, 0, 1 never settles ✓).
- **CS-D6** **A two-bit machine can prove the theorem.** The pen's quadrant (two signs) plus a
  counter is enough to count loops, as long as no step jumps more than a quarter turn (A at R = 3:
  safe from 22 samples ✓). The dumbest computer runs the proof; this is the video's redstone moment.

## P. Central pictures (13; fills / moves / proves)

- **CS-P1 ★ The connect-the-dots spirograph (aliasing).** Fills: A at R = 3, but the pen leaves
  only N glowing dots per lap, joined by straight chords; a big N dial and a big count by the pin;
  the true curve as a faint ghost. Moves: N steps down from 40: the chords cut corners but the count
  holds at 5 until N = 11; at N = 10 it flickers (each chord a half turn, so the direction is a coin
  toss); then 9 → −4, 8 → −3, 7 → −2, 6 → −1, 5 → 0 ✓, the chord polygon visibly winding
  **backwards** while every arm still turns forwards. Proves: a count from samples is only as good
  as the sampling; the miscount is the alias of harmonic 5 (5 − N); the safe rate is more than 2n
  samples a lap. The obvious picture draws more ink; this is its opposite, as little ink as possible.
- **CS-P2 The wagon wheel on the toy.** Fills: the arm chain at full size, rendered as a film at
  30 fps, frame ticks along the bottom. Moves: the crank speeds up: at 3 laps a second the z^5 arm
  sits on the frame rate's edge (±15 turns a second ✓); at 5 laps a second it appears to turn
  **backwards** at 5 turns a second, a z^4 arm would appear backwards at 10, and a z^3 arm sits on
  the edge (±15 ✓); the ink, one point a frame (6 points a lap), counts −1 ✓. Slow the crank: truth
  returns. Proves: the forbidden backward arm can be faked by sampling; the bridge from an everyday
  sight (wheels on film) to CS-P1. ~10 s bridge.
- **CS-P3 ★ The two-bit root counter (quadrant clicker).** Fills: the pen plane split by two lines
  through the pin into four quadrants in four muted tones; in the corner a ring of four lamps (the
  state) and a counter; optionally built as a crude block machine with two comparators. Moves: as
  the pen moves, the lamp lit is the pen's quadrant; each step to the next lamp anticlockwise adds
  one, clockwise subtracts one; at the end of the lap the counter reads 20 = 4 × 5 ✓; then sample
  coarsely: a step that jumps two quadrants at once (diagonally across the pin) lights red ("which
  way?"); at 6 samples a lap the machine reports −1 with **no** red light ✓ (it is fooled silently).
  Proves: winding needs only the signs of Re p and Im p; skipping a quadrant is aliasing; a step
  under a quarter turn (more than 4n samples, safe from 22 for A ✓) makes the dumbest machine
  exact. The fun costume: "you could build this in a block game."
- **CS-P4 The safe-bubble sampler (certified count).** Fills: the drawing at one R, each sample
  wearing a bubble of radius |p(t_j)| (the distance to the pin, so the bubble never contains it), and
  the step to the next sample shorter than the bubble. Moves: the knob creeps toward 0.575: the
  bubbles near the pin shrink and the samples crowd there; a counter shows how many samples the
  guarantee needs: 43 at R = 0.5, 258 at 0.56, 3,778 at 0.574 ✓; past the root it relaxes to 178
  at 0.6 and 36 at 0.8 ✓. Proves: a sampled count can be made certain (each step too short to reach
  the pin), and the cost explodes exactly at a root. The algorithm "smells" the root before it
  arrives.
- **CS-P5 Effort map (where the computer sweats).** Fills: a strip under the knob sweep: x = R, y =
  log of guaranteed samples. Moves: drawn as the knob turns: low plateau, a spike to the sky at
  0.575, low, spikes at 1.415 and 1.509 (1,388 at 1.4, 2,070 at 1.5, then 61 at 2 and 38 at 3 ✓).
  Proves: the cost of counting is a root detector; it complements P8 (near-miss meter) by being a
  cost, not a distance. The two strips are mirror images (cost ≈ speed / distance).
- **CS-P6 ★ The quadtree of loops (Weyl's machine).** Fills: the input plane fogged, one big square
  round all of A's roots, a tree diagram growing at the side, a "squares tested" counter. Moves:
  the spirograph runs round the square's edge (the arms no longer spin evenly: z walks a square);
  count 5; split in four; each child runs its own count; zero squares go dark; nonzero ones split
  again; first level keeps 3 squares, then 5 forever ✓; five little squares shrink toward the five
  gems, the digits of each root printing as it goes; 96 squares to 0.1, 216 to 10^−3, 416 to 10^−6
  ✓. Proves: the theorem becomes an algorithm that always halts; each split is one binary digit;
  cost grows with digits, not with luck. **Snag beat**: with the first square [−2, 2]^2 the first
  cut runs through the real root −1.509 itself: the lower-left square says 2, the upper-left says 1
  ✓ (nonsense: one each plus one on the line); the fix is to jiggle the grid (offset by 0.03), the
  algorithm's version of "the knob must not stop on a root" (C28). Unlike P57 (lassos): squares, a
  tree, a cost counter, the edge problem.
- **CS-P7 ★ Durand–Kerner swarm (five guesses at once).** Fills: input plane, five glowing guesses
  starting on a tilted spiral (0.4 + 0.9i)^k = 1, 0.4 + 0.9i, −0.65 + 0.72i, −0.91 − 0.30i, −0.10 −
  0.94i ✓, comet trails, faint gems where the knob found the roots. Moves: all five step at once
  by z_i ← z_i − p(z_i) / Π_{j≠i}(z_i − z_j); the first steps overshoot (max |p| 6.4, then 10.9,
  then 2.9 ✓), then they settle: 0.54, 0.04, 1.4e−4, then 2e−15 at step 8, done at 9 ✓; they never
  come closer than 0.44 to each other ✓. Proves: all roots can be found together; each guess
  "divides out" the others, which acts like a repulsion; the swarm lands exactly on the knob's
  gems. Weierstrass used this iteration in an 1891 proof of the theorem (check). On q it also takes
  9 steps and lands on radii 0.514 ... 1.511 ✓.
- **CS-P8 ★ The next-power matrix.** Fills: left a 5 × 5 grid S (ones just above the diagonal, the
  bottom row −1, 0, −3, 0, 0 taken from A's arms); right the plane. Moves: a column (1, r, r^2, r^3,
  r^4) of glowing powers enters; S shifts it up one place and the bottom row computes r^5 = −1 −
  3r^2; for a general r the result is not r times the column; slide r in the plane until it is: it
  locks exactly at the five gems (residual ≤ 1.4e−14 ✓); `np.roots` then appears as the one line
  that does this. The 2 × 2 case first: for x^2 + 1, S = [[0, 1], [−1, 0]], a quarter-turn matrix
  (its transpose [[0, −1], [1, 0]] is the companion ✓), the rotation they know, eigenvalues ±i ✓.
  Proves: roots of p = eigenvalues of a matrix built from its arms; the theorem is "every matrix has
  an eigenvalue" read backwards (CS-D3). Bridge cost: their own eigenvector definition, ~30 s.
- **CS-P9 Bernoulli's race (the recurrence that finds the biggest root).** Fills: a row of bars
  x_0, x_1, ... growing by about 1.5 each step and flipping sign, a ratio plot beneath converging to
  a dashed line at −1.5094. Moves: iterate; the ratio wobbles with a period of about 3 steps (the
  pair at 1.415, angle 123° relative ✓) while the wobble shrinks by 0.938 a step ✓, so it takes
  ~240 steps for six digits ✓ (slow because 1.415 is close to 1.509); then x^2 + 1: the bars go 1,
  0, −1, 0, 1 forever ✓ (two equal roots, nobody wins). Proves: the largest root dominates
  repetition (D5); equal moduli tie; it is the e^{rt} picture from ODEs made discrete (r^k).
- **CS-P10 Wilkinson's skyscraper arms.** Fills: the chain for (z − 1)...(z − 20) at R = 10.5:
  21 arms up to 2.3e25 long ✓ drawing a curve whose closest approach to the pin is 4.1e11 ✓ (the
  arms are ~57 trillion times longer than the gap); the camera has to zoom out 14 orders of
  magnitude to see the arms (a scale bar runs). Moves: nudge a_19 = −210 by 2^−23: roots 10 to 19
  burst off the axis in pairs (10.10 ± 0.64i, 11.79 ± 1.65i, 13.99 ± 2.52i, 16.73 ± 2.81i, 19.50 ±
  1.94i ✓); the count on |z| = 10.5 goes 10 → 11 and on 12.5 goes 12 → 13 ✓ (circles near the
  roots notice), on 30 stays 20 ✓. Proves: roots can be absurdly sensitive (ill-conditioned) and
  the count on a circle far away is not; huge arms cancelling to leave a pebble is where floating
  point loses digits (double precision rounding is 6.7% of the gap at R = 10.5 ✓; `np.roots` in
  double already returns 15.08, 15.95, 17.03, ... ✓).
- **CS-P11 The fivefold root shatters.** Fills: one gem at z = 1 holding five roots of (z − 1)^5.
  Moves: subtract 1e−10 from the constant arm: five roots spring out to a ring of radius 0.01 ✓
  (= (1e−10)^{1/5}); a circle of radius 0.1 round 1 reads 5 before and after ✓; one of radius
  0.005 reads 0 after ✓. Proves: a multiple root is the extreme of sensitivity (an error of size ε
  moves it ε^{1/m}); the count round a moderate circle is unmoved. A small sibling of CS-P10 with
  numbers a viewer can check.
- **CS-P12 Binary search on the knob.** Fills: the knob, two bracket marks, the staircase P5 faint
  behind. Moves: the knob no longer sweeps; it jumps: 2.225 (5)? 1.8375 (5)? 1.644 (5)? ... the
  brackets close on 1.509410 after 21 counts ✓; for the first jump 22 counts from [0, 3] give
  0.575075 ✓. Proves: because the staircase only climbs, halving works; each count is one binary
  digit; "the proof, run as a program". A short beat, best as a speed-up gag after the slow showcase
  sweep.
- **CS-P13 Run it backwards: roots → arms is easy.** Fills: five gems; each grows a two-arm machine
  (z − r_k). Moves: machines multiply pairwise (their arm lists convolve) and fold into one chain;
  out comes 1, 0, 0, 3, 0, 1 exactly (✓ to 10 digits); then try to run it forwards again (arms →
  gems): the machine stalls; no finite recipe (Q37). Proves: building a polynomial from its roots
  is a few multiplications; undoing it has no formula for n ≥ 5, so every root finder iterates. The
  asymmetry is the reason the knob proof matters.

## W. Ways of seeing (7)

- **CS-W1** Winding = net quadrant steps ÷ 4 of a two-bit state machine (the signs of Re p, Im p).
- **CS-W2** Winding from samples = Σ (small turn from one sample to the next) ÷ 2π; exact when every
  step turns less than half a turn; guaranteed when each step is shorter than the pen's distance to
  the pin (speed bound Σ k|a_k|R^k times the time step).
- **CS-W3** The count is a checksum: a digital output from an analog machine; errors smaller than
  the curve's distance from the pin cannot change it.
- **CS-W4** The miscount at too few samples is aliasing: harmonic n sampled N times a lap reads as
  n − N (or n mod N folded into the band); the wagon wheel.
- **CS-W5** Each proof as a program: knob = binary search; squares = quadtree (2-D binary search);
  d'Alembert's downhill = gradient descent, whose "a lowest point exists" step is the
  non-constructive part (D19); Durand–Kerner = all guesses updated in parallel.
- **CS-W6** Where an algorithm works hardest is where the roots are: certified sample density,
  quadtree depth, Newton's slow steps near a double root.
- **CS-W7** Two "biggest wins" rules: on a huge circle the top-power arm (from the coefficients);
  over many repetitions the top-modulus root (from the roots); the leash and the power method.

## M. The math (8 entries, each with numbers)

- **CS-M1** **Next-power matrix**: S shifts (x_0, ..., x_4) up and puts −a_0x_0 − ... − a_4x_4 last;
  S(1, r, ..., r^4) = r(1, r, ..., r^4) ⇔ p(r) = 0. For A, last row (−1, 0, −3, 0, 0). On screen as
  the 2 × 2 quarter-turn first. S^T = companion ✓; `np.roots` = `eigvals(companion)` ✓. Gershgorin
  discs of the companion give radius 4 = Cauchy's bound (M17) ✓, looser than the leash's 1.509.
- **CS-M2** **Sampling rule**: N > 2n far from roots (A at R = 3: right from N = 11 ✓; z^5 alone: N =
  10 is a coin toss, 11 right ✓); certified N = ⌈2π · Σk|a_k|R^k / min|p|⌉: 5 (R = 0.3), 43 (0.5),
  3,778 (0.574), 178 (0.6), 36 (0.8), 86 (1.2), 1,388 (1.4), 2,070 (1.5), 61 (2), 38 (3) ✓. Quadrant
  counter: steps under a quarter turn, N > 4n (A at 3: safe from 22 ✓).
- **CS-M3** **Alias law**: harmonic n sampled N times a lap appears at the frequency nearest to n in
  n + NZ inside (−N/2, N/2]; A at R = 3: N = 4 ... 9 give 1, 0, −1, −2, −3, −4 ✓ (the top arm is
  so long that the count equals its alias).
- **CS-M4** **Durand–Kerner**: z_i ← z_i − p(z_i)/Π_{j≠i}(z_i − z_j). A: 9 steps from (0.4 + 0.9i)^k
  to 2e−15 ✓; q: 9 steps ✓.
- **CS-M5** **Bernoulli / power method**: x_k ≈ c·r_1^k, ratio error ~ |r_2/r_1|^k = 0.9377^k ✓,
  predicted 215 steps for 1e−6, measured 241 ✓ (wobble period 2.92 steps ✓).
- **CS-M6** **Wilkinson**: a_19 = −210, 20! = 2,432,902,008,176,640,000 ✓; a_19 − 2^−23 gives the ten
  complex roots above ✓; root 9 → 8.917, root 20 → 20.847 ✓. Leash lemma for Wilkinson: the
  constant arm wins only for R < 0.20, the top arm only for R > 296 ✓; for every R between, no arm
  beats the rest, and the top two arms are within 1-8% of each other at R = 1.5, 5, 10.5, 15.5 ✓.
- **CS-M7** **Sensitivity of an m-fold root**: error ε moves it by ε^{1/m}: (z − 1)^5 − 1e−10 → ring
  of radius 0.0100 ✓.
- **CS-M8** **Cost counts**: Horner p = a_0 + z(a_1 + z(a_2 + ...)) costs n multiplications (5 for A;
  naive powers 15) ✓; bisection 21-22 counts for six digits ✓; quadtree 96/216/416 squares for 0.1 /
  10^−3 / 10^−6 ✓ (≈ 20 squares per binary digit, 4 per root); `np.roots` 0.05 ms at degree 5, 8 ms at
  100, ~1.9 s at 1000 on this machine ✓ (illustrative only).

## C. Cases (6)

| # | Case | What it adds |
|---|---|---|
| CS-C1 | A at R = 3 sampled N = 4 ... 14 times | the alias staircase 1, 0, −1, −2, −3, −4, 1, 5 ✓; a "backward" count from a forward machine |
| CS-C2 | z^5 alone sampled 10 vs 11 times | exactly at the Nyquist rate each step is a half turn: undecidable; 11 is safe ✓ |
| CS-C3 | x^2 + 1 as a matrix | its next-power matrix is the quarter-turn rotation; eigenvalues ±i; its recurrence 1, 0, −1, 0 never settles ✓ |
| CS-C4 | Wilkinson's (z − 1)...(z − 20) | ill-conditioning; skyscraper arms; no arm ever wins between R = 0.2 and 296 ✓ |
| CS-C5 | (z − 1)^5 − 1e−10 | fivefold root spreads to radius 0.01; counts at 0.1 unchanged ✓ |
| CS-C6 | z^3 − 2z + 2 | Newton trapped in a 0 ↔ 1 cycle from every start near 0 ✓; the loop counter on |z| = 2 just says 3 ✓ |
| CS-C7 | A with a root on a square's edge | the quadtree's counts go wrong (2 and 1) until the grid is jiggled ✓ |

## X. Connections (8)

- **CS-X1** `numpy.roots` and MATLAB's `roots` work by companion-matrix eigenvalues (numpy source ✓;
  MATLAB check); eigenvalues by the QR algorithm (Francis, ~1961, check).
- **CS-X2** **Abel–Ruffini ⇒ eigenvalue algorithms must iterate** (no finite formula for n ≥ 5).
- **CS-X3** **Weyl 1924, Brouwer**: constructive proofs of the theorem by exclusion / subdivision
  (check); intuitionism's demand that existence come with a construction.
- **CS-X4** **Weierstrass 1891 → Durand 1960 → Kerner 1966**; Aberth's refinement (all check).
- **CS-X5** **Daniel Bernoulli's method** (1728, check) = the power method on the next-power matrix.
- **CS-X6** **Wilkinson's "perfidious polynomial"** (rounding errors, 1959-63; essay 1984, check);
  conditioning, backward error; interval arithmetic and verified computing.
- **CS-X7** **Nyquist–Shannon sampling and the wagon-wheel effect**; sampling the curve at N roots of
  unity is a DFT of the arm list (the FFT draws the whole lap in N log N), linking D14's circulant.
- **CS-X8** **Smale, "The fundamental theorem of algebra and complexity theory" (Bull. AMS 1981,
  check)**: how many steps root finding costs; Schönhage's splitting circle and Pan's near-optimal
  algorithms (check). Also **Reed–Solomon decoding** (Chien search tries every point of a finite
  field for roots of the error locator: a brute-force spirograph, check).

## H. Things to hear (6)

- **CS-H1** **The computer's ear vs the true ear**: the pin's note (H3) worked out from N samples a
  lap; as N drops below 11 the note falls from harmonic 5 to a low, wrong pitch (|−4|, then 3, 2, 1,
  silence), audio aliasing and the miscount as one sound.
- **CS-H2** **Durand–Kerner chord**: five voices, pitch from each guess's angle; a lurch on the
  overshooting steps 1-3, then a glide into a held chord at step 9 (one beat per step).
- **CS-H3** **Quadtree printer**: one click per square tested, pitch rising with depth; five voices
  in parallel once the five squares separate; about 3.3 clicks a voice per decimal digit.
- **CS-H4** **Bernoulli's slow lock**: the ratio as a pitch that wobbles every ~3 steps and settles
  over ~240, beside Newton's digit-doubling run (H18): slow and steady vs fast and fragile.
- **CS-H5** **Stuck record**: Newton's 0, 1, 0, 1 as a two-note loop that never resolves; the loop
  counter answers with a single chime.
- **CS-H6** **Sampler Geiger**: one tick per certified sample; ticks thicken into a buzz as the knob
  nears a root (3,778 per lap at 0.574) and thin out after: you hear the computer sweat.

## T. Transitions (8)

- **CS-T1** **Ink → dots**: the pen's continuous trail thins into beads at sample times, then fewer
  beads, until the chords start winding backwards (CS-P1).
- **CS-T2** **Car wheel on film → the z^5 arm** spinning backwards on the same frame clock → the
  undersampled ink (CS-P2 → CS-P1).
- **CS-T3** **Arm bars → matrix row**: P30's bars rotate down into the bottom row of S; the
  matrix's eigenvalues drop as dots onto the plane exactly on the knob's gems (P30 → CS-P8 → P6).
- **CS-T4** **Smooth knob → jumping knob**: the showcase sweep (P4) replays as a binary search
  (CS-P12), brackets snapping shut.
- **CS-T5** **Circle → square → quadtree**: the knob's circle morphs into a square without crossing
  a root, the count unchanged (a homotopy in miniature), then splits in four (CS-P6).
- **CS-T6** **Quadtree's five squares → five swarm particles** (CS-P6 → CS-P7) or → factor ropes
  (P42).
- **CS-T7** **Durand–Kerner landing → tower beads**: the swarm's final positions lift up the tower's
  pole to the heights 0.575, 1.415, 1.509 (CS-P7 → P12).
- **CS-T8** **Five gems → product chain** (run backwards, CS-P13), then the chain → the toy.

## E. Endings (6)

- **CS-E1** **The one-liner**: `np.roots([1, 0, 0, 3, 0, 1])`, five numbers in 0.05 ms; the camera
  opens the call and inside is the 5 × 5 matrix whose eigenvalues are the five gems: their linear
  algebra course was the root finder all along.
- **CS-E2** **The dumbest computer proves the theorem**: the two-bit machine (four lamps, two
  comparators, a counter; block-game style) runs A on a small and a huge circle and lands on 0 and
  20 quarter-steps = 5 loops. The 2swap redstone echo, the fun costume at the end.
- **CS-E3** **Counting is solid, finding is fragile**: Wilkinson's roots fly off the axis while the
  counter on |z| = 30 reads 20 before and after; end on the integer.
- **CS-E4** **Five squares shrinking to 10^−6**, digits printing beside each root, "416 squares
  tested": no formula, a program that never fails.
- **CS-E5** **Two algorithms, one answer**: Weierstrass's swarm lands where the knob flashed; the
  knob proved they were there, the swarm went and got them.
- **CS-E6** **Run backwards**: five gems multiply into A's arms in a blink, and the reverse needs
  the whole video (CS-P13).

## B. Where the look breaks (7)

- **CS-B1** **Ink is continuous, computers only have samples.** The rendered trail is a polyline;
  with too few points it miscounts. `fourier.Epicycles` keeps 160 samples: for A that miscounts on
  narrow bands just past each root radius (0.57508-0.57530, 1.41538-1.41719, 1.50942-1.51111 ✓),
  less than a frame in a 40 s sweep, but a still frame there would show a wrong curve. The trail
  must sample more densely near the pin (put on the wish for a spirograph type).
- **CS-B2** **Frame rate is a sampling rate.** At 30 fps a degree-5 chain must crank under 3 laps a
  second (each arm under 15 turns a second), or arms visibly turn backwards ✓ (CS-P2). Fast
  "whirring" shots of the toy are not allowed to imply backward arms.
- **CS-B3** **The knob is sampled in time too.** The 4 of A lives only for 1.415 < R < 1.509: about
  0.76 s, 23 frames, in a 40 s log sweep from 0.1 to 3 ✓. Fine to see, but a faster sweep skips it,
  so the counter must be computed, not read off drawn frames.
- **CS-B4** **No drawn touch is exact.** On screen the pen never lands on the pin; the flash is placed
  by computing the root, not by the drawing. In floating point "p = 0" is never seen; the count is.
- **CS-B5** **The toy draws a whole lap serially; a computer never would.** Software takes about 2n
  samples (or guaranteed counts) and works on many circles or squares in parallel; the spirograph is
  the proof's picture, not the algorithm's.
- **CS-B6** **Squares break the gears.** On any loop that is not a circle (the quadtree's squares,
  the lasso of P57), z no longer turns at a steady rate, so the arms stop spinning evenly; the
  spirograph look survives only on circles. Say it when the circle becomes a square.
- **CS-B7** **Skyscraper arms cannot be drawn.** Wilkinson's chain needs 14 orders of magnitude
  between arm and gap; any picture of it is a log-scaled stand-in, said once.

## K. Crossings (5, citing map ids)

- **CS-K1 Two-bit clicker (CS-P3) on Gauss's two curves (P61, M10) and the tripwire (P17).** The
  clicker's four lamps are the four regions cut out by Gauss's blue (Re p = 0) and orange (Im p = 0)
  curves, pulled back to the input circle: as z walks |z| = R, the lit lamp changes exactly when z
  crosses a Gauss curve. Shows: Gauss's 1799 picture is the state diagram of the dumbest root
  counter, and P17's ray is one of its two bits. Proves: 2n doors of each colour far out = 4n lamp
  steps = n loops (A: 20 steps, 5 loops).
- **CS-K2 Aliasing (CS-P1) on the pin's ear (H3, P73 bugle).** Play the bugle from N samples a lap:
  above 2n + 1 the melody climbs 0 → 2 → 4 → 5; below, the last notes fold back to wrong low notes
  in the same pattern as the count (−4 at N = 9 ✓). Shows: the Nyquist rate for hearing the note and
  for counting the loops is the same number. Proves: the count is a frequency (W5), and sampling
  limits it like any frequency.
- **CS-K3 Bernoulli's race (CS-P9) on the dog on a leash (P27, D4) and the reversal (K13).** The
  leash says the top arm wins for R > 1.5094; the recurrence's ratio converges to −1.5094: the same
  number, from opposite ends (coefficients vs repetition), because the leash fails exactly where the
  arms close into a triangle at the real root. Run the recurrence on A's reversed arm list (K13) and
  aims at 1/0.575 = 1.739 instead (the reversed polynomial's top roots, ✓), which would find A's
  smallest roots (inverse iteration), except that they are a conjugate pair of equal modulus, so the
  ratio never settles (still swinging between −1.55 and 3.19 after 2,000 steps ✓): the pair problem
  (B10) from the algorithm's side.
- **CS-K4 Wilkinson's arms (CS-P10) on the arm race (P29).** On the log chart Wilkinson's 21 lines
  form an almost flat roof: no arm is ever green between R = 0.2 and 296 ✓, all 20 roots sit in that
  amber band, and the top two arms stay within 1-8% ✓. Shows: when no arm wins anywhere, roots are
  packed and fragile; the arm race predicts ill-conditioning. Proves: where the leash is silent, the
  roots are sensitive.
- **CS-K5 Durand–Kerner swarm (CS-P7) on the coefficient slider (K3, q → A).** Run the swarm while
  0.4i shrinks to 0: q's five landing spots slide, and two pairs converge to mirror positions of equal
  modulus (0.514 and 0.642 → 0.575; 1.386 and 1.448 → 1.415). Shows: the double jump of A is two
  swarm particles being pulled into mirror places. Proves: pairs come from symmetry of the arms, seen
  as particles.

---

## Notes for the weavers and the teacher

- **Introduce, then use.** Aliasing needs a 10 s bridge from the wagon wheel (CS-P2) before CS-P1;
  "sampling" in one phrase ("a computer only looks at the pen now and then"). The next-power matrix
  needs the viewer's own eigenvector definition and the 2 × 2 rotation case before the 5 × 5;
  "rearranging" for nothing, since S(1, r, ..., r^4) = r(...) is read off row by row. Durand–Kerner's
  formula can stay off screen (said as "each guess corrects itself, divided by how far it sits from
  the others").
- **Math on screen candidates** (few, earned): N > 2n beside the dot spirograph; the matrix S with its
  bottom row coloured as A's arms; −4 = 5 − 9 written once under the backward polygon.
- **Fun costumes from this lens**: the two-bit lamp machine (CS-P3, CS-E2) is the strongest 2swap-
  redstone echo; the backward polygon (CS-P1) is a joke on a true statement ("the computer swears it
  went backwards four times").
- **Strongest for the ★ list**: CS-P1, CS-P3, CS-P8, CS-P6, CS-P7.
