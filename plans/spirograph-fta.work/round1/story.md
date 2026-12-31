# Round 1, lens: Story (skeptic, newcomer, puzzle-setter, misconception collector)

The spirograph is the vehicle throughout. Quantity, no judging. Numbers marked **checked** were
recomputed in `/tmp/claude-0/s/941267601588/scratchpad/story_check.py` (winding counted by summing
phase steps over 200,000 points); anything else is marked **unchecked**.

The skeptic's core worry, which the video has to earn its way past:
"Of course every polynomial has a root." **No:** x² + 1 has none on the line. "Then just solve
it." **You can't:** there is no formula for degree 5. "So how can you know a root exists if you
can't write it down?" **By counting it without finding it.** A toy does the counting.

---

## 1. Opening questions (12)

1. **"You've used this theorem twice without proof."** In your ODE course you factored
   r³ + ... = 0 and always got three exponentials e^(rt); in linear algebra every matrix had an
   eigenvalue once you allowed complex ones. Both rest on one promise: every polynomial has a
   root. Who checked?
2. **"Does i need a sibling?"** x² + 1 forced us to invent i. Will some other polynomial, say
   z⁴ + i·z + 7, force a *new* number we haven't got yet? And then another, forever?
   (Answer at the end: never. The complex numbers are enough.)
3. **"Can you count something you can't find?"** z⁵ − z − 1 has no formula for its roots (no
   radicals do it). How many roots does it have, and how far are they from 0, before anyone
   finds one?
4. **"Guess the loops."** Here's a spirograph: five arms, the pen at the end. Before the knob
   turns, how many times will the drawing wrap around the centre pin? Lock in your guess.
5. **"Why does the line lie?"** x³ − x − 1 must cross the axis (it goes from −∞ to +∞), so odd
   degree always has a real root. x² + 1 sits above the axis forever. What's the second
   dimension buying us that the line couldn't?
6. **"A children's toy proves a 200-year-old theorem?"** What's the toy doing that the
   algebra can't?
7. **"Find the hidden mines."** Five invisible zeros are buried in the plane. You have one
   tool: a circle you can grow, and a dial that says how many mines are inside. Find them.
8. **"Why is it called a theorem of *algebra* when no algebra proves it?"** Every known proof
   uses at least a little continuity. The "algebra" theorem is secretly about loops.
9. **"Can a curve un-loop itself?"** A rubber band loops twice around a nail. Without lifting
   it over the nail, can you get it down to once? Try. (The whole proof is this question.)
10. **"What happens in between?"** On a tiny circle the pen never goes round the pin. On a huge
    circle it goes round five times. The knob is continuous; the count is a whole number. So
    where, exactly, does it jump, and what has to happen at that moment?
11. **"Where are the roots of a real polynomial?"** Most people guess "on the real line". For
    z⁵ + 3z² + 1, four of five aren't. (checked: roots −1.509, 0.773 ± 1.186i,
    −0.018 ± 0.575i.)
12. **"Is the double root cheating?"** z² has only one root, 0. So why does everyone say it has
    two?

## 2. Destinations (8): what the viewer can explain or feel at the end

1. **Root counting without root finding.** "I can tell you how many roots are inside any
   circle by watching one drawing go round, and I never solve anything."
2. **The hinge.** "A loop count is a whole number that can only change if the curve passes
   through the pin, and passing through the pin *is* a root." The viewer can say the proof in
   three sentences: tiny circle 0 loops, huge circle n loops, the count can only change at a
   root, so there are n roots.
3. **Why n, and why the biggest arm wins.** On a big circle the z^n arm is longer than all the
   others put together (z⁵ + 3z² + 1 at R = 3: 243 against 27 + 1), so the pen is a dog on a
   short leash walked by a fast owner: it loops n times because the owner does.
4. **The complex numbers are closed.** x² + 1 needed i; nothing ever needs anything more. The
   feeling of a story ending: the number system is finished.
5. **The theorem is existence, not a formula.** No formula for degree 5 and up, yet the roots
   provably exist, are counted, and can be cornered as tightly as you like (by shrinking
   circles). Knowing ≠ writing down.
6. **Roots of real polynomials come in mirror pairs**, which is why the count jumps by two;
   with real coefficients and real roots it jumps by one.
7. **Multiplicity is honest bookkeeping**: z² loops twice round every circle, so its one root
   "counts twice" because the picture says so, not by decree.
8. **Their ODE and linear algebra courses were standing on this.** Characteristic polynomials,
   eigenvalues, e^(rt) with complex r: the viewer now owns the floor under them.

## 3. Central pictures (10)

1. **The arm chain (the spirograph itself).** Fills the frame: the centre pin at screen
   centre, a chain of arms tip to tail, each arm a glowing rod in its own colour, longest arm
   nearest the pin, the pen's trail bright behind it. Moves: arm k spins k times per lap; the
   pen leaves a growing curve; one lap closes it. Proves: p(Re^(it)) is a sum of arrows each
   turning k times as fast (built on the viewer's "z^k turns k times as fast as z"), so a
   polynomial on a circle *is* a linkage.
2. **The radius knob and two panes.** Fills: left third the z-plane with a growing circle (and,
   once revealed, the roots as dim dots); the right two thirds the pen's drawing around the pin.
   A knob (or a slider at the bottom edge) shows R. Moves: R turns slowly; arm lengths
   |a_k|R^k swell at different rates; the drawing morphs. Proves: the drawing is a continuous
   function of the knob.
3. **The loop counter (a ray from the pin).** Fills: one thin ray from the pin to the edge of
   the frame, a counter beside the pin. Moves: each time the pen crosses the ray going
   counter-clockwise, tick +1 (clockwise would be −1). Proves: "how many times it goes round"
   is a precise, countable whole number. Name it only now: winding number.
4. **Rubber band on a nail.** Fills: a nail at centre, a rubber band looped twice, hands
   (or just a dragged handle) pulling it. Moves: deform it every way, it stays 2; only lifting
   it over the nail (passing through the nail) changes it. Proves: the count changes only when
   the curve touches the pin. Then cross-fade the nail into the pin and the band into the pen's
   curve.
5. **The near miss.** Fills: a close-up on the pin as the knob approaches a root radius; the
   curve's nearest point creeps toward the pin. Moves: slow; the gap closes to zero (the
   curve touches the pin), then the curve is across and a new loop encloses the pin. Counter
   ticks. In the left pane, the circle passes over a root dot at that instant. Proves: a jump
   in the count = a point on the circle where p = 0.
6. **The staircase.** Fills: a graph that grows along the bottom of the frame, R across, loop
   count up, drawn live as the knob turns. Moves: flat runs, sudden steps; each step's height
   is the number of roots on that circle. Proves: the steps add to n, each step stands on a
   root; the count only climbs (a polynomial never un-loops). For z⁵ + 3z² + 1: 0 until
   0.575, step of 2, flat to 1.415, step of 2, step of 1 at 1.509, flat at 5 forever (checked).
7. **The dog on a leash.** Fills: the big arm drawn as an owner walking round the pin, the
   rest of the chain drawn as a leash with the pen as the dog. A dashed circle of radius
   "sum of the smaller arms" around the owner. Moves: the owner laps n times; the dashed
   circle never reaches the pin, so the dog can't get to the other side of it. Proves: on a big
   enough circle the loop count is n; on a small one the constant arm is the owner (standing
   still) and the count is 0. Numbers: at R = 3 the leash is 28 and the owner is 243 from the
   pin; at R = 0.3 the leash is 0.272 and the still owner is 1 away (checked).
8. **The mine field (hidden zeros game).** Fills: a fogged plane with five hidden zeros; a
   lasso (circle, then any loop) that the viewer can draw. Moves: lasso a region, the
   spirograph on that loop runs, its count reveals how many mines are inside; split the
   region in four, recount, zoom. Proves: the counting works for any loop, not only circles,
   and it *finds* roots without a formula (2D bisection). Generalises circles → any loop, the
   way 2swap went rectangles → polygons.
9. **The curly-loop trap.** Fills: one drawing with five beautiful curls that do not enclose
   the pin, e.g. 3 + z + 0.5z⁶ on |z| = 1 (checked: 5 curls, tangent turns 6 times, winding
   0). Moves: viewer counts petals (5), then the ray counter runs: 0. Proves: "loops" means
   loops *around the pin*, not curls. Zero roots inside, however pretty.
10. **The backwards gear.** Fills: an inside-the-ring spirograph (hypotrochoid), whose gear
    spins against the arm. Moves: lengthen the pen arm past the first arm: the drawing winds
    −3 times (checked: 3e^(it) + d·e^(−3it), winding +1 for d < 3, −3 for d > 3). Proves: a
    backward arm is z̄, not z; polynomials only ever wind counter-clockwise, which is why roots
    only add and never cancel. Also: the real toy's pen sits inside the gear, so a real
    Spirograph always winds exactly once.

## 4. Ways of seeing each insight

**"The count can only change at a root."**
- Rubber band on a nail (picture 4).
- A whole number can't change gradually: a dial that only shows integers, fed by a smooth knob,
  must jump; a jump needs a "catastrophe", and the only catastrophe available is hitting the pin.
- The ray counter: a tick happens when the curve crosses the ray; a tick can be *gained* only
  by the curve sweeping across the pin itself.
- Phase as a clock hand: the angle from the pin to the pen is well defined everywhere except at
  the pin; it can only lose track there.

**"Big circle loops n times."**
- Dog on a leash (picture 7).
- Zoom out: on a huge circle the drawing looks like a plain circle traced n times, the other
  arms are wobbles too small to see.
- Sound: the n-th harmonic drowns the others (see "things that can be heard").
- The single-arm drawing R^n e^(int) side by side with the real drawing, and the difference
  shown as a short leash.

**"There are n roots, not just one."**
- The staircase totals n.
- The mine field: five lassos, five mines.
- Rewind and replay with a different polynomial of the same degree: the steps move, the total
  doesn't.
- Factor it out: once you've found a root r, divide by (z − r) and the next arm chain has one
  arm fewer (degree n − 1); repeat. (Uses the factor theorem the viewer knows.)

**"Roots of real polynomials pair up."**
- Mirror the z-plane across the real axis: root dots flip onto each other.
- The double step on the staircase.
- The pen's drawing for real coefficients is symmetric top to bottom, so whatever happens above
  the axis happens below at the same instant.
- Contrast case (z − 1)(z − 2)(z − 3): real coefficients, real roots, single steps at 1, 2, 3
  (checked).

## 5. The math (named results, worked numbers, results the viewer knows)

Named results (few, each earned by a picture):
- **Fundamental theorem of algebra** (Gauss's 1799 thesis is the usual date; *unchecked here*,
  archivist's lane): every degree-n polynomial has n complex roots counting multiplicity.
- **Winding number**: named after picture 3 exists.
- **"Dog on a leash" lemma** (Rouché's theorem in disguise; the name can stay off screen): if
  the leash is shorter than the owner's distance from the pin, dog and owner wind the same.
- **Abel-Ruffini** (one line only): no formula in radicals for general degree 5.

Worked numbers (all checked):
- z⁵ + 3z² + 1: windings 0, 2, 2, 5 at R = 0.3, 0.8, 1.2, 3; root radii 0.575 ×2, 1.415 ×2,
  1.509.
- The leash bound is *tight* for this polynomial: the big arm is guaranteed to win once
  R⁵ > 3R² + 1, i.e. R > 1.509, which is exactly the radius of the real root −1.509 (at
  z = −R all the small arms point straight against the big one). The constant arm is guaranteed
  to win for R < 0.561, just inside the first roots at 0.575. A nice "the bound and the truth
  touch" beat.
- z² + 1: 0 loops at R = 0.9, 2 at R = 1.1.
- (z − 1)(z − 2)(z − 3) = z³ − 6z² + 11z − 6: 0, 1, 2, 3 at R = 0.5, 1.5, 2.5, 3.5.
- z⁵ − z − 1 (no radical formula): root radii 0.842 ×2, 1.099 ×2, 1.167; windings 2, 2, 4, 5 at
  R = 0.9, 1.0, 1.1, 1.2. Its one real root is 1.1673.
- Complex coefficients give single steps: roots chosen at radii 0.4, 0.9, 1.3, 1.8, 2.4 give
  z⁵ + (1.361+0.369i)z⁴ + (1.869−2.853i)z³ + (1.251−2.204i)z² + (1.693+3.793i)z + (2.018+0.118i),
  windings 0, 1, 2, 3, 4, 5 at R = 0.2, 0.6, 1.1, 1.5, 2.1, 3. Ugly coefficients, clean
  staircase: the point is that the viewer can't see the roots in the coefficients.

Results the viewer knows, written beside the new ones (callbacks):
- e^(iθ) = cos θ + i sin θ, and z^k turns k times as fast: the arms.
- Intermediate value theorem for odd-degree real polynomials (the graph must cross): the
  1D ancestor of "the count must jump". Written beside the staircase.
- Characteristic polynomial of y''' + ... : n roots → n exponentials. Written at the end.
- det(A − λI) = 0 has a root → every matrix has an eigenvalue (over C).
- The factor theorem: p(r) = 0 ⇔ (z − r) divides p.

## 6. Cases to test it on (10)

1. **z² + 1** — the poster child: double jump at R = 1 (±i).
2. **(z − 1)(z − 2)(z − 3)** — roots you know, single jumps exactly where you'd predict.
3. **z⁵ + 3z² + 1** — the workhorse: 0, 2, 2, 5.
4. **z⁵ − z − 1** — the "no formula" one; the toy counts what algebra can't write.
5. **zⁿ − 1** — every root on the unit circle: at R = 1 the drawing touches the pin n times at
   once (checked: min |z⁵ − 1| = 0 on |z| = 1) and the count leaps 0 → n in one step. The
   roots of unity as a single dramatic beat.
6. **z²** — the double root: two loops on every circle; multiplicity seen.
7. **Constant term zero** (e.g. z³ + z): the count starts at 1 on the tiniest circle, a root
   sitting at the pin's own position.
8. **e^z** — infinitely many arms, none fastest: 0 loops on every circle (checked at R = 1, 5,
   20), and indeed e^z is never zero. Shows why "there's a last, fastest arm" matters.
9. **sin z** — infinitely many arms, infinitely many roots: windings 1, 3, 5, 7 at R = 1, 4, 7,
   10 (checked), the staircase never stops climbing.
10. **The real toy / z̄** — a backwards arm: z̄ winds −1 though it has a zero; the classic
    inside-ring Spirograph is a polynomial in z̄, not z (picture 10).

## 7. Connections (8)

1. **Fourier.** A polynomial on the unit circle is a finite Fourier series with only positive
   frequencies 0..n: each arm a harmonic. The viewer's signals course drew exactly these arms
   (epicycles).
2. **ODE stability (EE / the person's own route in).** Walk up the imaginary axis instead of
   round a circle and count how the drawing turns: that counts roots in the left half plane,
   which decides whether e^(rt) solutions decay (Mikhailov / Nyquist criteria; names optional).
   The Nyquist plot is this spirograph with a different path.
3. **Linear algebra.** Every n × n matrix has n eigenvalues over C because its characteristic
   polynomial is one of these arm chains.
4. **Digital filters.** An FIR filter's frequency response is p(e^(iω)); its winding counts the
   zeros inside the unit circle (minimum phase). Planned only as a nod.
5. **Root finding by lasso** — 2D bisection on winding counts is a real algorithm; the toy is
   also a machine.
6. **Gear trains and planets.** Ptolemy's epicycles: the sky as a spirograph; Mars's
   retrograde loops are curls (picture 9's trap) seen from Earth.
7. **The real toy.** An outside-the-ring gear (epitrochoid) is literally a two-arm polynomial
   a·z + b·z^k on the unit circle; an inside-the-ring gear runs backwards (z̄).
8. **Odd-degree IVT** — the one-dimensional shadow of the whole argument, and why it fails for
   even degree: on a line you must cross, in a plane you can go around.

## 8. Things that can be heard (6)

1. **Loop count as pitch.** Lap the circle 110 times a second and play the *direction* from pin
   to pen as a tone: winding w sounds at about w × 110 Hz. Turning the knob climbs the harmonic
   series: silence, 110, 220, 330, 440, 550 Hz. For z⁵ + 3z² + 1 it leaps silence → 220 → 550:
   you hear the conjugate pair as an octave jump. (The w × lap-rate claim is the average
   phase rate; the wobble adds overtones; unchecked by ear.)
2. **A click per ray crossing.** The counter of picture 3 as a ratchet click; a loop around the
   pin is a click per lap; at a jump the clicks per lap step up.
3. **A thunk at the pin.** A low thud the instant the curve touches the pin (a root found).
   The staircase is a rhythm: thud-thud ... thud-thud, thud.
4. **Each arm a voice.** Arm k a sine at k × base frequency, loudness ∝ its length |a_k|R^k:
   tiny circle = a drone (the constant), huge circle = the top harmonic shouting. The sound
   morphs as the knob turns, the way the drawing does.
5. **The ratchet sound of a real Spirograph** (gear teeth on the ring) at the cold open, which
   thins into the clean synth arms once the idealised linkage takes over.
6. **The guess bell.** For the predict-then-reveal game, a soft chime when the counter lands on
   the viewer's guess, a deflating note when it doesn't.

## 9. Transitions (6)

1. **Toy → linkage.** The plastic gear's centre and pen hole become two joints; the teeth fade;
   what's left is two arms; add more arms and the toy becomes a polynomial.
2. **Real line → plane.** The parabola y = x² + 1 hovering over the axis, then the axis grows a
   second dimension and the graph's "missing" crossings become points you can walk around.
3. **Rubber band → pen curve.** The nail morphs into the pin; the band into the drawing.
4. **Knob sweep → staircase.** The counter's value drops a dot onto a growing graph each frame,
   so the staircase is the knob's history.
5. **Circle → any lasso.** The circle in the z-plane gets grabbed and dragged into a blob; the
   spirograph keeps drawing (now not round) and keeps counting.
6. **Mine field → ledger.** The found mines rise from the plane and stack into a column of five
   factors (z − r₁)(z − r₂)... at the edge of the frame.

## 10. Endings (6)

1. **The quintic answered.** Back to z⁵ − z − 1: the lasso corners all five roots to many
   digits. No formula; a toy and patience. "Knowing they exist is how you know it's worth
   looking."
2. **No sibling for i.** Back to opening question 2: the staircase always reaches n, so no
   polynomial ever needs a number outside C. The number system closes.
3. **Your courses, re-floored.** The ledger shows the theorem beside the characteristic
   polynomial and det(A − λI): "this is what your e^(rt) was standing on."
4. **The guess game, one last time.** A polynomial the viewer has never seen; the viewer now
   predicts the big-circle count (the degree) and the small-circle count (0, unless the
   constant is 0) with certainty, and only the middle is a surprise.
5. **Hand the toy back.** A real plastic Spirograph draws, and the voice notes it always loops
   once (pen inside the gear): one root, every time. Then the idealised linkage, with its
   impossible long arms, draws five.
6. **The e^z cliffhanger.** Infinitely many arms, no fastest one, no roots; sin z, infinitely
   many roots. "Polynomials are the ones where a single arm always wins in the end."

---

## Misconceptions to collect (and the picture that kills each)

| Misconception | Killed by |
|---|---|
| The theorem gives a formula for the roots | z⁵ − z − 1: counted and cornered, never written |
| It's an algebra fact | Every proof needs continuity; here, a loop that can't jump |
| Real polynomials have real roots | z² + 1; mirror pairs; the double step |
| "Loops" = petals/curls | Picture 9: 5 curls, winding 0 |
| The count could go up and down as R grows | Polynomials only wind counter-clockwise (picture 10 shows what does wind backwards) |
| Proving one root is the hard part, n is extra | The staircase totals n for free; or the factor theorem peels them |
| Infinitely many arms is "just a bigger polynomial" | e^z: no roots at all |
| A real Spirograph can draw any of this | The pen sits inside the gear; it always winds once |

## Games (for "let the viewer predict")

- **Guess the loops** before each lap (small circle, big circle, then the middle).
- **Where's the step?** Show only the coefficients; viewer bets where the staircase will step.
- **Mine sweeper with a lasso.** Fewest lassos to pin all five zeros within 0.1.
- **Spot the impostor.** Three drawings: which one can't come from a polynomial? (The one that
  winds clockwise.)

## Where the look breaks (to say out loud)

- A real Spirograph has fixed gear ratios, one or two "arms", and no radius knob; arm lengths
  |a_k|R^k growing with R are the idealised linkage, not the toy.
- The usual inside-the-ring Spirograph runs its gear backwards: that's z̄, not a polynomial.
- The proof needs the pen's curve to depend continuously on the knob; the toy can't show that,
  the voice says it once ("move the knob a hair, the drawing moves a hair").
