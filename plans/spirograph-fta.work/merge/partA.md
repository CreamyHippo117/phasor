# Merge, part A: complex analyst, topologist, textbook writer, geometer, archivist

Lens tags: [CA] complex analyst, [TOP] topologist, [TW] textbook writer, [GEO] geometer,
[ARC] archivist. An idea several lenses had carries every tag; the wording kept is the best
one. Nothing judged out; duplicates compressed. "(check)" / "(unverified)" flags kept as the
lenses wrote them. Hero polynomial **A = z⁵ + 3z² + 1** unless named.

---

## 1. Opening questions

**Predict the toy**
- "Arms on arms, each spinning faster than the last; I turn one knob. How many times will the
  pen loop round the centre pin?" Predict 0? 5? (The answer changes, in jumps.) [CA, TOP, TW]
- Show A on |z| = 3: count the petals and guess; the answer is 5. [TW]
- Same machine, only the knob moved: 0 loops here, 5 there. What had to happen in between? Can
  a loop get from 0 turns to 5 without touching the pin? Try it with a string round a nail.
  [TOP, GEO, ARC]
- Can the count go 0, 0.5, 1 ... smoothly? What is a half loop round a pin? Can a closed loop
  go round a point two and a half times? (No, and that is the whole proof.) [CA, TOP]
- A whole number that can only change a little at a time: can it change at all? [TOP]
- The pen just passed exactly through the pin. What does that mean about the polynomial?
  (p(z) = 0 there: we drew a root.) [CA, TOP, TW]
- Shrink the first arm to nothing, then make it huge: does the drawing loop more or less? [TW]
- Why does the fastest arm always win in the end? The fastest arm turns 5 times a lap, but
  sometimes the pen turns 2 times: who is in charge, and when does the boss change? [TW, GEO]
- From only the drawing on a huge circle, can you tell the degree? Could you tell just by
  looking at the fastest arm? [CA, GEO]
- A sealed spirograph whose arms you cannot see: can you count its roots by watching the pen?
  [TOP]
- Can you count the roots inside a circle without finding any? [TW]
- Shrink the circle to a dot round a point: how many loops? (0 unless the dot sits on a zero.)
  [CA]
- Can you build a spirograph whose pen never touches the pin however you turn the knob? (Only
  by cheating: a backwards arm, or no spinning arm.) Try to build a polynomial with no roots:
  which arm would you need? (z̄.) [TOP, GEO]

**Counting is not what it looks like**
- How do you count how many times a self-crossing scribble goes round a point? Counting petals
  gives the wrong answer; what gives the right one? A spirograph flower has 5 petals: how many
  times does it go round its centre? (Ptolemy's planets loop without circling Earth again.)
  [TOP, GEO, ARC]
- Count the little loops: is that how many zeros there are? (No: z⁵ + 5z has four curls and one
  zero inside.) [GEO]

**Pairs and symmetry**
- If the biggest arm wins on a huge circle, why did the toy go 2, 4, 5 and never 1 or 3? Why
  does this toy jump by two and that one by one? Why do x² + 1's roots come as a pair?
  [CA, TOP, TW]
- Why does this drawing have three-fold symmetry and a mirror, but the pin sits off centre?
  [GEO]
- Two drawings, same shape, one shifted: one wraps the pin, one doesn't. What changed? (Only
  the constant arm: a₀ places the pin.) [GEO]

**The worry the theorem answers**
- x² + 1 had no real roots, so we invented i. Will x⁵ + 3x² + 1, or a degree-100 monster,
  force another invention? Or was i the last number we need? (The theorem as a worry, which is
  how it arose.) [CA, ARC]
- x² + 1 has no real roots: where did they go? Its spirograph is a circle traced twice, one
  step from the pin; turn the knob and it hits the pin at R = 1, twice a lap (z = ±i).
  [TOP, TW, GEO]
- Every polynomial you ever met had roots once complex numbers were allowed: luck? Could
  someone build one that dodges every complex number? [TOP]
- Why did the theorem need the plane? On the line x² + 1 misses zero; what does a second
  dimension give that makes missing impossible? [ARC]
- No formula for the quintic (Abel 1824): so how does anyone know it has five roots?
  x⁵ − x − 1 has no formula in radicals (Galois group S₅, unverified) yet winds 5 times.
  [TW, ARC]
- Girard (1629): degree n, n roots "the impossible ones included" (wording unverified). A has
  one real root: where are the other four? [ARC]

**Callbacks to the viewer's courses**
- Your ODE course: guess e^{rt}, get a polynomial in r, take its roots. Who promised it has n
  roots? What if it had none? [CA, TW]
- Every matrix had an eigenvalue if complex ones were allowed. Who promised that? Rotation by
  90° has no real eigenvector; its characteristic polynomial is λ² + 1. [CA, TW]

**History hooks** [ARC]
- Cardano's impossible rectangle: split 10 into two parts with product 40 (best real: 5 × 5 =
  25). Cardano wrote 5 ± √−15 and checked them ("mental tortures" wording unverified). Answers?
- Bombelli's detour: x³ = 15x + 4 has answer 4, but Cardano's formula gives
  ∛(2 + √−121) + ∛(2 − √−121). Why walk through √ of a negative? ((2 + i)³ = 2 + 11i, so the
  cube roots are 2 ± i, sum 4; checked.)
- 1799, a 22-year-old Gauss opens his thesis by tearing apart d'Alembert's, Euler's,
  Lagrange's and Laplace's proofs. What did they miss?
- Leibniz believed x⁴ + 1 could not be split into real quadratics (attribution reasonably
  sure; claim and date unverified). It splits: (x² + √2x + 1)(x² − √2x + 1) (checked).
- Paint p purely imaginary blue, purely real orange: why must the curves meet, exactly n
  times? (Gauss 1799) [ARC, GEO]
- Is there a false bottom: a valley in |p| whose lowest point is above sea level? Place a
  marble on height = |p|; where can it rest? Stand anywhere p ≠ 0: is there always a step
  downhill? (Yes for polynomials; no for |z|² + 1.) [CA, GEO, ARC]
- A toy from 1965 counts roots (Spirograph, Denys Fisher, Nuremberg toy fair, unverified).
- Someone built this: Bell Labs' 1930s "isograph", gears and arms finding complex roots for
  filter design (name and 1937 date unverified). How did the operator know a root was found?
- A children's drawing toy versus Gauss's doctoral thesis: who wins? [TW]

**Failure hooks**
- e^z is "a polynomial with infinitely many arms" and is never zero. Where does the argument
  break? Predict. (Could open or close.) [CA, TW]

**Other planes and pictures** [GEO]
- Two maps of one polynomial side by side: when the circle on the left touches a dot, what
  happens on the right?
- Wrap the plane into a ball: the knob becomes a latitude sliding south pole to north. Where
  does the drawing go?
- A plotter draws the curve for every R at once: what tapestry comes out?
- The toy in every toy box (wheel inside a ring) draws flowers: is that a polynomial? (No: its
  pen arm turns backwards.) [GEO, ARC]

## 2. Destinations

Obvious:
- **Every polynomial of degree n ≥ 1 has a zero, and exactly n counted with repeats.** 0 loops
  on a tiny circle, n on a huge one, the count changes only when the pen crosses the pin (=
  the circle passes over a zero), so the jumps add to n. The staircase never steps down.
  [CA, TOP, TW, GEO, ARC]
- **The loop count is a zero counter**: loops of p on |z| = R = zeros inside. Read 0, 2, 4, 5 off
  four drawings of A. A detector you carry round any loop. [CA, TW]
- **A loop cannot change its count without passing through the pin.** A whole number that
  changes only a little at a time cannot change at all: a reusable proof technique
  (invariants), met as "loops can't creep"; a 2-D intermediate value theorem. [CA, TOP, TW]
- **Prove it yourself in three sentences**, small- and big-circle numbers in hand (0 loops:
  1 > 0.27; 5 loops: 243 > 28). [TW]

Past the obvious:
- **The biggest arm wins** (dog-walking lemma): when one arm is longer than all the others
  together, the pen winds as often as that arm. The viewer can bound where roots live (A:
  0.561 < |z| < 1.509). The arm race: between the windows where one arm wins outright, zeros
  hide in thin rings, radii read where arm lengths cross. [TOP, TW, GEO]
- **|p| has no valleys except zeros** (d'Alembert): from any p ≠ 0 there is a downhill step, so
  the lowest point is a zero. A second proof on the same toy; landscape of n pits, n − 1
  passes, no false bottoms. [CA, TW, GEO, ARC]
- **Why polynomials are special**: finitely many arms, all spinning forward, top arm eventually
  longest. Break one and the theorem dies: e^z (no last arm), |z|² + 1 (arm grows, doesn't
  spin), z̄ (spins backwards). [CA, TW, GEO, TOP]
- **Polynomials never flip**: near a root p is "multiply by a complex number" (rotate, scale,
  never mirror), so every crossing pushes the count up. A backwards arm breaks counting (C =
  z³ − 3z̄: "degree 3", 5 zeros). Every gear in a polynomial rolls outside; a gear inside a
  ring is a backwards arm. [TOP, GEO]
- **Every value is hit n times, not just 0**: move the pin anywhere, the big circle still winds
  n times; p(z) = c has n solutions. Every region of the drawing carries a number = solutions
  of p(z) = w inside the circle; the polynomial wraps the plane (the sphere) round itself n
  times; degree = number of coverings. [TOP, GEO]
- **i finished the job / i was the last invention**: once you allow the plane, no polynomial
  equation forces a new number. "Algebraically closed" in plain words; Cardano's scandal closed.
  [CA, ARC]
- **The plane turns "maybe" into "must"**: on a line a curve can dodge zero; in the plane a loop
  that changes its winding must have swept over the pin. [ARC]
- **Your old courses stood on this theorem**: n-th order constant-coefficient ODE has n
  exponentials e^{rt}; every n×n matrix has a complex eigenvalue. [CA, TOP, TW]
- **Read conjugate pairs off a mirror**: real coefficients → symmetric drawing → touches the pin
  in pairs → jumps of two. The drawing's symmetries read the polynomial (mirror ⇔ real
  coefficients; k-fold turn ⇔ non-constant exponents agree mod k). Real polynomials factor
  into real pieces of degree 1 and 2 (Gauss's 1799 form); the double jumps are those
  quadratics. [TW, GEO, ARC]
- **Two counters on one pen**: turns round the pin count zeros; turns of the pen's heading count
  critical points + 1. Curls are p' = 0 events, not zeros. [GEO]
- **Gauss's own picture**: Re p = 0 and Im p = 0 leave by 2n alternating doors, so inside they
  meet n times. [GEO, ARC]
- **Three old proofs live inside one toy**: Gauss's curves are the pen crossing the axes
  through the pin; Argand's downhill step is a tiny spirograph round a point; d'Alembert's
  gap is why the knob argument needs a fastest arm. [ARC]
- **Obvious steps are where proofs break**: d'Alembert assumed the lowest point exists; Gauss
  that a curve entering a disc must leave; we assume a loop count can't jump without a hit.
  [ARC]
- **Existence without a formula**: degree 5 has no formula, yet the pen still loops 5. [ARC, TW]
- **Machines compute**: a chain of arms is a computer (lathes, tide predictors, Kempe, a root
  finder); the spirograph is the polynomial run in brass. [ARC]
- **Downhill is Newton**: walking downhill the clever way slides the pen straight into the pin;
  root-finding is this picture as a machine. The counter is also a root-finding machine
  (search by circles). [CA, TW]
- **Feel**: the roots are not found, they are trapped; places a machine is forced to touch.
  "A fact at the back of the textbook" becomes "of course". After the video a spirograph
  drawing reads as a polynomial on a circle. [CA, TOP, TW]
- (Far) The Nyquist test is this loop count. [ARC, TW]

## 3. Central pictures (fills / moves / proves)

**The vehicle and its counters**
- **The arm chain (the toy).** Fills: pin at centre, glowing arms tip to tail (arm k length
  |a_k|R^k, k turns a lap), prism trail hued by time round the lap (a loop = one colour cycle),
  inset dial of |z| = R; camera rescales with R, scale number in the corner ("1 square = 50";
  drawing grows 1 → 271 from R = 0.3 to 3) / moves: one lap draws p(Re^{it}), then the knob
  turns and the drawing breathes / proves: the pen's path is p on the circle; 0 loops tiny R,
  n loops huge R. [CA, TOP, TW]
- **Needle / thread / shadow at the pin (how to count).** Fills: a needle pivoting at the pin
  pointing at the pen [TOP]; or an elastic thread tied pin to pen that wraps the pin, counter
  +1 / −1 [TW]; or a lamp at the pin throwing the pen-bead's shadow on a far round wall [TOP]
  / moves: whips fast near the pin, drifts when far; tally clicks each full turn / proves:
  winding number = full turns of direction only; the shape is irrelevant; undefined only when
  the pen sits on the pin. The thing before its name. [TOP, TW]
- **Tripwire ray.** Fills: a laser ray pin → edge / moves: each pen crossing flashes, +1 one
  colour, −1 another; rotate the ray, same total / proves: count a tangle by signed crossings;
  non-enclosing petals cancel (A at R = 1.2: 4 crossings, signed sum 2). Ray = horizontal line
  through the pin = sign changes of Im p = Gauss's curve. [TOP, TW, GEO]
- **Spiral ramp / odometer (why whole).** Fills: needle angle lifted to a helix, one floor per
  turn; flat version: unwrapped angle vs t, endpoint on gridlines 0°, 360°, ..., 1800° / moves:
  car ends a whole number of floors up (5 at R = 3, 0 at 0.3); near a crossing the ramp goes
  vertical / proves: closed loop → whole floors; can't slide between floors except at the pin.
  [TOP, CA, TW]
- **Rubber band and nail / string round a nail (lasso).** Fills: one nail (no arms), a band
  wound 1, 2, 3 times / moves: hands stretch it into a spirograph curve; it can't come off
  without lifting over the nail; every attempt to drag a 0-loop to a 5-loop slaps across the
  pin, each slap ±1 (strand left to right = +1) / proves: winding survives stretching; changes
  only by crossing; introduces winding from the picture. [TOP, GEO]
- **Lasso pulled tight.** Fills: A's trail at R = 3 / moves: relaxes without touching the pin
  into a perfect circle traced 5 times (offset so all five show); revealed as z⁵ alone (other
  arms shrink); twang / proves: a loop's whole story round a pin is one integer. [TOP]
- **Wild shape, same number.** Fills: A between R = 0.6 and 1.4 / moves: drawing changes beyond
  recognition, tally frozen at 2 / proves: stretching never changes the count. [TOP]

**The knob (the proof as a film)**
- **Knob sweep with crossing flashes + staircase.** Fills: the toy full size, thin R ruler and
  counter at the edge, staircase graph (loops vs R) along the bottom / moves: R rises; between
  flashes the count holds however wild the curve; at 0.575 the curve sweeps the pin (flash,
  chime) 0 → 2, at 1.415 → 4, at 1.509 → 5; needle spins wildly at each / proves: count
  changes only at a touch; start 0, end n; risers count zeros. B = (z − 1)(z − 2i)(z + 3):
  clean 0 → 1 → 2 → 3 at R = 1, 2, 3. [CA, TOP, TW]
- **Two planes, one knob.** Fills: drawing plane owns the stage; z-plane disk in a corner with
  zeros as dots and the growing circle (variant: corner disk swells and overlays, input circle
  faint behind the drawing; say once that the overlay is a convention) / moves: when the
  circle's edge sweeps a dot, the trail sweeps the pin the same frame; counter steps; the
  pin-touch becomes a zero marker / proves: circle over a zero ⇔ pen on the pin; the root you
  never solved for. [TOP, TW, GEO]
- **The touch.** Fills: knob frozen at R = 0.5751, zoom on the pin / moves: curve passes through
  the pin twice a lap, above and below the axis, pin rings; nudge R and the two touches become
  two loops / proves: pen on pin = a zero; real coefficients pair them. [TW]
- **Zoom into a crossing (windscreen wiper).** Fills: tiny window round the pin near a zero
  radius, curve looks straight; beside it the z-plane zoom / moves: the strand wipes across the
  pin always the same way; count +1; p ≈ c(z − z₀) rotates and scales, never flips; m-fold zero
  spins m times / proves: each simple zero adds exactly +1, never −1. [TOP]

**The two ends (dog on a leash)**
- **Dog on a leash, big circle.** Fills: walker = tip of a_n z^n alone (big circle wound n
  times), dog = real pen, leash = all other arms; a translucent disk of radius = max leash
  (A at R = 3: 28 = 27 + 1) riding on the walker; lamppost at the pin / moves: five laps; the
  disk never covers the pin (nearest 243 − 28 = 215; actual minimum 215.0) / proves: big
  circle → n loops (Rouché in costume). Tight for A: walker wins once R⁵ > 3R² + 1, R > 1.5094,
  exactly the largest zero, because at z = −1.509 the arms line up into a closed triangle
  (−7.835 + 6.835 + 1 = 0). "Not a coincidence" beat. [CA, TOP, TW]
- **Walker standing still, small circle.** Fills: zoom at |z| = 0.3; walker = constant arm
  parked at 1; leash disk 0.27 + 0.0024 / moves: dog scribbles inside, pin at distance 1 never
  inside / proves: tiny circle → 0 loops (walker wins for R < 0.561; true first zero 0.575).
  Same lemma, both ends. [CA, TOP, TW]
- **Arm race (log chart).** Fills: arm chain left two thirds, right a log-log chart: each arm a
  straight line of slope k / moves: vertical cursor follows the knob; top line bright; green
  where one arm beats all others together (count = its slope 0, 2, 5), amber between / proves:
  who wins where; zeros hide in amber rings 0.561-0.599 (holds 2) and 1.348-1.509 (holds 3);
  envelope corners at 1/√3 = 0.577 and ∛3 = 1.442 (vs zero radii 0.575 and geometric mean
  1.446 of the outer three). Honest: the step to 4 inside 1.415-1.509 is where no arm wins.
  Bars variant: 243 | 27 | 1 at R = 3; 0.0024 | 0.27 | 1 at 0.3; bars tip over onto log axes.
  [TW, GEO]
- **Star from the top arm.** Fills: z⁵ arm alone, strobe 7 times a lap → star {7/5} / moves:
  grow 3z² then 1 from zero; the smooth rim breaks into the spirograph / proves: top arm turns
  n times; short lower arms only wobble it. [GEO]

**Symmetry and pairs**
- **Mirror / fold.** Fills: drawing with a faint horizontal mirror line / moves: bottom half folds
  onto top and matches (p(z̄) = conj p(z), machine precision); touches come at two mirrored
  moments: double flash, +2. Swap to complex coefficients: single flashes (z³ + 2iz + 1 at
  0.484, 1.302, 1.586; or the golden-angle spiral, 0 → 5 one step at a time) / proves: the
  double jump is a theorem (conjugate pairs), seen as symmetry. [CA, TW, GEO]
- **The pin is just a₀.** Fills: z⁵ + 3z² (3-fold symmetric round origin, mirrored) / moves: add
  the constant arm, drawing slides by 1 (or slide the pin to −1) / proves: constant places the
  pin; 3-fold symmetry from exponents (5 ≡ 2 mod 3), mirror from real coefficients. [GEO]
- **Cardioid with its cusp on the pin.** Fills: (z − 1)² on |z| = 1 / moves: R a bit less, a bit
  more: cusp lifts into a curl that misses or holds the pin; 0 → 2 / proves: a double zero is a
  cusp through the pin, jump of two (multiplicity). [GEO, ARC]

**Why each zero is one loop (after the theorem)**
- **Factor / pointing arrows.** Fills: z-plane with the n zeros as pins, an arrow from each to
  the moving dot / moves: arrows from zeros inside swing a full turn per lap, outside ones wobble
  back; angles add into the one pen arrow / proves: loop count = zeros inside. Assumes the
  factorisation, so it explains why the counter counts; place after the theorem. [CA, TW]
- **Spokes from the zeros.** Fills: z-plane; curves arg p = 0 (pen due east of pin), five, each
  from a zero out to infinity, 72° apart far out / moves: rotate θ: spokes sweep like a pinwheel
  anchored at the zeros; the input circle crosses one spoke per zero inside / proves: count =
  spokes crossed = zeros inside; 5 spokes come in from infinity, each must end at a zero.
  (Domain colouring one hue at a time.) [GEO]
- **Phase colouring + circle.** Fills: domain-coloured plane (hue = arg p, house prism look),
  white knob circle; strip below reads hues passed / moves: probe walks the circle; grow it;
  each swallowed colour-meeting point adds a cycle / proves: winding = colour wheels inside;
  the pen trail is this strip wrapped round the pin; zeros are the only places all colours
  meet. [CA, TOP]

**Other planes and objects**
- **Sleeve and flagpole.** Fills: 3D, every curve p(Re^{it}) stacked at height R: a twisted
  trumpet; the pin a vertical flagpole / moves: camera orbits; a slicing plane slides up showing
  each slice as a ring; pole pierces at bright points / proves: the knob is a homotopy; slices
  change winding only at piercings = zeros (one per root for B, two at one height for A's
  pairs). Showcase candidate. [TOP]
- **Sphere lasso.** Fills: input and output spheres (or output only) / moves: a latitude slides
  from south pole (R = 0) to north (∞); the image starts as a tiny loop near a₀ = 1, ends a
  noose wound 5 times round the north pole; slides over the south pole (0) at latitudes 59.8°,
  109.5°, 112.9° / proves: the noose can only change by crossing 0 or ∞; a polynomial can't
  reach ∞ at finite z; so it crosses 0. [GEO]
- **Region map.** Fills: drawing at fixed R, every region shaded by its turns number (0-5) /
  moves: drag the pin (solve p(z) = w); crossing a strand changes the shade by one; turn the
  knob, the "5" region swells over the centre / proves: count is a property of regions; on a big
  circle the middle is covered n times (at R = 1.2, pins w = −1, 0.1, 1, 3, 6 read 2, 2, 2, 3, 1
  for z⁵ + 3z²). [GEO]
- **Moving pin.** Fills: R = 3 fixed / moves: pin dragged anywhere inside: tally 5 every time
  (pins 0, 2 + i, −5i, 10); shrink R and the pin is left outside more / proves: p(z) = c has n
  solutions for every c. [TOP]
- **Tapestry of all drawings.** Fills: drawings for R = 0.1 ... 2 in spectrum by R plus images of
  the input spokes / moves: built one R at a time, then held / proves: the knob moves the drawing
  continuously; image spokes cross drawings at right angles except at cusps (conformal); the
  cloth folds over itself n times. [GEO]
- **Curls are not zeros (z⁵ + 5z).** Fills: one drawing, heading arrow on the pen, string pen to
  pin, two counters / moves: R = 0.9 smooth 4-lobed loop (heading 1, pin 1); R = 1 four cusps at
  once (pen stops dead), curls bloom (heading 5, pin 1); R = 1.495 all four curls swallow the pin
  (pin 5) / proves: cusps from critical points, zeros from crossing; different counts. [GEO]
- **Petals are not windings / Ptolemy's sky.** Fills: Earth at the pin, Mars on epicycle and
  deferent / moves: retrograde loops, but the Earth-Mars line turns once per orbit; then A at a
  middle R: petals everywhere, count 2. Also 1 + 0.5z⁵ at R = 1 (five loops round 1, winds 0)
  and z + 0.3z⁶ (five curls, winds 1) / proves: count turns round the pin, not petals or
  self-crossings. [ARC, TOP]

**The landscape route (d'Alembert / Argand)**
- **|p| landscape built by the knob (lathe).** Fills: 3D, low camera, height |p|, hue arg p /
  moves: each knob value lifts the pen's distance as a ring above |z| = R; rings stack into the
  surface; crossing flashes become pits; variant: the circle rides on the surface as a ring with
  its lowest point marked, beside it a graph of the ring's lowest height vs R dipping to 0 at
  0.575, 1.415, 1.509 / proves: zeros are pits touching the floor; the surface rises like R^n far
  out so a lowest point exists inside; the drawing's closest approach to the pin is the ring's
  lowest point. Pits 5, saddles at heights 1 (z = 0), 1.760, 1.760, 3.033. [CA, GEO]
- **Argand's tiny spirograph (d'Alembert's little circle).** Fills: zoom to any z₀ with p ≠ 0; its
  tiny drawing: p(z₀ + εe^{iθ}) ≈ p(z₀) + cε^k e^{ikθ}, one big fixed arm plus one tiny arm
  spinning k times / moves: the tiny arm must at some angle point straight back at the pin; mark
  it; step; |p| drops; repeat; walker slides into a zero / proves: no point with p ≠ 0 is a
  bottom; works only because the tiny arm spins. A has |p(0.3)| = 1.272; step −0.05 → 1.188,
  +0.05 → 1.373, +0.05i → 1.268. At z₀ = 0 (saddle, p ≈ 1 + 3h²) the arm spins twice: two
  downhill directions ±i, pointing at the zeros ±0.575i; |p(0.1i)| = 0.97. Argand's proof is the
  spirograph again at a tiny scale. [CA, TW, GEO, ARC]
- **Flooding the landscape.** Fills: top-down phase colour, contour |p| = c as a glowing
  shoreline / moves: water rises; n ovals at the zeros grow and merge at passes: ±0.575i pair at
  c = 1 (pass z = 0), next at 1.760 (0.531 ± 0.920i), last at 3.033 (−1.063); then one round
  shoreline / proves: n pits, n − 1 passes, no shoreline born except at a zero. [CA]
- **Newton slide.** Fills: input plane and output pen side by side / moves: dot moves along
  −p/p'; pen slides along a straight ray into the pin, shrinking like e^{−t} (from 0.3 + 0.4i:
  angle change −2·10⁻⁵ rad; p/p₀ = 0.04978 ≈ e^{−3} at t = 3; dot at −0.007 + 0.565i near the
  zero −0.018 + 0.575i) / proves: d'Alembert's direction is computable and ends at a root. [CA]
- **Search by circles.** Fills: the toy with circles centred anywhere / moves: halve the circle,
  keep the half with the count, shrink onto a zero / proves: the counter is a root-finding
  machine needing no formula. [TW]

**Gauss's picture**
- **Gauss's two curves.** Fills: z-plane, Re p = 0 blue, Im p = 0 orange (for z² + 1: hyperbola
  y² − x² = 1 and the axes, crossing at ±i) / moves: start far out: 2n straight rays alternating
  (20 rays every 18° for A, like a sun); zoom in, rays bend and meet at five points that light
  up; then the spirograph circle drawn on top / proves: alternating doors force n crossings;
  z on the circle meets a blue curve exactly when the pen crosses the vertical line through the
  pin; a pen winding n times crosses it 2n times: Gauss's 2n points are the pen's axis
  crossings, the two pictures are one. [GEO, ARC]
- **Gauss's necklace.** Fills: big circle with 2n alternating blue/orange beads / moves: shrink;
  beads meet and pass when the circle passes a root / proves: alternation pattern changes only
  at roots. Exploratory; small-R behaviour needs checking per example. [ARC]

**Failure gallery**
- **e^z, the infinite chain.** Fills: arms 1, R, R²/2, R³/6, ... fading right; drawing
  e^{R cos t}e^{iR sin t}, a teardrop / moves: longest arm runs down the chain (index 4 at R = 5,
  9 at 10, 19 at 20); never wraps (pen angle R sin t; 0 loops at every R); truncate at N: N zeros
  appear, ring running off screen (N = 10: 3.6-6.6; 20: 6.5-14.2; 40: 12.1-30.8, ~0.3N-0.8N) /
  proves: the proof needs a last, fastest arm. [CA, TW, GEO, ARC]
- **d'Alembert's gap: the valley that runs away.** Fills: |e^z| (a ramp e^x falling forever left)
  beside |z² + 1| (bowl, two pits) / moves: a walker on the ramp always finds a lower step,
  never arrives / proves: "always lower" isn't enough; the lowest point must exist; polynomials
  have it because the top arm wins far out. [ARC]
- **Backwards-arm machine.** Fills: one arm glows a warning colour, spins clockwise (z̄) / moves:
  C = z³ − 3z̄: −1 small, +3 large, one jump at R = √3 where four zeros cross, plus the zero at 0:
  five zeros from "degree 3"; z² + 2z̄³ goes to −3; z̄ alone winds −1 / proves: existence still
  needs the count to change, but counting needs every arm forward. [TOP, CA]
- **Other failures**: z·z̄ + 1 (arm grows like R² but never turns: 0 loops, never zero); sin z
  (1, 3, 5, 7 at R = 1, 4, 7, 10: jumps forever, no final count). [CA]
- **Every gear outside.** Fills: classic toy (wheel inside ring) beside polynomial toy (wheels
  outside) / moves: inside wheel's pen arm turns backwards; its hypotrochoid winds negative when
  that arm is longest / proves: backwards arms → negative counts; polynomial count only climbs.
  [GEO, TW, ARC]

**History pictures** [ARC]
- **Bombelli's pen.** z³ − 15z − 4 alone; inset z-plane with three real roots / knob: 0 → 1 at
  0.268, → 2 at 3.732, → 3 at 4 (roots 4, −2 ± √3) / a real cubic reached only through √−121 is
  counted cleanly; single jumps with real coefficients because roots are real, different sizes.
- **Cardano's rectangle becomes two arrows.** Rectangle with sides adding to 10 stalls at area
  25, target 40 dashed / number line sprouts a vertical axis; 5 ± √15 i add to 10, multiply to
  √40·√40 = 40 / the impossible answers work as arrows.
- **Guilloché watch face.** Engraved interlaced loops (geometric chuck, rose engine; details
  unverified) / camera pulls back, a chain of arms grows out of the line, relabels a₀, a₁z, ... /
  old craftsmen drew polynomials. (Opening, or move into the toy.)
- **The isograph** (unverified). Drafting table, gears at speeds 1..10, crank labelled R /
  engineer cranks until the pen passes the pin, reads R and angle / the knob argument is an
  algorithm run in brass.
- **Tusi couple.** Small circle rolling inside one twice its size, rim point on a straight line /
  redrawn as e^{it} + e^{−it} = 2 cos t / Euler as a machine; a gear inside a ring = backwards
  arm; where the toy and the theorem part.
- **Leibniz's x⁴ + 1: four at once.** Two arms / 0 below R = 1, pen touches four times at R = 1,
  4 above; roots at 45°, 135°, 225°, 315° pair into z² ± √2z + 1 / quadruple jump; real factors of
  degree 1 and 2.
- **Harmonograph / Lissajous.** Two pendulums steer a pen (2:1 figure-eight; dates unverified) /
  swap for spinning arms; x becomes a waveform of harmonics / finite Fourier series.
- **Plane rising out of the line.** Multiply by −1 = half turn, by i = stop halfway; Gauss's
  "direct, inverse, lateral" units (1831, unverified) / i is a quarter turn.
- **Kempe's linkage signs its name, then grows its arms.** Rods trace a word (Kempe 1876;
  "sign your name" gloss unverified) / rods simplify to our chain, then stretch as |a_k|R^k /
  exactly what is idealised.
- **No formula, still 5.** Cardano's radical tree grows for 3, sprawls for 4, crumbles for 5;
  beside it x⁵ − x − 1 loops 0 at R = 0.5, 5 at 1.5 / existence ≠ formula.
- **Girard's hidden roots.** Real graph of A crosses once (−1.509), tilts back into the |p|
  landscape; pits open off-axis at 0.575 and 1.415 / the "impossible" roots were off the line.

**Monster ending picture**
- **The 100-arm toy.** Fills: dense spirograph, 101 random complex arms, R ruler / moves: nothing,
  nothing, then near R = 1 a storm of crossings racing to 100 / proves: n jumps even for a
  monster; bonus: random roots hug the unit circle (seed 1: 93% in 0.9-1.1, median 1.003).
  Degree-50 version. [CA, GEO]

## 4. Ways of seeing

**The loop count (winding number) is a whole number**
- Needle turns; thread wraps; shadow laps on a round wall; signed tripwire crossings; floors on
  the spiral ramp / odometer ending on a whole turn; colour cycles; coils the lasso snaps to;
  average angular speed (a pitch); pointing arrows adding (after the theorem). [TOP, TW, CA]
- Region label; latitude on a sphere; sheets of the folded tapestry; spokes crossed in the
  input plane; in a winning window, the winning arm's exponent. [GEO]
- Physical: rubber band on a nail; dog's leash on a lamppost; hose round a tree; yo-yo string
  on a finger; old phone cord round a post; tetherball; cable on a reel. [TOP, CA]

**It can only change when the curve touches the pin**
- Rubber band lifted over the nail; leash wraps ignore wandering, only crossing the post counts.
  [CA, TOP, TW]
- Colour reading: a whole number that changes a little doesn't change. [CA]
- Odometer: nudge R, reading moves a little but must be a multiple of 2π; escape only when the
  angle is undefined (pen on pin); the lamp can't shadow a bead sitting on it; the car can't
  slide between floors. [CA, TOP]
- Flagpole piercings of the sleeve. [TOP]
- 1-D cousin: a continuous function from negative to positive crosses zero (IVT; odd-degree
  real polynomials have a real root); the same idea one dimension up. [CA, TW, ARC]
- Staircase flat except at zeros; knob with curve sliding over the pin. [TW]

**Big circle → n loops (biggest arm wins)**
- Dog on a leash / leash disk; horse and cart round a tree; Moon round Earth round Sun (Moon
  winds round the Sun once a year because its leash to Earth is shorter). [CA, TOP, TW]
- Zoom out: p looks like z^n with fuzz, and z^n winds n times literally. [CA]
- Bars of arm length side by side; log race (steepest line eventually on top); the sharp
  threshold at 1.509 (arms close into a triangle). [TW]
- Hearing: pen phase rate averages n × lap rate. Landscape far away: a bowl whose phase spins n
  times round its rim. [CA]

**Zeros are where the pen touches the pin**
- Two planes; domain-colour meeting points; flagpole piercings; Gauss's curves crossing (pen on
  both axes through the pin at once). [TOP, CA, GEO]

**No false bottoms (d'Alembert)**
- The tiny spinning arm at the tip of a big arm always points backwards at some moment; flooding
  (every lake born at a zero); a marble rolls to the floor (can balance on a pass, a nudge
  sends it down). Contrast |z|² + 1: false bottom at height 1 because the arm there doesn't
  spin. e^z: always lower, never arrives. [CA, ARC]

**Exactly n, not just one**
- Jumps 0 → n sum to n; factor arrows; divide out (z − r) and repeat (long division on the
  viewer's list); n pits / n colour wheels; Gauss's 2n alternating points; Girard's guess as a
  count. [CA, TW, ARC]

**Count goes up, never down**
- Zoom into the crossing (windscreen wiper); staircase only rising; backwards arm as the
  exception. 600 random complex quintics at three radii: 0 negative windings. [TOP, TW]

**Conjugate pairs**
- The fold; two touches per lap; x² + 1 as a circle of radius R² round 1 drawn twice touching
  at t = π/2, 3π/2 when R = 1; staircase +2, +2, +1 (the real zero is its own twin); pairs
  multiply to real quadratics z² − 2Re(w)z + |w|². [TW, ARC, CA]

**Each zero is worth one loop**
- Pointing arrows; golden cubic's single steps; (z − 1)² jumps 0 → 2 with one root; the five
  radii multiply to |a₀/a₅| = 1 (0.5751² · 1.4154² · 1.5094 = 1.000): all five found. [TW]

**Why the plane**
- On a line odd degrees cross zero but even ones dodge; Euler's and Laplace's algebraic proofs
  lean on that odd-degree fact plus the quadratic formula. In the plane the pen has a direction
  to go round in, which can't be undone without a hit. [ARC]

**What polynomials have that others don't**
- A last, fastest arm (vs e^z); all arms forward (vs z̄, z·z̄); top arm eventually longest. [CA]

**Curls as heading turns** (cusps where the pen stops). [GEO]

## 5. The math

### Named results (a few, each earned by a picture)
- **Fundamental theorem of algebra**: degree n ⇒ n complex zeros counted with repeats. Gauss's
  1799 form: real factors of degree 1 and 2. [all]
- **Winding number / loops**: turns of the needle round the pin, anticlockwise; symbol only
  after it is the needle (w = 0, w = 5). [CA, TOP, TW]
- **Loops can't creep / can't change without crossing**: if the curve never passes through 0 as R
  goes R₁ → R₂, w(R₁) = w(R₂). Spoken, no epsilon; say in half a line that the formal version is
  left out. [TOP, TW]
- **Dog-walking lemma (Rouché, unnamed or named once)**: if |dog − walker| < |walker − post|
  always, same winding. Applied with the triangle inequality from tip-to-tail arrows:
  |a_{n−1}R^{n−1} + ... + a₀| ≤ Σ|a_k|R^k < |a_n|R^n for big R. [CA, TOP, TW, GEO]
- **Ledger line**: w(small) = 0, w(big) = n ⇒ p(z₀) = 0 somewhere. [TOP]
- **Factor theorem (callback)**: p(r) = 0 ⇒ p = (z − r)q(z), q one degree lower: from one zero to
  n. [TW, CA, ARC]
- **Conjugate pairs**: real coefficients ⇒ p(z̄) = conj p(z) ⇒ mirror pairs. [TW, CA, ARC]
- **Zero counter (argument principle in winding form)**: w(R) = zeros inside |z| < R. Name
  "argument principle" once as a label at most; "the proof of one-step-per-zero uses calculus
  we skip; here is the picture." Trap: explaining it with p = a_n∏(z − r_j) assumes the theorem;
  use only after R4. [CA, TOP, TW, GEO]
- **d'Alembert's lemma / minimum modulus**: p(z₀ + h) = p(z₀) + ch^k + ...; choose θ so ch^k
  points back at the pin (Euler: h = re^{iθ} turns ch^k by kθ). Needs "|p| has a lowest point
  on a big disk" (one sentence: a smooth landscape over a closed disk has a lowest spot), the
  step d'Alembert was criticised for. [CA, TW, GEO, ARC]
- **Gauss 1799 crossing curves**: Re p = 0 and Im p = 0 leave by 2n alternating doors (A: 0°,
  36°, ... and 18°, 54°, ...) and must cross n times. His gap (a curve entering a disk must
  leave) filled by Ostrowski 1920. [GEO, ARC]
- **Heading count**: turns of the pen's heading = turns of i·z·p'(z) = 1 + critical points
  inside (A: 2 then 5, change at R = 1.0627). [GEO]
- **Gauss–Lucas**: critical points lie in the convex hull of the zeros. [GEO]
- **Ink area with multiplicity**: π Σ k|a_k|²R^{2k} (23π = 72.26 at R = 1, matches shoelace to 9
  digits). **Parseval**: mean |p|² round the lap = Σ|a_k|²R^{2k} = 11 at R = 1. [GEO]
- **Symmetry rules**: real coefficients ⇒ mirror; all non-constant exponents ≡ m mod k ⇒ k-fold
  turn about a₀. [GEO]
- **Cauchy's bound** (optional): all zeros in |z| < 1 + max|a_k/a_n| = 4 for A; leash bound
  1.509 sharper. [CA, TW]
- **Stereographic latitude**: R = tan(θ/2), θ from the south pole; equator R = 1. [GEO]
- **Abel–Ruffini** (1824; existence vs formula); **IVT** (Bolzano 1817). [ARC]
- For the person only: **Liouville** (no zero ⇒ 1/p bounded entire ⇒ constant) and the **line
  integral** (1/2πi)∮p'/p dz = zeros inside: the integral they did is the loop counter adding
  up the turning of the pin-to-pen arrow; a quiet written callback "if you've met contour
  integrals". Four routes, one mountain. [TW, CA]
- History of the routes: d'Alembert 1746 (gap), Euler/Lagrange/Laplace algebraic (assumed roots
  exist somewhere), Gauss 1799, Argand 1806/1814 (unverified which holds the full proof)
  minimum-modulus, Cauchy 1821 textbook, Gauss's 1849 fourth proof with complex coefficients
  (unverified details). [ARC, CA]

### Three-sentence proof (what the ledger reassembles to) [TW]
1. Tiny circle: the fixed arm is longer than all others together → 0 loops.
2. Huge circle: the fastest arm is longer than all others together → n loops.
3. Turning R up, the count changes only when the curve passes the pin, i.e. p(z) = 0. So a zero
   exists; divide it out and repeat: n zeros.

### Bridges, in order (introduce, then use) [TW]
arrows (known) → z = Re^{it} with Euler beside it → z^k = R^k e^{ikt} (new piece: length R^k;
z, z², z³ side by side for one lap) → coefficient sets length and starting angle → chain tip to
tail, p(Re^{it}) = Σa_kR^ke^{ikt} (a finite Fourier series) → thread → name "winding number" →
the two ends → the knob → pairs → theorem → pointing arrows.
Equation inventory (~one a minute): z = Re^{it}; z^k = R^k e^{ikt}; p(Re^{it}) = Σ a_k R^k e^{ikt};
243 > 27 + 1; loops change only where p(z) = 0; p(z̄) = conj p(z); p(z) = (z − r)q(z);
loops(R) = #{zeros with |z| < R}.

### Worked numbers (all lenses checked with NumPy unless flagged)
- **A zeros**: radius 0.5751 ×2 (−0.018 ± 0.575i), 1.4154 ×2 (0.773 ± 1.186i), 1.5094 (−1.509,
  real). Radii multiply to 1.000 = |a₀/a₅|. [all]
- **A loop counts**: 0, 0, 2, 2, 2, 2, 4, 5, 5, 5 at R = 0.3, 0.5, 0.8, 1.0, 1.1, 1.2, 1.45, 1.6, 2,
  3 (also 2 at 0.6); nondecreasing over 300 R in 0.05-3, values {0, 2, 4, 5}. [CA, TOP, TW, GEO]
- **A arm lengths**: R = 0.3 → (1, 0.27, 0.0024); R = 1 → (1, 3, 1); R = 3 → (1, 27, 243). [CA]
- **A leash bounds**: no zeros below 0.561 (1 = R⁵ + 3R²), all inside 1.5094 (R⁵ = 3R² + 1, tight,
  the real root). 3z² arm window 0.599 < R < 1.348 (count 2); amber rings 0.561-0.599 and
  1.348-1.509. At R = 0.8: 1.92 > 1.33 → 2; at R = 2: 32 > 13 → 5. [CA, TOP, TW, GEO]
- **Arm crossovers**: 3R² = 1 at 0.577; R⁵ = 3R² at 1.442. [TW, GEO]
- **A big/small circle**: R = 3 walker 243, leash ≤ 28, drawing 215 to 271 from the pin, curve
  length ~7,600; R = 0.3 walker 1, leash ≤ 0.272. Total needle angle at R = 3: 1800°. [TOP, TW]
- **A near crossing**: needle speed 6.2 (R = 0.5), 112 (0.57), 7577 (0.575), 118 (0.58), 9.3
  (0.65) rad per unit t; min |p| on the circle 0.0003 at R = 0.575. [TOP, TW]
- **A closest approach of drawing to pin**: 0.97, 0.73, 0.25, 0.09 as R rises toward 0.575, up to
  1.75 at R = 1.1, 0.16-0.18 near 1.4-1.5, 19 at R = 2. [GEO]
- **A critical points**: 0 and three at radius (6/5)^{1/3} = 1.0627, 120° apart (−1.063,
  0.531 ± 0.920i); |p| there 1, 1.760, 1.760, 3.033. Cusps at R = 1.063. [CA, GEO]
- **A self-crossings**: 3 small R, 6 after cusps at 1.063, 12 after a self-tangency near 1.413;
  none changes the count. [GEO]
- **A ray crossings at R = 1.2**: 4, signed sum 2. [TW]
- **A d'Alembert**: |p(0.3)| = 1.272; −0.05 → 1.188; +0.05 → 1.373; +0.05i → 1.268; p(0.1i) =
  1 − 0.03 + 0.00001i, |p| = 0.97. [CA, TW]
- **A Newton slide** from 0.3 + 0.4i: see picture. [CA]
- **A pen phase speed** averaged on R = 3 = 5 × lap rate. [CA]
- **A Gauss doors**: R = 10: Im p = 0 at 0°, 36°, ...; Re p = 0 at 18°, 54°, ...; on R = 3, 10 and
  10 sign changes; z² + 1 on R = 5: 4 and 4. [GEO, ARC]
- **A sphere latitudes**: zeros at 59.8°, 109.5°, 112.9°; cusps at 93.5°. [GEO]
- **A area / Parseval at R = 1**: 23π = 72.26; mean |p|² = 11. [GEO]
- **A moving pin at R = 3**: pins 0, 2 + i, −5i, 10 all 5. **Region map** z⁵ + 3z² at R = 1.2: w =
  −1, 0.1, 1, 3, 6 → 2, 2, 2, 3, 1. [TOP, GEO]
- **Mirror**: p(z̄) = conj p(z), error 0 to machine precision. [TW, CA]
- **B = (z − 1)(z − 2i)(z + 3) = z³ + (2 − 2i)z² + (−3 − 4i)z + 6i**: radii 1, 2, 3; counts 0, 1, 2,
  3 at 0.5, 1.5, 2.5, 3.5; leash bounds 0.771 < |z| < 4.311 (loose: a guarantee, not a
  detector). [TOP]
- **z³ + 2iz + 1**: single jumps at 0.484, 1.302, 1.586; counts 0, 1, 2, 3 at 0.3, 1.0, 1.45, 2.0;
  top arm wins above φ = 1.618 (R³ = 2R + 1 = (R + 1)(R² − R − 1)). [CA] (re-checked here)
- **Golden cubic z³ + 2z + i**: zeros −i, iφ, −i/φ; radii 0.618, 1, 1.618; counts 0, 1, 2, 3 at 0.5,
  0.8, 1.3, 2; honestly a rotated real cubic (z = iw → −i(w³ − 2w − 1)). [TW] (re-checked here)
- **z³ + 3iz + 2**: radii 0.639, 1.597, 1.959; counts 0, 1, 2, 3 at 0.3, 1, 1.7, 2.5. [TW]
- **z⁵ + 3z² + iz + 1**: radii 0.434, 0.747, 1.354, 1.497, 1.521 (outer three crowd). [TOP]
- **Golden-angle spiral** (complex coefficients, |a₅..a₀| = 1, 0.868, 1.421, 2.043, 1.496, 1.750):
  zeros at radii 0.6, 0.9, 1.2, 1.5, 1.8; counts 0, 1, 2, 3, 4, 5 at 0.3, 0.75, 1.05, 1.35, 1.65,
  2.2. [GEO]
- **(z − 0.5)(z − 2i) = z² − (0.5 + 2i)z + i**: counts 0, 1, 2 at 0.3, 1, 3. [ARC]
- **Bombelli z³ − 15z − 4**: radii 0.268, 3.732, 4; counts 0, 1, 2, 3 at 0.1, 1, 3.9, 5;
  (2 + i)² = 3 + 4i, (3 + 4i)(2 + i) = 2 + 11i. [ARC]
- **Cardano**: (5 + √15i) + (5 − √15i) = 10; product 25 + 15 = 40. [ARC]
- **x⁵ − x − 1**: radii 0.842 ×2, 1.099 ×2, 1.167; 0 at R = 0.5, 5 at 1.5. [ARC] (re-checked)
- **Roots-of-unity-type jumps**: z³ − 1 (0 at 0.9, 3 at 1.1; at R = 1 a circle of radius 1 round
  −1 traversed three times) [TW]; z⁴ + 1 (0 at 0.9, 4 at 1.1) [ARC]; z⁵ + 1 (0 at 0.99, 5 at 1.01)
  [GEO]; z⁶ − 1 (0 at 0.9, 6 at 1.1) [CA].
- **z⁵ + 5z**: critical points on |z| = 1; 4-lobed at 0.9, four curls after 1, count 1 until
  1 → 5 at 5^{1/4} = 1.4953. [GEO]
- **Repeated roots**: (z − 1)² 0 at 0.9, 2 at 1.1 (cardioid, cusp on pin at R = 1) [TW, GEO, ARC];
  (z − 1)²(z + 2): 0, 2, 3 at 0.5, 1.5, 3 [CA].
- **z³ + z**: 1 at R = 0.1, 3 at 2 (small-circle argument needs p(0) ≠ 0). [TW]
- **Petals**: 1 + 0.5z⁵ at R = 1 winds 0; z + 0.3z⁶ at R = 1 winds 1, outer zeros at 1.2723. [TOP]
- **C = z³ − 3z̄**: −1 at R = 0.5, 3 at R = 3; zeros 0 and √3·i^k. [TOP]
- **z² + 2z̄³**: R = 3 gives −3 [CA]; see disagreements for small R.
- **sin z**: 1, 3, 5, 7 at R = 1, 4, 7, 10. **e^z**: 0 at R = 1, 5, 10, 20; truncation zeros as in
  the picture. [CA, TW, GEO, ARC]
- **Random degree 100** (seed 1): 93% of zeros in 0.9 < |z| < 1.1, median 1.003. [CA]
- **Random complex quintics**: 600 at three radii, 0 negative windings. [TW]
- **x² + 1 on |z| = R**: circle radius R² centred at 1, drawn twice; 0 for R < 1, 2 for R > 1. [TW,
  GEO]

### Results the viewer knows, written beside the new ones
- Euler e^{iθ} = cos θ + i sin θ beside z = Re^{it}; z^k = R^k e^{ikt}. [CA, TW]
- z^k turns k times as fast: the z^n arm alone winds n times. [TOP]
- Multiplying rotates and scales (no mirror): why crossings count up; why angles add in the
  factor arrows. [TOP, CA]
- Quadratic formula beside x² + 1 → ±i (both size 1, found at R = 1); d'Alembert's two downhill
  directions at 0 point at ±i; conjugate pairs. [CA, TOP, TW]
- Triangle inequality from tip-to-tail arrows: the leash bound. [TOP]
- ODE characteristic polynomial: n roots → n solutions e^{rt} (repeated → te^{rt}). [CA, TOP, TW]
- det(A − λI) of degree n → eigenvalue over ℂ; 90° rotation's are ±i; every complex matrix can be
  triangularised. [CA, TOP, TW]
- Fourier series Σc_ke^{ikt} with c_k = a_kR^k, only non-negative k. [TW, CA]
- IVT / odd-degree real polynomials have a real root (sign change). [CA, TW, ARC]
- Polynomial long division. [CA, TW]

## 6. Cases

| Case | What it adds | Lenses |
|---|---|---|
| z⁵ + 3z² + 1 (A) | house case; pair, pair, single (0, 2, 4, 5) | all |
| x² + 1 / z² + 1 | founding case; one double jump at R = 1; d'Alembert saddle at 0; simplest drawing | CA, TOP, TW, GEO, ARC |
| a + bz (one arm) | circle of radius \|b\|R round a; loops once when it passes −a/b; proof in miniature | TW |
| zⁿ alone | one arm wound n times; all zeros at the pin; jump 0 → n at R = 0⁺; knob does nothing | CA, TOP, ARC |
| B = (z − 1)(z − 2i)(z + 3) | clean single steps at whole-number radii 1, 2, 3 | TOP |
| z³ + 2iz + 1 | single jumps, simple coefficients, φ aside | CA |
| golden cubic z³ + 2z + i | single steps at 1/φ, 1, φ (a rotated real cubic) | TW |
| z³ + 3iz + 2 | less tidy complex single steps | TW |
| golden-angle spiral (degree 5) | one step at a time 0 → 5 | GEO |
| (z − 0.5)(z − 2i) | clean single jumps, complex coefficients | ARC |
| z² − 3z + 2 = (z − 1)(z − 2) | real coefficients, real zeros: single jumps 0, 1, 2 (only off-axis zeros pair) | TW |
| Bombelli z³ − 15z − 4 | real roots, single jumps; the cubic that forced complex numbers | ARC |
| z³ − 1, z⁴ + 1, z⁵ + 1, z⁶ − 1 | all zeros on one circle: triple / quadruple / five / six jump at once | TW, ARC, GEO, CA |
| (z − 1)², (z − 1)²(z + 2) | repeated root jumps by two without symmetry; cardioid kissing the pin | TW, GEO, ARC, CA |
| z³ + z | zero at the centre: 1 loop on the tiniest circle; needs p(0) ≠ 0 | TW |
| z⁵ + 5z | curls without count change; four zeros cross at once | GEO |
| 1 + 0.5z⁵, z + 0.3z⁶ | petals are not windings | TOP |
| x⁵ − x − 1 | no formula, still 5 | ARC |
| constant | no spinning arm; nothing to prove; why n ≥ 1 | TOP |
| moving the pin (w ≠ 0); z² with pin at w | every value hit n times; solving z² = w is "is w inside?" | TOP, GEO |
| R exactly on a zero radius | count undefined; the knob must not stop there | TOP |
| e^z and truncations | no last arm; zeros flee | CA, TW, GEO, ARC |
| z̄, z·z̄ + 1, z² + 2z̄³, C = z³ − 3z̄ | non-polynomials: backwards / non-spinning arms | CA, TOP, TW |
| sin z | jumps forever | CA |
| real inner-ring Spirograph | backwards arm; not a polynomial | GEO, ARC, TW |
| random degree 100 / 50 | monster; roots hug the unit circle | CA, GEO |

## 7. Connections

- **Fourier / epicycles**: finite Fourier series with only non-negative frequencies; the knob
  multiplies harmonic k by R^k (a "tilt" EQ); winding n = top harmonic winning; winding of the
  analytic signal. [CA, TOP, TW, GEO, ARC]
- **ODEs**: constant-coefficient linear ODEs solve as sums of e^{rt} because of this; a damped
  oscillator's two roots are two pits. [CA, TOP, TW]
- **Linear algebra**: eigenvalues exist over ℂ; rotation matrices' x² + 1; triangularisation;
  eigenvalues move continuously as a matrix changes (zeros sliding in the two-planes picture).
  [CA, TOP, TW]
- **Nyquist stability criterion** (the person's EE route): the Nyquist plot is this drawing,
  walked up the imaginary axis, pin at −1; encirclements count unstable zeros of 1 + G; an
  amplifier squeals (Nyquist, Bell Labs 1932). **Root locus** (Evans 1948): roots moving as a gain
  knob turns; here the circle moves and the zeros stay. [CA, TOP, TW, GEO, ARC]
- **Newton's method / Newton fractals / root-finding**. [CA, GEO]
- **Gauss 1799** (Re p = 0 and Im p = 0 crossing = pen on both axes at once); d'Alembert 1746;
  Argand; Cauchy; Ostrowski 1920. [CA, TW, GEO, ARC]
- **Topology**: degree of a map; homotopy; fundamental group of the punctured plane is ℤ (unnamed;
  the lasso picture is it); covering spaces (the ramp); Brouwer fixed point; hairy ball;
  argument principle; Rouché in costume. [TOP, GEO]
- **Domain colouring** (spokes = one hue). [TOP, GEO]
- **Tropical / Newton polygon**: log arm lengths are straight lines; top slope = count; corners
  estimate zero radii. [TW, GEO]
- **Stereographic projection / Riemann sphere**. [GEO]
- **Ptolemy's epicycles**, retrograde loops (curls, not turns round the Sun); Moon round Earth
  round Sun. [GEO, ARC, TOP]
- **Physical**: dog and lamppost; rubber band; tetherball; cable on a reel. [TOP]
- **Coffee-cup cardioid** = (z − 1)²'s drawing (a gag, different reason). [GEO]
- **Machines**: guilloché / geometric chuck; Spirograph (Denys Fisher 1965; Kenner US ~1966-67,
  unverified; epitrochoid = wheel outside, both arms forward; hypotrochoid = inside, one arm
  backward; tooth counts not 1:2:3 so curves close after many laps); Wondergraph 1908 catalogue,
  Abdank-Abakanowicz ~1900 (both unverified); Kempe 1876; Peaucellier 1864; Tusi couple; Kelvin's
  tide predictors (1870s, approximate); Bell Labs isograph (unverified). [ARC]
- **Hamilton's quaternions** (1843): looking for bigger numbers; for polynomials the plane suffices.
  x² + 1 has infinitely many quaternion roots; "arms rotate in one plane" keeps the count exact
  (probably left out). [ARC, CA]
- **Abel–Ruffini / Galois**: existence vs formula. **Bolzano's IVT** (1817). [ARC, TW]

## 8. Things to hear

- **Arms as harmonics**: play the pen's x (or both, stereo: x left, y right) with one lap at
  ~110 Hz; arm k = k-th harmonic, loudness |a_k|R^k; the knob is a timbre sweep from DC drone /
  near-silence through the octave to the bright 5th harmonic (550 Hz). [CA, TW, GEO, ARC]
- **Winding as pitch**: an oscillator whose phase follows arg p (I/Q tone) sounds at (loops) ×
  (lap rate); A: silence, 2f₀, 4f₀, 5f₀; B steps f₀, 2f₀, 3f₀ (octave, then a fifth); each crossing
  is a gear shift. Needs a listening test: perceived pitch may not follow the average. [CA, TOP,
  TW, GEO, ARC]
- **Chime / bell / click at every crossing**: A rings click-click, click-click, click (pairs
  audible as twins); five in all; a double bell for a conjugate pair. [CA, TW, ARC]
- **Zip / whoosh at the pin**: needle speed spikes (thousands of times) near a crossing; a chirp
  marks each zero. [TOP, TW]
- **Ray clicks / tally / Geiger counter**: click each crossing of the tripwire, high +1, low −1;
  big R five even clicks per lap, the step from 2 to 4 clicks per lap audible; knitting row-counter
  tick per wrap. [TOP, TW, GEO]
- **|p| as loudness / falling pitch**: near-miss dips toward silence, a hit is true silence then a
  chime; ring's lowest height as pitch dropping to silence at each zero. [CA, GEO]
- **Newton glissando**: constant pitch (angle fixed), loudness decaying like e^{−t}. [CA]
- **Cusp ding**: a soft ding when the pen stops dead, distinct from the pin bell. [GEO]
- **Rubber band twang** when the lasso snaps into n coils, pitch set by n. [TOP]
- **Knob ratchet** / **toy gear teeth** clicking (a tick per tooth, bigger tick per lap): steady
  turning while the count changes only at a few clicks; playful bed for the opening. [TW, ARC]
- **Lissajous tuning forks**: sound and drawing one instrument. [ARC]
- **Nyquist's squeal**: one-line aside. [ARC]

## 9. Transitions

- **Spirograph → needle**: pin appears, sprouts a needle following the pen. [TOP]
- **Needle → ramp**: the needle tip's trail lifts into a helix; returning, it squashes flat. [TOP]
- **Spirograph → dog walk**: the biggest arm thickens into the walker; the others fold into one
  stretchy leash. [TOP, CA]
- **Dog walk → failure**: keep the leash, swap in e^z: no last walker, the leash never settles.
  [CA]
- **Curve → lasso**: at R = 3 the trail relaxes into five circles, revealed as z⁵ alone. [TOP]
- **Rubber band in the hand → glowing trail** of the same shape. [TOP]
- **Knob → sleeve**: each frame leaves a ghost; ghosts rise into 3D and fuse; the staircase graph
  tips up as the height axis. [TOP]
- **Knob → tapestry**: trails left behind become the tapestry of all drawings. [GEO]
- **Stack of drawings slides sideways into the staircase**, which shrinks into the ledger. [TW]
- **Image ↔ domain plane**: corner z-disk swells and overlays; camera slides sideways to the
  z-plane; the pin-touch becomes a zero marker on the faint input circle. [TOP, TW, GEO, ARC]
- **Spirograph → landscape (lathe)**: lift the pen's distance as height above the input circle;
  rings stack into |p|; or the landscape rises out of the z-plane and the circle rides on it.
  [CA, GEO]
- **Spirograph → phase plane**: colour the trail by angle, unwrap it onto the input circle, sweep
  R, the plane fills with colour; or domain colouring fades in under the circle. [CA, TOP]
- **Crossing → tiny circle**: freeze at a crossing, zoom into the input point, circle shrinks to a
  tiny circle (d'Alembert). **Tiny circle → big circle**: Argand's circle round z₀ grows into the
  knob's circle round the origin. [CA, ARC]
- **Landscape → flooding**: tilt top-down, turn on water. [CA]
- **Factor arrows → pen**: arrows from zeros merge by multiplication (angles add, lengths
  multiply) into the one pen arrow. [CA]
- **Plane → sphere**: the flat plane curls into a sphere; the knob becomes a latitude. [GEO]
- **Bars → log race**: arm-length bars tip onto log axes / arms swing down onto their lines. [TW,
  GEO]
- **Gauss zoom**: far out a sun of 20 rays, then back in. **Domain ↔ drawing**: Gauss's curves left,
  spirograph right; touching a blue curve = pen touching the vertical axis; halves slide into
  one. [GEO, ARC]
- **Pin dragged off** to become any w; region map fills in. [GEO]
- **Fold and unfold** along the axis: introduces pairs. [TW]
- **x² + 1 (two arms) → A (three arms)**: an arm added on the same stage. [TW]
- **Log zoom camera**: pulls back as R grows; scale number carries the honesty. [TW]
- **Watch dial → arms**: zoom into guilloché till one line remains; arms grow out of it. [ARC]
- **Rectangle → plane**: Cardano's stalled rectangle flattens to the number line, which sprouts a
  vertical axis; that plane is the stage. [ARC]
- **Ptolemy's Earth → the pin**: sky loops shrink into petals. [ARC]
- **Real graph tilting into the plane**: y = p(x) becomes the real-axis slice of |p|; pits appear
  beside it. [ARC]
- **Formula tree crumbling → pen still drawing**. [ARC]
- **Kempe rods → stretching arms**. [ARC]

## 10. Endings

- **The ledger reassembled**: three sentences with their two numbers and the word "so"; loop
  count = zeros inside; ODE and eigenvalue callbacks written beside. [CA, TW, TOP]
- **The staircase complete + sleeve**: each riser labelled with its root; the sleeve's pierce
  points glowing, orbiting. "Every polynomial, n roots, and we never solved one." [TOP]
- **The lasso**: a chaotic trail pulled tight into n coils beside the ledger. [TOP]
- **The moving pin**: the pin wanders over a big spirograph that always reads n: every number is
  hit n times; the polynomial wraps the plane. [TOP]
- **The noose on the sphere**, wound five times round the north pole, its five south-pole slides
  lit. [GEO]
- **Gauss's curves crossing at the zeros** with the spirograph circle drawn through them. [GEO]
- **The tapestry folded five times over the centre.** [GEO]
- **The arm-race chart** with its two amber rings and the zeros inside. [GEO]
- **The monster**: 100 (or 50) arms, dense rosette, counter ticking to 100, almost all near R = 1.
  [CA, GEO]
- **Run the knob backwards**: five chimes in reverse as the net closes round the pits; land on the
  five pits glowing in the phase plane. [CA]
- **"i finished the job" / the last invention**: back to x² + 1 = 0; its toy loops 0, jumps 2 at
  R = 1, 2 forever; one number was enough; nothing left outside the plane. [CA, ARC]
- **Failure gallery as epilogue**: e^z's zeros fleeing over the horizon, its longest arm running
  down the chain; the backwards z̄ arm: what it takes to be a polynomial. [CA, TW, GEO]
- **Downhill to the roots / Newton basins**: drop marbles all over, each rolls into one of n pits;
  colour by pit: fractal basin boundary, the beauty-later payoff in the prism look. [CA]
- **Four routes, one mountain**: spirograph, d'Alembert's marble, Liouville, line integral as one
  line each, last two "if you've seen complex analysis". [TW]
- **The family portrait**: Bombelli (why complex numbers), Gauss's curves (axis crossings),
  Argand's tiny circle (downhill), the knob (counting): four proofs, one toy. [ARC]
- **Gauss's return** (1849, unverified): returning to the opening with new eyes. [ARC]
- **The machine was real**: the isograph (if verified). [ARC]
- **Back to the ODE**: each pin touch is one e^{rt} of an equation they solved last term. [TW]
- **Search by circles**: catching a quintic's zeros one circle at a time. [TW]
- **Draw your own**: a viewer-picked polynomial, its staircase, total always the degree. [TW]
- **Back to the opening toy**: "how many times round the pin?" depends on the knob, and where it
  changes are the roots. [TOP]
- **The squeal**: the same count decides whether an amplifier is stable. [ARC]
- **The toy handed back / which toy could prove it**: real Spirograph with fixed gears and
  backward wheel beside the outside-gear polynomial toy; the toy draws one slice of the sleeve,
  the theorem lives in all slices at once. [TOP, GEO, ARC]
- **The backwards arm as a closing question**: why must the arms spin forwards? [TOP]

## 11. Where the spirograph look breaks

- **No radius knob in the real toy**: arm lengths |a_k|R^k all change with R, each by a different
  power (z⁵ like R⁵, 3z² like R²); an idealised linkage of telescoping arms; the knob is a zoom
  that grows each arm differently. [all]
- **Arm count**: a real Spirograph has two gears; our chain has n + 1 arms. [GEO]
- **The gear ratios are honest**: arm k turns exactly k times per lap, whole-number ratios, closing
  in one lap; the real toy's tooth counts are not 1:2:3 and close only after many laps. [TW, ARC]
- **The toy's wheel rolls inside the ring and spins backwards** (hypotrochoid (R−r)e^{it} +
  d·e^{−i(R−r)t/r}); a polynomial never has a backward arm; a backward arm is what would make
  loops negative. Epitrochoids (wheel outside) are the polynomial-type curves. Tusi couple shows
  it. A good break. [TW, GEO, ARC, TOP]
- **Complex coefficients**: arm k starts at angle arg a_k, not upright; a real toy can't
  phase-shift gears freely (a linkage can). [CA, TOP]
- **The toy has no pin**: the pin is our addition, and it is where the whole story happens. [TOP]
- **Visible curls and self-crossings mislead**: they change at events that are not zeros (cusps at
  1.063, self-tangency near 1.413); only turns round the pin count. [GEO, TOP, ARC]
- **The landscape / d'Alembert part is not a spirograph at all**: it reuses the toy only for the
  tiny-circle picture. Honest bridge: "the same toy, on a tiny circle." [CA]
- **Input and output on one plane is a convention**, said once. [TW]
- **Kempe's real linkages have fixed rods**; the proof needs arms growing like R^k: show exactly
  what is idealised. [ARC]
- **The toy draws one slice**; the theorem is all slices at once (sleeve). [TOP]

---

## The 6 strongest ideas from this group

1. **The knob sweep with the staircase and two planes** [CA, TOP, TW, GEO]: the whole proof as
   one film on the vehicle itself; the pen-on-pin flash in the same frame as the circle crossing
   a zero makes "root" visible without solving anything.
2. **Dog on a leash, both ends, with the tight 1.509 bound** [CA, TOP, TW]: turns the two
   boundary claims into arithmetic the viewer can check (243 > 28, 1 > 0.27), and the closed
   triangle at z = −1.509 is a free "that's not a coincidence" delight.
3. **Needle / thread at the pin, then the tripwire** [TOP, TW, GEO]: introduces the winding
   number as a thing before its name, kills the petal-counting misconception, and the ray
   crossings are Gauss's curves, so it links forward.
4. **Argand's tiny spirograph** [CA, TW, GEO, ARC]: a second, independent proof that is the same
   toy at a tiny scale; gives the person's other route a home and has the lovely ±i downhill
   directions at z = 0.
5. **The failure gallery, led by e^z's infinite chain and the backwards arm** [CA, TOP, TW, GEO,
   ARC]: shows why "polynomial" matters in the spirograph's own language (no last arm; an arm
   spinning the wrong way), and the backward arm is exactly where the real toy breaks.
6. **The fold / mirror pairs turning the brief's double-jump problem into a beat** [CA, TW, GEO,
   ARC]: the drawing's symmetry explains the jump of two, and swapping to complex coefficients
   gives single steps; makes a correction into content.

## Numbers that disagree (or need a flag)

- **z² + 2z̄³ at R = 0.5**: [CA] gives winding 0. Re-checked: at R = 0.5 the two arms are equal
  (0.25 each) and the curve passes through the pin (min |p| ~1e−16), so the count is undefined
  there; small R gives **2** (R = 0.3), and from R = 0.7 on **−3**. Use −3 / 2, not 0.
- **e^z's longest arm**: [TW] says index 4 at R = 5, 9 at 10, 19 at 20. R^k/k! ties exactly at
  k = R − 1 and k = R for whole-number R (4 and 5, 9 and 10, 19 and 20). Not wrong, but a tie.
- **Two different "golden cubics"**: [CA] z³ + 2iz + 1 (zeros 0.484, 1.302, 1.586; φ is only the
  leash bound, not a zero radius) vs [TW] z³ + 2z + i (zeros exactly 1/φ, 1, φ; leash bound tight).
  Both correct; pick one name.
- **"Average radius 1.446"** [TW] vs **"geometric mean 1.446"** [GEO] of the three outer zeros:
  geometric mean 1.4456, arithmetic mean 1.4467; both round near 1.446, but the label differs.
- **Where the outer leash bound sits relative to the 3z² window**: [CA, TOP, TW] give only the two
  ends (0.561, 1.509); [GEO] adds the middle window 0.599-1.348. Not a disagreement, but [TW]'s
  "no arm dominates between 1.415 and 1.509" is narrower than [GEO]'s amber ring 1.348-1.509.
- **e^z truncation zero spread**: degree 40 at 12.1-30.8 [CA, GEO] = 0.30N-0.77N; [GEO]'s
  destinations round it to "0.3N to 0.8N". Consistent; rounding only.
- **(z − 1)²'s look**: [GEO] "cardioid with cusp on the pin" vs [ARC] "the pen grazes the pin and
  turns back". Same event, different description; the cusp is the accurate one.
- **Gauss's necklace at small R** [ARC]: flagged by the archivist as unchecked.
- Unverified history flags carried: isograph (name, 1937), Leibniz x⁴ + 1, Girard's and Cardano's
  wording, Gauss 1831 "lateral", Gauss 1849, Argand 1806 vs 1814, Spirograph toy-fair/Kenner
  dates, geometric chuck, Wondergraph, Lissajous/Blackburn dates, x⁵ − x − 1 unsolvable by radicals.
