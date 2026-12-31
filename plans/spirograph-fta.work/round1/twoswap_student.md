# Round 1: 2swap student (craft)

Lens: what would 2swap do with this? He picks a toy for fun that secretly carries the real
geometry (billiards for many-dimensional geometry), lets one full-frame picture keep the
stage while a single parameter turns, shows sameness by putting two things side by side,
draws the whole space of configurations at once, runs a quest ("can I find a table where the
ball never comes back?"), and late in the video does something dumb and wonderful (Connect 4
in block-game redstone). Narration is playful and first-person: "I wanted to know...", "so
I cheated", "this is where it gets silly".

The vehicle stays the spirograph throughout: a chain of arms, arm k spinning k times per lap,
a pen at the tip, a pin at the centre, and a radius knob.

Numbers used below were checked in a scratch script (numpy, winding counted by unwrapping the
pen's angle over one lap); "checked" marks them.

---

## 0. What 2swap would do (the lens in one page)

- **The toy is the proof, not an illustration of it.** Billiards wasn't a metaphor laid on
  top of the geometry; the ball really traced it. Here the pen really draws p(Re^{it}) and
  the count of loops really is the number of zeros inside. Never cut away from the toy to
  "now the real math": the real math is said *over* the toy, and the toy's parts get the
  symbols (arm k gets a_k z^k, the pin gets 0, the knob gets R).
- **One knob, one stage.** The hyperbolic-billiards clip is one polygon fixed at centre
  while everything around it changes shape for 40 seconds. Our equivalent: the pin fixed
  at centre, the pen's curve morphing continuously as the radius knob turns from tiny to
  huge. That is the showcase segment. Everything else in the video either sets it up or
  explains what we just watched.
- **Side by side, the sameness seen.** Left: the z-plane with the circle |z| = R and the
  zeros as little gems. Right: the spirograph drawing. When the circle on the left rolls
  over a gem, the curve on the right snags on the pin. Nobody has to say "these are the same
  event"; the viewer sees both happen on the same frame.
- **All configurations at once.** Every radius at once (stack the curves into a sculpture);
  every centre at once (a map of counts); every polynomial in a family at once (a map whose
  borders are, absurdly, drawn by another spirograph).
- **A quest.** "Is there a polynomial with no zeros at all? Let's try to build one." The
  viewer and narrator design spirographs trying to cheat the count, and every attempt fails
  at the same place: the curve has to cross the pin.
- **The dumb stunt, late.** Make the knob physical: an analogue synth driving an
  oscilloscope (the person's EE background); a clock with the minute hand mounted on the tip
  of the hour hand; a teacup ride; a dog on a leash round a tree. Pick one, commit to it.
- **Playful voice, honest seams.** "A real Spirograph can't do this. I checked. I bought
  one." Say where the look breaks (fixed gears, no knob; real Spirograph arms spin
  *backwards*), and make the break a joke that teaches.

---

## 1. Opening questions (14)

1. "Here's a spirograph. I'm going to turn this knob. How many times will the pen go round
   the pin when I'm done?" (Predict: the viewer guesses; the answer is the degree.)
2. "Can you build a polynomial with no roots?" x^2 + 1 seems to manage it on the real line.
   "Let's give it a fair chance: we'll let it use complex numbers too, and we'll hunt for its
   roots with a toy."
3. "Why does every polynomial of degree 5 have exactly 5 roots? Your teacher told you. Did
   anyone ever show you?" (The honest skeptic opening: the theorem everyone quotes and
   nobody saw proved.)
4. "This drawing loops 5 times. This one loops 0 times. They're drawn by the same machine.
   What changed?" (Two finished drawings side by side, cold; the knob is the reveal.)
5. "A toy from 1965 knows something Gauss spent his doctorate on." (Gauss 1799; playful
   overclaim, then earn it.)
6. "Watch the pen. Does it ever pass through the pin?" (Hold on the knob turning; the snags
   are the only exciting moments; viewer learns to wait for them before knowing why.)
7. "I wanted a spirograph with a radius knob. They don't make one. So I made one, and it
   turned out to be a root finder." (Quest/maker opening, 2swap's first-person energy.)
8. "Your clock is a spirograph." Mount the minute hand on the tip of the hour hand: how
   many times does the minute-hand tip go round the centre in 12 hours? (1 or 12, depending
   on which hand is longer. Checked: a z + b z^12 with (a, b) = (1, 0.5) loops 1, with
   (0.5, 1) loops 12.)
9. "Take a chain of spinning arms: one still, one turning once, one turning twice, ...
   Which arm decides where the pen ends up?" (Answer: depends on the knob, and the handover
   from one boss arm to another is where the zeros live.)
10. "Is there a place in the plane where this polynomial is zero? I can't solve it. But I can
    *count* its zeros without finding a single one." (Counting without finding is the
    surprising promise.)
11. "Here is z^5 + 3z^2 + 1. The quadratic formula has no cousin for degree 5. How do we
    know it even has a root?" (Abel-Ruffini as a one-line tease, not a lecture.)
12. "Pick a circle. Tell me how many roots are inside it, without solving anything." The
    game show version: contestants guess, the spirograph answers.
13. "Do you think the pen could loop round the pin two and a half times?" (No: it has to
    come back to where it started. Whole numbers only. That single fact carries the proof.)
14. "Does the spring settle down?" An ODE viewer's opening: x'' + x' + x = 0. "We'll answer
    it with a spirograph." (Connects to the Mikhailov/Nyquist branch below.)

---

## 2. Destinations (8; the obvious first)

1. **Every polynomial of degree n has n complex zeros** (counted with multiplicity), and the
   viewer can say why: the pen loops 0 times on a tiny circle and n times on a huge one, the
   count is a whole number, and a whole number can only change when the curve passes
   through the pin, which is a zero.
2. **Counting without finding.** You can know how many zeros are inside a loop without
   knowing where any of them are. The loop count (winding number) is a zero detector.
3. **Whole numbers can't drift.** A quantity that is always a whole number and changes
   smoothly with a knob must stay constant until something breaks. The viewer leaves with
   this as a tool, not just a step (rubber band on a peg).
4. **The biggest arm wins.** At small R the constant term rules, at large R the top power
   rules; in between, power changes hands, and each handover is a zero. The viewer feels why
   "degree n" means "n": it's how fast the fastest arm spins.
5. **Real coefficients make zeros come in pairs.** The count jumps by two at once when the
   coefficients are real (0, 2, 2, 5 for z^5 + 3z^2 + 1), because the circle meets a zero
   and its mirror image at the same moment. The viewer *sees* conjugate pairs as a
   double snag.
6. **A polynomial on a circle is a finite Fourier series.** The arms are harmonics; the
   spirograph is a sum of rotating phasors, exactly the epicycles they know from Fourier.
   The viewer's signals course and their algebra course turn out to be one picture.
7. **Stability is a spirograph question.** Walk the polynomial up the imaginary axis
   instead of round a circle and the same loop-counting tells you whether an ODE's
   solutions decay (Mikhailov's criterion; Nyquist plots in EE are a cousin). The viewer's
   ODE course gets a new tool.
8. **Where the toy lies, and why that's fine.** A real Spirograph's small gear spins
   *backwards*, so it draws a e^{it} + b e^{-ikt}, which is not a polynomial; backwards arms
   count something else (poles). The viewer leaves knowing exactly which part of the toy was
   idealised, and gets a glimpse of the next theorem.

---

## 3. Central pictures (14)

Each: how it fills the frame, how it moves, what it proves.

1. **The knob turn (showcase).** Full frame, midnight black. The pin is a bright point at
   dead centre. The chain of arms (one per term, each its own colour, arm k tinted by k)
   starts at the origin with the still constant arm a_0, so the rest of the chain hangs off
   a point away from the pin. The pen leaves a glowing trail coloured by time along the lap.
   *Moves:* a radius knob (a dial in a corner, or just R ticking in a small readout) turns
   slowly from 0.1 to 3 over ~40 s. Each lap is redrawn as R changes: the trail morphs from
   a tiny wobble around a_0 (not enclosing the pin) through tangles to a big five-lobed
   rosette looping the pin five times. A loop counter in the corner ticks 0 → 2 → 2 → 5
   (z^5 + 3z^2 + 1, checked at R = 0.3, 0.8, 1.2, 3). *Proves:* the count starts at 0, ends at
   n, and changes only at moments where the trail touches the pin.

2. **Side by side: circle and drawing.** Frame split down the middle, two planes on one black
   field. Left: z-plane, the circle |z| = R as a ring, the five zeros of z^5 + 3z^2 + 1 as gems
   (pairs at modulus 0.575 and 1.415, one at 1.509 on the negative real axis, checked). Right:
   the spirograph. A dot runs round the left circle at the same speed as the pen runs round
   the right drawing. *Moves:* the knob grows the ring; when the ring rolls over a gem, the
   gem flashes and on the right the curve snags on the pin at the same instant. *Proves:* a
   snag on the right is exactly a zero on the circle on the left (p(z) = 0 means the pen is
   at the pin). Sameness seen, not stated.

3. **Every radius at once: the spirograph tower.** 3D, the camera orbiting slowly. Each lap's
   curve is stacked at height R, so the drawings form a twisted tube rising out of the
   plane; the pin becomes a vertical glowing pole. *Moves:* the tower grows upward as the
   knob turns, then the camera circles it. Where the tube is pierced by the pole there is a
   bright bead: those beads sit at heights 0.575, 1.415, 1.509. Below the first bead the
   tube doesn't wrap the pole; above the last it wraps it five times like a candy cane.
   *Proves:* the whole history of the knob in one object; the zeros' moduli are literally
   the heights where the pole goes through the skin.

4. **The rubber band on a peg.** A short interlude picture, full frame. A rubber band looped
   twice round a peg on a board. *Moves:* a hand (or an invisible force) stretches and wiggles
   the band every which way; the count of loops stays 2 until the band is lifted over the
   peg. *Proves:* the winding count can't change by smooth motion unless the loop crosses the
   point. (Introduces the idea before the name "winding number".)

5. **Who's the boss arm? (the handover).** Full frame, the arm chain drawn thick, each arm's
   length shown as a bar in a little bar chart along the bottom: |a_k| R^k. *Moves:* as R
   grows the bars grow at different speeds (on a log scale they are straight lines with
   slopes 0, 1, ..., n: arm k grows k times as fast). The longest bar is lit gold. At small R
   the a_0 bar is gold and the pen sits in a little disk around a_0, never touching the pin.
   At large R the z^n bar is gold and the pen follows z^n round n times. *Proves:* the two
   ends of the knob, 0 loops and n loops; and why n: the fastest arm turns n times.

6. **The dog on a leash (Rouché, played for laughs).** Full frame, a park seen from above. A
   tree at the centre (the pin). An owner walks the path of the top arm alone, R^n e^{int},
   going n times round the tree. A dog on a leash (the leash = all the other arms added up)
   follows. *Moves:* when the leash is shorter than the owner's distance to the tree, the
   dog can never get to the other side of the tree, so it circles exactly as often as the
   owner. Shrink R and the leash grows relatively until the dog can duck round the tree: now
   counts can differ. *Proves:* the large-R count is n, rigorously: |rest| < |a_n z^n| on the
   circle means pen and top arm wind the same. For z^5 + 3z^2 + 1 the leash test passes for
   R above 1.509, which is exactly the outer zero (checked: the triangle inequality is tight
   there because that zero is real and negative). For the complex example below it passes
   above R ≈ 2.31 while the outer zero is at 2.1: the leash is a sufficient test, not a
   sharp one, a nice honest beat.

7. **The tiny circle.** Zoom-in variant of 1: the pen sits close to a_0 while the other arms
   are tiny tremors. A dashed disk around a_0 of radius |a_1|R + ... + |a_n|R^n shows where
   the pen can possibly be. *Moves:* shrink R and the disk shrinks onto a_0, far from the pin.
   *Proves:* 0 loops on small circles (if a_0 ≠ 0; and if a_0 = 0, z = 0 is a zero and we are
   done anyway). For z^5 + 3z^2 + 1 this disk avoids the pin for R < 0.561 (checked); the
   first zeros are at 0.575.

8. **Every centre at once: the zero detector map.** Full frame z-plane. Instead of a circle
   round the origin, a fixed-size circle (radius 0.4, say) is slid around like a metal
   detector; each centre point is coloured by the loop count the pen makes for that circle.
   *Moves:* the map fills in pixel by pixel, sweeping; then the detector radius shrinks and
   the coloured blobs tighten. The map turns out to be a Venn diagram: a disk of radius r
   round each zero, counts adding where disks overlap. *Proves:* the count measures zeros
   inside any circle, not just origin-centred ones; shrink the detector and the zeros are
   trapped. Root finding by Battleship.

9. **Every polynomial of a family at once: the border is a spirograph.** Full frame
   c-plane for the family z^3 + c z + 1. Each point c coloured by how many of that
   polynomial's zeros lie inside the unit circle. *Moves:* the colouring sweeps in; then a
   spirograph pen with two arms (frequencies 2 and -1, equal lengths) traces the border
   between the colours, c = -e^{2it} - e^{-it}: a three-petalled curve through the origin.
   Inside the petals two zeros are inside the unit circle, outside them one (checked; the
   product of the three zeros has modulus 1, so 0 and 3 never happen). *Proves:* the
   borders of "how many zeros inside" are exactly where a zero sits on the circle, and that
   border is itself drawn by a spirograph. Silly and true.

10. **The quest board: build a rootless polynomial.** Full frame, a workbench: arms laid out
    like parts. The narrator assembles candidate spirographs to beat the theorem ("what if
    the arms all cancel?", "what if I make a_0 huge?", "what if the top arm is tiny?").
    *Moves:* each candidate runs the knob turn at speed; each one snags the pin somewhere, a
    red flash, "caught". *Proves:* the argument doesn't care about the particular
    coefficients: every attempt must cross from 0 to n.

11. **The double snag (real coefficients).** Side by side as in 2, with the left plane's top
    and bottom halves mirrored (a faint dashed real axis). *Moves:* the ring reaches a pair of
    gems mirrored across the real axis at the same instant; on the right the curve snags the
    pin twice at once, top and bottom of the drawing, and the counter jumps by 2. Then switch
    to a polynomial with complex coefficients (zeros at moduli 0.6, 1.3, 2.1: counts 0, 1, 2, 3
    at R = 0.3, 1, 1.7, 3, checked) and the jumps come one at a time. *Proves:* conjugate pairs
    are real coefficients' mirror symmetry; the drawing for real coefficients is mirror
    symmetric too (p(conj z) = conj p(z)), so its snags come in mirrored pairs.

12. **The clock spirograph.** Full frame, an analogue clock face on black, the minute hand
    bolted to the tip of the hour hand with a pen on the end. *Moves:* 12 hours run in 20
    seconds; then the hand lengths are swapped and it runs again. With the hour hand longer:
    1 loop. Minute hand longer: 12 loops. Then a "hand-length knob": at the crossover the
    trail snags the centre at 11 places at once (a z + b z^12 = z(a + b z^11): a zero at 0 and
    11 zeros on one circle). *Proves:* the knob R is the same as the ratio of arm lengths
    (arm k scales as R^k); a familiar object obeys the theorem; and degenerate cases (equal
    moduli) give simultaneous snags.

13. **The pen as a sound (spectrum strip).** Full frame drawing, with a slim strip along the
    bottom showing the n + 1 harmonics as vertical bars of height |a_k| R^k at frequencies
    0, f, 2f, ..., nf. *Moves:* as the knob turns the energy slides from the DC bar to the top
    harmonic; the pen's average turning rate is marked by a cursor that jumps between
    harmonics in step with the loop counter. *Proves:* average angular speed of the pen over a
    lap = (loop count) × (lap rate); the count is a frequency you can hear (see section 8).

14. **The landscape view (the beautiful breakdown).** 3D height field over the z-plane,
    height |p(z)|, the surface glowing with domain-colour hue for the angle of p(z). *Moves:*
    the circle |z| = R climbs the landscape as a contour on the floor; around each pit (a
    zero) the colours wheel once. Walking the circle, count colour cycles: that's the loop
    count. *Proves:* the same winding seen as colour: going round a circle you pass through
    the rainbow once per zero inside. Here the full wheel is earned, colour carrying phase.

---

## 4. Ways of seeing each insight

**Insight A: the loop count is a whole number.**
- The pen ends a lap where it started (the polynomial at t = 0 and t = 2π is the same
  input), so it has gone round the pin a whole number of times. Show a pen that "tries" to
  stop at 2.5 laps and visibly isn't at its start.
- A tally: a ray from the pin to the right, a tick each time the pen crosses it going
  anticlockwise, an untick going clockwise. The net tally is the count. (A counting rule
  the viewer can do by hand on a frozen drawing.)
- A little observer at the pin turns her head to keep looking at the pen; count her full
  turns. (Angle of p, unwrapped; the most physical definition.)

**Insight B: the count can't change unless the curve crosses the pin.**
- Rubber band on a peg (picture 4).
- Head-turner at the pin: if the pen comes close, she has to whip her head round fast; the
  only way to lose or gain a whole turn is for the pen to pass straight through her.
- Numbers: plot count vs R as a staircase; zoom into a step and it's a true jump, not a
  steep ramp, because it can't take values in between.

**Insight C: 0 on small circles, n on large circles.**
- Bar chart of arm lengths (picture 5). On a log ruler arm k extends at speed k: a race
  where the slowest arm starts with a head start and the fastest arm eventually wins.
- Dog and owner (picture 6) for large R; dashed disk around a_0 (picture 7) for small R.
- Zoom metaphor: from very far away every polynomial looks like z^n; from very close to the
  origin every polynomial looks like its constant.

**Insight D: a snag is a zero.**
- Side by side (picture 2), the same instant on both planes.
- Freeze-frame at a snag: the pen's position is p(z) for the z on the circle, and the pen is
  at 0; write p(z_0) = 0 beside the gem.

**Insight E: so there are n zeros.**
- The staircase counts: steps from 0 to n, each step a zero crossed (or several crossed at
  once, a taller step, picture 11).
- The tower (picture 3): beads on the pole.
- The quest (picture 10): every attempt to avoid them fails.

---

## 5. The math (a few named results, built from the toy)

Named on screen, each arriving from the picture first:
- **p(Re^{it}) = a_0 + a_1 R e^{it} + a_2 R^2 e^{2it} + ... + a_n R^n e^{int}.** Built term by
  term as each arm is attached; arm k gets its colour and its R^k (from "z^k turns k times as
  fast as z", on the viewer's list). This line *is* the toy's blueprint.
- **Winding number** (the name, after the tally and the head-turner exist): written as
  "loops round the pin" first, then W(R).
- **The leash lemma** (Rouché's theorem in its dog-walking form): if |dog − owner| < |owner|
  all the way round, they wind the same number of times. One line: |a_0 + ... + a_{n-1}z^{n-1}|
  < |a_n z^n| on |z| = R. Named lightly ("mathematicians call this Rouché's theorem").
- **The fundamental theorem of algebra**: written at the end as the ledger's last line, beside
  "W(tiny) = 0, W(huge) = n, W jumps only at zeros".
- Optional callback for viewers with Fourier: the drawing is a finite Fourier series with
  coefficients a_k R^k; "the k-th harmonic".
- Optional callback for ODE viewers: characteristic polynomial of x'' + x' + x is s^2 + s + 1;
  walk s = iω from 0 to ∞ and the pen turns a quarter turn per degree, 2 × 90° = 180° (checked
  numerically, ≈ 1.99 quarter-turns at ω = 50): Mikhailov's criterion says that means stable.

Numbers the viewer can check:
- z^5 + 3z^2 + 1: loops 0, 2, 2, 5 at R = 0.3, 0.8, 1.2, 3; zero moduli 0.575 (pair), 1.415
  (pair), 1.509 (real, negative). Checked.
- Leash for z^5 + 3z^2 + 1: top arm wins for R > 1.509 (R^5 = 3R^2 + 1 there); constant wins
  for R < 0.561 (1 = R^5 + 3R^2 there). Checked. At R = 3: 243 vs 3·9 + 1 = 28, easy to check.
- Complex example with zeros 0.6e^{0.3i}, 1.3e^{2.2i}, 2.1e^{-1.9i}: coefficients ≈ 1,
  0.871 + 0.759i, 1.946 + 0.014i, −1.352 − 0.925i; loops 0, 1, 2, 3 at R = 0.3, 1, 1.7, 3.
  Checked. (Ugly coefficients: maybe pick rounder ones in the teacher step.)
- x^2 + 1: loops 0 on R = 0.5, 2 on R = 2 (checked): the two "missing" roots ±i sit at modulus 1.
- Clock a z + b z^12: 1 loop if a > b, 12 if b > a (checked); with (a, b) = (1, 0.5) the 11
  non-zero zeros sit on |z| = 2^{1/11} ≈ 1.065.
- Real Spirograph (hypotrochoid) a e^{it} + b e^{-3it}: winds +1 if a > b, −3 if b > a
  (checked). Negative counts: backwards arms.

What stays out: the formal continuity argument (said in one sentence: "a small turn of the
knob moves the drawing a little, and a whole number can't change by a little"); contour
integrals; the argument principle by name (perhaps one line for viewers who know it).

---

## 6. Cases to test it on (the come-back-to-the-same-picture list)

Each case runs on the *same* knob-turn stage, and each adds a new question:
1. **z^2 + 1** first: the "rootless" polynomial from school. On the knob turn the count goes
   0 → 2 at R = 1, double snag (top and bottom). New: "the missing roots were just off the real
   line."
2. **z^5 + 3z^2 + 1**: the brief's case. New: the count pauses at 2, then jumps to 5 by a
   double step and a single step close together (1.415 and 1.509).
3. **Complex coefficients** (moduli 0.6, 1.3, 2.1): single steps. New: one snag per zero.
4. **z^n alone** (a single spinning arm plus nothing): loops n at every R, and the circle
   always has all n zeros at 0 inside. New: the degenerate case where everything is
   piled at the origin; the count is n from the very start.
5. **(z − 1)^3**: a triple zero on one circle. New: a jump of 3 at once, multiplicity seen
   as a triple snag.
6. **The clock** a z + b z^12: 11 zeros on one circle, 11 snags at once. New: symmetry makes
   simultaneous snags.
7. **A huge constant** (z^3 + 100): the pen stays far from the pin until R ≈ 4.64 (= 100^{1/3}),
   then three snags at once. New: the zeros can be far away, but the count still has to get
   to 3.
8. **Moving the circle's centre** (picture 8): find where each zero is, not just how many.
9. **A real Spirograph** (backwards arm): negative counts. New: where the look breaks.
10. **s^2 + s + 1 up the imaginary axis**: stability. New: the same counting answers an ODE
    question.

---

## 7. Connections

- **Fourier and epicycles.** The arm chain is exactly the 3Blue1Brown Fourier-series
  drawing with only non-negative frequencies. A Fourier drawing of a closed curve that uses
  frequencies 0..n is a polynomial on a circle, so "how many times does a Fourier drawing go
  round a point" is a root count.
- **Ptolemy's planets.** Epicycles on deferents: Mars seen from Earth loops backwards
  (retrograde). A geocentric sky is a two-arm spirograph; the loops are the arms handing over.
- **Kelvin's tide-predicting machine and Michelson's harmonic analyser.** Real 19th-century
  brass machines that summed spinning arms with pulleys: the spirograph-with-a-knob almost
  existed. (Archivist to check; mention only if accurate.)
- **Torres Quevedo's algebraic machine** (1890s): a real machine that found polynomial roots
  mechanically. A stunt that already happened. (Check.)
- **Nyquist plots / Mikhailov criterion (EE, ODEs).** Walk the polynomial up the imaginary
  axis: the loop count tells stability. The person's EE class lives here.
- **Digital filter stability.** "All zeros inside the unit circle" is exactly the knob-turn
  count reaching n by R = 1. The family map (picture 9) is a stability map.
- **Kempe's universality**: linkages can draw any algebraic curve. Arms on arms are a
  linkage; a bigger cousin of the toy.
- **Topology (gentle):** the rubber band on a peg is the first idea of homotopy; the
  winding number is the first invariant. Not named beyond "winding number".
- **Hairy ball / "you can't comb a coconut"**: another "a whole number can't drift" proof.
  Possible ending tease.

---

## 8. Things that can be heard

- **The tick counter.** A soft click each time the pen crosses the ray to the right of the
  pin anticlockwise (a lower click for clockwise). In each lap you hear the count: no clicks
  at small R, two clicks per lap, five clicks per lap. At a snag the rhythm changes. You can
  hear the theorem with your eyes closed.
- **The pen as a synthesiser.** Each arm is an oscillator at harmonic k; the pen's x and y are
  left and right channels (oscilloscope XY music: the drawing *is* the sound on a scope). At
  small R it is near silence (mostly DC); as R grows the timbre brightens toward the top
  harmonic. The average turning rate of the pen is exactly (loop count) × (lap rate), so a
  tone tuned to the pen's average angular speed steps through harmonics 0, f, 2f, 5f in step
  with the count (checked numerically for one case: 2.0 turns per lap at R = 1.2).
- **The snag sting.** A small chime when the curve passes through the pin, pitched by which
  zero was crossed (gems each have a note; the conjugate pair rings a chord).
- **The clock.** Ticking, with the minute-hand pen scratching. Twelve scratches per loop.
- **Silence for the showcase**, ambient music only, the clicks as the only rhythm.

---

## 9. Transitions (no hard cuts)

- **Clock → spirograph.** The clock face fades; its two hands stay; more arms bolt on; the
  numerals dissolve into the faint ring |z| = R.
- **Drawing → side by side.** The spirograph slides right; from the pin a copy of the plane
  peels off to the left and becomes the z-plane, where the dot that drives the pen appears on
  its circle.
- **Knob turn → tower.** The camera tilts; each lap's curve lifts to height R; the 2D
  history becomes the 3D sculpture without a cut.
- **Tower → landscape.** The tube's skin melts into the height field |p| below it; the pole
  becomes the pits.
- **Bar chart → dog walk.** The longest bar becomes the owner, the sum of the others becomes
  the leash.
- **Spirograph → oscilloscope (stunt).** The black stage becomes the green phosphor of a
  scope; the arms become knobs on a synth panel; the radius knob becomes a real ganged
  potentiometer (one knob turning all gains, gain k ∝ R^k).
- **Single circle → metal detector.** The circle detaches from the origin and starts
  wandering, leaving a colour map behind it.

---

## 10. Stunts (the dumb, fun set piece late in the video)

1. **The oscilloscope synth.** n + 1 oscillators at f, 2f, ..., nf (and a DC offset), each
   through a gain, summed into the X and Y of a scope. A ganged knob sets all gains to
   |a_k| R^k. Turn it: the scope draws the knob turn, the speaker plays it, the tick counter
   is a comparator on the phase. "I built a root counter out of a synthesiser." Fits the
   person's EE past; makes the "things heard" literal.
2. **The clock with a minute hand on the tip of the hour hand.** Physical, cheap, silly; a
   fixed-ratio, two-term polynomial; swapping hand lengths swaps 1 loop for 12.
3. **The teacup ride.** The Mad Tea Party ride is arms on arms (platform, turntable, cup).
   "Does the rider ever go round the ticket booth?" A real fairground spirograph; a ride
   operator with a radius lever is the knob.
4. **People in a field.** n + 1 people holding poles end to end, each told "turn k times per
   lap", a kid with chalk at the end. Drone shot. Somebody trips: a snag.
5. **The dog and the tree.** Literal dog, literal tree, literal leash, a GPS trail. Rouché
   with a real dog. (Pure charm; could be drawn rather than filmed.)
6. **A real Spirograph, bought and failed.** "I bought one to film this. It doesn't have a
   knob. Also its gear goes backwards." Opens the "where the look breaks" beat and the
   backwards-arm count.

---

## 11. Quest structures

- **"Build a rootless polynomial."** The narrator keeps trying; each attempt is a knob turn
  that snags. Ends with the theorem as the reason every attempt failed.
- **"Find the zeros of z^5 + 3z^2 + 1 without solving it."** Knob turn to learn their radii
  (the staircase), then the metal detector to find where on those circles they sit.
- **"Make a spirograph with a knob."** Maker quest: the toy doesn't exist; build it (in
  software, then a clock, then a synth), and discover it counts roots.
- **"How many roots are inside the unit circle?"** The family map quest, which turns into a
  stability question.

---

## 12. Endings (6)

1. **The ledger reassembles over the tower.** Three lines beside the rotating sculpture:
   W(tiny) = 0, W(huge) = n, W changes only at a zero, and then the theorem. The camera
   pulls back to show the pole threaded by n beads.
2. **Back to the opening drawings.** The 0-loop drawing and the 5-loop drawing from the cold
   open, now with the five gems between them. "The difference between these two pictures is
   five zeros."
3. **The synth plays the theorem.** Knob turn one last time on the scope, eyes closed:
   0 clicks, 2, 2, 5. Fade on the 5-click rhythm.
4. **The tease past the toy.** The real Spirograph's backwards gear draws a negative count;
   "an arm that spins backwards counts something else... but that's another video." (Poles.)
5. **The clock strikes twelve.** The clock spirograph from the start, minute hand longer,
   twelve loops, the twelfth chime landing on the final snag.
6. **Every polynomial at once.** End on the family map (picture 9): a field of colours whose
   borders are drawn by spirographs, slowly morphing as a parameter changes, held long, no
   words, the beautiful breakdown's last frame.

---

## 13. Where the look breaks (say it, on purpose)

- A real Spirograph has fixed gear ratios and a fixed pen hole: no radius knob. Our arms'
  lengths |a_k| R^k all change together as R turns (arm k k times faster on a log scale);
  the closest physical thing is telescoping arms on a ganged control.
- A real Spirograph's small gear rolls inside a ring and turns *backwards*: it draws
  a e^{it} + b e^{-ikt} (hypotrochoid), a "polynomial" with a negative power. Checked: with
  k = 3 it winds +1 when a > b and −3 when b > a. Backwards arms give negative counts,
  which is a tease for poles, not a flaw to hide.
- A real pen can't pass through the pin; our snags are the whole point. The pin is a
  marked point, not an obstacle.
- Two zeros of equal modulus (always the case for conjugate pairs with real coefficients)
  make the count jump by two; say so, use it as a beat (picture 11), and use complex
  coefficients where single steps teach better.

---

## 14. Craft notes for the planners

- The showcase is picture 1 (knob turn), and its return should add something each time:
  first watched cold, then watched side by side with the gems, then as the tower, then heard.
- Count on screen as a single big integer near the pin, not a formula; W(R) only after the
  name exists.
- Colour: arm k and its term a_k z^k share a colour for the whole video; gems on the left take
  the colour of the snag chime; the pin is white.
- The first-person playful voice carries the jokes ("so I cheated and gave it a knob");
  the jokes sit on true statements.
