# Judge: Content (counts double)

Fresh judge; wrote none of the paths. Read: brief, `kit/TASTE.md`, scene-plan "House rules",
"Introduce, then use" and "3. Prune", all 21 paths, `map.md` "Settled facts" and the RM warning.

**The question.** What can the viewer explain, derive or compute at the end that they could
not at the start? Only mechanisms, reasons and results count, not impressions.

## What every path shares (so it is not counted 21 times)

Every path delivers some version of the core three sentences:

- **(c1)** p on a circle is a chain of arms. Arm k has length |a_k|R^k and turns k times a lap.
- **(c2)** The biggest arm wins: if one arm is longer than all the others together, the pen
  loops the pin as often as that arm turns. So the count is 0 on a tiny circle and n on a huge
  one.
- **(c3)** The count is a whole number, so it can change only when the pen passes through the
  pin, and that is a zero.

Together, (c1)-(c3) prove **at least one root**. Each path is scored on what it adds to this,
and above all on how it gets from "at least one" to **exactly n**. Counting jumps on the knob
gives n only if each crossing adds exactly its multiplicity and never subtracts. A path that
says "the count climbs 0 to n, so n roots" without a reason for that has a hole, even when its
numbers are right.

Ways the paths get to exactly n, strongest first:

- **Local orientation, as a matrix.** Near a zero the machine is z ↦ p'(z0)h, the matrix
  [[a, −b], [b, a]] with det = a² + b² > 0, so each crossing adds and never subtracts. The
  mirror z̄ (det < 0) is the counterexample that makes this point. Paths: A2, B3, C7.
- **Counts add over cut loops.** A tiny loop reads 0, or m on a root of multiplicity m
  (Argand's tiny spirograph). Paths: B2, C2.
- **Divide out a root and repeat** (M6). Paths: B1, B7.
- **n assembly settings far out, each pulled to its own root** (A7, B5). This is honest about
  stuck points, but the n settings permuting round a big circle is the monodromy of p(z) − w.
  That is 2swap's *Quintic* ground, seen from the other side.
- **The crescent zoom** (one sliver whose image goes round twice; B4, C5). This argument is
  seen more than derived.
- **None** (A1, A4, A5, A6, B6, C1, C3, C4, C6). These say "a root at each step" or "finds n"
  and stop there.

**Continuity gap.** Only B2 and C2 state the step as something the viewer can check: "a step
shorter than your distance to the pin can't jump over it". C3, A5 and B6 make it vivid through
"can a loop go round 2.5 times?" and the slipped gear. No path says in one sentence that the
rigorous form of "a whole number that moves continuously holds still" stays out of the video.
The House rule "Say what is left out" asks for that sentence, and every path should add it.

## Claims checked (NumPy, this judge)

These are all correct:

- A's p'(z0) = 0.4345 + 3.5171i at −0.018 + 0.5748i (det 12.56).
- x⁵ − x − 1 has zero radii 0.842 (×2), 1.099 (×2) and 1.167, so its counts are 0, 2, 2, 4, 5
  at R = 0.5, 0.9, 1.0, 1.1, 1.2 (B2).
- The quadtree [−1.97, 2.03]² reads 5, and its quarters read 2, 1, 1, 1 (B2, C2).
- The pin walking up the ray at R = 1.2 reads 2 → 3 → 2 → 1 → 0 (B5).
- The degree-20 truncation of e^z has zeros of modulus 6.47-14.21 (A5, B4, C5).
- e^z − 1 loops 1, 1, 3, 3, 5 at R = 1, 4, 7, 10, 13 (B4, C5).
- A sampled at R = 3 with N frames reads −4 at N = 9, 5 at N = 11 and 12, and an ambiguous
  value at N = 10 (A6, B4, C4).
- z² + 2z̄³ loops 2 at R = 0.3 and −3 at R = 0.7 (A2, B3, C7).
- A(3) = 271 and A(−3) = −215 (B1).
- z + 0.9z̄ + i has its zero at −10i (A5, B4, C1).

These are correct by hand:

- 243·10 cm·5·2π = 763 m/s (A7).
- 2^{1/11} = 1.065 (A4).
- −7.835 + 6.835 + 1 = 0 (A3).
- arcsin(28/243) = 6.62°, arcsin(13/32) = 23.97° and arcsin(0.2724) = 15.8° (A3, B7).
- Mars's 42 windings in 79 years equal its sidereal laps (A3).
- c = −(z³ + z⁻²): zeros inside = 2 + winding of c(Re^{it}) round 3 (A1).
- The companion bottom row (−1, 0, −3, 0, 0) gives S v = r v ⇔ p(r) = 0 (A4, B3, C7).
- The spring cases: 0.866 at ζ = 0.5; radii 0.5 and 2 at ζ = 1.25; the coupled springs
  0, 2, 4 (A4, B3, C7).
- The real-line parity (B1): for real coefficients the curve is mirror-symmetric, so the signs
  of p(R) and p(−R) give the count mod 2.

No path contradicts the settled facts on thresholds, loop counts, the shop toy (−1 over 7 laps;
never 5), curls, or double jumps for real coefficients.

These claims are flawed or overclaimed:

- **C4:** "every arm turns forwards, so the count only climbs from 0 to n, a root at each step".
  The conclusion is true, but forward arms are not the reason. The real reason is local
  orientation (det > 0), which C4 never shows. As written it is a non sequitur.
- **B4:** "the cure is more than 2n frames a lap" overclaims. N > 2n is necessary, not
  sufficient, near a zero. A6 says this correctly ("and far more near a zero"), and B4 and C4
  should borrow that line.
- **A4:** "n modes for an n-th order ODE" rests on exactly n, which A4 never proves. Its spine
  goes straight from "changes only at the pin" to "n zeros".
- **C3:** it presents Gauss's two curves meeting at five points as the payoff, but says nothing
  of Gauss's own topological gap. It also never argues why there are exactly five meeting
  points.
- **Unverified hooks** (fine, if flagged as map.md asks): Venus 46.3°; "a 22-year-old Gauss";
  the irrational-gear ramp numbers (A5, B6, C6, flagged as "must be recomputed"); a 105/63 set
  (A1, flagged).

**Overlap with 2swap's *Quintic* and 3Blue1Brown:**

- **A7, B5:** the n far settings cycling under one push round the big circle are roots of
  p(z) − w permuting as w loops. That is the *Quintic* opening in costume. Both paths keep the
  swap itself to one line, but the mechanism is adjacent. Mild penalty.
- **A3, B7:** the cage rattle (RM-P1) is coefficient-driven root motion, which is 3Blue1Brown's
  two-plane drag territory. RM flagged the cage itself as new (it strengthens the leash lemma),
  so the penalty is light.
- **B2, C2:** both open on "no quintic formula", which is *Quintic*'s destination, used here as
  a premise with a callback. Light.

No path makes braiding a core segment.

---

## Path by path

**A1. The shop toy that fails → the toy counts in the c-plane. Score 7.**
- What the viewer can reproduce:
  - (c1)-(c3), with the leash written as a number: 243 > 27 + 1 at R = 3.
  - Real coefficients mirror the drawing, so A's zeros arrive in pairs (double clicks).
  - A backward arm counts negative, and why the 96/84 toy gives −1.
  - The new result: rewrite A = 0 as c = −(z³ + z⁻²). Then zeros inside |z| = R = 2 + the toy
    curve's loops round 3, giving 2 + (−2) = 0 and 2 + 3 = 5. It is derivable and genuinely
    new.
- Exactly n: no. "Turning the knob finds n of them" is asserted, with no reason why each
  crossing adds exactly its multiplicity.
- Gaps: the look breaks are honest; continuity is unstated.
- Weakest point: the exactly-n step is missing, so the clever c-plane identity rests on
  "count = zeros inside", which the path never proves.

**A2. Two drawings → every crossing adds exactly one loop per zero; spot the impostor.
Score 9.**
- What the viewer can reproduce:
  - The count defined as the needle's full turns (curls are not loops).
  - Change only at the pin.
  - Near a zero, p'(z0) = 0.434 + 3.517i acts as [[0.434, −3.517], [3.517, 0.434]] with
    det = a² + b² = 12.56 > 0, so a crossing adds its multiplicity and never subtracts: exactly
    n.
  - Touch angles predicted from the tiny circle 1 + 3h², 90°/270°, against the true 91.8°.
  - The mirror forces paired beads, and an odd degree forces a bead on the 180° strand, so
    every real quintic has a real root (their intermediate value theorem, out of the plane).
  - z̄ has det < 0, so z² + 2z̄³ falls 2 → −3. Identifying an impostor drawing is the test of
    all this.
- Exactly n: yes, with an honest mechanism.
- Gaps: the shrinking used for display is honestly flagged. Continuity sits in the tower
  picture but is never stated as a gap.
- Weakest point: the binomial expansion for p'(z0) is a real bridge cost, on top of the matrix,
  the tower and the mirror. It is the densest path to teach, though nothing in it is hollow.

**A3. Venus → arm lengths cage the zeros. Score 7.**
- What the viewer can reproduce:
  - A proof of the leash lemma: a wedge narrower than a half-plane can't be got round. Its
    angle is arcsin(others/biggest): 46° for Venus, 6.62° for A at R = 3.
  - The log chart: slopes = speeds, windows read off as thresholds 0.561 / 0.599-1.348 /
    1.509.
  - Root bounds from lengths alone (bid 0.5611 under 0.5751, 1.5094 exact, beating Cauchy's 4).
  - Why Venus is never at midnight and Mars can be (42 windings = its laps).
  - In a green window the count is immune to any twist of the angles.
- Exactly n: only implicitly, through "the rings hold two and three". That relies on
  count = zeros inside, never derived.
- Gaps: the cage rattle leans lightly on root-motion ground.
- Weakest point: it is rich in bounds but has no exactly-n mechanism, and its destination is
  root motion.

**A4. The clock → the roots your ODE and linear algebra courses took for granted. Score 7.**
- What the viewer can reproduce:
  - x² + 1 is y'' + y = 0, and its missing roots are cos t and sin t.
  - Friction never moves the double riser off R = 1, because the product of the roots is 1
    (|r|² = 1).
  - te^{−t} is a double root.
  - Ringing costs two steps, because cos θ = (e^{iθ} + e^{−iθ})/2.
  - The coupled springs read 0, 2, 4.
  - The companion matrix: S v = r v ⇔ p(r) = 0, so every square matrix has an eigenvalue.
  - The clock: 11 zeros on 2^{1/11}, and a pivot zero gives count 1 at tiny R.
- Exactly n: no, yet "n modes" needs it.
- Weakest point: it claims n modes without an exactly-n argument. B3 and C7 carry the same
  courses with det > 0 added.

**A5. The teacup ride → the fine print, word by word. Score 6.**
- What the viewer can reproduce:
  - The signed lap gate (forward minus backward crossings, invariant under swinging the line).
  - Curls versus loops (3 + z + 0.5z⁶).
  - One counterexample for each hypothesis: a constant; z + z̄ + i (never 0, and a knife-edge,
    since 0.9 wear puts a zero at −10i); e^z (no zeros, its truncations' zeros flee); x² + 1 on
    the real line.
  - A slipped irrational gear gives non-whole counts, so wholeness lives in the teeth.
- Exactly n: no.
- Gaps: the ramp numbers are honestly flagged as needing recomputation.
- Weakest point: the fine print is earned, but the theorem's own core is proved only as "at
  least one".

**A6. The singing pen → counting is sampling. Score 6.**
- What the viewer can reproduce:
  - Arm k is harmonic k (blueprint = Fourier series).
  - The signed tick/tock count.
  - The mirror heard as paired beats.
  - Why direction and not loudness (equal tremolo depth on both sides).
  - An AC-coupled card counts 2, because DC is lost.
  - Aliasing gives the ghost machine 243e^{−4it} + 27e^{2it} + 1, and the leash lemma predicts
    5 − 9 = −4.
  - N > 2n is necessary, and far more samples are needed near a zero (stated correctly).
  - The effort map.
- Exactly n: no.
- Weakest point: much of the content is about measuring the count, not about the roots. The
  theorem gets only "at least one".

**A7. A hand on the pen → n assembly settings pulled to n roots. Score 7.**
- What the viewer can reproduce:
  - Far out, the fastest arm wins, so driven backwards the machine is an n : 1 reduction gear
    (0.199 of a turn per push).
  - n settings put the pen at one far point.
  - Pulling straight in, p(z(t)) = p(z0)e^{−t}, which is y' = −y (continuous Newton).
  - Two settings can't land on one simple zero (det > 0), so exactly n.
  - A pull must detour round the stuck points (critical values 1, 3.033, −0.016 ± 1.760i).
  - Shrinking preserves direction (Mach 2.2 gag).
- Exactly n: yes, honest about the stuck points.
- Gaps: it never says why the pulled path can't run off to infinity.
- Overlap: the settings cycling round the big circle is *Quintic*'s monodromy in costume.
- Weakest point: the exactly-n mechanism is clever but heavy (lifting paths, avoiding critical
  values), and it sits next to 2swap's territory.

**B1. Does i need a sibling? → the line hears one bit, the plane the number. Score 8.**
- What the viewer can reproduce:
  - (c1)-(c3) on two planes.
  - x² + 1's ±i heard as paired tocks.
  - The real line can only test parity: the signs of p(R) and p(−R) give the count mod 2.
    A(3) = 271 and A(−3) = −215, so the count is odd. This is a new, checkable result.
  - Every real quintic has a real root (from the mirror tower).
  - q's 0.4i splits the double beads (0.514 / 0.642).
  - Exactly n by dividing out and repeating.
  - The algebraic point: i finishes the job, so no new number is ever needed.
- Exactly n: yes (M6, said as a bridge).
- Weakest point: the divide-out step is a bridge line, not shown. The exactly-n half is told,
  where A2 and B3 show it.

**B2. No formula → counting is a program that halts. Score 8.**
- What the viewer can reproduce:
  - Counts add when a loop is cut (the shared edge cancels).
  - A tiny loop reads 0, or m on a root (Argand's tiny spirograph: one arm turning once), so
    the 5 can only end in five lit leaves: exactly n.
  - The quadtree 5 → 2, 1, 1, 1 (verified).
  - Binary search pins 1.509410 in 21 counts.
  - The safety rule "a step shorter than your distance to the pin can't jump over it". This is
    the only clear statement of the continuity step.
  - The snag and its jiggle; the "bot's book" (the lemma replaces search where no zero can be).
- Exactly n: yes.
- Gaps: honest. It says a computer never draws a whole lap.
- Overlap: it opens on *Quintic*'s destination, used as a premise.
- Weakest point: x⁵ − x − 1's S5 claim must stay unsaid, as the path notes. The opening rests
  on Abel without the viewer gaining anything about why.

**B3. Who promised your courses? → every matrix has an eigenvalue. Score 9.**
- What the viewer can reproduce:
  - The same course results as A4: x² + 1 ↔ y'' + y = 0, |r|² = 1, te^{−t}, ringing = two
    arrows, the coupled springs.
  - Plus the det > 0 local matrix (12.56), so every crossing is +1: exactly n.
  - The mirror breaker 2 → −3, predicted from the matrix.
  - S v = r v ⇔ p(r) = 0.
  - Optional W5: the repeat settles on the dominant root −1.509.
- Exactly n: yes.
- Gaps: A's ODE is honestly said to be unstable.
- Weakest point: it is near-identical to C7. Content is strong, but one of the two is
  redundant.

**B4. Hide a zero → the fine print from the hider's cheats. Score 7.**
- What the viewer can reproduce:
  - A count jumps where the circle meets the zero: one at the centre starts at 1, one on the
    circle is found with its angle, a double zero gives ×2.
  - Top-arm shrinking sends zeros out to 14.42, then 144.2.
  - The crescent gives one spot, two lives, and the mirror is what subtracts.
  - The aliasing ghost: 5 − 9 = −4.
  - The z + z̄ + i knife-edge.
  - e^z, and e^z − 1's counts 1, 1, 3, 3, 5 (verified).
  - The level editor: which staircases are impossible, and which hypothesis each breaks.
- Exactly n: partly, through the crescent and "nothing subtracts". It is seen more than
  derived.
- Flaw: "the cure is more than 2n frames" overclaims.
- Weakest point: a lot of content, but scattered. The aliasing detour teaches measurement, not
  roots.

**B5. A sealed box → n assembly modes. Score 7.**
- What the viewer can reproduce:
  - Why a finish line counts loops: slide the pin home along it, and the counts at each step
    (2 → 3 → 2 → 1 → 0, verified) are the region map.
  - Everything A7 gives: the n : 1 reduction gear, five settings, the y' = −y pull, and det > 0
    for distinct landings.
  - Click, click, click, click, bell: the top gear's ratio fixes the count.
- Exactly n: yes, with the same honesty and the same *Quintic* adjacency as A7.
- Weakest point: the region-map beat is good, but the core shares A7's heavy, monodromy-adjacent
  mechanism.

**B6. Can you hear it? → the count is an average pitch. Score 5.**
- What the viewer can reproduce:
  - Arm k is harmonic k.
  - Direction, not loudness (tremolo depth 3.000 on both sides).
  - A single winner sounds a clean note.
  - Average pitch = count ("four is the average, nobody plays it").
  - The children's notes add up to the parent's (detector).
  - A slipped gear gives non-whole counts.
- Exactly n: only by ear, as additivity heard. Higher counts lean on the visible counter.
- Weakest point: it gives a striking fact, average frequency = count, but no way for the viewer
  to derive it. The proof content is "at least one" plus listening.

**B7. Venus at midnight → counting solid, finding fragile. Score 8.**
- What the viewer can reproduce:
  - The leash lemma with its wedge proof and its angles (6.62°, 15.8°).
  - Window counts 0, 2, 5 read off lengths alone, so the rings hold two and three.
  - Divide out for exactly n.
  - Argand's circle predicts the touching angles (90°/270° against 91.8°/268.2°; 60°/180°/300°).
  - Lengths cage and angles rattle.
  - Wilkinson: a 2^−23 nudge sends ten roots off the line while the count on |z| = 30 stays 20,
    so counting is robust where finding is not.
- Exactly n: yes (divide out, plus the windows). The "rings hold two and three" step still
  assumes count = zeros inside.
- Weakest point: the bridges it needs (logs, tangent lines, arcsine spoken) are costly, and the
  cage leans on root motion.

**C1. The rootless polynomial → the fine print as the cheat list. Score 6.**
- What the viewer can reproduce:
  - (c1)-(c3).
  - Each cheat and why it works or fails: x² + 1 is caught at ±i; a huge constant is caught
    later; a tiny top arm sends its zeros far away but they are still caught (the wedge
    argument); z⁵ + 1 is a hair trigger on |z| = 1.
  - z + z̄ + i wins as a knife-edge.
  - The mirror [[1, 0], [0, −1]] is the one local move a forward machine never makes.
- Exactly n: no ("caught somewhere" is at least one).
- Weakest point: it proves only existence. The mirror reason is the seed of exactly n, but it
  is never turned into "each crossing adds".

**C2. Find all five → Wilkinson's count survives. Score 8.**
- What the viewer can reproduce:
  - Everything B2 gives: counts add, leaves read 0 or m, exactly n, binary search, the snag.
  - The trapdoor table's angles.
  - The checksum: the gems multiply back to 1, 0, 0, 3, 0, 1 (Vieta).
  - The count heard as conserved.
  - Wilkinson: 16.73 ± 2.81i, while the count stays 20.
- Exactly n: yes.
- Gaps: the snag and the square-walk wobble are honest.
- Weakest point: it is a near-twin of B2. Its tool-upgrade chain adds mechanisms but also bulk.

**C3. Two bits and a counter → Gauss's 1799 curves. Score 6.**
- What the viewer can reproduce:
  - A loop's count is whole, so 2.5 is impossible, and that is why it can only change at the pin.
  - Four half-axis tripwires count it: 20 = 4 × 5 clicks.
  - The machine is "blind" (both bits zero) exactly at roots.
  - Re p = 0 and Im p = 0 curves meet at the roots (Gauss's picture).
  - At 6 samples a lap the machine is fooled; from 22 it is safe.
- Exactly n: no. The curves meet at five points as a picture, not an argument.
- Gaps: Gauss's own gap is unmentioned, and "a 22-year-old" is unverified.
- Weakest point: the second half is a delightful encore that adds a historical picture but no
  new derivation toward exactly n.

**C4. The camera swears it went backwards → degree is bandwidth. Score 6.**
- What the viewer can reproduce:
  - The leash lemma by the wedge, used at both ends.
  - Aliasing builds a ghost backward arm, and the lemma predicts 5 − 9 = −4.
  - The spectrum stops at harmonic n, so the degree is the bandwidth.
  - N > 2n is necessary.
  - The shop toy's backward arm gives a negative count.
- Exactly n: no.
- Flaw: "every arm turns forwards, so the count only climbs" is a non sequitur.
- Weakest point: the exactly-n step is replaced by a false-sounding reason, and the stunt
  teaches sampling more than roots.

**C5. Hide a zero (game) → e^z dodges one pin. Score 6.**
- What the viewer can reproduce:
  - Content similar to B4: a hiding place at the centre starts the count at 1; one on the path
    is found; ×2 lives (crescent); zeros far away are still caught.
  - The Price is Right bounds.
  - e^z has no zeros, its truncations' zeros flee, and e^z − 1 gives 1, 1, 3, 3, 5.
  - Multiplying out (z − r_1)…(z − r_n): the hider picks the zeros and the machine is forced.
- Exactly n: asserted ("count = zeros inside") with the crescent as support.
- Weakest point: the game frame is strong, but count = zeros inside is stated, not earned.
  Of the two, B4 carries more.

**C6. The lap as a chord → the count is an average pitch. Score 5.**
- What the viewer can reproduce:
  - A repeating lap is whole harmonics, so arm k is harmonic k.
  - The signed ticks.
  - Paired beats for the mirror.
  - Loudness can't count.
  - The sound breaks only where the count changes.
  - A clean note means one winner.
  - Average frequency = count. True, as Σk|c_k|² = W, but given as a coda, not derived.
- Exactly n: no.
- Weakest point: the least derivable content of the 21, rich in perception but thin in
  reasons.

**C7. The gear train is your ODE's matrix. Score 9.**
- What the viewer can reproduce:
  - Everything B3 gives: |r|² = 1, te^{−t}, the ±i of y'' + y.
  - det = a² + b² > 0, so +1 per crossing: exactly n.
  - The mirror breaker 2 → −3.
  - The quarter-turn [[0, 1], [−1, 0]] with eigenvalues ±i.
  - S's bottom row (−1, 0, −3, 0, 0), and the column of powers as an eigenvector exactly when
    p(r) = 0.
  - `np.roots` is `eigvals` of this matrix.
  - The dominant root −1.509 from the repeat.
- Exactly n: yes.
- Gaps: honest about the unstable A and the idealised gear train.
- Weakest point: it duplicates B3. A small slip: "which is how np.roots works" runs the
  causation backwards; np.roots uses eigenvalues to find roots, and the theorem is what
  guarantees them.

---

## Ranking

| Rank | Path(s) | Score | Why they lead |
|---|---|---|---|
| 1 | A2, B3, C7 | 9 | Exactly n from a computed det > 0, with the mirror as the counterexample, plus course results the viewer can redo. B3 and C7 are near-duplicates, so keep one. |
| 2 | B1, B2, B7, C2 | 8 | Exactly n through divide-out or additive leaves, each adding a distinct result: parity on the real line (B1), a halting algorithm (B2, C2), lengths cage and Wilkinson (B7). |
| 3 | A1, A3, A4, A7, B4, B5 | 7 | Rich, but missing or heavy on exactly n. |
| 4 | A5, A6, C1, C3, C4, C5 | 6 | Existence plus a good side result. |
| 5 | B6, C6 | 5 | Perception over derivation. |

**Advice to every survivor:**

- Add one sentence naming the continuity step and saying that its rigorous form stays out.
- Show exactly n (det > 0 or divide-out) rather than asserting it.
- Borrow A6's "necessary, not sufficient" wording wherever N > 2n appears.

SCORES: A1=7, A2=9, A3=7, A4=7, A5=6, A6=6, A7=7, B1=8, B2=8, B3=9, B4=7, B5=7, B6=5, B7=8, C1=6, C2=8, C3=6, C4=6, C5=6, C6=5, C7=9
