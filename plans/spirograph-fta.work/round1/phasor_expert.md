# Round one: phasor expert (craft)

Lens: what phasor already draws beautifully that bears on "a spirograph proves the fundamental
theorem of algebra", how to use each thing in a way nobody expects, and exactly what is
missing. Quantity, not judgement. Every number marked (checked) was computed in this session
(numpy, `np.roots` and unwrapped-angle winding on 20 000 samples); the rest is marked (check).

Running example: p(z) = z^5 + 3z^2 + 1 (real coefficients), and its twin
q(z) = z^5 + 3z^2 + 0.4i z + 1 (one complex coefficient, so the count climbs one at a time).

Numbers that the pictures below lean on (checked):
- p: zero radii 0.575 (x2), 1.415 (x2), 1.509. Loops round the pin: 0 at R = 0.3 and 0.57;
  2 at 0.8 and 1.2; 4 at 1.45; 5 at 1.52 and 3.
- p, "one arm is longer than all the others together": the constant arm below R = 0.561; the
  3z^2 arm from 0.599 to 1.348; the z^5 arm above 1.509. Every plateau of the count has one
  winning arm, and it wins by exactly its own speed: 0, 2, 5. Zeros live only in the gaps
  where no arm wins (0.561-0.599 and 1.348-1.509).
- p, where two arms tie (|a_j| R^j = |a_k| R^k): const vs 3z^2 at R = 0.577 (zeros 0.575 x2);
  3z^2 vs z^5 at R = 3^(1/3) = 1.442 (three zeros 1.415, 1.415, 1.509). The tie radii predict
  where the zeros sit, and the jump in slope (2, then 3) predicts how many.
- q: zero radii 0.514, 0.642, 1.386, 1.448, 1.511. Loops 0, 1, 2, 3, 4, 5 at R = 0.3, 0.62,
  0.7, 1.42, 1.45, 1.6. Single jumps.
- A real Spirograph (wheel radius r rolling inside a ring of radius R_ring, pen at distance d
  from the wheel's centre) draws (R_ring - r) e^{it} + d e^{-i (R_ring - r)/r t}: two arms, the
  second spinning *backwards*. Over one closed drawing it winds round the centre once per lap
  of the wheel when d < R_ring - r (ring 96, wheel 36, hole 24: 3 laps, winding 3), and
  backwards when d > R_ring - r (ring 96, wheel 64, hole 50: winding -1; ring 96, wheel 72,
  hole 60: winding -1). That needs a wheel bigger than half the ring. The longer arm wins on
  the real toy too. (checked numerically; check on a physical toy before saying it on camera)

---

## What phasor has (the craft inventory for this video)

Drawn beautifully now, with exact names:

- **`cx.DomainColoring`** in the prism look (`preset="prism"`, or any `prism` look):
  `function`, `radius` (zeros glow this far), `lines` (glowing rays of constant phase per
  turn, plus a ring each time |f| doubles), `ambient`, `hue`, `line_glow`, `light`. Zeros of a
  polynomial are points of light with the full phase wheel wrapped round them; its semantics
  list the zeros (useful for checking claims). **`to` + `blend`** draws (1 - b) f + b g, a true
  function at every frame: a straight-line homotopy between two polynomials, with no seams.
  **`a`** is one animatable constant inside the formula (zeros move, nothing recompiles).
- **`cx.ComplexMap`**: a rectangular grid pushed through f (`amount`, `path="family"`,
  `center`, `extent`, `lines`, `samples`, `limit`).
- **`filt.PhasorField`**: many turning hands r_k lambda_k^n, hue by the angle each points at,
  seated `spiral`/`grid`/`line`, with **exact motion blur** (`frame_ticks`, `shutter`): a fast
  hand becomes a fan, a very fast one a disc of light. With poles on the unit circle at angles
  k * dtheta and residues a_k R^k, hand k is exactly the arm a_k R^k e^{ikt}, and the
  semantics' `sum` is p(R e^{it}). This is the spirograph's arms, side by side.
- **`fourier.Epicycles`** (`points`, `terms`, `phase`, `trace`; preset `glowing`): a chain of
  circles drawing a closed curve, coefficients taken by FFT of the points, largest first. Fed
  a sampled hypotrochoid with `terms=2` it gives exactly the real toy's two arms.
- **`linalg.Arrow(start=, end=)`** with **expressions**: arms chained tip to tail today,
  `arm_2.start = expr("arm_1.end")`, ends written with `cos`, `sin`, `vec`, and a **`Value`**
  for the knob R and one for the angle. No new code for a live chain of arrows.
- **`sweep(path, value)`**: runs a number evenly with a live readout `<id>.readout` beside
  it: the radius knob's dial. `morph(..., until="marker")` for a knob that drifts while the
  voice talks. `log:` easings for a camera that zooms by even factors.
- **`Counter(value=expr(...), prefix=, digits=)`**, **`Tracer(path=, trail=)`** (preset
  `comet`: a glowing pen riding a curve), **`Line(points, progress, hue_along, hue)`** with
  `trace`, **`become(a, b)`** (one curve turns into the shape of another: the circle |z| = R
  into its image p(R e^{it})).
- **`geo.ParametricSurface`** + orbit camera: formulas in u, v, so Re and Im of p(v e^{iu})
  can be written out by hand (v^5 cos 5u + 3 v^2 cos 2u + 1, ...). Buildable today: the tower
  of every spirograph curve stacked by R (picture 2 below).
- **`cloud.PointCloud(source="roots", degree=, coefficients=, twist=)`**: the roots of every
  +-1 polynomial of a degree, a million points of light, `twist` making them glide.
- **`calc.Graph`**, **`calc.VectorField`**, **`geo.FlowParticles`**, **`dyn.PhasePortrait`**
  and **`dyn.FixedPoints`** (real formulas f, g; a Newton flow can be written out by hand for a
  small polynomial), **`calc.LoopIntegral`** (Green's theorem, but only round a circle of a
  real field).
- **`ac.Directivity(kind="array", elements=, spacing=, frequency=, steer=)`** and
  **`filt.PoleZero` / `filt.transfer_plane` / `filt.FrequencyResponse`**: a uniform array's
  pattern and an FIR filter's response are both a polynomial walked round the unit circle
  (connections, below).
- **`Equation(parts, colors, keys)`** + `transform`: parts keyed by meaning glide while their
  text changes: a z^k turning into R^k e^{ikt} in place, each term in its arm's colour.
- Sound: **`s.cue(marker, "tone", midi=, voice=, dur=)`**, built-ins `tick`, `chime`, `pop`,
  `whoosh`, `swell`; **`s.bed(file)`** for a WAV the script itself synthesizes with numpy into
  the scene's folder (the docs do exactly that).
- `layer="overlay"` for the ledger column at the frame's edge; `narrate` markers; `pace()`.

## What phasor lacks (exact names, as wishes)

1. **A spirograph chain with given coefficients and a radius knob.** Wanted:
   `fourier.Epicycles(coefficients=((k, (re, im)), ...), radius=R, order="frequency",
   pos=, pin=(0, 0), trace_samples=, hue_by="arm")` (arm k drawn at a_k R^k, fixed order by
   power), or a new `cx.Spirograph(coefficients=, radius=, phase=, trace=, pin=)`. Today
   `Epicycles` only takes `points`, sorts arms by size (so arms would *reorder* mid-sweep as R
   changes which is longest: a hazard), has no `pos`, no pin and a 160-sample trail.
   Closest now: chained `linalg.Arrow`s by expression plus a scene-local trail type.
2. **A turn counter** (already on `WISHLIST.md`, 2026-12-31, cards 1 and 6): a needle from the
   pin to the pen whose unwrapped angle accumulates into "loops: 2.37", optionally with ticks
   each time it passes a fixed ray. Wanted name: `calc.TurnCounter(path=, about=, progress=)`
   with semantics `turns`, `crossings`.
3. **Movable zeros in `cx.DomainColoring`** (on `WISHLIST.md`): `zeros=[(re, im), ...]` as
   animatable parameters; now only one constant `a`, and `to`/`blend`.
4. **A polar grid in `cx.ComplexMap`**: `grid="polar"`, `radii=`, `rays=`. The image of the
   circle |z| = R under p *is* the spirograph curve, so a polar ComplexMap would draw the
   whole family of spirograph curves at once and morph them out of their circles.
5. **`cx.ModulusSurface(function=, height="abs"|"log_abs", color="phase")`**: the analytic
   landscape |p| over the plane in 3D with phase hue (`geo.ParametricSurface` can do the height
   by a hand-expanded formula, but has no `atan2` to colour by phase).
6. **Complex formulas for flows**: `dyn.PhasePortrait(fz="-p(z)/p'(z)")` or a
   `cx.NewtonFlow(function=)`; and **`cx.Fractal(kind="newton", function=)`** (Newton basins).
7. **`calc.LoopIntegral` round any closed path**, with `measure="winding"` (the integral of
   d(arg)), so the contour-integral route can be a cameo on the pen's own curve.
8. **A parameter-driven additive voice**: a sound whose partials follow document parameters
   over time, e.g. `s.drone(partials=expr(...), base_midi=)`, so the knob is heard live; now the
   script must pre-render it to a WAV bed. Also `tone` with a glide (`midi_to=`).
9. **Plain stems/bars** for |a_k| R^k (a `fourier.Stems(values=)`): `fourier.Spectrum`
   computes a windowed DFT of tones, with leakage, which is the wrong picture for exact
   coefficients. Closest now: `Line`s.
10. **A rolling-gear look** (teeth, wheel rolling in a ring) for the toy itself; closest: two
   circles and `Epicycles` with `terms=2`.

---

## Opening questions

1. "This toy has one extra dial: the size of the circle the pen walks. Turn it up slowly.
   How many times will the pen go round the pin at the end?" (Predict: the viewer sees five
   arms; does the count go 0 to 5? 0 to 1? stay put?)
2. "There is no formula for the roots of a fifth-degree polynomial. So how does anyone know it
   has five?" (Existence without a recipe: the toy will find them without solving.)
3. "x^2 + 1 has no roots on the number line. Where did its two roots go?" The toy, with
   p = z^2 + 1, goes from 0 loops to 2 loops at exactly R = 1: both at once.
4. "Five arms, one pen. Which arm decides how many loops it draws?" A tug-of-war: point at
   the arm you think wins, then the knob turns.
5. "Can the pen go from looping twice to looping three times without ever touching the pin?"
   Try it: drag the curve by hand (an interactive slider version; phasor has
   `scene.control`) and fail.
6. "Big wheel, hole near its rim, on a real Spirograph: which way does the drawing wind round
   the centre?" (Backwards. The arm that spins backwards is longer.)
7. "I've hidden a polynomial's roots. You may only watch this toy on circles of your choice.
   Find them." (A game: the viewer plays root hunter.)
8. "What does a polynomial sound like?" Each arm is a harmonic; turn the knob and listen to
   the pitch climb in steps.
9. "Shrink the circle to a dot. What does the pen draw?" (A dot at a_0, nowhere near the pin
   unless a_0 = 0.) "Now make it as big as the screen."
10. "A dog on a leash walks round a lamp post with its owner. The owner goes round five times.
   How many times does the dog?" (It depends on the leash; that is the whole proof.)
11. "Why five? Why does a degree-5 polynomial get exactly five roots, not 'at least one'?"
12. "Here is a twisted horn made of every drawing this toy can make, stacked up. Where does it
   touch the pole through its middle?"

## Destinations

1. (Obvious) Every degree-n polynomial has a root, in fact n of them counted properly: the
   loop count is 0 on a tiny circle and n on a huge one, and it can only change when the pen
   passes over the pin, which is when the circle passes over a root.
2. The loop count is a root detector: loops on any circle = roots inside it. The viewer can
   use it: box in a root of a quintic by halving circles, with no formula (the toy as an
   algorithm, like 2swap's bot that never searches the whole tree).
3. "The longest arm wins": if one arm is longer than all the others together, the pen loops
   exactly as fast as that arm spins. So the count can be read off the arm lengths without
   drawing anything, and the radii where arms tie say roughly where the roots are (0.577 and
   1.442 for p; the roots are at 0.575 and 1.415/1.509).
4. Existence without construction: you can prove something is there without being able to
   point at it. A continuous whole number cannot change without a reason, and the only reason
   available is a root.
5. A polynomial walked round a circle is a finite Fourier series: arm k is the k-th harmonic,
   its length a_k R^k. The viewer's Euler formula and signals course were the spirograph all
   along; their filter's zeros and an antenna array's nulls are the same picture at R = 1.
6. The toy on the shelf is a slightly different machine: its pen arm spins backwards (a
   negative power of z, a pole at the centre), so its loop count is "laps of the wheel" or
   "minus spins of the pen", whichever arm is longer. The theorem's machine is the toy with
   every arm spinning the same way.
7. Feel: a children's drawing toy was carrying Gauss's theorem the whole time; the twisted
   horn of all its drawings touches its axis exactly n times.

## Central pictures

Each: fills the frame / moves / proves. Then how phasor makes it (has / lacks).

1. **The knob spirograph.** Fills: one chain of n + 1 arrows from the centre, arm k in its
   own hue, the pen a bright comet, the pin a small steady light at the origin, the knob's
   readout "R = 0.30" and a loop count in a corner. The camera scales with the drawing
   (camera height tied by expression to the total arm length, `log:` easing) so the curve
   always fills the frame across five orders of magnitude (R^5 runs 0.0024 to 243). Moves: a
   lap is drawn, the knob nudges, the next lap is drawn over the fading last one; then a slow
   continuous sweep where arms visibly grow at different rates (the constant arm shrinks into
   the background, the z^5 arm swells). Proves: 0 loops small, n loops big, and the count
   changes only at the instant the curve sweeps over the pin. Phasor: chained
   `linalg.Arrow`s by expression with a `Value` knob and `sweep` readout (has); the pen trail
   and the auto-scale need a scene-local type or wish 1 (lacks a coefficient-fed Epicycles).
   Saying why the camera may rescale: "shrinking the whole drawing never adds or removes a
   loop".

2. **The tower of all drawings.** Fills: a tall glowing horn in 3D: the curve p(R e^{it})
   drawn at height R for every R, scaled by 1/(1 + R^5) (a positive scale keeps every loop),
   the pin a vertical rod of light through its middle. Moves: grows upward as the knob turns
   (the knob *is* the height), then the orbit camera circles it; the horn twists faster as it
   rises: 0 twists at the bottom, 2 in the middle, 5 at the top. Proves: the twist count is
   constant on every stretch where the horn stays off the rod, and changes only where the
   horn touches the rod; those touch points are at heights 0.575, 1.415, 1.509 (the root
   radii) and there are exactly n of them counted with multiplicity. Phasor: has
   (`geo.ParametricSurface` with fx = (v^5 cos 5u + 3v^2 cos 2u + 1)/(1 + v^5), fy likewise
   with sin, fz = v; orbit camera; a `Line` rod; `Dot`s at the touch points). Showcase
   candidate.

3. **The circle and its shadow.** Fills: split by nothing: first the z-plane, domain-coloured
   in the prism look (glowing zeros, rays of phase), with a bright circle |z| = R. Moves: the
   circle `become`s its own image, bending and looping into the spirograph curve, then
   un-bends back; with R growing, the circle sweeps outward and each zero flares as the
   circle passes over it. Proves: the pen's direction from the pin is the hue under the point
   on the circle, so "how many times the hue wheel goes round the circle" is the loop count;
   it can only change when the circle crosses a glowing zero. Phasor: has
   (`cx.DomainColoring` prism + `lines`, `Line` circle, `become`); a polar ComplexMap (wish 4)
   would show many circles at once.

4. **Arms laid out, then chained.** Fills: n + 1 turning hands in a row, each on its own seat,
   hue by the angle it points at; hand k turns k times per lap. Moves: the tick runs; then
   each hand slides so its tail sits on the previous tip, and the row becomes the chain; at
   large R the z^5 hand is a disc of motion-blurred light while the slow hands stay sharp.
   Proves: z^k turns k times as fast as z (the viewer's own fact, now seen); the pen is just
   the sum of turning hands. Phasor: `filt.PhasorField(poles=filt.polar([1]*6, [k*d for k in
   range(6)]), residues=a_k R^k, layout="line", frame_ticks=, shutter=)` has the row and the
   blur exactly; lacks `layout="chain"` (tip to tail), so the snap is a hand-off to Arrows.

5. **The tug-of-war graph.** Fills: a log-log plot: each arm's length |a_k| R^k is a straight
   line of slope k (in that arm's hue); the upper envelope glows; a vertical cursor rides the
   knob. Moves: the cursor sweeps; the winning line changes at the corners. Proves: the slope
   of the winner is the loop count on each plateau (0, 2, 5); the corners (0.577, 1.442) are
   where the roots cluster, and the slope jumps (2, 3) count them. (Newton polygon, unnamed or
   named once.) Phasor: has (`calc.Graph` lines or `Line`s, a `Tracer` or `Line` cursor tied
   to the knob by expression).

6. **The dog, the owner and the lamp post.** Fills: the pen curve, but reread: the owner walks
   the big arm's circle, the dog is the pen, the leash is everything else (all the smaller arms
   summed). Moves: they walk together; the leash stretches and slackens but never reaches the
   post. Proves: if the leash is shorter than the owner's distance from the post, the dog loops
   exactly as often as the owner (Rouché). Phasor: has (`Dot`s by expression, a `Line` leash,
   `Tracer`). A dog sprite is a wish (an `Image` would do: `Image(path=...)` exists).

7. **Roots born from the origin.** Fills: the prism plane of z^5: one five-fold glowing zero at
   the centre. Moves: `blend` from z^5 to z^5 + 3z^2 + 1; the zero splits into five lights that
   drift to their places (two pairs and one on the negative real axis). The reverse: blend
   from the constant 1 to p, and the five roots fly in from infinity. Proves: the roots of z^n
   are obvious (all at 0), and while the polynomial changes continuously the roots move
   continuously; none vanishes. (The homotopy route up the same mountain.) Phasor: has
   (`cx.DomainColoring(function="z**5", to="z**5 + 3*z**2 + 1", blend=)`).

8. **Root hunter.** Fills: the plane with a grid of small circles, each carrying its loop
   count as a number; empty ones dim. Moves: circles with a nonzero count split into four;
   zero-count ones go dark; in a few rounds five tiny lit circles remain. Proves: loops on a
   circle = roots inside, usable as an algorithm with no formula (the quintic answered). The
   "redstone" beat: the dumbest possible machine finds the roots. Phasor: draws it with
   `Line`s and `Text` (counts computed in the script with numpy); lacks a turn counter object
   (wish 2) to make each count live.

9. **The needle and the odometer.** Fills: the pen curve with a needle from the pin to the
   pen and a dial that counts turns, 0.00, 0.37, 1.00, ... Moves: as the pen goes round the
   needle spins and the dial climbs; at the end of a lap it reads a whole number. Proves: what
   a winding number is, from the picture, before its name; it is always a whole number for a
   closed curve. Phasor: needle is an `Arrow` by expression; the running unwrapped angle needs
   an updater or wish 2.

10. **Unroll round the pin.** Fills: the pen curve, then the same curve unrolled: angle round
   the pin plotted against time along the lap, a rising staircase. Moves: `become` from the
   loopy curve to its angle graph. Proves: total rise / 2 pi = the loop count; a curve that
   passes through the pin has an undefined angle there, so the graph tears and can jump.
   Phasor: has (`Line`s and `become`).

11. **The toy on the shelf.** Fills: ring and wheel, pen hole, the classic rosette. Moves: the
   wheel rolls; the two arms appear inside it (the wheel's centre going round, the pen arm
   spinning backwards); then the big-wheel, far-hole case winds backwards. Proves: where the
   look breaks: the real toy is a sum with a backwards arm (z^-m: a pole at the centre); the
   longer-arm rule still holds. Phasor: has the two-arm chain (`fourier.Epicycles` fed the
   sampled hypotrochoid, `terms=2`); lacks a gear look (wish 10).

12. **The landscape.** Fills: |p| as height over the plane, a dark surface with pits. Moves:
   the camera skims it; a ring at height |p| = constant; a marble rolls downhill from any point
   and always ends in a pit at height 0. Proves: |p| has no low point above zero (from any
   point where p is not 0, some direction goes down: d'Alembert's lemma), so the lowest point,
   which exists because |p| is huge far away, is a root. The second route up the mountain.
   Phasor: `geo.ParametricSurface` with a hand-expanded height (has); phase colour needs wish 5.

13. **The harmonic bars.** Fills: six bars, arm lengths |a_k| R^k on a log scale, labelled
   0..5, beside the spirograph. Moves: as R grows the tallest bar walks right in steps (0, then
   2, then 5). Proves: the same tug-of-war in the viewer's signals language: when one harmonic
   outweighs the rest put together, the loop count is its number. Phasor: `Line`s (has); exact
   stems wish 9.

14. **The sky of every polynomial.** Fills: a million points of light, the roots of every +-1
   polynomial of degree 18. Moves: slow fall into the structure; `twist` tears the ring.
   Proves (lightly): the theorem is about every one of them at once: each contributes exactly
   18 points. Phasor: has (`cloud.PointCloud(source="roots", degree=18, twist=)`). Showcase
   candidate, as an ending, with care: it proves little beyond scale.

15. **All at once: z^n - 1.** Fills: the knob spirograph for z^8 - 1. Moves: the knob passes
   R = 1, and the count leaps 0 to 8 in one instant: the curve passes through the pin eight
   times in one lap. Proves: the roots of unity all sit on one circle (the viewer's FFT bridge,
   if they had it); a jump can be by many at once, which is why we count with multiplicity.
   Phasor: same as picture 1.

## Ways of seeing (each insight, many ways)

- The loop count: arms (picture 1), hue wheel round a circle (3), twists of a horn (2), a
  needle's odometer (9), a staircase (10), ticks heard each lap (sound 2).
- Why it can only change at a root: the pen must cross the pin to unhook a loop (1); the horn
  must touch the rod (2); the circle must sweep over a glowing zero (3); the staircase tears
  (10).
- Why n at the end: the z^n arm wins (5, 13); the dog follows the owner (6); the bars walk
  right (13); the top of the horn twists n times (2).
- That roots exist at all: count changes from 0 to n (1); landscape pits (12); roots born from
  the origin and carried along (7).
- Where the roots are: corners of the tug-of-war (5); root hunter (8).

## The math (a few named results, built from the picture)

- **Euler** (callback, written beside): R e^{it} is the arrow walking the circle; z^k = R^k
  e^{ikt} turns k times per lap. Then p(R e^{it}) = sum a_k R^k e^{ikt}, built term by term,
  each term in its arm's colour (`Equation` with `keys`, `transform` from a_k z^k to a_k R^k
  e^{ikt} in place).
- **Winding number** (named after the needle has been seen): the number of times a closed
  curve goes round a point; always a whole number.
- **The counting rule** (the argument principle without integrals): loops of p round 0 on
  |z| = R = number of roots inside |z| < R. Numbers: 0, 2, 2, 4, 5 at R = 0.3, 0.8, 1.2, 1.45,
  3 for p; 0..5 one by one for q.
- **A whole number that changes continuously is constant**: so the count can only change when
  the loop count is undefined: when the pen hits the pin.
- **Rouché, as the dog on a leash**: if |a_m| R^m > sum of the other arms, loops = m. Worked:
  for p, const wins below 0.561, 3z^2 wins on 0.599-1.348, z^5 above 1.509.
- **Newton polygon** (optional, one line): tie radii 0.577 and 3^(1/3) = 1.442; slope jumps 2
  and 3.
- **Fundamental theorem of algebra** (Gauss, 1799, named at the end): degree n, n complex roots
  with multiplicity.
- Optional second route: **d'Alembert's lemma / minimum modulus** (the landscape).
- Callback to EE (for the person; can be written beside): **Nyquist's criterion** is the same
  count: loops of the loop-gain curve round -1.

## Cases to test it on

1. p = z (one arm): 1 loop for every R; the root at 0 is inside every circle.
2. z^2 + 1: 0 loops, then 2 at R = 1 exactly (the curve hits the pin at t = +-90 degrees):
   the "missing" roots +-i found, and the conjugate-twin double jump becomes a beat.
3. z^5 + 3z^2 + 1: 0, 2, 2, 4, 5; three plateaus each with a winning arm.
4. z^5 + 3z^2 + 0.4i z + 1: 0, 1, 2, 3, 4, 5 one at a time.
5. z^8 - 1: 0 to 8 in one instant at R = 1.
6. (z - 1)^2: jumps by 2 at one point: a double root, counted twice.
7. a_0 = 0 (z^3 + z): the pen starts on the pin; the count is 1 for every small circle.
8. The real toy: ring 96, wheel 36, hole 24 (winding 3) vs ring 96, wheel 64, hole 50
   (winding -1).
9. Degree 18 +-1 polynomials (the sky).

## Connections

- **Fourier / epicycles**: a polynomial on a circle is a finite Fourier series with only
  non-negative frequencies (every arm turns the same way); 3b1b's epicycle drawings use both
  directions. (Careful: `fourier.Winding` in phasor is the "wind a signal round" centroid
  picture, a different use of the word; avoid it or name the difference.)
- **FIR filters** (the viewer's signals course; the person's EE): p walked round the unit
  circle is the frequency response of the FIR filter with taps a_k, walked the other
  way round (H(e^{iw}) = p(e^{-iw})); a root on the unit circle is a frequency the filter silences. `filt.PoleZero` and
  `filt.FrequencyResponse` draw it.
- **Antenna arrays / directivity** (the person's other video): a uniform N-element array's
  pattern is 1 + z + ... + z^(N-1) with z on the unit circle; its nulls are roots of unity
  (minus 1); steering rotates the circle. `ac.Directivity(kind="array")` draws it. The pen
  hitting the pin = a null in the beam (check the mapping to angle before saying it).
- **Nyquist stability criterion**: count how many times the loop-gain curve goes round -1.
- **Ptolemy's planets**: retrograde loops of Mars seen from Earth are a two-arm spirograph.
- **The Spirograph toy** (hypotrochoids, epitrochoids): an epitrochoid with whole-number
  ratio is a polynomial on a circle; a hypotrochoid has a backwards arm.
- **Newton's method**: roots as sinks of a flow (z' = -p/p'); basins as a fractal (wish 6).
- **Gauss 1799, d'Alembert 1746, Argand 1806**: three routes; the toy is closest to Gauss's
  topological idea.

## Things to hear

1. **Arms as harmonics**: a WAV the script synthesizes (a `bed`): partial k at k x 110 Hz with
   loudness |a_k| R^k (normalised), R following the knob. Small R: the constant arm is silent
   (it is DC), so near-silence; mid R: the 2nd harmonic (an octave) dominates; big R: the 5th
   (two octaves and a major third). The plateaus are steady timbres; the root gaps are where
   no partial dominates. (Needs pre-rendering now; wish 8 makes it live.)
2. **A tick per loop**: `s.cue(marker, "tick")` each time the needle passes the positive real
   ray. 0 ticks, 2 ticks, 5 ticks per lap, countable by ear; a `chime` when the count jumps.
3. **The pin struck**: a `pop` (or a low `tone`) the instant the curve passes over the pin.
4. **The music box**: roots as pins on a drum: as the circle grows past each root a `tone`
   plays, pitch from the root's angle; the five roots of p are a short phrase, the twins
   played together as a dyad.
5. **The filter heard** (connection): noise through the FIR filter with taps 1, 0, 0, 3, 0, 1;
   the notch at each unit-circle root heard as a hole; for z^8 - 1 a comb.

## Transitions

1. The circle |z| = R `become`s the pen curve and back (z-plane to w-plane, no cut).
2. The spirograph trail lifts off the page into the tower: the camera tilts (orbit), each lap
   stacked at height R.
3. The row of hands (PhasorField) slides tip to tail into the chain.
4. The tug-of-war graph's cursor is the knob: the graph slides in beside the toy, sharing the
   readout.
5. The toy's ring gear dissolves into the circle |z| = R; the wheel's two arms gain three more.
6. The domain colouring fades up under the circle: the plane was there all along.
7. From a single plane's five roots, zoom out to the sky of a million roots.
8. The pen curve unrolls into its staircase (`become`), then rolls back.

## Endings

1. The ledger reassembled beside the toy: "0 when small", "n when big", "changes only at the
   pin", so "n roots"; the knob runs once more at full speed with the harmonic bed.
2. The tower orbiting, its n touch points lighting one by one with a chime each (one per root,
   two at once for twins).
3. Back to the real toy: big wheel, far hole, it winds backwards: the longer arm wins even on
   the shelf, and the theorem's toy is the one whose arms all turn the same way.
4. The quintic answered: the root hunter corners all five roots with no formula.
5. The sky of every +-1 polynomial, each contributing exactly its degree of lights.
6. For the EE-minded: the same picture is the Nyquist plot; the person's class was drawing
   spirographs.

## Craft notes for the later steps

- Scale: across R = 0.3 to 3 the arms span 1 to 243; tie the camera height (or a 1/(1 + R^n)
  shrink of the drawing) to the arm lengths, and say once why shrinking keeps the loops.
- Keep arm order fixed by power (not by size), or the chain reshuffles when the winner
  changes; `fourier.Epicycles` today sorts by size.
- Colour ties symbol to object: arm k, the term a_k z^k, its line in the tug-of-war, its bar
  and its partial in the sound all share hue k (the `spectrum` colormap at k/n).
- The pin should be steady and exact (tag `exact`) so life never moves it; the count depends
  on it.
- `cx.DomainColoring(lines=)` rays cross the big circle n x lines times: a countable check.
- The double jump of real coefficients is a gift for z^2 + 1 (twins) but a trap if the voice
  says "one at a time" for p; use q for single steps.
