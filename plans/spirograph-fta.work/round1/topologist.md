# Round one: the topologist

Lens: **what survives stretching?** The spirograph's drawing changes shape wildly as the radius
knob turns, but one number about it does not: how many times it goes round the pin. Everything
here is about that number: how to see it, how to count it, why it is stuck, and the one way it
can come unstuck (the pen touching the pin, which is a zero).

Numbers checked with NumPy (scratch scripts; summary at the end, "Checked numbers").

Running examples:
- **A** = z^5 + 3z^2 + 1 (real coefficients; the brief's). Zero radii 0.575 (x2), 1.415 (x2),
  1.509. Count 0, 2, 4, 5 as R rises past them (double jumps from conjugate pairs).
- **B** = (z − 1)(z − 2i)(z + 3) = z^3 + (2 − 2i)z^2 + (−3 − 4i)z + 6i. Zero radii 1, 2, 3
  exactly. Count 0, 1, 2, 3 at R = 0.5, 1.5, 2.5, 3.5. One jump per zero, whole-number radii.
- **C** = z^3 − 3 z̄ (a "cheating" machine with one arm spinning backwards; not a polynomial).
  Count −1 on a small circle, 3 on a big one, and it has **5** zeros (0 and four at radius √3).

---

## 1. Opening questions

1. You draw a spirograph with five arms. How many times does the pen go round the centre pin?
   (Predict; then turn the knob and the answer changes.)
2. Can you pull a rubber band off a nail without lifting it over the nail? Why not? What would
   you have to count to prove it?
3. A dog on a leash, you walking round a lamppost: if the leash is shorter than your distance
   to the post, can the dog go round the post a different number of times than you?
4. This drawing goes round the pin 0 times. That one, 5 times. The machine is the same; only
   the knob moved. What had to happen in between?
5. How do you count how many times a messy, self-crossing scribble goes round a point? (Counting
   petals gives the wrong answer; what gives the right one?)
6. Can a closed loop go round a point two and a half times? (No: why not, and why is that the
   whole proof?)
7. Here is a polynomial with no real roots (x^2 + 1). Where did its roots go, and can a toy
   find them without solving anything?
8. Every polynomial you have ever met had roots, if you allowed complex numbers. Is that luck?
   Could someone build a polynomial that dodges every complex number?
9. If I hand you a machine with arms you cannot see inside (a sealed spirograph), can you tell
   how many roots it has just by watching the pen?
10. A whole number that can only change a little at a time: can it change at all?
11. Why do the roots of x^2 + 1 come as a pair, and why do the spirograph's counts sometimes
    jump by two?
12. The pen just touched the pin. What does that moment mean for the polynomial?
13. Can you make a spirograph whose pen never touches the pin no matter how you turn the knob?
    (Try: you can't, unless you cheat with a backwards arm or have no arms that spin at all.)

## 2. Destinations (obvious first, then past it)

1. **Every polynomial of degree n has a root in the complex numbers** (existence): the count is
   0 on a small circle and n on a big one, it can only change when the pen hits the pin, so the
   pen must hit the pin somewhere, and that place is a root.
2. **It has exactly n roots, counted properly**: the count climbs from 0 to n, one step per
   root (two at once for a conjugate pair; m at once for a root repeated m times), and it never
   steps down, so the steps add up to n.
3. **A loop round a pin is described by one whole number**, and you can stretch, wiggle and
   tangle the loop all you like without changing it; the only way to change it is to drag the
   loop across the pin. (Topology's first idea, felt rather than defined.)
4. **"A whole number that changes only a little at a time cannot change at all"**: the
   viewer leaves with a proof technique they can reuse (invariants), not only a theorem.
5. **The biggest arm wins** (the dog-walking lemma): when one arm is longer than all the
   others put together, the pen goes round the pin exactly as often as that arm does. The
   viewer can now bound where all roots live (for A: every root has 0.561 < |z| < 1.509).
6. **Polynomials never flip**: zoomed in near a root, a polynomial is "multiply by a complex
   number" (rotate and scale, never mirror), so every crossing pushes the count up, never down.
   That is why counting works, and a machine with a backwards arm (z̄) breaks it (C: degree 3,
   5 zeros).
7. **Every value is hit n times, not just 0**: move the pin anywhere; the big circle still goes
   round it n times, so p(z) = c has n solutions for every c. The polynomial wraps the plane
   round itself n times.
8. **Feel**: the roots of a polynomial are not answers you compute; they are places a machine
   is forced to touch. The theorem goes from "a fact in the back of the textbook" to "of course".

## 3. Central pictures

Each: how it fills the frame, how it moves, what it proves.

### P1. The spirograph with a pin and a tally (the vehicle, topologist's version)
- **Frame**: full frame midnight black; a chain of glowing arms rooted at the origin, the pen at
  the end drawing its trail; a small bright pin (a nail head) at the origin, which is where p
  would be 0. A tally counter sits small in a corner.
- **Motion**: the chain spins once (one lap of z round |z| = R), the trail closes. The tally
  counts laps of the pen round the pin.
- **Proves**: the drawing is p(Re^{it}); the number it shows is a property of the closed curve
  and the pin, nothing else.
- Serves the vehicle directly: this *is* the spirograph, with one extra object, the pin.

### P2. The compass needle at the pin (how to count)
- **Frame**: the spirograph as in P1, plus a short needle pivoting at the pin, always pointing
  at the pen. Optional thin ring round the pin on which the needle's tip leaves a mark.
- **Motion**: as the pen runs, the needle swings; when the pen is near the pin it whips round
  fast, when far it drifts. A tally clicks each time the needle completes a full turn.
- **Proves**: winding number is "how many full turns the needle makes". The scribble can loop
  and curl; the needle ignores all of it except direction. Introduces the winding number as a
  thing first, its name second.

### P3. The lamp at the pin and the round wall (the same count, playful)
- **Frame**: a lamp at the pin, a circular wall far out; the pen is a little bead that casts a
  shadow on the wall.
- **Motion**: pen moves, shadow runs round the wall, sometimes back and forth; total laps of
  the shadow = winding number.
- **Proves**: only direction matters (p/|p|); the shape of the scribble is irrelevant. It also
  shows that the shadow is undefined exactly when the pen sits on the lamp, the single way the
  count can break. Lamppost joke ties to P6.

### P4. The tripwire (counting without watching the whole lap)
- **Frame**: a ray from the pin out to the edge of the frame (a laser beam).
- **Motion**: the pen's trail crosses the beam; each crossing flashes, +1 (crossing
  counterclockwise) in one colour, −1 in another. The running sum is the winding number.
- **Proves**: you can count a tangled curve by counting signed crossings of any ray; the petals
  that do not enclose the pin cross the beam twice with opposite signs and cancel. Rotating the
  beam to a different direction gives the same total: invariance seen.

### P5. Rubber band and nail (homotopy in the hand)
- **Frame**: a board with one nail; a rubber band looped round it 1, 2, then 3 times.
- **Motion**: hands stretch the band into wild shapes (it becomes a spirograph curve!); it
  cannot come off unless lifted over the nail. Then the band is let go and snaps into a tight
  coil of n turns.
- **Proves**: winding survives stretching; the only way to change it is to pass the band over
  the nail. Physical intuition for "can only change by crossing the pin".
- Serves the vehicle: the final snap can be a spirograph curve relaxing into a circle traced n
  times (P11).

### P6. The dog-walking lemma (the biggest arm wins)
- **Frame**: walker (the end of the biggest arm alone), dog (the real pen), leash (the rest of
  the arms, drawn as a stretchy line from walker to dog), lamppost at the pin.
- **Motion**: two cases. Big R: the walker is the z^n arm's tip, far out, going round n times;
  the leash (all lower arms) is short; the dog follows, winding n times. Small R: the walker is
  the constant arm a_0, standing still; the leash (all the spinning arms) is short; the dog
  shuffles near the walker and never goes round the post: 0. A ring of radius |walker − post|
  is drawn round the walker to show the leash never reaches the post.
- **Proves**: if the leash is always shorter than walker-to-post, the dog cannot get to the
  other side of the post without the walker, so they wind the same number of times. For A:
  leash 3R^2 + 1 < R^5 once R > 1.509; leash R^5 + 3R^2 < 1 once R < 0.561.
- Worked numbers on screen: at R = 3, walker 243 from post, leash at most 28; at R = 0.3, walker
  1 from post, leash at most 0.27.
- Delight: for A the outer bound 1.509 *is* the outermost root (the real root −1.509): the leash
  is exactly taut at the moment the dog touches the post. The lemma is sharp here.

### P7. The radius knob and the staircase (the whole argument in one graph)
- **Frame**: the spirograph owns the frame; along the bottom a slim graph, R across, winding
  number up. A knob dial in a corner.
- **Motion**: R turns slowly up; the trail morphs (petals bloom, collapse, curls appear); the
  winding stays flat, drawing flat steps; at each zero radius the trail swipes over the pin,
  the needle (P2) spins wildly for an instant, and the step jumps. For A: 0 → 2 → 4 → 5; for B:
  0 → 1 → 2 → 3 at R = 1, 2, 3.
- **Proves**: the count is constant between crossings and jumps only at them; zeros exist because
  the staircase has to get from 0 to n. Counting the risers counts the zeros.

### P8. Two planes: the circle sweeps the zeros, the pen swipes the pin
- **Frame**: split for a short stretch (or picture-in-picture): left the z-plane with the circle
  |z| = R growing and the zeros as small marked dots; right the spirograph.
- **Motion**: the circle grows; whenever it passes through a zero dot, that dot flashes, and in
  the same frame the pen on the right touches the pin.
- **Proves**: "the pen touches the pin" and "the circle passes over a zero" are the same event
  (p(z₀) = 0 at the moment z = z₀ on the lap). The left panel is the root you never had to solve
  for.

### P9. The sleeve and the flagpole (homotopy as a 3D surface)
- **Frame**: 3D. Stack every curve p(Re^{it}) at height R: a twisted sleeve (trumpet) rising out
  of the plane. The pin becomes a vertical flagpole through the origin.
- **Motion**: camera orbits slowly; a horizontal slicing plane slides up the sleeve, showing the
  spirograph curve at that R (P1) as a glowing ring on the sleeve. The pole pierces the sleeve at
  bright points.
- **Proves**: the knob is a continuous deformation (homotopy) of the loop; the slices can only
  change their winding round the pole where the pole pierces the sleeve, and those piercings
  are the zeros (one per root for B; two at the same height for A's conjugate pairs).
- Fills frame as one breathtaking object: candidate showcase segment late in the video.

### P10. The spiral staircase / parking ramp (why the count is whole)
- **Frame**: the needle's angle lifted to a helix: a spiral ramp above the pin, one floor per
  full turn. The pen's direction is a car driving up and down the ramp.
- **Motion**: the pen does a lap downstairs (closed loop); upstairs the car drives an open path
  and ends a whole number of floors above where it started (5 floors for A at R = 3; 0 at R = 0.3).
  As R changes, the car's ending floor cannot slide between floors, since the pen ends where it
  started so the car must end directly above the start: some whole floor.
- **Proves**: the winding is an integer (closed loop → whole floors) and changes continuously
  with R except when the needle is undefined: so it is constant. The car's end jumps a floor
  exactly when the pen passes through the pin (near crossing, angle swings at thousands of
  degrees per unit time; the ramp segment goes vertical).
- Equivalent flat version: the unwrapped angle graph, angle against t over one lap; its
  endpoint sits on gridlines 0°, 360°, ..., 1800°.

### P11. Lasso pulled tight (every loop is secretly a coil)
- **Frame**: the full spirograph trail for A at R = 3.
- **Motion**: the trail relaxes without touching the pin (a smooth homotopy), curls straighten,
  petals shrink, until it is a perfect circle traced exactly 5 times, five glowing rings stacked
  (drawn slightly offset so the five are visible).
- **Proves**: a loop's whole topological story round a pin is one integer; any two loops with the
  same integer can be stretched into each other. The flourish: at R = 3 the machine looks like
  z^5 traced lazily.

### P12. Wild shape, same number (morph gallery)
- **Frame**: the spirograph at many R between 0.6 and 1.4 for A (all with winding 2), shown as a
  continuous morph or a filmstrip of trails dissolving into each other.
- **Motion**: the knob sweeps through a range with no zero radius; the drawing changes beyond
  recognition; the tally stays frozen at 2.
- **Proves**: stretching never changes the count. Contrast beat with P7's jumps.

### P13. Moving pin (every value hit n times)
- **Frame**: R fixed large (3), the curve fixed; the pin is dragged around the plane by a hand.
- **Motion**: pin goes anywhere inside the big loop's reach; the tally reads 5 every time.
  Shrink R and the pin is left outside more of the drawings.
- **Proves**: p(z) = c has n solutions for every c, not just c = 0. The polynomial covers the
  plane n times. (Checked: pins at 0, 2 + i, −5i, 10 all give 5 at R = 3.)

### P14. Domain colouring as a field of needles
- **Frame**: the z-plane in phasor's prism domain colouring of p (hue = direction of p(z), i.e.
  the needle's direction at every z at once). The circle |z| = R drawn on top.
- **Motion**: the circle grows; the hues along it run through the wheel 0, then 1, 2 ... times;
  zeros are where every colour meets. Each time the circle swallows a colour-meeting point, the
  hue count along the circle rises by one.
- **Proves**: winding number = how many times the colours cycle round the circle; zeros are the
  only places colours can all meet. The needle (P2) for every point at once.

### P15. The backwards-arm machine (where the theorem needs polynomials)
- **Frame**: the spirograph again, but one arm glows a warning colour and spins the wrong way
  (z̄, clockwise).
- **Motion**: small R: the backwards arm dominates and the pen winds −1 times. Large R: z^3 wins,
  +3. Staircase: −1 → 3 in one jump at R = √3, where **four** zeros cross at once, plus the zero at
  0 already inside. Five zeros from a "degree 3" machine.
- **Proves**: existence still holds (the count must change), but *counting* needs every arm
  to spin forwards: a backwards arm is a mirror, and mirrors make crossings that count
  backwards. Shows that "polynomial" is doing real work.

### P16. Zoom into a crossing (why every jump is upward)
- **Frame**: a tiny window round the pin at the moment R ≈ a zero radius, magnified until the
  curve looks like a straight line.
- **Motion**: as R crosses the zero radius, the near-straight piece of curve sweeps across the
  pin like a windscreen wiper, always in the same direction (left to right relative to its
  travel), and the needle count goes up by 1. Beside it, the z-plane zoom: near the zero the
  circle looks straight, and p looks like multiplying (z − z₀) by one complex number (rotate and
  scale: no flip), so the image of the sweep keeps its handedness.
- **Proves**: polynomials preserve orientation locally, so each simple zero adds exactly +1;
  multiplicity m adds m (p ≈ c(z − z₀)^m spins m times as fast).

## 4. Ways of seeing each insight

**Winding number is a whole number and stretching does not change it**
- Needle turns (P2); shadow laps (P3); signed tripwire crossings (P4); floors on the spiral ramp
  (P10); colour cycles (P14); how many coils the lasso snaps to (P11).
- Physical: rubber band on a nail (P5); a dog's leash wrapping a lamppost; a hose coiled round a
  tree; a yo-yo string on a finger; the cord of an old phone wrapped round a post.

**It can only change when the curve crosses the pin**
- The needle is undefined only at the pin (P2/P3: lamp can't throw a shadow of a bead sitting on
  it).
- The car on the ramp can't slide between floors (P10).
- "A whole number that only changes a little at a time" (spoken; the integer can't drift).
- Pierce points of the flagpole (P9).

**Biggest arm wins**
- Dog and leash (P6); a cart pulled by a horse that goes round a tree; Moon round Earth round Sun
  (the Moon winds round the Sun once a year because its leash to Earth is shorter than Earth's to
  the Sun; physical connection).
- Numbers: walker distance vs leash length, side by side, as R turns (the leash bar must stay
  shorter than the walker bar).

**Zeros are where the pen touches the pin**
- Two planes (P8); domain colouring meeting points (P14); flagpole piercings (P9).

**Count goes up, never down**
- Zoom into the crossing (P16); staircase only rising (P7); the backwards arm as the exception
  (P15).

## 5. The math

Named results, each built from a picture:
1. **Winding number** w(R) of the curve p(Re^{it}), t from 0 to 2π, round 0: "turns of the needle".
   Written on screen as a symbol only after it is the needle: w = 0, w = 5.
2. **"Can't change without crossing"**: if the curve never passes through 0 while R goes from
   R₁ to R₂, then w(R₁) = w(R₂). Reason: w is a whole number, and a small turn of the knob moves
   the needle's total angle only a little (only fails near the pin). Spoken, not a formal epsilon.
3. **Dog-walking lemma**: if |dog − walker| < |walker − post| at every moment, they wind the same
   number of times. Applied: |a_{n−1}R^{n−1} + ... + a₀| ≤ |a_{n−1}|R^{n−1} + ... + |a₀| (tip-to-tail
   arms can't reach further than their lengths added; the viewer knows this from arrow addition,
   the triangle inequality) < |a_n|R^n for R big.
4. **Ledger line (FTA)**: w(small) = 0, w(big) = n, so the pen touches the pin somewhere: p(z₀) = 0.
5. **Counting**: w(R) = number of zeros inside |z| < R. (The viewer sees this; the person knows it
   as the argument principle; the video can name it "the argument principle" once, as a label,
   and leave the integral out. Saying what is left out: "the proof of exactly-one-step-per-zero
   uses calculus we will skip; here is the picture of why".)

Worked numbers the viewer can check:
- A at R = 3: z^5 arm length 243; other arms 3·9 + 1 = 28; 28 < 243, so w = 5.
- A at R = 0.3: constant arm 1; others 0.3^5 + 3·0.09 = 0.272; so w = 0.
- A leash bounds: zeros all live in 0.561 < |z| < 1.509 (actual 0.575 and 1.509: the outer bound
  is exact, the real root −1.509).
- B: zeros at radii 1, 2, 3; staircase 0, 1, 2, 3. Leash bounds 0.771 < |z| < 4.31: a guarantee,
  not a detector (loose here).
- Total needle angle on A at R = 3: 5 × 360° = 1800°.
- Near a crossing the needle whips round: for A at R = 0.575 the needle turns at ~7,600 rad per
  unit of t (vs ~6 at R = 0.5); minimum distance pen to pin 0.0003.

Results the viewer already knows, written beside:
- z^k turns k times as fast as z (their arrow picture): the z^n arm alone winds n times.
- Multiplying by a complex number rotates and scales (no mirror): why crossings count up.
- Conjugate pairs from the quadratic formula (x^2 + 1 → ±i): why A's count jumps by 2.
- Triangle inequality from tip-to-tail arrows: the leash bound.
- From ODEs: characteristic polynomial r^n + ... has n roots (counted with repeats), which is
  why an nth-order ODE has n e^{rt} solutions. FTA is the promise their ODE course relied on.
- From linear algebra: every n×n matrix has an eigenvalue over C because det(A − λI) is a
  degree-n polynomial; this video is why.

## 6. Cases to test it on

1. **z^n alone** (one spinning arm): w = n for every R > 0; only zero at 0 (multiplicity n);
   staircase jumps from 0 to n at R = 0 in one riser of height n. A repeated root seen.
2. **z^2 + 1**: the polynomial with no real roots; w = 0 for R < 1, 2 for R > 1; both roots (±i)
   cross at R = 1 together: the double jump in its simplest form.
3. **A = z^5 + 3z^2 + 1**: 0, 2, 4, 5. Double jumps at 0.575 and 1.415, a single at 1.509.
4. **B = (z − 1)(z − 2i)(z + 3)**: 0, 1, 2, 3 at radii 1, 2, 3; a clean one-per-step staircase.
5. **Petals are not windings**: 1 + 0.5 z^5 at R = 1 draws five loops round the point 1 and
   winds 0 times round the pin; z + 0.3 z^6 at R = 1 has five little curls and winds once (its
   other five zeros sit at radius 1.272). Counting loops by eye fails; the needle doesn't.
6. **A constant** (no spinning arms): never touches the pin unless it is 0; w = 0 always; there
   is no theorem to prove (degree 0). Why n ≥ 1 matters.
7. **Backwards arm** C = z^3 − 3 z̄: −1 → 3, five zeros: counting breaks without polynomials.
8. **Moving the pin**: pins at 2 + i, −5i, 10 all give 5 at R = 3: every value is hit 5 times.
9. **R exactly on a zero radius**: the curve passes through the pin; the needle is undefined at
   that instant; the count is undefined. The knob must not stop there.

## 7. Connections

- **Mathematics**: winding number / degree of a loop; homotopy; the fundamental group of the
  punctured plane is the integers (don't name it; picture P11 is it); the argument principle and
  Rouché's theorem (the dog-walking lemma is Rouché in costume); Brouwer's fixed point theorem
  (same kind of argument: a whole number that can't change); the hairy ball theorem; domain
  colouring; covering spaces (the ramp P10).
- **ODEs/linear algebra**: n roots of a characteristic polynomial; every matrix has a complex
  eigenvalue; eigenvalues move continuously as a matrix changes (the zeros on the left of P8
  sliding as coefficients change).
- **Physical world**: dog and lamppost; rubber band on nail; Moon's path round the Sun (a
  real-world epicycle whose winding is decided by the bigger arm); a tetherball wrapping a pole;
  a cable wound on a reel; Nyquist stability (an EE callback the person knows: count
  encirclements of −1 to count unstable poles; the spirograph is a Nyquist plot).
- **Fourier**: a polynomial on a circle is a finite Fourier series with only non-negative
  frequencies; the winding of the analytic signal; "biggest arm wins" = dominant harmonic.

## 8. Things that can be heard

1. **Needle clicks**: a click each time the needle passes "north" (crosses the tripwire), high
   pitch for +1, low for −1. Small R: no clicks or click-unclick pairs; big R: five clicks per
   lap, an even rhythm. The count is heard as a rhythm, so a viewer can hear the step from 2 to
   4 clicks per lap.
2. **The pitch of the winding**: run the lap at an audio rate f₀ and play only the needle's
   direction (p/|p| as a stereo I/Q tone). Its average pitch is w·f₀: the polynomial plays the
   harmonic series as the knob turns. B steps through f₀, 2f₀, 3f₀ (octave, then a fifth above);
   A skips (0, 2f₀, 4f₀, 5f₀). Silence (a DC drone) for small R.
3. **A whoosh at each crossing**: when the curve sweeps over the pin, the needle's speed spikes
   (thousands of times its usual rate): a chirp or swish marks every zero. The zero is heard.
4. **Rubber band twang**: a pluck when the lasso (P11) snaps tight into n coils, its pitch set by
   n.
5. **The tally**: a soft mechanical counter tick (like a row counter on a knitting needle) at
   each completed turn.

## 9. Transitions

1. **Spirograph → needle**: the pin appears at the centre of the spirograph, then sprouts a
   needle that follows the pen (P1 → P2).
2. **Needle → ramp**: the needle's tip leaves a trail that lifts off the plane into a helix
   (P2 → P10); returning, the helix squashes flat back onto the needle's ring.
3. **Knob → sleeve**: each frame of the knob sweep (P7) leaves its curve behind as a ghost; the
   ghosts rise into 3D and fuse into the sleeve (P7 → P9). The staircase graph tips up to become
   the sleeve's height axis.
4. **Spirograph → dog walk**: the biggest arm thickens and becomes the walker; all the other
   arms fold into one stretchy leash (P1 → P6).
5. **Curve → lasso**: at R = 3 the trail relaxes into five circles (P11), which then are revealed
   to be z^5 alone: the other arms shrink to nothing.
6. **Image plane ↔ domain plane**: the camera slides sideways from the pen's plane to the z-plane
   with the circle and the zeros (P8), or the domain colouring fades in under the circle (P14).
7. **Rubber band in the hand → glowing trail**: the physical band dissolves into the spirograph
   trail of the same shape (P5 → P1).

## 10. Endings

1. **The staircase complete**: the knob turned all the way, the staircase 0 → n drawn, each riser
   labelled with the root it found; the sleeve (P9) with its pierce points glowing, slowly
   orbiting. "Every polynomial, n roots, and we never solved one."
2. **The lasso**: a huge, chaotic spirograph trail pulled tight into n perfect coils (P11); the
   ledger column beside it reads the chain of results.
3. **The moving pin**: the pin wanders freely over a big spirograph that always reads n: "not
   just 0: every number is hit n times." The polynomial wraps the plane round itself.
4. **Back to the opening toy**: the viewer's first prediction ("how many times round the pin?")
   is answered: it depends on the knob, and the places where the answer changes are the roots.
5. **Where the look breaks, as the coda**: a real plastic spirograph has fixed gears and no
   radius knob; ours changes the arm lengths |a_k|R^k as R turns. Show the plastic toy's
   hypotrochoid (one fixed R) and say: the toy draws one slice of the sleeve; the theorem lives in
   watching all the slices at once.
6. **The backwards arm**: end on the cheating machine (C) as a question: why must the arms spin
   forwards? Leave the viewer with the mirror.

---

## How the lens serves the spirograph vehicle

- The spirograph stays the main stage: the pin (P1), needle (P2), tripwire (P4) and staircase
  (P7) are overlays on it, not replacements. The dog walk (P6) is the spirograph with its arms
  regrouped (biggest arm vs the rest). The sleeve (P9) is every spirograph drawing at once.
- **Where the look breaks**: (a) the radius knob (arm lengths |a_k| R^k grow at different rates,
  impossible with fixed gears); (b) the arms are rigid with complex starting angles arg a_k;
  (c) the toy has no pin: the pin is our addition and is where the whole story happens.

## Checked numbers (NumPy)

- A winding at R = 0.3, 0.5, 0.8, 1.2, 1.45, 2, 3: 0, 0, 2, 2, 4, 5, 5. Zero radii 0.575 (x2),
  1.415 (x2), 1.509. Nondecreasing across 300 sampled R from 0.05 to 3; values {0, 2, 4, 5}.
- A leash bounds: R^5 = 3R^2 + 1 at R = 1.5094 (equals the outermost root, real root −1.509);
  1 = R^5 + 3R^2 at R = 0.5611.
- B coefficients from np.poly([1, 2i, −3]): z^3 + (2 − 2i)z^2 + (−3 − 4i)z + 6i; winding 0, 1, 2, 3
  at R = 0.5, 1.5, 2.5, 3.5; leash bounds 0.771 and 4.311.
- 1 + 0.5z^5 at R = 1: winding 0. z + 0.3z^6 at R = 1: winding 1; outer zeros at radius 1.2723.
- C = z^3 − 3 z̄: winding −1 at R = 0.5, 3 at R = 3; zeros 0 and √3·i^k (k = 0..3), residuals ~1e−15.
- A at R = 3 round pins 0, 2 + i, −5i, 10: winding 5 each.
- A near crossing: max needle speed 6.2 (R = 0.5), 112 (0.57), 7577 (0.575), 118 (0.58), 9.3
  (0.65); min |p| on the circle 0.0003 at R = 0.575.
- Other complex-coefficient variants of A have distinct zero radii but the outer three crowd
  together (e.g. z^5 + 3z^2 + iz + 1: 0.434, 0.747, 1.354, 1.497, 1.521); B is the cleaner
  single-jump case.
