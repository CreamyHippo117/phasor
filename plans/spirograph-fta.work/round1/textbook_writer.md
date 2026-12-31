# Round 1, textbook writer: the proofs at this viewer's level, the bridges, the numbers

Lens: craft. Which few named results carry the idea, which bridges the viewer needs from
what they know, which numbers they can check, and where the honest gaps are. Quantity, no
judging. Every number below was recomputed with NumPy
(`/tmp/claude-0/s/941267601588/scratchpad/tw_checks.py`, `tw_more.py`, `tw_search3.py`:
winding by summing angle steps over 200,000 samples, roots by `np.roots`).

Hero polynomial throughout: **p(z) = z⁵ + 3z² + 1** (three arms: a fixed arm of length 1, an
arm of length 3R² turning twice a lap, an arm of length R⁵ turning five times a lap).

---

## 0. The skeleton the other branches hang on

### The bridges (from the viewer's list to the pen's path), in order

1. **A complex number is an arrow** (they have it). Adding is tip to tail; multiplying rotates
   and scales. One sentence, one picture, no time spent.
2. **Walking a circle is Euler.** z = Re^{it}: an arrow of length R turning once as t goes
   0 → 2π. Callback written beside it: e^{iθ} = cos θ + i sin θ from their ODE course.
3. **z^k turns k times as fast.** z^k = R^k e^{ikt}: length R^k, k turns per lap. They know
   "z^k turns k times as fast as z"; the new piece is the length R^k (small R shrinks it
   brutally, big R blows it up). Ten seconds: z, z², z³ drawn side by side for one lap.
4. **A coefficient sets the arm's length and starting angle.** a_k z^k = |a_k|R^k e^{i(kt+φ_k)}:
   multiplying by a_k rotates and scales, which they know. Real positive a_k: the arm starts
   pointing right.
5. **A polynomial is the arms tip to tail.** p(Re^{it}) = Σ a_k R^k e^{ikt}. The pen at the end
   of the chain draws the curve. This is the spirograph equation; it is a finite Fourier
   series in t (callback for those who know Fourier: the arms are the harmonics).
6. **Loops round the pin are a whole number** (the winding number, introduced as the thing
   before the name; section 4).

### The named results (the few that carry it)

| # | Name on screen | Plain statement | Who needs it |
|---|---|---|---|
| R1 | loops (winding number) | how many times the pen goes round the pin in one lap, counted anticlockwise | everyone; built from the picture |
| R2 | the dog on a leash | if the leash is always shorter than the owner's distance to the pin, the dog loops the pin as often as the owner | the two ends of the knob |
| R3 | loops can't creep | the count is a whole number and the drawing changes smoothly, so the count changes only when the curve passes through the pin | the middle of the knob |
| R4 | **Fundamental Theorem of Algebra** | a degree-n polynomial has n complex zeros (counted with repeats) | the destination |
| R5 | factor theorem (callback) | if p(r) = 0 then p(z) = (z − r)·q(z) with q one degree lower | gets from "one zero" to "n zeros" |
| R6 | conjugate pairs | real coefficients ⇒ p(z̄) = conj p(z) ⇒ zeros come in mirror pairs | explains the jumps of two |
| R7 | loops = zeros inside | (after R4) each zero inside the circle adds exactly one loop | the counting picture; for the person: the argument principle |

R7 is the trap (see gaps): explaining "one loop per zero" with the factored form
p = a_n ∏(z − r_j) assumes the zeros exist, which is the theorem. Use the factored form only
after R4 is proved, as "now that we know they exist, here is why each one is worth one loop".

### The three-sentence proof (what the ledger should reassemble to)

1. On a tiny circle the fixed arm is longer than all the others together, so the pen never
   goes round the pin: **0 loops**.
2. On a huge circle the fastest arm is longer than all the others together, so the pen goes
   round as often as that arm: **n loops**.
3. Turning the radius up, the count can only change when the curve passes through the pin,
   and a pen on the pin means p(z) = 0. So somewhere in between there is a zero. Divide it
   out and repeat: n zeros.

### The honest gaps, each in one plain sentence

- **Continuity (R3).** "Turning the knob a tiny bit moves every point of the drawing a tiny
  bit, and the loop count is a whole number, so it cannot drift from 2 to 3; to change it,
  the curve has to be dragged across the pin, and at that instant the pen is on the pin." The
  formal version (a whole-number-valued continuous function is constant) stays out of the
  video; say so in half a line.
- **Why loops are whole.** "The pen comes back to where it started, so the arrow from the pin
  to the pen has turned a whole number of times." (True only if the pen never sits on the
  pin during the lap; that case is exactly the event in R3.)
- **From one zero to n.** The knob proves *at least one* zero. "Divide it out" (R5) gives the
  rest; the viewer knows polynomial division, or at least that a root r means a factor
  (z − r). The other way to get all n at once is R7, which needs the theorem first.
- **Each jump is the number of zeros on that circle** (one for a simple zero, two for a
  conjugate pair or a double zero). That is R7 again; honest to show it after R4 with the
  pointing arrows (picture P11), not before.
- **The anticlockwise direction.** Polynomial arms all spin forward, so the count never goes
  negative for a polynomial (600 random complex quintics at three radii: 0 negative
  windings). A backward-spinning arm would need z̄ or 1/z, which is not a polynomial (and is
  exactly what the real toy's inner wheel does; see "where the look breaks").
- **d'Alembert's route** (section 5) needs "|p| has a lowest point on a big disk"; one
  sentence: "a smooth landscape over a closed disk has a lowest spot". That is the step
  d'Alembert's 1746 proof was criticised for.

### Where the look breaks (to say once, kindly)

- A real spirograph's arm lengths are fixed; here the knob changes every arm at once, and at
  different rates (the z⁵ arm grows like R⁵, the 3z² arm like R²). It is an idealised linkage
  of telescoping arms.
- The gear ratios *are* honest: arm k turns exactly k times per lap, a whole-number gear
  ratio, as in the toy.
- The toy's wheel rolls *inside* the ring and spins *backwards* (a hypotrochoid is
  (R−r)e^{it} + d·e^{−i(R−r)t/r}); a polynomial never has a backward arm. That is the break,
  and it is a good one: a backward arm is what would make loops count negative.

---

## 1. Opening questions (12)

1. **x² + 1 has no real roots. Where did they go?** Draw it as two arms (a fixed 1 and a z²
   arm), turn the knob, and the pen hits the pin at R = 1, twice in one lap: at z = i and
   z = −i. The toy finds the roots the real line hid.
2. **Your ODE course promised an nth-order equation has n exponential solutions e^{rt}. Who
   promised the characteristic polynomial has n roots?** (Callback straight from their list.)
3. **Rotation by 90° has no real eigenvector. Why does every matrix get an eigenvalue once you
   allow complex numbers?** Its characteristic polynomial is λ² + 1: question 1 again.
4. **There is no formula for the roots of a quintic. So how does anyone know it has five?**
5. **Predict: how many times does this drawing go round the pin?** (Show the hero on |z| = 3;
   the viewer counts petals and gets it wrong or right; the answer is 5.)
6. **Can you count the roots inside a circle without finding any of them?**
7. **Shrink the first arm to nothing, then make it huge. Does the drawing loop more or less?**
8. **Why does the fastest arm always win in the end?**
9. **Why does this toy's loop count jump by two, while that one's jumps by one?** (Hero vs the
   golden cubic z³ + 2z + i.)
10. **The pen has to hit the pin at some radius. What does it mean when it does?**
11. **A children's drawing toy versus Gauss's doctoral thesis: who wins?** (Gauss 1799 is the
    archivist's; the joke is the textbook writer's.)
12. **e^z is "a polynomial with infinitely many arms". It has no zeros at all. What goes wrong
    with the toy?** (Could open or close.)

## 2. Destinations (8)

1. **Prove it yourself in three sentences** (section 0), with the small-circle and big-circle
   numbers in hand.
2. **Count roots by drawing.** Loops of the pen on |z| = R = zeros with |z| < R; the viewer
   can read 0, 2, 4, 5 off four drawings of the hero.
3. **Feel why the leading term rules far away**, with arithmetic: on |z| = 3, 243 against at
   most 27 + 1.
4. **A whole number cannot change smoothly**: the one idea from topology the video teaches,
   met as "the loops can't creep".
5. **Read conjugate pairs off a mirror**: real coefficients make the drawing symmetric top to
   bottom, so it touches the pin in pairs, so the count jumps by two.
6. **Know why "polynomial" matters**: the proof needs a last, fastest arm; e^z's chain has no
   last arm and the drawing never loops (winding 0 on |z| = 5, 10, 20).
7. **See their own courses in it**: n roots → n solutions e^{rt} of an ODE; every matrix has a
   complex eigenvalue; (for EE viewers) the Nyquist plot is this drawing.
8. **Feel the toy as the theorem**: after the video a spirograph drawing reads as a polynomial
   on a circle, and the pin-touches read as roots.

## 3. Central pictures (14)

For each: how it fills the frame, how it moves, what it proves.

- **P1. The arm chain (the toy itself).** *Frame:* pin at frame centre, the chain of arms
  from the pin, the pen trailing a glowing trace that fills about 70% of the frame height;
  the camera rescales with R so the drawing always fits (the scale is a number in the corner,
  e.g. "1 square = 50", because the drawing grows from size 1 to size 271 between R = 0.3 and
  R = 3). *Moves:* arms spin at speeds 0, 2, 5 turns per lap; one lap draws the curve; the
  knob then changes R and the whole drawing re-forms. *Proves:* p(Re^{it}) is the pen's path
  (bridge 5).
- **P2. The thread on the pin (the loop counter).** *Frame:* the same stage; an elastic thread
  tied from the pin to the pen. *Moves:* as the pen draws, the thread wraps round the pin;
  a counter beside the pin ticks +1 at each full wrap, −1 if it unwraps. *Proves:* the loop
  count is a whole number defined from the picture (R1), before it is named "winding number".
- **P3. The ray and its crossings (the checkable counter).** *Frame:* a ray from the pin to the
  right edge. *Moves:* each time the pen crosses the ray a tick lights, green going up, red
  going down. On the hero at R = 1.2: 4 crossings, signed total 2. *Proves:* how to count
  loops by hand, and why signs matter (crossings 4 ≠ loops 2).
- **P4. Input circle and output drawing on one plane.** *Frame:* the z-plane circle |z| = R
  drawn faint with the five zeros as small dim markers; the bright drawing on top (both are
  complex planes; the overlay is a choice, said once). *Moves:* R grows; each time the faint
  circle sweeps over a zero marker, the bright curve passes through the pin and the counter
  jumps. *Proves:* jumps happen exactly when the circle crosses a zero (R3 made visible).
- **P5. The staircase.** *Frame:* starts as a small graph at the edge (loops against R) that
  becomes the ledger entry. *Moves:* drawn as the knob turns: flat 0 to R = 0.575, a step of
  two, flat 2 to R = 1.415, a step of two, flat 4 to R = 1.509, a step of one, then flat 5
  forever. *Proves:* the count is piecewise constant and its steps total n.
- **P6. The dog on the big circle.** *Frame:* on |z| = 3 the z⁵ arm's tip (the owner) walks a
  circle of radius 243 round the pin; a translucent disk of radius 28 (3·9 + 1, the longest
  the rest of the chain can be) rides on the owner; the pen (the dog) is somewhere inside it.
  *Moves:* five laps of the owner; the leash disk never covers the pin (its nearest approach
  is 243 − 28 = 215; the drawing's actual minimum distance is 215.0). *Proves:* big circle,
  n loops (R2).
- **P7. The owner standing still.** *Frame:* on |z| = 0.3, zoom in: the owner is the fixed arm,
  parked at 1; the leash disk has radius 0.27 + 0.0024. *Moves:* the dog scribbles inside the
  disk; the pin, at distance 1, is never inside. *Proves:* tiny circle, 0 loops (R2 again,
  with a stationary owner; the same lemma, both ends).
- **P8. The touch.** *Frame:* freeze the knob at R = 0.5751; zoom on the pin. *Moves:* the
  curve passes through the pin, twice in the lap, once above and once below the axis; the pin
  rings. Nudge R up: the two touches become two new loops. *Proves:* a pen on the pin is a
  zero; real coefficients give them in pairs.
- **P9. The fold.** *Frame:* the hero's drawing at any R. *Moves:* the bottom half folds up onto
  the top half along the horizontal axis and matches exactly (p(z̄) = conj p(z), error 0 to
  machine precision). *Proves:* R6, conjugate pairs, so every off-axis touch has a twin.
- **P10. The landscape and the tiny spirograph (d'Alembert).** *Frame:* |p| as a height field
  over the plane, seen in perspective, pits going down to touch zero height at the zeros.
  *Moves:* place a marble at any point with p ≠ 0, run the same toy on a tiny circle round
  it: the fixed arm is p(z₀), the first non-zero arm is tiny but turning, so at some angle it
  points straight at the pin and the pen dips closer; the marble rolls downhill. It can only
  stop where the height is zero. *Proves:* the minimum-modulus route to R4 (section 5).
- **P11. The pointing arrows (after the theorem).** *Frame:* the z-plane with the five zeros;
  a walker goes round |z| = R; from each zero an arrow points at the walker. *Moves:* arrows
  from zeros inside spin once per lap; arrows from zeros outside wobble and come back. Their
  angles add (multiplying adds angles), and the sum is the pen's angle. *Proves:* R7, each
  zero inside is worth one loop, so a jump of two is two zeros.
- **P12. The race of arm lengths (log scale).** *Frame:* a graph of log(arm length) against
  log R: three straight lines, slopes 0, 2, 5 (the slope is the arm's speed). *Moves:* a
  vertical cursor follows the knob; the top line is highlighted. *Proves:* who wins where:
  the top line changes at R = 1/√3 = 0.577 (fixed arm vs 3z²; the inner zero pair sits at
  0.575) and at R = ∛3 = 1.442 (3z² vs z⁵; the outer three zeros' average radius is 1.446).
  The slope of the top line, 0 → 2 → 5, is the loop count when one arm dominates. (The fine
  step to 4 between 1.415 and 1.509 is where no arm dominates; honest to point at it.)
- **P13. The infinite chain (e^z).** *Frame:* the toy with arms 1, R, R²/2, R³/6, …, fading out
  to the right. *Moves:* as R grows the longest arm moves further down the chain (index 4 at
  R = 5, 9 at R = 10, 19 at R = 20), and the drawing never goes round the pin (winding 0).
  *Proves:* the proof needs a last arm; why the theorem is about polynomials.
- **P14. Search by circles.** *Frame:* the same toy, but the circle can be centred anywhere.
  *Moves:* draw circles in the plane; the drawing's loop count is the number of zeros in that
  circle; halve the circle, keep the half with the count, shrink onto a zero. *Proves:* the
  counter is a root-finding machine (and the count never needs a formula).

## 4. Ways of seeing each insight

**"The loop count" (winding number), 5 ways:**
- the thread wrapping the pin (P2);
- the ray with signed ticks (P3);
- the angle dial: the direction of the pin-to-pen arrow, unwrapped into an odometer that ends
  on a whole number of turns;
- the average angular speed of the pen (turns per lap), which is a pitch you can hear (§8);
- (after R4) the pointing arrows adding up (P11).

**"The fastest arm wins far away", 4 ways:**
- the leash disk (P6);
- bars of arm length side by side: 243 | 27 | 1 at R = 3; 0.0024 | 0.27 | 1 at R = 0.3;
- the log race (P12): steepest line is eventually on top, whatever the coefficients;
- the sharp threshold: for the hero the z⁵ arm beats the other two together exactly when
  R > 1.509, which is the largest zero's radius, because at z = −1.509 the three arms line
  up head to tail into a closed triangle (−7.835 + 6.835 + 1 = 0). The leash bound is tight
  here: at that radius the dog touches the pin.

**"The count can only change at the pin", 4 ways:**
- the knob with the curve sliding (P4);
- a rubber band round a nail: you cannot take it off without lifting it over the nail;
- the 1D cousin they know: a continuous function that goes from negative to positive must
  cross zero (intermediate value theorem; odd-degree real polynomials have a real root);
- the staircase (P5): flat everywhere except at the zeros.

**"Conjugate pairs", 4 ways:**
- the fold (P9);
- the two touches in one lap (P8);
- x² + 1: the circle of radius R² centred at 1, traversed twice, touches the pin at
  t = π/2 and 3π/2 when R = 1;
- the staircase jumps by two at 0.575 and 1.415 and by one at 1.509 (the real zero, −1.509,
  sits on the mirror and is its own twin).

**"Each zero is worth one loop", 4 ways:** the pointing arrows (P11); the golden cubic's single
steps; a double zero (z − 1)² jumping 0 → 2 at R = 1 with one root; the five radii multiply to
|a₀/a₅| = 1 (0.5751² · 1.4154² · 1.5094 = 1.000), a check that all five were found.

## 5. The math

### The routes up the mountain (the person knows two; the viewer can follow two)

- **The knob (winding) route.** Needs R1, R2, R3, R5. Everything is arithmetic on arm lengths
  plus one continuity sentence. Gives the count picture for free (P5), which is the toy's
  natural payoff. *Simplest for this viewer and the one the spirograph carries.*
- **d'Alembert's minimum-modulus route.** Needs "|p| has a lowest point" (one sentence) and the
  same toy on a tiny circle round that point (P10): the first non-zero arm c·h^m turns m
  times, so for some direction it points straight at the pin, and |p| goes down. So a lowest
  point must have p = 0. Worked number: at z₀ = 0 the hero has |p| = 1, and at z = 0.1i,
  p = 1 − 0.03 + 0.00001i, so |p| = 0.97: the 3z² arm, turned to point left, pulls the pen
  toward the pin. Also spirograph-native; gives existence only, no counting. A good second
  route on the same toy, or a one-scene callback.
- **Liouville** (for the person; one line in the ledger at most): "if p had no zero, 1/p
  would be a smooth complex function bounded everywhere, and Liouville says such a function
  is constant". Needs analytic functions; out for the viewer.
- **The argument principle** (for the person; one line): loops = (1/2πi)∮ p′(z)/p(z) dz =
  zeros inside. The line integral they did at university *is* the loop counter: it adds up
  the turning of the pin-to-pen arrow. Can sit as a quiet written callback beside R7:
  "if you've met contour integrals, this counter is one".
- **Rouché** is R2 with its proper name; name it only if a name helps (probably not for this
  viewer; "the dog on a leash" is the name).

### Worked numbers the viewer can check

| Claim | Number |
|---|---|
| Arms on \|z\| = 3 | z⁵: 243; 3z²: 27; 1: 1. Owner 243 > leash 28 ⇒ 5 loops |
| Arms on \|z\| = 0.3 | 1 against 0.27 + 0.00243 ⇒ 0 loops |
| Leash bound holds for | R > 1.509 (z⁵ arm vs the rest), R < 0.561 (fixed arm vs the rest) |
| Textbook (Cauchy) bound | every zero has \|z\| < 1 + max\|a_k/a_n\| = 4; the toy's bound 1.509 is sharper |
| Zero radii of the hero | 0.5751 (×2, −0.018 ± 0.575i), 1.4154 (×2, 0.773 ± 1.186i), 1.5094 (−1.509, real) |
| Loop counts | 0 at R = 0.3, 0.5; 2 at 0.6, 0.8, 1.2; 4 at 1.45; 5 at 1.6, 2, 3 |
| Radii multiply to | 1.000 = \|a₀/a₅\| |
| Log race breaks | 1/√3 = 0.577, ∛3 = 1.442 |
| Size of the drawing at R = 3 | from 215 to 271 away from the pin; curve length about 7,600 |
| Ray crossings at R = 1.2 | 4 crossings, signed sum 2 |
| x² + 1 on \|z\| = R | circle of radius R² centred at 1, drawn twice: 0 loops for R < 1, 2 for R > 1 |
| Golden cubic z³ + 2z + i | zeros −i, iφ, −i/φ; radii 0.618, 1, 1.618; loops 0, 1, 2, 3 at R = 0.5, 0.8, 1.3, 2 |

### Results the viewer knows, written beside the new ones (callbacks)

- e^{iθ} = cos θ + i sin θ beside z = Re^{it}.
- The quadratic formula beside x² + 1: roots ±i, both of size 1, so the toy finds them at R = 1.
- The characteristic polynomial of an ODE beside R4: n roots ⇒ n solutions e^{rt} (repeated
  roots give t·e^{rt}).
- det(A − λI) = 0 beside R4: every n × n matrix has an eigenvalue over ℂ; the 90° rotation's
  is ±i.
- A Fourier series beside the spirograph equation: Σ c_k e^{ikt} with c_k = a_k R^k, only
  non-negative k.
- The intermediate value theorem beside R3 (if they met it in calculus).

## 6. Cases to test it on (10)

1. **One arm, a + bz**: a circle of radius |b|R centred at a; it loops once when |b|R > |a|,
   i.e. when the circle passes the single zero −a/b. The whole proof in miniature.
2. **x² + 1**: one double jump at R = 1 (both zeros at once, ±i).
3. **z² − 3z + 2 = (z − 1)(z − 2)**: real coefficients but real zeros of different sizes, so
   single jumps: loops 0, 1, 2 at R = 0.5, 1.5, 2.5. (Real coefficients do not force double
   jumps; only off-axis zeros pair.)
4. **z³ − 1**: a triple jump at R = 1 (the cube roots of unity, one size): at R = 1 the drawing
   is a circle of radius 1 round −1… wait, centred at −1, traversed three times, touching the
   pin three times. Loops 0 at R = 0.9, 3 at R = 1.1.
5. **The golden cubic z³ + 2z + i**: three single steps at 1/φ, 1, φ. (Honestly a rotated
   real-rooted cubic: z = iw turns it into −i(w³ − 2w − 1), with zeros w = −1, φ, −1/φ.)
   For a less tidy complex case: z³ + 3iz + 2, radii 0.639, 1.597, 1.959, loops 0, 1, 2, 3 at
   R = 0.3, 1, 1.7, 2.5.
6. **The hero z⁵ + 3z² + 1**: 0, 2, 4, 5, with the pair-pair-single rhythm.
7. **z³ + z (a zero at the centre)**: already 1 loop on the tiniest circle; the small-circle
   argument needs p(0) ≠ 0, and here the pin is already inside. 1 at R = 0.1, 3 at R = 2.
8. **(z − 1)²**: a double zero, one root, jump of two at R = 1 (loops 0 at 0.9, 2 at 1.1). "n
   zeros counted with repeats" earns its small print here.
9. **e^z** (failure case): no last arm; winding 0 on |z| = 5, 10, 20. Its degree-20 Taylor
   polynomial has 20 zeros, all between radius 6.5 and 14.2: cut the chain anywhere and the
   zeros appear far out; the full chain pushes them to infinity.
10. **A backward arm, z̄ + something** (failure of a different kind): the arm spins the wrong
    way, loops go negative; that is the real toy's inner wheel and not a polynomial.

## 7. Connections (8)

- **Fourier series / epicycles**: the toy is a finite Fourier series with only positive
  frequencies; the knob reweights the harmonics by R^k.
- **The Nyquist stability criterion** (the person's EE background; for an EE viewer): plotting
  the loop gain round a contour and counting encirclements of −1 counts unstable poles. Same
  counter, same pin (moved to −1).
- **Root locus**: zeros moving as a gain knob turns; here the circle moves and the zeros stay.
- **ODEs**: the characteristic polynomial's n roots are the n exponentials e^{rt}.
- **Linear algebra**: every complex matrix has an eigenvalue, so every complex matrix can be
  triangularised.
- **The intermediate value theorem** as the 1D shadow of R3.
- **Tropical / Newton-polygon picture** (P12): log-lengths are straight lines, the top line's
  slope is the loop count, and the corners estimate the zeros' radii (0.577 vs 0.575).
- **Gauss's 1799 thesis and d'Alembert's 1746 attempt** (archivist's ground; one line: the
  "lowest point exists" step is what d'Alembert left unproved).

## 8. Things that can be heard (6)

- **The arms as harmonics.** Play the pen's horizontal position as a waveform with one lap at,
  say, 110 Hz: the z² arm is the 2nd harmonic, the z⁵ arm the 5th, loudness |a_k|R^k. Turning
  the knob up is a timbre sweep: silence (only the fixed arm, which is DC), then the octave,
  then the 5th harmonic takes over and the sound brightens.
- **The loop count as a pitch.** An oscillator whose phase follows the pen's angle sounds at
  (loops) × (lap rate): 0, then 2×, 4×, 5× as the knob turns. The count is heard as a gear
  shift.
- **The zip at the pin.** When the curve passes close to the pin the pen's angle whips round
  fast, so that oscillator chirps: a "zip" exactly at each zero (min |p| on the circle at
  R = 0.5750 is 0.0003, so the whip is violent).
- **A tick per wrap** of the thread (P2), like a geiger counter; 5 ticks a lap at R = 3.
- **A bell when the pen touches the pin**; a double bell for a conjugate pair, a single bell
  for the real zero at 1.509.
- **The knob's ratchet**: one click per step of R, so the viewer hears the turning as steady
  while the count changes only at a few clicks.

## 9. Transitions (6)

- From x² + 1 (two arms) to the hero (three arms): an arm is added to the chain on the same
  stage; the drawing re-forms.
- The camera pulls back as R grows (log zoom), so a drawing of size 1 and one of size 271 share
  the stage; the scale number in the corner carries the honesty.
- The drawing folds along the axis (P9) and unfolds back: the move that introduces pairs.
- The pen's pin-touch becomes a zero marker on the faint input circle (P4): the output event
  becomes the input fact.
- The stack of drawings at increasing R slides sideways into the staircase graph (P5), which
  shrinks into the ledger.
- The arm-length bars tip over onto log axes and become the race lines (P12).

## 10. Endings (6)

- **The ledger reassembles** into the three sentences with their two numbers (0 loops: 1 > 0.27;
  5 loops: 243 > 28) and the word "so".
- **Four routes, one mountain**: the spirograph, d'Alembert's marble, Liouville, the line
  integral, each as one written line, the last two marked "if you've seen complex analysis".
- **Turn the knob on e^z** and watch the toy fail: the longest arm keeps running down the
  chain, no loops ever. Why the theorem needs a last arm.
- **Back to the ODE**: the same toy finds the roots of a characteristic polynomial, and each
  touch of the pin is one exponential solution e^{rt} of the equation they solved last term.
- **Search by circles** (P14): the counter as a machine that finds roots no formula can, a
  quintic's zeros caught one circle at a time.
- **Draw your own**: a viewer-picked polynomial, its staircase, its total always equal to the
  degree.

---

## Craft notes for the weavers

- **The order that respects "introduce, then use":** arrows (known) → z = Re^{it} with Euler →
  z^k with its length R^k → coefficients → the chain → the pen's drawing → the thread (P2),
  *then* the name "winding number" → the two ends (P7, P6) → the knob (P4, P5) → pairs (P8, P9)
  → the theorem → after it, P11 explains "one loop per zero".
- **Repeat only to add:** the hero comes back at four radii, each with a new question (0? 5?
  where does it change? why by two?).
- **Equation inventory candidates** (about one a minute): z = Re^{it}; z^k = R^k e^{ikt};
  p(Re^{it}) = Σ a_k R^k e^{ikt}; 243 > 27 + 1; loops can change only where p(z) = 0;
  p(z̄) = conj p(z); p(z) = (z − r) q(z); loops(R) = #{zeros with |z| < R}.
- **The overlay of input and output planes (P4)** is a convention, not mathematics; say it
  once ("the circle we walk, drawn faintly behind the drawing it makes").
