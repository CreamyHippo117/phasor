# Merge, part B: duality hunter, probabilist, dynamicist, physicist, musician

Lens tags: **[DH]** duality hunter, **[PR]** probabilist, **[DY]** dynamicist, **[PH]**
physicist/machinist, **[MU]** musician. An idea several lenses had is written once, in the
best wording, with every tag. Nothing distinct was dropped; repeats are compressed. ✓ = the
lens says it checked the number with NumPy. Doubts and "to verify" flags are kept as written.

Running examples (shared names used below):
- **A** = z^5 + 3z^2 + 1 (the brief's; real coefficients). Roots −1.5094; 0.7727 ± 1.1858i
  (|·| 1.4154, at 56.9°/303.1°); −0.0180 ± 0.5748i (|·| 0.5751, at 91.8°/268.2°) ✓ [PH]. Three
  arms only: fixed offset 1, 3R^2 at 2 turns/lap, R^5 at 5 turns/lap [PH].
- **B** = z^3 + 2iz + 1 (complex, single jumps): zero radii 0.484, 1.302, 1.586; critical
  points ±0.577(1 − i), radius 0.816; loop counts 0, 1, 1, 2, 3, 3 at R = 0.3, 0.6, 0.9, 1.4,
  1.7, 3 ✓ [DY] (radii re-checked in merge: 0.4844, 1.3020, 1.5856).
- Other single-jump examples, one per lens (alternatives, not conflicts):
  - cubic with roots 0.5e^{0.7i}, 1.0e^{2.5i}, 1.6e^{−1.2i}: p = z^3 + (−0.161 + 0.571i)z^2 +
    (0.631 + 1.129i)z + (0.333 − 0.727i), W = 0, 1, 2, 3 at R = 0.3, 0.7, 1.3, 2.0 ✓ [DH];
  - cubic with roots 0.5, 0.2 + i, −1.5 + 0.5i (moduli 0.5, 1.02, 1.58): coefficients 1,
    0.8 − 1.5i, −1.45 − 0.65i, 0.4 + 0.7i; W = 0, 1, 2, 3 at R = 0.3, 0.7, 1.2, 2 ✓ [PH]
    (coefficients re-derived in merge from the roots: they match);
  - **"the bugle"**, degree 5, zeros at radii 0.5, 0.8, 1.15, 1.6, 2.2 (angles 0.3, 2.1, 4.0,
    1.2, 5.3 rad), count 0..5 at R = 0.3, 0.65, 1.0, 1.4, 1.9, 3 ✓ [MU];
  - degree 8, coefficients 1, −0.6+0.8i, 0.3−1.1i, 0.9i, −1.2, 0.5+0.5i, 1.1−0.2i, −0.7i, 1:
    single jumps at 0.707, 0.800, 0.864, 0.912, 0.926, 1.164, 1.205, 1.729 [PR].

The one sameness most lenses hang off [DH][MU][PH][DY]: p(Re^{it}) = Σ a_k R^k e^{ikt} is a
**finite Fourier series with only non-negative frequencies** (an epicycle drawing in which
every arm spins forwards); at R = 1.2 the Fourier coefficients of A's curve are 1, 0, 4.32, 0,
0, 2.488 = a_k R^k exactly ✓ [DH]. Put the lap on a clock (one lap per 1/110 s) and arm k is
the k-th harmonic: the spirograph is additive synthesis [MU][DH][DY][PH].

---

## 1. Opening questions

**The knob and the count**
- Turn one knob slowly and watch the drawing breathe; every so often a new loop round the pin
  appears. When exactly is a loop born, and can one ever die? [DY]
- Loops are whole numbers; the knob turns smoothly. How does a whole number change smoothly?
  Predict: creep, jump or skip? [DY]
- Why is the answer always a whole number between 0 and the number of gears? [DH]
- "What happens between 'the slow arm wins' and 'the fast arm wins'?" The count must get from 0
  to n and can only change through the pin: what sits at those moments? [DH]
- Every degree-5 machine starts untangled and ends wrapped five times: how does the rope get
  from 0 wraps to 5? (Only by slipping over the top of the pole.) [PH]
- Why does a degree-5 machine always find exactly five, never four or six? [DY]
- Turn one knob and a sound goes from silence to a pure high note; on the way it must click.
  Why must it click, and how many times? [MU]
- Why does every 5th-degree polynomial "end" on the same note, harmonic 5, however ugly its
  coefficients? [MU]
- "Here is a machine with a crank, a knob and a pen. Turn the knob up. Will the pen ever hit
  the pin?" Viewer bets first. [PH]

**Who wins (tug of war)**
- A tug of war between arms of different lengths and speeds: which one decides how often the
  pen loops the centre? (The longest, if longer than all the others together.) [DH][PH][DY]
- "The constant arm never moves, the z^5 arm spins five times as fast. Which is in charge?"
  (Depends on the knob; where does it change?) [PH]
- Five arms race as the knob turns, lengths 1, 3R^2, R^5: who is winning at each moment, and
  does the winner tell you the loop count? [DY]
- If every arm is the same size on average, which arm wins, slow or fast? Where is the tug of
  war a draw? [PR]
- If you turn a radio's treble knob all the way up, which note do you hear? (R is a treble
  tilt; the loudest harmonic decides the count.) [DH]
- A drummer keeps 2 against 5: which beat does a dancer in the middle of the room follow?
  (Polyrhythm costume of the loop count.) [MU]

**Counting the right loops**
- Can a spirograph go round its pin backwards? Every gear turns forwards; can the pen still
  net-circle clockwise? (No: net winding round any point is ≥ 0, ✓ A at R = 1.2 gives only 0,
  1, 2, 3 on a grid. Backward curls happen all the time; net backward loops never.) [DH] —
  flagged by [DH] as the cleanest hook, answered only at the end.
- In A on a tiny circle the pen visibly goes round twice, yet it loops the pin 0 times: what
  exactly are we counting? [DY]
- The pen stops dead, makes a cusp, then a tiny curl appears: is that a new loop round the
  pin? Why not? [DY]
- "Stand on the pin and keep your eyes on the pen. How many times do you spin round?" (The
  tethered-toy-plane pilot; winding number before its name.) [PH]
- "Tie a rope from pin to pen like a tetherball: how tangled after one crank turn?" [PH]
- A fairground teacup on a turntable on a turntable: how many times does the rider face the
  park's centre? [PH]
- If a tone keeps rising and comes back every bar (Shepard tone), how many octaves did it
  actually climb? [MU]

**x^2 + 1 and "no roots"**
- Why does every polynomial have a root when x^2 + 1 doesn't? Asked with the toy on screen: on
  |z| = 1 its pen goes straight through the pin twice (z = ±i); at R = 1 the curve is a circle
  of radius 1 centred at 1, drawn twice per lap. [DH][PH][MU]
- x^2 + c, slide c from −1 to +1: the roots ±1 collide at 0 and leave at right angles to ±i.
  Where did the roots go? (Particles; they can't vanish.) [DY]
- A random real quadratic: how often does it have real roots? (≈ 65% Gaussian; 62.7% uniform
  on [−1, 1].) x^2 + 1 is the minority but not rare. Where do the other 35% hide? [PR]
- Newton's method for x^2 + 1 on the real line from x = 0.3 hops −1.517, −0.429, 0.952,
  −0.049, 10.155, 5.028, 2.415, … forever (the doubling map on cot θ). What is it looking for?
  Step off the line and it converges to i in a few hops. [DY]

**Fourier, sound, machines, sky**
- "You've seen circles draw a cat (Fourier epicycles). Here are circles drawing nothing in
  particular. Count how many times they loop the centre." Predict from the arms alone. [DH]
- Can you hear how many solutions an equation has? [MU]
- What does a spirograph sound like played into a speaker? Old oscilloscopes draw pictures
  from music: what music draws a spirograph? [MU]
- Speed the drawing to 110 laps a second: what does a polynomial sound like, and can you hear
  a root go by? [DY][MU]
- Two sounds with the same harmonics at the same loudness: can they have different numbers of
  roots? (Yes: phase.) [MU]
- A guitar fuzz that keeps only direction: what survives? (Exactly the root count, as
  brightness.) [MU]
- A sound card cannot play a constant: which arm does that delete, and what goes wrong? [MU]
- Listen as the knob turns: the tone brightens. Is the loop count how bright it sounds? (On
  average over random machines yes, exactly; sample by sample, no.) [PR]
- "A child's spirograph has only gears and a pen. Can it solve an equation?" Cold open: a real
  ring-and-wheel drawing, then the same drawing labelled with a polynomial. [PH]
- "Why can't the toy in the shop do this? What's wrong with its gears?" (Machine first, toy
  after, as the breakdown.) [PH]
- How do you find where a polynomial is zero with a pencil and gears? Could a machine find
  roots by feel: turn until the pen kisses the pin, read the dials? [DH][PH] (Bell Labs
  Isograph, 1937, unverified.)
- "An engineer and a child are playing with the same toy": the spirograph and a Nyquist plot;
  what does the engineer count and why? [DH]
- Planets loop-the-loop seen from Earth: does Mars ever go round us backwards? (Retrograde ≈
  10% of the time ✓, but long-run it circles us as often as it circles the Sun.) [DH] Venus
  draws a five-petalled rose every eight years: why five, and why never far from the Sun? [PH]
  Ptolemy put circles on circles: was he secretly computing polynomials? [PH]

**Linear algebra / ODE callbacks**
- "Every square matrix has an eigenvalue. Who promised you that?" det(A − λI) = 0 was assumed
  solvable; a spirograph is the guarantee. [DH]
- "Your ODE course said: guess e^{rt}, get a polynomial, find its roots. What if there weren't
  any?" Why always exactly n modes for an nth-order equation? [DH][MU]

**Roots as particles / dynamics**
- Drop a marble anywhere on the landscape "distance pen to pin": can it get stuck on a ledge
  above the floor? (d'Alembert: no.) [DY]
- Can you steer the input so the pen draws a perfect circle round the pin? (Yes; the path is a
  map of where the roots are.) [DY]
- If a root is a hole the pen can't cross unnoticed, can a polynomial hide one? [DY]
- When two roots crash together, what happens to the loop count? Can a crash destroy a root? [DY]
- Spin a constant arm c once round the pin: the two roots of z^2 − c trade places. Where after
  one turn? After two? [DY]

**Random machines**
- Shake a box of gears, build a random 20-arm spirograph, turn R from 0 to 2: when do the 20
  loops arrive? (In a burst: one sample 0 at R = 0.7, 5 at 0.9, 13 at 1.0, 19 at 1.1.) [PR]
- A random 20-arm machine at R = 1: how many loops? (Typically 10; exactly 10 only ≈ 22%;
  anywhere 3 to 16.) [PR]
- Mark every radius where a loop is born across a thousand random machines: what picture? (A
  ring hugging the unit circle, tighter with more arms.) [PR]
- Arms all of length 1, each ± : where can loops be born? (Only between R = 1/2 and 2. Why?) [PR]
- Real coefficients make the curve mirror-symmetric: do loops still arrive one at a time?
  (Mostly two at a time: degree-10 real machine averages 3.9 double jumps, 2.1 single.) [PR]
- Can all loops arrive at once? (Yes: (z − 2)^n; a random one never does.) [PR]
- The pen at R = 1 is a random walk of arrows: how far does it usually wander, how close does it
  come? (√(n+1), 4.6 for n = 20; brushes the pin at ≈ 1/20 of that.) [PR]
- Is the burst at R = 1 a coincidence of units or a law? (A law: where arms balance.) [PR]

---

## 2. Destinations

- **The obvious [all five]:** every degree-n polynomial has n roots in ℂ, because the machine
  loops the pin 0 times when small and n times when large, and the count changes only when the
  circle passes a root. [PR] adds: a random machine shows it n times at once, the theorem seen
  many times, not a special case. [PH] phrasing: "every polynomial machine must hit the pin."
- **A whole number that changes continuously must jump, and only at a catastrophe** (for the
  pen: passing through the pin). "Watch when a conserved integer changes" is a general tool:
  index theory, Nyquist, topological charge. [DY][PH] ("the rope can only unwrap through the
  pole": continuity felt, not stated)
- **"Longest arm wins" as a reusable lemma** (dog on a leash): if one arrow in a sum is longer
  than all the others combined, the sum turns as that arrow turns. Gives 0 and n at the two ends;
  also why Venus goes round Earth once a year and Mars once every 1.88 years; applies to a
  planet, a teacup or a polynomial. [DH][PH][PR][MU][DY] Zeros live where arms are neck and neck
  [PR][MU].
- **Root sizes by eye (Newton polygon / tropical, unnamed):** plot log arm length; R tilts the
  picture; the leader hands over 0 → 2 → 5 for A and the handover radii predict the root
  radii: 0.577 for two roots (true 0.575), 1.442 for three (true 1.415, 1.415, 1.509); the
  width/slope-jump (2, then 3) is how many roots sit there. [DH][DY][PH][MU][PR]
- **The count equals the roots inside, not merely changes at roots:** p = (z − r_1)…(z − r_n);
  each factor is a rope from pole r_k to z; multiplying adds angles, so the pen's turning is the
  sum of the ropes'; an inside pole turns once, an outside one 0. Argument principle with no
  integral, built from "multiplying adds angles". [PH]
- **Roots can be read off the machine:** knob = modulus, crank angle at the kiss = argument
  (A: 0.575 at 91.8°/268.2°, 1.415 at 56.9°/303.1°, 1.509 at 180°). Existence becomes finding.
  [PH]
- **Mirror machines kiss in pairs:** real coefficients put every arm at 0° or 180°, so the
  drawing is symmetric and the pen hits the pin at two mirror moments at once (jump 2), singly
  only on the real axis: the physical reason for A's 0, 2, 4, 5. [PH][PR][MU][DY]
- **Roots are particles:** never created or destroyed, only moved, collided, scattered; "x^2 + 1
  has no roots" means its roots left the real line, and you can watch them leave. [DY]
- **No false bottom:** on the landscape |p| every valley floor is at height 0 (d'Alembert), so
  rolling downhill finds a root; Newton and gradient descent ride the same rails (continuous
  Newton: p(z(t)) = p(z0)e^{−t}, ✓ to 1e−15). [DY]
- **Two counters, two kinds of event:** curls of the curve are born at critical points (pen
  stops); loops round the pin are born at zeros (pen hits pin). Heading turns 1 + (critical
  points inside) times; position loops (zeros inside) times. [DY] (cf. [PH] curls vs windings
  in the sky)
- **Draining the lake:** lower a water level through |p|; the lake splits at each saddle; n − 1
  saddles make n puddles; each drains to a root. A count to n with no winding at all. [DY]
- **Feel: a root is not a solution you compute; it is a place the machine cannot pass without
  the whole drawing changing its mind.** [DY]
- **The engineer's sameness:** Nyquist, Mikhailov, minimum-phase and notch filters are all "count
  loops round a pin"; the person's EE class and this toy are one theorem; the count is a working
  tool. [DH][MU]
- **Who moves: circle or roots.** In the toy the roots sit and the circle grows; in Nyquist the
  contour sits and the closed-loop poles move as gain turns. Either way the count changes only
  when something crosses. [DH]
- **The plane is wound with multiplicity:** paint each region with its winding; that number is
  how many points inside the circle p sends there (✓ w = 1 + 0.5i: winding 2, two solutions of
  p(z) = w inside |z| < 1.2). The disk laid over the plane in sheets, never folded backwards. [DH]
- **"Every matrix has an eigenvalue" is a spirograph:** companion-matrix eigenvalues are the
  roots (✓ moduli 0.575, 0.575, 1.415, 1.415, 1.509); sampling the spirograph at N evenly spaced
  times gives a circulant's eigenvalues (✓ N = 8). [DH]
- **Forward-only means no backward winding;** add one backward arm (z^{-1}, as a Fourier cat
  has) and negative windings appear (✓ z^2 + 0.5 + 2z^{-1} on |z| = 1 has regions of −1): the
  backward arm is a pole; loops count zeros minus poles. [DH]
- **Every nth-order linear ODE / linear instrument has exactly n modes** (with repeats), because
  its characteristic polynomial is a spirograph; with real coefficients a double jump is one
  real ringing tone, cos = (e^{iθ} + e^{−iθ})/2. [MU][DH]
- **The loop count is about direction, not loudness:** same harmonic loudnesses with phases
  changed gives 0, 1 or 2 loops ✓; the pin's question needs the arrows' angles, which is why
  complex numbers (two channels), not one waveform. [MU]
- **Radius knob = tilt EQ:** harmonic k gains 20k·log10 R dB (R = 2: +6.02 dB per harmonic).
  Brightness rises smoothly (A's centroid 0.14, 1.65, 2.09, 2.64, 3.48, 4.63, 4.96 at R = 0.3 …
  3) but the count is a staircase (0, 2, 2, 2, 4, 5, 5). Smooth timbre, integer topology. [MU]
  [DH]
- **Winding = octaves a Shepard tone climbs per lap:** pitch class is the angle, the endless
  staircase is the winding; "winding number" heard. [MU]
- **For the person (EE): Jensen's formula as a Bode plot.** Lap-average of 20·log10|pen − pin|
  vs knob in dB is exactly piecewise straight, slopes 0, 40, 80, 100 dB/decade for A (20 per
  zero inside), kinks at zero radii; "the Bode asymptote is exact once you average round the
  circle" ✓ to 1e−15. [MU]
- **Typical is not extreme:** the theorem guarantees n somewhere; probability says where they
  usually are; the viewer tells a guarantee from a tendency. [PR]
- **Expected loop count = average arm speed:** for random arms E[count] = Σ k R^{2k} / Σ R^{2k}
  (arm speeds weighted by size squared); at R = 1 it is n/2. [PR]
- **Loop count vs brightness:** that weighted mean is the spectral centroid; the true count is
  the plain average of the pen's angular speed; brightness is the same average weighted by
  loudness |p|^2; they agree on average, differ per sample. [PR] (cf. [MU]'s fuzz: the centroid
  of the *direction-only* signal is exactly the count.)
- **A phase transition:** with many arms E[count] is a step 0 → n at R = 1; slope n(n+2)/6 per
  unit log R, so the burst narrows like 1/n; the knob behaves like temperature in a magnet. [PR]
- **The arm-size recipe shapes the root cloud:** equal arms → ring at 1; √C(n,k) → zeros even
  on a globe, count n R^2/(1+R^2); 1/√k! → even on a disc of radius √n, count ≈ R^2; wildly
  unequal → zeros at handover radii. [PR]
- **Inside and outside are the same toy:** reversing the arm list sends each zero r to 1/r; for
  random arms the reversed list is as random, so on average half the zeros are inside |z| = 1.
  [PR]
- **±1 arms make a fractal:** all zeros of ±1 polynomials form a lace in 1/2 < |z| < 2, with
  holes and spikes near roots of unity; the walls are the leash argument; the lace is still
  studied. [PR]
- **Feeling: the sky already runs this machine.** Earth and Venus are a two-arm machine obeying
  the longest-arm rule. [PH]

---

## 3. Central pictures (fills / moves / proves)

**The main stage and its meters**
- **Breathing spirograph / polynomial machine on the bench** [DY][PH][DH] — fills: pen plane on
  black, pin bright at centre, chain of arms tip to tail, glowing trail; [PH] a brass gear train
  (drive + 2:1 + 5:1) at left and a bench knob "R"; [DY] R dial and a big loop counter by the
  pin; [DH] largest reach ≈ 40% frame height and a lap counter / moves: crank draws one lap,
  then R rises; arms telescope; the drawing breathes from a little curl to a flower; at a root
  radius the curve sweeps over the pin and the counter ticks (B: 0→1 at 0.484, →2 at 1.302, →3
  at 1.586) / proves: p on a circle is arms tip to tail, arm k turning k times; the count is a
  whole number that changes only when the curve touches the pin. Every later picture is a zoom
  or costume of this one [PH].
- **Near-miss meter** [DY] — fills: main stage, bottom strip m(R) = min_t |p(Re^{it})| vs R /
  moves: written as the knob turns, starts at |a_0| = 1, kisses zero three times for B (✓ minima
  9e−4, 8e−5, 2e−3 at three-decimal radii; 0.78 at R = 0.8, 0.58 at 1.45 between) / proves: a
  tick iff the pen hits the pin; each tick is a root at a readable radius. ([PR] the same meter
  dips hardest at R = 1 for random arms.)
- **Unrolled-phase staircase** [DH] — fills: spirograph top, strip below: t across, the pen's
  unwrapped angle up / moves: angle drawn live; the lap ends 2π × count higher; then R sweeps and
  end height snaps 0 → 2 (at 0.575) → 4 → 5 (✓ sampled every 0.1: 0 to 0.5, 2 from 0.6 to 1.4,
  4 at 1.5, 5 from 1.6) / proves: winding = net angle ÷ 2π, an integer, so it jumps, and a jump
  needs the angle undefined (pen on pin). EE callback: an unwrapped phase plot, the bottom of a
  Bode plot.
- **Spirograph tower (space-time)** [DY] — fills: 3D, each lap's drawing a slice at height R, a
  glowing tube; the pin a skewer up the centre / moves: slow orbit; a bright slice sweeps up;
  flare where the skewer pierces / proves: a slice's count changes only where the surface crosses
  the skewer; a tube starting unwrapped and ending wrapped n times must be pierced (here exactly)
  n times.
- **Polar root-finder (turn until it kisses)** [PH] — fills: machine with two big dials (R on
  knob, θ on crank) and a contact buzzer on the pin / moves: knob creeps, crank spins; buzzer at
  0.575 (91.8°, 268.2°), 1.415 (56.9°, 303.1°), 1.509 (180°); five pins drop on the plane /
  proves: a root is literally pen on pin; its polar coordinates are dial readings.

**Defining the count (winding) physically**
- **Tetherball rope on the pin** [PH] — fills: close-up, pin as a short pole, rope to pen,
  drawing faint behind / moves: each crank turn wraps the rope; wraps build 0 → 5 as the knob
  rises; at a root the rope flips over the top / proves: winding as rope wraps; changes only
  over the pole.
- **Stand on the pin and spin (pilot's view)** [PH] — fills: first person from the pin, a
  tethered toy plane as the pen / moves: pilot turns to keep facing it; counter per full turn /
  proves: winding as "how many times you turn to keep watching", before the name.
- **Tick and tock at a ray** [MU][DH][DY][PH] — fills: spirograph with one ray from the pin;
  under it a one-bar drum grid looping each lap / moves: high tick on counter-clockwise
  crossings, low tock clockwise; rotate the ray: pattern changes, net doesn't / proves: winding
  as a signed count independent of the ray; back-and-forths cancel (✓ net 2 at R = 1.2 for A
  [DH]).
- **Winding-number map (paint the plane)** [DH] — fills: A's curve at R = 1.2 over the frame,
  regions tinted by winding (0 dark, 1, 2, 3 brighter ✓) / moves: a probe point reads its count;
  R sweeps and regions flow, merge, split; a region's number changes only when an edge sweeps
  over the probe / proves: no region negative (forward gears); the count at the pin is the root
  count; drop the probe at w and solutions of p(z) = w inside light up, same number.
- **Add one backward arm (the Fourier cat's secret)** [DH] — fills: as above / moves: an arm
  spinning the other way (z^{-1}, length 2) appears; a region turns −1 ✓ in another hue /
  proves: forward-only is why counts are never negative; a backward arm is a pole; tells the
  viewer why 3b1b's cat is not a polynomial.
- **Shepard helix** [MU] — fills: a spiral staircase (angle = pitch class, height = octave) over
  the floor with the pin on its axis; spirograph on the floor / moves: a bead rides above the
  pen's direction; a Shepard tone plays its height; one lap climbs n floors and sounds back
  where it began / proves: the pin hears only direction yet the climb is counted; lifting the
  angle (the topologist's definition) = the musician's endless staircase.
- **The pin's ear (the fuzz)** [MU] — fills: spirograph full frame; a unit-length arrow from pin
  to pen (direction only), its tip on the unit circle / moves: the arrow spins; its x-coordinate
  played as sound (2D hard limiter) / proves: its average turning rate is the count, and its
  power-weighted centroid (backward harmonics negative) is exactly the count: 0, 2, 2, 2, 4, 5, 5
  for A at R = 0.3 … 3 to three decimals. Caveat: the loudest fuzz harmonic is not always the
  count (A at R = 1.45: count 4, harmonic 5 loudest).
- **The tritone at the pin** [MU] — fills: close-up of the pin, curve sliding over it, up/down
  indicator / moves: just before the crossing the direction swings ~half a turn one way, just
  after the other; they differ by a full turn (B at R = 1.149 vs 1.151: −0.757π vs +1.236π over
  1/40 lap, difference 1.99π); at the exact crossing the direction jumps by π = a tritone, the
  ambiguous Shepard interval / proves: the count is undefined exactly at the crossing, and the
  ear agrees.

**Who wins: the arm race**
- **Dog on a leash round a lamppost** [PH][DH][DY][PR][MU] — fills: night park from above,
  lamppost = pin, a man walking the longest arm's loop, a dog on a leash (the other arms) /
  moves: man circles 5 times, dog darts; leash shorter than man–post distance so dog circles 5
  too; then the leash grows (knob down) until the dog reaches the post / proves: the longest-arm
  rule. A: R^5 > 3R^2 + 1 for R > 1.509 (count 5); 1 > 3R^2 + R^5 for R < 0.561 (count 0).
  Surprise: at 1.509 the bound is exact, all three arms line up on the negative axis and the dog
  touches the post: the real root −1.509 [PH].
- **Spectrum bars / race of meters / bars that topple into arms** [DH][MU][PR] — fills: chain
  left two-thirds, n+1 bars right (bar k = |a_k|R^k, coloured as its arm; [MU] a synth display
  or mixing-desk meters) / moves: [MU] each bar tips over into an arm and starts turning k times
  per lap; as R grows, fast bars shoot up; on a log axis the tops lie on a line tilting like a
  seesaw about harmonic 0; a "dominant" flag lights when one meter beats the sum of the rest /
  proves: R only tilts the spectrum; the loudest bar is about to win; arm length = harmonic
  loudness.
- **The log race / log-rack / Newton's roof** [DY][PH][DH][MU][PR] — fills: log(arm length) vs
  log R, each arm a straight line of slope k ("its speed is its slope"); [PH] drawn as racks of
  slope 0, 2, 5 driven by a pinion on the knob; [DH] alternatively points (k, log|a_k|) = (0, 0),
  (2, 1.10), (5, 0) with the upper hull as a roof and a ruler of slope −log R resting on it /
  moves: a cursor sweeps with the knob; leading line glows (thicker arm in the spirograph); [DH]
  the ruler tips, rolls onto edge 0–2 at R ≈ 0.577, onto edge 2–5 at ≈ 1.442 / proves: which arm
  leads; corners guess root radii (0.577 for 2, 1.442 for 3); exact dominance windows ✓:
  constant < 0.561, z^2 on 0.599–1.348, z^5 > 1.509; every root radius sits in a gap, where the
  "must cross the pin" argument is needed; outside the gaps the leash alone gives the count.
  ([MU] slopes 0, 40, 100 dB/decade.)
- **Bar-chart roots (Newton polygon, wild arms)** [PR] — fills: half spirograph, half log bars;
  arm sizes 1, 10, 0.1, 100, 100, 0.001, 1 (arms 0..6, random angles) / moves: longest bar hands
  over 0 → 1 → 3 → 4 → 6, skipping 2 and 5; each jump = arms skipped + 1 / proves: zeros at
  readable handover radii (0.1, two at 0.32, ≈ 1, two near 10; simulated 0.09, 0.316, 0.317,
  1.09, 9.46, 10.47 for one set of angles).
- **The overmodulation pair / beat null (two arms)** [DH][MU] — fills: one long fixed arm and one
  short arm bR^n e^{int} ([MU] p = 1 + Bz^3); beside it an oscilloscope trace / loudness envelope
  of pen–pin distance / moves: R grows; the distance wobbles (beats, AM under 100%) but never
  hits zero, count 0; at R = (|a|/|b|)^{1/n} the envelope touches zero (100% modulation; two
  tones beating to silence only when equally loud); past it the pen circles n times
  (overmodulation) / proves: smallest case of the theorem, z^n − c, all roots at one radius;
  zero = complete cancellation; zeros sit near "equally loud".
- **Teacup ride** [PH] — fills: fairground at night from a drone; turntable on turntable on cup;
  a light on a rider's hat; the park's centre lamp is the pin / moves: small speeds the light
  wobbles near start (winding 0); the operator lengthens the arms (the knob) and the rider ends
  up circling the lamp 5 times / proves: arms add tip to tail; only windings round the lamp
  count, not the rider's dizzy spins. Fun first.

**Curls are not loops**
- **Cusp to curl (the pen stops)** [DY] — fills: close-up of a piece of the drawing, a
  speedometer (pen speed R|p'(Re^{it})|) and a heading arrow / moves: for B as R passes 0.816
  the speed minimum drops to zero (0.371, 0.064, 0.00001, 0.055, 0.387 at R = 0.7, 0.8, 0.8165,
  0.83, 0.9): a cusp opens into a curl; heading counter 1 → 3, pin counter stays 1 / proves:
  curls are born where the pen stops (critical points), not at the pin. Turning number = 1 +
  critical points inside (A: 2 below R = 1.063, 5 above; B: 1 then 3).
- **The sky as a two-arm machine (Ptolemy's sky)** [PH][DH] — fills: Earth at the pin, Sun and
  planet on arms, planet's path against stars; moves between heliocentric (two arms) and
  geocentric (pen trace) / moves: 8 years of Venus = a five-petalled rose; 79 years of Mars = a
  dense loop wreath / proves: winding vs curls. Venus (0.723 < 1) winds round Earth 8 times in 8
  years like the Sun, never > 46° from it; Mars (1.524) winds 42 times in 79 years; curls are
  not windings: Venus 5 (13 − 8), Mars 37 (79 − 42) [PH]; Mars retrograde ≈ 9.7% of the time ✓
  [DH]. Caveat: planet speeds are not whole multiples, so a cousin, not a polynomial: say so [DH].

**Why count = roots inside**
- **Product machine: five tetherball poles** [PH] — fills: the input plane; five roots as poles;
  z walks |z| = R; a rope from every pole to z / moves: inside-pole ropes each turn once,
  outside-pole ropes swing and return; beside it the pen's turning = sum of ropes' turnings /
  proves: the count equals the roots inside (argument principle via "multiplying adds angles").
- **Zoom-out equivalence (fixed circle, roots drifting in)** [DY] — fills: a fixed unit circle in
  the input plane; roots as particles / moves: turning up R = zooming out: roots of p(Rw) are
  z_k/R, drifting straight to the centre at the same log rate; each crosses at its moment /
  proves: the knob is a zoom; the count is "particles inside the frame"; the top count n says
  there are n to catch.

**Dynamics: roots as particles, landscapes, flows**
- **Roots as particles (coefficient slider)** [DY] — fills: input plane, roots as glowing
  particles with comet tails, a slider at the edge / moves: x^2 + c, c from −1 to +1: two
  particles collide at 0 and scatter to ±i; then a cubic, drag a coefficient, force a collision,
  they bounce off at right angles / proves: roots move continuously, collide in pairs, never
  vanish; "no real roots" = roots left the line.
- **The swap (one turn of a coefficient)** [DY] — fills: split, left the constant arm c going
  round the pin, right the two roots of z^2 − c / moves: c = e^{iφ}, φ 0 → 2π; roots ±e^{iφ/2}
  each turn half a lap and swap; a second turn brings them home; z^3 − c rotates three one place
  per turn / proves: coefficients braid roots; no continuous "first root" formula. (Playful
  aside, not load-bearing.)
- **Marble landscape (no false bottom)** [DY] — fills: 3D surface |p(z)|, glowing contours; a bowl
  (|z|^n) at the edge, funnels at roots, saddles at critical points / moves: dozens of marbles
  roll downhill and pool at height 0; zoom into a slope point and show a tiny spirograph there /
  proves: bowl rises at infinity so a lowest point exists; a tiny circle around any z0 with
  |p| > 0 makes a tiny loop around p(z0) that passes closer to the pin; lowest point is at 0.
- **Local spirograph (zoom into any point)** [DY] — fills: the main machine shrunk to a tiny
  circle around z0 / moves: pen draws a tiny circle (k-fold at a saddle) around p(z0); an arrow
  from p(z0) to the pin; part of the tiny circle is always on the pin's side / proves:
  d'Alembert by picture, p(z0 + h) ≈ p(z0) + ch^k; the same machine at small scale.
- **Inverse spirograph (steer for a perfect circle)** [DY] — fills: pen plane shows a perfect
  circle radius c round the pin; input plane shows the level curve |p| = c / moves: lower c; one
  fat loop for large c (pen goes round n times); at each saddle height it pinches into a figure
  eight and splits. B saddle heights 1.93, 0.803: 1 → 2 → 3 loops. A: 3.033, 1.76 (two at
  once), 1.0: 1 → 2 → 4 → 5 (grid counts at c = 5, 2.5, 1.2, 0.9). Loops shrink onto roots as
  c → 0 / proves: the n laps are shared out among pieces, one per root; n − 1 saddles split one
  loop into n.
- **Draining the lake** [DY] — fills: |p| landscape from above, luminous water to level c; shore =
  the inverse-spirograph path / moves: water drops; lake splits at saddles; puddles shrink to
  points at 0; puddle counter / proves: every puddle floors at 0; puddles only split; final count
  = n.
- **Newton as a flow, through the pen** [DY] — fills: input plane and pen plane side by side /
  moves: from any input point the pen slides straight to the pin along a ray (continuous Newton:
  p(z(t)) = p(z0)e^{−t}); the matching input path curves onto a root; a spray of starts: straight
  rays in the pen plane, curved streams draining into roots / proves: "pull the pen straight in"
  always has a move except at a critical point; gradient descent on |p|^2 (z' = −p·conj p') moves
  p along the same ray (arg p held to 1e−3 ✓).
- **Newton fractal z^3 − 1** [DY] — fills: every pixel coloured by which cube root its hops reach,
  brightness by hop count / moves: a few dots hopping, then thousands, then every pixel; zoom
  into a boundary where three colours meet everywhere / proves: discrete Newton nearly always
  finds a root, but which one is wild; continuous flow is tame. Real-axis cross-section of x^2 + 1
  = the doubling map.
- **Constant-Q harmonograph: the knob becomes time** [PH] — fills: a damped-pendulum drawing, one
  continuous spiral across the frame / moves: feed z = 3e^{(−γ+i)t}, R shrinks 3 → 0.3 over 60
  turns; z^k = 3^k e^{k(−γ+i)t}, arm k spins and decays at k times the rate (same Q at every
  speed); loops-round-pin per turn read 5, 5, …, 4, 2, …, 2, 0, 0 / proves: the whole knob
  sweep in one stroke; e^{rt} with complex r = −γ + i is the ODE spiral the viewer knows.

**Costumes: Fourier, EE, ODE, linear algebra**
- **Forward-only epicycle chain (the toy, Fourier-dressed)** [DH] — fills: pin at centre, n+1
  arms, glowing trail / moves: arms spin, k times per lap; lengths breathe with R / proves: p on
  a circle is a sum of spinning arrows at speeds 0..n; computable by tip-to-tail addition.
- **Oscilloscope spirograph** [MU] — fills: a round green-on-black XY scope face; pin a small
  cross; below, thin, the two channel waveforms (L = Re p, R = Im p) scrolling / moves: the beam
  draws at audio rate (a static glowing curve) while the sound plays; slow the lap and the beam
  becomes the crawling pen / proves: curve and chord are one object (oscilloscope music is real:
  Jerobeam Fenderson). With real coefficients the right channel is the Hilbert transform of the
  left ✓.
- **Polyrhythm that becomes a chord** [MU] — fills: three drummers (A's arms: harmonic 0 a drone,
  2 and 5 hitting 2 and 5 per bar) around a dancer at the pin / moves: one lap per 2 s, hear 2
  against 5; speed up; past ≈ 20 laps/s hits fuse into a chord (standard psychoacoustics, not
  derived) / proves: same arms are rhythm and harmony; the count is "which drummer the dancer
  follows".
- **The bugle** [MU] — fills: spirograph left two-thirds, a tall harmonic-series staff right (A2,
  A3, E4, A4, C♯5 for lap = 110 Hz; harmonic 5 is 13.7 cents flat) / moves: example "bugle",
  knob slowly up; the pin's note climbs 0 → 1 → … → 5, each step announced by a click; then A: a
  bugle with missing notes (0 → 2 → 4 → 5) / proves: n steps, one per zero; the last note is
  always harmonic n.
- **Jensen's Bode plot** [MU] — fills: the log race plot, plus the lap-average of 20·log10|pen −
  pin| / moves: it hugs the loudest-line envelope (within 0.38 dB in A); slope always an integer
  multiple of 20 dB/decade: 0, 40, 80, 100, kinks at every zero radius / proves: slope counts
  zeros inside (exact; for the person and a coda, not the main line).
- **Headphones bee** [MU] — fills: a head from above at the pin; the pen a buzzing bee / moves:
  binaural audio, the bee circles the head as often per lap as the curve loops / proves: winding
  as "how many times round your head". Doubt: plain stereo can't tell front from back (cone of
  confusion); needs HRTF or the ticks; the failure itself shows one channel can't count loops.
- **Nyquist twin (gain knob, fixed curve, pin at −1)** [DH] — fills: split, toy with pin at 0 /
  Nyquist plot of L(iω) = K/(iω + 1)^3 with a red pin at −1 / moves: K turns; at K = 8 the curve
  passes through −1 (L(i√3) = −1/8 ✓); past 8 it loops −1 twice and two closed-loop poles walk
  into the right half-plane (✓ K = 10: −3.154, 0.077 ± 1.866i; K = 27: 0.5 ± 2.598i); inset:
  poles crossing the imaginary axis at ±1.732i when the curve touches −1 / proves: the same rule
  with roles swapped (roots move, curve stays).
- **Mikhailov walk** [DH] — fills: the viewer's characteristic polynomial s^3 + 3s^2 + 3s + 1 + K
  of y''' + 3y'' + 3y' + (1+K)y = 0; pen draws p(iω), ω 0 → ∞ (a spirograph whose "circle" is the
  imaginary axis) / moves: K = 4: counter-clockwise through 3 quadrants ✓ (stable); past K = 8
  it swings back, net −1 quadrant ✓ (two growing solutions) / proves: the count says whether
  their ODE blows up, without solving it.
- **Circles in z, lines in s (the log map)** [DH] — fills: left z-plane circles |z| = R, right
  s-plane vertical lines Re s = σ, joined by z = e^s, R = e^σ / moves: the knob's circle and a
  vertical line move together / proves: a_k R^k e^{ikt} = a_k e^{k(σ + it)}: each arm is an e^{rt}
  from the ODE course; the knob is a growth rate.
- **Notch filter (pen through the pin = a frequency killed)** [DH] — fills: spirograph at R = 1 of
  1 + z + z^2 + z^3 (4-tap moving average); an audio spectrum beside / moves: pen passes the pin
  at t = π/2, π, 3π/2 (✓ zeros i, −1, −i); a swept tone falls silent at those instants / proves:
  R = 1 walks every frequency; a root on the unit circle is an erased frequency; you can hear the
  pen touch the pin.
- **z^5 − 1: every root at once** [DH][DY][PH][MU][PR] — fills: two arms (−1 and z^5), fifth roots
  of unity faint on a dashed circle / moves: R creeps through 1; at R = 1 the pen draws the unit
  circle round −1 five times, through the pin five times; count snaps 0 → 5 (✓ 0, 0, 5, 5 at
  0.9, 0.99, 1.01, 1.1) / proves: a jump of k = k roots on the circle. ("A star snapping shut"
  [PH]; "a crash rather than a click" [MU]; "the whole flower through the pin at once" [DY].)
- **Domain colouring in log-polar** [DH] — fills: horizontal log R, vertical t (wrapping), pixels
  by phase of p (full wheel, carries meaning) / moves: a vertical line sweeps (the knob); colours
  cycle W times up the line; meeting points at log 0.575, log 1.415 (twice), log 1.509 / proves:
  count = colour cycles on the line; changes only crossing a meeting point; left edge one band,
  right edge 5 cycles.
- **Isograph bench (the toy as a real machine)** [DH][PH] — fills: stylised gear train, ratios 1 :
  2 : … : n, adjustable cranks driving a pen; an engineer's hand on length screws / moves: adjust
  R until the pen grazes the centre, read R and t / proves: constructive: "turn until it passes
  the pin" is an algorithm. (Historical claim unverified.)

**Random machines** [PR]
- **Box of spirographs** — fills: 8 × 6 grid of small random 20-arm spirographs, one shared knob
  along the bottom / moves: knob 0 → 2; each cell redraws, ticks its corner counter, flashes on a
  tick; R ≈ 0.9–1.1 lights up like popcorn; quiet at both ends / proves: births cluster at R = 1
  for random arms; every cell ends at 20.
- **Birth-ring** — fills: full plane, thin circle |z| = R, dots accumulating into a glowing ring /
  moves: one machine watched in full, then 10/s, then 1000/s; arm count 10 → 20 → 50 → 100
  tightens the ring (within 0.1 of the circle: 37%, 58%, 82%, 91%) / proves: the zero cloud is
  where counts jump; more arms, tighter ring.
- **Tug-of-war seesaw** — fills: spirograph left two-thirds, log bars right / moves: bars tilt
  (slope k in log R), a seesaw about arm 0; level at R = 1 for random arms / proves: longest arm
  decides; why random zeros sit at R = 1. (Merges with the spectrum-bars picture above.)
- **Leash ring (±1 arms)** — fills: spirograph centre, z-plane inset with dashed circles at 1/2
  and 2 / moves: R < 1/2 the constant beats the rest (1 > 1/2 + 1/4 + …) so count 0; R > 2 the
  top arm wins, count n; drama only between / proves: every ±1 zero in 1/2 < |z| < 2 (✓ all
  229,376 zeros of degree 14 in 0.50002 ≤ |z| ≤ 1.99994).
- **Littlewood lace (showcase candidate)** — fills: all zeros of all 2^14 degree-14 ±1
  polynomials (229,376 points), coloured by sign pattern, the ring 1/2 < |z| < 2 filling the frame;
  holes near i and ±1, bright spikes at roots of unity (1,126 vanish exactly at e^{2πi/3}) /
  moves: slow zoom into |z| = 1 where self-similar lace appears / proves: a spirograph family's
  pins draw a fractal; the walls are the leash argument; the inside is open. Attribution
  (Derbyshire, Christensen, Baez, degree ≈ 24) to check.
- **Random walk of arrows** — fills: knob at R = 1, time frozen, n+1 unit arrows at random angles
  tip to tail, a faint circle radius √(n+1) / moves: unfreeze; walk re-randomises; tip traces the
  curve / proves: typical distance √(n+1) (4.6 for 20 arms; simulated 4.57); mean closest
  approach 1/20 of typical at R = 1 vs 1/3 at R = 0.5 or 2: near-misses, hence crossings, crowd
  at R = 1.
- **Rising sea on a globe** — fills: glowing globe (stereographic), n dots, translucent sea from
  the south pole / moves: R is sea level (equator at R = 1); each dot going under adds a loop to
  the spirograph beside it / proves: binomial-recipe E[count] = nR^2/(1+R^2) = area fraction
  below the waterline (✓ n = 10: 2, 5, 8 at R = 0.5, 1, 2; sim 2.00, 5.02, 8.01); a smooth count,
  so the burst is a property of the recipe, not the theorem.
- **Three recipes, three count curves** — fills: a plot across the width, three glowing curves
  each with a tiny riding spirograph / moves: n slides 5 → 100; Kac step steepens (slope
  n(n+2)/6 at R = 1: 20, 73, 433 for n = 10, 20, 50); binomial S (tanh in log R) and 1/√k!
  (≈ R^2 until ≈ √n) widen / proves: all start at 0 and end at n.
- **Mirror spirographs (real coefficients)** — fills: centre, mirror line through the pin / moves:
  conjugate pair crossed = curve pinches through the pin at two mirror points at once (jump 2);
  real zero = one pinch on the line (jump 1); tally across degree-10 machines ≈ 2.1 singles, 3.9
  doubles (mean real roots ≈ (2/π) ln n + 0.63: 2.15 sim vs 2.09 formula at n = 10) / proves:
  why the brief's double jumps happen and how rare singles are; x^2 + 1's two pinches are mirror
  twins at ±i.
- **Phase-transition barcode** — fills: 200 rows, one random 50-arm machine per row, x = R, each
  crossing a dot / moves: rows stack in; dots form a sharp band at R = 1 with sparse outliers /
  proves: concentration (one sample: 9 loops by 0.9, 24 by 0.95, 46 by 1.1, 50 by 2).

**Look honesty (see the last branch too)**
- **The toy in the shop** [PH] — fills: a real ring and wheel (photographed-flat style) next to
  the idealised machine / moves: (A) inside the ring, 96/84: holes within 12 of the wheel centre
  give winding 7; the hole at 12 draws through the centre; beyond, −1 (wheel inside a ring spins
  backwards: a z̄ arm); (B) outside the ring, 24 on 144: the pen traces exactly 168z − dz^7, a
  genuine forward polynomial, but d ≤ ≈ 24 ≪ 168, so winding always 1 (✓ 7 only for d > 168) /
  proves: the real knob is the pen hole; the shop toy is a polynomial machine stuck at small R.
- **Building it for real: the size problem** [PH] — fills: a blueprint on black, arm lengths to
  scale at R = 0.3 and R = 3 side by side / moves: z^5 arm 0.0024 of the offset at 0.3 (a hair),
  243× at 3; it must grow 100,000-fold; the fix: rescale the drawing at each R (divide by the
  longest arm) since shrinking never changes the count / proves: scale invariance of winding;
  why the idealised machine stays on one sheet ("a microscope at one end of the knob, a stadium
  at the other").

---

## 4. Ways of seeing

**The count (winding number) itself**
- Net angle ÷ 2π on the unrolled-phase strip [DH]; ticks minus tocks at a ray [DH][DY][PH][MU];
  rope wraps on a pole / tetherball tangle [PH]; the pilot's turns [PH]; Shepard octaves per lap
  [MU]; the fuzz's brightness, exactly [MU]; the bee round your head [MU]; colour cycles on a
  log-polar line [DH]; slope of the Jensen dB plot [MU]; average instantaneous frequency (pen's
  angle speed averaged over a lap = count, ✓ 2.0 at R = 1.2; analytic signal with harmonics 0..n
  has integer mean instantaneous frequency) [DH][PR][MU]; "how many times the hat light circles
  the lamp" [PH].

**It can change only at the pin**
- Dog on a leash must walk through the tree to change its laps [DY]; rubber band round a nail,
  must be lifted over it [DY]; rope over the top of the pole [PH]; tube round a skewer must be
  pierced [DY]; ray crossings cancel in ± pairs except when the curve sweeps the pin [DY][DH]; a
  gear count can only click, not slide [PH]; a buzzer that must sound between two readings [PH];
  a click (jump discontinuity) in the fuzz [MU]; a moment of true silence in the loudness
  envelope [MU][DH][DY]; a tritone in the Shepard tone [MU]; a kink in the Bode line [MU];
  near-miss meter kissing zero [DY][PR].

**0 at the bottom, n at the top / longest arm wins**
- Arm race: the longest arm wins and the dog follows [DY][DH][PH][PR][MU]; zoom: a tiny circle
  sees no particles, a huge one sees all [DY]; timbre from silence (DC) to the nth harmonic
  [DY][MU][DH]; spectrum tilt bass → treble [DH][MU][PR]; s-plane: far left all exponentials die
  and the constant dominates, far right the fastest grows [DH]; the leading coefficient is the
  last gear, only its speed matters at large R [DH]; Newton's roof / log-rack top line
  [DH][PH][DY][MU]; planets Venus vs Mars [DH][PH]; AM modulation index < 1 vs > 1 [DH][MU];
  ±1 walls at 1/2 and 2 [PR]; bugle's last note [MU]; top drummer wins [MU]; the Bode line ends
  at 20n dB/decade like z^n [MU]; teacup rider [PH].

**So there are n roots**
- Count the staircase jumps [DH]; count colour meeting points crossed [DH]; companion-matrix
  eigenvalues [DH]; poles crossing the axis in Nyquist dress [DH]; buzzes of the root-finder
  [PH]; clicks of the bugle [MU]; the rope passes over the pole at least n times [PH]; puddles of
  the drained lake [DY]; homotopy continuation from z^n − 1 (the n spokes of e^{iθ}): n particles
  walk from the spokes to p's roots, none created or lost (how computers find all roots) [DY].

**Count = roots inside (not just changes at roots)**
- Five ropes to five poles [PH]; the pen's angle is the sum of factor angles [PH]; "each pin you
  enclose costs one turn" [PH]; ring modulators: each factor (z − z_j) is constant + fundamental,
  multiplying signals = ring modulation [MU]; winding-map region number = how many disk points
  land there [DH].

**No false bottom (d'Alembert)** [DY]
- Local spirograph; marble with no ledges; every puddle bottoms out at 0; Newton's ray can always
  pull the pen straight in.

**Roots are conserved particles** [DY]
- Collisions and scatterings; the swap; homotopy continuation.

**Zeros crowd at R = 1 for random arms** [PR]
- Tug of war tied at R = 1; seesaw of log bars about arm 0; weighted average speed n/2 at R = 1;
  reversal sends r to 1/r; near-miss meter dips hardest at R = 1.

**Expected count = average speed = brightness** [PR][MU]
- A mixing desk: R tilts the EQ (k log R in log units); spectral centroid = power-weighted
  average harmonic = E[count] for random arms [PR]; count = plain average of angular speed,
  brightness = |p|^2-weighted (one degree-12 sample at R = 1: 3 zeros inside, centroid 5.13; at
  R = 1.2: 12 zeros, centroid 10.10) [PR]; the direction-only (fuzz) centroid is exact [MU].

**Typical vs extreme** [PR]
- (z − 2)^n all at R = 2; z^n − 1 all at R = 1 (an extreme that looks like the random limit);
  20 random arms at R = 1: mean 10, sd 1.8, range 3–16 in 20,000 samples.

**Forward-only never winds backwards** [DH]
- Winding map with no negative region; add one backward arm and one appears; region number =
  multiplicity.

**Conjugate pairs** [MU][PR][PH]
- Double jumps; two clicks per lap at mirror times (t and −t); in ODE language one real ringing
  tone; mirror-symmetric drawing.

**Multiplicity** [MU][DY][DH][PH]
- (z − 1)^3 passes the pin with a swing ≈ three half-turns either side (±2.4π over 1/200 lap,
  tending to ±3π): a 1.5-octave Shepard jump [MU]; (z − 1)^2 passes once and jumps by 2, the pen
  touching with a cusp [PH][DY] ("a pin hit twice at once" [DY]); (z − 1)^3 a slow cusp-like
  touch [DH].

**Why the arms are the right picture** [PH]
- Gear ratios 0:2:5 = exponents; arm lengths |a_k|R^k; arm phase = angle of a_k; coefficients
  are the machine's settings.

---

## 5. The math

### Named results (few, each earned by a picture)
- **Finite Fourier series / arms are harmonics:** p(Re^{it}) = Σ_{k=0}^{n} (a_k R^k) e^{ikt}, only
  non-negative frequencies. Callback: Euler, e^{rt}, the viewer's Fourier series. [DH][MU][PH]
- **Winding number** W(R) = net change of angle of p(Re^{it}) over a lap / 2π; built from the
  rope / pilot / staircase / ticks, then named. [DH][PH][MU]
- **Longest arm wins / dog on a leash** (Rouché in plain clothes; name Rouché at most in one
  line, or not at all): if |a_m|R^m > Σ_{k≠m}|a_k|R^k on the circle, W = m. Proof is the dog and
  post. Gives 0 and n and the ±1 walls. [DH][DY][PH][PR][MU]
- **Count changes only through the pin** (continuity said in words, heard as a click); with the
  leash: n jumps, n zeros counted with multiplicity: **the fundamental theorem of algebra**, named
  at the end of the knob sweep / as the ledger's last line. [all]
- **Counting:** W(R) = number of roots inside |z| < R. [DH][PH] via p = Π(z − r_k), turning of p
  = Σ turning of (z − r_k) [PH]. Optionally "the argument principle", named as "what engineers
  call…" only if Nyquist is used [PH].
- **d'Alembert's lemma** (no false bottom): if p(z0) ≠ 0, p(z0 + h) = p(z0) + ch^k + smaller,
  c ≠ 0; pick h so ch^k points toward 0; exactly k downhill directions (k = 1 almost everywhere;
  2 at an ordinary saddle such as z = 0 for A, where p(iy) = 1 − 3y^2 + …). Minimum exists since
  |p(z)| ≥ |z|^n/2 for large |z|. [DY]
- **Gauss–Lucas** (critical points inside the hull of the roots) and **turning number** = 1 +
  zeros of p' inside. [DY]
- **Saddle count:** p' has degree n − 1, so n − 1 saddles, 1 + (n − 1) = n puddles (A: 1 → 2 → 4
  → 5). [DY]
- **Monodromy:** roots of z^2 − e^{iφ} are ±e^{iφ/2}; after 2π each becomes the other. [DY]
- **Jensen's formula** as a dB plot: lap-average of log|p| = log|a_n| + Σ_j log max(R, |z_j|);
  slope = zeros inside. Coda/footnote for the EE-minded. [MU]
- **Fuzz centroid = loop count:** for u = e^{iθ}, Σ k|û_k|^2 = average of θ'/(2π) over a lap.
  Exact; coda gem. [MU]
- **Tilt:** knob R ⇒ harmonic k gains 20k·log10 R dB. [MU]
- **Edelman–Kostlan / Kac first-intensity** (state, don't prove): independent complex Gaussian
  coefficients with variances w_k: E[zeros in |z| < R] = Σ k w_k R^{2k} / Σ w_k R^{2k}. [PR]
- **Slope of the step:** dE/d log R at R = 1 = 2 Var(k over 0..n) = n(n+2)/6 ✓ (n = 10, 20, 50);
  burst width ≈ 6/(n+2) in log R. [PR]
- **Binomial recipe:** E = nR^2/(1+R^2), from Σ k C(n,k) s^k = n s (1+s)^{n−1}. [PR]
- **Kac's real roots:** mean real zeros ≈ (2/π) ln n + 0.63 (sim n = 10: 2.15 vs 2.09; 20: 2.54
  vs 2.53; 100: 3.55 vs 3.56). [PR]
- **Random walk:** n + 1 independent unit random arrows sum to typical length √(n+1)
  (Pythagoras; cross terms average out; callback: variance of a sum / dot products). [PR]
- **Reversal:** z^n p(1/z) reverses the arms, zeros 1/z_k. [PR]
- **Rudin–Shapiro** (side road): a ±1 chain of 64 arms never leaves radius √128 = 11.31 at R = 1
  (computed max 11.3137) vs random ±1 mean max ≈ 17.8. [PR]
- **±1 at z = 1:** a degree-14 ±1 polynomial has 15 odd terms, so p(1) is odd, never 0. [PR]
- **Tropical/Newton polygon prediction:** leader changes where |a_j|R^j = |a_k|R^k, R =
  (|a_j|/|a_k|)^{1/(k−j)}; jump size = change of slope. [DY][DH][PH][MU][PR]
- **Continuous Newton:** z' = −p/p' ⇒ d/dt p(z(t)) = −p ⇒ p(z(t)) = p(z0)e^{−t}. Callback **y' =
  −y**, the first ODE they solved, now steering a root finder. Gradient descent on |p|^2: z' =
  −p·conj(p'), p'z' = −|p'|^2 p, same ray, different speed. Discrete Newton on x^2 + 1: x ← (x −
  1/x)/2 = doubling θ ← 2θ on x = cot θ (✓ 12 steps). [DY]
- **Characteristic polynomial:** n roots ⇒ n modes e^{rt}. Damped oscillator s^2 + 2ζω0 s + ω0^2:
  both roots modulus ω0 ✓, so the knob passes a mode at its natural frequency ω0, not the ringing
  frequency ω0√(1 − ζ^2): say so. [MU][DH]
- **FIR filters / minimum phase:** net phase lag over the band, in turns, = zeros outside the unit
  circle (random 8-tap: 3 and 3); "minimum phase" is a winding number. [MU][DH] (Convention flag
  [DH]: H(z) = Σ h_k z^{−k} is the polynomial with z ↦ 1/z, so direction flips; say so.)
- Off-screen or left out (for the weavers): argument principle as an integral, Rouché by name,
  Toeplitz index (W = −index of a Toeplitz operator), Jensen in the main line. [DH][MU]

### Equations on screen (the physicist's short list) [PH]
1. p(Re^{it}) = a_0 + a_2R^2e^{2it} + a_5R^5e^{5it}, each term coloured as its arm.
2. Leash inequality with numbers: R^5 > 3R^2 + 1 ⇔ R > 1.509; 1 > 3R^2 + R^5 ⇔ R < 0.561.
3. p(z) = (z − r_1)⋯(z − r_5), turning of p = Σ turning of (z − r_k).
4. Optional: log(arm k) = log|a_k| + k·log R.

### Worked numbers
- **A loop counts:** 0, 2, 2, 5 at R = 0.3, 0.8, 1.2, 3 (brief; ✓ [DH][PR]); 0, 0, 2, 2, 4, 5 at
  0.3, 0.5, 0.6, 1.2, 1.45, 3 [PH]; full: 0, 0, 0, 2, 2, 2, 2, 4, 4, 5, 5 at 0.3, 0.5, 0.575, 0.6,
  0.8, 1.2, 1.4, 1.45, 1.5, 1.52, 3 [PH]; 0, 2, 4, 5 at 0.3, 0.58, 1.43, 1.52 [DY]; staircase
  every 0.1 [DH]. The 4 lives only on 1.415 < R < 1.509: a brief "did you hear it?" note [MU].
- **A arm lengths at R = 3:** 1, 27, 243; tip speeds 0, 54, 1215 [DY]. z^5 arm 0.0024 of the
  offset at R = 0.3; 100,000-fold growth over 0.3 → 3 [PH].
- **A leash thresholds:** constant wins for R < 0.561 (0.5611); z^5 wins for R > 1.509 (1.5094,
  exact because of the real root); z^2 wins on ≈ 0.599–1.348 (see disagreements). [all but PR;
  PR gives 0.58 and 1.44 handovers]
- **A Newton-polygon guesses:** 3^{−1/2} = 0.5774 (2 roots), 3^{1/3} = 1.4422 (3 roots).
  [DH][DY][PH][MU][PR]
- **A critical points:** z = 0 and |z| = 1.063 (three); saddle heights 3.033, 1.76 (two), 1.0;
  turning number 2 below R = 1.063, 5 above. [DY]
- **A Fourier coefficients at R = 1.2:** 1, 0, 4.32, 0, 0, 2.488 ✓ [DH].
- **A brightness:** centroid 0.14, 1.65, 2.09, 2.64, 3.48, 4.63, 4.96 vs count 0, 2, 2, 2, 4, 5,
  5 at R = 0.3 … 3 [MU]. Jensen slopes 0, 40, 80, 100 dB/decade; envelope within 0.38 dB [MU].
- **A as an ODE:** y⁽⁵⁾ + 3y″ + y = 0 has two growing modes (real part +0.773): unstable; pick
  another polynomial for an ODE beat [MU].
- **B:** zero radii 0.484, 1.302, 1.586; cusp at R = 0.816 (pen speed minima 0.371, 0.064,
  0.00001, 0.055, 0.387 at 0.7, 0.8, 0.8165, 0.83, 0.9); near-miss minima 9e−4, 8e−5, 2e−3;
  saddle heights 1.93, 0.803 [DY].
- **z^5 − 1:** W = 0, 0, 5, 5 at R = 0.9, 0.99, 1.01, 1.1 ✓ [DH].
- **Nyquist:** K/(s+1)^3 crosses −1 at K = 8, ω = √3 ✓; K = 10 → 2 RHP poles, 2 encirclements ✓
  [DH]. **Mikhailov:** (s+1)^3 + 4 gives +3 quarter-turns (stable) ✓; (s+1)^3 + 10 gives −1 ✓
  [DH].
- **Newton on x^2 + 1 from 0.3:** −1.517, −0.429, 0.952, −0.049, 10.155, 5.028, 2.415, … [DY].
- **Planets:** Venus winds 8 in 8 years (13 orbits, 5 curls, max elongation 46.3°); Mars 42 in
  79 years (37 curls); Jupiter 7 in 83 years (76 curls) [PH]; Mars retrograde ≈ 9.7–10% ✓;
  geocentric Mars ≈ 7.93 turns in 15 years vs heliocentric 7.97 ✓ [DH].
- **Toy:** hypotrochoid 96/84: winding 7 for d < 12, −1 for d > 12; 96/64: 2 then −1 across
  d = 32; epitrochoid 144 + 24 = 168z − dz^7: winding 1 for d < 168, 7 for d > 168 (✓ at d =
  166.3 and 169.7) [PH]. Tooth counts are example ratios only; commercial sets unverified.
- **Harmonograph:** R 3 → 0.3 over 60 turns, arm k decays by 0.962^k per turn; per-turn loop
  count 5 (R ≥ 1.66), 4 (≈ 1.47), 2 (1.32 to 0.59), 0 (≤ 0.52) [PH] (see disagreements).
- **Bugle notes:** lap 110 Hz → A2, A3, E4, A4, C♯5; harmonic 5 13.7 cents flat of equal
  temperament [MU].
- **Same loudnesses, different phases:** arms 1, 1.3, 1.0, 0.6 at R = 1, phases only changed:
  0, 1 or 2 loops ✓ [MU].
- **Random:** see the [PR] checked table, reproduced: Kac fraction within 0.1 of |z| = 1, n =
  10/20/50/100: 0.366/0.580/0.819/0.910; mean zeros in unit disc 4.97/10.01/24.98/50.00; n = 20
  count at R = 1: mean 9.99, sd 1.80, P(=10) 0.219, range 3..16; Edelman–Kostlan vs sim n = 10 at
  R = 0.5, 0.8, 0.9, 1, 1.1, 1.25, 2: 0.333, 1.696, 3.062, 5.000, 6.779, 8.304, 9.667 vs 0.348,
  1.679, 3.071, 5.012, 6.773, 8.309, 9.664; slope 20, 73.33, 433.33; binomial n = 10 2/5/8 (sim
  1.997/5.015/8.009); 1/√k! n = 10 at 0.5/1/2: 0.250/1.000/3.979 (sim 0.253/0.996/4.001); real
  Gaussian n = 10 singles 2.15, doubles 3.93; real quadratic 0.649 Gaussian, (41 + 6 ln 2)/72 ≈
  0.6272 uniform ✓; ±1 degree 14 moduli in [0.500015, 1.999939], mean real roots 1.93; random
  walk rms 4.57 (√21 = 4.58); mean closest approach / typical |p|, n = 20, R = 0.5/0.9/1/1.1/2:
  0.37/0.067/0.046/0.062/0.36. Random degree-12 radii 0.649, 0.674, 0.847, 0.862, 0.94, 0.982,
  1.001, 1.191, 1.342, 1.611, 1.978, 2.881 (counts 0, 2, 2, 4, 5, 6, 7, 7, 8, 9, 11 at R = 0.5,
  0.7, 0.8, 0.9, 0.95, 1, 1.05, 1.1, 1.2, 1.5, 2); random 50-arm: 46 of 50 zeros in 0.88–1.07.
  Random degree 30 [MU]: 27 of 30 zeros in 0.85 < |z| < 1.15 (seeded ✓).
- **Single-jump cubics/quintic/octic:** see the running-examples list at the top.
- **R = 1/2, ±1 arms:** 1/2 + … + 1/2^14 = 0.99994 < 1 [PR]. **10 arms at R = 0.5:** Σ k/4^k /
  Σ 1/4^k ≈ 0.333 (infinite sums: exactly 1/3) [PR].

### Results the viewer knows (write beside, as callbacks)
- Tip-to-tail addition; multiplying rotates and scales so angles add; e^{iθ}; z^k turns k times
  as fast. [PH][DH][MU]
- e^{rt} with complex r is a spiral; guess e^{rt}, get the characteristic polynomial. [PH][DH][MU]
- y' = −y, y = y0 e^{−t} (continuous Newton). [DY]
- x^2 + 1 has no real roots (they're at ±i, the two places R = 1 passes); quadratic formula, and
  b^2 − 4ac = 0 as a collision of two root particles. [DY][DH][PH][PR]
- Fourier series Σ c_k e^{ikt}; harmonics k·f0. [DH][DY][MU]
- det(A − λI) = 0 (companion matrix optional). [DH]
- Geometric series 1/2 + 1/4 + … < 1 (±1 walls). [PR]
- Variance of a sum / dot products averaging to zero (random walk). [PR]
- cos = (e^{iθ} + e^{−iθ})/2 (a real ringing tone = two opposite arrows). [MU]

---

## 6. Cases

- **Degree 0 (a constant):** no spinning arms, never loops, no roots; a lone fixed offset. [PH]
- **Degree 1 (az + b, e.g. z − 2):** one arm, a circle; encloses the pin when R > |b/a| (z − 2 at
  R = 2). Simplest beat, checkable by eye. [DY][PH]
- **z^2 + 1 / x^2 + 1:** arms 1 and R^2; 0 until R = 1, then 2; kisses at 90° and 270° (±i); at
  R = 1 a circle radius 1 centred at 1, run twice. Best first case / the double-jump beat.
  [DY][DH][PH][MU][PR]
- **x^2 + c, c from −1 to 1:** collision and scattering. [DY]
- **A = z^5 + 3z^2 + 1:** double, double, single; harmonics 0, 2, 5 only ("missing fundamental":
  doubt, virtual pitch weak with only 2 and 5); Newton-polygon guesses 0.577, 1.442. [all]
- **B and the other complex single-jump examples** (cubics [DY][DH][PH], bugle quintic [MU],
  octic [PR]): the tidy 0, 1, 2, 3, … version.
- **z^n − 1:** all n roots on R = 1; the count leaps 0 → n at once. [DY][DH][PH][MU][PR]
- **(z − 2)^n:** all at once at R = 2; the extreme a random machine never does. [PR]
- **Repeated roots, (z − 1)^2 and (z − 1)^3:** pen through the pin once (with a cusp / slow
  approach) and the count jumps by the multiplicity; (z − 1)^3 a 1.5-octave Shepard swing.
  [DY][PH][DH][MU]
- **No constant term, z^3 + z:** a root at 0, count starts at 1; the pen sits on the pin at R = 0.
  [DY]
- **1 + z + z^2 + z^3 (4-tap moving average):** zeros i, −1, −i on the unit circle ✓; notches.
  [DH]
- **Laurent drawing with one backward arm, z^2 + 0.5 + 2/z:** regions of winding −1 ✓. [DH]
- **Backward arm z + 2z̄^2 (the spirograph inside the ring):** the count can be negative; "count =
  roots" needs forward arms. [PH]
- **e^z, the infinite machine:** infinitely many gears, no last arm to win; winds 0 on every circle,
  no zeros. "The proof needs a last gear." [PH]
- **Characteristic polynomial of y''' + 3y'' + 3y' + (1+K)y = 0 at K = 4 and 10** ✓. [DH]
- **A truncated Fourier cat (positive frequencies only):** what does the cat become, how many
  loops round its centre? [DH]
- **Newton on x^2 + 1 on the real line:** chaos; off the line: convergence to ±i. [DY]
- **Same loudnesses, different phases** (arms 1, 1.3, 1.0, 0.6): 0, 1 or 2 loops; the ear
  (Ohm's acoustic law, roughly) hears one timbre, the pin doesn't. Use a mid-pitch lap (~200–400
  Hz) for the A/B. [MU]
- **The sound card case:** an AC-coupled card deletes the constant (lap-average of the pen is
  exactly a_0); the scope then counts zeros of p − a_0 = z^2(z^3 + 3), so a tiny circle shows 2
  loops, not 0. Fix: the scope's position knob puts the constant back. [MU]
- **Random high degree:** degree 10 with ten ticks in a burst near R ≈ 1 [DY]; degree 20 (predict
  20, watch 20 steps) [DH]; degree 30, roots near the unit circle, a drum roll [PH][MU]; degree
  12 and 50 samples [PR]; degree 100 [DH].
- **±1 degree 14:** zeros never inside 1/2 or outside 2. [PR]
- **Binomial recipe n = 10 on a globe:** 5 zeros below the equator on average. [PR]
- **A damped oscillator s^2 + 2ζω0 s + ω0^2:** both roots at radius ω0 (a mode passed at the natural,
  not ringing, frequency). [MU]

---

## 7. Connections

- **Fourier epicycles (3b1b's drawings):** same machine; forward-only arms = polynomial, backward
  arms = poles; the viewer's likely first contact with spinning arrows. [DH][PH][MU][DY]
- **Ptolemy / Copernicus:** deferent + epicycle; retrograde loops; equal long-run windings;
  circles-on-circles were trig polynomials; not a polynomial (speeds not whole multiples): say
  where the costume stops. [DH][PH][DY] An epicycle chain with random arms is "a Ptolemaic
  universe built by dice" [PR].
- **Gear trains and spirographs:** a real spirograph is a two-arm trochoid with fixed ratio; the
  idealised linkage has gears 1 : 2 : … : n and screws for arm lengths. [DH][PH]
- **The Isograph (Bell Telephone Laboratories, c. 1937; R. L. Dietzold, per [DH]):** remembered as
  a mechanical polynomial root finder (up to about degree 10, for filter design), cranks at speeds
  1..n, the operator adjusting R until the trace passes the origin. **Unverified; archivist must
  confirm name, date, degree, mechanism.** [DH][PH]
- **Kelvin's tide-predicting machine (1870s):** pulleys summing cosines at tidal frequencies, a
  mechanical Fourier series. Dates/components to verify. [DH][PH]
- **Torres Quevedo's algebraic machine (c. 1900):** polynomial solving with logarithmic spindles;
  cousin of the log-rack. To verify. [PH]
- **Kempe's universality theorem:** linkages can trace any algebraic curve. [PH]
- **Harmonographs / oscilloscope art:** real pendulum drawing machines; damping as a knob. [PH]
- **Oscilloscope music (XY mode):** the spirograph is literally playable (Jerobeam Fenderson). [MU]
- **Hammond organ:** tonewheels at (nearly) harmonic speeds, drawbars as loudnesses; the knob =
  pulling drawbars along a dB slope (details unchecked). [MU]
- **Shepard's pitch helix = the covering space** defining winding number. [MU]
- **Ring modulators = the factored form:** every one-sided harmonic chord is a chain of n ring
  mods; every FIR filter factors into first-order sections. [MU]
- **Nyquist stability criterion (1932):** walk a contour, count loops of the image round −1, get
  unstable poles. Same theorem, EE's daily use; one line at most for the viewer. [DY][DH][PH][MU]
- **Mikhailov criterion (1938) / Routh–Hurwitz:** walk the characteristic polynomial up the
  imaginary axis; n quarter-turns anticlockwise ⇔ stable. [DH][MU]
- **Bode plots and Jensen:** the dB-average line. [MU]
- **z-transform / FIR filters:** frequency response = spirograph at R = 1 with arms = taps (z ↦ 1/z
  convention flips direction); zeros on the unit circle = notches; minimum phase = a winding
  number; evaluating on |z| = R is the DTFT of a_k R^k (the knob is the z-transform's circle);
  random FIR filters have zeros near the unit circle, hence deep notches. [DH][MU][PR]
- **Laplace / e^{rt}:** R = e^σ, the knob slides Re s. [DH]
- **Linear algebra:** companion-matrix eigenvalues = roots ✓; circulant eigenvalues = the curve
  sampled at N roots of unity ✓ (sampling = DFT). [DH]
- **AM radio:** modulation index 1 = a two-arm spirograph through the pin. [DH][MU]
- **Analytic signals:** one-sided spectrum = forward-only arms; mean instantaneous frequency =
  winding number. [DH]
- **Characteristic polynomials of the ODE course:** every linear instrument has n modes. [MU][DH]
- **Tropical geometry / Newton polygon:** max_k (log|a_k| + k log R); corners ≈ root radii.
  [DH][DY][PR][PH][MU]
- **Homotopy continuation:** how software finds all roots (start at z^n − 1 and slide). [DY]
- **Bifurcation theory:** cusp to curl is a fold; loop births are catastrophes. [DY]
- **Morse theory (unnamed):** draining the lake, minima and saddles. [DY]
- **Newton fractals / Julia sets.** [DY]
- **Topological charge / vortices:** conserved integers created/destroyed in pairs; roots are
  vortices of the phase of p (domain colouring shows each as a full colour wheel). [DY]
- **Statistical mechanics:** R^{2k} as Boltzmann weights (energy −k, log R^2 as 1/T); E[count] =
  mean energy, slope = heat capacity; sharpening step = phase transition. [PR]
- **Random walks:** the frozen pen is Pearson's random walk (1905). [PR]
- **Ginibre/Weyl zeros:** random zeros repel like a 2D charged gas. [PR]
- **Littlewood's flatness problem:** can a ±1 spirograph at R = 1 keep the pen in a ring round the
  pin? (Proved 2019, Balister–Bollobás–Morris–Sahasrabudhe–Tiba; check before narrating.) [PR]
- **Kac's (2/π) ln n:** real roots get rarer with degree; x^2 + 1 is the doorway. [PR]
- **Card 1 of the play (directivity):** the bee's front/back confusion is the cone of confusion
  again. [MU]

---

## 8. Things to hear

- **Arms as harmonics / the chord:** one lap per 1/110 s; arm k at k·110 Hz, loudness |a_k|R^k.
  Small R: near silence (DC can't be heard) with a quiet 220 Hz (A); large R: 550 Hz dominates;
  R = 1 for random arms: every harmonic equal, a buzzy chord. Brightness tracks the expected count
  (random) and the winner (leash margin), but by itself never counts loops (phase-deaf ear):
  make that the reason the pin's own ear is built. [DY][DH][PH][PR][MU]
- **Knob sweep = tilt EQ, dark to bright, smooth:** hides the jumps, and that contrast (smooth
  timbre, integer staircase) is the point. [MU][DH]
- **Ticks per lap (signed):** high click counter-clockwise across a ray, low clockwise; net =
  count; curls give tick-tock pairs that cancel by ear; a root adds a permanent beat (2 clicks per
  lap becomes 4). Works at a slow lap (1 lap ≈ 2–4 s); too fast and ticks fuse. [DY][DH][PH][MU]
- **The rope's ratchet:** a click on each completed wrap. [PH] **Gear clatter/ratchet:** a whirr set
  by the fastest gear; a ratchet click each time the count steps up. [DH] **Gear whine:** a 2-and-5
  chord under the crank. [PH]
- **Silence / near-miss tone at the pin:** drone loudness (or pitch) = pen–pin distance; dives to
  silence at each root radius (a dropout or crackle, very short); [PR] 1/(closest approach) as a
  whistle that swells near crossings and wails near R = 1 for random machines. [DY][DH][MU][PR]
- **Buzzer at a kiss:** a contact tone when pen meets pin; mirror pairs give two buzzes per lap.
  [PH]
- **The fuzz (direction only, Re(p/|p|)):** a click/buzz at each crossing (a π jump); centroid =
  count exactly; perceived pitch usually but not always the count (A at R = 1.45); harsh: keep
  short or soften. [MU]
- **The bugle:** fuzz on the bugle quintic at lap 110 Hz: the staircase as a melody A2 A3 E4 A4
  C♯5; likely the strongest single sound; A = a bugle with missing notes. [MU]
- **Shepard tone of the direction:** octaves per lap = loops; needs a slow lap (≤ one octave per
  ~1 s) and tick markers. [MU]
- **Tritone at the crossing:** the tritone paradox (Deutsch, 1986) is real but listener- and
  context-dependent; cleanest as two isolated Shepard tones and a "did it go up or down?" poll. [MU]
- **Pitch = angle speed:** averaged over a lap, a whole number of base-pitch units (✓ 2.0 at R =
  1.2); jumps up a step as R crosses a root. [DH]
- **Beats to overmodulation:** two-arm case, beating deepens, at index 1 the trough hits silence
  and the phase flips. [DH][MU]
- **Notch:** a swept tone through the 4-tap moving average goes silent at quarter, half,
  three-quarter sampling rate. [DH]
- **Oscilloscope stereo:** L = Re p, R = Im p; an XY scope draws the flower; channels a Hilbert
  pair; through headphones the loop count isn't directly audible. [PH][MU]
- **Polyrhythm → chord:** 2 against 5 fusing into a chord past ≈ 20 Hz. [MU]
- **Binaural bee:** only with HRTF; plain panning fails front/back. [MU]
- **Newton's digits:** each hop near a root roughly doubles correct digits; a note per digit, an
  accelerating run (1, 2, 4, 8, 16). [DY] **Real-line Newton for x^2 + 1:** a chaotic rhythm that
  never settles, then one step into ℂ and it locks onto a steady pitch. [DY]
- **Collision chirp:** two roots as two tones; beat frequency slows to zero at the collision, then
  they leave as a stereo pair (up/down becomes left/right). [DY]
- **Geiger counter of births:** a click per jump; random 50-arm: silence, crackle, roar near R =
  1, silence; binomial: an even patter; (z − 2)^n: one thunderclap; random degree 30: a drum roll.
  [PR][MU] **Double clicks for mirror machines** (singles rare, ≈ 2 per degree-10). [PR][MU]
  **Popcorn grid:** each cell its own pitch, the burst a cluster chord. [PR]
- **Same timbre, different count A/B:** roughly true for steady mid-pitch tones (~200–400 Hz);
  at low fundamentals phase changes peakiness and can be heard. [MU]
- **Final chord, zeros as modes:** a stable 4th- or 6th-order system's modes ring (needs a stable
  polynomial; A is not). [MU]
- **Planet chord:** Venus 13 : Earth 8 (≈ 8:5, a minor sixth), the pentagram as a ratio. [PH]
- **Music-bed note:** harmonic 5 of 110 Hz is 13.7 cents flat; tune the bed to just intonation on A
  or keep it drone-based (an A drone = harmonic 0's ghost). [MU]

---

## 9. Transitions

- **Fourier cat → strip backward arms → the toy** (and reverse at the end: add backward arms,
  negative regions appear). [DH]
- **Real toy → machine:** the ring and wheel dissolve; teeth detach into the gear train; the pen
  hole slides out on a telescoping rod. [PH] **Gears → Isograph bench:** zoom out to a machine on a
  table. [DH] **Blueprint zoom:** the stadium-sized z^5 arm rescaled to the sheet as the camera
  pulls back. [PH]
- **Bars topple into arms** (spectrum display becomes the spirograph) [MU]; **spirograph → spectrum
  bars → Newton's roof** (arm lengths lie down as bars, then logs and a ruler) [DH]; **knob → graph**
  (knob travel unrolls into the log axis, lengths become lines) [PH]; **meters → lines → Jensen**
  [MU].
- **Beam becomes pen:** slow the scope's lap until the dot is the pen. [MU] **Rhythm ↔ pitch:**
  one speed knob. [MU] **Unit arrow lifts onto the helix** (fuzz → Shepard). [MU] **Ticks become
  a ledger:** each bar's net tick count slides into the column 0, 2, 2, 4, 5. [MU]
- **Main stage → near-miss strip** (the graph unrolls under the same motion). [DY] **Spirograph →
  unrolled angle → Bode phase plot.** [DH]
- **Laps lift off into the tower** and the camera tilts. [DY] **Harmonograph spiral sliced into
  rings, one per knob setting.** [PH]
- **Pull back to the input plane:** the circle stays, roots drift in (zoom). [DY] **Buzzer drops
  pins on the input plane, camera swings there, ropes grow from the poles** (root-finder →
  product machine). [PH] **Freeze moving particles, draw a circle round the origin, grow it: back
  to the knob.** [DY]
- **Zoom the whole machine into one point:** the local spirograph. [DY]
- **Marbles stop, water fills, lower it** (landscape → lake); **shoreline becomes a path, drive the
  spirograph along it: a perfect circle** (lake → inverse spirograph); **smooth Newton flow shatters
  into hops → fractal.** [DY]
- **Machine → rope:** dive into the pin, it rises into a pole, the trace becomes a rope. [PH]
  **Dog → arms:** the man's path becomes the z^5 circle, the leash folds into the other arms. [PH]
- **Machine → sky:** the pin becomes Earth, arms become orbits, paper becomes starfield; returning,
  the Venus rose shrinks onto the paper. [PH]
- **z-plane circles → s-plane lines** through z = e^s, then up the imaginary axis → Mikhailov →
  Nyquist. [DH] **Slide the pin to −1, rename the knob K:** Nyquist, rule unchanged. [DH]
- **Winding map → domain colouring:** flat output tints grow into the input-plane colour wheel.
  [DH]
- **Two arms, then three:** the beat null of a two-arm toy grows into the full polynomial. [MU]
- **One designed machine → the box:** "that was one machine I chose; what does one nobody chose
  look like?" the cell shrinks into a grid corner. [PR] **Box → birth-ring:** cells drop births as
  dots onto one plane. [PR] **Ring → bars:** zoom into one dot, out to its machine, bars grow from
  its arms ("why there?"). [PR] **Bars → Newton polygon:** squash random sizes into wild ones, the
  ring shatters into separate rings. [PR] **Kac → globe:** the ring lifts onto a sphere. [PR]
  **±1 arms → lace.** [PR]

---

## 10. Endings

- **The full climb / random degree 10 or 100:** knob 0 → large, ticks in a burst near R ≈ 1,
  counter landing on n; the claim said once: n roots, always. [DY][DH] (degree 100 with a hundred
  gears whirring, silence at each step [DH]); **sound fade:** the Geiger roar of a 100-arm machine
  dies as the knob passes 1.2, one last click from an outlier at 1.5 [PR].
- **Back to one machine:** after thousands of random ones, return to A and run the knob once more:
  five loops, no randomness needed; "every machine, random or not, gets exactly n". [PR]
- **Five pins, five ropes:** final drawing at R = 3, five poles visible, each rope wrapped once;
  ledger 0 → 2 → 4 → 5; "every degree-n machine kisses the pin n times". [PH]
- **The product machine rebuilt:** three arms morph into five factor arms (z − r_k); same pen,
  same drawing, different gears: "two machines, one curve". [PH]
- **The tower:** orbit to a top view where it collapses into the final drawing, n skewer
  piercings glowing down its height like rungs. [DY]
- **Draining the lake:** the last puddles shrink to n lights; they become the roots the knob found;
  two proofs agree. [DY]
- **Run it backwards:** knob from huge to zero; loops untied one by one; the drawing shrinks to a
  point at a_0 = 1, the pen still, the pin alone: "every loop it untied was a root". [DY]
- **The y' = −y callback:** a final Newton stream; pull the pen straight to the pin; the first ODE
  they solved delivers them to a root. [DY]
- **The bugle call in full** over the final drawing, then knob all the way up: one pure harmonic
  n, and n marks where each click happened. [MU] **The scope draws the zeros:** the end music is the
  polynomial, the clicks put five dots on the plane. [MU] **Silent start, pure end:** open and close
  on the same two sounds and ask the viewer to hear the n clicks between. [MU] **The Shepard
  staircase climbed**, seen from the side: "the pin only ever hears direction". [MU]
- **Every instrument has n voices:** a stable 4th/6th-order system's modes ring, tying to the ODE
  course. [MU] **Back to their courses:** the ledger reassembles with callbacks e^{rt}, det(A −
  λI), Σ c_k e^{ikt}, and the new line "W(R) = number of roots inside". [DH]
- **The engineer's plot:** close on a Nyquist plot looping −1: "the most used piece of complex
  analysis in engineering, and it is a spirograph". [DH] **For the person:** Jensen's Bode line over
  the meter race, integer slopes: "your EE class's asymptotes, exact on a circle". [MU]
- **The backward gear:** answer the opening question: forward-only never loops backwards; add one
  backward gear and it can; that gear is a pole (teaser for poles and zeros). [DH]
- **Newton's roof as a party trick:** give new coefficients, viewer guesses root sizes, knob
  confirms. [DH]
- **The Isograph reveal / machinist's build sheet:** "Bell Labs built this toy" / gear train,
  log-rack, buzzer as a blueprint, "people built this" (only if verified). [DH][PH]
- **Venus showcase:** the eight-year rose held in silence: "the sky has been running a two-arm
  machine all along; its longest arm is the Sun's". [PH]
- **The shop toy, honest:** back to the real outside-the-ring spirograph tracing 168z − dz^7: "a
  degree-7 machine that will never find six of its roots"; the idealised machine reaches past the
  toy's limit and finds them. [PH]
- **The infinite machine fails:** e^z, an endless gear train with no last arm, never winds, no
  zeros: "the theorem needs a last gear". [PH]
- **The lace:** the Littlewood fractal, slowly zooming, music forward: every point a radius where
  one ±1 machine's count jumped. [PR] **Ledger of three curves:** all start at 0, end at n. [PR]
  **Open question:** a 24-arm ±1 machine: "nobody can tell you the shape of the whole picture
  exactly". [PR]
- **Where the look breaks** as an ending: the real toy fails to follow, the ideal one goes on. [DY]
  (see next branch)

---

## 11. Where the spirograph look breaks

- **Fixed ratios, no R knob.** A real spirograph's only knob is the pen hole, and it changes one
  arm only. [PH][DY] (brief)
- **Inside the ring the wheel turns backwards** (a z̄ arm): the count can drop or go negative (7
  to −1 for 96/84); not a polynomial. [PH] Ties to [DH]'s backward arm = pole, and the Fourier cat
  (negative frequencies) is not a polynomial either. [DH]
- **Outside the ring the arms do turn forwards** (168z − dz^7 for 144 + 24, a genuine polynomial)
  but d ≤ ≈ 24 ≪ 168, so the count is stuck at 1: "a polynomial machine with its knob welded in
  place / stuck at small R". [PH]
- **Two arms only.** A shop spirograph is a two-arm trochoid; the theorem needs n + 1 arms at
  speeds 0 : 1 : … : n. [DH][PH]
- **Telescoping arms over a 100,000-fold span** (|a_k|R^k; z^5 from a hair to a stadium): the
  idealised machine needs a log-rack or rescaling per R; rescaling is honest because shrinking
  never changes the count. [PH]
- **The constant arm doesn't spin;** it is a fixed offset, not a gear. [PH] In sound it is DC, which
  a speaker/sound card can't play: an AC-coupled card deletes it and a tiny circle then shows 2
  loops for A, not 0. [MU]
- **Curls are not windings** (Venus 5 curls vs 8 windings; A on a tiny circle visibly goes round
  twice but loops the pin 0 times; cusps at critical points): whoever narrates "loops" must say
  "loops round the pin". [PH][DY][DH]
- **Planets are a cousin, not a polynomial:** speeds aren't whole multiples. [DH][PH]
- **One channel can't count:** a mono waveform / stereo pan / ordinary timbre is phase-deaf; the
  look needs both coordinates (complex numbers), and the ear needs the pin's own direction-only
  signal. [MU]
- **The machine needs a last gear:** e^z (infinitely many arms) never winds and has no zeros; the
  look's "fastest arm wins at large R" fails without a last arm. [PH]
- **Real coefficients double the jumps** (conjugate pairs at equal radius): use complex
  coefficients for single jumps or make the double a beat. [brief][DY][PH][PR][MU]
- **The count is undefined at the crossing** (direction jumps by π; tritone ambiguity). [MU]
- **Harmonograph:** a decaying spiral is not a stack of circles; per-turn counts are only
  approximately the knob's counts. [PH] (merge note, see disagreements)

---

## Six strongest ideas in this group

1. **Dog on a leash + the log race / Newton's roof [DH][DY][PH][MU][PR]** — every lens found it
   independently; it gives both ends of the knob (0 and n) by a picture a child gets, and the
   log version predicts A's root radii (0.577, 1.442) before the knob turns, a checkable party
   trick.
2. **Breathing spirograph with the near-miss meter / polar root-finder buzzer [DY][PH]** — the
   core proof in one continuous motion with a meter that kisses zero exactly at each tick; the
   dial readings turn existence into finding (A: 0.575 at 91.8°, …).
3. **The bugle + tick/tock (the pin's own ear) [MU][DH][DY][PH]** — makes the staircase audible
   (A2 A3 E4 A4 C♯5), contrasted with the smooth tilt-EQ chord that cannot count: fun, honest, and
   it teaches "direction, not loudness" (why complex numbers).
4. **The toy in the shop: 168z − dz^7 [PH]** — the beautiful breakdown made concrete: the real
   outside-ring spirograph is a genuine polynomial machine with its knob welded at small R (stuck
   at winding 1), and inside the ring it runs backwards (count −1).
5. **Curls are not loops: cusp-to-curl and Venus's rose [DY][PH][DH]** — blocks the commonest
   misreading (A on a tiny circle visibly goes round twice, loops the pin 0 times) with a playful
   sky segment (Venus 8 windings, 5 curls) and a clean "two counters, two events" rule.
6. **Product machine: five tetherball poles [PH]** — upgrades "the count changes at roots" to
   "the count equals the roots inside" using only "multiplying adds angles", which the viewer
   already owns; no integral, and it closes the proof.
   (Close runners-up: the box of random spirographs / birth-ring burst at R = 1 [PR]; the Nyquist
   and Mikhailov twins for the EE/ODE callback [DH]; local spirograph / no false bottom with the
   y' = −y callback [DY].)

## Numbers that disagree between lenses

- **z^2-arm dominance window for A:** 0.599–1.348 [DH] vs 0.600–1.349 [DY] vs 0.598–1.348 [MU].
  Merge re-check by bisection: 0.5992–1.3480 (so [DH] is right; the others are grid rounding).
- **z^5-arm dominance threshold for A:** 1.509 [DH][DY][PH] vs 1.507 [MU]. Re-check: 1.5094.
- **Handover/guess radii stated loosely:** [PR] "≈ 0.58" and "≈ 1.44" vs 0.577 / 1.442 elsewhere
  (rounding only).
- **Harmonograph per-turn thresholds [PH]:** count 5 for R ≥ 1.66, 4 at ≈ 1.47, 2 on 1.32–0.59,
  0 for R ≤ 0.52, which do not line up with A's root radii 1.509, 1.415, 0.575 (R changes within a
  turn, so each "lap" is a spiral, not a circle). Not an error, but the numbers can't be quoted as
  root radii.
- **Single-jump example:** four different complex cubics/quintic/octic across lenses (B [DY];
  roots 0.5e^{0.7i}… [DH]; roots 0.5, 0.2 + i, −1.5 + 0.5i [PH]; bugle quintic [MU]; octic [PR]).
  Not a contradiction, but the weavers must pick one.
- **Mars retrograde fraction:** "about 10%" [DH Q11] vs "9.7%" [DH P13]: same lens, rounding.
- **Random-machine root clustering bands differ by definition, not value:** [PR] within 0.1 of
  |z| = 1 (n = 20: 58%; n = 50: 82%; n = 100: 91%) vs [MU] 27/30 in 0.85–1.15 for degree 30 vs [PR]
  46/50 in 0.88–1.07 for one 50-arm sample. Don't mix them on screen.
- **Count at R = 1 for random 20 arms:** expected 10 [PR], but [PR]'s own illustrative sample reads
  13 at R = 1.0. Consistent (sd 1.8) but quoting both side by side would look like a conflict.
