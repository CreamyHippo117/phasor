# Round one: probabilist ("what does a random one look like?")

The vehicle stays the spirograph: a chain of arms, arm k has length |a_k| R^k and turns k
times per lap, the pen draws p(Re^{it}), the loop count round the pin counts the zeros inside
the circle |z| = R. My lens asks what happens when the arm lengths and starting angles are
drawn at random: a shaken box of gears, a thousand spirographs at once, a typical one against
an extreme one.

All numbers below were simulated with NumPy (scripts `sim1.py` to `sim6.py` in my scratchpad;
the key ones are listed in "Checked numbers" at the end). "Random" means, unless said
otherwise, **Kac**: every coefficient an independent complex Gaussian (random length, uniformly
random starting angle, all arms the same size on average).

---

## Opening questions

1. Shake a box of gears and build a random spirograph with 20 arms. Turn the radius knob from
   0 to 2. When do the 20 loops arrive? (Predict: steadily, one every 0.1? Answer: in a burst.
   One sample: 0 loops at R = 0.7, 5 at 0.9, 13 at 1.0, 19 at 1.1.)
2. If every arm is the same size on average, which arm wins? The slow ones or the fast ones?
   Where is the tug of war a draw?
3. A spirograph with 20 arms, built at random, run at R = 1: how many times does the pen loop
   round the pin? (Typically 10; it is exactly 10 only about 22% of the time; anywhere from 3
   to 16 happens.)
4. If you build a thousand random spirographs and mark every radius where a loop is born, what
   picture do the marks make? (A ring hugging the unit circle, tighter the more arms.)
5. A random quadratic with real coefficients: how often does it have real roots? (About 65%
   for Gaussian coefficients, 62.7% for coefficients uniform on [−1, 1].) So x^2 + 1, the
   textbook "no real roots" case, is the minority but not rare. Where do the other 35% hide?
6. Arms only of length 1, each pointing forwards or backwards (coefficients ±1). Every such
   spirograph is "the same size" in every arm. Where can its loops be born? (Only between
   R = 1/2 and R = 2. Never inside, never outside. Why?)
7. Real coefficients make the drawn curve mirror-symmetric. Do the loops still arrive one at a
   time? (Mostly two at a time: a degree-10 real spirograph has on average 3.9 double jumps
   and only 2.1 single ones.)
8. Can you build a spirograph where all the loops arrive at once? (Yes: (z − 2)^n, every zero
   at radius 2. The extreme case. A random one never does this.)
9. The pen at R = 1 is a random walk of arrows. How far from the pin does it usually wander,
   and how close does it ever come? (Typical distance √(n+1), 4.6 for n = 20; it brushes the
   pin at 1/20 of that distance somewhere on the lap.)
10. Listen to the pen as a sound (each arm is a harmonic). As the knob turns, the tone gets
    brighter. Is the loop count the same thing as how bright it sounds? (On average, yes,
    exactly. Sample by sample, no.)
11. Is the jump at R = 1 a coincidence of the units, or a law? (A law: the radius where the
    arms are balanced. Change the arm-size recipe and the burst moves or spreads out.)

## Destinations

1. **(The obvious one.)** The loop count can only change where a zero is crossed, and a random
   spirograph shows it happening n times: there are n zeros. The random case is the theorem
   seen many times at once, not a special case of it.
2. **"The longest arm decides."** If one arm is longer than all the others put together, the
   pen loops exactly as many times as that arm spins (dog on a leash round a lamp post). So
   the loop count is where the dominance passes from arm to arm, and zeros live where arms are
   neck and neck. For equal-size random arms, every arm ties at R = 1, so the zeros crowd
   onto the unit circle.
3. **Typical is not extreme.** The theorem guarantees n zeros somewhere; probability says
   where they usually are. The viewer can tell a guarantee (always n) from a tendency (near
   the unit circle, more so as n grows) and see that the guarantee is the one the proof gives.
4. **The expected loop count is an average speed.** For random arms, the expected number of
   loops at radius R is the average spinning speed of the arms, weighted by each arm's size
   squared: E[count] = Σ k R^(2k) / Σ R^(2k). At R = 1 all weights are equal, so the average
   speed is n/2. A count of zeros became a weighted mean of gear speeds.
5. **Loop count vs brightness.** Viewed as a sound, the weighted mean of arm speeds is the
   spectral centroid (brightness). The true loop count is the plain average of how fast the
   pen's angle turns over one lap; brightness is the same average weighted by loudness. On
   average over random spirographs they agree; for one spirograph they differ, and the zero
   count is the plain one.
6. **A phase transition.** With many arms the expected count is a step: 0 below R = 1, n above.
   The slope at R = 1 (per unit of log R) is n(n+2)/6, so the step sharpens like n^2 while
   the height grows like n: the burst of loops narrows like 1/n. The radius knob behaves like
   temperature in a magnet.
7. **The shape of the arm-size recipe is the shape of the root cloud.** Equal arms: ring at
   R = 1. Arms sized like √C(n,k): zeros sprinkled evenly over a globe, count = n R²/(1+R²).
   Arms sized like 1/√k!: zeros spread evenly over a disc of radius √n, count ≈ R². Wildly
   different arm sizes: zeros at the radii where one arm overtakes the next (a "Newton
   polygon", which the viewer can read off a bar chart of arm lengths).
8. **Inside and outside are the same toy.** Reading the arm list backwards (fastest arm
   becomes the pin arm) turns every zero r into 1/r. For random arms the reversed list is
   just as random, so on average exactly half the zeros sit inside the unit circle.
9. **±1 arms make a fractal.** All zeros of all polynomials with coefficients ±1 form a
   lace-like cloud in the ring 1/2 < |z| < 2, with holes and spikes near roots of unity. The
   ring's walls are the leash argument; the lace is still being studied.

## Central pictures

For each: how it fills the frame, how it moves, what it proves.

1. **The box of spirographs.** A grid of 8 × 6 small random spirographs, each a different
   random chain of 20 arms, all drawn on midnight black, with one shared radius knob along the
   bottom. Fills: the whole frame tiled, each cell a small glowing rose with its own pin.
   Moves: the knob sweeps 0 → 2; every cell redraws; each cell's loop count ticks in its
   corner and the cell flashes when it ticks. Near R = 0.9 to 1.1 the grid lights up like
   popcorn; at both ends it is quiet. Proves: loop births cluster at R = 1 for random arms
   (destination 2, 6), and every cell ends at 20 (destination 1).

2. **The birth-ring.** One random spirograph at a time is built and run through the knob;
   each time its count jumps, a dot is dropped on the plane at the zero being crossed (where
   the circle touched the curve's pin crossing). Then the next spirograph, then thousands, sped
   up. Fills: the full plane, the circle |z| = R drawn thin, dots accumulating into a glowing
   ring. Moves: start slow (one machine, watched in full), then 10 per second, then 1000;
   switch the arm count from 10 to 20 to 50 to 100 and the ring tightens (fraction of zeros
   within 0.1 of the circle: 37%, 58%, 82%, 91%). Proves: the zero cloud is the picture of
   where the count jumps; more arms, tighter ring (destination 3, 6).

3. **Tug of war bar chart.** Beside one spirograph, a bar chart of its arm lengths |a_k| R^k
   on a log scale. Fills: spirograph on the left two-thirds, bars on the right third, the
   longest bar glowing. Moves: turning the knob tilts the bars (each log-length rises at
   slope k as log R increases: a seesaw pivoting about the constant arm); at R < 1 the left
   bars dominate, at R > 1 the right ones; at R = 1 for random arms the chart is level, all
   neck and neck. Proves: "the longest arm decides" and why random arms put the zeros at R = 1
   (destination 2). Here the seesaw slope is literally log|a_k| + k log R: lines in the
   viewer's sense, slope k.

4. **The leash ring (±1 arms).** A spirograph whose arms are all length 1 pointing ± at
   random. Fills: spirograph centre, with two dashed circles on the z-plane inset at radius
   1/2 and 2. Moves: at R < 1/2 the constant arm is longer than every other arm combined
   (1 > 1/2 + 1/4 + 1/8 + …), so the pen is a dog on a short leash round a post that is not
   the pin: it cannot reach the pin, count stays 0. At R > 2 the fastest arm R^n beats the
   rest combined, count stays n. All the drama lives between. Proves: why every ±1 zero sits
   in 1/2 < |z| < 2 (checked: all 229,376 zeros of the degree-14 family lie in
   0.50002 ≤ |z| ≤ 1.99994).

5. **The Littlewood lace (showcase candidate).** All zeros of all 2^14 sign patterns of a
   degree-14 ±1 polynomial (229,376 points; more for higher degree), each zero coloured by
   which arm-sign pattern made it, built up as the box of ±1 spirographs runs. Fills: the
   whole frame at high resolution, the ring 1/2 < |z| < 2 filling it, a glowing lace with
   holes near i and near ±1, and bright spikes of exact zeros at e^(±iπ/3) and other roots of
   unity (1,126 of the degree-14 polynomials vanish exactly at e^(2πi/3)). Moves: slow zoom
   into the edge at |z| = 1 where the self-similar lace appears. Proves: the pins of a
   spirograph family can draw a fractal; the walls of the ring are the leash argument (the
   inside is beautiful and open). Note: the famous high-degree pictures (Derbyshire,
   Christensen, popularised by Baez as "the beauty of roots") use degree around 24; check
   attribution before narrating it.

6. **The random walk of arrows.** Freeze the knob at R = 1 and freeze time at one instant: the
   arms are n + 1 unit-size arrows at random angles, tip to tail. Fills: centre, the chain
   zig-zagging out from the pin like a drunk's path, a faint circle of radius √(n+1) drawn.
   Moves: unfreeze time: every arm turns at its own speed, the walk re-randomises continually,
   the tip traces the spirograph curve. Proves: at R = 1 the pen is a random walk whose typical
   distance is √(n+1) (4.6 for 20 arms; simulated rms 4.57); it sometimes comes very close to
   the pin (mean closest approach 1/20 of typical distance at R = 1 vs 1/3 at R = 0.5 or 2), so
   R = 1 is where near-misses, and hence crossings, crowd.

7. **The rising sea on a globe.** For arms sized √C(n,k) (the binomial recipe), the zeros are
   spread evenly over a sphere (z mapped to a globe by stereographic projection). Fills: a
   glowing globe, n dots on it, a translucent sea rising from the south pole. Moves: the radius
   knob R is the sea level; latitude of the waterline is set by R (equator at R = 1); every dot
   that goes under makes the spirograph beside it gain a loop. Proves: expected count =
   n R²/(1+R²), exactly the fraction of the sphere's area below the waterline (checked: n = 10
   gives 2, 5, 8 at R = 0.5, 1, 2, simulated 2.00, 5.02, 8.01). A smooth count, no burst:
   the burst of picture 1 is a property of the recipe, not the theorem.

8. **Three recipes, three count curves.** Expected loop count against log R for the three
   recipes, drawn as the spirograph boxes run: Kac (a step at R = 1, sharpening with n),
   binomial (a smooth S-curve, a tanh in log R), 1/√k! (count ≈ R², a parabola until it
   saturates near R = √n). Fills: a plot across the full width, three glowing curves in three
   colours, each with its own tiny spirograph riding the curve. Moves: the arm count n slides
   from 5 to 100; the Kac step steepens (slope n(n+2)/6 per unit log R at R = 1: 20, 73, 433
   for n = 10, 20, 50), the others widen. Proves: destination 6 and 7, and that every curve
   still starts at 0 and ends at n.

9. **Mirror spirographs (real coefficients).** A real-coefficient random spirograph: the drawn
   curve is symmetric across the horizontal axis. Fills: centre, a mirror line through the pin.
   Moves: knob turns; when a pair of conjugate zeros is crossed, the curve pinches through the
   pin at two mirror-image points at the same moment and the count jumps by 2; when a real zero
   is crossed, it pinches once on the mirror line, count jumps by 1. A tally of single vs
   double jumps runs; across many degree-10 machines it settles near 2.1 singles and 3.9
   doubles (average real roots for Gaussian coefficients ≈ (2/π) ln n + 0.63: 2.15 simulated
   vs 2.09 from the formula at n = 10). Proves: why the brief's double jumps happen and how
   rare single jumps are for real polynomials; x^2 + 1 is a curve whose two pinches are mirror
   twins at ± i.

10. **Bar-chart roots (Newton polygon).** A spirograph with wildly different arm sizes (1, 10,
    0.1, 100, 100, 0.001, 1 for arms 0..6, random angles). Beside it the log-length bars as in
    picture 3. Fills: half and half. Moves: the knob turns; the longest bar hands over 0 → 1 →
    3 → 4 → 6, skipping 2 and 5; at each handover the count jumps by the number of arms
    skipped plus one. Proves: zeros sit where the longest arm changes, at radii you can read
    off the bars (0.1, two at 0.32, about 1, two near 10; simulated radii 0.09, 0.316, 0.317,
    1.09, 9.46, 10.47 for one set of random angles). The deterministic version of picture 3;
    the leash rule in action.

11. **Phase-transition strip.** A long horizontal strip: one random spirograph per row, 200
    rows of 50 arms, x-axis is R, each zero crossing a bright dot in its row. Fills: frame as
    a barcode. Moves: rows stack in from the top; the dots form a sharp vertical band at
    R = 1 with sparse outliers. Proves: concentration (one 50-arm sample: 9 loops by R = 0.9,
    24 by 0.95, 46 by 1.1, all 50 by 2).

## Ways of seeing each insight

**Zeros crowd at R = 1 for random arms**
- Tug of war: equal arms on average, so at R = 1 nobody wins; below, the slow arms win; above,
  the fast ones.
- Seesaw of log-bars pivoting about arm 0 (picture 3).
- Weighted average speed: E[count] = Σ k R^(2k) / Σ R^(2k), at R = 1 that is n/2.
- Inside-outside swap: reversing the arm list sends r to 1/r and leaves a random list random.
- Near-miss meter: how close the pen comes to the pin over a lap, plotted against R, dips
  hardest at R = 1 (picture 6).

**The longest arm decides (leash lemma)**
- Dog on a leash walking round a lamp post: the owner circles k times, the dog loops k times,
  however it wanders, if the leash is shorter than the owner's distance from the post.
- ±1 walls at 1/2 and 2 (picture 4).
- Newton polygon bars (picture 10).
- The two ends of the brief's knob: tiny circle (constant arm wins, 0) and huge circle
  (fastest arm wins, n). The probabilist only adds: the middle is where all the action is,
  and randomness tells you where the middle is.

**Expected count = average speed = brightness**
- A mixing desk: each arm is a harmonic slider, R tilts the EQ (each harmonic's gain changes
  by k log R in log units, a tilt). Brightness (spectral centroid) of the chord = power-
  weighted average harmonic number = E[count] for random arms.
- The pen's angle over one lap: the count is how many full turns it made, which is the plain
  average of its angular speed. Brightness is the same average weighted by |p|², the loudness.
  Checked: one degree-12 sample at R = 1 has 3 zeros inside but centroid 5.13; at R = 1.2, 12
  zeros but centroid 10.10. They agree on average, never by force.

**Typical vs extreme**
- (z − 2)^n: every loop born at once at R = 2. A random machine never does that.
- z^n − 1: every zero exactly on the unit circle, all loops born at R = 1 (an extreme that
  looks like the random limit).
- The count at R = 1 for 20 random arms: mean 10, standard deviation 1.8, range 3 to 16 in
  20,000 samples.

## The math

Named results (a few, each earned by a picture; only the first is the video's business, the
rest are the probabilist's side-roads):

- **Leash lemma** (a viewer-level Rouché): if one arm is longer than all the others combined
  on the whole circle, the loop count equals that arm's speed. Proof is the dog and post.
  Gives the ends of the knob (0 and n) and the ±1 walls.
- **Sum of a geometric series**: 1/2 + 1/4 + … < 1, which is why R < 1/2 traps ±1 zeros out.
  Callback: the viewer has seen this in every course.
- **Edelman–Kostlan / Kac first-intensity formula** (state, do not prove): for independent
  complex Gaussian coefficients with variances w_k, E[zeros in |z| < R] =
  Σ k w_k R^(2k) / Σ w_k R^(2k). Checked against simulation for n = 10, Kac: R = 0.5, 0.8,
  0.9, 1, 1.1, 1.25, 2 give 0.333, 1.696, 3.062, 5.000, 6.779, 8.304, 9.667 by formula and
  0.348, 1.679, 3.071, 5.012, 6.773, 8.309, 9.664 simulated.
- **Slope of the step**: d E[count] / d log R at R = 1 equals 2 × variance of k over
  {0..n} = n(n+2)/6 (checked to 8 digits for n = 10, 20, 50). Width of the burst about 6/(n+2)
  in log R.
- **Binomial recipe**: E[count] = n R²/(1+R²) (from the binomial theorem in one line:
  Σ k C(n,k) s^k = n s (1+s)^(n−1)).
- **Kac's real-roots count**: average number of real zeros of a random real polynomial
  ≈ (2/π) ln n + 0.63. Simulated: n = 10: 2.15 (formula 2.09); n = 20: 2.54 (2.53);
  n = 100: 3.55 (3.56). Real zeros are rare; most jumps are doubles.
- **Random real quadratic**: P(b² ≥ 4ac) ≈ 0.649 for Gaussian a, b, c; exactly
  (41 + 6 ln 2)/72 ≈ 0.627 for uniform on [−1, 1] (simulated 0.6272 vs 0.6272). Uses only the
  quadratic formula, which the viewer has.
- **Random walk**: n + 1 independent unit-size random arrows sum to typical length √(n+1)
  (Pythagoras for independent directions: cross terms average to zero). Callback: variance of
  a sum, or the dot products from linear algebra averaging to zero.
- **Reversal**: z^n p(1/z) has the arms in reverse order and zeros 1/z_k.
- **Rudin–Shapiro**: a specific ±1 chain of 64 arms whose pen never leaves the disc of radius
  √(2·64) = 11.31 at R = 1 (computed max 11.3137), while random ±1 chains reach about 17.8 on
  average. A "tidy" spirograph against a "messy" one. Side-road only.
- **±1 at z = 1**: a degree-14 ±1 polynomial has 15 odd terms, so p(1) is odd, never 0: no
  zero at 1 ever, though they crowd nearby.

Worked numbers the viewer can check:
- 20 random arms at R = 1: expected loops 10 (n/2), typical pen distance √21 ≈ 4.6.
- 10 arms, R = 0.5: Σ k/4^k / Σ 1/4^k ≈ 0.333 (the infinite sums give exactly 1/3).
- R = 1/2, ±1 arms: 1/2 + 1/4 + … + 1/2^14 = 0.99994 < 1.

## Cases to test it on

1. The brief's z^5 + 3z² + 1 (counts 0, 2, 2, 5 at R = 0.3, 0.8, 1.2, 3): read off the bars.
   Arms 1, 3, 1 at k = 0, 2, 5: handovers 0 → 2 at R ≈ 1/√3 ≈ 0.58 (two zeros, matches
   0.575 ×2) and 2 → 5 at R³ ≈ 3, R ≈ 1.44 (three zeros, matches 1.415 ×2 and 1.509).
   The bar chart predicts the brief's numbers.
2. A random complex degree-12 machine: radii 0.649, 0.674, 0.847, 0.862, 0.94, 0.982, 1.001,
   1.191, 1.342, 1.611, 1.978, 2.881; counts 0, 2, 2, 4, 5, 6, 7, 7, 8, 9, 11 at
   R = 0.5, 0.7, 0.8, 0.9, 0.95, 1, 1.05, 1.1, 1.2, 1.5, 2. Spread out at n = 12.
3. A random 50-arm machine: 46 of 50 zeros between 0.88 and 1.07.
4. A fixed hand-picked degree-8 complex machine (coefficients 1, −0.6+0.8i, 0.3−1.1i, 0.9i,
   −1.2, 0.5+0.5i, 1.1−0.2i, −0.7i, 1): single jumps at 0.707, 0.800, 0.864, 0.912, 0.926,
   1.164, 1.205, 1.729. Good for a slow, one-at-a-time knob.
5. z^n − 1 (all at once at R = 1) and (z − 2)^n (all at once at R = 2): the extremes.
6. x² + 1 as a real spirograph: one double jump at R = 1, mirror twins at ± i.
7. ±1 degree 14: zeros never inside 1/2 or outside 2.
8. Binomial recipe, n = 10, on a globe: 5 zeros below the equator on average.

## Connections

- **Fourier series with random coefficients**: p(e^{it}) is a finite Fourier series; random
  coefficients make it one period of band-limited noise. The loop count at R = 1 is the
  winding of that noise round zero.
- **Statistical mechanics**: weights R^(2k) are Boltzmann factors e^(−E_k/T) with energy −k
  and log R² as 1/T; the expected count is the mean energy, its slope the heat capacity; the
  sharpening step is a phase transition as n grows.
- **Random walks / Brownian motion**: the pen at a frozen instant is a random walk of arrows
  (Pearson's random walk, 1905).
- **Signal processing**: R^k is a spectral tilt; the expected loop count is the spectral
  centroid; z-transform intuition: random FIR filters have their zeros near the unit circle,
  which is why random FIR filters have deep notches in their frequency response (the pen
  passing near the pin = |H| near zero at that frequency).
- **Physics of gases and points**: Ginibre/Weyl zeros spread like a 2D charged gas (zeros
  of random polynomials repel each other, unlike independent random points).
- **Tropical geometry / Newton polygon**: picture 10; the zeros' sizes follow the convex
  hull of log-coefficients.
- **Littlewood's flatness problem**: can a ±1 spirograph at R = 1 keep the pen in a ring
  around the pin, never close, never far? (Yes, proved in 2019 by Balister, Bollobás, Morris,
  Sahasrabudhe and Tiba; check before narrating.)
- **Real roots and the quadratic formula**: the viewer's x² + 1 is the doorway; Kac's
  (2/π) ln n says real roots get rarer as degree grows.
- **The planets** (with the physicist): an epicycle chain whose arm sizes are random is a
  Ptolemaic universe built by dice.

## Things that can be heard

1. **Geiger counter of births**: a click for every jump in count as the knob turns. For a
   random 50-arm machine: silence, a crackle building to a roar near R = 1, then silence. For
   the binomial recipe: an even patter. For (z − 2)^n: one thunderclap.
2. **The arms as harmonics**: play p(Re^{it}) as a looped waveform with fundamental, say,
   110 Hz (arm k = k-th harmonic, amplitude |a_k| R^k). Knob low: nearly pure fundamental and
   DC (dull). Knob high: the top harmonic dominates (thin and bright). R = 1 for random arms:
   every harmonic equal, a buzzy chord. Brightness tracks the expected loop count.
3. **Double clicks for mirror spirographs**: real coefficients give paired clicks (two
   zeros at once, one tone); single clicks are rare (about 2 per degree-10 machine).
4. **Near-miss whistle**: a tone whose loudness is 1/(closest approach of pen to pin) per lap:
   swells near every crossing, wails continuously near R = 1 for a random machine.
5. **Popcorn grid**: picture 1 with each cell given its own pitch (by row and column) so the
   popcorn burst at R = 1 becomes a cluster chord.

## Transitions

1. From the single designed spirograph (the brief's z^5 + 3z² + 1) to the box: "that was one
   machine I chose. What does a machine look like that nobody chose?" The one cell shrinks
   into the corner of the grid (picture 1).
2. From the box to the birth-ring: each cell drops its births as dots onto one shared plane;
   the grid dissolves into the ring (picture 1 → 2).
3. From the ring to the bar chart: zoom into one dot, back out to its machine, the bars grow
   out of its arms (picture 2 → 3): "why there?"
4. From bars to the Newton polygon: squash the random arm sizes into wildly unequal ones; the
   ring shatters into separate rings at the handover radii (picture 3 → 10).
5. From Kac to the globe: change the recipe to binomial; the ring of dots lifts off the plane
   onto a sphere (stereographic projection), spreading evenly (picture 2 → 7).
6. From ±1 arms to the lace: the box switches to ±1 arms and the dots pile up into the
   Littlewood fractal (picture 4 → 5).

## Endings

1. **The lace.** End on the Littlewood fractal, slowly zooming, music forward: every point is
   a radius where one ±1 spirograph's loop count jumped. The theorem guarantees each machine
   its n dots; the picture is what n dots from every machine look like together.
2. **Back to one machine.** After thousands of random spirographs, return to the viewer's own
   designed one (z^5 + 3z² + 1) and run its knob once more: five loops, no randomness needed.
   "Every machine, random or not, gets exactly n." The guarantee closes the video, probability
   just showed where to look.
3. **The ledger of three curves** (picture 8) with the theorem's line written under them: all
   three start at 0 and end at n, whatever happens between.
4. **The sound fade**: the Geiger roar of a 100-arm machine at R = 1 dies to silence as the
   knob passes 1.2; one last click from an outlier zero at 1.5.
5. **Open question**: "Here is a ±1 machine with 24 arms. Where are its zeros? Nobody can tell
   you the shape of the whole picture exactly." End on the unknown.

---

## Checked numbers (NumPy)

| Claim | Value |
| --- | --- |
| Brief example z^5 + 3z² + 1, loops at R = 0.3, 0.8, 1.2, 3 | 0, 2, 2, 5 (winding computed) |
| Kac, fraction of zeros with \|r − 1\| < 0.1, n = 10/20/50/100 | 0.366 / 0.580 / 0.819 / 0.910 |
| Kac, mean zeros in unit disc, n = 10/20/50/100 | 4.97 / 10.01 / 24.98 / 50.00 (theory n/2) |
| Kac n = 20, count in unit disc: mean, sd, P(=10), range | 9.99, 1.80, 0.219, 3..16 |
| Edelman–Kostlan formula vs simulation, n = 10 | agrees to ±0.02 at 7 radii (table in "The math") |
| Slope at R = 1 per log R, n = 10/20/50 | 20, 73.33, 433.33 = n(n+2)/6 |
| Binomial recipe n = 10 at R = 0.5/1/2 | 2.000/5.000/8.000 formula, 1.997/5.015/8.009 sim |
| 1/√k! recipe n = 10 at R = 0.5/1/2 | 0.250/1.000/3.979 formula, 0.253/0.996/4.001 sim |
| Real Gaussian, mean real roots n = 10/20/100 | 2.15/2.54/3.55 (asymptotic 2.09/2.53/3.56) |
| Real Gaussian n = 10, single vs double jumps | 2.15 single, 3.93 double (sum 10) |
| Random real quadratic real-root probability | 0.649 Gaussian; 0.6272 uniform = (41+6ln2)/72 |
| ±1 degree 14: all zeros' moduli | in [0.500015, 1.999939] (229,376 zeros) |
| ±1 degree 14 exact zeros at e^(2πi/3) | 1,126 polynomials |
| ±1 degree 14 mean real roots | 1.93 |
| Random walk rms at R = 1, n = 20 | 4.57 (√21 = 4.58) |
| Mean closest approach / typical \|p\|, n = 20, R = 0.5/0.9/1/1.1/2 | 0.37/0.067/0.046/0.062/0.36 |
| Newton-polygon example, radii | 0.09, 0.32 ×2, ≈1.0–1.1, ≈10 ×2 for three random angle sets |
| Loop count = plain average of angular speed; centroid = power-weighted | exact on 12 checks; differ by up to 2.1 per sample |
| Rudin–Shapiro 64 arms, max \|p\| at R = 1 | 11.3137 = √128; random ±1 mean max 17.8 |
