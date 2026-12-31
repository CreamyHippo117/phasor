# Map: a spirograph proves the fundamental theorem of algebra (round one, merged)

Merged from `merge/partA.md`, `partB.md`, `partC.md` (14 lenses). Repeats across the parts are
written once, in the best wording, with every lens that had them. Nothing is judged out.
**Settled facts** (end of file) override any lens; where a lens number disagreed with them it
has been corrected in place and marked "(settled)".

## Counts (round one)

| Branch | Count | Target (both rounds) | Short? |
|---|---|---|---|
| Q opening questions | 85 | 40 | no |
| D destinations | 38 | 20 | no |
| P central pictures | 96 | 40 | no |
| W ways of seeing | 47 | 20 | no |
| M math (named results + worked-number groups) | 42 | 20 | no |
| C cases | 40 | 20 | no |
| X connections | 41 | 20 | no |
| H things to hear | 38 | 20 | no |
| T transitions | 52 | 20 | no |
| E endings | 47 | 20 | no |
| B where the look breaks | 25 | 20 | no |

No branch is short of target. Thinnest relative to need: **B** (25; most items are variants of
"no knob" and "backward gear") and **C** for *complex-coefficient single-jump* cases a viewer
can check by eye (only three are clean: (z − 1)(z − 2i)(z + 3), z^2 + iz + 1, z^3 + 2z + i).
Round two should also look for: opening questions that are not "predict the count", endings
that are not "replay the knob", and pictures for the *exactly n* step (most pictures prove
"at least one").

Also in this file: 16 crossings (K1-K16), the three most fertile lenses, 20 ★ marks in place
(18 entries in the ★ list), settled facts, and a to-reconcile list.

### Lens tags

Part A: **CA** complex analyst, **TOP** topologist, **TW** textbook writer, **GEO** geometer,
**ARC** archivist. Part B: **DH** duality hunter, **PR** probabilist, **DY** dynamicist, **PH**
physicist/machinist, **MU** musician. Part C: **ST** story, **CI** cinematographer, **PX**
phasor expert, **2S** 2swap student. "✓" = the lens checked the number with NumPy; "(check)",
"(unverified)" and **FLAG** kept as the lenses wrote them.

### Names used below

- **A** = z^5 + 3z^2 + 1 (the hero; real coefficients). Roots −1.5094; 0.7727 ± 1.1858i
  (|·| 1.4154); −0.0180 ± 0.5748i (|·| 0.5751). Loops 0, 2, 4, 5 at R = 0.3, 0.8, 1.45, 3.
- **q** = z^5 + 3z^2 + 0.4iz + 1 (A with one complex coefficient): zero radii 0.514, 0.642,
  1.386, 1.448, 1.511 (✓ re-checked in this merge); loops 0..5 one at a time. [PX]
- **Steps cubic** = (z − 1)(z − 2i)(z + 3) = z^3 + (2 − 2i)z^2 + (−3 − 4i)z + 6i: single steps
  at R = 1, 2, 3. [TOP]
- **Golden quadratic** z^2 + iz + 1 (0.618, 1.618) [CI]; **golden cubic** z^3 + 2z + i (1/φ, 1,
  φ; a rotated real cubic) [TW]. (z^3 + 2iz + 1 [CA][DY] has radii 0.484, 1.302, 1.586 and is a
  different polynomial; φ is only its leash bound.)

---

## Q. Opening questions

**Predict the toy**
- **Q1** "Arms on arms, one knob. How many times will the pen loop the pin when I'm done?"
  Lock in a guess (0? 5? it changes, in jumps). [CA TOP TW DY PH ST CI PX 2S]
- **Q2** Count the petals of A on |z| = 3 and guess (5). [TW]
- **Q3** Two finished drawings, cold: same machine, 0 loops here, 5 there. What changed, and
  what had to happen in between? (The knob is the reveal.) [TOP GEO ARC DH CI 2S]
- **Q4** Where is the pen when the knob is at zero? (A dot at a_0.) Now make it screen-sized
  (n fat loops). What happened in between? [CI PX]
- **Q5** ★ Can the count go 0, 0.5, 1 smoothly? Can a closed loop go round a pin two and a half
  times? (No: it ends where it started; that one fact carries the proof.) [CA TOP DY 2S]
- **Q6** A whole number that can only change a little at a time: can it change at all? [TOP]
- **Q7** Creep, jump or skip? When exactly is a loop born, and can one ever die? [DY]
- **Q8** Watch the pen: does it ever pass through the pin? And when it does, what does that say
  about the polynomial? (p(z) = 0: we drew a root.) [CA TOP TW PH 2S]
- **Q9** Shrink the first arm to nothing, then make it huge: more loops or fewer? [TW]
- **Q10** Who is the boss? The constant arm never moves, the z^5 arm spins five times as fast;
  point at the arm in charge; when does the job change hands? (The handovers are where zeros
  live.) [TW GEO DH PH DY CI PX 2S]
- **Q11** If every arm is the same size on average, which wins, slow or fast? Where is the tug
  of war a draw? [PR]
- **Q12** Turn a radio's treble knob all the way up: which note do you hear? (R is a treble
  tilt; the loudest harmonic decides the count.) [DH]
- **Q13** A drummer keeps 2 against 5: which beat does a dancer standing at the pin follow? [MU]
- **Q14** From only the drawing on a huge circle, can you tell the degree? [CA GEO]
- **Q15** A sealed spirograph whose arms you cannot see: can you count its roots by watching the
  pen? / "Pick a circle: how many roots inside, without solving?" / "Can you count something you
  can't find?" [TOP TW ST 2S]
- **Q16** Shrink the circle to a dot round a point: how many loops? (0 unless it sits on a zero.)
  [CA]
- **Q17** ★ Can you build a spirograph whose pen never touches the pin, a polynomial with no
  roots (complex coefficients allowed)? Which arm would you need? (Only by cheating: a backward
  z̄ arm, or no spinning arm.) [TOP GEO CI 2S]
- **Q18** Why is the answer always a whole number between 0 and the number of gears? Why exactly
  five, never four or six? [DH DY PX]
- **Q19** Every degree-5 machine starts untangled and ends wrapped five times: how does the rope
  get from 0 wraps to 5? (Only by slipping over the top of the pole.) [PH]
- **Q20** Turn one knob and a sound goes from silence to a pure high note; on the way it must
  click. Why, and how many times? Why does every quintic end on harmonic 5? [MU]
- **Q21** "Here is a machine with a crank, a knob and a pen. Turn the knob up. Will the pen ever
  hit the pin?" Viewer bets first. [PH]

**Counting the right loops**
- **Q22** A spirograph flower has 5 petals: how many times does it go round its centre?
  Counting petals gives the wrong answer (A on a tiny circle visibly curls, loops the pin 0
  times; z^5 + 5z has four curls and one zero inside). [TOP GEO ARC DY ST]
- **Q23** The pen stops dead, makes a cusp, then a tiny curl appears: a new loop round the pin?
  [DY]
- **Q24** "Stand on the pin and keep your eyes on the pen: how many times do you spin round?"
  (pilot of a tethered toy plane; an observer turning their head) [PH CI 2S]
- **Q25** Tie a rope from pin to pen like a tetherball: how tangled after one crank? [PH]
- **Q26** A teacup on a turntable on a turntable: how many times does the rider face the park's
  centre lamp? [PH]
- **Q27** A Shepard tone rises and comes back every bar: how many octaves did it climb? [MU]
- **Q28** Can a spirograph go round its pin backwards? Every gear turns forwards; can the pen
  still net-circle clockwise? (No: ✓ A at R = 1.2 gives only 0..3 on a grid. Backward curls,
  yes; net backward loops, never. The cleanest hook, answered only at the end.) [DH]
- **Q29** The big wheel with the hole near its rim on a real Spirograph: which way does the pen
  wind round the centre? (Backwards.) [PX]

**Pairs and symmetry**
- **Q30** The fastest arm wins on a huge circle, so why did the count go 0, 2, 4, 5 and never
  1 or 3? "Five at the end, two came at once: why?" Why do x^2 + 1's roots come as a pair?
  [CA TOP TW ST CI]
- **Q31** Why does this drawing have three-fold symmetry and a mirror, with the pin off centre?
  Two drawings, same shape, one shifted: one wraps the pin, one doesn't. (Only a_0 moved.) [GEO]
- **Q32** Is the double root cheating? z^2 has one root: why say two? [ST]

**The worry the theorem answers**
- **Q33** x^2 + 1 forced us to invent i. Will x^5 + 3x^2 + 1, or a degree-100 monster, force
  another invention? Does i need a sibling? (The theorem as a worry, as it arose.) [CA ARC ST]
- **Q34** ★ "x^2 + 1 has no roots. Or does it? Where did they go?" Its toy is a circle of radius
  R^2 round 1 traced twice; at R = 1 it goes through the pin twice a lap (z = ±i), a double
  flash. [TOP TW GEO DH PH MU CI PX 2S]
- **Q35** Every polynomial you ever met had roots once complex numbers were allowed: luck? Could
  someone build one that dodges every complex number? [TOP]
- **Q36** Why does the line lie? Odd degree must cross the axis; x^2 + 1 floats above forever.
  What does a second dimension buy that makes missing impossible? [ARC ST]
- **Q37** There is no formula for degree 5 (Abel 1824), so how does anyone know it has five
  roots? x^5 − x − 1 (no radical formula; Galois group S5 unverified) still winds 5. [TW ARC ST
  CI PX 2S]
- **Q38** Girard (1629, wording unverified): degree n, n roots "the impossible ones included". A
  has one real root: where are the other four? Most people guess real polynomials have real
  roots; four of A's five are not. [ARC ST]
- **Q39** Why is it a theorem of *algebra* when no algebra proves it? Every proof uses continuity.
  [ST]
- **Q40** Slide c in x^2 + c from −1 to +1: the roots ±1 collide at 0 and leave at right angles
  to ±i. Where did they go? (Roots as particles: they can't vanish.) [DY]
- **Q41** A random real quadratic: how often does it have real roots? (≈ 65% Gaussian, 62.7%
  uniform on [−1, 1] ✓.) Where do the others hide? [PR]
- **Q42** Newton's method for x^2 + 1 on the real line from 0.3 hops −1.517, −0.429, 0.952, ...
  forever (doubling map on cot θ). What is it looking for? Off the line it finds i in a few hops.
  [DY]

**Callbacks to the viewer's courses**
- **Q43** ODEs: guess e^{rt}, get a polynomial in r, take its roots. Who promised it has n
  roots? What if it had none? [CA TW DH MU ST 2S]
- **Q44** Every square matrix had an eigenvalue if complex ones were allowed: who promised?
  Rotation by 90°: λ^2 + 1. [CA TW DH ST 2S]
- **Q45** "Does the spring settle down?" x'' + x' + x = 0 answered with a spirograph (Mikhailov).
  [2S]

**Fourier, sound, machines, sky**
- **Q46** "You've seen circles draw a cat. Here circles draw nothing in particular: count how
  many times they loop the centre. Predict from the arms alone." [DH]
- **Q47** Can you hear how many solutions an equation has? What does a polynomial sound like?
  Speed the lap to 110 a second: can you hear a root go by? [MU DY PX]
- **Q48** Old oscilloscopes draw pictures from music: what music draws a spirograph? [MU]
- **Q49** Two sounds with the same harmonics at the same loudness: can they have different
  numbers of roots? (Yes: phase.) [MU]
- **Q50** A guitar fuzz that keeps only direction: what survives? (Exactly the root count, as
  brightness.) [MU]
- **Q51** A sound card cannot play a constant: which arm does that delete, and what goes wrong?
  [MU]
- **Q52** The tone brightens as the knob turns: is the loop count how bright it sounds? (On
  average over random machines, exactly; sample by sample, no.) [PR]
- **Q53** "A child's spirograph has only gears and a pen. Can it solve an equation?" / "Why can't
  the toy in the shop do this? What's wrong with its gears?" [PH]
- **Q54** How do you find a zero with a pencil and gears? Turn until the pen kisses the pin, read
  the dials? (Bell Labs Isograph, unverified.) [DH PH ARC]
- **Q55** An engineer and a child play with the same toy, a Nyquist plot and a spirograph: what
  does the engineer count, and why? [DH]
- **Q56** Planets loop-the-loop seen from Earth: does Mars ever go round us backwards? Venus draws
  a five-petalled rose every eight years: why five? Was Ptolemy secretly computing polynomials?
  [DH PH]
- **Q57** "Your clock is a spirograph": minute hand bolted to the hour hand's tip: 1 loop or 12 in
  12 hours? (az + bz^12: (1, 0.5) → 1, (0.5, 1) → 12 ✓.) [2S]
- **Q58** A rubber band loops twice round a nail: get it to once without lifting it over. Can a
  loop just let go of the pin? (The whole proof is this question.) [ST CI]
- **Q59** A dog on a leash walks round a lamp post; the owner goes round five times: how many
  times does the dog? (Depends on the leash: the whole lemma.) [PX]
- **Q60** "I wanted a spirograph with a radius knob. They don't make one. So I made one, and it
  turned out to be a root finder." (first-person maker opening) [2S]

**History hooks** [ARC]
- **Q61** Cardano's impossible rectangle: split 10 into two parts with product 40 (best real 5 ×
  5 = 25). He wrote 5 ± √−15 and checked them. What are these?
- **Q62** Bombelli's detour: x^3 = 15x + 4 has the answer 4, yet Cardano's formula walks through
  √−121 ((2 + i)^3 = 2 + 11i ✓). Why the detour?
- **Q63** 1799: a 22-year-old Gauss opens his thesis by tearing apart d'Alembert's, Euler's,
  Lagrange's and Laplace's proofs. What did they miss?
- **Q64** Leibniz believed x^4 + 1 could not split into real quadratics (unverified); it splits as
  (x^2 + √2x + 1)(x^2 − √2x + 1) ✓.
- **Q65** Paint where p is purely imaginary blue, purely real orange: why must the curves meet,
  exactly n times? (Gauss 1799) [ARC GEO]
- **Q66** Is there a false bottom, a valley in |p| whose floor is above sea level? Put a marble on
  height |p|: where can it rest? (Never for polynomials; yes for |z|^2 + 1.) [CA GEO ARC DY]
- **Q67** "A toy from 1965 knows something Gauss spent his doctorate on." / A children's toy
  versus Gauss's thesis: who wins? / Does a spirograph know algebra? (Honest: it proves existence
  and counts; it does not hand you the roots.) [ARC TW ST CI 2S] FLAG dates.
- **Q68** Someone built this: Bell Labs' 1930s Isograph (unverified). How did the operator know a
  root was found? [ARC]

**Failure hooks**
- **Q69** e^z is "a polynomial with infinitely many arms" and is never zero. Where does the
  argument break? Predict. (Could open or close.) [CA TW]

**Other planes and pictures**
- **Q70** Two maps of one polynomial side by side: when the circle on the left touches a dot,
  what happens on the right? [GEO]
- **Q71** Wrap the plane into a ball: the knob becomes a latitude sliding from south pole to
  north. Where does the drawing go? [GEO]
- **Q72** A plotter draws the curve for every R at once: what tapestry, what twisted horn? Where
  does the horn touch the pole through its middle? [GEO PX]
- **Q73** The toy in every toy box (wheel inside a ring) draws flowers: is that a polynomial?
  (No: its pen arm turns backwards.) [GEO ARC]

**Roots as particles / dynamics** [DY]
- **Q74** Can you steer the input so the pen draws a perfect circle round the pin? (Yes; the path
  is a map of where the roots are.)
- **Q75** If a root is a hole the pen can't cross unnoticed, can a polynomial hide one? When two
  roots crash together, can the crash destroy one?
- **Q76** Spin the constant arm c once round the pin: the two roots of z^2 − c trade places. Where
  are they after one turn? After two?

**Random machines** [PR]
- **Q77** Shake a box of gears, build a random 20-arm spirograph, turn R from 0 to 2: when do the
  20 loops arrive? (In a burst: one sample 0 at 0.7, 5 at 0.9, 13 at 1.0, 19 at 1.1.)
- **Q78** A random 20-arm machine at R = 1: how many loops? (Typically 10; exactly 10 only ≈ 22%;
  3 to 16.)
- **Q79** Mark every radius where a loop is born across a thousand random machines: what
  picture? (A ring hugging |z| = 1, tighter with more arms.)
- **Q80** Arms all of length 1, each ±: where can loops be born? (Only for 1/2 < R < 2. Why?)
- **Q81** Real coefficients: do loops still arrive one at a time? (Mostly two at a time.) Can all
  arrive at once? ((z − 2)^n yes; a random one never.)
- **Q82** The pen at R = 1 is a random walk of arrows: how far does it wander, how close to the
  pin? Is the burst at R = 1 a coincidence of units or a law? (A law: where arms balance.)

**Dares and games**
- **Q83** "Can the pen go from looping twice to three times without touching the pin? Drag it
  and fail." (interactive slider) [PX]
- **Q84** "Find the hidden mines": roots hidden in a fogged plane; one tool, a growable circle and
  a dial saying how many are inside. [ST PX]
- **Q85** Spot the impostor: three drawings, which can't come from a polynomial? (The one that
  winds clockwise round the pin.) [ST]

## D. Destinations

Obvious:
- **D1** **Every polynomial of degree n ≥ 1 has n complex zeros, counted with repeats**: 0
  loops on a tiny circle, n on a huge one, the count changes only when the curve passes through
  the pin (= the circle passes over a zero); the jumps add to n; the staircase never steps down.
  Sayable in three sentences. [all 14]

Past the obvious:
- **D2** **The loop count is a zero counter**: loops on |z| = R = zeros inside; read 0, 2, 4, 5
  off four drawings of A. Counting without finding; an algorithm (box in a quintic's roots by
  halving circles, like 2swap's bot that never searches the whole tree). [CA TW DH PH ST PX 2S]
- **D3** **A whole number that varies smoothly cannot change** until something breaks (here: the
  pen on the pin). A reusable tool: invariants, a 2-D intermediate value theorem; index theory,
  Nyquist, topological charge. [CA TOP TW DY PH ST PX 2S]
- **D4** ★ **The biggest arm wins** (dog-on-a-leash lemma): if one arrow in a sum is longer than
  all the others together, the sum turns as that arrow turns. Gives 0 and n; bounds where roots
  live (A: 0.561 < |z| ≤ 1.509); also why Venus circles Earth once a year; zeros hide where arms
  are neck and neck. [TOP TW GEO DH PH PR MU DY ST CI PX 2S]
- **D5** **Root sizes by eye** (Newton polygon / tropical, unnamed): log arm lengths are lines of
  slope k; handover radii predict root radii (0.577 for two, true 0.575; 1.442 for three, true
  1.415, 1.415, 1.509); the slope jump says how many. [DH DY PH MU PR PX TW GEO]
- **D6** **The count equals the roots inside**, not merely changes at roots: each factor (z − r_k)
  is a rope from pole r_k; multiplying adds angles; inside poles turn once, outside ones 0. The
  argument principle with no integral. Only after the theorem. [PH CA TW CI]
- **D7** **Roots can be read off the machine**: knob = modulus, crank angle at the kiss = argument
  (A: 0.575 at 91.8°/268.2°, 1.415 at 56.9°/303.1°, 1.509 at 180°). Existence becomes finding. [PH]
- **D8** **|p| has no false bottoms** (d'Alembert): from any p ≠ 0 there is a downhill step, so
  the lowest point is a zero; landscape of n pits, n − 1 passes; draining the lake. A second proof
  on the same toy. [CA TW GEO ARC DY]
- **D9** **Why polynomials are special**: finitely many arms, all spinning forward, top arm
  eventually longest. Break one and the theorem dies: e^z (no last arm), |z|^2 + 1 (an arm that
  grows but doesn't spin), z̄ (spins backwards). [CA TW GEO TOP PH CI]
- **D10** **Forward arms never wind backwards**: near a root p is "multiply by a complex number"
  (rotate, scale, never mirror), so every crossing pushes the count up; a backward arm is a pole;
  loops count zeros minus poles. [TOP GEO DH]
- **D11** **Every value is hit n times, not just 0**: move the pin anywhere and the big circle
  still winds n times; every region of the drawing carries a number of solutions; the polynomial
  wraps the plane (sphere) n times. [TOP GEO DH]
- **D12** **i finished the job**: once the plane is allowed, no polynomial equation forces a new
  number; "algebraically closed" in plain words; Cardano's scandal closed. [CA ARC ST]
- **D13** **The plane turns "maybe" into "must"**: on a line a curve can dodge zero; in the plane a
  loop that changes its winding must have swept over the pin. [ARC ST]
- **D14** **Your old courses stood on this**: n-th order constant-coefficient ODE has n e^{rt}
  modes; every matrix has a complex eigenvalue (companion matrix ✓; circulant = curve sampled at
  N roots of unity ✓). [CA TOP TW DH MU ST CI]
- **D15** **Mirror machines kiss in pairs**: real coefficients ⇒ mirror-symmetric drawing ⇒ pin
  touched at two mirror moments ⇒ jumps of two; real roots step by one; real factors of degree 1
  and 2 (Gauss's 1799 form); a drawing's symmetries read the polynomial. [TW GEO ARC PH PR MU DY ST
  2S]
- **D16** **Two counters, two kinds of event**: turns round the pin count zeros (pen hits pin);
  turns of the pen's heading count 1 + critical points (pen stops). Curls are p' = 0, not zeros.
  [GEO DY PH]
- **D17** **Gauss's own picture**: Re p = 0 and Im p = 0 leave by 2n alternating doors, so inside
  they meet n times; the doors are the pen's axis crossings. [GEO ARC]
- **D18** **Several old proofs live inside one toy**: Gauss's curves (pen on the axes through the
  pin), Argand's downhill step (a tiny spirograph), d'Alembert's gap (why the knob argument needs
  a fastest arm); Liouville and the line integral for those who have met them: four routes, one
  mountain. [ARC TW CA]
- **D19** **Obvious steps are where proofs break**: d'Alembert assumed the lowest point exists;
  Gauss that a curve entering a disc must leave; we assume a count can't jump without a hit. [ARC]
- **D20** **Existence is not a formula**: degree 5 has no formula, yet the pen still loops 5; the
  roots can be cornered as tightly as you like. [ARC TW ST PX]
- **D21** **Machines compute**: a chain of arms is a computer (lathes, tide predictors, Kempe, a
  root finder); the spirograph is the polynomial run in brass. [ARC]
- **D22** **Downhill is Newton**: walking downhill the clever way slides the pen straight into the
  pin; continuous Newton is y' = −y (p(z(t)) = p(z_0)e^{−t} ✓). [CA TW DY]
- **D23** **Roots are particles**: never created or destroyed, only moved, collided, scattered;
  "x^2 + 1 has no roots" means its roots left the real line. [DY]
- **D24** **The engineer's sameness**: Nyquist, Mikhailov, minimum phase, notch filters are all
  "count loops round a pin"; stability is a spirograph question; in the toy the circle moves and
  the roots sit, in Nyquist the roots move and the curve sits. [DH MU ARC TW 2S]
- **D25** **A polynomial on a circle is a one-sided Fourier series**: arm k is harmonic k; the
  viewer's Euler and signals course was the spirograph all along; filter zeros and antenna nulls
  are the same picture at R = 1. [DH MU PH PX 2S]
- **D26** **Direction, not loudness**: the same harmonic loudnesses with different phases give
  0, 1 or 2 loops ✓; the pin's question needs angles, which is why complex numbers (two
  channels), not one waveform. [MU]
- **D27** **Smooth timbre, integer topology**: the knob is a tilt EQ (harmonic k gains 20k·log10 R
  dB); brightness rises smoothly while the count climbs in steps. [MU DH CI]
- **D28** **Winding = octaves a Shepard tone climbs per lap**: "winding number" heard. [MU]
- **D29** For the person (EE): **Jensen's formula is a Bode plot**: lap-average of 20·log10|p| vs
  log R is exactly piecewise straight, slopes 20 dB/decade per zero inside (A: 0, 40, 80, 100) ✓.
  [MU]
- **D30** **Typical is not extreme**: the theorem guarantees n somewhere; probability says where
  they usually are (random roots hug |z| = 1). [PR CA GEO]
- **D31** **Expected loop count = average arm speed** (weighted by size squared; n/2 at R = 1);
  with many arms a phase transition at R = 1. [PR]
- **D32** **The arm-size recipe shapes the root cloud** (equal arms: ring; binomial: even on a
  globe; 1/√k!: even on a disc); reversal sends r to 1/r; ±1 arms make a lace. [PR]
- **D33** **Multiplicity is honest bookkeeping**: z^2 loops twice round every circle, so its one
  root counts twice because the picture says so. [ST]
- **D34** **Where the toy lies, and why that's fine**: real gears are fixed; the shop toy's pen arm
  spins backwards (a pole at the centre), a glimpse of the next theorem. [CI PX 2S PH]
- **D35** Feel: **roots are not found, they are trapped**: places the machine cannot pass without
  the whole drawing changing its mind; "a fact at the back of the textbook" becomes "of course".
  [CA TOP TW DY]
- **D36** Feel: **a polynomial on a circle IS a machine of spinning arms**, and domain colouring
  is the same spirograph seen from the other side (a zero is where every colour meets). [CI]
- **D37** Feel: **the sky already runs this machine**: Earth and Venus are a two-arm machine
  obeying the longest-arm rule. [PH]
- **D38** Feel: **a children's toy carried Gauss's theorem**; the twisted horn of all its drawings
  touches its axis exactly n times. [PX]

## P. Central pictures (fills / moves / proves)

**The vehicle and its meters**
- **P1** **The arm chain (the toy).** Fills: pin dead centre, white-hot; n + 1 glowing rods
  tip to tail (arm k length |a_k|R^k, pivot rings, a_0 bolted like a crank), pen brightest, ink
  hued by time round the lap; inset dial of |z| = R; [PH] a brass gear train 1 : 2 : 5 and a
  bench knob "R" / moves: one lap draws p(Re^{it}), arm k turning k times, newest ink brightest;
  then the knob turns and the drawing breathes / proves: p on a circle is the viewer's own
  arrows tip to tail. Every later picture is a zoom or costume of this one. [CA TOP TW DY PH DH
  ST CI PX 2S]
- **P2** **Arms laid out, then chained.** Fills: n + 1 turning hands in a row, hue by angle /
  moves: hand k turns k times per lap; they slide tip to tail into the chain; at large R the
  z^5 hand blurs to a disc / proves: z^k turns k times as fast; the pen is a sum of turning
  hands. [PX]
- **P3** **Star from the top arm.** Fills: z^5 arm alone, strobed 7 times a lap (star {7/5}) /
  moves: grow 3z^2, then 1, from zero; the smooth rim breaks into the spirograph / proves: the top
  arm turns n times; short lower arms only wobble it. [GEO]
- **P4** ★ **The knob sweep (showcase; one knob, one stage).** Fills: toy full size, a knob of
  light with R the only text, a big count by the pin / moves: R creeps 0.1 → 3 over ~40 s; arms
  telescope at rates R^k; the drawing swells from a wobble beside the pin to a five-lobed rosette;
  between flashes the count holds however wild the curve; at 0.575 the curve sweeps the pin
  (flash, chime) 0 → 2, at 1.415 → 4, at 1.509 → 5 / proves: the count is whole, holds under
  smooth change, and changes only at a touch; start 0, end n. Returns add something each time
  (cold, side by side, tower, heard). [CA TOP TW DY PH ST CI PX 2S]
- **P5** **The staircase.** Fills: a graph growing along the bottom, R across, count up / moves:
  flat runs, sudden risers; zoom into a riser: a true jump, not a ramp / proves: risers = roots on
  that circle, risers sum to n, the count only climbs (A: 0, +2 at 0.575, +2 at 1.415, +1 at
  1.509). [TW ST 2S]
- **P6** ★ **Two planes, one knob (the side-by-side snag).** Fills: left the z-plane with circle
  |z| = R and zeros as gems; right the drawing (variant: the corner disk swells and overlays,
  said once to be a convention) / moves: a dot runs the circle in step with the pen; when the
  ring rolls over a gem it flashes and the curve snags the pin on the same frame / proves: snag ⇔
  p(z) = 0 for a z on the circle: the root you never solved for. [TOP TW GEO ST CI PX 2S]
- **P7** ★ **The passage through the pin (the one shot to remember).** Fills: camera dives till
  one strand fills the frame like a filament, the pin a bead; beside it the z-plane zoom; knob
  frozen at R = 0.5751 / moves: slow motion; near a simple zero the strand is straight (p ≈
  p'(z_0)(z − z_0)) and wipes across the bead always the same way (windscreen wiper); the bead
  flares; nudge R and the two touches (above and below the axis) become two loops / proves: a jump
  = a point on the circle where p = 0; each simple zero adds exactly +1, never −1. [TW TOP CI ST]
- **P8** **Near-miss meter.** Fills: main stage, a strip below of m(R) = min over the lap of
  |pen − pin| / moves: written as the knob turns; starts at |a_0| = 1, kisses zero at each root
  radius (for z^3 + 2iz + 1 minima 9e−4, 8e−5, 2e−3; A's closest approach 0.97, 0.73, 0.25, 0.09
  as R rises toward 0.575) / proves: a tick iff the pen hits the pin; each tick at a readable
  radius. [DY PR GEO]
- **P9** **Unrolled phase / odometer.** Fills: drawing on top, a strip below of the pen's unwrapped
  angle vs t (or a needle odometer reading 0.00, 0.37, 1.00, ...) / moves: angle drawn live; the
  lap ends 2π × count higher; R sweeps, end height snaps 0 → 2 → 4 → 5; `become` the curve into
  its angle graph and back / proves: winding = net angle ÷ 2π, an integer; a jump needs the angle
  undefined (the graph tears). EE callback: the bottom of a Bode plot. [DH PX TOP CA TW]
- **P10** **Spiral ramp / Shepard helix.** Fills: the needle angle lifted to a helix, one floor
  per turn, pin on its axis; spirograph on the floor / moves: a car (bead) rides the pen's
  direction; ends a whole number of floors up (5 at R = 3, 0 at 0.3); near a crossing the ramp
  goes vertical; [MU] a Shepard tone plays the height and sounds back where it began / proves:
  closed loop → whole floors; can't slide between floors except at the pin. [TOP CA TW MU]
- **P11** **Polar root-finder / Isograph bench (turn until it kisses).** Fills: machine with two
  big dials (R on the knob, θ on the crank), contact buzzer on the pin, an engineer's hand on
  length screws / moves: knob creeps, crank spins; buzzer at 0.575 (91.8°, 268.2°), 1.415 (56.9°,
  303.1°), 1.509 (180°); five pins drop on the plane / proves: a root is literally pen on pin;
  its polar coordinates are dial readings; "turn until it passes the pin" is an algorithm.
  (Historical Isograph unverified.) [PH DH ARC]
- **P12** ★ **The tower / sleeve / horn / loom (every radius at once; showcase).** Fills: 3D, each
  R's drawing stacked at height R (scaled by 1/(1 + R^5), which keeps every loop), the pin a
  vertical pole of light / moves: grows upward as the knob turns; slow orbit; a slicing plane
  slides up; bright beads where the sheet meets the pole at 0.575, 1.415, 1.509 (two at once for
  pairs); 0 twists at the bottom, 5 at the top (a candy cane) / proves: the knob is a homotopy;
  starts off the pole, ends wrapped n times, so it must be pierced n times with multiplicity.
  Buildable today (`geo.ParametricSurface`). [TOP DY CI PX 2S]
- **P13** **Constant-Q harmonograph: the knob becomes time.** Fills: one continuous spiral across
  the frame / moves: z = 3e^{(−γ+i)t}, R shrinks 3 → 0.3 over 60 turns; arm k spins and decays at
  k times the rate; per-turn loop counts 5, ..., 4, 2, ..., 0 / proves: the whole sweep in one
  stroke; the ODE spiral e^{rt} the viewer knows. FLAG: per-turn thresholds (1.66, 1.47, 1.32-0.59,
  0.52) are not root radii (each lap is a spiral). [PH]

**Defining the count (winding before its name)**
- **P14** **Needle / thread / shadow at the pin.** Fills: a needle pivoting at the pin pointing
  at the pen; or an elastic thread pin → pen; or a lamp at the pin throwing the pen-bead's shadow
  on a far round wall / moves: whips fast near the pin, drifts when far (needle speed 6.2, 112,
  7577, 118, 9.3 rad/unit t at R = 0.5, 0.57, 0.575, 0.58, 0.65); a tally clicks each full turn /
  proves: winding = full turns of direction only; shape irrelevant; undefined only with the pen on
  the pin. [TOP TW PX CI]
- **P15** **Pin's-eye view (the pilot).** Fills: split screen, a first-person cone from the pin
  (a tethered toy plane as the pen), horizon marked with the colour wheel / moves: the observer
  turns to keep facing the pen; counter per full turn / proves: winding as "how many times you
  turn to keep watching". [PH CI 2S]
- **P16** **Tetherball rope on the pin.** Fills: close-up, pin as a short pole, rope to pen,
  drawing faint behind / moves: each crank turn wraps the rope; wraps build 0 → 5 as the knob
  rises; at a root the rope flips over the top / proves: winding as wraps; changes only over the
  pole. [PH]
- **P17** ★ **Tripwire ray / tick and tock / lighthouse beam.** Fills: one ray from the pin to the
  edge; under it a one-bar drum grid looping each lap / moves: each crossing flashes, high tick
  anticlockwise (+1), low tock clockwise (−1); rotate the ray: pattern changes, net doesn't (A at
  R = 1.2: 4 crossings, net 2 ✓) / proves: a tangle is counted by signed crossings; petals that
  don't enclose cancel; countable by hand on a frozen drawing. The horizontal ray = sign changes
  of Im p = Gauss's curve. [TOP TW GEO MU DH DY PH ST CI 2S]
- **P18** **Ink that knows which way the pin is.** Fills: ink coloured by the direction pin → pen,
  a colour-wheel compass by the pin / moves: a loop round the pin runs the whole rainbow; a
  non-enclosing curve goes red → orange → red / proves: count = full rainbows in the ink; sets up
  domain colouring. FLAG: then arms need muted identity colours (hue means one thing). [CI]
- **P19** ★ **Rubber band and nail.** Fills: one nail, a glowing band wound twice / moves: hands
  wiggle and stretch it into a spirograph curve, it stays 2; every attempt to drag it to 1 or 3
  slaps across the nail, each slap ±1; cross-fade nail → pin, band → pen curve / proves: winding
  survives stretching, changes only by crossing; introduces winding from the picture. [TOP GEO ST
  CI 2S]
- **P20** **Lasso pulled tight.** Fills: A's trail at R = 3 / moves: relaxes without touching the
  pin into a circle traced 5 times; revealed as z^5 alone (other arms shrink); twang / proves: a
  loop's whole story round a pin is one integer. [TOP]
- **P21** **Wild shape, same number.** Fills: A between R = 0.6 and 1.4 / moves: the drawing changes
  beyond recognition, tally frozen at 2 / proves: stretching never changes the count. [TOP]
- **P22** **The pen that stops at 2.5 laps.** Fills: the toy mid-lap / moves: the pen "tries" to
  stop after two and a half turns round the pin and is visibly not home; finishing the lap forces
  a whole number / proves: closed loop ⇒ whole number of turns. [2S]
- **P23** **The pin's ear (the fuzz).** Fills: drawing full frame, a unit arrow pin → pen
  (direction only), tip on the unit circle / moves: its x-coordinate played as sound (a 2D hard
  limiter) / proves: its average turning rate is the count; its power-weighted centroid is
  exactly the count (A: 0, 2, 2, 2, 4, 5, 5 at R = 0.3 ... 3, to three decimals). Caveat: the
  loudest fuzz harmonic is not always the count (A at 1.45: count 4, harmonic 5 loudest). [MU]
- **P24** **The tritone at the pin.** Fills: close-up of the pin, a curve sliding over it /
  moves: just before the crossing the direction swings ~half a turn one way, just after the other
  (z^3 + 2iz + 1 at R = 1.149 vs 1.151: difference 1.99π); at the crossing the direction jumps by π,
  the ambiguous Shepard interval / proves: the count is undefined exactly at the crossing; the ear
  agrees. [MU]
- **P25** **Headphones bee.** Fills: a head from above at the pin, the pen a buzzing bee / moves:
  binaural audio circles the head as often per lap as the curve loops / proves: winding as "times
  round your head". Doubt: plain stereo can't tell front from back; needs HRTF or ticks (the
  failure shows one channel can't count). [MU]
- **P26** **Teacup ride.** Fills: fairground at night from a drone; turntable on turntable on cup;
  a light on a rider's hat; the centre lamp is the pin / moves: small arms: the light wobbles near
  start (0); the operator lengthens the arms (the knob) and the rider ends up circling the lamp 5
  times / proves: arms add tip to tail; only windings round the lamp count, not dizzy spins. [PH
  2S]

**Who wins (both ends of the knob)**
- **P27** ★ **Dog on a leash, big circle (Rouché in costume).** Fills: night park from above;
  walker = tip of a_n z^n alone, dog = pen, leash = all other arms; a translucent disk of radius
  "sum of the smaller arms" riding on the walker; lamppost = pin / moves: five laps; leash
  slackens and stretches, never reaches the post (A at R = 3: leash ≤ 28, walker 243, nearest
  approach 215); knob down: the leash grows until the dog can duck round / proves: big circle → n
  loops. Tight for A: the walker wins exactly for R > 1.5094, the real root, because at z = −1.509
  the arms line up into a closed triangle (−7.835 + 6.835 + 1 = 0): a "not a coincidence" beat.
  [CA TOP TW PH DH DY PR MU ST CI PX 2S]
- **P28** **The tiny circle (the walker stands still; the stake).** Fills: zoom at |z| = 0.3; the
  walker is the constant arm parked at 1; dashed disk of radius |a_1|R + ... + |a_n|R^n = 0.272 /
  moves: the dog scribbles inside, the pin at distance 1 never inside; shrink R, the disk shrinks
  onto a_0 / proves: tiny circle → 0 loops (constant wins for R < 0.561, settled; first zero
  0.575); if a_0 = 0, z = 0 is a root anyway. Same lemma, both ends. [CA TOP TW CI 2S]
- **P29** ★ **Arm race / tug of war (log chart, log-rack, Newton's roof).** Fills: chain left two
  thirds; right log(arm length) vs log R, each arm a straight line of slope k ("its speed is its
  slope"); [PH] racks of slope 0, 2, 5 driven by a pinion on the knob; [DH] points (k, log|a_k|)
  with a ruler of slope −log R resting on the upper hull / moves: a cursor rides the knob; the top
  line glows and its arm thickens; green where one arm beats all others together (count = its
  slope 0, 2, 5), amber between; the ruler rolls onto the next edge at 0.577 and 1.442 / proves:
  who wins where (constant < 0.561; z^2 on 0.599-1.348; z^5 > 1.5094, settled); zeros hide in the
  amber rings (0.561-0.599 holds 2; 1.348-1.509 holds 3); corners guess radii, slope jumps count
  them. Honest: the step to 4 sits where no arm wins. ([MU] slopes 0, 40, 100 dB/decade.) [TW GEO
  DY PH DH MU PR PX]
- **P30** **Spectrum bars / meters with a crown.** Fills: n + 1 bars (bar k = |a_k|R^k, in its
  arm's colour; a synth display or mixing-desk meters) / moves: bars tip over into arms and start
  turning; as R grows fast bars shoot up; on a log axis tops lie on a line tilting like a seesaw
  about harmonic 0; a crown when one bar beats the sum of the rest; the tallest walks right in
  steps 0, 2, 5 (243 | 27 | 1 at R = 3; 0.0024 | 0.27 | 1 at 0.3) / proves: R only tilts the
  spectrum; arm length = harmonic loudness. [DH MU PR TW CI PX 2S]
- **P31** **Bar-chart roots, wild arms.** Fills: half spirograph, half log bars; arm sizes 1, 10,
  0.1, 100, 100, 0.001, 1 / moves: the longest bar hands over 0 → 1 → 3 → 4 → 6, skipping 2 and 5
  / proves: zeros at readable handover radii (0.1, two at 0.32, ≈ 1, two near 10; simulated
  0.09, 0.316, 0.317, 1.09, 9.46, 10.47). [PR]
- **P32** **Two arms beating (overmodulation / beat null).** Fills: one long fixed arm and one
  short arm bR^n e^{int} (p = 1 + Bz^3); beside it the loudness envelope of pen-pin distance /
  moves: distance wobbles (AM under 100%), count 0; at R = (|a|/|b|)^{1/n} the envelope touches
  zero (two tones beat to silence only when equally loud); past it the pen circles n times
  (overmodulation) / proves: the smallest case, z^n − c, all roots at one radius; zeros sit near
  "equally loud". [DH MU]
- **P33** **The clock spirograph.** Fills: an analogue clock, minute hand bolted to the hour
  hand's tip, pen at the end / moves: 12 hours in 20 s; swap hand lengths; a hand-length knob: at
  the crossover the trail snags the centre at 11 places at once (az + bz^12 = z(a + bz^11); with
  (1, 0.5) the 11 nonzero zeros sit on |z| = 2^{1/11} ≈ 1.065 ✓) / proves: R is the ratio of arm
  lengths; equal moduli give simultaneous snags. [2S]

**Symmetry, pairs, multiplicity**
- **P34** ★ **Mirror / fold / double snag.** Fills: drawing with a faint horizontal mirror line;
  side by side the z-plane with a dashed real axis / moves: bottom half folds onto top and matches
  (p(z̄) = conj p(z), machine precision); the ring meets a mirrored pair at once, the curve snags
  top and bottom together, +2; switch to complex coefficients (q, or the steps cubic): single
  flashes / proves: the double jump is a theorem (conjugate pairs), seen as symmetry. [CA TW GEO PH
  PR MU DY ST 2S]
- **P35** **The pin is just a_0.** Fills: z^5 + 3z^2 (3-fold symmetric round the origin, mirrored)
  / moves: add the constant arm: the drawing slides by 1 (or slide the pin to −1) / proves: the
  constant places the pin; 3-fold symmetry from exponents (5 ≡ 2 mod 3); mirror from real
  coefficients. [GEO]
- **P36** **Cardioid with its cusp on the pin.** Fills: (z − 1)^2 on |z| = 1 / moves: R a little
  less, a little more: the cusp lifts into a curl that misses or holds the pin; 0 → 2; (z − 1)^3 a
  slower touch with a three-half-turn swing / proves: a double zero is a cusp through the pin, a
  jump of two (multiplicity). Coffee-cup cardioid gag. [GEO ARC PH DY CI PX MU]
- **P37** **All at once: z^n − 1 (the starburst).** Fills: two arms (−1 and z^n), roots of unity
  faint on a dashed circle / moves: R creeps through 1; at R = 1 the pen draws the unit circle
  round −1 n times, through the pin n times; the count snaps 0 → n (✓ 0, 0, 5, 5 at 0.9, 0.99,
  1.01, 1.1); Leibniz's x^4 + 1 as a quadruple version whose roots pair into z^2 ± √2z + 1 /
  proves: a jump of k = k roots on that circle; why we count with multiplicity. [TW ARC GEO DH DY PH
  MU PR ST CI PX]
- **P38** **Mirror tally across random machines.** Fills: centre, mirror line through the pin /
  moves: random real degree-10 machines run; a pair crossed = two mirror pinches (+2), a real
  zero = one pinch on the line (+1); tally ≈ 2.1 singles, 3.9 doubles (mean real roots ≈ (2/π) ln
  n + 0.63) / proves: why double jumps are the rule for real polynomials. [PR]

**Curls are not loops**
- **P39** ★ **Two counters on one pen (cusp to curl).** Fills: one drawing, a heading arrow on the
  pen, a speedometer (pen speed R|p'|), string pen → pin, two counters / moves: z^5 + 5z: R = 0.9 a
  smooth 4-lobed loop (heading 1, pin 1); R = 1 four cusps at once (the pen stops dead), curls
  bloom (heading 5, pin 1); R = 1.495 all four curls swallow the pin (pin 5). For z^3 + 2iz + 1 pen
  speed minima 0.371, 0.064, 0.00001, 0.055, 0.387 at R = 0.7 ... 0.9 / proves: curls are born where
  the pen stops (critical points), loops where it hits the pin; different counts (heading = 1 +
  critical points inside; A: 2 below R = 1.063, 5 above). [GEO DY]
- **P40** **The petal trap.** Fills: 3 + z + 0.5z^6 on |z| = 1 (5 curls); also 1 + 0.5z^5 (five
  loops round 1, winds 0) and z + 0.3z^6 (five curls, winds 1) / moves: viewer counts petals; the
  ray counter says 0 / proves: "loops" means round the pin, not curls (✓ re-checked: winds 0).
  [ST TOP]
- **P41** **Ptolemy's sky / Venus's rose.** Fills: Earth at the pin, Sun and planet on arms,
  starfield / moves: switch heliocentric ↔ geocentric; 8 years of Venus = a five-petalled rose; 79
  years of Mars = a dense wreath / proves: winding vs curls: Venus (0.723 < 1) winds round Earth 8
  times in 8 years, never > 46° from the Sun, 5 curls; Mars winds 42 in 79 years, 37 curls;
  retrograde ≈ 9.7% ✓. Caveat: speeds are not whole multiples, a cousin, not a polynomial. [ARC TOP
  PH DH ST CI 2S]

**Why each zero is worth one loop (after the theorem)**
- **P42** **Factor ropes / watchers at the roots / five tetherball poles.** Fills: z-plane with
  the n zeros as poles (beads), a rope or arrow from each to the moving point / moves: ropes from
  inside poles turn a full turn per lap, outside ones swing back; their angles add into the one pen
  arrow (multiplying adds angles) / proves: loop count = zeros inside (argument principle, no
  integral); the clean multiplicity picture (two beads at one spot). FLAG: assumes the zeros exist;
  after the proof only. [CA TW PH CI]
- **P43** **Spokes from the zeros.** Fills: z-plane; curves arg p = 0 (pen due east of the pin),
  five, each from a zero out to infinity, 72° apart far out / moves: rotate θ: spokes sweep like a
  pinwheel anchored at the zeros; the circle crosses one spoke per zero inside / proves: 5 spokes
  come in from infinity, each must end at a zero. [GEO]
- **P44** **Two planes, one ink (domain colouring + circle).** Fills: left the z-plane
  domain-coloured in the prism look (same wheel as the ink), white ring |z| = R, a strip of hues
  passed; right the spirograph / moves: probe walks the ring; turn the knob; each swallowed
  colour-meeting point adds a cycle; variant: the circle `become`s its image and back / proves:
  zeros are pinwheels; rainbows round the ring = loops = zeros inside. [CA TOP CI PX]
- **P45** **Domain colouring in log-polar.** Fills: horizontal log R, vertical t (wrapping), pixels
  by phase of p / moves: a vertical line sweeps (the knob); colours cycle W times up the line;
  meeting points at log 0.575, log 1.415 (twice), log 1.509 / proves: count = colour cycles on the
  line; changes only crossing a meeting point. [DH]
- **P46** **Zoom-out equivalence.** Fills: a fixed unit circle in the input plane; roots as
  particles / moves: turning up R = zooming out; roots of p(Rw) are z_k/R, drifting straight to the
  centre at the same log rate; each crosses at its moment / proves: the knob is a zoom; the count
  is "particles inside the frame". [DY]

**Other planes and objects**
- **P47** **Sphere lasso / rising sea on a globe.** Fills: output (and input) sphere / moves: a
  latitude slides from south pole (R = 0) to north (∞); the image starts as a tiny loop near a_0 =
  1, ends a noose wound 5 times round the north pole; slides over the south pole (0) at latitudes
  59.8°, 109.5°, 112.9°; [PR] the sea rises from the south pole, each dot going under adds a loop /
  proves: the noose can change only by crossing 0 or ∞, and a polynomial can't reach ∞ at finite z.
  [GEO PR]
- **P48** **Region map / winding map / moving pin.** Fills: drawing at fixed R, every region tinted
  by its turn number (0 dark, brighter up) / moves: drag a probe pin anywhere: tally 5 everywhere
  inside at R = 3 (pins 0, 2 + i, −5i, 10); crossing a strand changes the shade by one; turn the
  knob, the "5" region swells over the centre / proves: count is a property of regions; no region
  negative; p(z) = w has n solutions (z^5 + 3z^2 at R = 1.2, w = −1, 0.1, 1, 3, 6 → 2, 2, 2, 3, 1; ✓
  w = 1 + 0.5i: winding 2, two solutions inside). [GEO DH TOP]
- **P49** **Add one backward arm (the Fourier cat's secret).** Fills: as P48 / moves: an arm
  spinning the other way (z^{−1}, length 2) appears; a region turns −1 in another hue (✓ z^2 + 0.5 +
  2/z) / proves: forward-only is why counts are never negative; a backward arm is a pole; why 3b1b's
  cat is not a polynomial. [DH]
- **P50** **Tapestry of all drawings.** Fills: drawings for R = 0.1 ... 2 in a spectrum by R, plus
  images of the input spokes / moves: built one R at a time, then held / proves: the knob moves the
  drawing continuously; image spokes cross drawings at right angles except at cusps; the cloth
  folds over itself n times. [GEO]

**The landscape route (d'Alembert, Argand, Newton)**
- **P51** **|p| landscape built by the knob (lathe) / marble landscape.** Fills: 3D, low camera,
  height |p|, hue arg p; a bowl at the edge, funnels at roots, saddles / moves: each knob value
  lifts the pen's distance as a ring above |z| = R; rings stack into the surface; crossing flashes
  become pits; dozens of marbles roll and pool at height 0; a graph of each ring's lowest point
  dipping to 0 at 0.575, 1.415, 1.509 / proves: the surface rises like R^n far out so a lowest point
  exists; it is at height 0. Saddles at heights 1 (z = 0), 1.760, 1.760, 3.033. [CA GEO DY PX 2S]
- **P52** ★ **Argand's tiny spirograph (local spirograph).** Fills: zoom to any z_0 with p ≠ 0; its
  tiny drawing p(z_0 + εe^{iθ}) ≈ p(z_0) + cε^k e^{ikθ}: one big fixed arm plus one tiny arm
  spinning k times / moves: the tiny arm must at some angle point straight back at the pin; mark
  it, step, |p| drops; repeat; the walker slides into a zero / proves: no point with p ≠ 0 is a
  bottom, because the tiny arm spins. A: |p(0.3)| = 1.272; step −0.05 → 1.188, +0.05 → 1.373,
  +0.05i → 1.268. At z_0 = 0 (saddle, p ≈ 1 + 3h^2) the arm spins twice: two downhill directions ±i,
  pointing at the zeros ±0.575i; |p(0.1i)| = 0.97. The spirograph again, at a tiny scale. [CA TW GEO
  ARC DY]
- **P53** **Flooding / draining the lake.** Fills: top-down phase colour, a glowing shoreline |p| =
  c / moves: water rises: n ovals at the zeros grow and merge at passes (±0.575i at c = 1; next at
  1.760; last at 3.033), then one shore; or water drops: the lake splits at saddles into n puddles,
  each draining to a root / proves: n pits, n − 1 passes, no shoreline born except at a zero; a
  count to n with no winding. [CA DY]
- **P54** **Inverse spirograph (steer for a perfect circle).** Fills: pen plane shows a perfect
  circle radius c round the pin; input plane shows the level curve |p| = c / moves: lower c; one
  fat loop (pen goes round n times) pinches into figure eights at each saddle height and splits
  (A: 3.033, 1.76 twice, 1.0: 1 → 2 → 4 → 5) / proves: the n laps are shared out, one per root. [DY]
- **P55** **Newton slide through the pen.** Fills: input plane and pen plane side by side / moves:
  from any start the pen slides straight along a ray into the pin, shrinking like e^{−t}; the
  matching input path curves onto a root; a spray of starts / proves: "pull the pen straight in"
  always has a move except at a critical point (from 0.3 + 0.4i: p/p_0 = 0.04978 ≈ e^{−3} at t =
  3). [CA DY]
- **P56** **Newton fractal z^3 − 1.** Fills: every pixel coloured by which cube root its hops reach /
  moves: a few dots hop, then thousands, then every pixel; zoom into a boundary / proves: discrete
  Newton nearly always finds a root, but which one is wild; the continuous flow is tame. Beauty-later
  candidate. [DY CA]
- **P57** ★ **Root hunter / mine field / metal detector (circles → any loop).** Fills: fogged plane,
  five hidden zeros, a lasso (circle, then any loop) / moves: lasso a region, the spirograph on that
  loop runs and its count reveals mines inside; split in four, recount, nonzero ones split, zero ones
  go dark; five tiny lit circles remain; variant: a fixed circle slid over the plane colours each
  centre by its count (Battleship) / proves: the counter is a root-finding machine needing no
  formula; generalises circles → any loop as 2swap went rectangles → polygons ("the dumbest machine
  finds the roots"). [TW ST PX 2S]

**Roots as particles** [DY]
- **P58** **Coefficient slider.** Fills: input plane, roots as glowing particles with comet tails /
  moves: x^2 + c, c −1 → +1: two particles collide at 0 and scatter to ±i; then a cubic, force a
  collision, they bounce at right angles / proves: roots move continuously, collide in pairs, never
  vanish.
- **P59** **The swap.** Fills: split: the constant arm c going round the pin; the roots of z^2 − c /
  moves: c = e^{iφ}, φ 0 → 2π: roots ±e^{iφ/2} swap; a second turn brings them home / proves:
  coefficients braid roots (playful aside, not load-bearing).
- **P60** **Roots born from the origin.** Fills: prism plane of z^5, one five-fold zero / moves:
  `blend` z^5 → p: the zero splits into five lights drifting to place; reverse: blend 1 → p and
  roots fly in from infinity / proves: roots move continuously, none vanishes. [PX DY]

**Gauss's picture** [GEO ARC]
- **P61** **Gauss's two curves.** Fills: z-plane, Re p = 0 blue, Im p = 0 orange (z^2 + 1: hyperbola
  y^2 − x^2 = 1 and the axes, crossing at ±i) / moves: far out 2n straight rays alternate (20 for A,
  every 18°, a sun); zoom in, rays bend and meet at five points; the spirograph circle drawn on top /
  proves: alternating doors force n crossings; the 2n doors are the pen's crossings of the axes
  through the pin: the two pictures are one.
- **P62** **Gauss's necklace.** Fills: big circle with 2n alternating blue/orange beads / moves:
  shrink; beads meet and pass where the circle passes a root / proves: the pattern changes only at
  roots. Exploratory; small-R behaviour unchecked. [ARC]

**Families and quests** [2S]
- **P63** **A family whose border is a spirograph.** Fills: c-plane for z^3 + cz + 1, each c
  coloured by zeros inside the unit circle / moves: colouring sweeps in; a two-arm pen (frequencies 2
  and −1, equal lengths) traces the border c = −e^{2it} − e^{−it} / proves: borders are where a zero
  sits on the circle, and the border is itself a spirograph; inside petals 2, outside 1 (0 and 3 never
  happen: product of zeros has modulus 1).
- **P64** **Quest board: build a rootless polynomial.** Fills: a workbench of arms as parts / moves:
  candidates ("arms all cancel?", "a_0 huge?", "top arm tiny?") each run the knob and snag
  somewhere: red flash, "caught" / proves: the argument doesn't care about coefficients. [2S CI]

**Failure gallery and the real toy**
- **P65** ★ **e^z, the infinite chain.** Fills: arms 1, R, R^2/2, R^3/6, ... fading right; drawing
  e^{R cos t}e^{iR sin t}, a teardrop / moves: the longest arm runs down the chain (ties at k = R − 1
  and R for whole R); never wraps (pen angle R sin t; 0 loops at every R); truncate at N: N zeros
  appear in a ring running off screen (N = 10: 3.6-6.6; 20: 6.5-14.2; 40: 12.1-30.8) / proves: the
  proof needs a last, fastest arm. [CA TW GEO ARC PH ST CI]
- **P66** **d'Alembert's gap: the valley that runs away.** Fills: |e^z| (a ramp falling forever left)
  beside |z^2 + 1| (a bowl with two pits) / moves: a walker on the ramp always finds a lower step,
  never arrives / proves: "always lower" isn't enough; polynomials have a lowest point because the
  top arm wins far out. [ARC]
- **P67** **Backwards-arm machine.** Fills: one arm glows a warning colour and spins clockwise (z̄) /
  moves: z^3 − 3z̄: −1 small, +3 large, one jump at R = √3 where four zeros cross, plus the zero at
  0: five zeros from "degree 3"; z^2 + 2z̄^3: 2 for small R, passes through the pin at R = 0.5, −3 from
  R = 0.7 (settled); z̄ alone winds −1 / proves: existence needs the count to change, counting needs
  every arm forward. [TOP CA PH]
- **P68** **Other breakers.** |z|^2 + 1 (an arm of length R^2 that never turns: pen still, never zero);
  sin z (1, 3, 5, 7 at R = 1, 4, 7, 10: jumps forever, no final count). [CA CI ST]
- **P69** ★ **The toy in the shop (the beautiful breakdown).** Fills: a dark glowing real Spirograph
  (ring, wheel, pen hole, rosette) beside the idealised linkage / moves: the wheel rolls and its two
  arms appear inside: the centre going round (R_ring − r)e^{it}, the pen arm d·e^{−i(R_ring−r)t/r}
  turning *backwards*; with d < R_ring − r the rosette loops the centre once per lap (+1); pick the
  big wheel and far hole (possible only when r > R_ring/2) and the backward arm wins: negative count
  (96-tooth ring, 84-tooth wheel: closes after 7 laps; ✓ +7 for d < 12, −1 for d > 12); rolled outside
  the ring (24 on 144) the arms do turn forwards, 168z − d·z^7, a genuine polynomial, but d ≤ 24 ≪ 168,
  so it is stuck at 1; then ask the toy to follow our knob: its wheel stretches like rubber and gives
  up with a comic wobble / proves: the shop toy is a two-arm machine at one frozen setting; it can
  never give 5; the video's machine is an idealised chain of forward arms (settled). [GEO TW ARC PH ST
  CI PX 2S TOP]
- **P70** **Building it for real: the size problem.** Fills: a blueprint on black, arm lengths to
  scale at R = 0.3 and R = 3 / moves: the z^5 arm 0.0024 of the offset at 0.3 (a hair), 243× at 3; it
  must grow 100,000-fold; the fix: rescale each frame by the longest arm, since shrinking never changes
  the count / proves: scale invariance of winding; "a microscope at one end of the knob, a stadium at
  the other". [PH]

**Costumes: Fourier, sound, EE, ODE**
- **P71** **Oscilloscope spirograph / synth stunt.** Fills: a round green XY scope face, pin a small
  cross, the two channel waveforms (Re p, Im p) scrolling below; [2S] n + 1 oscillators at 0, f, ...,
  nf with gains |a_k|R^k on a ganged knob / moves: the beam draws at audio rate while the sound plays;
  slow the lap and the beam becomes the crawling pen / proves: curve and chord are one object
  ("I built a root counter out of a synthesiser"; oscilloscope music is real, Jerobeam Fenderson).
  With real coefficients the right channel is the Hilbert transform of the left ✓. [MU 2S]
- **P72** **Polyrhythm that becomes a chord.** Fills: three drummers (harmonic 0 a drone, 2 and 5
  hitting 2 and 5 per bar) round a dancer at the pin / moves: one lap per 2 s, 2 against 5; speed up;
  past ≈ 20 laps/s the hits fuse into a chord / proves: the same arms are rhythm and harmony; the count
  is "which drummer the dancer follows". [MU]
- **P73** ★ **The bugle.** Fills: spirograph left two-thirds, a tall harmonic-series staff right (A2,
  A3, E4, A4, C♯5 for a 110 Hz lap) / moves: on the "bugle" quintic (zeros at radii 0.5, 0.8, 1.15,
  1.6, 2.2) the knob rises and the pin's note (the fuzz, P23) climbs 0 → 1 → ... → 5, each step
  announced by a click; then A: a bugle with missing notes (0 → 2 → 4 → 5) / proves: n steps, one per
  zero; the last note is always harmonic n. [MU]
- **P74** **Jensen's Bode plot.** Fills: the log race, plus the lap-average of 20·log10|pen − pin| /
  moves: it hugs the loudest-line envelope (within 0.38 dB for A); slope always a multiple of 20
  dB/decade, kinks at every zero radius / proves: slope counts zeros inside (exact; for the person, a
  coda). [MU]
- **P75** **Nyquist twin (gain knob, fixed curve, pin at −1).** Fills: split: toy with pin at 0 /
  Nyquist plot of K/(iω + 1)^3 with a red pin at −1 / moves: K turns; at K = 8 the curve passes
  through −1 ✓; past 8 it loops −1 twice and two closed-loop poles walk into the right half-plane ✓ /
  proves: the same rule with roles swapped (roots move, curve stays). [DH]
- **P76** **Mikhailov walk.** Fills: the characteristic polynomial of y''' + 3y'' + 3y' + (1 + K)y = 0
  walked up s = iω / moves: K = 4: anticlockwise through 3 quadrants (stable) ✓; past K = 8 it swings
  back, net −1 quadrant (two growing solutions) ✓ / proves: the count says whether their ODE blows up,
  without solving it. [DH 2S]
- **P77** **Circles in z, lines in s.** Fills: left circles |z| = R, right vertical lines Re s = σ,
  joined by z = e^s / moves: the knob's circle and a vertical line move together / proves: a_k R^k
  e^{ikt} = a_k e^{k(σ + it)}: each arm is an e^{rt} from the ODE course; the knob is a growth rate.
  [DH]
- **P78** **Notch filter.** Fills: spirograph at R = 1 of 1 + z + z^2 + z^3 (4-tap moving average), an
  audio spectrum beside / moves: the pen passes the pin at t = π/2, π, 3π/2 (zeros i, −1, −i ✓); a
  swept tone falls silent at those instants / proves: a root on the unit circle is an erased
  frequency; you can hear the pen touch the pin. [DH]

**Random machines** [PR]
- **P79** **Box of spirographs.** Fills: 8 × 6 grid of small random 20-arm spirographs, one shared
  knob / moves: knob 0 → 2; each cell ticks its counter, flashes on a tick; R ≈ 0.9-1.1 lights up like
  popcorn / proves: births cluster at R = 1 for random arms; every cell ends at 20.
- **P80** **Birth-ring.** Fills: the plane, a thin circle |z| = R, dots accumulating / moves: one
  machine, then 10/s, then 1000/s; arm count 10 → 100 tightens the ring (within 0.1 of |z| = 1: 37%,
  58%, 82%, 91%) / proves: the zero cloud is where counts jump.
- **P81** **Leash ring (±1 arms).** Fills: spirograph, inset with dashed circles at 1/2 and 2 / moves:
  R < 1/2 the constant beats the rest (1 > 1/2 + 1/4 + ...), count 0; R > 2 the top arm wins / proves:
  every ±1 zero lies in 1/2 < |z| < 2 (✓ all 229,376 zeros of degree 14).
- **P82** **Littlewood lace / the sky of every ±1 polynomial (showcase candidate).** Fills: all zeros
  of all degree-14 (or 18) ±1 polynomials, the ring filling the frame; holes near ±1 and i, spikes at
  roots of unity / moves: slow zoom into |z| = 1; `twist` makes them glide / proves: each machine
  contributes exactly its degree of points; the walls are the leash argument; the inside is open.
  [PR PX] (attributions to check)
- **P83** **Random walk of arrows.** Fills: R = 1, time frozen, n + 1 unit arrows at random angles tip
  to tail, a faint circle radius √(n+1) / moves: unfreeze; the tip traces the curve / proves: typical
  distance √(n+1) (4.6 for 20 arms); near-misses, hence crossings, crowd at R = 1.
- **P84** **Three recipes, three count curves.** Fills: a plot across the width, three curves each
  with a tiny riding spirograph / moves: n slides 5 → 100; the equal-arms step steepens (slope n(n+2)/6
  at R = 1); binomial and 1/√k! widen / proves: all start at 0 and end at n.
- **P85** **Phase-transition barcode.** Fills: 200 rows, one random 50-arm machine per row, x = R, each
  crossing a dot / moves: rows stack in; a sharp band at R = 1 / proves: concentration.
- **P86** **The 100-arm monster.** Fills: dense spirograph, 101 random complex arms, R ruler / moves:
  nothing, nothing, then near R = 1 a storm of crossings racing to 100 / proves: n jumps even for a
  monster (seed 1: 93% of zeros in 0.9-1.1, median 1.003). [CA GEO DH DY]

**History pictures** [ARC]
- **P87** **Bombelli's pen.** z^3 − 15z − 4 with its three real roots in an inset / knob: 0 → 1 at
  0.268, → 2 at 3.732, → 3 at 4 / the cubic that forced complex numbers, counted cleanly; single jumps
  with real coefficients because the roots are real.
- **P88** **Cardano's rectangle becomes two arrows.** A rectangle with sides adding to 10 stalls at
  area 25, target 40 dashed / the number line sprouts a vertical axis; 5 ± √15 i add to 10 and multiply
  to 40 / the impossible answers work as arrows.
- **P89** **Guilloché watch face.** Engraved interlaced loops (rose engine; details unverified) /
  camera pulls back, a chain of arms grows out of one line, relabelled a_0, a_1z, ... / old craftsmen
  drew polynomials.
- **P90** **Tusi couple.** A circle rolling inside one twice its size, a rim point on a straight line /
  redrawn as e^{it} + e^{−it} = 2 cos t / a gear inside a ring is a backward arm.
- **P91** **Harmonograph / Lissajous.** Two pendulums steer a pen (2:1 figure eight) / swap for
  spinning arms / a finite Fourier series. [ARC PH]
- **P92** **Plane rising out of the line.** Multiply by −1 = half turn, by i = stop halfway; Gauss's
  "lateral" unit (unverified) / i is a quarter turn. [ARC ST]
- **P93** **Kempe's linkage.** Rods trace a word (Kempe 1876; "sign your name" gloss unverified) /
  rods simplify to our chain, then stretch as |a_k|R^k / exactly what is idealised.
- **P94** **No formula, still 5.** Cardano's radical tree grows for 3, sprawls for 4, crumbles for 5;
  beside it x^5 − x − 1 loops 0 at R = 0.5, 5 at 1.5 / existence ≠ formula. [ARC ST]
- **P95** **Girard's hidden roots.** The real graph of A crosses once (−1.509), tilts back into the
  |p| landscape; pits open off the axis at 0.575 and 1.415 / the "impossible" roots were off the line.
  [ARC ST]

**Stunts** [2S]
- **P96** **People in a field.** n + 1 people with poles end to end, "turn k times per lap", a kid
  with chalk at the end; drone shot / somebody trips: a snag / arms are just people turning at whole
  ratios. (Also: the dog and the tree with a GPS trail, drawn rather than filmed.)

## W. Ways of seeing

**The loop count is a whole number (winding number)**
- **W1** Turns of a needle at the pin; wraps of a thread / tetherball rope; laps of a shadow on a
  round wall; head-turns of an observer at the pin. [TOP TW PH CI 2S PX]
- **W2** Signed crossings of a ray (ticks minus tocks), countable by hand. [TOP TW GEO MU DH DY PH ST
  CI 2S]
- **W3** Net angle ÷ 2π: floors climbed on a spiral ramp; an odometer ending on a whole turn; an
  unrolled-phase plot. [TOP CA TW DH PX]
- **W4** Full colour cycles (rainbows) in direction-coloured ink, or round the ring in domain
  colouring; colour cycles on a log-polar line. [CA CI DH]
- **W5** Average angular speed of the pen over a lap (✓ 2.0 at R = 1.2); a pitch: an analytic signal
  with harmonics 0..n has integer mean instantaneous frequency. [CA DH PR MU 2S]
- **W6** Octaves a Shepard tone climbs per lap; brightness of the direction-only fuzz (exact); times a
  bee circles your head. [MU]
- **W7** Region label at the pin; latitude of a noose on a sphere; sheets of the folded tapestry;
  spokes crossed in the input plane; in a winning window, the winning arm's exponent. [GEO DH]
- **W8** Physical: rubber band on a nail; dog's leash on a lamppost; hose round a tree; yo-yo string on
  a finger; phone cord round a post; cable on a reel; hat light circling the fairground lamp. [TOP CA
  PH]
- **W9** Whole because the pen ends where it started: a pen that stops at 2.5 laps is visibly not
  home. [2S]
- **W10** Twists of the horn / candy-cane stripes of the tower. [PX CI]

**It can change only when the curve touches the pin**
- **W11** The band must be lifted over the nail; the dog must walk through the tree; the rope slips
  over the top of the pole; the tube round a skewer must be pierced. [CA TOP TW DY PH ST CI 2S]
- **W12** Odometer: nudge R and the reading moves a little but must stay a multiple of 2π; escape only
  when the angle is undefined (pen on pin); the lamp can't shadow a bead sitting on it. [CA TOP]
- **W13** An integer dial fed by a smooth knob must jump, and the only catastrophe available is the
  pin: "move the knob a hair, the drawing moves a hair, and a whole number can't change by a hair".
  [ST CI PX 2S]
- **W14** Ray crossings come and go in ± pairs except when the curve sweeps the pin itself. [DY DH ST]
- **W15** Heard: a click in the fuzz; true silence in the loudness envelope; a tritone in the Shepard
  tone; a kink in the Bode line. [MU DH DY]
- **W16** Seen as meters: the near-miss meter kisses zero; the unrolled staircase tears; zoom into a
  staircase riser: a true jump. [DY PR PX 2S]
- **W17** 1-D cousin: a continuous function going from negative to positive crosses zero (IVT; odd-degree
  real polynomials have a real root); on a line you must cross, in a plane you can go round, unless you
  change your winding. [CA TW ARC ST]

**Tiny circle → 0; huge circle → n (the biggest arm wins)**
- **W18** Constant arm as a stake; a dashed disk round a_0 that never reaches the pin; from very close
  every polynomial looks like its constant. [CI 2S]
- **W19** Dog on a leash; horse and cart round a tree; Moon round Earth round Sun (the Moon winds round
  the Sun once a year because its leash to Earth is shorter); Venus vs Mars. [CA TOP TW PH DH ST CI PX
  2S]
- **W20** Zoom out: p looks like z^n with fuzz, and z^n winds n times literally; the single arm R^n
  e^{int} beside the real drawing with the difference as a short leash. [CA ST 2S]
- **W21** Bars of arm length; a log race where the slowest arm has a head start and the fastest
  eventually wins; Newton's roof; the sharp threshold at 1.509 where the arms close into a triangle.
  [TW DH PH DY MU PX 2S]
- **W22** Timbre from silence (DC) to the n-th harmonic; a treble tilt; the top drummer wins; AM
  modulation index < 1 vs > 1. [DY MU DH]
- **W23** s-plane: far left all exponentials die and the constant dominates, far right the fastest
  grows. [DH]
- **W24** A tiny circle sees no particles, a huge one sees all (zoom-out equivalence). [DY]

**Arm k turns k times**
- **W25** A tick mark on each pivot passing the top k times per lap; freeze at 1/k lap; arm k = k-th
  harmonic; the row of turning hands; gear ratios 0 : 2 : 5 = exponents. [CI PX PH]

**Zeros are where the pen touches the pin**
- **W26** Two planes flashing on the same frame; domain-colour meeting points; tower beads; Gauss's
  curves crossing (pen on both axes through the pin at once); a buzzer on the pin. [TOP CA GEO PH CI
  PX]

**There are n roots, not just one**
- **W27** Staircase risers total n; replay with another polynomial of the same degree: steps move,
  total doesn't. [CA TW ST 2S DH]
- **W28** Divide out (z − r) and the next chain has one arm fewer (factor theorem, long division). [CA
  TW ST]
- **W29** n pits / n puddles / n colour wheels / n beads on the pole / five lassos, five mines;
  Gauss's 2n alternating points. [CA ARC DY ST 2S]
- **W30** Homotopy continuation: n particles walk from the spokes of z^n − 1 to p's roots, none created
  or lost (how computers find all roots). [DY]
- **W31** Companion-matrix eigenvalues; Nyquist poles crossing the axis. [DH]

**Count = roots inside**
- **W32** Factor ropes: each enclosed pole costs one turn; ring modulators (each factor is constant +
  fundamental; multiplying signals = ring modulation); region number = how many disk points land there.
  [PH CA TW MU DH]

**The count only climbs**
- **W33** Windscreen-wiper zoom (rotate and scale, never flip); the staircase only rising; 600 random
  complex quintics at three radii: 0 negative windings; the backward arm as the exception. [TOP TW DH]

**No false bottoms (d'Alembert)**
- **W34** The tiny spinning arm always points back at the pin at some moment; every lake is born at a
  zero; a marble balances on a pass but a nudge sends it down; contrast |z|^2 + 1 (a false bottom at
  height 1 because the arm there doesn't spin) and e^z (always lower, never arrives); Newton's ray can
  always pull the pen straight in. [CA ARC DY]

**Conjugate pairs**
- **W35** The fold; two touches per lap at mirror times t and −t; x^2 + 1 as a circle of radius R^2
  round 1 touching at t = π/2, 3π/2; staircase +2, +2, +1 (the real zero is its own twin); in ODE
  language a pair is one real ringing tone, cos = (e^{iθ} + e^{−iθ})/2. [TW ARC CA MU PR PH ST 2S]
- **W36** Contrast (z − 1)(z − 2)(z − 3): real coefficients, real roots, single steps at 1, 2, 3. [ST TW]

**Each zero is worth one loop / multiplicity**
- **W37** The five radii multiply to |a_0/a_5| = 1 (0.5751^2 · 1.4154^2 · 1.5094 = 1.000): all five
  found. [TW]
- **W38** (z − 1)^2 passes once with a cusp and jumps by 2; (z − 1)^3 swings three half-turns either
  side (a 1.5-octave Shepard jump); z^2 loops twice on every circle. [MU DY DH PH ST]

**Roots are conserved particles** [DY]
- **W39** Collisions and scatterings; the swap; b^2 − 4ac = 0 as a collision of two root particles.

**Why the plane**
- **W40** On a line odd degrees cross zero and even ones dodge; Euler's and Laplace's algebraic proofs
  lean on that plus the quadratic formula; in the plane the pen has a direction to go round in, which
  can't be undone without a hit. [ARC ST]

**What polynomials have that others don't**
- **W41** A last, fastest arm (vs e^z); all arms forward (vs z̄, z·z̄); top arm eventually longest.
  [CA CI]

**Curls are something else**
- **W42** Curls as heading turns; cusps where the pen stops; Venus 5 curls vs 8 windings. [GEO DY PH]

**Random machines** [PR]
- **W43** Zeros crowd at R = 1: tug of war tied there; the seesaw of log bars about arm 0; weighted
  average speed n/2; reversal sends r to 1/r; the near-miss meter dips hardest there.
- **W44** Expected count = average speed = spectral centroid (a mixing desk whose EQ the knob tilts);
  true count = plain average of angular speed; brightness = |p|^2-weighted. [PR MU]
- **W45** Typical vs extreme: (z − 2)^n all at R = 2; z^n − 1 all at R = 1; 20 random arms at R = 1:
  mean 10, sd 1.8, range 3-16.

**Why complex numbers, heard**
- **W46** One channel can't count: same loudnesses, different phases, different counts; the pin needs
  both coordinates. [MU]

**The plane is wound**
- **W47** Forward-only never winds backwards: winding map with no negative region; add one backward arm
  and one appears. [DH]

## M. The math

### Named results (a few, each earned by a picture)
- **M1** **The blueprint**: p(Re^{it}) = Σ a_k R^k e^{ikt}, term k in arm k's colour; built term by
  term as arms attach; Euler beside it; a finite one-sided Fourier series (at R = 1.2 A's Fourier
  coefficients are 1, 0, 4.32, 0, 0, 2.488 = a_k R^k ✓). [all]
- **M2** **Winding number**: turns of the needle round the pin, anticlockwise; "loops round the pin"
  first, W(R) only after it is the needle. [CA TOP TW DH PH MU ST CI PX 2S]
- **M3** **Loops can't creep**: if the curve never passes through 0 as R goes R_1 → R_2, W(R_1) =
  W(R_2). Said in one sentence; the formal version left out in half a line. [TOP TW ST CI PX 2S]
- **M4** **Dog-on-a-leash lemma (Rouché, named once at most)**: if |dog − walker| < |walker − post|
  always, same winding; with the triangle inequality from tip-to-tail arrows, |a_{n−1}R^{n−1} + ... +
  a_0| ≤ Σ|a_k|R^k < |a_n|R^n for big R. [CA TOP TW GEO DH DY PH PR MU ST CI PX 2S]
- **M5** **Ledger line**: W(small) = 0, W(big) = n ⇒ p(z_0) = 0 somewhere; with multiplicity, n zeros:
  **the fundamental theorem of algebra**, named at the end of the knob sweep. Gauss's 1799 form: real
  factors of degree 1 and 2. [all]
- **M6** **Factor theorem (callback)**: p(r) = 0 ⇒ p = (z − r)q(z), q one degree lower. [TW CA ARC ST]
- **M7** **Conjugate pairs**: real coefficients ⇒ p(z̄) = conj p(z) ⇒ mirror pairs. [TW CA ARC ST CI 2S]
- **M8** **Zero counter (argument principle in winding form)**: W(R) = zeros inside |z| < R; via p = a_n
  Π(z − r_j), turning of p = Σ turning of (z − r_j). Trap: assumes the theorem; use after M5. "What
  engineers call the argument principle" at most. [CA TOP TW GEO DH PH CI PX]
- **M9** **d'Alembert's lemma / minimum modulus**: p(z_0 + h) = p(z_0) + ch^k + ...; choose θ so ch^k
  points back at the pin (Euler: h = re^{iθ} turns ch^k by kθ); exactly k downhill directions. Needs
  "|p| has a lowest point on a big disk" (|p(z)| ≥ |z|^n/2 far out), the step d'Alembert was criticised
  for. [CA TW GEO ARC DY]
- **M10** **Gauss 1799 crossing curves**: Re p = 0 and Im p = 0 leave by 2n alternating doors (A: 0°,
  36°, ... and 18°, 54°, ...) and must cross n times. His gap (a curve entering a disk must leave) said
  to be filled by Ostrowski 1920 (unverified). [GEO ARC]
- **M11** **Heading count / turning number** = 1 + critical points inside (A: 2, then 5 after R =
  1.0627); **Gauss–Lucas**: critical points lie in the convex hull of the zeros. [GEO DY]
- **M12** **Saddle count**: p' has degree n − 1, so n − 1 saddles and n puddles (A: 1 → 2 → 4 → 5).
  [DY]
- **M13** **Symmetry rules**: real coefficients ⇒ mirror; all non-constant exponents ≡ m mod k ⇒ k-fold
  turn about a_0. [GEO]
- **M14** **Newton polygon / tropical prediction** (one line, optional): leader changes where
  |a_j|R^j = |a_k|R^k, R = (|a_j|/|a_k|)^{1/(k−j)}; jump size = change of slope. [DH DY PH MU PR PX]
- **M15** **Continuous Newton**: z' = −p/p' ⇒ p(z(t)) = p(z_0)e^{−t}: y' = −y steering a root finder;
  gradient descent on |p|^2 rides the same ray; discrete Newton on x^2 + 1 = doubling θ on x = cot θ
  ✓. [DY CA]
- **M16** **Monodromy**: roots of z^2 − e^{iφ} are ±e^{iφ/2}; after 2π each becomes the other. [DY]
- **M17** **Cauchy's bound** (optional): zeros in |z| < 1 + max|a_k/a_n| = 4 for A; the leash bound
  1.509 is sharper. [CA TW]
- **M18** **Ink area / Parseval**: area with multiplicity π Σ k|a_k|^2 R^{2k} (23π = 72.26 at R = 1,
  matches shoelace to 9 digits); mean |p|^2 round the lap = Σ|a_k|^2R^{2k} = 11 at R = 1. [GEO]
- **M19** **Stereographic latitude**: R = tan(θ/2) from the south pole; equator R = 1. [GEO]
- **M20** **Tilt**: the knob gives harmonic k 20k·log10 R dB (R = 2: +6.02 dB per harmonic). [MU]
- **M21** **Jensen's formula as a dB plot**: lap-average of log|p| = log|a_n| + Σ_j log max(R, |z_j|);
  slope = zeros inside (coda). [MU]
- **M22** **Fuzz centroid = loop count**: for u = e^{iθ}, Σ k|û_k|^2 = lap average of θ'/(2π)
  (exact; coda gem). [MU]
- **M23** **Random zeros (state, don't prove)**: Edelman–Kostlan/Kac: E[zeros in |z| < R] = Σ k w_k
  R^{2k} / Σ w_k R^{2k}; slope at R = 1 = n(n+2)/6; binomial E = nR^2/(1 + R^2); Kac's real roots ≈
  (2/π) ln n + 0.63; random walk length √(n+1); reversal z^n p(1/z); ±1 at z = 1 is odd, never 0.
  [PR]
- **M24** **Characteristic polynomial**: n roots ⇒ n modes e^{rt} (repeated → te^{rt}); a damped
  oscillator's roots both have modulus ω_0, so the knob passes a mode at the natural, not the ringing,
  frequency. [CA TOP TW MU DH ST CI]
- **M25** **FIR / minimum phase**: net phase lag over the band in turns = zeros outside the unit circle;
  H(z) = Σh_k z^{−k} flips direction (say so). [MU DH PX]
- **M26** **Abel–Ruffini** (1824; existence vs formula) and **IVT** (Bolzano 1817), one line each. [ARC
  ST 2S]
- **M27** For the person only: **Liouville** (no zero ⇒ 1/p bounded entire ⇒ constant) and the **line
  integral** (1/2πi)∮p'/p dz = zeros inside: the integral they did is the loop counter adding up the
  turning of the pin-to-pen arrow. A quiet written callback "if you've met contour integrals". [TW CA]
- **M28** History of the routes: d'Alembert 1746 (gap), Euler/Lagrange/Laplace algebraic (assumed roots
  exist somewhere), Gauss 1799, Argand 1806/1814, Cauchy 1821, Gauss 1849 (all dates to reconcile).
  [ARC CA PX]

### Three-sentence proof (what the ledger reassembles to) [TW ST CI PX 2S]
- **M29** (1) Tiny circle: the fixed arm is longer than all others together → 0 loops. (2) Huge
  circle: the fastest arm is longer than all others together → n loops. (3) Turning R up, the count
  changes only when the curve passes the pin, i.e. p(z) = 0. So a zero exists; divide it out and
  repeat: n zeros.

### Bridges, in order (introduce, then use) [TW]
- **M30** arrows (known) → z = Re^{it} with Euler beside → z^k = R^k e^{ikt} (z, z^2, z^3 side by side
  for one lap) → coefficient sets length and starting angle → chain tip to tail → thread → name
  "winding number" → the two ends → the knob → pairs → theorem → factor ropes.
- **M31** Equations on screen, about one a minute: z = Re^{it}; z^k = R^k e^{ikt}; p(Re^{it}) = Σa_k R^k
  e^{ikt} (each term coloured as its arm); 243 > 27 + 1; R^5 > 3R^2 + 1 ⇔ R > 1.509 and 1 > 3R^2 + R^5
  ⇔ R < 0.561; loops change only where p(z) = 0; p(z̄) = conj p(z); p(z) = (z − r)q(z); loops(R) =
  #{zeros with |z| < R}; optional log(arm k) = log|a_k| + k·log R. Off screen: formal continuity,
  contour integrals, Rouché and the argument principle by name (one line at most). [TW PH 2S]

### Worked numbers (✓ by the lenses unless flagged; settled facts at the end override)
- **M32** **A**: zeros above; radii multiply to 1.000. Loops 0, 2, 4, 5 at R = 0.3, 0.8, 1.45, 3
  (settled); fuller: 0, 0, 2, 2, 2, 2, 4, 5, 5, 5 at 0.3, 0.5, 0.8, 1.0, 1.1, 1.2, 1.45, 1.6, 2, 3;
  nondecreasing over 300 R in 0.05-3. The 4 lives only on 1.415 < R < 1.509 ("did you hear it?").
  Arm lengths (1, 0.27, 0.0024) at 0.3; (1, 3, 1) at 1; (1, 27, 243) at 3; tip speeds 0, 54, 1215 at 3.
- **M33** **A thresholds** (settled): constant wins R < 0.561; z^2 arm 0.599 < R < 1.348; z^5 arm R >
  1.5094. Crossovers 3R^2 = 1 at 0.577, R^5 = 3R^2 at 1.442 (vs zero radii 0.575 and geometric mean
  1.4456 of the outer three). At R = 0.8: 1.92 > 1.33 → 2; at R = 2: 32 > 13 → 5. R = 3 drawing 215 to
  271 from the pin, length ~7,600, total needle angle 1800°.
- **M34** **A local geometry**: critical points 0 and three at (6/5)^{1/3} = 1.0627 (−1.063, 0.531 ±
  0.920i), |p| there 1, 1.760, 1.760, 3.033; cusps at R = 1.063; self-crossings 3 → 6 (after 1.063) →
  12 (self-tangency near 1.413), none changes the count; ray crossings at R = 1.2: 4, net 2; Gauss doors
  10 and 10 sign changes on R = 3; sphere latitudes 59.8°, 109.5°, 112.9°, cusps 93.5°; brightness
  centroid 0.14, 1.65, 2.09, 2.64, 3.48, 4.63, 4.96 vs count 0, 2, 2, 2, 4, 5, 5 at R = 0.3 ... 3; Jensen
  slopes 0, 40, 80, 100 dB/decade. As an ODE, y^(5) + 3y'' + y = 0 is unstable (real part +0.773):
  pick another polynomial for an ODE beat.
- **M35** **Single-jump examples** (settled list first): (z − 1)(z − 2i)(z + 3) steps at R = 1, 2, 3
  (counts 0..3 at 0.5, 1.5, 2.5, 3.5; leash bounds 0.771 and 4.311, loose); z^2 + iz + 1 at 0.618, 1.618;
  z^3 + 2z + i at 1/φ, 1, φ (leash tight). Others: q (above); z^3 + 2iz + 1 at 0.484, 1.302, 1.586;
  z^3 + (1 − i)z + 1 at 0.693, 1.000, 1.443 (✓ re-checked here); z^3 + 3iz + 2 at 0.639, 1.597, 1.959;
  (z − 0.5)(z − 2i); the golden-angle quintic (radii 0.6 ... 1.8); the bugle quintic (0.5, 0.8, 1.15,
  1.6, 2.2); a complex quintic with radii 0.4, 0.9, 1.3, 1.8, 2.4 ("ugly coefficients, clean staircase");
  a complex cubic with zeros 0.6, 1.3, 2.1 whose leash only works above 2.31 (sufficient, not sharp);
  an octic with single jumps at 0.707 ... 1.729. Pick one name per role.
- **M36** **Multiple jumps**: z^n − 1 (z^3 − 1, z^5 − 1, z^6 − 1) and z^4 + 1, z^5 + 1 all leap 0 → n at
  R = 1; z^3 + 100 three snags at 100^{1/3} = 4.64; (z − 1)^2 0 → 2 at R = 1; (z − 1)^2(z + 2) 0, 2, 3 at
  0.5, 1.5, 3; z^5 + 5z: 1 until 1 → 5 at 5^{1/4} = 1.4953; z^3 + z starts at 1 (needs p(0) ≠ 0).
- **M37** **x^2 + 1**: circle of radius R^2 centred at 1, traced twice; 0 for R < 1, 2 for R > 1; hits
  the pin at t = ±90°. **x^5 − x − 1**: radii 0.842 ×2, 1.099 ×2, 1.167; windings 0 (0.5), 2, 2, 4, 5 (0.9,
  1.0, 1.1, 1.2). **Bombelli z^3 − 15z − 4**: radii 0.268, 3.732, 4. **Cardano**: (5 + √15 i)(5 − √15 i)
  = 40.
- **M38** **Breakers**: e^z 0 loops at every R; truncation zeros at ~0.3N-0.8N; sin z 1, 3, 5, 7 at R = 1,
  4, 7, 10; z^3 − 3z̄: −1 at 0.5, 3 at 3, zeros 0 and √3·i^k; z^2 + 2z̄^3: 2 small, through the pin at
  0.5, −3 from 0.7 (settled); z^2 + 0.5 + 2/z has regions of −1; petals: 1 + 0.5z^5 winds 0, z + 0.3z^6
  winds 1, 3 + z + 0.5z^6 winds 0 with 5 curls.
- **M39** **The real toy** (settled): (R_ring − r)e^{it} + d·e^{−i(R_ring−r)t/r}; d < R_ring − r ⇒ +1 per
  lap; d > R_ring − r (only if r > R_ring/2) ⇒ negative; 96/84 closes after 7 laps, −1 for d > 12;
  96/36/24: 3 laps, winding 3; 96/64/50 and 96/72/60: −1; rolled outside, 144 + 24 = 168z − d·z^7,
  winding 1 for any reachable d (7 only for d > 168). Tooth counts are examples; check a physical set.
- **M40** **EE / ODE**: Nyquist K/(s+1)^3 crosses −1 at K = 8, ω = √3; K = 10 → poles −3.154, 0.077 ±
  1.866i, 2 encirclements; Mikhailov (s+1)^3 + 4: +3 quarter turns; + 10: −1; s^2 + s + 1: ≈ 2 quarter
  turns, stable; 1 + z + z^2 + z^3 zeros i, −1, −i; companion eigenvalue moduli 0.575 ×2, 1.415 ×2, 1.509.
- **M41** **Random** [PR]: Kac fraction within 0.1 of |z| = 1, n = 10/20/50/100: 0.366/0.580/0.819/0.910;
  n = 20 at R = 1: mean 9.99, sd 1.80, P(=10) 0.219; Edelman–Kostlan vs sim n = 10 agree to ~0.02; slope
  20, 73.3, 433.3 for n = 10, 20, 50; binomial 2/5/8; real Gaussian degree 10: 2.15 singles, 3.93 doubles;
  ±1 degree 14 moduli in [0.500015, 1.999939]; random walk rms 4.57; random degree 100 seed 1: 93% in
  0.9-1.1. Don't mix the clustering bands (definitions differ).
- **M42** **Sky and sound**: Venus 8 windings / 13 orbits / 5 curls, max elongation 46.3°; Mars 42 / 79
  years / 37 curls, retrograde ≈ 9.7%; bugle notes A2, A3, E4, A4, C♯5 for a 110 Hz lap (harmonic 5 is
  13.7 cents flat of equal temperament); same loudnesses 1, 1.3, 1.0, 0.6 with phases changed: 0, 1 or 2
  loops; z^3 + 2iz + 1 cusp at R = 0.816, saddle heights 1.93, 0.803.

### Results the viewer knows, written beside the new ones
- Euler e^{iθ} = cos θ + i sin θ beside z = Re^{it}; z^k turns k times as fast; multiplying rotates and
  scales (never mirrors) so angles add; tip-to-tail addition and the triangle inequality (the leash);
  quadratic formula beside x^2 + 1 → ±i (and b^2 − 4ac = 0 as a collision); characteristic polynomial
  and e^{rt}, y' = −y; det(A − λI), rotation's ±i, triangularisation; Fourier series Σc_k e^{ikt} with
  c_k = a_k R^k; IVT / odd-degree real roots; long division; geometric series 1/2 + 1/4 + ... < 1;
  variance of a sum; cos = (e^{iθ} + e^{−iθ})/2. [all]

## C. Cases (same stage, a new question each time)

| # | Case | What it adds | Lenses |
|---|---|---|---|
| C1 | constant | no spinning arm; 0 forever; why "non-constant" is in the statement | TOP PH CI |
| C2 | z | one arm; 1 loop every R; root at the pin | PX |
| C3 | a + bz (e.g. z − 2) | a circle round a; loops once when R passes \|b/a\|; proof in miniature | TW DY PH |
| C4 | z^n alone | n loops at every R; all zeros piled at the pin; knob does nothing | CA TOP ARC 2S |
| C5 | z^2 + 1 | poster child; 0 → 2 at R = 1, double snag at ±i; saddle at 0; "missing roots were off the line" | CA TOP TW GEO ARC DY DH PH MU PR ST CI PX 2S |
| C6 | x^2 + c, c from −1 to 1 | root collision and scattering | DY |
| C7 | z^2 + iz + 1 | golden radii 0.618, 1.618; single clicks; cleanest first case | CI |
| C8 | z^3 + 2z + i (golden cubic) | single steps at 1/φ, 1, φ; tight leash; a rotated real cubic | TW |
| C9 | z^3 + 2iz + 1 | single jumps 0.484, 1.302, 1.586; cusp at 0.816 | CA DY |
| C10 | z^3 + (1 − i)z + 1 | three single clicks 0.693, 1.000, 1.443; "predict the next click" | CI |
| C11 | (z − 1)(z − 2i)(z + 3) | clean steps at whole radii 1, 2, 3 | TOP |
| C12 | (z − 1)(z − 2)(z − 3), z^2 − 3z + 2 | real coefficients, real roots: single steps (only off-axis roots pair) | ST TW |
| C13 | A = z^5 + 3z^2 + 1 | house case; pair, pair, single (0, 2, 4, 5); harmonics 0, 2, 5 only | all |
| C14 | q = A + 0.4iz | the house case unpaired: 0..5 one at a time | PX |
| C15 | other complex single-step cubics/quintics/octic | the tidy staircase; "ugly coefficients, clean staircase"; a loose leash (2.31 vs 2.1) | TW GEO ARC DH PH MU PR ST 2S |
| C16 | Bombelli z^3 − 15z − 4 | the cubic that forced complex numbers; single jumps | ARC |
| C17 | z^n − 1, z^4 + 1, z^5 + 1 | all zeros on one circle: the starburst; Leibniz's quadruple | TW ARC GEO CA DH DY PH MU PR ST CI PX |
| C18 | z^3 + 100 | zeros far away; count still reaches 3 (three at once at 4.64) | 2S |
| C19 | (z − 2)^n | all at once at R = 2; the extreme a random machine never does | PR |
| C20 | (z − 1)^2, (z − 1)^3, (z − 1)^2(z + 2), z^2 | multiplicity: a pinch/cusp, jump by 2 or 3 | TW GEO ARC CA DY PH DH MU ST CI PX 2S |
| C21 | z^3 + z | zero at the pin: count starts at 1; needs p(0) ≠ 0 | TW DY ST PX |
| C22 | z^5 + 5z | curls without count change; four zeros cross at once | GEO |
| C23 | 3 + z + 0.5z^6, 1 + 0.5z^5, z + 0.3z^6 | petals are not windings | ST TOP |
| C24 | x^5 − x − 1 | no formula, still 5 | ARC ST |
| C25 | the clock az + bz^12 | 11 simultaneous snags at 2^{1/11} | 2S |
| C26 | moving the pin (w ≠ 0); z^2 with pin at w | every value hit n times; solving z^2 = w is "is w inside?" | TOP GEO DH |
| C27 | moving the circle's centre | where, not just how many | 2S TW |
| C28 | R exactly on a zero radius | count undefined; the knob must not stop there | TOP MU |
| C29 | 1 + z + z^2 + z^3 | zeros on the unit circle: notches | DH |
| C30 | z^2 + 0.5 + 2/z | one backward arm: regions of −1 | DH |
| C31 | z̄, z·z̄ + 1, z + 2z̄^2, z^2 + 2z̄^3, z^3 − 3z̄ | backward / non-spinning arms; negative counts; "degree 3" with 5 zeros | CA TOP TW PH CI ST |
| C32 | e^z and its truncations | no last arm; never winds; zeros flee | CA TW GEO ARC PH ST CI |
| C33 | sin z | infinitely many roots; the staircase never stops | CA ST |
| C34 | the real Spirograph (inside and outside the ring) | backward arm (negative) / forward but stuck at 1 | GEO ARC TW PH ST PX 2S |
| C35 | characteristic polynomial of y''' + 3y'' + 3y' + (1 + K)y, s^2 + s + 1 | stability by winding | DH 2S |
| C36 | damped oscillator s^2 + 2ζω_0 s + ω_0^2 | both roots at radius ω_0 | MU |
| C37 | same loudnesses, different phases (arms 1, 1.3, 1.0, 0.6) | one timbre, 0/1/2 loops; use a 200-400 Hz lap | MU |
| C38 | the AC-coupled sound card | deletes a_0; A's tiny circle shows 2 loops (zeros of z^2(z^3 + 3)) | MU |
| C39 | truncated Fourier cat (positive frequencies only) | what does the cat become, how many loops? | DH |
| C40 | random machines: degree 10, 12, 20, 30, 50, 100; ±1 degree 14/18; binomial n = 10 on a globe | bursts at R = 1, lace, globe | DY DH PH MU PR PX CA GEO |

## X. Connections

- **X1** **Fourier epicycles (3b1b's drawings)**: same machine; forward-only arms = polynomial,
  backward arms = poles; the knob multiplies harmonic k by R^k; the viewer's likely first contact
  with spinning arrows. [CA TOP TW GEO ARC DH PH MU DY ST CI PX 2S] FLAG: phasor's `fourier.Winding`
  uses the word differently.
- **X2** **ODEs**: constant-coefficient linear ODEs solve as sums of e^{rt} because of this; every
  linear instrument has n modes. [CA TOP TW MU DH ST CI]
- **X3** **Linear algebra**: eigenvalues exist over ℂ; rotation's λ^2 + 1; triangularisation;
  companion matrices; circulant eigenvalues = the curve sampled at N roots of unity (DFT);
  eigenvalues move continuously. [CA TOP TW DH ST CI]
- **X4** **Nyquist stability criterion** (the person's EE route; 1932): walk a contour, count loops of
  the image round −1, get unstable poles; an amplifier squeals. [CA TOP TW GEO ARC DH DY PH MU ST CI PX
  2S]
- **X5** **Root locus** (Evans 1948): roots moving as a gain knob turns; here the circle moves and the
  zeros stay. [ARC DH]
- **X6** **Mikhailov criterion (1938) / Routh–Hurwitz**: walk up the imaginary axis; n quarter-turns
  anticlockwise ⇔ stable. [DH MU 2S]
- **X7** **Bode plots and Jensen's formula**: the dB-average line. [MU]
- **X8** **z-transform / FIR filters**: frequency response = spirograph at R = 1 with arms = taps (z ↦
  1/z flips direction); zeros on the circle = notches; minimum phase = a winding number; random FIR
  filters have zeros near the circle. [DH MU PR ST PX 2S]
- **X9** **Antenna arrays / directivity** (the person's other video): a uniform N-element pattern is 1 +
  z + ... + z^{N−1} on the unit circle; nulls are roots of unity; steering rotates the circle; pen on pin
  = a null. FLAG: check the mapping to angle. [PX]
- **X10** **AM radio**: modulation index 1 = a two-arm spirograph through the pin. [DH MU]
- **X11** **Analytic signals**: one-sided spectrum = forward-only arms; mean instantaneous frequency =
  winding number. [DH]
- **X12** **Laplace / e^{rt}**: R = e^σ, the knob slides Re s. [DH]
- **X13** **Newton's method, Newton fractals, Julia sets, root-finding software**. [CA GEO DY PX]
- **X14** **Homotopy continuation**: how software finds all roots (start at z^n − 1 and slide). [DY]
- **X15** **Root finding by lasso / 2D bisection** is a real algorithm. [TW ST PX 2S]
- **X16** **Gauss 1799; d'Alembert 1746; Argand; Cauchy; Ostrowski 1920**: the history of routes. [CA TW
  GEO ARC PX]
- **X17** **Topology**: degree of a map; homotopy; π_1 of the punctured plane is ℤ (the lasso, unnamed);
  covering spaces (the ramp); Brouwer; hairy ball ("can't comb a coconut", an ending tease); first
  invariant. [TOP GEO 2S]
- **X18** **Topological charge / vortices**: conserved integers created and destroyed in pairs; roots
  are vortices of the phase of p. [DY]
- **X19** **Bifurcation theory**: cusp to curl is a fold; loop births are catastrophes. [DY]
- **X20** **Morse theory (unnamed)**: draining the lake, minima and saddles. [DY]
- **X21** **Domain colouring** (spokes = one hue; the colour wheel on the plane is the ink colour). [TOP
  GEO CI PX]
- **X22** **Tropical geometry / Newton polygon**: max_k(log|a_k| + k log R); corners ≈ root radii. [TW
  GEO DH DY PR PH MU PX]
- **X23** **Stereographic projection / Riemann sphere**. [GEO PR]
- **X24** **Ptolemy / Copernicus**: deferent and epicycle; retrograde loops are curls; equal long-run
  windings; not a polynomial (speeds not whole multiples). "A Ptolemaic universe built by dice" for
  random arms. [GEO ARC TOP DH PH DY PR ST CI PX 2S]
- **X25** **The real toy**: Spirograph (Denys Fisher 1965; Kenner ~1966-67, unverified); epitrochoid
  (wheel outside, forward arms) vs hypotrochoid (inside, backward arm); tooth counts close after many
  laps. [GEO ARC TW PH ST PX]
- **X26** **Machines that compute with spinning arms**: guilloché / rose engine; Wondergraph 1908;
  Abdank-Abakanowicz ~1900; Kempe's universality (1876); Peaucellier (1864); Tusi couple; Kelvin's tide
  predictors (1870s); Michelson's harmonic analyser; Torres Quevedo's algebraic machine (c. 1900); Bell
  Labs' Isograph (c. 1937, R. L. Dietzold). All to reconcile. [ARC DH PH 2S]
- **X27** **Harmonographs, Lissajous figures, oscilloscope music (XY mode, Jerobeam Fenderson)**. [ARC
  PH MU]
- **X28** **Hammond organ**: tonewheels at near-harmonic speeds, drawbars as loudnesses; the knob = a
  dB slope across the drawbars (details unchecked). [MU]
- **X29** **Shepard's pitch helix = the covering space** that defines winding number. [MU]
- **X30** **Ring modulators = the factored form**; every FIR filter factors into first-order sections.
  [MU]
- **X31** **Physical**: dog and lamppost; rubber band; tetherball; teacup ride; cable on a reel. [TOP PH]
- **X32** **Coffee-cup cardioid** = (z − 1)^2's drawing (a gag, a different reason). [GEO]
- **X33** **Hamilton's quaternions** (1843): x^2 + 1 has infinitely many quaternion roots; arms rotating
  in one plane keep the count exact (probably left out). [ARC CA]
- **X34** **Abel–Ruffini / Galois; Bolzano's IVT**. [ARC TW ST]
- **X35** **Statistical mechanics**: R^{2k} as Boltzmann weights; E[count] = mean energy; slope = heat
  capacity; the sharpening step = a phase transition. [PR]
- **X36** **Pearson's random walk (1905)**: the frozen pen. [PR]
- **X37** **Ginibre/Weyl zeros**: random zeros repel like a 2D charged gas. [PR]
- **X38** **Littlewood polynomials and flatness**: can a ±1 spirograph at R = 1 keep the pen in a ring
  round the pin? (Proved 2019 per [PR]; check.) The ±1 zero lace. [PR PX]
- **X39** **Kac's (2/π) ln n**: real roots get rarer with degree; x^2 + 1 is the doorway. [PR]
- **X40** **Rudin–Shapiro**: a ±1 chain of 64 arms never leaves radius √128 at R = 1 (side road). [PR]
- **X41** **Card 1 of the play (directivity)**: the bee's front/back confusion is the cone of confusion
  again; arrays as polynomials (X9). [MU PX]

## H. Things to hear

- **H1** **Arms as harmonics (the chord)**: one lap per 1/110 s; arm k at k·110 Hz, loudness
  |a_k|R^k; small R near silence (DC can't be heard), the octave mid, the 5th harmonic (550 Hz) at large
  R; pen x/y as left/right for oscilloscope stereo. [CA TW GEO ARC DY DH PH PR MU ST CI PX 2S]
- **H2** **Knob sweep = tilt EQ**: dark to bright, smooth; it hides the jumps, and that contrast
  (smooth timbre, integer staircase) is the point; brightness never counts by itself (phase-deaf ear).
  [MU DH CI]
- **H3** ★ **Winding as pitch (the pin's own ear)**: an oscillator whose phase follows arg p sounds at
  (loops) × (lap rate): A silence, 2f_0, 4f_0, 5f_0; the steps cubic f_0, 2f_0, 3f_0; each crossing a
  gear shift. Needs a listening test (perceived pitch may not follow the average). [CA TOP TW GEO ARC MU
  DH ST 2S]
- **H4** **The bugle**: fuzz on the bugle quintic at a 110 Hz lap: A2 A3 E4 A4 C♯5 as a melody; A = a
  bugle with missing notes. Likely the strongest single sound. [MU]
- **H5** **The fuzz (Re(p/|p|))**: a click/buzz at each crossing (a π jump); centroid = count exactly;
  harsh, keep short. [MU]
- **H6** **Ticks per lap (signed ratchet)**: high click anticlockwise across a ray, low clockwise; net =
  count; curls give tick-tock pairs that cancel by ear; a root adds a permanent beat (2 clicks per lap
  become 4); works at a slow lap (2-4 s). "Hear the theorem with your eyes closed." [TOP TW GEO DY DH PH
  MU ST CI PX 2S]
- **H7** **Chime / bell / pop at every crossing**: A rings click-click, click-click, click (twins
  audible); a double bell for a pair; staircase as thud-thud ... thud-thud, thud. [CA TW ARC PH ST PX 2S]
- **H8** **Rising arpeggio**: each crossing bell steps up the scale with the new count; a pair is a dyad.
  [CI]
- **H9** **Zip / whoosh / chirp at the pin**: needle speed spikes thousands of times near a crossing.
  [TOP TW]
- **H10** **Silence at the pin / proximity hum**: drone loudness = pen-pin distance, diving to silence
  at each root radius; or volume ∝ 1/closest approach, so you hear the click coming. [CA GEO DY DH MU PR
  CI]
- **H11** **Buzzer at a kiss**: a contact tone when pen meets pin; mirror pairs give two buzzes per lap.
  [PH]
- **H12** **Shepard tone of the direction**: octaves per lap = loops; needs a slow lap and tick markers.
  [MU]
- **H13** **Tritone at the crossing**: Deutsch's tritone paradox (1986; listener-dependent); best as two
  isolated Shepard tones and a "did it go up or down?" poll. [MU]
- **H14** **Beats to overmodulation**: two arms beating deeper; at index 1 the trough hits silence and
  the phase flips. [DH MU]
- **H15** **Notch**: a swept tone through 1 + z + z^2 + z^3 goes silent at quarter, half, three-quarter
  sampling rate; noise through taps 1, 0, 0, 3, 0, 1; z^8 − 1 a comb. [DH PX]
- **H16** **Polyrhythm → chord**: 2 against 5 fusing into a chord past ≈ 20 Hz. [MU]
- **H17** **Binaural bee**: only with HRTF; plain panning fails front/back. [MU]
- **H18** **Newton's digits**: each hop near a root roughly doubles correct digits; a note per digit,
  an accelerating run; real-line Newton for x^2 + 1 a chaotic rhythm that locks onto a steady pitch one
  step into ℂ. [DY]
- **H19** **Newton glissando**: constant pitch (angle fixed), loudness decaying like e^{−t}. [CA]
- **H20** **Collision chirp**: two roots as two tones; the beat slows to zero at the collision, then
  they leave as a stereo pair. [DY]
- **H21** **Geiger counter of births**: random 50-arm: silence, crackle, roar near R = 1, silence;
  binomial: even patter; (z − 2)^n one thunderclap; degree 30 a drum roll; popcorn grid, each cell its
  own pitch. [PR MU]
- **H22** **Cusp ding**: a soft ding when the pen stops dead, distinct from the pin bell. [GEO]
- **H23** **Rubber-band twang** when the lasso snaps into n coils, pitch set by n. [TOP]
- **H24** **Rope ratchet / gear clatter**: a click per completed wrap; a whirr set by the fastest gear;
  a gear-whine 2-and-5 chord under the crank. [PH DH]
- **H25** **Toy ratchet / knob ratchet**: real Spirograph teeth at the cold open, thinning into clean
  synth arms; steady turning while the count changes only at a few clicks. [TW ARC ST]
- **H26** **Music box**: each root a note (pitch from its angle); as the circle passes, the five roots
  are a phrase, twins a chord. [PX 2S]
- **H27** **Breakers sound wrong**: |z|^2 + 1 a held, unchanging note; e^z a smear with no top harmonic.
  [CI]
- **H28** **Guess bell**: a chime when the counter lands on the viewer's guess, a deflating note if not.
  [ST]
- **H29** **Same timbre, different count A/B** (C37): roughly true for steady 200-400 Hz tones. [MU]
- **H30** **The sound-card bug**: AC coupling deletes a_0 and the tiny circle "hears" 2 loops. [MU]
- **H31** **Final chord, zeros as modes**: a stable 4th/6th-order system's modes ring (A is unstable).
  [MU]
- **H32** **Planet chord**: Venus 13 : Earth 8 (≈ 8:5, a minor sixth). [PH]
- **H33** **The clock**: ticking and twelve pen scratches per loop; the twelfth chime on the final snag.
  [2S]
- **H34** **Silence for the showcase**: ambient only, the clicks the only rhythm. [2S]
- **H35** **Lissajous tuning forks**: sound and drawing one instrument. [ARC]
- **H36** **Nyquist's squeal**: a one-line aside. [ARC]
- **H37** **Music bed**: harmonic 5 of 110 Hz is 13.7 cents flat; tune the bed in just intonation on A or
  keep it drone-based (an A drone = harmonic 0's ghost). [MU]
- **H38** **Pitch = angle speed**, averaged over a lap: a whole number of base-pitch units, stepping up
  as R crosses a root. [DH]

## T. Transitions (no hard cuts)

- **T1** **Real toy → linkage**: gear centre and pen hole become joints, teeth fade, two arms remain,
  more arms bolt on; the ring dissolves into |z| = R; the pen hole slides out on a telescoping rod. [ST
  CI PX PH]
- **T2** **Clock → spirograph**: the face fades, two hands stay, more arms bolt on. [2S]
- **T3** **Row of hands → chain** (PhasorField hands slide tip to tail). [PX]
- **T4** **Bars topple into arms** (spectrum display becomes the spirograph); reverse: arms lie down as
  bars, then logs and a ruler (Newton's roof); knob travel unrolls into the log axis. [MU DH PH TW GEO]
- **T5** **Spirograph → needle**: the pin sprouts a needle following the pen. [TOP]
- **T6** **Needle → ramp**: the needle tip's trail lifts into a helix; the unit arrow lifts onto the
  Shepard helix. [TOP MU]
- **T7** **Machine → rope**: dive into the pin, it rises into a pole, the trace becomes a rope. [PH]
- **T8** **Rubber band → pen curve**: the nail morphs into the pin; or the band in the hand becomes the
  glowing trail. [TOP ST CI]
- **T9** **Curve → lasso**: at R = 3 the trail relaxes into five circles, revealed as z^5 alone. [TOP]
- **T10** **Spirograph → dog walk**: the biggest arm (or the longest bar) thickens into the walker, the
  others fold into one stretchy leash. [TOP CA PH 2S]
- **T11** **Dog walk → failure**: keep the leash, swap in e^z: no last walker. [CA]
- **T12** **Arms → ink**: arms dim to ghosts, the drawing stays; the pin anchors the cut. [CI]
- **T13** **Drawing → side by side**: the spirograph slides right; a copy of the plane peels off left
  and becomes the z-plane with the driving dot; the corner disk swells and overlays. [TOP TW GEO ARC 2S]
- **T14** **Circle ↔ its image**: |z| = R `become`s the pen curve and back. [PX]
- **T15** **Whole drawing → passage**: dive into the pin at a click, pull back after. [CI]
- **T16** **Crossing → tiny circle**: freeze at a crossing, zoom into the input point, the circle
  shrinks to Argand's tiny circle; reverse: the tiny circle round z_0 grows into the knob's circle. [CA
  ARC DY]
- **T17** **Breathing camera**: zoom out to keep the drawing framed (`log:` easing; arms seem to
  shrink), or a radial squash r ↦ r/(1 + r) / a 1/(1 + R^n) shrink that keeps every loop; say once why
  ("shrinking never adds or removes a loop" is a teaching beat). [TW CI PX PH]
- **T18** **Knob sweep → staircase**: the counter drops a dot per frame onto a growing graph; the stack
  of drawings slides sideways into it; it shrinks into the ledger. [ST TW]
- **T19** **Main stage → near-miss strip / unrolled angle → Bode phase plot**. [DY DH PX]
- **T20** **Knob → tower**: each lap leaves a ghost at height R; ghosts rise and fuse; the staircase
  tips up as the height axis. [TOP DY CI PX 2S]
- **T21** **Knob → tapestry**: trails left behind become the tapestry. [GEO]
- **T22** **Harmonograph spiral sliced into rings**, one per knob setting. [PH]
- **T23** **Tower → ledger**: look straight down; beads project onto the domain colouring as the n
  zeros, each lighting in turn. [CI]
- **T24** **Tower → landscape**: the tube's skin melts into the height field; the pole becomes the
  pits. [2S]
- **T25** **Spirograph → landscape (lathe)**: lift the pen's distance as height above the input
  circle; rings stack into |p|. [CA GEO]
- **T26** **Ink → domain colouring**: the ink's colours flow back through the chain onto the circle in
  a new left plane, then flood outward; or the colouring fades up under the circle ("the plane was there
  all along"); flat output tints of the winding map grow into the input colour wheel. [CA TOP CI PX DH]
- **T27** **Landscape → flooding**: tilt top-down, turn on water; marbles stop, water fills, lower it.
  [CA DY]
- **T28** **Lake → inverse spirograph**: the shoreline becomes a path; drive the spirograph along it: a
  perfect circle. [DY]
- **T29** **Smooth Newton flow shatters into hops → fractal**. [DY]
- **T30** **Factor ropes → pen**: ropes from the zeros merge by multiplication (angles add, lengths
  multiply) into the one pen arrow; buzzer drops pins, camera swings to the input plane, ropes grow from
  the poles. [CA PH]
- **T31** **Pull back to the input plane**: the circle stays, roots drift in (zoom); freeze moving
  particles, draw a circle round the origin, grow it: back to the knob. [DY]
- **T32** **Plane → sphere**: the plane curls into a ball; the knob becomes a latitude. [GEO]
- **T33** **Gauss zoom**: far out a sun of 20 rays, then back in; Gauss's curves left, spirograph
  right, halves slide into one. [GEO ARC]
- **T34** **Pin dragged off** to become any w; the region map fills in. [GEO]
- **T35** **Fold and unfold** along the axis: introduces pairs. [TW]
- **T36** **Two arms, then three**: x^2 + 1 (or the beat null) grows an arm into A on the same stage.
  [TW MU]
- **T37** **Fourier cat → strip backward arms → the toy** (and reverse at the end: add backward arms,
  negative regions appear). [DH]
- **T38** **Beam becomes pen**: slow the scope's lap until the dot is the pen; rhythm ↔ pitch on one
  speed knob; black stage becomes green phosphor, arms become synth knobs. [MU 2S]
- **T39** **Ticks become a ledger**: each bar's net tick count slides into the column 0, 2, 2, 4, 5. [MU]
- **T40** **Machine → sky**: the pin becomes Earth, arms orbits, paper starfield; returning, the Venus
  rose shrinks onto the paper; Ptolemy's loops shrink into petals. [PH ARC]
- **T41** **z-plane circles → s-plane lines** through z = e^s, then up the imaginary axis → Mikhailov →
  Nyquist; slide the pin to −1 and rename the knob K. [DH]
- **T42** **One designed machine → the box**: "that was one machine I chose; what does one nobody chose
  look like?"; box → birth-ring (cells drop births onto one plane); ring → bars ("why there?"); wild
  sizes shatter the ring into separate rings; the ring lifts onto a globe; ±1 arms → lace. [PR]
- **T43** **One plane's five roots → the sky of a million**. [PX]
- **T44** **Circle → any lasso**: grab the circle, drag it into a blob; the spirograph keeps counting;
  the circle detaches and wanders, leaving a colour map (metal detector). [ST 2S]
- **T45** **Mine field → ledger**: found mines rise and stack into (z − r_1)(z − r_2)... [ST]
- **T46** **Our linkage → real toy**: at a frozen R the arms morph into gears drawing the same curve,
  then try the knob. [CI]
- **T47** **Blueprint zoom**: the stadium-sized z^5 arm rescaled to the sheet as the camera pulls back.
  [PH]
- **T48** **Watch dial → arms**: zoom into guilloché till one line remains; arms grow out of it. [ARC]
- **T49** **Rectangle → plane**: Cardano's stalled rectangle flattens to the number line, which sprouts
  a vertical axis: the stage; real line → plane: y = x^2 + 1 hovers, the axis grows a second dimension.
  [ARC ST]
- **T50** **Real graph tilting into the plane**: y = p(x) becomes the real-axis slice of |p|; pits
  appear beside it. [ARC]
- **T51** **Formula tree crumbling → pen still drawing**. [ARC]
- **T52** **Kempe rods → stretching arms**. [ARC]

## E. Endings

- **E1** **The ledger reassembled**: three sentences, their two numbers and the word "so"; loop count
  = zeros inside; the knob runs once more (full speed with the harmonic bed, or over the rotating
  tower). [CA TW TOP CI PX 2S]
- **E2** **Your courses, re-floored**: theorem beside e^{rt}, det(A − λI), Σc_k e^{ikt}; "this is what
  your e^{rt} was standing on"; each pin touch is one e^{rt} of an equation they solved. [DH TW ST CI]
- **E3** **The staircase complete + tower**: each riser labelled with its root; the tower's beads
  glowing, orbiting, lighting one by one with a chime (two at once for twins). "Every polynomial, n
  roots, and we never solved one." [TOP DY CI PX 2S]
- **E4** **The lasso**: a chaotic trail pulled tight into n coils beside the ledger. [TOP]
- **E5** **The moving pin**: the pin wanders over a big spirograph that always reads n: every number is
  hit n times. [TOP]
- **E6** **The noose on the sphere**, wound five times round the north pole. [GEO]
- **E7** **Gauss's curves crossing at the zeros**, the spirograph circle drawn through them. [GEO]
- **E8** **The tapestry folded five times over the centre.** [GEO]
- **E9** **The arm-race chart** with its two amber rings and the zeros inside. [GEO]
- **E10** **The monster / full climb**: 100 (or 10, 50) arms, a dense rosette, ticks in a burst near R
  = 1, counter landing on n; the Geiger roar dies past 1.2, one last click from an outlier at 1.5. [CA
  GEO DY DH PR]
- **E11** **Back to one machine**: after thousands of random ones, A once more: five loops, no
  randomness needed. [PR]
- **E12** **Run the knob backwards**: from huge to zero; loops untied one by one (five chimes in
  reverse); the drawing shrinks to a point at a_0 = 1, the pin alone: "every loop it untied was a root";
  land on the five pits glowing. [CA DY]
- **E13** **"i finished the job" / no sibling for i**: back to x^2 + 1 = 0; its toy loops 0, jumps 2 at
  R = 1; nothing left outside the plane. [CA ARC ST]
- **E14** **Failure gallery as epilogue**: e^z's zeros fleeing over the horizon; the backward z̄ arm:
  what it takes to be a polynomial; "the theorem needs a last gear"; sin z infinitely many. [CA TW GEO PH
  ST]
- **E15** **Newton basins**: marbles dropped everywhere roll into n pits; colour by pit: the fractal
  boundary, the beauty-later payoff in the prism look. [CA]
- **E16** **The y' = −y callback**: a final Newton stream pulls the pen straight to the pin: the first
  ODE they solved delivers them to a root. [DY]
- **E17** **Four routes, one mountain / the family portrait**: spirograph, d'Alembert's marble,
  Liouville, line integral (last two "if you've seen complex analysis"); or Bombelli, Gauss's curves,
  Argand's tiny circle, the knob. [TW ARC]
- **E18** **Draining the lake**: the last puddles shrink to n lights; they become the roots the knob
  found: two proofs agree. [DY]
- **E19** **Five pins, five ropes**: final drawing at R = 3, five poles, each rope wrapped once. [PH]
- **E20** **The product machine rebuilt**: three arms morph into five factor arms (z − r_k); same pen,
  same drawing: "two machines, one curve". [PH]
- **E21** **The quintic answered / search by circles**: the root hunter corners all five roots of
  z^5 − z − 1 (or A) to many digits; no formula; "knowing they exist is how you know it's worth
  looking". [TW ST PX]
- **E22** **The dare answered / quest closed / draw your own**: a viewer-picked or shuffled polynomial
  runs the sweep; clicks always reach n; every rootless attempt failed. [TW CI 2S]
- **E23** **Guess game one last time**: a new polynomial; the viewer predicts the ends with certainty,
  only the middle surprises; Newton's roof as a party trick (guess root sizes, the knob confirms). [ST DH]
- **E24** **Back to the opening drawings**: the 0-loop and 5-loop drawings with five gems between: "the
  difference between these two pictures is five zeros"; "how many times round the pin?" depends on the
  knob, and where it changes are the roots. [2S TOP]
- **E25** **The sonar ping**: on the domain colouring the ring expands like a ripple; each pinwheel
  flashes and rings; the last is the n-th; the ring keeps going into silent darkness: no more. [CI]
- **E26** **The starburst**: z^n − 1 at R = 1, roots of unity lighting the circle; pays forward to FFT.
  [CI]
- **E27** **The toy handed back (the honest toy)**: a real Spirograph draws; "this one is frozen at a
  single setting and its gear runs backwards; give it a knob and forward arms and it proves the
  theorem"; then the idealised linkage draws five; the big wheel and far hole winds backwards: the longer
  arm wins even on the shelf; the outside-ring toy: "a degree-7 machine that will never find six of its
  roots". [TOP GEO ARC PH ST CI PX]
- **E28** **The backward gear as the closing question**: forward-only never loops backwards; add one
  backward gear and it can; that gear is a pole: "an arm that spins backwards counts something else ...
  another video". [TOP DH 2S]
- **E29** **The engineer's plot**: close on a Nyquist plot looping −1: "the most used piece of complex
  analysis in engineering, and it is a spirograph"; the squeal. [DH ARC PX]
- **E30** **For the person**: Jensen's Bode line over the meter race, integer slopes: "your EE class's
  asymptotes, exact on a circle". [MU]
- **E31** **The bugle call in full** over the final drawing, knob all the way up: one pure harmonic n,
  n marks where each click happened. [MU]
- **E32** **The scope draws the zeros**: the end music is the polynomial; the clicks put five dots on
  the plane. [MU]
- **E33** **Silent start, pure end**: open and close on the same two sounds; ask the viewer to hear the
  n clicks between. [MU]
- **E34** **The Shepard staircase climbed**, seen from the side: "the pin only ever hears direction".
  [MU]
- **E35** **The synth plays the theorem**: knob turn on the scope, eyes closed: 0 clicks, 2, 4, 5; fade
  on the five-click rhythm. [2S]
- **E36** **Every instrument has n voices**: a stable system's modes ring (needs a stable polynomial).
  [MU]
- **E37** **The clock strikes twelve**: minute hand longer, twelve loops, the twelfth chime on the final
  snag. [2S]
- **E38** **Every polynomial at once**: the family map with spirograph borders, slowly morphing, held
  long, no words. [2S]
- **E39** **The lace / the sky of every ±1 polynomial**: slowly zooming, music forward; each machine
  contributes exactly its degree of lights; open question: "nobody can tell you the shape of the whole
  picture exactly". [PR PX]
- **E40** **Ledger of three curves**: all start at 0, end at n. [PR]
- **E41** **Venus showcase**: the eight-year rose held in silence: "the sky has been running a two-arm
  machine all along". [PH]
- **E42** **The Isograph reveal / build sheet**: "people built this", gear train, log-rack and buzzer as a
  blueprint (only if verified). [ARC DH PH]
- **E43** **Gauss's return** (1849, unverified): returning to the opening with new eyes. [ARC]
- **E44** **Where the look breaks as the ending**: the real toy fails to follow, the ideal one goes on.
  [DY]
- **E45** **The e^z cliffhanger**: "polynomials are the ones where a single arm always wins in the end".
  [ST]
- **E46** **Hairy-ball tease**: another whole-number-can't-drift proof. [2S]
- **E47** **The toy draws one slice**: the theorem lives in all slices at once (the tower). [TOP GEO]

## B. Where the spirograph look breaks (say it on purpose)

- **B1** **No radius knob**: a real toy is one frozen R; our arm lengths |a_k|R^k each change by a
  different power (z^5 like R^5, 3z^2 like R^2): an idealised linkage of telescoping arms; the knob is a
  zoom that grows each arm differently. Show it: ask the real toy to follow and its wheel stretches like
  rubber. [all]
- **B2** **The shop toy's pen arm spins backwards** (settled): (R_ring − r)e^{it} +
  d·e^{−i(R_ring−r)t/r}; d < R_ring − r ⇒ +1 per lap; d > R_ring − r (only r > R_ring/2) ⇒ negative (96/84:
  7 laps, −1). It can never give 5. A backward arm is z̄ or a negative power, a pole at the centre. [TW
  GEO ARC TOP PH ST PX 2S]
- **B3** **Outside the ring the arms do turn forwards** (168z − d·z^7 for 144 + 24, a genuine polynomial)
  but d ≤ 24 ≪ 168: a polynomial machine with its knob welded at small R, stuck at winding 1. [PH]
- **B4** **FLAG resolved**: [ST] said a real Spirograph always winds exactly once; settled: once per lap
  only while d < R_ring − r. Check on a physical toy before filming. [ST PX 2S]
- **B5** **Two arms only**: a shop spirograph is a two-arm trochoid; the theorem needs n + 1 arms at
  speeds 0 : 1 : ... : n. [GEO DH PH]
- **B6** **The gear ratios are too honest**: arm k turns exactly k times per lap and the curve closes in
  one lap; the toy's tooth counts close only after many laps. [TW ARC]
- **B7** **Complex coefficients**: arm k starts at angle arg a_k; a toy can't phase-shift its gears
  freely (a linkage can). [CA TOP]
- **B8** **The toy has no pin**; the pin is our addition and is where the whole story happens; a real pen
  can't pass through it (it is a marked point, not an obstacle). [TOP 2S]
- **B9** **Curls and petals mislead**: they change at events that are not zeros (cusps at 1.063,
  self-tangency near 1.413); narrate "loops round the pin", never "loops". [GEO TOP ARC PH DY DH ST]
- **B10** **Real coefficients double the jumps**: conjugate pairs at equal radius; single clicks first
  (q or a complex case), the double as a later surprise; never say "one at a time" over A. [brief CI PX
  DY PH PR MU 2S]
- **B11** **Equal-modulus zeros of any kind jump together** (z^n − 1, the clock): a crash, not a click.
  [DH 2S]
- **B12** **The count is undefined at the crossing** (direction jumps by π); the knob must not stop
  there. [MU TOP]
- **B13** **Scale**: the drawing grows ~300× (|p| 0.73 → 271) and the z^5 arm 100,000×; any zoom or
  squash is a departure, honest because winding depends only on the angle round the pin. [CI PX PH]
- **B14** **The constant arm doesn't spin**: a fixed offset, not a gear; in sound it is DC, which a
  speaker can't play (the AC-coupled card counts 2 at small R). [PH MU]
- **B15** **One channel can't count**: a mono waveform, a stereo pan, ordinary timbre are phase-deaf; the
  look needs both coordinates. [MU]
- **B16** **The machine needs a last gear**: e^z (infinitely many arms) never winds and has no zeros.
  [PH CA]
- **B17** **The landscape / d'Alembert route is not a spirograph** except for the tiny-circle picture:
  "the same toy, on a tiny circle". [CA]
- **B18** **Input and output on one plane is a convention**, said once. [TW]
- **B19** **Kempe's real linkages have fixed rods**; the proof needs arms growing like R^k. [ARC]
- **B20** **The toy draws one slice**; the theorem is all slices at once (the tower). [TOP]
- **B21** **Planets are a cousin, not a polynomial**: speeds aren't whole multiples. [DH PH]
- **B22** **Harmonograph**: a decaying spiral is not a stack of circles; per-turn counts are only
  approximately the knob's. [PH]
- **B23** **Arm order**: a real chain has a fixed order; `fourier.Epicycles` sorts by size, so arms would
  reorder mid-sweep; keep order by power. [PX]
- **B24** **Continuity can't be shown by a toy**: the voice says it once ("move the knob a hair, the
  drawing moves a hair"). [ST]
- **B25** **The failed purchase**: "I bought one to film this. It doesn't have a knob. Also its gear goes
  backwards." The opening of the break. [2S]

## Stunts, quests and games (2swap student, with echoes)

Not a separate branch; listed so the weavers can find them. Stunts: oscilloscope synth (P71), clock
(P33), teacup ride (P26), people in a field (P96), dog and tree (P96), the bought-and-failed real toy
(P69, B25). Quests: build a rootless polynomial (P64); find the zeros without solving (P57); make a
spirograph with a knob (Q60); how many roots inside the unit circle (P63). Games [ST]: guess the loops
before each lap; where's the step (bet from coefficients); minesweeper with fewest lassos; spot the
impostor (Q85). Misconceptions and their killers [ST]: theorem gives a formula (x^5 − x − 1 counted,
never written); it's an algebra fact (needs continuity); real polynomials have real roots (z^2 + 1);
loops = curls (P40); the count could go down (P49, P67); one root is hard and n is extra (P5, M6);
infinitely many arms is a bigger polynomial (P65); a real Spirograph draws this (P69).

Craft notes carried forward [CI PX 2S]: the unforgettable shot is P7 inside P4; P12 is the showcase if
one held segment is wanted; hue means one thing (direction-coloured ink P18 conflicts with hue-per-arm
k/n, FLAG); the pin tagged `exact`; the count as one big integer near the pin, W(R) only after the name;
first-person playful voice, jokes on true statements; the toy is the proof, never cut away to "now the
real math".

---

## Appendix: phasor has / lacks (compressed from [PX])

**Has (exact names):** `cx.DomainColoring` in the prism look (`function`, `radius`, `lines`; zeros
glow with the full wheel; semantics list the zeros; `to` + `blend` is a seamless straight-line homotopy
between two polynomials; one animatable constant `a`); `cx.ComplexMap` (rectangular grid pushed
through f); `filt.PhasorField` (turning hands with exact motion blur: hand k = arm a_k R^k e^{ikt},
semantics `sum` = p(Re^{it}); `layout="line"`); `fourier.Epicycles` (`points`, `terms`; `terms=2` on a
sampled hypotrochoid gives the real toy's two arms); `linalg.Arrow(start=, end=)` with expressions
(arms chained tip to tail today) and a `Value` for R; `sweep(path, value)` with `<id>.readout` (the
knob's dial); `morph(..., until=)`; `log:` easings; `Counter(value=expr(...))`; `Tracer` (preset
`comet`); `Line(points, progress, hue_along)`; `become(a, b)` (circle into its image);
`geo.ParametricSurface` + orbit camera (the tower: fx = (v^5 cos 5u + 3v^2 cos 2u + 1)/(1 + v^5), fy
with sin, fz = v); `cloud.PointCloud(source="roots", degree=, twist=)` (the ±1 sky); `calc.Graph`,
`calc.VectorField`, `geo.FlowParticles`, `dyn.PhasePortrait`, `dyn.FixedPoints` (real formulas only),
`calc.LoopIntegral` (round a circle of a real field); `ac.Directivity(kind="array")`, `filt.PoleZero`,
`filt.FrequencyResponse`; `Equation(parts, colors, keys)` + `transform` (a_k z^k → a_k R^k e^{ikt} in
place); sound `s.cue(marker, "tone"|tick|chime|pop|whoosh|swell)` and `s.bed(file)` for a WAV the
script synthesises; `layer="overlay"` for the ledger; `narrate` markers.

**Lacks (wishes):** (1) a spirograph chain with given coefficients and a radius knob, fixed order by
power, a pin and a long trail (`fourier.Epicycles(coefficients=, radius=, order="frequency")` or
`cx.Spirograph`); today Epicycles sorts by size (arms would reorder mid-sweep) and keeps 160 samples;
closest now: chained Arrows + a scene-local trail type. (2) `calc.TurnCounter(path=, about=)` with
semantics `turns`, `crossings` (on `WISHLIST.md`). (3) movable `zeros=` in DomainColoring (on
`WISHLIST.md`). (4) `grid="polar"` in ComplexMap (the whole family of spirograph curves at once). (5)
`cx.ModulusSurface` (|p| landscape with phase hue; ParametricSurface has no `atan2`). (6) complex flows
(`cx.NewtonFlow`) and `cx.Fractal(kind="newton")`. (7) `calc.LoopIntegral` round any path,
`measure="winding"`. (8) a parameter-driven additive voice (`s.drone(partials=expr(...))`) and `tone`
glides; today the knob's sound must be pre-rendered. (9) plain stems/bars (`fourier.Stems`);
`fourier.Spectrum` leaks. (10) a rolling-gear look for the real toy.

Per picture: knob spirograph = Arrows + Value + sweep (has), trail/auto-scale need wish 1; tower,
two planes, roots born (blend), dog, arm race, unroll, ±1 sky, z^n − 1 (has); needle's running angle
and live root-hunter counts need wish 2 or an updater; landscape colour needs wish 5; bars wish 9; toy
gear look wish 10.

---

## Crossings K1-K16 (one lens's motion on another lens's shape)

- **K1. [DH] log-polar domain colouring, rolled into [DY]'s tower, inked by [CI]'s direction
  colours.** Roll P45's strip (log R across, t wrapping) into a tube: it *is* the tower's skin (P12).
  Shows: the candy-cane stripes are the count; a new stripe is born exactly at each bead. Proves: the
  winding at height R equals the colour cycles round that ring, and changes only at a piercing.
- **K2. [PH]'s pen-hole slide on [TW]/[GEO]'s arm-race chart.** Put the shop toy (P69) on the log
  chart (P29): the backward arm is a line of slope −k (R^{−k}), and the toy's only knob, the pen hole,
  slides a line up and down instead of tilting the chart. Shows: the shop toy's knob is the wrong kind;
  the count flips sign when the slide crosses R_ring − r. Proves: forward arms give positive slopes and
  positive counts; a backward arm is a pole.
- **K3. [DY]'s coefficient slider on [TW]/[ST]'s staircase.** Drag a coefficient of A (or slide the
  0.4i in q to 0) and watch the staircase's risers slide while the top stays at 5; as 0.4i shrinks the
  roots at 0.514 and 0.642 slide to mirror places of equal modulus (0.575) and their two single risers
  merge into one double riser (likewise 1.386, 1.448 → 1.415). Shows: the double jump is what single
  jumps become when the drawing turns symmetric (q → A). Proves: the total n is invariant under any
  change of coefficients; pairs are forced by symmetry, not luck.
- **K4. [MU]'s bugle on [PH]'s polar root-finder.** Replace the buzzer (P11) with the pin's note
  (P73): the knob setting at each step is heard as a new harmonic, the crank angle at each click is
  marked. Shows: modulus heard as *when*, argument seen as *where*. Proves: existence becomes finding,
  by ear and eye at once.
- **K5. [PH]'s tetherball rope on [DY]'s tower.** A rope from the pole to the tube's skin climbs the
  tower; it wraps once more per twist and flips over the top at each bead. Proves: each change in the
  count is one rope slip at exactly a root height.
- **K6. [CA]/[ARC] Argand's local spirograph at [CI]'s passage through the pin.** Zoom into the snag
  (P7) and draw the tiny spirograph there (P52): at a simple zero the tiny arm has k = 1 and the
  filament is straight; at a double zero ((z − 1)^2, P36) the tiny arm spins twice and the filament
  folds into a cusp. Proves: a simple zero adds exactly +1, an m-fold zero adds m (the local arm's
  speed is the multiplicity).
- **K7. [DY]'s cusp-to-curl on [PH]'s Venus.** Run the speedometer of P39 on Venus's geocentric path
  (P41): each retrograde curl is born when Venus appears to stop. Shows: the sky's petals are
  stationary points. Proves: curls come from the pen stopping (p' = 0), not from loops round the pin;
  5 curls, 8 windings.
- **K8. [PH]'s dog on a leash on [PR]'s random walk of arrows.** At R = 1 for a random machine (P83)
  no arm is a walker: the leash disk (P27) covers the pin. Shows: the lemma's failure zone is where
  random machines live. Proves: why random zeros crowd at R = 1 (no arm wins there), and why the
  lemma still gives 0 and n far from it.
- **K9. [DY]'s zoom-out (roots drift into a fixed circle) on [PR]'s birth-ring.** Hold the unit
  circle fixed and turn the knob (P46) for a random machine: its whole zero cloud contracts as one ring
  and crosses the frame edge at once. Shows: the popcorn burst of P79 is one ring passing the circle.
  Proves: the burst's sharpness is the ring's thinness (narrows like 1/n).
- **K10. [DH]'s moving pin (Nyquist: the curve sits, the pin moves) on [GEO]'s region map.** Slide
  the pin across the strands of P48: each strand crossed changes the count by one, exactly as a closed
  loop pole crosses the axis in P75. Shows: Nyquist's gain knob and our radius knob are two ways to make
  a strand cross a pin. Proves: who moves doesn't matter; only crossings change the count.
- **K11. [MU]'s beat null on [2S]'s clock.** Play the clock's two hands (P33) as two tones: as the
  hand-length knob passes equal, the beats deepen to silence 11 times per lap at once. Shows: equal
  moduli = complete cancellation, all at once. Proves: an n-fold simultaneous jump is n zeros on one
  circle (the clock and z^n − 1 are the same event).
- **K12. [GEO]'s fold on [MU]'s oscilloscope.** With real coefficients the scope's right channel is
  the Hilbert transform of the left (P71); fold the scope face about the axis and it matches; the two
  clicks per lap come at t and −t. Proves: the double click by ear is the mirror by eye (conjugate
  pairs).
- **K13. [PR]'s reversal (z^n p(1/z)) on [CA]/[DY]'s run-the-knob-backwards ending.** Reverse A's
  arm list and run the knob down from ∞: its staircase is A's, mirrored (counts n − W(1/R)). Shows:
  inside and outside are the same toy. Proves: "every loop it untied was a root" from the other side;
  gives E12 a reason, not just a rewind.
- **K14. [ST]'s lasso dragged into any loop on [CA]/[CI]'s domain colouring.** Drag the circle into a
  blob over P44's colouring: the ink rainbows count the pinwheels caught; split the blob, recount.
  Proves: 2D bisection is colour counting; the root hunter (P57) needs no formula and no circles.
- **K15. [DY]'s draining lake on [GEO]'s Gauss curves.** Lower the water over P61's blue and orange
  curves: each last puddle shrinks onto a point where a blue and an orange curve cross. Proves: the two
  old proofs (d'Alembert's lowest point and Gauss's crossings) land on the same n points.
- **K16. [TOP]'s rubber band slap on [PR]'s Geiger counter.** Each band slap over the nail (P19) is
  one click; a random 50-arm machine is a band slapped 50 times in a burst near R = 1. Proves: every
  click is one crossing, so the roar contains exactly n clicks.

---

## The most fertile lenses

1. **Dynamicist [DY]**: the most new *pictures that prove*, all on the vehicle: near-miss meter,
   cusp-to-curl with two counters, roots as particles, the local spirograph, the inverse spirograph, the
   draining lake, the tower, continuous Newton as y' = −y. It turns the knob into a flow and the roots
   into things that move, which feeds crossings K3, K5, K6, K7, K9, K15. Sub-lenses for round
   two: orbits, phase space, chaos and bifurcation.
2. **Physicist / machinist [PH]**: the vehicle's honesty and its fun: the settled real-toy numbers
   (backward arm, 168z − d·z^7 stuck at 1), the dog with the tight 1.509 bound, the product machine of
   five ropes, the polar root-finder buzzer, the teacup ride, Venus's rose, the size problem. It owns the
   "where it breaks" beat. Sub-lenses: mechanics, waves, optics.
3. **Musician [MU]**: the only lens that makes the count *heard* and teaches why complex numbers by ear
   (phase-deaf timbre vs the pin's own direction-only ear): the bugle, the fuzz centroid, tick/tock,
   tilt EQ vs staircase, Jensen's Bode line for the person. It gives the weavers their across-senses
   material.
   (Runner-up: **2swap student [2S]** for the fun ingredient: stunts, quests, the clock, the family map
   whose border is a spirograph, the root hunter as "the dumbest machine".)

---

## The ★ ideas (marked in place)

1. **Q5** Can a loop go round a pin two and a half times? The one fact that carries the proof, as a
   question a viewer can answer.
2. **Q17** Build a polynomial whose pen never touches the pin: the video is the proof you can't (only
   a backward arm cheats).
3. **Q34** x^2 + 1 has no roots, or does it? Its toy hits the pin twice at R = 1, at ±i.
4. **D4** The biggest arm wins: a reusable lemma that gives both ends and bounds where roots live.
5. **P4 + P6** The knob sweep with the side-by-side snag: the whole proof on one stage; a gem flashes
   on the same frame the pen crosses the pin.
6. **P7** The passage through the pin in slow motion: the hinge of the proof gets the unforgettable
   shot; a simple zero always wipes the same way (+1).
7. **P12** The tower of every radius: the whole proof in one object, pierced n times; buildable today.
8. **P17** Tripwire ticks and tocks: winding before its name, kills petal counting, and is Gauss's
   curve in disguise.
9. **P19** Rubber band and nail: "changes only by crossing" felt in the hand before any symbol.
10. **P27** Dog on a leash with the tight 1.509 bound: 243 > 28 checkable; the arms close into a
    triangle at the real root.
11. **P29** The arm race: winning slopes 0, 2, 5 are the counts; zeros hide in the amber gaps; corners
    predict radii before the knob turns.
12. **P34** The fold and the double snag: turns the brief's double-jump problem into a beat; q gives
    single clicks.
13. **P39** Two counters on one pen: curls are p' = 0, loops are p = 0; blocks the commonest misreading.
14. **P52** Argand's tiny spirograph: a second proof that is the same toy at a tiny scale; ±i downhill
    at z = 0.
15. **P57** Root hunter / mine field: circles → any loop (2swap's rectangles → polygons); the dumbest
    machine finds the roots without a formula.
16. **P65** e^z, the infinite chain: the proof needs a last gear; truncations' zeros run off screen.
17. **P69** The toy in the shop: the beautiful breakdown made concrete with settled numbers (backward
    arm, −1 at 96/84, outside ring stuck at 1; never 5).
18. **P73 + H3** The bugle and the pin's own ear: the staircase as a melody, contrasted with a smooth
    timbre that cannot count.

---

## Settled facts (use these; they override any lens)

- **Thresholds for A = z^5 + 3z^2 + 1** (bisection): the constant arm alone wins for R < 0.561; the
  z^2 arm wins for 0.599 < R < 1.348; the z^5 arm wins for R > 1.5094 (= the real root −1.5094).
- **Zero radii of A**: 0.575 (×2), 1.415 (×2), 1.509. **Loop counts 0, 2, 4, 5 at R = 0.3, 0.8,
  1.45, 3.** (The brief's "0, 2, 2, 5 at 0.3, 0.8, 1.2, 3" is also true; 1.45 is where the 4 lives.)
- **A real Spirograph** (gear of radius r rolling inside a ring of radius R_ring, pen at distance d ≤ r
  from the gear centre) is a two-arm machine (R_ring − r)e^{it} + d·e^{−i(R_ring−r)t/r}. If d < R_ring −
  r it loops the centre once per lap (+1 per lap). If d > R_ring − r (possible only when r > R_ring/2)
  the backward arm wins and the count is negative (96-tooth ring, 84-tooth gear: closes after 7 laps,
  loop count −1). **The shop toy can never give 5**: the video's machine is an idealised chain of
  forward-spinning arms, and that is a "where it breaks" beat.
- **z^2 + 2·conj(z)^3** passes through the pin at R = 0.5 (no count there): 2 for small R, −3 from R =
  0.7.
- **Visible self-crossings and curls are not the count** (curls come from p' = 0).
- **With real coefficients the count jumps by two at conjugate pairs.** Single-jump examples:
  (z − 1)(z − 2i)(z + 3) (steps at R = 1, 2, 3); z^2 + iz + 1 (0.618, 1.618); z^3 + 2z + i (1/φ, 1, φ).
- Re-checked in this merge (NumPy): q's radii 0.514, 0.642, 1.386, 1.448, 1.511; z^3 + (1 − i)z + 1 at
  0.693, 1.000, 1.443; the clock's 11 zeros on |z| = 1.065; 96/84 gives +7 for d = 6, 11 and −1 for d =
  13, 30 over 7 laps; 3 + z + 0.5z^6 winds 0 on |z| = 1; A gives 0, 2, 2, 4, 5 at 0.3, 0.8, 1.2, 1.45, 3.

## To reconcile / unverified

- **Bell Labs "Isograph"** (c. 1937, R. L. Dietzold, degree ~10, for filter design): name, date,
  mechanism, how the root was read.
- **Kelvin's tide-predicting machines** (1870s) and **Michelson's harmonic analyser**: dates,
  components.
- **Torres Quevedo's algebraic machine** (1890s / c. 1900): date and whether it found complex roots.
- **Ostrowski 1920** filling Gauss's 1799 gap; "Gauss's proof had a gap" wording; Gauss 1849 fourth
  proof (complex coefficients); Gauss 1831 "direct, inverse, lateral".
- **Argand 1806 vs 1814** (which holds the full proof); d'Alembert 1746; Cauchy 1821; Bolzano 1817.
- **Littlewood / ±1 fractal attributions** (Derbyshire, Christensen, Baez; degree ≈ 24 pictures);
  **Littlewood flatness proved 2019** (Balister, Bollobás, Morris, Sahasrabudhe, Tiba): check before
  narrating.
- **Spirograph history**: Denys Fisher 1965, Nuremberg toy fair, Kenner US ~1966-67; Wondergraph 1908;
  Abdank-Abakanowicz ~1900; commercial tooth counts (96/84, 144/24 are example ratios); film a real set
  before claiming its winding.
- **Kempe 1876** ("sign your name" gloss); Peaucellier 1864; guilloché / geometric chuck / rose engine
  details; harmonograph / Lissajous / Blackburn dates.
- **History hooks**: Leibniz on x^4 + 1; Girard 1629 wording; Cardano's "mental tortures"; "a
  22-year-old Gauss tears apart ..." framing; x^5 − x − 1 having Galois group S5.
- **Engineering dates**: Nyquist 1932, Evans 1948 (root locus), Mikhailov 1938; the antenna-array
  angle mapping (X9); FIR direction convention H(e^{iω}) = p(e^{−iω}).
- **Sound and perception claims**: Deutsch's tritone paradox (1986); fusion of a polyrhythm into a
  chord at ≈ 20 Hz; perceived pitch following the average angular speed (needs a listening test);
  missing-fundamental for A (harmonics 0, 2, 5 only); Jerobeam Fenderson as the oscilloscope-music
  reference; Hammond drawbar details.
- **Sky numbers**: Mars retrograde ≈ 9.7-10%; Venus 13 : 8 and max elongation 46.3°; Jupiter 7 windings
  in 83 years.
- **Within the map**: the harmonograph's per-turn thresholds (not root radii); two different "golden
  cubics" (use z^3 + 2z + i for the exact 1/φ, 1, φ); "average" vs "geometric mean" 1.446; random
  clustering bands with different definitions; the (z − 1)^2 touch is a cusp, not a graze; Gauss's
  necklace at small R unchecked; e^z's longest arm ties at k = R − 1 and R.
