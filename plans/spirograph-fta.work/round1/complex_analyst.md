# Round 1, complex analyst (home field)

Lens: what a polynomial on a circle is really doing; why exactly n; minimum modulus and
d'Alembert's lemma; |p| as a landscape with n pits; what is special about polynomials (vs
e^z, z̄, sin z); every step seen with arrows. The spirograph stays the vehicle; each picture
below says how it serves it. Quantity, not judgement. Every number was checked with NumPy
(script: `/tmp/claude-0/s/941267601588/scratchpad/ca.py`; results quoted inline).

---

## 1. Opening questions (each is a question the viewer can try to answer before the reveal)

1. "Here is a toy: arms on arms, each spinning faster than the last. I turn one knob. How
   many times will the pen loop round the centre pin?" (Predict 0? 5? The answer changes as
   the knob turns, in jumps.)
2. "x² + 1 had no roots, so we invented i. Does x⁵ + 3x² + 1, or some monster of degree
   100, force us to invent *another* number? Or did i finish the job?"
3. "Can the pen's loop count go from 0 to 5 smoothly, like 0, 0.5, 1, ...? What would a
   half loop round a pin even mean?" (It can't; the count is a whole number, so it must jump,
   and the question is what makes it jump.)
4. "The pen just passed exactly through the pin. What does that *mean* about the
   polynomial?" (p(z) = 0 at that point of the circle: we drew a root.)
5. "Stand anywhere on the plane where p isn't zero. Is there always a step you can take that
   makes |p| smaller?" (Yes, for a polynomial: d'Alembert. And the answer for |z|²+1 is no.)
6. "e^z is a polynomial with infinitely many arms. Is it ever zero?" (Never. So where did
   the argument break? Predict.)
7. "If the biggest arm always wins on a huge circle, why did the toy loop 2, then 4, then 5,
   and never 1 or 3?" (Real coefficients: mirror symmetry, zeros in conjugate pairs.)
8. "Shrink the circle to a dot around a point. How many loops does the pen make?" (0 unless
   the dot sits on a zero; one loop round a simple zero: the local zero detector.)
9. "Every matrix you met in linear algebra had eigenvalues, if you allowed complex ones. Who
   promised you that?" (det(A − λI) is a polynomial in λ; the FTA did.)
10. "Your ODE course said: guess e^(rt), get a polynomial in r, take its roots. What if the
    polynomial had had no roots?" (It always has n; the course leaned on this theorem.)
11. "Draw a curve with a pen tied to arms; how many times does the drawing wind? Could you
    tell just by looking at the *fastest* arm?" (On a big circle yes: n.)

## 2. Destinations (what the viewer could understand or feel at the end)

Obvious first:
1. **Every polynomial of degree n ≥ 1 has a zero**, and counting the jumps of the loop count
   gives exactly n (counted with multiplicity).
2. **The loop count is a zero counter.** The number of times p(circle) winds round 0 equals
   the number of zeros inside the circle. A detector you carry round any loop.
3. **A loop cannot change its count without passing through the pin.** Whole numbers can't
   change gradually; the only way to change is to touch. (A 2-D intermediate value theorem.)

Past the obvious:
4. **|p| has no valleys except zeros.** From any point where p ≠ 0 there is a downhill step
   (d'Alembert's lemma), so the lowest point of |p| is a zero. A second proof, same picture,
   that the viewer can feel with their feet: the landscape has exactly n pits and n − 1
   passes, and no false bottoms.
5. **Why polynomials are special:** finitely many arms, *all spinning the same way*, and the
   fastest one is eventually the longest. Break any of the three and the theorem dies:
   - e^z: infinitely many arms, no last arm; its zeros "run away to infinity";
   - |z|² + 1 = z·z̄ + 1: an arm that grows but does not spin; never zero;
   - z̄: an arm spinning backwards; it winds −1.
6. **i finished the job.** You invented one number to solve x² + 1 = 0; after that, no
   polynomial equation (even with complex coefficients) ever needs another. "Algebraically
   closed" said in plain words.
7. **Your old courses were standing on this theorem:** every n-th order linear constant-
   coefficient ODE has n exponentials e^(rt) (with multiplicity), and every n×n matrix has an
   eigenvalue. Both are FTA in disguise. (Strong for this viewer.)
8. **A feeling:** the roots are not found, they are *trapped*. We never compute one; we only
   prove the net can't be pulled in without catching n of them.
9. **Downhill is Newton:** walking downhill in the clever direction makes the pen slide in a
   straight line into the pin. Root-finding is this picture run as a machine.

## 3. Central pictures (frame, motion, what it proves)

**P1. The spirograph itself (the vehicle).**
- Frame: full frame, pin at centre. A chain of glowing arms tip to tail from the pin: arm k
  has length |a_k| R^k and turns k times per lap. The pen trail is the prism stroke,
  spectrum along the curve (hue = time around the lap, so a loop is visibly one colour
  cycle). A small inset dial in a corner shows the input circle |z| = R with a dot going round.
- Motion: the dot laps the small circle; arms spin; the pen draws p(Re^{it}). Then the knob
  R turns slowly and the whole drawing breathes.
- Proves: the winding count is readable by eye; on tiny R it is 0 (constant arm dominates),
  on huge R it is n (z^n arm dominates).

**P2. The knob sweep with crossing flashes (the proof as a film).**
- Frame: P1 full size; a thin vertical "R ruler" at the screen edge with a counter (0, 2, 2,
  4, 5 for z⁵+3z²+1) and a staircase plot growing beside it.
- Motion: R rises steadily; the drawn curve deforms continuously; at R = 0.575 the curve
  sweeps over the pin (flash, a chime), count 0 → 2; at 1.415 → 4; at 1.509 → 5. Between
  flashes, the count holds no matter how wild the curve gets.
- Proves: the count changes only when the curve touches the pin (= a zero on the circle);
  start 0, end n, so the jumps add to n.

**P3. The dog on a leash (why big circle = n loops; Rouché as a walk).**
- Frame: the pen split in two: the "walker" = top arm a_n z^n (a big clean circle wound n
  times) and the "dog" = everything else, a leash from walker to pen. A ring around the
  walker shows the leash's maximum length.
- Motion: as R grows past the point where R^n > Σ|a_k|R^k, the leash ring shrinks relative to
  the walker's distance from the pin and never contains the pin again. The walker goes round
  n times, so the dog must too.
- Proves: on a big circle the loop count is exactly n. Worked number: for z⁵+3z²+1 the
  walker wins once R⁵ > 3R² + 1, i.e. R > 1.5094 — which is *exactly* the largest zero
  (−1.5094), because at z = −R all the arms line up against each other (the bound is tight
  here: a nice "that's not a coincidence" beat). For z³ + 2iz + 1 the walker wins above
  R = φ = 1.618 (R³ = 2R + 1 factors as (R+1)(R²−R−1)): a golden-ratio wink.
- Same picture at small R, roles swapped: the constant arm is the walker standing still, the
  rest is the dog. Walker wins if 1 > 3R² + R⁵, i.e. R < 0.561 (true first zero at 0.575):
  no loops, no zeros inside.

**P4. The |p| landscape built by the knob (a lathe).**
- Frame: 3D, camera low over the plane; |p| as height, prism-coloured by phase (hue = arg p).
- Motion: as the knob sweeps R, the pen's distance |p(Re^{it})| is lifted as a ring of
  height above the circle |z| = R; ring after ring stacks into the surface (the knob *turns*
  the surface like a lathe). Crossing flashes in P2 become the pits appearing.
- Proves: the zeros are pits touching the floor; the surface rises like R^n far away (the
  big arm), so a lowest point must exist inside; d'Alembert says it is on the floor.

**P5. d'Alembert's little circle (from anywhere you can walk downhill).**
- Frame: zoom into any point z₀ with p(z₀) ≠ 0. Main view: the pen's own little spirograph
  for a tiny circle around z₀: p(z₀ + εe^{iθ}) ≈ p(z₀) + c ε^k e^{ikθ}. That is one big fixed
  arm (p(z₀)) plus one tiny arm spinning k times.
- Motion: the tiny arm sweeps a little circle around the tip of the big arm; it must, at
  some angle, point straight back toward the pin. Mark that angle: that is the downhill
  direction. Step there; |p| drops; repeat.
- Proves: no point with p ≠ 0 is a bottom. Only works because the tiny arm *spins* (c ≠ 0
  for some k, since p is not constant). Worked: z⁵+3z²+1 at z₀ = 0.3: |p| = 1.272; step
  −0.05 gives 1.188 (downhill), +0.05 gives 1.373, +0.05i gives 1.268. At z₀ = 0 (a saddle,
  p'(0) = 0, p ≈ 1 + 3h²) the tiny arm spins *twice*, so there are two downhill directions,
  ±i, pointing at the zeros ±0.575i.

**P6. Flooding the landscape (level sets, pits and passes).**
- Frame: top-down view of the plane in phase colour; contour |p| = c drawn as a glowing
  shoreline; c is "the water level".
- Motion: c rises from 0: n tiny ovals appear around the n zeros; they grow and merge at
  passes (saddles where p' = 0). For z⁵+3z²+1: 5 ovals; the pair at ±0.575i merge at c = 1
  (the pass at z = 0), the next merges at c = 1.760 (passes at 0.531 ± 0.920i), last at
  c = 3.033 (pass at −1.063); then one shoreline, round like a circle, wound with the
  z⁵ arm's shape.
- Proves: n pits and n − 1 passes; no false bottoms (no shoreline is ever born except at a
  zero). Pairs with P2: the knob circle and the shoreline are two different nets.

**P7. Phase colouring + the circle (the prism look as a zero counter).**
- Frame: domain-coloured plane (hue = arg p), the house prism look. The knob circle drawn on
  it in white.
- Motion: a probe walks the circle; a strip below reads the hues passed. Count full colour
  cycles = loop count. Grow the circle: each time it swallows a point where all colours meet,
  the cycle count goes up by one.
- Proves: the spirograph's winding = the number of colour wheels inside. The pen trail of P1
  is literally this strip of colour, wrapped round the pin. Gives the landscape-free view.

**P8. Factor arrows (why each zero contributes exactly one turn).**
- Frame: the input plane with the n zeros as small pins; an arrow from each zero to the
  moving dot z.
- Motion: the dot laps the circle; arrows from zeros inside the circle swing all the way
  round (one turn each); arrows from zeros outside just wobble and come back.
- Proves: since p = a_n(z − r₁)…(z − r_n) and multiplying adds angles, the pen's angle is
  the sum of the arrows' angles: loop count = number of zeros inside. Uses only "multiplying
  rotates". Note: it assumes the factorisation, so it is the *why the counter counts*
  picture, not the existence proof; place it after the theorem or for known-root cases.

**P9. The Newton slide (downhill done right).**
- Frame: two panels sharing the stage: the input plane (dot moving) and the output (pen).
- Motion: the dot moves in the direction −p/p'; the pen slides along a *straight ray* into
  the pin, shrinking like e^{−t}. Checked: from z₀ = 0.3 + 0.4i on z⁵+3z²+1 the pen's
  angle stays fixed (change −2·10⁻⁵ rad) and p/p₀ = 0.04978 ≈ e^{−3} after t = 3; the dot
  is then at −0.007 + 0.565i, closing on the zero at −0.018 + 0.575i.
- Proves: d'Alembert's direction is computable, and it ends at a root: root finding is this
  picture.

**P10. The failure gallery (what's special about polynomials).**
- Frame: same spirograph, swapped arms.
- e^z: infinite chain of arms R^k/k!; on any circle the pen's angle is R sin t, which goes
  up and comes back: 0 loops at R = 1, 5, 20. Truncate at degree N and it loops N times,
  but only on circles beyond where its zeros live (degree 10: zeros at radius 3.6–6.6;
  degree 20: 6.5–14.2; degree 40: 12.1–30.8): the zeros flee as arms are added.
- z·z̄ + 1: the "z·z̄" arm grows like R² but never turns; 0 loops for all R, never zero.
- z̄: the arm turns backwards, winding −1. z² + 2z̄³: R = 0.5 gives 0, R = 3 gives −3.
- sin z: loops 1, 3, 5, 7 at R = 1, 4, 7, 10: jumps forever (zeros at kπ), no final count.
- Proves: the three ingredients (finite, all forward, top arm wins) each matter.

**P11. Mirror symmetry (why the jumps come in twos).**
- Frame: P1 with a faint horizontal mirror line.
- Motion: with real coefficients, the drawn curve is its own mirror image (p(z̄) = conj
  p(z), checked). When it touches the pin, it touches at two mirrored moments at once:
  double flash, count +2. Swap to z³ + 2iz + 1 (complex coefficient breaks the mirror):
  single flashes at R = 0.484, 1.302, 1.586; counts 0, 1, 2, 3 at R = 0.3, 1.0, 1.45, 2.0.
- Proves: the double jump isn't a bug; it is a theorem (conjugate pairs) seen as symmetry.

**P12. The 100-arm toy (random polynomial ending).**
- Frame: dense, beautiful spirograph with 101 random complex arms; the R ruler.
- Motion: knob turns; nothing… nothing… then near R = 1 a storm of crossings, count racing
  to 100. Checked (seed 1): 93% of the 100 zeros lie in 0.9 < |z| < 1.1, median radius 1.003.
- Proves: n jumps, always, even for a monster; and an unpredicted bonus fact (random roots
  hug the unit circle).

## 4. Ways of seeing each insight

**"The count can only change when the curve touches the pin."**
- Rubber band round a nail: you can stretch it anywhere, but to unwind it you must lift it
  over the nail.
- A dog's leash wrapped round a lamppost: the count of wraps doesn't care how the dog wanders,
  only whether it crosses the post.
- Colour wheel reading (P7): the count of colour cycles is a whole number; a small change of
  circle changes the hues a little; a whole number that changes a little doesn't change.
- Angle bookkeeping: track the pen's angle continuously as an odometer; after one lap it has
  turned 2π·W. Nudge R: the odometer reading moves a little; but it must be a multiple of 2π.
  The only escape is when the angle is undefined: pen on the pin.

**"Big circle → n loops."**
- The biggest arm wins (P3 dog-on-leash).
- Zoom out: on a huge circle p(z) looks like z^n with a little fuzz; z^n winds n times
  literally (the viewer knows z^n turns n times as fast).
- Hearing: the pen's phase rate averages n times the lap rate (P-sound below).
- Landscape far away: |p| ≈ |a_n|R^n, a bowl whose phase spins n times round its rim.

**"No false bottoms" (d'Alembert).**
- The tiny spinning arm at the tip of a big arm always points backwards at some moment (P5).
- Flooding: every lake is born at a zero (P6).
- Feet: a marble placed anywhere on |p| rolls until it hits the floor; it never gets stuck in
  a dip above the floor (it can balance on a pass, but a nudge sends it down).
- Contrast: |z|² + 1 is a bowl whose bottom is at height 1: a false bottom, because the
  arm there doesn't spin.

**"Why exactly n" (not just "at least one").**
- Jumps from 0 to n sum to n (P2).
- Factor arrows: each zero inside adds one turn (P8).
- Once one zero r is found, divide out (z − r): degree drops by one; repeat n times.
  (Polynomial long division is on the viewer's list.)
- The n pits of the landscape / n colour wheels in the phase plot.

**"What polynomials have that others don't."**
- Finite chain: there is a last, fastest arm (vs e^z).
- All arms spin forward: no z̄ (vs z̄, z·z̄).
- Shape: the top arm eventually is the longest (R^n beats R^k for k < n).

## 5. The math (named results, worked numbers, callbacks)

Named results (a few; each earned by a picture):
- **Fundamental theorem of algebra** (d'Alembert 1746 attempt, Gauss 1799, Argand 1806's
  minimum-modulus proof is essentially P4+P5).
- **Winding number** (introduced from the pen: "how many times the drawing goes round the
  pin"), then the **zero counter**: winding of p on |z| = R = zeros inside. (The argument
  principle, never named as such or named once for the person.)
- **d'Alembert's lemma** / minimum modulus: if p(z₀) ≠ 0, some nearby z has |p(z)| < |p(z₀)|.
- **Rouché, as the dog-walking lemma:** if the leash is always shorter than the walker's
  distance to the pin, dog and walker wind the same number of times.
- Optional: **Cauchy's bound**: all zeros lie in |z| < 1 + max|a_k/a_n| (for z⁵+3z²+1: 4;
  the true largest is 1.509; the leash bound gives the sharper 1.5094).

Worked numbers (all checked):
- z⁵ + 3z² + 1: zeros at radius 0.5751 (×2), 1.4154 (×2), 1.5094. Loop counts 0, 0, 2, 2,
  4, 5, 5 at R = 0.3, 0.5, 0.8, 1.2, 1.45, 1.6, 3. Arm lengths: R = 0.3 → (1, 0.27, 0.0024);
  R = 1 → (1, 3, 1); R = 3 → (1, 27, 243).
- Leash bounds for z⁵+3z²+1: no zeros below 0.561, all five inside 1.5094.
- z³ + 2iz + 1: single jumps at 0.484, 1.302, 1.586; counts 0,1,2,3; top arm wins above φ.
- z⁶ − 1: loops 0 at R = 0.9 and 6 at R = 1.1; all six zeros on the unit circle: one jump of
  six (the roots of unity — a callback if the video meets them).
- (z − 1)²(z + 2): counts 0, 2, 3 at R = 0.5, 1.5, 3: a double root jumps by two.
- Pen phase speed: averaged over a lap on R = 3 for z⁵+3z²+1, d(arg p)/dt = 5 × lap rate.
- Critical points of z⁵+3z²+1 (p' = 5z⁴ + 6z = 0): 0, −1.063, 0.531 ± 0.920i; |p| there 1,
  3.033, 1.760: four passes for five pits.

Results the viewer knows, written beside new ones (callbacks):
- Euler: e^{iθ}, so z = Re^{it} and z^k = R^k e^{ikt} (arm k turns k times per lap).
- ODE: characteristic polynomial of y⁽ⁿ⁾ + … = 0 has n roots r → n solutions e^{rt}.
- Linear algebra: det(A − λI) has degree n → an eigenvalue exists over ℂ.
- Quadratic formula: z² + 1 → ±i, the case where i was invented; d'Alembert's two downhill
  directions at 0 point straight at ±i.
- Real line: odd-degree real polynomials have a real root by "it changes sign, so it crosses
  zero"; the spirograph proof is the same idea one dimension up (a loop that changes
  winding must cross the pin).

## 6. Cases to test it on

1. z⁵ + 3z² + 1 (house case: double jumps from mirror symmetry).
2. z³ + 2iz + 1 (single jumps; simple coefficients; golden ratio aside).
3. z² + 1 (the founding case; zeros at ±i; the d'Alembert saddle at 0).
4. z⁶ − 1 (all zeros on one circle: a jump of six at once; the curve passes through the pin
   six times in one frame).
5. (z − 1)²(z + 2) (double root: jump of two without symmetry; the curve *kisses* the pin and
   the pen loops twice round it locally).
6. z^n alone (one arm, a circle wound n times; every zero at the centre: the count jumps
   0 → n at R = 0⁺).
7. e^z (never zero, never loops), and its truncations (zeros running away).
8. z·z̄ + 1 and z̄ (the non-polynomials).
9. sin z (counts 1, 3, 5, 7… forever).
10. Random degree 100 (93% of zeros within 10% of the unit circle).

## 7. Connections

- **Fourier:** p(Re^{it}) = Σ a_k R^k e^{ikt} is a finite Fourier series with only
  non-negative frequencies; the spirograph is its epicycle drawing. The knob R multiplies
  harmonic k by R^k: a "tilt" EQ that boosts high harmonics. Winding n = the top harmonic
  winning.
- **ODEs:** every constant-coefficient linear ODE solves completely as a sum of e^{rt}
  because of this theorem; a damped oscillator's two roots are the two pits.
- **Linear algebra:** eigenvalues exist (over ℂ); the reason rotation matrices "have no
  eigenvectors" in ℝ² but do in ℂ² is x² + 1.
- **Newton's method / root-finding (P9):** downhill direction = Newton direction; Newton
  fractals live in the same phase picture.
- **Signals (EE, the person's own route):** zeros of a filter's transfer function; the
  Nyquist stability criterion *is* this loop count (encirclements of −1). Mention for the
  person; the viewer may know "Nyquist" from signals at most by name.
- **Gauss 1799:** his proof drew the curves Re p = 0 and Im p = 0 and showed they must cross;
  in the spirograph, a zero is when the pen is on both the horizontal and the vertical line
  through the pin at once.
- **Quaternions:** x² + 1 has infinitely many quaternion roots; the "arms rotate in one
  plane" is what keeps the count exact. (Probably left out; flagged.)

## 8. Things that can be heard

1. **Each arm is a harmonic.** Arm k is a tone at k × base frequency, loudness |a_k|R^k: the
   polynomial on a circle is a chord of harmonics 0…n. Turning the knob, the timbre slides
   from a drone (the constant arm, DC = silence or a low hum) to bright (the n-th harmonic).
2. **The winding as pitch.** Drive an oscillator whose phase follows arg p: its average
   frequency is (loop count) × (lap rate). Small circle: no pitch (wobble); big circle: the
   n-th harmonic. Each crossing is a sudden step up in pitch (+1 or +2 harmonics).
3. **Chime at every crossing**: a bell when the curve passes the pin; z⁵+3z²+1 rings twice
   at once at 0.575 and 1.415 (or a two-note chord), once at 1.509; total five rings.
4. **|p| as loudness**: the pen's distance from the pin as volume; a near-miss is a dip into
   near silence (the "almost a root" moment), a hit is true silence, then a chime.
5. **Downhill as a falling tone**: the Newton slide P9 as a glissando with exponential decay
   in loudness (p shrinks like e^{−t}) and constant pitch (the angle doesn't change).

## 9. Transitions (one picture becomes the next)

1. **P1 → P4 (spirograph to landscape):** lift the pen's distance from the pin as height
   above the input circle; the knob sweep stacks rings into the |p| surface. The spirograph
   becomes the lathe.
2. **P1 → P7 (spirograph to phase plane):** colour the pen trail by its angle (hue = arg p);
   unwrap it back onto the input circle; sweep R; the plane fills with colour.
3. **P2 → P5:** freeze at a crossing; zoom into the input point where it happened; the
   circle shrinks to a tiny circle round that point: the tiny-arm picture.
4. **P4 → P6:** tilt the camera to top-down; turn on water.
5. **P3 → P10:** keep the leash picture, swap e^z in: there is no last walker (every arm
   eventually is overtaken by the next), so the leash never settles.
6. **P8 → P2:** the arrows from zeros to dot are the same arrows whose angles the pen adds:
   the factor arrows merge, by multiplication (angles add, lengths multiply), into the one
   pen arrow.

## 10. Endings

1. **The ledger reassembled:** loop count = zeros inside; small circle 0; big circle n; can't
   change without crossing → n zeros. Then the ODE and eigenvalue callbacks written beside.
2. **The 100-arm storm** (P12): a monster polynomial, a huge tangle, and still exactly 100
   rings, almost all near R = 1.
3. **Run the knob backwards:** five chimes in reverse as the net closes round the zeros at
   the pits; land on the five pits glowing in the phase plane.
4. **"i finished the job":** back to x² + 1 = 0 from the opening; the toy for x² + 1 loops
   0, then jumps 2 at R = 1, then 2 forever; we invented one number and it was enough.
5. **The failure gallery as epilogue:** e^z's zeros fleeing to infinity, the backwards z̄ arm:
   what it takes to be a polynomial, seen as a toy that won't loop.
6. **Downhill to the roots:** drop marbles all over the landscape; each rolls (Newton slide)
   into one of n pits; colour the plane by which pit: a Newton basin picture (fractal
   boundary), the beauty-later payoff in the prism look.

## Where the spirograph look breaks (say so on screen/voice)

- A real spirograph has fixed gear ratios and fixed arm lengths; ours has arm k turning
  exactly k times per lap and lengths |a_k|R^k that all change when R turns. It is an ideal
  linkage, not the toy.
- Complex coefficients: arm k starts at angle arg(a_k), not upright; a real spirograph
  can't phase-shift gears freely (a linkage can).
- The d'Alembert/landscape part is not a spirograph at all; it reuses the toy only for the
  tiny-circle picture (P5). Honest bridge: "the same toy, on a tiny circle."
