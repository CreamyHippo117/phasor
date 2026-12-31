# Weaves across fields (one lens's object doing another lens's job)

Weaver: across fields. Read: brief, TASTE, scene-plan House rules and Weave, map.md (counts,
crossings, fertile lenses, ★ list, settled facts, the ★ items in place, every round-two picture and
crossing). New numbers come from `weaves/fields_checks.py` (NumPy; run with `uv run python
plans/spirograph-fta.work/weaves/fields_checks.py`), marked ✓f. Numbers marked ✓ are the map's own.

Spine sentences these weaves can serve (labels only; the paths choose the real spine):
- **S1** A closed loop goes round the pin a whole number of times, and that number can change only
  when the curve passes through the pin, i.e. at a zero.
- **S2** On a tiny circle the constant arm is longer than all the others together (0 loops); on a
  huge circle the fastest arm is (n loops). *The biggest arm wins.*
- **S3** So turning the knob from tiny to huge sweeps over zeros: n of them.
- **S4** Every arm turns forwards, so the count can only climb (never negative).

Ranked strongest first. Seven weaves; two near-misses are noted at the end as staples.

---

## 1. Why you never see Venus at midnight (the leash wedge)

**The one object:** the *wedge* from the pin: two lines from the pin, tangent to the leash disk
that rides on the walker's arm tip (P27's disk, seen from the lamppost).

**Idea 1 [PH/ARC, P41, D37, M42]:** Ptolemy's sky. From Earth, Venus is a two-arm machine: the
Sun's arm (length 1, once a year) plus Venus's arm round the Sun (0.723). Venus is never seen
more than 46.3° from the Sun (✓f: arcsin 0.7233 = 46.33°), so it is a morning or evening star and
never stands high at midnight.

**Idea 2 [TOP/TW, D4 ★, P27 ★, M4]:** the dog-on-a-leash lemma: if one arm is longer than all the
others together, the pen loops the pin exactly as that arm does. The map asserts it and checks it
with 243 > 28, but has no picture of *why* it is true.

**Why the second follows from the first, in the one object:** the 46° rule *is* the lemma's proof.
A dog within leash length L of a walker at distance W from the post is never more than
arcsin(L/W) off the walker's bearing, as seen from the post (the two tangent lines). The wedge is
narrower than a half-plane, so the dog can never get to the far side of the post without the
wedge (that is, the walker) going round too. Their turn counts are equal. Venus loops Earth once a
year because the Sun's arm is longer: 8 windings in 8 years (✓, P41). The same wedge on A:
at R = 3 the walker is the z^5 arm (243), leash 28, wedge half-angle 6.62°; the pen's actual
largest deviation is 6.52° (✓f), so it loops 5 times. At R = 0.3 the walker is the constant arm
(1, standing still), leash 0.272, wedge 15.8° about due east (✓f: max deviation 15.80°): the pen
can never get round the pin, 0 loops. Both ends of the proof are one wedge.

**The failure is the same object:** turn the knob down from 3: the wedge opens (23.97° at R = 2,
55.87° at R = 1.6 ✓f) and becomes a flat half-plane, a straight line through the pin, exactly when
L = W, at R = 1.5094 (✓f). That is the instant P27's arms fold into the closed triangle at the real
root (−7.835 + 6.835 + 1 = 0, ✓). At the low end the wedge goes flat at R = 0.5611 (✓f), where GD-K6
says the arms line up against the constant arm. A flat wedge is the arms lying on one line; that
is the only way the leash bound can be reached, which is why both bounds are tight (RM-D2's cage
walls are these two radii).

**What the viewer sees and hears:** a night sky from above, Earth as the white pin, the Sun on its
yearly arm, Venus on its small arm drawing its five-petalled rose (P41). From Earth two faint
searchlight lines graze the circle Venus rides on: a 46° wedge round the Sun's direction that
sweeps round once a year, Venus swinging inside it and never leaving. Voice: "Venus is never more
than 46 degrees from the Sun; that is why you have never seen it at midnight. And that is enough
to tell you how many times it goes round us." Cross-fade the sky into A's chain at R = 3: the same
searchlight wedge, 6.6° wide, round the z^5 arm, the pen inside it. The knob turns down and the
wedge opens like a fan; a soft rising tone with the wedge angle; at 1.509 the wedge goes flat with a
click, the three arms lie on one line, the pen touches the pin.

**Spine:** S2 (and the tight bounds 0.561 and 1.509 that the arm race uses).

**Returns:**
- *A's chain at R = 3 (return of P27).* Gain: the lemma, which the viewer had only as an
  inequality, now has a reason they can see: a wedge narrower than a half-plane cannot be got round.
- *The tiny circle, R = 0.3 (return of P28).* Gain: the "0" end is the same wedge with a walker that
  stands still, so the viewer sees one rule, not two lemmas.
- *The wedge going flat at 1.509 (return of P27's triangle).* Gain: the "not a coincidence" beat now
  has its cause: the bound is reached only when the wedge is a straight line, i.e. the arms are
  collinear, i.e. the pen can touch the pin.
- *Optional: Mars.* Mars's own arm (1.524) beats Earth's (1), so Mars is the walker: it winds round
  us 42 times in 79 years, its own count, and it can stand at midnight; its 37 retrograde curls
  are not loops (✓ P41; ✓f 79/1.881 = 42.0, 79/2.135 = 37.0). Gain: the *other* end of the lemma in the
  sky (the bigger arm sets the count whichever arm it is), plus the curls-are-not-loops warning
  (P39 ★) in a picture already loved. Drop it if P39 has already done that job.

**Introduce first:** Venus geocentric needs ~15 s (Earth at the centre, the Sun on an arm, Venus on
an arm on the Sun). The wedge needs "the tangent lines from a point to a circle"; arcsin can stay
off screen (say "the wedge is narrower the shorter the leash"). Honest: planets' speeds are not
whole multiples (B21); the lemma never needs them to be.

---

## 2. The pin walks home (why the tripwire counts)

**The one object:** a frozen drawing (A at R = 1.2) with the tripwire ray from the pin to the edge,
and the pin itself as a bead that can slide along that ray.

**Idea 1 [TOP/MU/GD, P17 ★, GD-P3]:** the tripwire: count signed crossings of one ray (tick
anticlockwise, tock clockwise) and you get the loops. The map states it and checks it (A at
R = 1.2: 4 crossings, net 2 ✓) but never says why it works.

**Idea 2 [DH/EE, K10, P48, D24, X4]:** the moving pin (Nyquist's way: the curve sits and the pin
moves). Each strand the pin crosses changes the count by one; far outside the drawing the count is 0.

**Why the second follows from the first, in the one object:** slide the pin out along the
tripwire. It crosses exactly the strands the tripwire crosses, at exactly those ticks, and each
one changes its count by one, with the tick's sign; at the edge the count is 0. So the count at
the pin = the signed sum of the ticks. The tripwire rule is the moving pin's walk home, read
backwards. Up-ray numbers for A at R = 1.2 (✓f): crossings at distances 1.552 (tock), 2.532, 4.278,
6.630 (ticks); the pin's count walking out goes 2 → 3 → 2 → 1 → 0. That is a region of count 3
the viewer did not expect, between 1.552 and 2.532 (P48's region map, earned rather than shown).

**The EE and root-locus consequence, in the same object [GEO P35, RM-K1, X5]:** moving the pin to
w is the same as subtracting w from the constant arm ("the pin is just a_0", P35). So the
pin's count at distance K up the ray is the number of zeros of A − iK inside |z| = 1.2, and each tick
is a zero of a neighbouring polynomial crossing the circle. On the left ray the two ticks sit at
K = 5.0, crank angles ±100.4°, and A + 5 has a mirror pair at modulus 1.2001 (✓, ✓f): a double tick
for a real shift, as P34 predicts.

**What the viewer sees and hears:** the drawing held still; the tripwire glows; the pin lifts off
the centre as a bead on that wire and slides outward. Each strand it passes rings (high for a tick,
low for a tock) and the count beside it steps; the region it sits in brightens or dims (P48's
shading). At the frame's edge: 0, silence. Then the bead slides back in and the same notes play in
reverse, counting up to 2: "that is all the tripwire was doing: walking the pin home." For the person
only, one line: "move the pin to −1/K and this is Nyquist."

**Spine:** S1 (the count changes only at a crossing, now seen with the pin moving), and it makes
the tripwire, the viewer's hand-counting tool, a consequence, not a trick.

**Returns:**
- *The tripwire (return of P17).* Gain: the viewer learns why signed crossings count, so the
  tool can be trusted on drawings too tangled to follow.
- *The pin as a_0 (return of P35, or its first use).* Gain: "move the pin" and "change the
  constant arm" are one move, so every tick on the ray is a root of a family member; the knob
  proof secretly finds zeros of every A − w, not only of A (seeds D11, "every value is hit n
  times").
- *For the person: Nyquist (X4, P75).* Gain: their EE criterion is this walk with the roles
  swapped, said in one line; cut for the viewer if it costs more than that.

**Introduce first:** S1 and the tripwire must already exist; the region shading is new and is
introduced by the walk itself.

---

## 3. The camera swears it went backwards (aliasing builds the forbidden arm)

**The one object:** A's chain at R = 3 filmed at N frames a lap; the dots joined by chords (CS-P1 ★),
plus the ghost machine the camera "thinks" it saw.

**Idea 1 [CS, CS-P1 ★, CS-P2, GD-P5, CS-D4]:** aliasing: sampled N times a lap, harmonic 5 shows up
as 5 − N. At N = 9 the dot polygon winds −4: "four times round backwards".

**Idea 2 [DH/PH/TOP, D10, P49, Q28, B2, P69 ★]:** a polynomial cannot wind backwards, because every
arm turns forwards; only a backward arm (a pole, or the shop toy's pen arm) can give a negative count.

**Why the second follows from the first, in the one object:** the N dots are exactly fitted by one
machine with frequencies folded into (−N/2, N/2]. At N = 9 that machine is 243·e^{−4it} +
27·e^{2it} + 1 (✓f): the camera has built a machine whose biggest arm turns *backwards*. The leash
lemma (D4) then predicts the wrong answer exactly: the backward arm wins, so −4. The same holds for
every N (✓f: ghost-machine count = polygon count = 1, 0, −1, −2, −3, −4 for N = 4 ... 9; N = 10 is the
coin toss, the top harmonic on the fold; 5 from N = 11 on). So the miscount is not noise: it is the
forbidden backward arm, made by the observer, and it lies exactly as the lemma says it should. The
cure (more than 2n frames a lap) is the Nyquist rate from the viewer's signals course.

**What the viewer sees and hears:** a wagon wheel in an old western spinning backwards (10 s
bridge, CS-P2); then the toy, the frame-rate dial lowered: the chords cut corners, the count holds
at 5 to N = 11, flickers at 10, then the polygon visibly winds the wrong way. Beside it the ghost
machine assembles from the dots: three arms, the big one glowing a warning colour and turning
clockwise. "The camera has invented an arm that turns backwards. And a backward arm that wins gives
exactly this count: 5 − 9 = −4." One line on screen: −4 = 5 − 9. A shutter click per frame; it goes
from a rattle to a slow tick as N drops.

**Spine:** S4 (forward arms ⇒ never negative), and S2 used as a predicting tool.

**Returns:**
- *The leash lemma (return of D4/P27).* Gain: the viewer uses the lemma to predict a number they
  could not have guessed (−4), so the lemma becomes a tool, not a slogan.
- *The shop toy's backward pen arm (P69, B2, later).* Gain: when the real toy's count comes out
  negative, the viewer can predict it before it is drawn, having seen a backward arm win once.
  The camera's backward arm is fake and the toy's is real, and the arithmetic is the same.

**Introduce first:** sampling in one phrase ("a computer only looks now and then"), via the wagon
wheel. Place after S2, before the shop-toy break. Honest: the ghost machine is not a shop toy (its
two arms have speeds 2 and −4 and the backward one wins, which an inside wheel cannot do);
don't claim it is.

---

## 4. The bot's opening book (where the computer has to think is where the zeros are)

**The one object:** P29's arm-race chart (log arm length vs log R; green where one arm beats the
rest, amber where none does), read as a bot's opening book, with a "thinking time" strip beneath.

**Idea 1 [GD, GD-P14, GD-K4; the 2swap Connect 4 reference]:** a bot that answers instantly from a
book in green (0 below 0.561, 2 on 0.599-1.348, 5 above 1.5094, settled) and must search (draw a
lap) in amber.

**Idea 2 [CS, CS-P4, CS-P5, CS-D4]:** a certified count's cost (samples needed so no step can
reach the pin) spikes exactly at root radii: 3,778 at R = 0.574, 1,388 at 1.4, 2,070 at 1.5, but 36
at 0.8, 61 at 2, 38 at 3 (✓).

**Why the second follows from the first, in the one object:** a book move in green holds for *every*
choice of arm angles (the leash reads only lengths: RM-D2 ★, RM-P1 ★, GD-P11), so the count is
constant across each green band, so no zero radius can lie in green. Every zero lives in amber,
where the bot must search, and inside amber the search gets slowest exactly where the curve
grazes the pin. The bot's thinking-time strip *is* a root map. This is the person's own
inspiration point (no unbounded search): the proof is a book plus a bounded search, and the search
is needed only near zeros.

**What the viewer sees and hears:** the chart with a scoreboard (human guess card vs bot); the knob
jumps to random R; in green the bot slaps down its answer with a buzzer-beater "book!"; in amber it
says "must draw", a lap runs, and its think-time bar grows, towering at 0.575, 1.415, 1.509. The
cursor holds still while the twist knob (RM-P1) spins the arm angles: green answers do not move;
amber ones flicker (R = 1.45: 3 or 4, ✓).

**Spine:** S2 (the ends) and S3 (zeros hide where no arm wins: the amber rings 0.561-0.599 holding
two, 1.348-1.509 holding three).

**Returns:**
- *The arm-race chart (return of P29).* Gain: the chart becomes a strategy with a payoff: it
  tells you where you need not look, which is the same as where the zeros can't be.
- *The twist knob over green (return of RM-P1's cage).* Gain: the book does not even need the
  angles, so one chart answers for a whole family of machines, an outcome the viewer would not
  predict.

**Introduce first:** P29 (arm lengths as lines on a log chart) and S2; the "certified" idea needs
one sentence ("step shorter than your distance to the pin and you can't jump over it").

---

## 5. The toy you bought does the proof after all (the shop toy in the coefficient plane)

**The one object:** a real two-arm Spirograph curve with ring : wheel = 5 : 3, drawn in the plane of
A's middle coefficient c, with a pin at c = 3.

**Idea 1 [PH/GEO, P69 ★, B2, B25, K2]:** the shop toy fails: its pen arm turns backwards, its count
can be negative, it can never give 5, and its only knob is the pen hole (K2: "the wrong kind of
knob").

**Idea 2 [RM, RM-P8, RM-K2; TOP D4]:** count of A's zeros inside |z| = R = 2 + (loops of that toy
curve round c = 3) (✓, ✓f at R = 0.3, 0.8, 1.2, 1.45, 3: 0, 2, 2, 4, 5).

**Why the second follows from the first, in the one object:** for which c does z^5 + cz^2 + 1 hit the
pin on |z| = R? Divide by z^2: c = −(z^3 + z^{−2}), a forward arm at speed 3 and a backward arm at
speed −2: the shop toy's shape, forced by algebra. The toy's own failure mode decides the ends:
for small R its backward arm (R^{−2}) is longest and wins, −2; for large R the forward arm (R^3)
wins, +3; so 2 + (−2) = 0 and 2 + 3 = 5 by the leash lemma. The backward gear that broke the toy is
exactly what makes the small-R count 0. And the knob is (nearly) the toy's pen hole: the ratio
of backward to forward arm is R^{−5} (✓f), so turning R up slides the pen hole in, while the pin drifts
toward the centre (the forward arm also grows like R^3).

**What the viewer sees and hears:** the comic purchase beat (B25: "it doesn't have a knob, and its
gear goes backwards") ends with the toy put back in the drawer. Later the same toy, glowing, slides
onto a new plane labelled c with a pin at 3; the knob turns; a small backward-wound flower round the
pin (count −2) slowly swells into a forward rosette (+3), sweeping the pin at 0.5751, 1.4154, 1.5094
(✓ RM-P8), the same chimes as the knob sweep. "2 plus the toy's count": 0, 2, 4, 5.

**Spine:** S2 and S3, from a second plane; it also redeems the "where it breaks" beat.

**Returns:**
- *The shop toy (return of P69).* Gain: the viewer finds that the backward arm is not wrong,
  only a different count, and that the toy which "can never give 5" gives the hero's staircase.
- *The knob-sweep chimes at 0.575, 1.415, 1.509 (return of P4).* Gain: the same three moments
  from a picture in which nothing about A is drawn, only one of its coefficients, which is an outcome
  they could not predict.

**Introduce first:** the c-plane needs one sentence ("now ask the question the other way: which
values of the middle number make this machine touch the pin?") and "multiplying adds turns" (z^2
contributes its 2). It belongs after the theorem or as a coda; it is heavy for mid-proof. Check a
real set has a 5 : 3 pair (105-tooth ring with 63-tooth wheel is the likely one: unverified).

---

## 6. The two-bit counter is Gauss's 1799 picture

**The one object:** the quadrant clicker (CS-P3 ★): two signs (is Re p positive? is Im p positive?)
and a counter, its wiring drawn back on the input plane.

**Idea 1 [CS, CS-P3 ★, CS-D6]:** the dumbest machine (two bits plus a counter, "you could build this
in a block game") counts loops: four lamp steps per loop; A at R = 3 makes 20 steps (✓).

**Idea 2 [GEO/ARC, P61, M10, D17, X16]:** Gauss's 1799 proof: the curves Re p = 0 (blue) and Im p = 0
(orange) leave by 2n alternating doors far out, so inside they must cross n times; the crossings are
the zeros.

**Why the second follows from the first, in the one object:** a lamp changes exactly when z crosses
a blue or an orange curve, so the clicker's two wires drawn on the input plane *are* Gauss's two
curves (CS-K1). Far out the circle passes 2n blue and 2n orange doors: 4n lamp steps, n loops. As
the circle shrinks the lamp sequence can lose steps in two ways only: a grazed curve (two opposite
steps vanish, no change) or a point where blue meets orange, where both bits are zero at once, the
one state the machine cannot show: a zero. So Gauss's crossings are exactly the places where the
two-bit machine goes blind.

**What the viewer sees and hears:** a crude block-game build: two comparators, four lamps in a ring,
a counter. It runs on A at R = 3, clicking round 20 times. Then the camera pulls back to the input
plane and every click leaves a coloured stub where the circle crossed a wire: blue stubs and orange
stubs, alternating, 20 of each colour round the big circle. Shrink the circle and the stubs join into
Gauss's curves, bending and meeting at five points. "This toy computer's wiring diagram is the
picture Gauss drew at 22." (History framing to check: Gauss 1799 at 22.)

**Spine:** S1 (changes only at a zero: here, where both bits vanish together) and S3 (n crossings).

**Returns:**
- *The clicker (return of CS-P3, after the knob sweep).* Gain: the fun costume turns out to be a
  historical proof, so the viewer meets a second route up the mountain without a new picture.
- *For the person: the 50:50 lifeline (GD-P12) as one line.* The real axis is one of the orange curves'
  rays, and the sign of p on it is one bit (parity). Gain: why the line sees only odd/even and the
  plane sees the number. Drop it if D13 or GD-D4 is used elsewhere.

**Introduce first:** quadrants of the pen plane, Re/Im in words ("left or right of the pin, above or
below"); the clicker before Gauss.

---

## 7. Five ways to build the machine (exactly n, by hand and by y' = −y)

**The one object:** the back-driven machine (LM-P6 ★): a hand on the pen instead of the crank.

**Idea 1 [LM/PH, LM-P6 ★, LM-D4]:** driven backwards the machine is a 5 : 1 reduction gear: push the
pen once round a big circle and the crank creeps a fifth of a turn (0.199, ✓); five pushes bring it
home. So over one far pen position there are five crank settings: five ways to assemble it.

**Idea 2 [DY/CA, P55, D22, M15]:** continuous Newton: pull the pen straight in toward the pin, its
distance shrinking like e^{−t} (y' = −y from the viewer's ODE course); the input slides onto a root.

**Why the second follows from the first, in the one object:** take each of the five assemblies over
a far point and pull the pen straight in. Each one is carried along by the rigid machine and lands on
a root, and two of them cannot land on the same simple root, because the machine near a simple zero
is a rotation and scaling (LM-P12: it can't fold two inputs onto one). So five assemblies, five
different roots (✓f: from w = 1000e^{0.3i} the five lifts land on −1.5094, 0.7727 ± 1.1858i,
−0.0180 ± 0.5748i, all five). This is the map's stated gap, a picture for *exactly* n rather than
at least one, and it needs no factor theorem.

**What the viewer sees and hears:** the brass machine, crank dial large; a gloved hand grabs the pen
and walks it round a huge circle; the crank dial creeps a fifth; four more laps, each with a
ratchet click, and the dial is home. Five ghost copies of the machine, one per click, stand over
the same far point. Then each in turn: the hand draws the pen straight into the pin with a long
decaying glide (the pen's distance printed shrinking like e^{−t}); a clunk as it seats; a gem lights
on the input plane. Five clunks, five gems.

**Spine:** S3 (n zeros, not only one).

**Returns:**
- *The big circle's 5 loops (return of the S2 end).* Gain: run backwards, the "n" in "loops n
  times" becomes the number of ways to assemble the machine, which the viewer can count with their
  hand.
- *y' = −y (return of their ODE course).* Gain: the first equation they ever solved steers a root
  finder. Keep it to one line; drop it if the pull is just shown.

**Introduce first:** S2 at the big circle; "the machine is rigid, so the input follows the pen" in one
sentence. Honest: the straight pull must avoid the machine's stuck points (critical values 1,
3.033, −0.016 ± 1.760i, ✓ LM-P6); a pull that hits one is where two assemblies meet.

---

## Near-misses (staples, left out)

- **The fat pen = the leash disk (LM-P5, LM-K2, CS-D1).** True (at R = 3 the machine could be 215
  sloppy and still say 5), but in one object it only says weave 1's inequality again with another
  name. At most one spoken line inside weave 1, not a weave.
- **Bernoulli's recurrence meets the leash at 1.5094 (CS-K3).** The two numbers agree for A because
  the leash bound happens to be reached at a root; neither follows from the other in general. Two
  good ideas side by side.
- **Bugle from samples (CS-K2) and the wagon wheel heard (GD-K5)** are across-senses weaves; left to
  that weaver.
