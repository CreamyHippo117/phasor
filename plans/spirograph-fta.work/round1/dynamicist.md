# Round one: the Dynamicist (outsider)

Lens question: **what happens when it flows or repeats?** The radius knob is a clock. The
roots are particles. Root finding is a flow. The pen has a speed. Everything below keeps the
spirograph (arms spinning, the pen drawing round a centre pin) as the vehicle; each dynamic
idea is tied back to the pen and the pin.

Numbers checked with NumPy (scripts in my scratchpad; key results quoted inline).
Running examples:
- **A** = z^5 + 3z^2 + 1 (the brief's, real coefficients; zero radii 0.575 x2, 1.415 x2, 1.509).
- **B** = z^3 + 2iz + 1 (complex coefficient, single jumps; zero radii **0.484, 1.302, 1.586**;
  two critical points at ±0.577(1 − i), radius 0.816). Loop counts 0, 1, 1, 2, 3, 3 at
  R = 0.3, 0.6, 0.9, 1.4, 1.7, 3.

---

## 1. Opening questions (14)

1. Turn one knob slowly and watch a spirograph drawing breathe. Every so often a new loop
   appears round the pin. **When exactly is a loop born, and can one ever die?**
2. The drawing loops 0 times on a small circle and 5 times on a big one. **Loops are whole
   numbers. How does a whole number change while the knob turns smoothly?** (Predict: does it
   creep, jump, or skip?)
3. x^2 + c: slide c from −1 to +1. The two roots ±1 run toward each other, collide at 0, and
   then... the real line has nothing left. **Where did the roots go?** (They leave at right
   angles, to ±i. Roots are particles; they cannot vanish.)
4. Ask Newton's method for a root of x^2 + 1 while staying on the real line: from x = 0.3 it
   hops −1.517, −0.429, 0.952, −0.049, 10.155, 5.028, 2.415, ... forever (it is exactly the
   doubling map on cot θ). **What is it looking for?** Step off the line and it converges to
   i in a handful of hops.
5. Drop a marble anywhere on the landscape of "how far the pen is from the pin". **Can it get
   stuck on a ledge above the floor?** (d'Alembert: no.)
6. **Can you steer the input so that the pen draws a perfect circle round the pin?** (Yes, and
   the input path you need is a map of where the roots are.)
7. The pen sometimes stops dead and makes a sharp point (a cusp), then a tiny curl appears.
   **Is that curl a new loop round the pin? Why not?**
8. In example A on a tiny circle the pen visibly goes round twice, yet the brief says it loops
   0 times. **What exactly are we counting?** (Loops round the pin, not loops of the curve.)
9. Five arms race as the knob turns: their lengths are 1, 3R^2, R^5. **Who is winning at each
   moment, and does the winner tell you the loop count?**
10. Speed the drawing up to 110 laps a second. **What does a polynomial sound like, and can you
    hear a root go by?**
11. **If a root is a hole the pen cannot cross without being noticed, can a polynomial hide a
    root from the pen?** (Only by having none, and the knob shows that's impossible.)
12. Push the coefficients around: **when two roots crash together, what happens to the loop
    count? Can a crash destroy a root?**
13. Take a constant arm c and spin it once round the pin. **The two roots of z^2 − c trade
    places. Where does each one end up after one turn? After two?**
14. **Why does a degree-5 machine always find exactly five, never four or six?** (Watch the
    count at the two ends of the knob's travel.)

## 2. Destinations (8)

1. *(Obvious)* Every polynomial of degree n has n roots in the complex numbers, and a
   spirograph whose loop count climbs from 0 to n as the knob turns shows where they are.
2. **A whole number that changes continuously must jump, and it can only jump at a
   catastrophe.** For the pen, the only catastrophe is passing through the pin. "Watch for
   when a conserved integer changes" is a general tool (the viewer will meet it again as
   index theory, Nyquist's stability criterion in EE, topological charge).
3. **Roots are particles that cannot be created or destroyed, only moved, collided and
   scattered.** x^2 + 1 "has no roots" only in the sense that its roots left the real line;
   you can watch them leave.
4. **There is no false bottom.** On the landscape |p|, every valley floor is at height zero
   (d'Alembert's lemma: from any point above zero there is a step downhill). So rolling
   downhill always finds a root, and Newton's method and gradient descent ride the same rails
   (continuous Newton makes p shrink straight toward the pin: p(z(t)) = p(z0) e^(−t), checked
   to 1e−15).
5. **Loops of the curve and loops round the pin are different things.** Curls are born at
   critical points (where the pen stops), loops round the pin are born at zeros (where the pen
   hits the pin). The pen's heading turns 1 + (critical points inside) times; the pen's
   position loops round the pin (zeros inside) times. Two counters, two kinds of event.
6. **The winner of the arm race is the loop count, when it wins by enough** (if one arm is
   longer than all the others put together, the pen loops exactly as many times as that arm).
   On a log scale the race is between straight lines of slope k, and the root radii are where
   the leader changes (A: predicted 0.577 and 1.442; actual 0.575 and 1.415–1.509).
7. **Draining the lake:** lower a water level through the |p| landscape and the single lake
   splits at each saddle; n − 1 saddles make n puddles, and every puddle drains to a root.
   Another way to count to n, with no winding at all.
8. **Feel:** a root is not a solution you compute, it is a place the machine cannot pass
   without the whole drawing changing its mind.

## 3. Central pictures (14)

### P1. The breathing spirograph (the knob as time)
- **Frame:** the full frame is the pen's plane on midnight black. The pin is a bright point
  at centre. The chain of arms (one arrow per term, tip to tail) spins; the pen leaves a
  glowing trail coloured by lap position. A small dial in a corner shows R; a big integer
  counter beside the pin shows the loop count.
- **Moves:** R increases slowly and continuously. The trail is redrawn each lap (or the whole
  closed curve shown live, with the arms visible on one lap). The drawing grows, shears,
  sprouts curls; at a root radius the curve sweeps across the pin and the counter ticks.
  For B: 0 → 1 at R = 0.484, → 2 at 1.302, → 3 at 1.586.
- **Proves:** the count is a whole number that changes only at the moments the curve touches
  the pin. Between ticks you can deform the drawing wildly and the count holds.

### P2. The near miss meter
- **Frame:** P1 on most of the stage; a strip along the bottom plots "closest the pen came to
  the pin this lap", m(R) = min |p(Re^{it})|, against R.
- **Moves:** the graph is written as the knob turns. It starts at |a_0| = 1, wanders, and
  kisses zero exactly three times for B (at 0.484, 1.302, 1.586: checked minima 9e−4, 8e−5,
  2e−3 at three-decimal radii; between them it is 0.78 at R = 0.8 and 0.58 at R = 1.45). Each
  kiss lines up with a counter tick above.
- **Proves:** a tick happens if and only if the pen hits the pin, i.e. there is a z on the
  circle with p(z) = 0. Every tick is a root, at a radius you can read off.

### P3. The spirograph tower (space-time)
- **Frame:** 3D, filling the frame: stack every lap's drawing as a horizontal slice at height
  R, making a glowing tube surface. The pin becomes a vertical line (a skewer) up the centre.
- **Moves:** camera orbits slowly; a bright slice sweeps up the tower as the knob. Where the
  surface is pierced by the skewer, a flare.
- **Proves:** the loop count of a slice can only change at a height where the surface crosses
  the skewer. The whole knob story in one still object: a tube that starts not wrapping the
  skewer and ends wrapping it n times must be pierced (at least, and here exactly) n times.

### P4. The arm race (log-log)
- **Frame:** left half the spirograph; right half a race chart: log(arm length) against log R.
  Each arm is a straight line, slope k (its speed is its slope!), height log|a_k|.
- **Moves:** a vertical cursor sweeps with the knob. The leading line glows. For A: the
  constant leads until 0.577, then the 3z^2 arm until 1.442, then z^5. In the spirograph, the
  leading arm is drawn thicker.
- **Proves:** the leader's slope is the loop count wherever the leader wins by more than all
  the rest combined ("dog on a leash": a walker circling a tree k times, the dog's leash
  shorter than the walker's distance to the tree; the dog circles k times too). Checked for
  A: the constant arm wins outright up to R = 0.561, z^2 wins outright on 0.600–1.349, z^5 from
  1.509. The gaps are exactly where the roots live.

### P5. Roots as particles (the coefficient slider)
- **Frame:** the input plane full frame, roots as glowing particles with short comet tails;
  a single coefficient slider (or a draggable c) at the edge.
- **Moves:** x^2 + c with c from −1 to +1: two particles slide along the real axis, collide
  at 0 and scatter up/down to ±i. Then a cubic: drag one coefficient and three particles
  dance; force a collision and watch them bounce off at right angles.
- **Proves:** roots move continuously with the coefficients, collide in pairs, and never
  vanish; "no real roots" is a picture of roots having left the line.

### P6. The swap (one turn of a coefficient)
- **Frame:** split: left, the constant arm c going once round a small circle about the pin;
  right, the input plane with the two roots of z^2 − c.
- **Moves:** c = e^{iφ}, φ from 0 to 2π. The roots ±e^{iφ/2} each turn half a lap and end on
  each other's spots. A second turn brings them home. For z^3 − c the three roots rotate one
  place per turn.
- **Proves:** roots are distinguishable particles that the coefficients can braid; there is
  no formula that picks "the first root" continuously. (A side street; strong as a
  playful aside, not a load-bearing step.)

### P7. Newton as a flow, seen through the pen
- **Frame:** two panels sharing the stage: the input plane and the pen's plane.
- **Moves:** pick any input point; in the pen's plane the pen slides *straight* toward the pin
  along a ray, its distance halving at a steady rate (continuous Newton: p(z(t)) = p(z0)e^(−t)).
  In the input plane the matching path curves and lands on a root. Do it for a spray of
  starting points: in the pen's plane, all straight rays; in the input plane, curved streams
  draining into the roots.
- **Proves:** "pull the pen straight to the pin" always has a move available in the input,
  except at a critical point, so following it reaches a zero. And gradient descent on |p|^2
  (z' = −p·conj p') moves p along the same ray at a different speed (arg p held to 1e−3 in the
  check), so marbles and Newton ride the same rails.

### P8. The Newton fractal for z^3 − 1 (discrete Newton)
- **Frame:** full frame, each pixel coloured by which of the three cube roots of 1 its Newton
  hops reach (a third each by symmetry), brightness by number of hops.
- **Moves:** start with a handful of dots hopping (each hop a visible jump), then thousands, then
  every pixel; zoom into a boundary where three colours meet at every point.
- **Proves:** discrete Newton nearly always finds *a* root (a dynamicist's existence evidence)
  but which one is wild; continuous flow (P7) is tame, discrete hops are chaotic. The real
  line case (question 4) is the 1D cross-section: on the real axis of x^2 + 1, Newton is the
  doubling map.

### P9. The marble landscape (d'Alembert, no false bottom)
- **Frame:** 3D surface of height |p(z)| over the input plane, glowing contour lines; it
  rises like a bowl (|z|^n) at the edge, funnels down to the roots, saddles at the critical
  points.
- **Moves:** drop dozens of marbles; they roll downhill (gradient flow) and pool in the
  funnels at height 0. Zoom into a point on a slope and show a tiny spirograph there.
- **Proves:** the bowl rises at infinity, so there is a lowest point; at any point with
  |p| > 0, a tiny circle around it makes the pen draw a tiny loop around p(z0) (the local
  spirograph), which must pass closer to the pin; so the lowest point is at height 0.

### P10. The local spirograph (zoom into any point)
- **Frame:** P1's machine shrunk to a tiny circle around a chosen input z0 instead of around 0.
- **Moves:** the pen draws a tiny circle (or a k-fold one at a saddle) around the value p(z0).
  An arrow from p(z0) to the pin; part of the tiny circle is always on the pin's side.
- **Proves:** d'Alembert's lemma by picture: near z0, p(z0 + h) ≈ p(z0) + c h^k, so a tiny
  input circle makes a tiny k-fold output circle around p(z0); some point of it is closer to
  the pin. No ledge, no false bottom. (The same machine as P1, at a small scale: the zoom is
  the return.)

### P11. The inverse spirograph (steer for a perfect circle)
- **Frame:** pen's plane shows a perfect circle of radius c round the pin; input plane shows
  the path that makes it, the level curve |p(z)| = c.
- **Moves:** lower c slowly. For large c the input path is one fat loop and the pen goes round
  the circle n times. At each saddle height the input loop pinches into a figure eight and
  splits. For B the saddle heights are 1.93 and 0.803: one loop, then two, then three. For A:
  3.033, 1.76 (two at once), 1.0: 1 → 2 → 4 → 5 (grid counts 1, 2, 4, 5 at c = 5, 2.5, 1.2,
  0.9). As c → 0, the loops shrink onto the roots.
- **Proves:** the n laps of the pen get shared out among the pieces, one per root at the end;
  n − 1 saddles split one loop into n.

### P12. Draining the lake
- **Frame:** the |p| landscape seen from above, filled with luminous water to level c; the
  shore is P11's input path.
- **Moves:** the water level drops; the lake splits into puddles at each saddle; each puddle
  shrinks to a point at height 0. Puddle counter beside it.
- **Proves:** every puddle has a floor at 0 (no false bottom) and puddles only split, never
  vanish above 0; so the count of puddles at the end is a count of roots, n.

### P13. Cusp to curl (the pen stops)
- **Frame:** a close-up of a piece of P1's drawing, with a speedometer for the pen (pen speed
  = R|p'(Re^{it})|) and an arrow showing the pen's heading.
- **Moves:** for B, as R passes 0.816 the pen's speed minimum drops to zero (0.371, 0.064,
  0.00001, 0.055, 0.387 at R = 0.7, 0.8, 0.8165, 0.83, 0.9): a cusp forms and opens into a small
  curl. The heading counter goes 1 → 3; the pin counter stays at 1.
- **Proves:** curls of the curve are born where the pen stops (critical points of p), not
  where it hits the pin. Turning number = 1 + critical points inside (A: 2 below R = 1.063,
  5 above; B: 1 then 3), loop count round the pin = zeros inside. Inoculates against
  counting the wrong loops.

### P14. The zoom-out equivalence (fixed circle, roots drifting in)
- **Frame:** a fixed unit circle in the input plane; roots as particles.
- **Moves:** turning up R is the same as zooming out: roots of p(Rw) are z_k/R, so they all
  drift straight toward the centre at the same logarithmic rate. Each one crosses the fixed
  circle at its moment. As R → ∞ all n are inside.
- **Proves:** the knob is a zoom; the count is "how many particles are inside the frame";
  growing the circle forever eventually catches all of them, and the top-end count of n says
  there are n to catch.

## 4. Ways of seeing each insight

**Insight: the count can only change when the pen passes the pin.**
- A dog on a leash circling a tree; to change its laps it must walk through the tree.
- A rubber band round a nail: you can stretch it anyhow, but to unwrap it you must lift it
  over the nail (cut through the pin).
- A tube round a skewer (P3).
- A tally of crossings of a ray from the pin: + for counterclockwise, − for clockwise; extra
  crossings come in +/− pairs that cancel; the net only changes when the curve sweeps over
  the ray's root, the pin.
- Sound: ticks per lap (see below).

**Insight: the count is 0 at the bottom and n at the top.**
- The arm race: the longest arm wins and the dog follows.
- The zoom: a tiny circle sees no particles, a huge one sees all.
- Timbre: from silence (all DC) to the nth harmonic.

**Insight: there is no false bottom (d'Alembert).**
- The local spirograph (P10).
- A marble on a landscape with no ledges (P9).
- Draining the lake: every puddle bottoms out at zero (P12).
- Newton's ray: the pen can always be pulled straight in (P7).

**Insight: roots are conserved particles.**
- Collisions and scatterings (P5).
- The swap (P6).
- Homotopy continuation: start from z^n − 1, whose roots are the n spokes of a wheel (the
  roots of unity, a picture the viewer can build from e^{iθ}), and slide the coefficients to
  p: n particles walk from the spokes to p's roots, none created, none lost. (This is how
  computers actually find all roots.)

## 5. The math

- **Spirograph = p on a circle:** p(Re^{it}) = Σ a_k R^k e^{ikt}; arm k has length |a_k|R^k and
  turns k times per lap; its tip speed is k|a_k|R^k (A at R = 3: lengths 1, 27, 243; tip
  speeds 0, 54, 1215).
- **Dog on a leash (Rouché in miniature):** if |a_k|R^k > Σ_{j≠k} |a_j|R^j, the loop count is k.
  Proof by picture: the pen is the strong arm plus a leash shorter than the strong arm, so it
  can never reach the pin and must follow the strong arm round.
- **Knob as time:** loop count N(R) is a whole number; it can change only at R where
  min_t |p(Re^{it})| = 0. N(small) = 0 when a_0 ≠ 0, N(large) = n. So n jumps' worth of roots,
  counted with multiplicity.
- **Real coefficients jump in twos** (conjugate pairs share a radius): A goes 0, 2, 4, 5
  (checked at R = 0.3, 0.58, 1.43, 1.52). B (complex coefficient) goes 0, 1, 2, 3.
- **Tropical prediction of root radii:** on log scales arm k is a line of slope k; the leader
  changes where |a_j|R^j = |a_k|R^k, i.e. R = (|a_j|/|a_k|)^{1/(k−j)}. A: (1/3)^{1/2} = 0.577
  (roots 0.575), 3^{1/3} = 1.442 (roots 1.415, 1.415, 1.509). The jump size equals the change of
  slope (2, then 3).
- **Continuous Newton:** z' = −p(z)/p'(z) gives d/dt p(z(t)) = −p, so p(z(t)) = p(z0)e^{−t}:
  the pen moves on a straight ray into the pin. Callback for the ODE viewer: **y' = −y, y =
  y0 e^{−t}**, the first ODE they ever solved, now steering a root finder.
- **Gradient descent on |p|^2:** z' = −p·conj(p'), so p' z' = −|p'|^2 p: the same ray, a
  different speed.
- **Discrete Newton:** z ← z − p(z)/p'(z); on the real line for x^2 + 1 it is x ← (x − 1/x)/2,
  which on x = cot θ is θ ← 2θ (the doubling map, checked 12 steps).
- **d'Alembert's lemma:** if p(z0) ≠ 0, then p(z0 + h) = p(z0) + c h^k + (smaller), c ≠ 0; choose
  h so c h^k points from p(z0) toward 0. There are exactly k downhill directions (k = 1 almost
  everywhere; 2 at an ordinary saddle such as z = 0 for A, where p(iy) = 1 − 3y^2 + ...).
- **Minimum exists:** |p(z)| ≥ |z|^n/2 for large |z| (the top arm wins), so |p| is a bowl and
  has a lowest point; by d'Alembert it is a zero.
- **Turning number:** the pen's heading turns 1 + (zeros of p' inside) times per lap (A: 2
  then 5; B: 1 then 3). Gauss–Lucas: the critical points sit inside the hull of the roots.
- **Saddle count:** p' has degree n − 1, so n − 1 saddles; draining the lake, each saddle
  splits one puddle in two: 1 + (n − 1) = n puddles (A: 1 → 2 → 4 → 5).
- **Monodromy:** roots of z^2 − e^{iφ} are ±e^{iφ/2}; after φ = 2π each has become the other.
- **Results the viewer knows, to write beside:** y' = −y (ODEs); x^2 + 1 has no real roots
  (they're at ±i); quadratic formula (the discriminant b^2 − 4ac = 0 is a collision of two
  root particles); e^{iθ} going round once and e^{ikθ} going round k times; harmonics k·f0
  in Fourier.

## 6. Cases to test it on

1. **z^2 + 1:** both roots at radius 1, so the count jumps 0 → 2 at R = 1 (the double-jump beat).
2. **B = z^3 + 2iz + 1:** single jumps at 0.484, 1.302, 1.586; cusp at 0.816.
3. **A = z^5 + 3z^2 + 1:** double, double, single; tropical prediction 0.577 and 1.442.
4. **(z − 1)^2:** a double root; the curve passes through the pin twice in one lap at R = 1
   and the count jumps by 2: multiplicity is a pin hit "twice at once".
5. **z^n − 1:** all n roots on the unit circle; the count leaps 0 → n at R = 1 (the whole
   flower passes through the pin at once). A fun "catastrophe" case.
6. **x^2 + c, c from −1 to 1:** collision and scattering.
7. **Newton on x^2 + 1 on the real line:** chaos; off the line: convergence to ±i.
8. **A polynomial with no constant term (z^3 + z):** a root at 0, so the count starts at 1;
   the pen is pinned at the pin when R = 0.
9. **Degree 1 (z − 2):** one arm, a circle, crosses the pin at R = 2. The simplest beat.
10. **A deliberately "nasty" degree 10 with random coefficients:** the knob still climbs 0 → 10;
    roots cluster near the unit circle (Kac's observation), so ticks come in a burst near
    R ≈ 1. A stress test the viewer could not predict.

## 7. Connections

- **EE / control:** Nyquist's stability criterion is literally this: walk round a contour,
  count loops of the image round a point (−1), get the number of unstable poles. The person's
  EE background; for the viewer, a "where you'll see this again".
- **Homotopy continuation:** how numerical software finds all roots (start at z^n − 1 and
  slide).
- **Planetary retrograde motion:** Mars seen from Earth is a two-arm spirograph; its loops
  are visible in the night sky (physicist's turf, but a dynamics-in-the-sky moment).
- **Bifurcation theory:** the cusp-to-curl transition (P13) is a fold of the curve; loop births
  at the pin are the "catastrophes" the knob runs through.
- **Morse theory (unnamed):** draining the lake, saddles splitting puddles; counts of minima
  and saddles.
- **Newton fractals and Julia sets:** the boundary of the z^3 − 1 basins.
- **Topological charge / vortices:** in a fluid or superconductor, vortices are conserved
  integers that can only be created or destroyed in pairs; roots of p are the vortices of the
  phase of p (domain colouring shows each as a full colour wheel).
- **Fourier:** the spirograph is a finite Fourier series; arm k is the kth harmonic.

## 8. Things that can be heard

1. **The polynomial as a chord:** run one lap in 1/110 s; arm k becomes harmonic k·110 Hz with
   loudness |a_k|R^k. For A, small R is near silence (mostly the DC arm) with a quiet 220 Hz;
   large R is dominated by 550 Hz. The timbre climbs as the knob turns; the loop count is the
   harmonic you hear on top, whenever one wins by the leash margin.
2. **Ticks per lap:** a click each time the pen crosses the ray to the right of the pin,
   high click counterclockwise, low click clockwise. Net ticks per lap = loop count. Extra
   pairs (curls) come as tick-tock that cancel; a root passing sounds like a permanent extra
   tick joining the rhythm. The rhythm gets one beat faster at each root.
3. **The near-miss tone:** a drone whose pitch tracks the pen's distance to the pin; it dives
   toward silence at each root radius (P2 heard).
4. **Newton's digits:** each Newton hop near a root roughly doubles the correct digits; play a
   note per correct digit, so convergence sounds like an accelerating run (1, 2, 4, 8, 16
   notes...).
5. **Real-line Newton for x^2 + 1:** a chaotic rhythm (doubling map) that never settles, then
   one step into the complex plane and it locks onto a steady pitch.
6. **The collision chirp:** two root particles as two tones; as they approach, their beat
   frequency slows to zero at the collision, then they leave as a stereo pair (up/down
   becomes left/right).

## 9. Transitions

1. **P1 → P2:** the knob keeps turning; the bottom strip unrolls under it (no cut, the graph
   is the meter of the same motion).
2. **P1 → P3:** stop drawing each lap on top of the last; let each lift off as a slice, and
   the drawing becomes a tower; tilt the camera.
3. **P1 → P14:** pull the camera back to the input plane: the circle that drives the pen
   stays fixed in size while the roots drift in (the zoom).
4. **P1 → P10:** zoom the whole machine into one point of the input plane; the spirograph
   becomes tiny and local (the same machine, small).
5. **P9 → P12:** the marbles stop; luminous water fills the landscape; lower it.
6. **P12 → P11:** the shoreline becomes a path; drive the spirograph along it and the pen
   draws a perfect circle.
7. **P7 → P8:** turn the smooth Newton flow into hops; the streams shatter into a fractal.
8. **P5 → P1:** freeze the moving particles, draw a circle around the origin, and grow it:
   back to the knob.

## 10. Endings

1. **The full climb:** a degree-10 random spirograph, knob from 0 to large, ten ticks in a
   burst near R ≈ 1, counter landing on 10. Then the claim, said once: n roots, always.
2. **The tower:** orbit P3 to a top view where it collapses into the final drawing, n loops
   round the pin, with the n skewer piercings glowing down its height like rungs.
3. **Draining the lake:** the last puddles shrink to n points of light; they become the roots
   the knob found; the two proofs agree.
4. **Run it backwards:** turn the knob down from huge to zero; loops are untied one by one at
   each root; the drawing shrinks to a single point at a_0 = 1, the pen sitting still, the pin
   alone. "Every loop it untied was a root."
5. **The y' = −y callback:** a final Newton stream: pick any point, pull the pen straight to
   the pin, the first ODE they ever solved delivers them to a root.
6. **Where the look breaks:** a real spirograph has fixed gears; the machine we used needs
   arms that grow like R^k as the knob turns; show the toy failing to follow, then the ideal
   one going on.

---

### Notes for the merge (outsider's flags)
- Strongest by my lens: P1 + P2 (knob as time with the near-miss meter), P4 (arm race on a
  log scale, which also predicts the radii), P10 (the local spirograph proving d'Alembert
  with the same machine), P11/P12 (inverse spirograph and draining the lake: a second count
  to n), P13 (cusp vs pin-loop, to block the commonest misreading).
- Introduction costs: "critical point" needs a phrase ("where the pen stops"); Newton's method
  needs one picture (tangent line); the y' = −y callback is free for this viewer.
- Fact to flag: in example A on a small circle the curve visibly goes round twice (turning
  number 2) while looping round the pin 0 times. If the video says "count the loops" without
  saying "round the pin", a viewer will count wrong on the very first case.
