# Weaves: across scales or states

Pairing: the small with the whole (a tiny circle round one point and the huge circle; one arm
and the whole chain), and a still shape with a process (the drawing at one radius and the knob
sweeping; the tower of every radius and the moment of one snag).

New numbers below were checked with NumPy/SciPy in
`/tmp/claude-0/s/941267601588/scratchpad/scales_checks.py` and `quad.py` (scratch, not kept);
everything else is cited from `map.md` and its settled facts.

Spine sentences referred to below (from M29, the three-sentence proof):
- **S1** On a tiny circle the fixed arm wins (0 loops); on a huge circle the fastest arm wins
  (n loops).
- **S2** Turning the knob, the count changes only when the curve passes through the pin, that
  is, where p(z) = 0.
- **S3** Each zero adds exactly its multiplicity, never takes any away, so there are exactly n.
- **S4** The count is a zero counter that finds roots without a formula.

The map says its pictures mostly prove "at least one". Weaves 1, 3 and 4 below each close
**exactly n** without the factor theorem; that is the main thing this pairing found.

---

## 1. The crescent: every jump is a tiny loop (rank 1)

**One object.** The knob's input circle at two radii either side of a zero (R = 0.574 and
0.5765 for A), with its pen drawing on the right.

**Idea 1.** P52 ★ / K6: Argand's tiny spirograph. Close up, a polynomial is "multiply the small
step by one complex number": p(z0 + h) ≈ p(z0) + p'(z0)h. At a zero the fixed arm is gone, so a
tiny circle round a simple zero maps to a tiny circle round the pin, once (✓ winding 1.000 at
ε = 0.01 and 0.001). Round a double zero the tiny arm turns twice (✓ (z − 1)^2: 2.000).
**Idea 2.** P5/P7 ★: the knob's jump (A: 0 → 2 at 0.5751), plus LM-P12: the machine's local 2×2
matrix is always [[a, −b], [b, a]], with determinant a² + b² > 0. It turns and stretches, and it
never mirrors.

**Why the second follows from the first.** The circle just after the zero is the circle just
before it plus a thin crescent round the zero. The crescent squeezes down into a tiny loop round
the zero, joined to the circle by a corridor that is walked out and back, so the corridor's turns
cancel. Turns add when loops are joined, so the jump in the big count equals the tiny loop's
count. That tiny loop is idea 1, and its sign is the sign of the determinant, which is positive.
So every crossing adds its multiplicity, and nothing ever subtracts. The staircase only climbs,
from 0 to n (S1), so it climbs by exactly n, counted with multiplicity.

**Seen and heard.** Freeze the knob sweep at the first chime. On the left, two input circles a
hair apart; the region between them lights up as two thin slivers, at 91.8° and 268.2°. Each
sliver pinches off into a tiny circle round its gem, with a corridor back to the ring that
flashes "there and back = 0". On the right, each tiny circle's image is a small circle round the
pin, drawn once anticlockwise. Beside it the matrix [[0.434, −3.517], [3.517, 0.434]],
determinant 12.56 (✓ p'(z0) = 0.434 + 3.517i at −0.018 + 0.5748i), built entry by entry while
the voice says "rotate and stretch, which you know from linear algebra, and never a mirror".
At the real root −1.5094 the matrix is a pure stretch, 16.897 (✓), and the tiny circle grows
without turning. Sound: one chime per tiny loop, so two separate chimes at 0.575 a hair apart in
stereo, not one double chime.

**Serves.** S3, which is the step the map lacks.

**Returns.**
- *The first jump of the knob sweep (P4), frozen.* The viewer learns why that jump was +2 and
  not −2 or +1: two slivers, one loop each.
- *The cusp of (z − 1)^2 (P36), under the same zoom.* There is one sliver, but its tiny image
  goes round twice, so the viewer can tell a double zero from two zeros that share a radius. The
  staircase cannot tell them apart (both risers are 2); the zoom can.
- *The backward arm z̄ (P67), under the same zoom.* Its matrix is [[1, 0], [0, −1]], with
  determinant −1: a mirror. The viewer gets the reason backward arms produce negative counts:
  the one thing a forward machine cannot do locally.

**Bridge needed.** "Turns add when you walk one loop and then another; a path walked there and
back adds nothing" (ten seconds with the needle of P14). Also p' by the power rule, from
(z0 + h)^k expanded, which is algebra the viewer has.

---

## 2. Argand's circle grows into the knob: the first act predicted (rank 2)

**One object.** The circle round z = 0 itself, first tiny, then grown by the knob.

**Idea 1.** P52 ★ at z0 = 0 (with P28): the tiny spirograph there is 1 + 3h², a fixed arm plus
one small arm turning twice. That arm points straight back at the pin when 2t = 180°, at
t = 90° and 270°. These are the two downhill directions (✓ |p(0.1i)| = 0.970 against
|p(0.1)| = 1.030).
**Idea 2.** P29 ★ / LM-P9 / D7: arm-race corners are where a two-arm sub-machine touches the pin;
the dial readings are the roots' angles.

**Why the second follows from the first.** The knob's circle *is* Argand's circle round 0,
growing. While it is small, only the first spinning arm matters, so the first touch must come
where that arm points straight back at the pin, once it has grown as long as the constant arm.
The sub-machine 1 + 3z² touches at R = 0.5774, at 90° and 270°. A touches at 0.5751, at 91.8° and
268.2° (✓). At the far end the same rule applies to the two big arms: 3z² + z⁵ = z²(3 + z³)
touches where z³ points back, at 60°, 180° and 300°, at R = 1.4422. A's roots are at 56.9° and
303.1° (R = 1.4154) and at 180° (R = 1.5094) (✓). So the tiny circle predicts where and roughly
when, and also why the first jump is two: the first spinning arm turns twice.

**Seen and heard.** Before the knob sweep, zoom into the pin's neighbourhood at z = 0. The tiny
arm whirls twice per lap, and two arrows mark where it points back. The voice asks: "When the
circle grows, where will the pen first hit the pin?" Pencil marks go on the crank dial at 90°
and 270°, and later at 60°, 180° and 300°. The knob runs (P4 showcase), and each chime lands a
couple of degrees from a mark. The miss is shown, not hidden ("the arms we ignored nudge it").

**Serves.** S1 (the two ends are this same rule at two scales). It also sets up D5's "zeros hide
where arms are neck and neck" as a prediction the viewer makes before the reveal.

**Returns.**
- *The knob sweep (P4) after the prediction.* The viewer now watches a bet being settled rather
  than a reveal: each chime confirms or misses a mark.
- *d'Alembert's walk (P52, later, if the path takes the landscape route).* The downhill arrows
  the viewer drew at z = 0 turn out to point at the first two roots (±i, toward ±0.575i). The
  second proof is then the same toy the viewer has already used.

**Honest limit.** The rule "the first touch is where the lowest spinning arm points back" needs
that arm to be on Newton's roof. Say "for this machine", or show one where a tiny a_1 is skipped.

---

## 3. The quadtree's leaves are tiny spirographs (rank 3)

**One object.** A square lasso and its children: the root hunter P57 ★ in its quadtree form
(CS-P6 ★).

**Idea 1.** Q16 / P52 / K6: a tiny loop round a point reads 0 unless the point is a zero (the
fixed arm wins), and reads m at a zero of multiplicity m.
**Idea 2.** CS-P6 / GD-P7: the four children's counts add to the parent's count ("the fourth
quarter is free"), because shared edges are walked both ways and cancel.

**Why the second follows from the first.** The big square reads 5 (the leash, S1). Splitting
keeps the total: ✓ [−1.97, 2.03]² reads 5, and its quarters read 2, 1, 1, 1. Keep splitting
the nonzero squares. Idea 1 says every tiny square away from a zero reads 0, so the 5 cannot
disappear into empty space. It must end up in tiny squares that sit on zeros, whose
multiplicities add to 5 (✓ a 0.01 square on −0.018 + 0.5748i reads 1; one at 0.3 + 0.3i reads 0).
That is existence and exactly n, run as a program that always halts.

**Seen and heard.** A fogged plane with a running counter of squares tested. Each square's
spirograph runs round its edge. The four children's numbers drop into place and visibly add up
to the parent's. Dark squares fall away. Then the camera dives into one surviving leaf: its
drawing is Argand's tiny spirograph with the fixed arm gone and one arm turning once. A dive
into a dark leaf shows a big fixed arm with a wobble that never reaches the pin. The snag beat
from CS-P6 stays: an edge through −1.509 gives nonsense, so jiggle the grid by 0.03. A click per
leaf found, five in all.

**Serves.** S4, with S3 as its result.

**Returns.**
- *The tiny spirograph (P52), at a leaf.* The viewer learns why the recursion's last answers can
  only be 0 or a whole number of loops: there is nothing left but the one arm.
- *The circle generalised to squares (2swap's rectangles → polygons).* The viewer learns that the
  knob's circles were never essential; only "counts add, and tiny reads 0 unless on a zero" is.

**Note for the paths.** Weaves 1 and 3 share a bridge (loops add, corridors cancel). Use one to
carry the proof and the other as the return that generalises it. Do not use both as proof.

---

## 4. The back-driven machine shares out its five laps (rank 4)

**One object.** LM-P6 ★: the machine with a hand on the pen, pushing the pen once round a circle
|w| = c about the pin, with a counter of "pushes until the input loop closes".

**Idea 1.** LM-P6 / P54: for a big c, one push moves the crank a fifth of a lap (0.199), and five
pushes close it. The degree acts as a reduction gear: the whole.
**Idea 2.** K6 / P52 at a simple zero: for a tiny c, the input circles one root and closes after
one push. Near a zero the machine is "multiply by p'(z0)", which is one-to-one: the small.

**Why the second follows from the first.** As c shrinks, the one input loop that needed five
pushes has to turn into loops that need one push each. A loop can only change how it closes by
pinching where the machine jams (p' = 0, the dead points), and each pinch splits the pushes
between the two pieces. The pushes are never lost: 5 → 4 + 1 → 2 + 1 + 1 + 1 → 1 + 1 + 1 + 1 + 1,
pinching at c = 3.033, 1.760 (twice, as a mirrored pair) and 1.000 (✓ critical values; ✓ the
pieces of |p| < c at c = 4, 2.5, 1.4, 0.6 hold [5], [1, 4], [1, 1, 1, 2] and [1, 1, 1, 1, 1] roots).
The five laps the whole machine owes end up as five separate roots, one lap each.

**Seen and heard.** The hand on the pen and the input inset. The circle the hand pushes shrinks
in steps. Each time the input loop pinches it makes a figure eight and splits with a clunk (the
dead point from LM-P7), and the "pushes to close" counter splits its number among the pieces.
At the end there are five tiny input loops, each round a gem. Five pushes made by hand on the
big circle, five roots at the end.

**Serves.** S3, as an alternative to weave 1 (no knob at all: the pen is the knob).

**Returns.**
- *The inverse spirograph (P54), now with a hand on the pen.* The viewer gains a mechanism:
  the laps are not just "shared out", they are pushes a person makes, and they are conserved
  in the hand.
- *Pushing the pen straight in (LM-P6 (4)) after the split.* Each of the five starting settings
  lands on its own piece's root, so the five assembly modes and the five roots are the same
  five things.

**Caveat.** This uses critical points, which no other part of the spine needs. Put it after the
theorem, or offer it as the "second proof" ending.

---

## 5. The mirror tower: double beads, a single bead, and the real root (rank 5)

**One object.** The tower P12 ★ of A, its sheet inked by crank angle t (so a bead's colour is its
root's angle, which is D7's dial reading).

**Idea 1.** P12: every radius at once; beads where the sheet meets the pin's pole; 5 counted
with multiplicity.
**Idea 2.** P34 ★ / K3: real coefficients give a mirror; the double snag; q splits it.

**Why the second follows from the first.** With real coefficients each slice is mirrored about
the real axis, so the whole tower has a vertical mirror plane, and the pole lies in it. A strand
at angle t that pierces the pole has a twin at −t piercing at the same height. Beads therefore
come two strands at a time, and the only exceptions are the strands that are their own mirror,
t = 0° or 180°, which come from real z. Five is odd, so at least one bead must sit on such a
strand: **every real quintic has a real root**. That is the viewer's own "an odd-degree curve
must cross the axis" (IVT, Q36), now coming out of the plane. Twist in 0.4i (q) and the mirror
breaks: each double bead slides apart vertically, 0.575 into 0.514 and 0.642, and 1.415 into
1.386 and 1.448 (✓).

**Seen and heard.** A slow orbit of the tower. At 0.575 two colours (91.8° and 268.2°) meet at
one bead. At 1.509 a single strand of one colour (180°) touches. The mirror plane is drawn as
faint glass. A slider labelled 0.4i: the glass shatters, and the double beads part like
zippers. In sound, the double chime splits into two chimes, a short interval apart.

**Serves.** The pairs beat (B10), turned from a problem into a theorem the viewer predicts, plus
the parity bonus that links to what they already know.

**Returns.**
- *The tower, re-inked by crank angle.* The viewer learns that a still object explains the
  process's double clicks: symmetry, not luck.
- *q on the tower.* An outcome the viewer can predict from the symmetry: break the mirror and
  the beads must part.

**Colour caution.** If the ink elsewhere means direction from the pin to the pen (P18), the
tower's crank-angle ink needs its own key, so that hue means one thing per scene.

---

## 6. The rescaled frame: why a hair and a stadium stack into one honest tower (rank 6)

**One object.** One frame of the knob sweep, divided by its own size (the breathing camera T17,
or the tower's 1/(1 + R⁵)).

**Idea 1.** P70: the z⁵ arm is 0.0024 of the constant at R = 0.3 and 243 times it at R = 3, so
the real machine must grow 100,000-fold.
**Idea 2.** P12 ★: the tower stacks every radius into one object.

**Why the second follows from the first.** Shrinking a frame by a positive number leaves the
direction from the pin to the pen unchanged at every instant, so the count is untouched. That is
the only reason a 100,000-fold range can be stacked into one tower without lying. Take away the
rescale and the tower is a hair at its base and the size of a stadium at its top. Take away the
tower and the rescale is just a camera move.

**Seen and heard.** A blueprint of the size problem with a scale bar running. The camera
breathes out to keep the drawing framed, and the voice says once "shrinking never adds or
removes a loop: the needle only sees direction". The framed frames lift off one by one and stack
into the tower.

**Serves.** S2 (the count holds under smooth change), by making the definition "direction only"
do visible work.

**Returns.**
- *The needle (P14), on a rescaled frame.* The viewer sees that the needle's angle is unchanged
  by the shrink, which is the definition being used rather than merely stated.

---

## 7. Cages at two scales: a twist that can't move a root, a hair that moves it a mile (rank 7)

**One object.** The arm-race chart (P29 ★) with its green windows and amber rings.

**Idea 1.** RM-P1 ★ / RM-D2: green windows cage the roots. Twisting A's z² arm through a full
turn leaves its roots rattling inside 0.561-0.599 and 1.348-1.509, and the count at R = 1 never
leaves 2.
**Idea 2.** CS-P10 / LM-P14 / CS-K4: Wilkinson's (z − 1)...(z − 20) has no green window between
R = 0.2 and 296. A nudge of 2^−23 to one arm sends ten roots off the line, yet the count on
|z| = 30 stays 20.

**Why the second follows from the first.** If cages come only from green windows, then a chart
that is amber everywhere has no cages, so its roots must be free to fly. A huge change of angle
can't move A's roots across a wall, but a hair can scatter Wilkinson's, while the whole count on
a far circle, where the top arm wins, stays the same.

**Seen and heard.** A's chart and cage rattle, then the same chart for Wilkinson: a flat amber
roof. The voice asks: "Predict what a hair does." Roots burst into pairs, and the far circle's
counter sits on 20 unmoved.

**Serves.** S4 ("counting is digital, finding is analog"). This is an aside after the theorem.

**Returns.**
- *The arm-race chart for a new machine.* An outcome the viewer can predict from the cage idea
  before seeing it.

---

## 8. The peeled chain: where along the arms the count is decided (rank 8, weakest)

**One object.** The belt tower LM-P2 with its layers peeled apart, so that every joint is a pen
inking its own partial sum.

**Idea 1.** LM-P2: joint k draws a_0 + ... + a_k z^k.
**Idea 2.** D4 ★: an arm shorter than its joint's distance from the pin cannot change that
joint's count.

**Why the second follows from the first.** Read the joints' counts up the chain. At R = 3 they
are 0, 2, 5, because each arm beats everything before it (27 > 1, 243 > 28). At R = 1 they are
0, 2, 2: the top arm, length 1, is shorter than joint 2's distance (≥ 2), so it passes the count
on. At R = 1.45 they are 0, 2, 4 (✓). Here the top arm (6.41) is long enough to reach the pin
from joint 2 (≥ 5.31) but does not beat the rest (7.31), so it changes the count by 2, which is
not its own speed of 5. The amber "4" becomes visible as a disagreement between two inks.

**Seen and heard.** Three inks in the arms' colours, each with its own small counter by the pin.

**Serves.** S1, and the honest note of P29 ("the step to 4 sits where no arm wins").

**Returns.**
- *The knob sweep with the inks peeled.* The viewer learns that the 4 was decided by angles, not
  by any one arm, which motivates GD-P11 if the path wants it.

---

## Considered and left out

- **The tower's bead is P7's passage** (the slicing plane at 0.5751). This restates one event in
  two coats, and neither changes what the other means. It is a staple. P7 is better entered from
  the knob sweep (T15).
- **P20's lasso pulled tight with P3's star.** Both say "at huge R the chain is the top arm";
  this is D4's own proves line.
- **P13's harmonograph spiral as a still that holds the whole process.** Its per-turn thresholds
  are not root radii (FLAG), so the still misreports the process.
- **Gauss's sun far out (P61) with the two-bit clicker on a tiny circle (CS-P3).** It makes
  "20 doors = 5 × 4" tempting, but doors can join without a root, so it proves only at least
  one, and only with Gauss's gap filled.
- **LM-P1's fan with D4.** The fan shows R against 1, but A's handovers sit at 0.56-0.60 and
  1.35-1.51 because of the coefficient 3, so the fan alone predicts the wrong place.
- **e^z (P65) as one arm against the whole chain.** P65 already says it.
