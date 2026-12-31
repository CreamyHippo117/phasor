# Round 1: Geometer (outsider)

Lens question: what shape or space is this? The spirograph is a map between two planes (the
input circle in the z-plane, the drawing in the w-plane). Everything below keeps the
spirograph as the vehicle: the arm chain and its pen are on screen whenever possible, and
the geometric pictures grow out of it and hand back to it.

Running example (from the brief): p(z) = z^5 + 3z^2 + 1. All numbers checked in
`round1/geometer_checks.py` (plain NumPy, about 30 s).

Checked numbers used below:
- Zeros: radius 0.5751 (×2, at ±0.575i roughly: −0.018 ± 0.575i), 1.4154 (×2,
  0.773 ± 1.186i), 1.5094 (one, on the negative real axis at −1.509).
- Turns round the pin: 0, 0, 2, 2, 2, 2, 4, 5, 5 at R = 0.3, 0.5, 0.8, 1.0, 1.1, 1.2,
  1.45, 2, 3.
- Critical points (p' = 5z^4 + 6z = 0): z = 0 and three at radius (6/5)^(1/3) = 1.0627,
  120° apart. Critical values |p| = 1, 1.760, 1.760, 3.033 (saddle heights of the |p|
  landscape).
- The pen's heading turns 2 times per lap for 0 < R < 1.0627 and 5 times for R > 1.0627
  (the same counting applied to the pen's velocity i·z·p'(z): 1 + number of critical
  points inside).
- Closest approach of the drawing to the pin, min over the lap of |p|: 0.97, 0.73, 0.25,
  0.09, then up to 1.75 at R = 1.1, down to 0.16-0.18 near R = 1.4-1.5, then 19 at R = 2. It
  touches zero only at 0.575, 1.415, 1.509.
- Gauss's curves on a big circle (R = 10): Im p = 0 at 0°, 36°, 72°, ... (10 doors);
  Re p = 0 at 18°, 54°, 90°, ... (10 doors), interleaved.
- Arm race (when one arm is longer than all the others put together, the pen turns round
  the pin exactly as often as that arm does): constant arm wins for R < 0.561 (count 0);
  the 3z^2 arm wins for 0.599 < R < 1.348 (count 2); the z^5 arm wins for R > 1.5094
  (count 5). The zeros can only live in the two thin rings 0.561-0.599 (holds 2) and
  1.348-1.509 (holds 3). Crossover radii of the arm lengths: 3R^2 = 1 at R = 1/√3 = 0.577;
  R^5 = 3R^2 at R = 3^(1/3) = 1.442 (geometric mean of the three outer zero radii: 1.446).
- Signed area swept by the drawing (each region counted as many times as the pen goes
  round it) = π Σ k |a_k|^2 R^(2k): 23π = 72.26 at R = 1 (5·1 + 2·9), checked against the
  shoelace sum to 9 digits at R = 0.5, 1, 2.
- Self-crossings of the drawing: 3 for small R, 6 after the three cusps at R = 1.063, 12
  after a self-tangency near R = 1.413; none of these changes the count. Crossings are not
  the count.
- z^5 + 1: count 0 at R = 0.99, 5 at R = 1.01 (all five zeros on the unit circle).
- z^5 + 5z: critical points all on |z| = 1; smooth 4-lobed loop at R = 0.9 (0
  self-crossings), four curls after R = 1 (4 crossings), count stays 1, then jumps 1 → 5
  at R = 5^(1/4) = 1.4953 when all four curls swallow the pin at once.
- Golden-angle spiral of zeros at radii 0.6, 0.9, 1.2, 1.5, 1.8 (complex coefficients,
  |a_5..a_0| = 1, 0.868, 1.421, 2.043, 1.496, 1.750): count 0, 1, 2, 3, 4, 5 at
  R = 0.3, 0.75, 1.05, 1.35, 1.65, 2.2, one step at a time.
- (z − 1)^2 on the unit circle is a cardioid with its cusp exactly on the pin; the count
  jumps 0 → 2 there.
- e^z: 0 turns at R = 1, 5, 10. Its Taylor truncations of degree N have N zeros at radii
  between 0.30N and 0.77N for N = 40 (12.1 to 30.8): the zeros run off to infinity as the
  arms are added.
- Riemann sphere latitudes (angle from the south pole, R = tan(θ/2)): zeros at 59.8°,
  109.5°, 112.9°; the cusps at 93.5°, just past the equator.

---

## Opening questions

1. Here is a drawing that goes round the pin 0 times, and the same machine, circle made
   bigger, going round it 5 times. Can a loop get from 0 turns to 5 without ever touching
   the pin? Try it with a string round a nail.
2. These two drawings are the same shape, one shifted. One wraps the pin, one does not.
   What did I change? (Only the constant arm: a_0 moves the pin, not the shape.)
3. Count the little loops in this drawing. Is that how many zeros there are? (No: curls
   come from cusps, and z^5 + 5z has four curls and one zero inside.)
4. x^2 + 1 has no real roots. Here is its spirograph: a circle traced twice, centred one
   step from the pin. Where does it hide its roots?
5. Why does this drawing have three-fold symmetry and a mirror, but the pin sits off
   centre?
6. Two maps of one polynomial side by side: a dot in the left plane, a pin in the right.
   When the circle on the left touches a dot, what happens on the right?
7. The fastest arm turns 5 times a lap, but sometimes the pen turns round the pin 2 times.
   Who is in charge, and when does the boss change?
8. Try to build a polynomial with no roots: which arm would you need? (A backwards-turning
   arm, z-bar. Polynomials do not have one.)
9. The toy in every toy box (a wheel rolling inside a ring) draws flowers round the
   centre. Is that a polynomial? (No: its pen arm turns backwards.)
10. If I show you only the drawing on a huge circle, can you tell me the degree? (Count
    turns round the pin, or the turns of the pen's heading: both 5.)
11. Wrap the plane into a ball: the radius knob becomes a line of latitude sliding from the
    south pole to the north. Where does the drawing go?
12. Gauss in 1799 drew two families of curves, Re p = 0 and Im p = 0. Why must they cross?
13. Put a marble on the surface height = |p|. Where can it come to rest?
14. A plotter draws the curve for every R at once. What tapestry comes out?

## Destinations

1. (Obvious) Every polynomial of degree n has n zeros: the drawing must get from 0 turns
   round the pin to n, and the count changes only when the drawing crosses the pin, which
   is when the circle crosses a zero.
2. The pin is just one point. Every region of the drawing has a number, the turns round
   it, and that number is how many solutions p(z) = w has inside the circle. The drawing is
   a map of solution counts; on a huge circle the region near the centre says n for every w.
3. A polynomial wraps the sphere round itself n times: degree is literally the number of
   coverings. The loop is a lasso that ends wrapped n times round the north pole; it can
   never cross the north pole (a polynomial sends finite to finite), so it must be dragged
   across the south pole, which is 0.
4. Two counters on one pen: turns round the pin count zeros; turns of the pen's heading
   count critical points plus one. Curls are where p' = 0, cusps are the circle passing a
   critical point; zeros are a different event.
5. The arm race: which arm is longest decides the count, and between the windows where one
   arm wins outright there are only thin rings where zeros can hide. Their radii are read
   off where the arm lengths cross (0.577 against 0.575; 1.442 against 1.415, 1.509).
6. Gauss's own picture: the curves Re p = 0 and Im p = 0 each leave by 2n doors that
   alternate, so inside they must meet n times.
7. |p| is a landscape with no hollows except holes down to zero: a tiny spirograph round
   any point always has a side nearer the pin (d'Alembert), so the lowest point is a zero.
8. Why polynomials and not e^z: the infinite-armed spirograph has no fastest arm. Its
   truncations put their zeros farther and farther out (about 0.3N to 0.8N), and e^z itself
   never wraps the pin.
9. The drawing's symmetries read the polynomial: mirror ⇔ real coefficients ⇔ zeros in
   mirror pairs ⇔ the count jumps by two; k-fold turn ⇔ all non-constant exponents agree
   mod k.
10. Every gear in a polynomial rolls on the outside. A gear inside a ring is a backwards arm;
    backwards arms make negative turns and the guarantee is gone.

## Central pictures

Each: frame / motion / proves.

1. **Two planes, one knob.** Frame: the drawing plane owns the stage (arms, pen, pin,
   glowing trail); the z-plane is a disk in a corner of the same black, with the five zeros
   as small dots and the input circle growing. Motion: the knob turns slowly; when the
   circle's edge sweeps a dot, the trail sweeps the pin at the same instant, and the
   counter steps. Proves: the count changes exactly when the circle crosses a zero
   (circle touches zero ⇔ drawing touches pin). Variant: the corner disk swells and
   cross-fades so the two planes overlay, input circle faint behind the drawing.
2. **String round a nail (the lasso).** Frame: a single closed glowing loop and a pin; no
   arms. Motion: try to drag a loop wound 0 times into one wound 5 times by any deformation;
   every attempt must slap across the pin; each slap changes the count by one (strand
   passes left to right: +1). Proves: winding changes only by crossing, by ±1 per strand.
   This is how the winding number is introduced from the picture.
3. **The arm race (log chart).** Frame: the arm chain on the left two thirds; on the right
   a chart of arm lengths against R on log-log axes, where each arm is a straight line of
   slope k (length |a_k| R^k). Motion: the knob slides a vertical bar; the top line is
   bright; where one arm is longer than all the others together, the bar turns green and
   the counter shows its slope (0, 2, 5). Between, the bar is amber: the zeros hide there,
   in the rings 0.561-0.599 and 1.348-1.509. Proves: the longest arm decides the count
   (dog on a leash: a leash shorter than the dog-walker's distance to the pin cannot change
   his turns); there must be 2 zeros in the inner ring and 3 in the outer one. The upper
   envelope's corners sit at 0.577 and 1.442.
4. **Gauss's crossing curves.** Frame: the z-plane, full; Im p = 0 in one colour, Re p = 0
   in another. Motion: start zoomed far out: 20 straight rays alternating every 18°,
   like a sun; zoom in, the rays bend and meet in pairs of colours at five points, which
   light up as the zeros. Then the spirograph circle is drawn on top: crossing an Im p = 0
   curve is the pen crossing the horizontal line through the pin. Proves: interleaved doors
   force n crossings; crossings are zeros (both real and imaginary parts zero).
5. **Spokes from the zeros.** Frame: the z-plane; the points where the pen points due east
   of the pin (arg p = 0) form five curves, each starting at a zero and running out to
   infinity, 72° apart far out. Motion: rotate the chosen direction (arg p = θ): all five
   spokes sweep round like a pinwheel anchored at the zeros. The input circle crosses one
   spoke per zero inside; each crossing is one turn of the pen. Proves: count = spokes
   crossed = zeros inside; and since 5 spokes come in from infinity (the z^5 arm), each
   must end somewhere, at a zero. (This is domain colouring seen one hue at a time.)
6. **The region map.** Frame: the drawing at fixed R with every region of the plane filled
   by its turns number (shades from 0 to 5). Motion: drag the pin round (solve p(z) = w for
   each w): crossing a strand changes the shade by one. Then turn the knob: the 5 region
   swells until it covers every point near the centre. Checked: at R = 1.2, pins at w = −1,
   0.1, 1, 3, 6 read 2, 2, 2, 3, 1 for z^5 + 3z^2 (the pin of p is w = −1 for q = p − 1).
   Proves: the count is a property of regions; on a big circle everything near the middle
   is covered n times.
7. **Curls are not zeros (z^5 + 5z).** Frame: one drawing, a heading arrow on the pen and a
   string from the pen to the pin, two counters (heading turns, pin turns). Motion: at
   R = 0.9 a smooth four-lobed loop (heading 1, pin 1); at R = 1 four cusps appear at once,
   the pen stops dead four times a lap; curls bloom (heading 5, pin still 1); at R = 1.495
   all four curls swallow the pin together (pin 5). Proves: cusps come from critical
   points, zeros from crossing the pin; the two counters are different counts.
8. **The landscape |p|.** Frame: a glowing surface over the z-plane, seen at an angle,
   height = |p|; five pits that touch the floor, three saddles at heights 1.76, 1.76,
   3.03 and one at 1 over z = 0. Motion: the input circle rides on the surface as a ring;
   its lowest point is marked; the knob sweeps; beside it the graph of the ring's lowest
   height against R dips to 0 at 0.575, 1.415, 1.509. Proves: the drawing's closest
   approach to the pin is the ring's lowest point; it reaches zero only over a pit.
9. **The sphere lasso.** Frame: two glowing spheres (input, output), or one output sphere
   alone. Motion: on the input sphere a latitude circle slides from the south pole
   (R = 0) to the north (R = ∞); on the output sphere its image starts as a tiny loop near
   the point a_0 = 1 and ends as a tight noose wound five times round the north pole. On
   the way it slides over the south pole (0) at latitudes 59.8°, 109.5°, 112.9°. Proves:
   the noose can only get from "not round" to "5 times round" by crossing 0 or ∞; a
   polynomial cannot reach ∞ at a finite z; so it crosses 0.
10. **All drawings at once (image of the polar grid).** Frame: the whole drawing plane
    covered by a woven tapestry: the drawing for R = 0.1, 0.2, ..., 2 in a spectrum by R,
    and the images of the spokes of the input circle crossing them. Motion: build it one
    R at a time with the knob, then hold. Proves: the knob moves the drawing continuously;
    image spokes cross the drawings at right angles everywhere except at cusps (conformal:
    the map keeps angles where p' ≠ 0); the cloth is folded over itself n times.
11. **Star from the top arm.** Frame: the z^5 arm alone, a circle traced five times; strobe
    the pen 7 times per lap and the dots make the star {7/5}. Motion: grow the lower arms
    (3z^2, then 1) from zero; the star's smooth rim breaks into the spirograph. Proves: the
    top arm turns n times; the lower arms only wobble the curve when they are short.
12. **Slide the centre (tiny spirograph anywhere).** Frame: the z-plane with a small circle
    centred at some z0 that is not a zero; inset: its drawing, a tiny loop round p(z0).
    Motion: shrink the small circle: its drawing becomes a tiny circle round p(z0) (wound
    k times if p' and the next derivatives up to order k − 1 vanish there), so one side of it is nearer the pin; step the centre to
    that side; repeat; the centre walks down into a zero. Proves d'Alembert: a nonzero
    value is never the lowest, so the lowest point of |p| on a big disk is a zero. A second
    proof, on the same toy.
13. **The pin is just a_0.** Frame: the drawing of q = z^5 + 3z^2 (three-fold symmetric
    round the origin, mirror across the real axis). Motion: add the constant arm and the
    whole drawing slides by 1, its centre of symmetry with it; or keep the drawing still and
    slide the pin to −1. Proves: the constant term places the pin; the symmetry of the
    drawing comes from the exponents (5 ≡ 2 mod 3) and the mirror from real coefficients.
14. **Mirror pairs cross together.** Frame: the drawing for z^5 + 3z^2 + 1, its mirror line
    faint. Motion: at R = 0.575 two strands, mirror images, touch the pin at the same
    instant; the counter jumps 0 → 2. Swap to the golden-spiral polynomial (complex
    coefficients, no mirror): the counter climbs 0, 1, 2, 3, 4, 5 one strand at a time.
    Proves: real coefficients ⇒ mirror drawing ⇒ jumps by two; single jumps need complex
    coefficients.
15. **The cardioid with its cusp on the pin.** Frame: (z − 1)^2 drawn on |z| = 1, a
    cardioid whose cusp sits on the pin. Motion: R a little less, a little more: the cusp
    lifts off the pin into a small curl that either misses or holds it; 0 → 2 in one go.
    Proves: a double zero is a cusp through the pin and a jump of two (multiplicity seen).
16. **e^z, the spirograph with infinitely many arms.** Frame: the arm chain 1, z, z^2/2!,
    z^3/3!, ... with arms shrinking; the drawing e^(R cos t) e^(iR sin t), a teardrop that
    never wraps the pin. Motion: truncate at N arms: N zeros appear, ringed out at radii
    from about 0.3N to 0.8N; add arms and the ring of zeros runs off the screen. Proves:
    the guarantee needs a last, fastest arm.
17. **Every gear outside.** Frame: the classic toy (wheel inside a ring) beside the
    polynomial toy (wheels rolling outside). Motion: the inside wheel's pen arm turns the
    other way; its drawing (a hypotrochoid) wraps the pin a negative number of times when
    the pen arm is longest. Proves: backwards arms (z-bar) give negative counts; a polynomial's arms all
    turn the same way, which is why its count only climbs.

## Ways of seeing the insight

- **Winding as crossings of a ray**: shoot a ray from the pin; count the pen's crossings
  (+1 one way, −1 the other). The ray is the horizontal line through the pin, so the count
  is the sign changes of Im p, which is Gauss's curve.
- **Winding as a string on a nail**: tie the pen's string to the pin; the turns of string
  wrapped at the end of the lap.
- **Winding as a region label**: every region of the drawing carries its number.
- **Winding as latitude on a sphere**: the knob is a latitude; the noose round the pole.
- **Winding as degree of covering**: how many sheets of the folded tapestry lie over a
  point.
- **Winding as spokes crossed in the input plane**: arg p = θ curves from zeros to
  infinity.
- **Winding as the longest arm**: in the windows where one arm wins outright, the count is
  its exponent, no computation.
- **Curls as heading turns**: the arrow on the pen; cusps where the pen stops.
- **Zeros as the floor of a landscape**: pits of |p|, saddles at critical points.

## The math

Named results (few, on screen when needed):
- Fundamental theorem of algebra: degree n ⇒ n zeros counted with multiplicity.
- The counting rule (argument principle, in winding form, not named as such): turns of
  p(Re^(it)) round 0 = zeros inside |z| < R. One line: arg of a product is the sum of the
  args, so p = a_n (z − z_1)...(z − z_n) and each factor adds a turn iff its zero is
  inside.
- Dog on a leash (Rouché, unnamed): if |a_k R^k| > sum of the other arms, the count is k.
  Worked: at R = 0.8, 3·0.64 = 1.92 > 1 + 0.33 = 1.33, so the count is 2; at R = 2,
  32 > 1 + 12 = 13, so the count is 5.
- Gauss 1799: Re p = 0 and Im p = 0 leave by 2n alternating doors (at 18°, 54°, ... and
  0°, 36°, ... for n = 5) and must cross n times. (His thesis assumed a curve entering a
  disk must leave it; Ostrowski filled that in, 1920.)
- d'Alembert's lemma / minimum modulus: p(z0 + h) = p(z0) + c h^k + ..., so a tiny circle
  round z0 draws a tiny loop round p(z0), and some of it is nearer the pin.
- Heading count: turns of the pen's heading = turns of i·z·p'(z) = 1 + critical points
  inside (2 then 5 for the running example, change at R = 1.0627).
- Gauss–Lucas: critical points lie in the convex hull of the zeros (the cusps' circle
  1.0627 sits inside the zeros' polygon).
- Ink area with multiplicity: π Σ k |a_k|^2 R^(2k) (23π at R = 1). Mean of |p|^2 round the
  lap: Σ |a_k|^2 R^(2k) = 11 at R = 1 (Parseval, for a viewer who has seen Fourier).
- Symmetry rules: real coefficients ⇒ mirror; all non-constant exponents ≡ m (mod k) ⇒
  k-fold turn about a_0 (z^5 and z^2: k = 3).
- Arm-race windows (worked above): count 0 for R < 0.561, 2 for 0.599 < R < 1.348, 5 for
  R > 1.509.
- Stereographic latitude: R = tan(θ/2), θ from the south pole; equator R = 1.

## Cases to test it on

1. z^5 + 3z^2 + 1: 0, 2, 2, 4, 5 (R = 0.3, 0.8, 1.2, 1.45, 3); jumps by two at 0.575 and
   1.415, by one at 1.509; cusps at 1.063.
2. x^2 + 1: a circle of radius R^2 traced twice, centred at 1; jumps 0 → 2 at R = 1 (both
   zeros at radius 1). The famous rootless-on-the-line polynomial is the simplest drawing.
3. z^5 + 1: a five-fold circle centred at 1; 0 → 5 at R = 1 all at once (a regular pentagon
   of zeros).
4. z^5 + 5z: curls at R = 1 with no change; 1 → 5 at R = 1.4953.
5. Golden-angle spiral of zeros (complex coefficients): one step at a time, 0 to 5.
6. (z − 1)^2: cardioid with its cusp on the pin at R = 1.
7. e^z and its truncations: no wrapping; zeros flee as arms are added.
8. A wheel inside a ring (z-bar arm): negative counts.
9. z^2 alone with the pin moved to w: the region map is a disk of radius R^2 labelled 2
   and the outside labelled 0; solving z^2 = w is "is w inside?".

## Connections

- Nyquist stability criterion (the person's EE route): the Nyquist plot is this drawing,
  walked up the imaginary axis instead of round a circle, with the pin at −1; encirclements
  count unstable zeros of 1 + G. Root locus is the radius knob's cousin (a gain knob).
- Ptolemy's epicycles and planets' retrograde loops: arms on arms; the loops in the sky are
  curls (heading), not turns round the Sun.
- The coffee-cup cardioid: the bright curve in a mug is the same cardioid as (z − 1)^2's
  drawing (same curve, different reason: a gag, not an explanation).
- Domain colouring: the spokes picture is one hue of it; all hues together are the
  colouring.
- Newton's method and the slide-the-centre descent.
- Stereographic projection in maps and in the Riemann sphere; degree of a map in topology
  (the hairy-ball theorem is a degree argument).
- Tropical geometry / Newton polygon: the arm race chart is the Newton polygon of p; zero
  radii ≈ corners of its upper envelope.
- Fourier: p on a circle is a finite Fourier series with only non-negative frequencies;
  the arms are its harmonics.

## Things that can be heard

1. A click each time the pen crosses the ray east of the pin (+1 high click, −1 low click):
   a Geiger counter for the winding number; on a huge circle, five clicks a lap.
2. The arms as harmonics: lap = 110 Hz, the z^k arm is the k-th harmonic, loudness |a_k|R^k.
   Turning the knob up brightens the timbre until the fifth harmonic (550 Hz) dominates.
3. A soft ding when a cusp forms (the pen stops dead), different from the bell when the
   drawing crosses the pin.
4. Stereo pen: x to the left ear, y to the right; a pure dominant arm is a steady rotating
   tone, the count audible as a pitch of the rotation.
5. The landscape as a falling pitch: the ring's lowest height mapped to pitch, dropping to
   silence at each zero.

## Transitions

1. The corner z-disk swells and overlays the drawing plane: two planes become one.
2. The flat plane curls up into a sphere (stereographic), the knob becomes a latitude.
3. The landscape rises out of the z-plane as a surface; the input circle becomes a ring on
   it.
4. The knob sweep leaves its trails behind and the trails become the tapestry of all
   drawings.
5. Zoom far out on Gauss's curves until they are a sun of 20 rays, then back in.
6. The arms fold into the log chart: each arm swings down to lie on its own line.
7. The pin is dragged off to become any w, and the region map fills in.

## Endings

1. The noose on the sphere, wound five times round the north pole, with the five places it
   slid over the south pole lit.
2. Gauss's two families of curves crossing at the zeros, with the spirograph circle drawn
   through them.
3. The tapestry of every drawing at once, folded five times over the centre.
4. The arm race chart with its two amber rings, and the zeros sitting inside them.
5. e^z: the infinite-armed spirograph that never wraps, its zeros gone over the horizon.
6. A random degree-50 polynomial: 50 arms, a dense rosette, the counter ticking up to 50.
7. Back to the toy: the classic inside-ring flower beside the outside-gear polynomial, and
   which one could prove the theorem.

## Where the look breaks (for the planner)

- Arm lengths grow at different rates with R (|a_k| R^k): the knob is not a toy setting but
  a zoom that grows each arm by a different power. A real Spirograph has two gears and
  fixed ratios; our chain has n + 1 arms.
- The classic toy's inside ring draws backwards arms, which polynomials never have.
- Visible curls and self-crossings change at events that are not zeros (cusps at 1.063, a
  self-tangency near 1.413); only turns round the pin count zeros.
