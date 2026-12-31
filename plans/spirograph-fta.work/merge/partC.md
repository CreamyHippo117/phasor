# Merge, part C: story, cinematographer, phasor expert, 2swap student

Merged mind map of four round-one files. Lens tags: **[story]** story, **[cine]**
cinematographer, **[phasor]** phasor expert, **[2swap]** 2swap student. Where lenses repeated an
idea, the best wording is kept and every lens that had it is tagged. Nothing is judged out.
"checked" = recomputed by that lens in a scratch script; "check" / "unchecked" = not yet.
**FLAG** = a disagreement, a hazard or a claim to verify before it goes on camera.

Running examples (checked by every lens that used them):
- **p = z^5 + 3z^2 + 1**: zero radii 0.575 (x2), 1.415 (x2), 1.509 (the real root −1.509);
  roots −1.509, 0.773 ± 1.186i, −0.018 ± 0.575i. Loops 0, 0, 2, 2, 4, 5, 5 at R = 0.3, 0.57,
  0.8, 1.2, 1.45, 1.52, 3. [story][cine][phasor][2swap]
- **q = z^5 + 3z^2 + 0.4i z + 1** (one complex coefficient): zero radii 0.514, 0.642, 1.386,
  1.448, 1.511; loops 0, 1, 2, 3, 4, 5 at R = 0.3, 0.62, 0.7, 1.42, 1.45, 1.6. [phasor]

---

## 1. Opening questions

**Prediction / guess games**
- "Here's a spirograph. I'll turn this knob. How many times will the pen go round the pin when
  I'm done?" Lock in a guess (0 to 5? 0 to 1? stays put?). [story][cine][phasor][2swap]
- "This drawing loops 5 times, this one 0. Same machine. What changed?" Two finished drawings
  cold; the knob is the reveal. Variant: a rosette, then the same toy on a smaller circle and
  the pin is suddenly outside. [cine][2swap]
- "Where is the pen when the knob is at zero?" (A dot at a_0.) "Now make it as big as the
  screen." (n fat loops.) Then: what happened in between? [cine][phasor]
- "0 loops at the start, 5 at the end. How did it get from 0 to 5?" / "What happens in
  between? The knob is continuous, the count is whole: where does it jump, and what must
  happen at that moment?" The question the proof answers. [story][cine]
- "Could the pen loop round the pin two and a half times?" (No: it ends where it started.
  Whole numbers only; that one fact carries the proof.) [2swap]
- "Watch the pen. Does it ever pass through the pin?" Viewer learns to wait for snags before
  knowing why. [2swap]
- "Pick a circle. Tell me how many roots are inside, without solving anything." Game-show
  version. [2swap]

**Skeptic / existence**
- "You've used this theorem twice without proof": ODE characteristic roots always gave n
  exponentials; linear algebra always had eigenvalues over C. Who checked? / "Your teacher told
  you degree 5 has 5 roots. Did anyone ever show you?" [story][2swap]
- "There is no formula for degree 5. So how does anyone know it has five roots?" / "Can you
  count something you can't find?" (z^5 − z − 1, or p itself; Abel-Ruffini as a one-line
  tease.) [story][cine][phasor][2swap]
- "Is there a place where this is zero? I can't solve it, but I can *count* its zeros without
  finding one." [2swap]
- "Why five? Why exactly n roots, not 'at least one'?" [phasor]
- "x^2 + 1 has no roots. Or does it? Where did its two roots go?" Toy goes 0 → 2 at exactly
  R = 1, a double flash at the pin. [cine][phasor][2swap]
- "Why does the line lie?" Odd degree must cross the axis; x^2 + 1 floats above forever. What
  does the second dimension buy? [story]
- "Does i need a sibling?" Will z^4 + iz + 7 force a new number, and another, forever? (Never.)
  [story]
- "Where are the roots of a real polynomial?" Most guess "on the real line"; for p four of five
  are not. [story]
- "Is the double root cheating? z^2 has one root; why say two?" [story]
- "Why a theorem of *algebra* when no algebra proves it?" Every proof uses continuity; it's
  secretly about loops. [story]

**Dares and quests**
- "Can you build a spirograph that never touches the pin?" / "Can you build a polynomial with no
  roots?" (allowed complex numbers too). The video is the proof you can't. [cine][2swap]
- "Can the pen go from looping twice to three times without touching the pin? Drag it and
  fail" (interactive slider, `scene.control`). [phasor]
- "Find the hidden mines": zeros hidden in the plane; one tool, a growable circle and a dial
  saying how many are inside. / "I've hidden a polynomial's roots; watch the toy on circles of
  your choice; find them." [story][phasor]
- "I wanted a spirograph with a radius knob. They don't make one. So I made one, and it turned
  out to be a root finder." (first-person maker opening) [2swap]

**Physical hooks**
- "Can a loop just let go of the pin?" / "A rubber band loops twice round a nail: get it to once
  without lifting it over." (The whole proof is this question.) [story][cine]
- "A dog on a leash walks round a lamp post; the owner goes round five times. How many times
  does the dog?" (Depends on the leash: that is the whole proof.) [phasor]
- "Your clock is a spirograph": minute hand mounted on the tip of the hour hand; 1 loop or 12 in
  12 hours, depending which hand is longer (a z + b z^12: (1, 0.5) → 1, (0.5, 1) → 12, checked).
  [2swap]
- "Big wheel, hole near its rim, on a real Spirograph: which way does it wind?" (Backwards.)
  [phasor]

**Who's in charge**
- "Five arms, one knob. Which arm is the boss, and when does the job change hands?" Point at the
  arm you think wins. (The handover is where the zeros live.) [cine][phasor][2swap]

**Silly framings**
- "A children's toy proves a 200-year-old theorem?" / "Does a spirograph know algebra?" (Honest:
  it proves existence and counts; it doesn't give roots.) / "A toy from 1965 knows something
  Gauss spent his doctorate on." (FLAG: 1965 and Gauss 1799 dates unchecked.) [story][cine][2swap]
- "What does a polynomial sound like?" Each arm a harmonic; listen to the pitch climb in steps.
  [phasor]
- "Here is a twisted horn made of every drawing this toy can make. Where does it touch the pole
  through its middle?" [phasor]
- "Does the spring settle down?" x'' + x' + x = 0, answered with a spirograph (Mikhailov
  branch). [2swap]

## 2. Destinations

1. **The theorem, sayable in three sentences**: tiny circle 0 loops, huge circle n loops, the
   count can only change when the curve passes through the pin (= a root), so n roots counted
   with multiplicity. [story][cine][phasor][2swap]
2. **Counting without finding**: loops on any circle = roots inside; a root detector usable as
   an algorithm (box in a quintic's roots by halving circles, like 2swap's bot that never
   searches the whole tree). [story][phasor][2swap]
3. **Whole numbers can't drift**: a whole-number quantity that varies smoothly is constant until
   something breaks; a tool, not just a step. [story][phasor][2swap]
4. **Why n / the biggest arm wins**: on a big circle the z^n arm is longer than all others
   together (243 vs 27 + 1 at R = 3), so the pen loops n times; the count can be read off arm
   lengths without drawing, and tie radii say roughly where roots are (0.577, 1.442 vs 0.575,
   1.415/1.509). At small R the constant rules, at large R the top power; each handover is a
   zero. [story][cine][phasor][2swap]
5. **Existence ≠ formula**: no formula for degree 5+, yet roots provably exist, are counted, and
   can be cornered as tightly as you like. [story][phasor]
6. **The complex numbers are closed**: x^2 + 1 needed i; nothing ever needs more. The number
   system is finished. [story]
7. **Mirror pairs**: real coefficients ⇒ conjugate zeros of equal modulus ⇒ the count jumps by
   two; real roots step by one. [story][2swap]
8. **Multiplicity is honest bookkeeping**: z^2 loops twice round every circle, so its one root
   counts twice because the picture says so. [story]
9. **Their courses stood on this**: characteristic polynomials, e^(rt), eigenvalues.
   [story][cine]
10. **Feel**: a polynomial on a circle IS a machine of spinning arms; z^k turns k times per lap.
    [cine]
11. **Feel**: domain colouring is the same spirograph seen from the other side; a zero is where
    every colour meets. [cine]
12. **Why polynomials**: all arms spin the same way and there are finitely many, so one arm
    bosses at large R; z̄ or e^z break it, visibly. [cine]
13. **Fourier**: a polynomial on a circle is a finite Fourier series, arm k the k-th harmonic of
    length a_k R^k; their Euler and signals course was the spirograph all along; filter zeros
    and antenna nulls are the same picture at R = 1. [phasor][2swap]
14. **Hear**: a polynomial on a circle is a chord; the knob brightens the timbre from silence to
    the n-th harmonic. [cine]
15. **Stability is a spirograph question**: walk up the imaginary axis instead of round a circle
    and the loop count says whether an ODE's solutions decay (Mikhailov; Nyquist a cousin).
    [2swap]
16. **Where the toy lies, and why that's fine**: real gears are fixed, our arms telescope at
    rates R^k; the real toy's pen arm spins backwards (a negative power, a pole at the centre),
    so it counts something else: a glimpse of the next theorem. [cine][phasor][2swap]
17. **Feel**: a children's toy carried Gauss's theorem; the twisted horn of all its drawings
    touches its axis exactly n times. [phasor]

## 3. Central pictures (fills / moves / proves)

**P1. The arm chain (the costume).** Fills: pin dead centre, white-hot; chain of n + 1 glowing
rods tip to tail, each its own colour with a pivot ring, a_0 bolted like a crank, pen the
brightest thing, ink trailing. / Moves: arm k turns k times per lap, newest ink brightest, a
pulse runs round the closed curve. / Proves: p(Re^{it}) = Σ a_k R^k e^{ikt}, the viewer's own
arrows animated. [story][cine][phasor][2swap]

**P2. The knob turn (showcase; "one knob, one stage").** Fills: the whole drawing, a knob or
slider of light in a corner with R the only text, a big loop count near the pin. / Moves: R
creeps 0.1 → 3 over ~40 s; arms telescope at rates R^k; the drawing swells from a wobble beside
the pin through tangles to a five-lobed rosette; count frozen... then clicks 0 → 2 → 2(→4) → 5.
/ Proves: the count is whole, holds under smooth change, and changes only when the trail touches
the pin. Returns add something each time (cold, side by side, tower, heard). [story][cine][phasor][2swap]

**P3. Side by side: circle and drawing.** Fills: left third/half the z-plane, circle |z| = R,
zeros as gems (dim dots or prism pinwheels); right the spirograph. / Moves: a dot runs the
circle in step with the pen; when the ring rolls over a gem it flashes and the curve snags the
pin on the same frame. / Proves: a snag = p(z) = 0 for a z on the circle; sameness seen, not
stated. [story][cine][2swap][phasor]

**P4. Ink that knows which way the pin is.** Fills: ink coloured by direction pin → pen,
colour-wheel compass by the pin. / Moves: once round the pin the ink runs the whole rainbow; a
non-enclosing curve goes red → orange → red. / Proves: count = full rainbows in the ink; sets up
domain colouring. [cine]

**P5. Loop counters (name "winding number" only after).**
- Ray / lighthouse beam from the pin with a tally, +1 anticlockwise, −1 clockwise; countable by
  hand on a frozen drawing. [story][cine][2swap]
- Pin's-eye view: a split, first-person cone from the pin swivelling to watch the pen, horizon
  marked with the wheel; count full head-turns ("a little observer turns her head"). [cine][2swap]
- Needle and odometer: needle pin → pen, a dial reading 0.00, 0.37, 1.00, ...; a whole number at
  lap's end. [phasor]
- String pin → pen, pulled taut after a lap, count wraps. [cine]

**P6. Rubber band on a nail/peg.** Fills: nail at centre, glowing band looped twice. / Moves:
wiggle, stretch, it stays 2; lift a strand over the nail, snap, one fewer; cross-fade nail →
pin, band → pen curve. / Proves: the count survives every wiggle that avoids the pin.
[story][cine][2swap]

**P7. The passage through the pin (the one shot to remember).** Fills: camera dives until one
strand of ink fills the frame like a filament, the pin a bead. / Moves: slow motion; near a
simple zero the curve is almost straight (p ≈ p'(z_0)(z − z_0)); the filament sweeps across, the
bead flares, a new rainbow appears; in the z-plane pane the circle passes a root dot at that
instant; pull back. / Proves: a jump in the count = a point on the circle where p = 0.
[cine][story]

**P8. The staircase.** Fills: a graph growing along the bottom, R across, count up, drawn live.
/ Moves: flat runs, sudden steps; zoom into a step, it is a true jump, not a ramp. / Proves:
step heights = roots on that circle, steps sum to n, the count only climbs. For p: 0 until
0.575, +2, flat to 1.415, +2, +1 at 1.509, 5 forever. [story][2swap]

**P9. Unroll round the pin.** Fills: the pen curve, then angle-round-the-pin vs time. / Moves:
`become` the loopy curve into its rising angle graph and back. / Proves: total rise / 2π = loops;
through the pin the angle is undefined, the graph tears and can jump. [phasor]

**P10. Boss arm / bars / tug-of-war.**
- Bars: one per arm, height |a_k| R^k, log scale, each in its arm's colour; bars race; when one
  is longer than all others together it gets a crown/gold and the drawing obeys it; the tallest
  bar walks right in steps 0, 2, 5. [cine][phasor][2swap]
- Tug-of-war log-log graph: each arm a straight line of slope k, the upper envelope glows, a
  cursor rides the knob. Proves: the winner's slope is the loop count on each plateau (0, 2, 5);
  corners at 0.577 and 1.442 are where roots cluster, slope jumps (2, 3) count them (Newton
  polygon, unnamed or named once). [phasor]
- Spectrum strip: n + 1 bars at 0, f, ..., nf; energy slides from DC to the top harmonic; a
  cursor at the pen's average turning rate jumps between harmonics in step with the count.
  [2swap]

**P11. Dog on a leash (Rouché in costume).** Fills: owner = tip of the big arm walking round a
lamp post/tree (pin); dog = pen; leash = all other arms summed; dashed circle of radius "sum of
smaller arms" round the owner. / Moves: they walk; leash slackens and stretches but never
reaches the post; shrink R and the leash grows relatively until the dog can duck round the
wrong way. / Proves: leash shorter than owner's distance ⇒ dog winds as owner (n); at small R
the owner is the still constant arm (0). Numbers: R = 3 leash 28, owner 243; R = 0.3 leash 0.272,
owner 1. Transition: longest bar becomes the owner, the rest the leash. [story][cine][phasor][2swap]

**P12. The tiny circle (stake).** Fills: zoom-in, pen near a_0, other arms tremors; dashed disk
round a_0 of radius |a_1|R + ... + |a_n|R^n. / Moves: shrink R, the disk shrinks onto a_0 far
from the pin. / Proves: 0 loops small (avoids the pin for R < 0.561 for p; if a_0 = 0, z = 0 is
a root anyway). [2swap][cine]

**P13. Two planes, one ink (domain colouring).** Fills: left the z-plane domain-coloured in the
prism look (same wheel as the ink), white ring |z| = R, moving dot; right the spirograph. /
Moves: the ring takes on the ink's colours point by point; turn the knob; whenever the ring
touches a pinwheel the drawing passes the pin on the same frame; variant: the circle `become`s
its own image and back. / Proves: zeros are pinwheels; rainbows round the ring = loops = zeros
inside (argument principle seen, not integrated). [cine][phasor]

**P14. The tower / loom / horn (every radius at once; showcase candidate).** Fills: slow 3D
orbit; each R's drawing stacked at height R (scaled e.g. by 1/(1 + R^5), which keeps every
loop); the pin a vertical needle/pole of light. / Moves: grows upward as the knob turns; camera
circles; bright stitches/beads where the sheet meets the needle, at heights 0.575, 1.415, 1.509;
0 twists at the bottom, 2 mid, 5 at the top (a candy cane). / Proves: the whole proof in one
object: starts off the needle, ends wrapped n times, so it must be pierced, n times with
multiplicity. Buildable today (see phasor section). [cine][phasor][2swap]

**P15. Watchers at the roots.** Fills: zeros as beads, arrows from each to the moving point;
right the product. / Moves: beads inside turn a full turn, outside sway back; angles add under
multiplication. / Proves: loops = zeros inside, via p = a_n Π(z − z_k); the only clean
multiplicity picture (two beads at one spot). **FLAG: assumes the zeros exist; after the proof
only, never as the proof.** [cine]

**P16. Arms laid out, then chained.** Fills: n + 1 turning hands in a row, hue by angle. /
Moves: hand k turns k times per lap; hands slide tip to tail into the chain; at large R the z^5
hand blurs to a disc while slow hands stay sharp. / Proves: z^k turns k times as fast; the pen is
the sum of turning hands. [phasor]

**P17. Root hunter / mine field / metal detector (circles → any loop).**
- Mine field: fogged plane, five hidden zeros, a lasso (circle, then any loop); lasso a region,
  the spirograph on that loop runs, its count reveals mines inside; split in four, recount,
  zoom: 2D bisection. Generalises circles → any loop as 2swap went rectangles → polygons. [story]
- Root hunter grid: circles with their count as a number; nonzero ones split in four, zero ones
  go dark; five tiny lit circles remain ("the redstone beat: the dumbest machine finds the
  roots"). [phasor]
- Metal detector map: a fixed-radius circle slid over the plane, each centre coloured by its
  count; shrink the radius; the map is a Venn diagram of disks round each zero, counts adding
  where they overlap. Root finding by Battleship. [2swap]

**P18. Every polynomial of a family: the border is a spirograph.** Fills: c-plane for
z^3 + cz + 1, each c coloured by zeros inside the unit circle. / Moves: colouring sweeps in; a
two-arm pen (frequencies 2 and −1, equal lengths) traces the border c = −e^{2it} − e^{−it}, a
three-petal curve through the origin. / Proves: borders are where a zero sits on the circle, and
that border is itself drawn by a spirograph; inside petals 2 zeros inside, outside 1 (checked;
product of zeros has modulus 1, so 0 and 3 never happen). Silly and true. [2swap]

**P19. Quest board: build a rootless polynomial.** Fills: a workbench of arms as parts. / Moves:
candidates ("arms all cancel?", "a_0 huge?", "top arm tiny?") each run the knob at speed and snag
somewhere: red flash, "caught". / Proves: the argument doesn't care about coefficients. [2swap]

**P20. The double snag (real coefficients).** Fills: side by side with a dashed real axis, top
and bottom mirrored. / Moves: the ring meets a mirrored pair at once; the curve snags top and
bottom together, counter +2; switch to complex coefficients and jumps come singly. / Proves:
conjugate pairs = mirror symmetry (p(z̄) = conj p(z)), so the drawing is mirror-symmetric and its
snags pair. [2swap][story]

**P21. The curly-loop trap.** Fills: a drawing with five curls not round the pin,
3 + z + 0.5z^6 on |z| = 1. / Moves: viewer counts petals (5); the ray counter says 0. / Proves:
"loops" means round the pin, not curls (checked: 5 curls, tangent turns 6, winding 0). [story]

**P22. The backwards gear.** Fills: inside-the-ring spirograph (hypotrochoid). / Moves: lengthen
the pen arm past the first arm: winding flips. / Proves: a backward arm is z̄ (or a negative
power), not z; polynomials never wind negatively. 3e^{it} + d e^{−3it}: +1 for d < 3, −3 for
d > 3 (checked). [story][2swap][phasor]

**P23. The clock spirograph.** Fills: an analogue clock, minute hand bolted to the hour hand's
tip, pen at the end. / Moves: 12 hours in 20 s; swap hand lengths; then a hand-length knob: at
the crossover the trail snags the centre at 11 places at once (a z + b z^12 = z(a + b z^11)). /
Proves: R is the same as the ratio of arm lengths; a familiar object obeys the theorem; equal
moduli give simultaneous snags. [2swap]

**P24. The toy that cannot exist / toy on the shelf.** Fills: a dark glowing real spirograph
(ring, wheel, pen hole, rosette) beside our linkage. / Moves: the wheel rolls and its two arms
appear inside (centre going round, pen arm backwards); turn our knob and ask the toy to follow:
its gears would grow at rates R^k, the wheel stretches like rubber and gives up with a comic
wobble; big-wheel far-hole case winds backwards. / Proves: a real spirograph is one frozen knob
setting of a two-arm machine with a backwards arm. [cine][phasor]

**P25. Roots born from the origin (homotopy route).** Fills: prism plane of z^5, one five-fold
zero. / Moves: `blend` z^5 → p; the zero splits into five lights drifting to place; reverse,
blend 1 → p and roots fly in from infinity. / Proves: roots move continuously, none vanishes.
[phasor]

**P26. The landscape.** Fills: |p| as height over the plane, pits; optionally phase hue on the
skin. / Moves: camera skims; a marble rolls downhill and always ends in a pit at height 0; the
circle |z| = R as a contour; colours wheel once round each pit. / Proves: |p| has no low point
above zero (d'Alembert's lemma), so the minimum (exists since |p| is huge far away) is a root;
or winding as colour cycles. [phasor][2swap]

**P27. The sky of every polynomial.** Fills: a million points, roots of every ±1 polynomial of
degree 18. / Moves: slow fall in; `twist` tears the ring. / Proves (lightly): the theorem holds
for each at once, each contributing exactly 18 points. Showcase candidate as ending; proves
little beyond scale. [phasor]

**P28. All at once: z^n − 1 (the starburst).** Fills: knob spirograph for z^6 or z^8 − 1. /
Moves: at R = 1 the curve passes through the pin n times in one frame; count leaps 0 → n. /
Proves: roots of unity on one circle; a jump can be by many, so we count with multiplicity;
pays forward to FFT. [story][cine][phasor]

## 4. Ways of seeing

**The loop count (winding number), from the picture**
- Ray tally ±1 [story][cine][2swap]; head-turns of an observer at the pin [cine][2swap]; full
  rainbows in the ink [cine]; needle odometer [phasor]; string wraps [cine]; twists of the horn
  [phasor]; unrolled angle staircase [phasor]; ticks heard per lap [phasor][2swap].
- Whole number because the pen ends where it started: show a pen that "tries" to stop at 2.5
  laps and visibly isn't home. [2swap]

**It can only change at a root (through the pin)**
- Rubber band and nail [story][cine][2swap]; slow-motion filament [cine]; the ray tally gains a
  tick only by the curve sweeping across the pin itself [story]; phase as a clock hand,
  well-defined everywhere except at the pin [story][2swap: the head-turner must whip round, and
  can only gain a turn if the pen passes through her]; an integer dial fed by a smooth knob must
  jump, and the only catastrophe available is the pin [story]; odometer whose wheels roll only
  at a flash [cine]; loom stitches / horn touching the rod [cine][phasor]; circle sweeps over a
  glowing zero [phasor]; the unrolled staircase tears [phasor]; zoom into a staircase step: a
  true jump [2swap].

**Small circle → 0**
- Constant arm as a stake [cine]; drawing hatches as a tiny circle beside the pin [cine]; ink
  never completes a rainbow [cine]; tiny ring inside one colour patch [cine]; dashed disk round
  a_0 [2swap]; from very close every polynomial looks like its constant [2swap].

**Huge circle → n**
- Dog on a leash [story][cine][phasor][2swap]; boss arm crown / bars [cine][phasor][2swap]; zoom
  out: n fat loops, other arms a shimmer [story][cine]; single-arm R^n e^{int} beside the real
  drawing with the difference as a short leash [story]; n rainbows / n head-spins [cine]; top of
  the horn twists n [phasor]; the n-th harmonic drowns the rest [story]; from far away every
  polynomial looks like z^n [2swap]; log ruler race where the slowest arm has a head start and
  the fastest eventually wins [2swap].

**Arm k turns k times**
- A tick mark on each pivot that passes the top k times per lap [cine]; freeze at 1/k lap [cine];
  arm k = k-th harmonic [cine]; callback "z^k turns k times as fast" [cine][phasor]; row of
  turning hands [phasor].

**There are n roots, not just one**
- Staircase totals n [story][2swap]; five lassos, five mines [story]; replay with another
  polynomial of the same degree: steps move, total doesn't [story]; factor out (z − r), the next
  chain has one arm fewer (factor theorem) [story]; beads on the pole [2swap]; every quest
  attempt fails [2swap].

**That roots exist / where they are**
- Count goes 0 → n [phasor]; landscape pits [phasor]; roots born from the origin [phasor];
  tug-of-war corners [phasor]; root hunter [phasor]; freeze at a snag, write p(z_0) = 0 beside
  the gem [2swap].

**Real polynomials pair up**
- Mirror the z-plane across the real axis, dots flip onto each other [story]; double step
  [story][2swap]; drawing symmetric top to bottom [story][2swap]; contrast (z−1)(z−2)(z−3):
  single steps at 1, 2, 3 [story].

## 5. The math

**Named results (few, each earned by a picture)**
- **p(Re^{it}) = a_0 + a_1Re^{it} + ... + a_nR^ne^{int}**: the toy's blueprint, built term by
  term as arms attach, term k in arm k's colour; `Equation` transform a_k z^k → a_k R^k e^{ikt}
  in place. Euler written beside. [story][cine][phasor][2swap]
- **Winding number**: named after the counter picture; "loops round the pin" first, W(R) after.
  [story][cine][phasor][2swap]
- **A whole number that changes continuously is constant** (said in one sentence: "move the knob
  a hair, the drawing moves a hair, and a whole number can't change by a hair").
  [story][cine][phasor][2swap]
- **Dog-on-a-leash lemma (Rouché)**: |rest| < |boss| on the circle ⇒ same loops; written as bars
  |a_n|R^n > |a_{n−1}|R^{n−1} + ... + |a_0|; name optional / "mathematicians call this Rouché's
  theorem". [story][cine][phasor][2swap]
- **Counting rule / argument principle, simple form**: loops on |z| = R = zeros inside, no
  integrals. [cine][phasor] (2swap: argument principle by name at most one line.)
- **Fundamental theorem of algebra**: degree n, n complex zeros with multiplicity; the ledger's
  last line. Gauss 1799 (FLAG: date unchecked [story]; "his proof had a gap" unchecked [cine]).
  [story][cine][phasor][2swap]
- **Conjugate pairs**: real coefficients ⇒ z, z̄ of equal modulus ⇒ double jump. [cine][story][2swap]
- **Abel-Ruffini**, one line. [story][2swap]
- **Newton polygon**, optional, one line. [phasor]
- Optional second route: **d'Alembert's lemma / minimum modulus** (landscape). [phasor]
- Optional for the person/EE: **Nyquist's criterion** = loops of loop gain round −1;
  **Mikhailov**. [phasor][2swap][story]

**Worked numbers**
- p loops and radii: see the top. [all]
- **The leash bound is tight for p**: z^5 arm wins once R^5 > 3R^2 + 1, i.e. R > 1.509, exactly
  the real root (at z = −R all small arms point straight against the big one); the constant wins
  for R < 0.561, just inside 0.575. "The bound and the truth touch." [story][phasor][2swap]
- **Winning arm per plateau** for p: constant below 0.561; 3z^2 on 0.599-1.348; z^5 above 1.509.
  Each plateau wins by its own speed: 0, 2, 5. Zeros live only in the gaps (0.561-0.599,
  1.348-1.509). [phasor]
- **Tie radii** for p: const vs 3z^2 at 0.577 (zeros 0.575 x2); 3z^2 vs z^5 at 3^(1/3) = 1.442
  (zeros 1.415, 1.415, 1.509); slope jumps 2 then 3 predict how many. [phasor]
- |p| on the circle runs ~0.73 at R = 0.3 to ~271 at R = 3 (drawing grows ~300x); R^5 runs
  0.0024 to 243. [cine][phasor]
- R = 3: 243 vs 27 + 1 = 28. R = 0.3: leash 0.272 vs owner 1. [story][2swap]
- **z^2 + 1**: 0 at R = 0.9 / 0.5, 2 at 1.1 / 2; hits the pin at t = ±90°. [story][phasor][2swap]
- **(z−1)(z−2)(z−3) = z^3 − 6z^2 + 11z − 6**: 0, 1, 2, 3 at R = 0.5, 1.5, 2.5, 3.5. [story]
- **z^5 − z − 1** (no radical formula): radii 0.842 x2, 1.099 x2, 1.167 (real root 1.1673);
  windings 2, 2, 4, 5 at R = 0.9, 1.0, 1.1, 1.2. [story]
- **z^2 + iz + 1**: zeros 0.618i and −1.618i (radii 1/φ, φ); single jumps 0, 1, 2. [cine]
- **z^3 + (1−i)z + 1**: radii 0.693, 1.000, 1.443; single jumps 0, 1, 2, 3. [cine]
- **q = z^5 + 3z^2 + 0.4iz + 1**: single jumps, see top. [phasor]
- **Complex quintic, radii 0.4, 0.9, 1.3, 1.8, 2.4**: z^5 + (1.361+0.369i)z^4 +
  (1.869−2.853i)z^3 + (1.251−2.204i)z^2 + (1.693+3.793i)z + (2.018+0.118i); windings 0..5 at
  R = 0.2, 0.6, 1.1, 1.5, 2.1, 3. Ugly coefficients, clean staircase: you can't see roots in
  coefficients. [story]
- **Complex cubic, zeros 0.6e^{0.3i}, 1.3e^{2.2i}, 2.1e^{−1.9i}**: coefficients ≈ 1,
  0.871+0.759i, 1.946+0.014i, −1.352−0.925i; loops 0, 1, 2, 3 at R = 0.3, 1, 1.7, 3. Leash passes
  only above R ≈ 2.31 while the outer zero is 2.1: the leash is sufficient, not sharp (an honest
  beat, contrast with p's tight bound). [2swap]
- **(z−1)^2**: 0 at 0.9, 2 at 1.1; one crossing, jump of two, a pinch/kiss not a clean crossing.
  [cine][phasor]
- **z^3 + 100**: pen far from the pin until R ≈ 4.64 = 100^{1/3}, then three snags at once.
  [2swap]
- **Clock a z + b z^12**: 1 loop if a > b, 12 if b > a; with (1, 0.5) the 11 nonzero zeros sit on
  |z| = 2^{1/11} ≈ 1.065. [2swap]
- **Hypotrochoid a e^{it} + b e^{−3it}**: +1 if a > b, −3 if b > a. [story][2swap]
- **Real Spirograph** (ring R_ring, wheel r, hole d): (R_ring − r)e^{it} + d e^{−i(R_ring−r)t/r}.
  Ring 96, wheel 36, hole 24: 3 laps, winding 3; ring 96, wheel 64, hole 50: −1; ring 96,
  wheel 72, hole 60: −1. Backwards needs d > R_ring − r, i.e. a wheel bigger than half the ring.
  (checked numerically; check on a physical toy before saying it) [phasor]
- **3 + z + 0.5z^6** on |z| = 1: 5 curls, tangent turns 6, winding 0. [story]
- **e^z**: 0 loops at R = 1, 5, 20; **sin z**: 1, 3, 5, 7 at R = 1, 4, 7, 10. [story]
- **zⁿ − 1**: min |z^5 − 1| = 0 on |z| = 1; leap 0 → n. [story][cine][phasor]
- **Mikhailov, s^2 + s + 1** up s = iω: ≈ 1.99 quarter-turns at ω = 50 → 2 × 90° = 180°, stable.
  [2swap]
- Average pen angular speed = loops × lap rate: 2.0 turns per lap at R = 1.2 for p. [2swap]
- `cx.DomainColoring(lines=)` rays cross the big circle n x lines times: a countable check.
  [phasor]

**Callbacks written beside (results the viewer knows)**
- e^{iθ} = cos θ + i sin θ; z^k turns k times as fast. [story][cine][phasor][2swap]
- IVT for odd-degree real polynomials: the 1D ancestor of "the count must jump", beside the
  staircase. [story]
- Characteristic polynomial ⇒ n exponentials; det(A − λI) ⇒ eigenvalues over C. [story][cine][2swap]
- Factor theorem p(r) = 0 ⇔ (z − r) | p. [story]
- Quadratic formula for z^2 + 1 gives ±i, the two points the double flash lands on. [cine]

**What stays off screen**: the formal continuity argument (one spoken sentence), contour
integrals, the argument principle by name (perhaps one line). [2swap]

## 6. Cases (same stage, a new question each time)

1. **z** (one arm): 1 loop every R; root at 0 inside every circle. [phasor]
2. **z^n alone**: n loops at every R, all zeros piled at 0. [2swap]
3. **A constant**: no spinning arms, 0 forever; why "non-constant" is in the statement. [cine]
4. **z^2 + 1**: poster child; 0 → 2 at R = 1, double snag top and bottom; "missing roots were off
   the line". [story][cine][phasor][2swap]
5. **z^2 + iz + 1**: golden-ratio radii, single clicks; cleanest first case. [cine]
6. **z^3 + (1−i)z + 1**: three evenly spaced single clicks; "predict the next click". [cine]
7. **(z−1)(z−2)(z−3)**: roots you know, single jumps where predicted. [story]
8. **p = z^5 + 3z^2 + 1**: workhorse; 0, 2, 2(4), 5; pauses at 2 then a double and a single close
   together. "Five at the end, two came at once: why?" [story][cine][phasor][2swap]
9. **q** or other complex-coefficient quintic/cubic: one snag per zero. [phasor][story][2swap]
10. **z^5 − z − 1**: the no-formula one. [story]
11. **zⁿ − 1** (n = 5, 6, 8): all on |z| = 1, starburst. [story][cine][phasor]
12. **z^2 / (z−1)^2 / (z−1)^3**: multiplicity; jump of 2 or 3 at once, a pinch. [story][cine][phasor][2swap]
13. **Constant term zero** (z^3 + z): count starts at 1, a root on the pin's own position.
    [story][phasor]
14. **Huge constant z^3 + 100**: zeros far away, count still reaches 3. [2swap]
15. **The clock a z + b z^12**: 11 simultaneous snags. [2swap]
16. **Moving the circle's centre**: where, not just how many. [2swap]
17. **s^2 + s + 1 up the imaginary axis**: stability. [2swap]
18. **Degree-18 ±1 polynomials** (the sky). [phasor]
19. **Breakers**: |z|^2 + 1 (arm z z̄ of length R^2 that spins at speed 0; pen still at R^2 + 1;
    never zero) [cine]; z̄ (winds −1 though it has a zero) [story][cine]; the real toy
    (hypotrochoid, backwards arm, negative counts) [story][phasor][2swap]; e^z (infinitely many
    arms, no boss, never wraps, no zeros) [story][cine]; sin z (infinitely many roots, staircase
    never stops) [story].

## 7. Connections

- **Fourier / epicycles**: polynomial on a circle = finite Fourier series with non-negative
  frequencies; 3b1b's epicycle drawings use both directions; here the machine is used backwards,
  to count zeros; "how many times does a frequencies-0..n Fourier drawing go round a point" is a
  root count. FLAG: phasor's `fourier.Winding` is a different use of the word. [story][cine][phasor][2swap]
- **ODE stability / Nyquist / Mikhailov** (the person's EE road): walk up the imaginary axis,
  count turns, count left-half-plane roots; Nyquist plot = this spirograph on a different path;
  "the person's class was drawing spirographs". [story][cine][phasor][2swap]
- **Linear algebra**: n eigenvalues because det(A − λI) is an arm chain. [story][cine]
- **ODEs**: order-n linear ODE has n exponential solutions. [cine][story]
- **FIR filters / digital filter stability**: frequency response is the polynomial walked round
  the unit circle; a root on the circle is a silenced frequency; winding counts zeros inside
  (minimum phase); "all zeros inside" = knob count reaches n by R = 1; the family map is a
  stability map. **FLAG: direction: H(e^{iω}) = p(e^{−iω}) [phasor], vs "p(e^{iω})" [story].**
  [story][phasor][2swap]
- **Antenna arrays / directivity** (the person's other video): uniform N-element pattern is
  1 + z + ... + z^{N−1} on the unit circle; nulls are roots of unity (minus 1); steering rotates
  the circle; pen hitting the pin = a null. FLAG: check the mapping to angle. [phasor]
- **Root finding by lasso / 2D bisection** is a real algorithm. [story][phasor][2swap]
- **Newton's method**: roots as sinks of z' = −p/p'; basins fractal. [phasor]
- **Ptolemy's planets**: Mars's retrograde loops are a two-arm spirograph (curls seen from
  Earth, picture P21's trap); a geocentric sky's loops are arms handing over. [story][cine][phasor][2swap]
- **The real toy**: epitrochoid with whole ratio = two-arm polynomial a z + b z^k; hypotrochoid
  runs backwards (z̄ / negative power). [story][phasor]
- **Odd-degree IVT**: the 1D shadow, and why it fails for even degree: on a line you must cross,
  in a plane you can go around. [story]
- **Domain colouring** (prism): the colour wheel on the plane is the ink colour. [cine]
- **Kelvin's tide-predicting machine, Michelson's harmonic analyser**: brass machines summing
  spinning arms; **Torres Quevedo's algebraic machine** (1890s) found roots mechanically.
  FLAG: archivist to check. [2swap]
- **Kempe's universality**: linkages draw any algebraic curve. [2swap]
- **Topology (gentle)**: rubber band = first homotopy idea; winding number = first invariant.
  [2swap]
- **Hairy ball** ("can't comb a coconut"): another whole-number-can't-drift proof; ending tease.
  [2swap]
- **History of routes**: Gauss 1799, d'Alembert 1746, Argand 1806; the toy is closest to Gauss's
  topological idea. FLAG: dates unchecked. [phasor]

## 8. Things to hear

- **Arms as harmonics / pen as synthesiser**: partial k at k × base (e.g. 110 Hz), loudness
  |a_k|R^k; tiny R near silence (a_0 is DC), mid R the octave dominates, big R the 5th harmonic
  (two octaves + major third); plateaus are steady timbres, root gaps where no partial
  dominates; the knob is a brightness control. Variant: pen x/y as left/right channels
  (oscilloscope XY music). Needs a pre-rendered WAV bed today. [story][cine][phasor][2swap]
- **Loop count as pitch**: lap at 110 Hz and play the direction pin → pen: winding w sounds at
  ~w × 110 Hz; silence → 220 → 550 for p, the conjugate pair heard as an octave jump.
  (Average phase rate; wobble adds overtones; unchecked by ear.) [story][2swap]
- **A tick per ray crossing** (ratchet): 0, 2, 5 ticks per lap, a lower click for clockwise; the
  rhythm changes at a snag; "hear the theorem with your eyes closed"; silent between crossings,
  the sound of "it cannot drift". [story][cine][phasor][2swap]
- **The pin struck**: a thunk/pop/chime the instant the curve touches the pin; the staircase as a
  rhythm thud-thud ... thud-thud, thud. [story][phasor][2swap]
- **Rising arpeggio**: each crossing bell steps up the scale with the new count; a conjugate pair
  is a dyad. [cine]
- **Music box**: each root a note (pitch from its angle, or each gem its own note); as the circle
  passes, the five roots are a phrase, twins a chord. [phasor][2swap]
- **Proximity hum**: volume ∝ 1/distance from the drawing's closest point to the pin; hear the
  click coming. [cine]
- **Breakers sound wrong**: |z|^2 + 1 a held unchanging note; e^z a smear with no top harmonic.
  [cine]
- **Real Spirograph ratchet** (gear teeth) at the cold open, thinning into clean synth arms.
  [story]
- **Guess bell**: a chime when the counter lands on the viewer's guess, a deflating note if not.
  [story]
- **The filter heard**: noise through FIR taps 1, 0, 0, 3, 0, 1; notches at unit-circle roots;
  z^8 − 1 a comb. [phasor]
- **The clock**: ticking and twelve pen scratches per loop. [2swap]
- **Silence for the showcase**: ambient only, the clicks the only rhythm. [2swap]

## 9. Transitions (no hard cuts)

- **Toy → linkage**: gear centre and pen hole become joints, teeth fade, two arms remain, more
  arms bolt on; the ring gear dissolves into the circle |z| = R. [story][cine][phasor]
- **Clock → spirograph**: face fades, two hands stay, more arms bolt on, numerals dissolve into
  the ring. [2swap]
- **Row of hands → chain**: PhasorField hands slide tip to tail. [phasor]
- **Real line → plane**: y = x^2 + 1 hovers; the axis grows a second dimension; missing crossings
  become points you can walk around. [story]
- **Arms → ink**: arms dim to ghosts, drawing stays; the pin anchors the cut. [cine]
- **Rubber band → pen curve**: nail morphs into the pin. [story][cine]
- **Drawing → side by side**: spirograph slides right; a copy of the plane peels off left and
  becomes the z-plane with the driving dot. [2swap]
- **Ink → domain colouring**: the ink's colours flow back through the arm chain onto the circle
  in a new left plane, which floods outward from the ring; or the colouring fades up under the
  circle ("the plane was there all along"). [cine][phasor]
- **Circle ↔ its image**: |z| = R `become`s the pen curve and back. [phasor]
- **Whole drawing → passage**: dive into the pin at a click, pull back after. [cine]
- **Breathing camera** (~300x growth): zoom out to keep the drawing framed (camera height tied to
  arm lengths, `log:` easing; arms look like they shrink), or a radial squash lens r ↦ r/(1 + r)
  about the pin / a 1/(1 + R^n) shrink, which keeps every angle and every loop; say once why
  ("shrinking the whole drawing never adds or removes a loop" is itself a teaching beat).
  [cine][phasor]
- **Knob sweep → staircase**: the counter drops a dot per frame onto a growing graph. [story]
- **Pen curve → unrolled staircase** (`become`) and back. [phasor]
- **Knob turn → tower**: each lap leaves a ghost at height R; camera tilts; the history becomes
  the sculpture. [cine][phasor][2swap]
- **Tower/loom → ledger**: look straight down; stitches project onto the domain colouring as the
  n zeros, each lighting in turn. [cine]
- **Tower → landscape**: the tube's skin melts into the height field; the pole becomes the pits.
  [2swap]
- **Bar chart → dog walk**: longest bar becomes the owner, the rest the leash. [2swap]
- **Tug-of-war graph slides in beside the toy**, sharing the knob readout as its cursor. [phasor]
- **Circle → any lasso**: grab the circle, drag it into a blob; the spirograph keeps counting.
  [story]
- **Single circle → metal detector**: the circle detaches and wanders, leaving a colour map.
  [2swap]
- **Mine field → ledger**: found mines rise and stack into (z − r_1)(z − r_2)... [story]
- **Spirograph → oscilloscope (stunt)**: black stage becomes green phosphor; arms become synth
  knobs; the radius knob a ganged pot (gain k ∝ R^k). [2swap]
- **Our linkage → real toy**: at a frozen R morph arms into gears drawing the same curve, then
  try the knob. [cine]
- **One plane's five roots → the sky of a million**. [phasor]

## 10. Endings

- **The ledger reassembled**: "0 when small", "n when big", "changes only at the pin" ⇒ n roots;
  knob runs once more (full speed with the harmonic bed, or over the rotating tower).
  [cine][phasor][2swap]
- **The dare answered / quest closed**: viewer's own shuffled polynomial runs the sweep; clicks
  always reach n; every attempt to build a rootless polynomial failed for this reason.
  [cine][2swap]
- **The tower/loom at night**: slow orbit, needle pierced n times, touch points lighting one by
  one with a chime each (two at once for twins), music forward. [cine][phasor][2swap]
- **The sonar ping**: on the domain colouring the ring expands like a ripple, each pinwheel
  flashes and rings, the last is the n-th, the ring keeps going into silent darkness: no more.
  [cine]
- **The quintic answered**: lasso/root hunter corners all five roots of z^5 − z − 1 (or p) to
  many digits; no formula; "knowing they exist is how you know it's worth looking."
  [story][phasor]
- **No sibling for i**: the staircase always reaches n; the number system closes. [story]
- **Your courses, re-floored**: theorem beside characteristic polynomial and det(A − λI); "this
  is what your e^{rt} was standing on." [story][cine]
- **Guess game one last time**: a new polynomial; the viewer predicts the ends with certainty,
  only the middle surprises. [story]
- **Back to the opening drawings**: the 0-loop and 5-loop drawings with the five gems between:
  "the difference between these two pictures is five zeros." [2swap]
- **The starburst**: z^n − 1 at R = 1, roots of unity lighting the circle; pays forward to FFT.
  [cine]
- **Hand the toy back / the honest toy**: a real Spirograph draws; "this one is frozen at a
  single R; give it a knob and it proves the theorem"; then the idealised linkage draws five.
  Variant: big wheel far hole winds backwards: the longer arm wins even on the shelf.
  [story][cine][phasor]
- **The backwards tease**: the real gear draws a negative count; "an arm that spins backwards
  counts something else... another video" (poles). [2swap]
- **The e^z cliffhanger**: infinitely many arms, no boss, no roots; sin z infinitely many.
  "Polynomials are the ones where a single arm always wins in the end." [story]
- **The synth plays the theorem**: knob turn on the scope, eyes closed: 0 clicks, 2, 2, 5; fade on
  the 5-click rhythm. [2swap]
- **The clock strikes twelve**: minute hand longer, twelve loops, the twelfth chime on the final
  snag. [2swap]
- **Every polynomial at once**: the family map with spirograph borders, slowly morphing, held
  long, no words. [2swap]
- **The sky of every ±1 polynomial**, each contributing exactly its degree of lights. [phasor]
- **For the EE-minded**: the same picture is the Nyquist plot. [phasor]

## 11. Where the spirograph look breaks (say it on purpose)

- **No radius knob, fixed gears**: a real Spirograph is one frozen R of a two- or three-arm
  machine; our arm lengths |a_k|R^k change at different rates (arm k k-times faster on a log
  scale). Closest physical thing: telescoping arms on a ganged control. Show it: ask the real toy
  to follow the knob and its wheel stretches like rubber, comic wobble. [story][cine][phasor][2swap]
- **The real toy's gear spins backwards**: inside-the-ring (hypotrochoid) = a e^{it} + b e^{−ikt},
  a negative power / z̄, a pole at the centre; not a polynomial. Make it a joke that teaches and a
  tease for poles. [story][phasor][2swap]
- **FLAG (disagreement): does the real toy always wind once?** [story] says the pen sits inside
  the gear, so a real Spirograph always winds exactly once (per lap of the wheel). [phasor]
  computes that a wheel bigger than half the ring with a far hole (ring 96 / wheel 64 / hole 50,
  or 96 / 72 / 60) has d > R_ring − r and winds −1; [2swap] agrees the sign flips when b > a.
  Both say: check on a physical toy before saying it on camera.
- **The longer-arm rule still holds on the shelf**: whichever arm is longer sets the count (laps
  of the wheel, or minus the pen's spins). [phasor]
- **A real pen can't pass through the pin**: our snags are the point; the pin is a marked point,
  not an obstacle. [2swap]
- **Continuity can't be shown by a toy**: the voice says it once ("move the knob a hair, the
  drawing moves a hair"). [story]
- **Equal-modulus zeros** (always for conjugate pairs with real coefficients) make the count jump
  by two: a beat for z^2 + 1, a trap if the voice says "one at a time" for p; use q or another
  complex case for single steps, single clicks first, the double click as a later surprise.
  [cine][phasor][2swap] (brief)
- **Scale**: the drawing grows ~300x; any zoom/squash is a departure from the toy, honest because
  winding depends only on angle round the pin. [cine][phasor]
- **Arm order**: a real chain has a fixed order; `fourier.Epicycles` sorts by size, so arms would
  reorder mid-sweep; keep order by power. [phasor]
- **"Loops" ≠ curls**: the toy's beautiful petals are not the count (P21). [story]
- **"I bought one to film this. It doesn't have a knob. Also its gear goes backwards."** The
  failed purchase as the opening of the break. [2swap]

## 12. Stunts and quests (2swap lens; the dumb, fun set piece)

Stunts [2swap]:
1. **Oscilloscope synth**: n + 1 oscillators at 0 (DC), f, ..., nf, gains |a_k|R^k on a ganged
   knob, summed into scope X/Y; speaker plays it; the tick counter is a phase comparator. "I built
   a root counter out of a synthesiser." Fits the person's EE past.
2. **Clock with the minute hand on the hour hand's tip** (P23).
3. **The teacup ride**: platform, turntable, cup = arms on arms; "does the rider ever go round the
   ticket booth?"; operator's lever is the knob.
4. **People in a field**: n + 1 people with poles end to end, "turn k times per lap", a kid with
   chalk; drone shot; somebody trips: a snag.
5. **The dog and the tree**: literal leash, GPS trail (could be drawn rather than filmed).
6. **A real Spirograph, bought and failed** (see section 11).

Quests [2swap] (with [story][cine][phasor] echoes):
- "Build a rootless polynomial" (P19). [2swap][cine]
- "Find the zeros of p without solving it": staircase for radii, then metal detector / lasso for
  angles. [2swap][story][phasor]
- "Make a spirograph with a knob": software, then a clock, then a synth; discover it counts
  roots. [2swap]
- "How many roots inside the unit circle?": family map → stability question. [2swap]

Games [story]: guess the loops before each lap; where's the step? (bet from coefficients); mine
sweeper with fewest lassos to pin all five within 0.1; spot the impostor (three drawings, which
can't come from a polynomial? the one that winds clockwise round the pin).

Misconceptions and their killers [story]: theorem gives a formula (z^5 − z − 1 counted, never
written); it's an algebra fact (needs continuity); real polynomials have real roots (z^2 + 1,
mirror pairs); loops = curls (P21); the count could go down as R grows (polynomials never wind
negatively; P22 shows what does); one root is hard and n is extra (staircase totals n; factor
theorem peels); infinitely many arms is a bigger polynomial (e^z: no roots); a real Spirograph
draws this (backwards gear, fixed R).

## 13. Craft notes carried forward

- **Unforgettable shot**: P7 inside P2, the breathing drawing and the slow-motion filament with a
  flare and a bell. Tower/loom (P14) is the showcase candidate if one held segment is wanted.
  [cine][phasor][2swap]
- **Hue means one thing**: if ink is coloured by direction (P4), arms get muted identity colours
  (their terms the same), the full wheel reserved for direction. [cine] Alternative: arm k, term
  a_k z^k, its tug-of-war line, its bar and its partial share hue k (`spectrum` colormap at k/n)
  [phasor]; gems take the colour of their chime; the pin is white [2swap]. FLAG: these two
  colour schemes conflict if P4 is used.
- **Pin tagged `exact`** so life never moves it. [phasor]
- **Count on screen** as one big integer near the pin, not a formula; W(R) only after the name.
  [2swap]
- **First-person playful voice** ("so I cheated and gave it a knob"); jokes sit on true
  statements. [2swap]
- **The toy is the proof, not an illustration**: never cut away to "now the real math"; math is
  said over the toy, the toy's parts get the symbols. [2swap]

---

## What phasor has / lacks (phasor expert, in full)

### What phasor has (the craft inventory for this video)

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

(In the merged pictures above, the expert's "picture 2" is P14, the tower.)

### What phasor lacks (exact names, as wishes)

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

Per-picture build notes from the expert (has / lacks): knob spirograph = chained Arrows + Value +
`sweep` (has), pen trail and auto-scale need a scene-local type or wish 1; tower =
ParametricSurface fx = (v^5 cos 5u + 3v^2 cos 2u + 1)/(1 + v^5), fy likewise with sin, fz = v,
orbit camera, `Line` rod, `Dot`s (has); circle and shadow = DomainColoring prism + `Line` +
`become` (has; wish 4 for many circles); arms row = PhasorField `layout="line"` (has), lacks
`layout="chain"`; tug-of-war = `calc.Graph`/`Line`s + cursor by expression (has); dog = `Dot`s,
`Line`, `Tracer`, `Image` for a sprite (has); roots born = DomainColoring `to`/`blend` (has); root
hunter = `Line`s + `Text`, counts by numpy (has; wish 2 for live counts); needle = `Arrow` by
expression, running angle needs an updater or wish 2; unroll = `Line`s + `become` (has); toy on
the shelf = Epicycles `terms=2` (has), gear look wish 10; landscape = ParametricSurface height
(has), phase colour wish 5; bars = `Line`s (has), wish 9; sky = PointCloud (has); z^n − 1 = as
knob spirograph.

---

## The 6 strongest ideas from this group

1. **The knob turn with the side-by-side snag (P2 + P3)** [all four]: it is the proof itself on
   one stage; a gem flashing on the left the same frame the curve snags the pin on the right
   shows "snag = zero" without a word.
2. **Dog on a leash with the tight bound at 1.509** [story][phasor][2swap][cine]: makes Rouché a
   playable toy, and for p the bound and the truth touch exactly at the real root, while the
   complex cubic's loose bound (2.31 vs 2.1) gives an honest contrast.
3. **The tug-of-war / winning-arm plateaus** [phasor][cine][2swap]: the winner's slope is the
   loop count on each plateau (0, 2, 5) and zeros live only in the handover gaps; fresh, deep,
   and readable without drawing the curve.
4. **The tower / loom of every radius** [cine][phasor][2swap]: the whole proof in one object
   (off the needle at the bottom, wrapped n times at the top, pierced at the root radii), and
   buildable in phasor today with `geo.ParametricSurface`.
5. **The passage through the pin in slow motion, prepared by the rubber band** [cine][story][2swap]:
   the hinge of the proof gets the one unforgettable shot, the filament sweeping across the bead
   with a flare and a bell.
6. **Root hunter / lasso / metal detector** [story][phasor][2swap]: generalises circles to any
   loop the way 2swap went rectangles to polygons, turns the theorem into a dumb machine that
   finds roots without a formula, and answers the quintic in the ending.
