# Round one: archivist

Lens: how was this first pictured? Older approaches and forgotten constructions, as a source
of pictures for the spirograph, not a history lesson. Historical facts I am not sure of are
marked **(unverified)**. Every number marked "checked" was computed with NumPy in this run
(roots, and winding counted by unwrapping the angle of p(Re^{it}) over one lap).

Viewer reminder: knows complex numbers as arrows, Euler's formula, polynomials and roots,
the quadratic formula; does not know winding number, the argument principle or topology.

---

## What the archive offers, in one paragraph

The theorem has a messy past, and the mess is useful. Complex numbers were not invented to
solve x² + 1 = 0. They were forced on people by **real** cubics whose real answers could only
be reached by walking through square roots of negatives (Cardano 1545, Bombelli 1572). Once
they were in use, the question was: are they enough, or does every new equation need a new
kind of number? Girard (1629) and Descartes (1637) guessed n roots for degree n. Leibniz
(around 1702) thought x⁴ + 1 broke the rule **(unverified date)**. d'Alembert (1746) gave a
"you can always go downhill" proof with a gap. Euler, Lagrange and Laplace gave algebraic
proofs that quietly assumed the roots existed somewhere. Gauss's 1799 dissertation attacked
them all for that and gave a picture proof: two curves, Re p = 0 and Im p = 0, must cross.
His proof had its own gap (about how those curves behave), not filled until Ostrowski
(1920). Argand (1806/1814 **(unverified which year holds the full proof)**) gave the
minimum-modulus proof, and Cauchy (1821) put it in his textbook. Later Cauchy's counting of
how a curve goes round a point became the argument principle. The spirograph proof is the
youngest member of a family, and each older proof has a picture **inside the same toy**.

---

## Opening questions (14)

1. **Do we need a new number for every equation?** To solve x² + 1 = 0 we invented i. Will
   x⁵ + 3x² + 1 = 0 need another invention, and some degree-100 equation yet another? Or was i
   the last one we ever need? (This is the theorem stated as a worry, which is how it
   actually arose.)
2. **Cardano's impossible rectangle.** Split 10 into two parts whose product is 40. Predict:
   possible? No real answer (the best you can do is 5 × 5 = 25). Cardano wrote down
   5 + √−15 and 5 − √−15 and checked they work, calling the effort useless **(the
   "mental tortures" wording is from memory, unverified)**. Do these count as answers?
3. **Bombelli's detour.** x³ = 15x + 4 has the plain answer x = 4. Cardano's formula gives
   ∛(2 + √−121) + ∛(2 − √−121). Why would a formula for a real answer have to walk through
   the square root of a negative number? (Resolution: (2 + i)³ = 2 + 11i, so the two cube
   roots are 2 + i and 2 − i, and they add to 4. Checked.)
4. **What was wrong with everyone else's proof?** In 1799 a 22-year-old Gauss wrote his
   doctoral thesis to prove something everyone already believed, and opened by tearing apart
   the proofs of d'Alembert, Euler, Lagrange and Laplace. What did they all miss?
5. **Can x⁴ + 1 be split?** Leibniz believed x⁴ + 1 could not be factored into real pieces of
   degree two **(attribution: reasonably sure; exact claim and date unverified)**. Predict
   before the reveal. (It can: (x² + √2x + 1)(x² − √2x + 1). Checked.)
6. **Two curves that must cross.** Paint every point where p(z) is purely imaginary in blue
   and every point where p(z) is purely real in orange. Why must the blue and orange curves
   meet somewhere, and why exactly n times? (Gauss 1799.)
7. **Is there a false bottom?** Picture |p(z)| as a landscape over the plane. Could it have a
   valley whose lowest point is above sea level, a pit that never reaches zero? (d'Alembert
   and Argand: no, you can always step lower.)
8. **A toy from 1965 counts roots.** The Spirograph went on sale in 1965 (Denys Fisher,
   shown at the Nuremberg toy fair **(unverified)**). Can a drawing toy tell you how many
   solutions an equation has?
9. **Someone actually built this.** In the 1930s Bell Labs built a machine of gears and arms
   to find the complex roots of polynomials for filter design, the "isograph" **(name and
   1937 date from memory, unverified; check before using)**. What did it draw, and how did
   the operator know a root had been found?
10. **Petals or windings?** A spirograph flower has 5 petals. How many times does it go round
    its centre? (Not necessarily 5. Ptolemy's planets draw loops in the sky without circling
    Earth an extra time.)
11. **Where are the impossible roots hiding?** Girard (1629) said degree n means n roots,
    "the impossible ones included" **(wording unverified)**. x⁵ + 3x² + 1 has one real root.
    Where are the other four?
12. **Can a polynomial escape?** Turn the radius knob from 0 to huge. Is there any way the pen
    could get from looping 0 times to looping 5 times without once passing through the pin?
13. **No formula, but roots anyway?** Abel and Ruffini showed there is no formula in roots
    for a general degree-5 equation (Abel 1824). x⁵ − x − 1 = 0 is a classic one with no such
    formula **(that this particular quintic is unsolvable by radicals: I believe so, Galois
    group S₅; unverified here)**. So how can anyone be sure it has five roots?
14. **Why did this theorem need the plane?** On the real number line, x² + 1 misses zero
    completely. What does a second dimension give a polynomial that makes missing
    impossible?

---

## Destinations (9)

1. **(Obvious.)** Every polynomial of degree n has n complex roots: its spirograph loops 0
   times on a tiny circle and n times on a huge one, and the count can only change when the
   pen crosses the pin, which is exactly when the circle passes over a root.
2. **i was the last invention.** Cardano's scandal is closed: once you allow the plane, no
   polynomial equation ever forces a new kind of number. The viewer feels the plane as the
   **finished** number system for algebra, not one step in an endless chain.
3. **The plane turns "maybe" into "must".** On a line a curve can dodge zero; in the plane a
   loop that goes round the pin a different number of times than before must have swept
   over it. A second dimension gives room to wind, and winding cannot change without a hit.
4. **Three old proofs live inside one toy.** Gauss's crossing curves are the moments the pen
   crosses the vertical and horizontal lines through the pin; Argand's downhill step is a
   tiny spirograph drawn round a single point; d'Alembert's gap is why the knob argument
   needs the fastest arm to win. The viewer leaves holding one object that contains the
   whole history.
5. **Obvious steps are where proofs break.** d'Alembert assumed the lowest point exists;
   Gauss assumed a curve entering a disc must leave it; our proof assumes a loop count can't
   jump without a hit. The viewer feels what it is to look for the gap, and sees why each
   gap is actually true here.
6. **Real polynomials factor into real pieces of degree one and two.** That was Gauss's 1799
   statement. The double jumps of a real polynomial's spirograph are those degree-two
   pieces: a conjugate pair w, w̄ multiplies to z² − 2Re(w)z + |w|², all real.
7. **Existence without a formula.** For degree 5 there is no formula, yet the pen still loops
   5 times. Knowing something exists and being able to write it down are different things.
8. **Machines compute.** A chain of arms is a computer: ornamental lathes, tide predictors,
   Kempe's linkages, a root-finding machine. The spirograph is not a metaphor for the
   polynomial; it **is** the polynomial, run in brass.
9. **(Far.)** The same loop count is the Nyquist test that tells an engineer whether a
   feedback amplifier will squeal (Nyquist, Bell Labs, 1932): count how many times a curve
   goes round a point. (For the person, given their EE background; the viewer can get it as
   a single sentence.)

---

## Central pictures (16)

Each: how it fills the frame, how it moves, what it proves.

### 1. Bombelli's pen (z³ − 15z − 4 on the knob)
- **Frame.** The spirograph of Bombelli's cubic alone on black: three arms (the z³ arm, the
  −15z arm, the constant −4), the pin at centre, the pen's trail glowing. A small inset of
  the z-plane with the circle and the three roots as dim dots on the real axis.
- **Moves.** The knob turns R up from 0.1. Loop count 0 → 1 at R ≈ 0.268, → 2 at R ≈ 3.732,
  → 3 at R = 4 (checked: roots 4, −2 ± √3). Each jump is a single step, though the
  coefficients are real, because these roots are real with different sizes.
- **Proves.** A real cubic whose roots Cardano could only reach through √−121 is counted
  cleanly by a plane picture. Also a single-jump case that needs no complex coefficients:
  real roots of different sizes jump one at a time; only conjugate pairs jump in twos.

### 2. Cardano's impossible rectangle becoming two arrows
- **Frame.** Left half at first: a rectangle with perimeter fixed (sides adding to 10) whose
  area grows to at most 25 as it squares up; a dashed target "40" it can never reach. Then
  the frame opens into the plane.
- **Moves.** The rectangle flexes and stalls at the 5 × 5 square. The number line lifts a
  vertical axis out of itself; two arrows 5 ± √15 i grow from the origin; tip-to-tail they
  add to 10; multiplying, angles cancel and lengths multiply: √40 · √40 = 40.
- **Proves.** The "impossible" answers really satisfy the problem as arrows. A bridge from
  what the viewer knows (multiplying rotates and scales) to "these numbers are fine".

### 3. Gauss's two curves (z² + 1, then z⁵ + 3z² + 1)
- **Frame.** The z-plane full frame. Blue curve where Re p = 0, orange where Im p = 0. For
  z² + 1 these are the hyperbola y² − x² = 1 and the two axes (xy = 0); they cross at ±i.
  A large circle drawn over them.
- **Moves.** The circle grows. On a big circle the blue and orange curves cut it in 2n
  points that **alternate** blue, orange, blue, orange (checked: 4 and 4 sign changes for
  z² + 1 on |z| = 5; 10 and 10 for the quintic on |z| = 3). Follow a blue branch in from
  the edge: it must hit an orange branch before getting out again. Crossings flare as roots.
- **Proves.** Gauss's argument: alternating ends force the curves to cross inside. And,
  split-screen with the spirograph: z on the circle meets a blue curve **exactly** when the
  pen crosses the vertical line through the pin. A pen winding n times crosses that line 2n
  times. Gauss's 2n points are the pen's 2n axis crossings. The two pictures are one.

### 4. Argand's tiny spirograph
- **Frame.** A |p| landscape (height = distance of the pen from the pin), seen low and wide,
  with pits going down to the floor at the roots. A walker stands at a point z₀ that is not
  a pit.
- **Moves.** A small circle is drawn round z₀. Beside it, its spirograph: the pen traces a
  small loop around p(z₀), which is not the pin. Close to z₀ the polynomial looks like
  p(z₀) + c·h^k, so the small loop is a little circle (traversed k times) around p(z₀). Some
  point on it is nearer the pin. The walker steps there; repeat; the walker slides down to
  a root.
- **Proves.** A point where p is not zero is never the lowest point: there is always a
  direction downhill. With the lowest point known to exist, it must be a root. And Argand's
  proof turns out to be the spirograph again, at a tiny scale round a point instead of the
  origin.

### 5. d'Alembert's gap: a valley that runs away (e^z beside a polynomial)
- **Frame.** Two landscapes side by side, |e^z| and |z² + 1|. |e^z| = e^x is a ramp sloping
  down forever to the left, always above zero; the polynomial is a bowl rising on all sides
  with two pits.
- **Moves.** A walker on the e^z ramp always finds a lower step, forever, and never arrives.
  Then the spirograph of e^z on growing circles: the pen swings wildly (its angle is
  R sin t) but never once goes round the pin: loop count 0 for every R. No fastest arm ever
  takes over, because e^z has infinitely many arms.
- **Proves.** "You can always go lower" is not enough; the lowest point must exist.
  Polynomials have it because the top arm wins at large R, so the pen is far from the pin
  outside some disc. This is exactly why the knob argument needs a **finite** chain with a
  longest arm at the end. e^z: no zeros, and no contradiction.

### 6. The guilloché watch face (geometric chuck, rose engine)
- **Frame.** Full frame, a close-up of an engraved pattern: the fine interlaced loops on an
  old watch dial or banknote, cut by an ornamental lathe whose stacked stages each turn at a
  set ratio **(geometric chuck: 19th century, Holtzapffel-era lathes; details unverified)**.
- **Moves.** The camera pulls back; the pattern's one line is retraced by a chain of arms
  appearing out of it, each turning at its own whole-number speed. The arms relabel as
  a₀, a₁z, a₂z², ...
- **Proves.** A chain of arms turning at speeds 0, 1, 2, ..., n with the pen at its tip is
  the same thing as a polynomial walked round a circle. Old craftsmen were drawing
  polynomials. (An opening, or the move into the toy.)

### 7. Ptolemy's sky: loops are not windings
- **Frame.** Earth at the pin; Mars riding an epicycle on a deferent; its path seen from
  Earth with retrograde loops.
- **Moves.** The planet draws loop after loop. A counter at the pin counts how many times
  the line from Earth to Mars turns all the way round: once per orbit, however many little
  loops appear. Then the same with the quintic at a middle R: petals everywhere, loop count
  2.
- **Proves.** What counts is how many times the pen goes round the pin, not how many petals
  or self-crossings the curve has. It heads off the first misconception the toy invites.

### 8. The isograph at Bell Labs **(machine's details unverified)**
- **Frame.** A drafting table, full frame from above: gears driving arms at speeds 1, 2, ...,
  10, a pen at the tip, a pin, an engineer's crank labelled R.
- **Moves.** The engineer cranks R until the pen's curve passes through the pin, reads off R
  and the angle on the gear: one root found. Crank on to the next.
- **Proves.** The knob argument is not just a proof, it is an algorithm someone ran with
  brass for real work (filter design). The look "where it breaks" (arms that grow with R) is
  exactly what such a machine has to engineer.

### 9. The Tusi couple: an arm turning backwards
- **Frame.** A small circle rolling inside one twice its size; a point on the rim travels in
  a straight line (al-Tusi, 13th century).
- **Moves.** Redraw it as two equal arms, e^{it} and e^{−it}: one forward, one backward. Their
  sum slides along the real axis: e^{it} + e^{−it} = 2 cos t.
- **Proves.** The viewer's Euler formula seen as a machine. And it marks the line between a
  real spirograph and ours: a gear rolling **inside** a ring gives an arm turning backwards
  (a negative power of z). A polynomial only has arms turning forwards. That is the honest
  place where the toy and the theorem part.

### 10. Leibniz's x⁴ + 1: four at once
- **Frame.** The spirograph of z⁴ + 1, two arms only (z⁴ and 1).
- **Moves.** Below R = 1 the constant arm is longer: loop count 0. At R = 1 the arms are
  equal, and the pen touches the pin four times in one lap. Above: loop count 4. The four
  roots light up on the unit circle at 45°, 135°, 225°, 315°; they pair up as mirror images
  and each pair multiplies to a real quadratic: z² + √2 z + 1 and z² − √2 z + 1.
- **Proves.** A quadruple jump (all four roots the same size). And Gauss's form of the
  theorem: every real polynomial splits into real pieces of degree 1 and 2. Leibniz's
  counterexample dissolves.

### 11. The harmonograph and Lissajous' tuning forks
- **Frame.** Two pendulums (or two tuning forks with mirrors) steering one pen, drawing a
  Lissajous figure; 2:1 gives a figure-eight **(Lissajous 1857, Blackburn's pendulum 1844:
  unverified dates)**.
- **Moves.** Swap the pendulums for spinning arms: the pen's x coordinate becomes a waveform
  under the drawing, a sum of harmonics whose amplitudes are the arm lengths.
- **Proves.** A polynomial on a circle is a finite Fourier series: arm k is harmonic k. The
  viewer who knows a little Fourier sees the same object.

### 12. The plane rising out of the line (Wessel, Argand, Gauss's "lateral" numbers)
- **Frame.** The number line across the frame; a quarter-turn arrow.
- **Moves.** Multiply by −1: the arrow flips through a half turn. Multiply by i: it stops
  halfway, pointing up. A vertical axis is born. Gauss suggested calling 1, −1, i the
  direct, inverse and lateral units, so the "impossible" would lose its mystery **(Gauss
  1831; wording from memory, unverified)**.
- **Proves.** i is a quarter turn, which the viewer half knows. A bridge to the arrows the
  spirograph is made of.

### 13. Kempe's linkage signs its name, then grows its arms
- **Frame.** A tangle of rigid rods and pins tracing a handwritten word (Kempe 1876: a
  linkage can trace any algebraic curve; the "sign your name" phrase is a later popular
  gloss **(unverified)**).
- **Moves.** The rods simplify to our chain of arms; then, unlike any real linkage, the arms
  stretch as the knob turns: |a_k| R^k.
- **Proves.** Shows the viewer exactly what is idealised: a real linkage has fixed rods; the
  proof needs the k-th arm to grow like R^k. Says where the look breaks.

### 14. The quintic that has no formula still winds 5 times
- **Frame.** Left: Cardano's formula as a tree of cube roots and square roots, growing for
  degree 3, sprawling for degree 4, then crumbling for degree 5. Right: the spirograph of
  x⁵ − x − 1.
- **Moves.** The formula falls apart; the pen calmly loops 0 times at R = 0.5 and 5 times at
  R = 1.5 (checked; root sizes 0.842 ×2, 1.099 ×2, 1.167).
- **Proves.** The theorem says the roots exist; it does not say you can write them down.
  Existence and formula are different things.

### 15. Gauss's necklace on the big circle
- **Frame.** A big circle in the z-plane with 2n beads, blue and orange alternating, where
  the circle meets the two curves.
- **Moves.** Shrink the circle. Beads slide; a blue and an orange bead meet and pass through
  each other precisely when the circle passes over a root. At the tiny circle the necklace
  has 0 or 2 beads that don't alternate around the full turn **(behaviour at small R needs
  checking per example)**.
- **Proves.** A second way to count roots: the alternation pattern changes only at roots.
  Same knob, Gauss's eyes. Exploratory; check before keeping.

### 16. Girard's hidden roots: the quintic's four missing answers
- **Frame.** First the real graph y = x⁵ + 3x² + 1, crossing the axis once (at x ≈ −1.509).
  Then the graph tilts back into the z-plane and becomes the landscape |p(z)|.
- **Moves.** Pits open off the real axis: two at size 0.575, two at 1.415 (checked). The
  spirograph's knob sweeps past them: 0, 2, 2, 5 loops at R = 0.3, 0.8, 1.2, 3 (checked).
- **Proves.** The "impossible" roots were off the line all along; the graph of a real
  function shows only the one slice where they don't live.

---

## Ways of seeing each insight

**"There are always roots."**
- The scandal: complex numbers were forced on us by real cubics; the theorem says the
  forcing stops there.
- The landscape (d'Alembert, Argand): no false bottoms, so the lowest point is at sea level.
- Crossing curves (Gauss 1799): the blue and orange curves must meet.
- Winding (Cauchy's counting, the spirograph): the loop count must change, and it changes
  only at a root.
- Machine: the isograph finds them by cranking.

**"There are exactly n."**
- Girard's guess as a count.
- Small circle 0 loops, huge circle n loops, each root adds one.
- Gauss's 2n alternating points on the big circle.
- Factorization: peel off a root (z − w), degree drops by one, repeat n times.

**"Why the plane."**
- On a line, odd degrees must cross zero (the graph goes from −∞ to +∞; Bolzano's
  intermediate value theorem, 1817) but even ones can dodge. The algebraic proofs of Euler
  and Laplace lean on exactly this odd-degree fact plus the quadratic formula.
- In the plane, the pen has a direction to go round in; going round can't be undone
  without a hit.

**"Real coefficients jump in twos."**
- Mirror symmetry of the drawing: a real polynomial's spirograph is symmetric top to bottom.
- Gauss's statement as real factors of degree 1 and 2.

**"Gaps."**
- d'Alembert: assumed the lowest point exists (e^z shows why that's needed).
- Gauss 1799: assumed an algebraic curve entering a disc must come out (Ostrowski 1920).
- Euler, Lagrange, Laplace: assumed the roots exist somewhere and only showed they are
  complex (Gauss's criticism).
- Spirograph: assumes the loop count can only change through the pin; the "dog on a leash"
  picture makes it believable (if the leash is always shorter than your distance from the
  pole, you and the dog go round the pole the same number of times).

---

## The math

- **Bombelli's numbers.** (2 + i)² = 3 + 4i; (3 + 4i)(2 + i) = 2 + 11i. So ∛(2 + 11i) = 2 + i,
  ∛(2 − 11i) = 2 − i, and their sum is 4, a root of x³ = 15x + 4. Other roots −2 ± √3
  (≈ −0.268, −3.732). Checked.
- **Cardano's numbers.** (5 + √15 i) + (5 − √15 i) = 10; (5 + √15 i)(5 − √15 i) = 25 + 15 = 40.
- **Gauss's curves for z² + 1.** With z = x + iy: Re p = x² − y² + 1, Im p = 2xy. Re p = 0 is the
  hyperbola y² − x² = 1; Im p = 0 is the two axes. Crossings at (0, ±1), i.e. ±i.
- **The big circle (top arm wins).** For z⁵ + 3z² + 1 on |z| = 3: top arm 3⁵ = 243, the others
  together at most 3·9 + 1 = 28. The leash is shorter than the distance: 5 loops.
- **The small circle (constant arm wins).** On |z| = 0.3: constant arm 1, the others at most
  3·0.09 + 0.3⁵ ≈ 0.272. 0 loops.
- **Argand's step.** p(z₀ + h) = p(z₀) + c h^k + (smaller terms), with c ≠ 0 the first
  non-zero coefficient after the constant. Choose the direction of h so that c h^k points
  straight back at the pin from p(z₀): |p| goes down. (Euler's formula: h = r e^{iθ} turns
  c h^k by kθ, so some θ works.)
- **Conjugate pairs.** (z − w)(z − w̄) = z² − 2 Re(w) z + |w|²: all real. Real coefficients mean
  roots come in mirror pairs with equal size, so the loop count jumps by 2.
- **Single jumps on demand.** (z − 0.5)(z − 2i) = z² − (0.5 + 2i)z + i: loop counts 0, 1, 2 at
  R = 0.3, 1, 3. Checked.
- **x⁴ + 1 = (x² + √2 x + 1)(x² − √2 x + 1).** Checked.
- **Named results that can appear:** the fundamental theorem of algebra (Gauss's 1799 form:
  real factors of degree 1 and 2; modern form: n complex roots); Abel–Ruffini (no formula in
  roots for degree 5, 1824); the intermediate value theorem (Bolzano 1817), the viewer's
  "a continuous graph from below to above crosses zero"; Euler's formula, already known.

---

## Cases to test it on

| Case | Root sizes | Loop counts (checked) | What it adds |
| --- | --- | --- | --- |
| z² + 1 | 1, 1 | 0 at R = 0.5; 2 at R = 2 | the very first scandal; a double jump |
| z³ − 15z − 4 (Bombelli) | 0.268, 3.732, 4 | 0, 1, 2, 3 at R = 0.1, 1, 3.9, 5 | real roots, single jumps; the cubic that forced complex numbers |
| z⁴ + 1 (Leibniz) | 1 ×4 | 0 at 0.9; 4 at 1.1 | quadruple jump; the "counterexample" |
| z⁵ + 3z² + 1 | 0.575 ×2, 1.415 ×2, 1.509 | 0, 2, 2, 5 at 0.3, 0.8, 1.2, 3 | the brief's main case; double then double then single |
| x⁵ − x − 1 | 0.842 ×2, 1.099 ×2, 1.167 | 0 at 0.5; 5 at 1.5 | no formula, still 5 |
| (z − 0.5)(z − 2i) | 0.5, 2 | 0, 1, 2 at 0.3, 1, 3 | clean single jumps with complex coefficients |
| zⁿ alone | 0 ×n | n for every R > 0 | the knob does nothing; all roots sit at the pin from the start |
| (z − 1)² | 1, 1 | 0 below 1, 2 above | a repeated root also jumps by 2: the pen grazes the pin and turns back |
| e^z | none | 0 for every R | not a polynomial: no top arm, no zeros, and the argument correctly says nothing |
| a real two-wheel Spirograph (inner ring) | — | — | has an arm turning **backwards**: not a polynomial; where the toy breaks |

---

## Connections

- **Ptolemy's epicycles** (deferent plus epicycles = chain of arms); Fourier series as
  epicycles; the viewer's intro Fourier.
- **Guilloché and the geometric chuck:** banknote and watch-dial patterns cut by stacked
  rotating stages (anti-counterfeiting because the curves are hard to copy).
- **The Spirograph toy** (Denys Fisher, 1965; sold in the US by Kenner from about 1966-67
  **(unverified)**). Its curves are epitrochoids (wheel outside: both arms forward, a
  polynomial-type curve) and hypotrochoids (wheel inside a ring: one arm backward). Ring and
  wheel tooth counts are not in ratio 1:2:3..., so its curves close only after many laps;
  a polynomial's arms turn at whole-number speeds and close in one lap. Earlier
  spirograph-like devices existed (a "Wondergraph" in a 1908 catalogue; Abdank-Abakanowicz
  around 1900 **(both unverified)**).
- **Kempe's universality theorem** (1876): linkages draw any algebraic curve. Peaucellier's
  linkage (1864) draws an exact straight line.
- **The Tusi couple** (13th century): two arms turning opposite ways make a straight line,
  2 cos t = e^{it} + e^{−it}.
- **Tide-predicting machines** (Kelvin, 1870s): pulleys summing rotating components to
  predict the sea, a Fourier synthesiser in brass **(dates approximate)**.
- **Bell Labs, twice:** the isograph root finder (1930s, **unverified**) and Nyquist's
  stability criterion (1932): an amplifier with feedback is stable or not according to how
  many times a curve goes round the point −1. Same counting as the spirograph. Root locus
  (Evans, 1948) is literally watching roots move as a knob turns.
- **Hamilton's search for 3D numbers** (quaternions, 1843): he went looking for a bigger
  number system; for polynomials, the theorem says the plane already suffices.
- **Abel–Ruffini and Galois:** existence versus formula.
- **Bolzano's intermediate value theorem** (1817): the one-dimensional cousin of the
  argument; the spirograph argument is its two-dimensional upgrade.

---

## Things that can be heard

1. **Root clicks.** A soft click each time the pen crosses the pin as the knob turns. For
   z⁵ + 3z² + 1: click-click (a pair), click-click, click. Five clicks in all; the pairs are
   audible as the conjugate twins.
2. **Arms as overtones.** Play the pen's x coordinate as audio at a fundamental (one lap per
   period): arm k is the k-th harmonic, with loudness |a_k| R^k. Turning the knob up, the
   sound goes from a dull near-silence (only the constant arm, which is silent DC) to a
   bright tone dominated by the n-th harmonic. The knob turns the timbre.
3. **Phase as pitch** **(needs a listening test)**. A tone whose phase follows the pen's angle
   round the pin: its average frequency is (loop count) × (laps per second). Each root the
   circle passes adds one lap rate to it, a step up the harmonic series. Perceived pitch may
   not follow the average cleanly; check before keeping.
4. **Lissajous' tuning forks.** Two forks an octave apart draw a figure-eight; the sound and
   the drawing are one instrument (19th-century demonstration).
5. **The toy's ratchet.** The Spirograph's gear teeth clicking against the ring: a tick per
   tooth, a bigger tick per lap. A playful bed for the opening.
6. **Nyquist's squeal.** An amplifier with too much feedback howls; the curve that decides
   it is a loop round −1. A one-line aside for the EE-minded.

---

## Transitions

1. **Watch dial → arms.** Zoom into a guilloché pattern until a single line remains; arms
   grow out of the line and take over drawing it.
2. **Rectangle → plane.** Cardano's stalled rectangle flattens to the number line; the line
   sprouts a vertical axis; the two impossible arrows grow out of it. That plane is the
   stage for the rest of the video.
3. **Domain ↔ drawing.** Gauss's curves in the z-plane on the left, the spirograph on the
   right; as z moves on the circle and touches a blue curve, the pen touches the vertical
   axis at the same instant; the two halves slide together into one.
4. **Tiny circle → big circle.** Argand's small circle round z₀ grows until it is the knob's
   circle round the origin: the same move at another scale.
5. **Ptolemy's Earth → the pin.** The sky's loops shrink to a pen's petals; Earth becomes the
   pin.
6. **Real graph tilting into the plane.** y = p(x) on the real line rotates back to become the
   slice of the |p| landscape along the real axis; the other pits appear beside it.
7. **Formula tree crumbling → pen still drawing.** Cardano's radicals fall away like leaves;
   behind them the quintic's pen keeps looping.

---

## Endings

1. **The family portrait.** The ledger reassembled as a line of small pictures on one
   spirograph: Bombelli's cubic (why complex numbers), Gauss's crossing curves (the pen's
   axis crossings), Argand's tiny circle (downhill), the knob (counting). Four proofs, one
   toy.
2. **Gauss's return** **(unverified details)**: in 1849, fifty years after his dissertation,
   Gauss published a fourth proof, a reworking of the first, now with complex coefficients.
   Ending by returning to the opening picture with new eyes is the same move.
3. **The machine was real.** End on the isograph (if verified): someone did crank the knob
   to find the roots, and the pen crossing the pin was the answer they wrote down.
4. **The last invention.** Back to opening question 1: i was the last number algebra needed.
   The pen loops n times on the big circle; n roots glow inside; nothing is left outside the
   plane.
5. **The toy handed back.** A real Spirograph with fixed gears and its backward-turning wheel:
   what polynomial does it draw, and what can it count? (An invitation, and an honest
   statement of where the idealised look parted from the toy.)
6. **The squeal.** One line for the engineers: the same count decides whether an amplifier
   is stable, so this proof is quietly at work in every feedback loop.

---

## Notes for the merge

- Strongest archive finds, in my view: Gauss's 2n alternating points **are** the spirograph's
  axis crossings (a real weave, picture 3); Argand's proof **is** a tiny spirograph
  (picture 4); e^z as the case where the argument rightly says nothing (picture 5); Bombelli's
  cubic as a real-coefficient case with single jumps (picture 1); the inner-ring Spirograph's
  backward arm as the honest "where the look breaks" (picture 9).
- To verify before any of it reaches narration: the isograph (name, date, how it worked);
  Leibniz's x⁴ + 1 claim and date; Girard's wording; Cardano's wording; Gauss 1831 "lateral";
  Gauss 1849 details; Argand 1806 vs 1814; the Spirograph's toy-fair and Kenner dates;
  geometric-chuck details; the Wondergraph.
