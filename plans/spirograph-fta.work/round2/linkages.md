# Round two: Linkages and machines (LM-)

Lens: the machinist building the idealised spirograph for real. Gear trains and belts, a radius
knob that stretches arm k by R^k, Kempe, mechanical integrators and root-finders, what a machine
shows that a drawing hides, size and tolerance. **Only additions to `map.md`.** Where an item
grows from a map entry, that entry is cited. Every number comes from
`round2/linkages_checks.py` (NumPy and mpmath; section numbers given as §n). Historical claims I
could not check here are marked **(unverified)**.

What the map already has from this lens, so none of it is repeated here: brass gear train 1:2:5
and bench knob (P1); log-racks of slope 0, 2, 5 driven by a pinion (P29); Isograph bench and
buzzer (P11); the size problem, 100,000-fold (P70); the real toy and its backward arm (P69, B2,
B3); Kempe's rods (P93, B19); the product machine morph (E20); tide predictors and other
machines (X26).

**The lens's main finds, in one line each.**
1. **The knob and the crank are one handle.** z^k = e^{k(ln R + it)}: both run through the same
   ratio-k gearbox. A log-spiral cam turns rotation into stretching, and the arm tips 1, z, z^2,
   ... lie on one log spiral (LM-P1, LM-P3).
2. **The count is whole because gear teeth are whole.** Slip the top gear to an irrational ratio
   and the staircase melts into a ramp (the "4" disappears). A real slipped gear (61:12) is
   rational, so it is still a polynomial, of degree 61 in a slower variable, with a staircase of
   much finer steps (LM-P4).
3. **The theorem passes any tolerance; the roots' positions do not.** Slop smaller than the
   near-miss distance cannot change the count: with 5% slop the reading can be wrong on only
   1.6% of the knob. But in Wilkinson's 20-gear machine, 0.12 µm on a 210 m arm turns ten real
   roots into five pairs (LM-P5, LM-P14).
4. **Driven backwards, the machine is a 5:1 reduction gear with five ways to be assembled.** Drag
   the pen to the pin and the input lands on a root; the five ways land on the five roots
   (LM-P6).

---

## Q. Opening questions (12)

- **LM-Q1** "I built this machine. Every part was easy except one: the radius knob. How do you
  make one knob stretch arm 2 by R^2 and arm 5 by R^5 at the same time?" (Answer: the same
  ratio-k gears the crank uses, plus a part that turns turning into stretching, a log-spiral cam.
  LM-P3.)
- **LM-Q2** "One gear has the wrong number of teeth: arm 5 turns 5.06 times per lap instead of
  5. Does the pen still loop the pin a whole number of times?" (No. Over a long run it averages
  4.41 loops a lap at R = 1.5, a number that is not whole, because the curve never closes. §3.)
- **LM-Q3** "How sloppy can the machine be and still count right?" (As sloppy as the pen's
  closest approach to the pin. With 5% slop it can be wrong only on 1.6% of the knob's travel.
  §4.)
- **LM-Q4** "Grab the pen and drag it onto the pin. What do the knob and the crank do?" (They are
  dragged to a root. Which root depends on the path; five starting settings land on five
  different roots. §5.)
- **LM-Q5** "There is a linkage that can sign your name (Kempe, 1876; the gloss is usually credited
  to Thurston, unverified). Can our spirograph, whose arms all spin forward, sign yours?" (Only if
  your signature never loops round any spot clockwise more than anticlockwise. LM-P11.)
- **LM-Q6** "Crank it like a toddler: back and forth, fast and slow. Does the counter care?" (The
  counter swings from −0.2 to 4.36 and still ends on 4. §12.)
- **LM-Q7** "A machine is rigid: nudge the knob a hair and every part moves a hair. So how can the
  whole number on its counter ever change?" (One part is not rigidly held: the needle at the pin,
  which holds the pen only through a sliding sleeve. LM-P7.)
- **LM-Q8** "Make the constant arm 10 cm and turn the crank once a second. At R = 3, how fast is
  the tip of the z^5 arm going?" (763 m/s, Mach 2.2: the arm breaks the sound barrier before the
  theorem finishes. §9.)
- **LM-Q9** "Every elbow in the full chain 1, z, ..., z^5 turns exactly once per lap relative to
  the arm it sits on. So why does the last arm turn five times?" (Relative turns add up: z^k =
  z · z^{k−1}. §2.)
- **LM-Q10** "A slide rule has a scale for squares and a scale for cubes. Could a slide rule be
  the radius knob?" (Yes: one cursor, and each scale reads off one arm's length. LM-P3.)
- **LM-Q11** "Build a root counter out of car differentials." (A differential adds angles.
  Multiplying adds angles, so a tree of differentials counts the roots inside. LM-P8.)
- **LM-Q12** "If this machine were real, where would it break first?" (At the needle near a root:
  it whips round thousands of times faster than anywhere else. That is the machine's dead centre.
  LM-P7.)

## D. Destinations (5)

- **LM-D1** **Turning and stretching are one motion.** a_k z^k = a_k e^{k(ln R + it)}: arm k is the
  input handle geared up k times in both directions, the crank around and the knob along. The
  radius knob is the crank's other half, and z = e^s from the ODE course is the gearbox. (This
  grows P77 and P29 into a machine: the racks give log-length, and a log-spiral cam turns
  log-length into length.)
- **LM-D2** **The count is whole because the teeth are whole.** Exact integer ratios close the curve
  after one lap, and a closed curve winds a whole number of times. An irrational ratio leaves the
  curve open, and the "count" (its average turning) slides continuously: the staircase becomes a
  ramp. Real gears are always rational, so a slipped train is still a polynomial in a slower
  variable, and its staircase has finer steps. "The theorem lives in the teeth."
- **LM-D3** **Existence passes any tolerance; location does not.** Any slop smaller than the pen's
  closest approach to the pin leaves the count alone. The two ends are robust: the small arms
  could be 8.7× too long at R = 3, or the constant arm 3.7× too short at R = 0.3, and the counts
  5 and 0 would still hold. Where the roots sit can be hopelessly fragile (Wilkinson). The
  theorem is the part of the answer a sloppy machine still gets right.
- **LM-D4** **Driven backwards, the machine is an n:1 reduction gear with n assembly modes.** Push
  the pen once round a big circle and the crank turns 1/n of a turn; push n times to bring it
  home. The n roots are the n ways to assemble the machine with the pen on the pin.
- **LM-D5** **What a forward-only machine cannot draw is the theorem.** Kempe's linkages can draw any
  algebraic curve. Our chain can never draw ink that loops some spot clockwise on balance (every
  region's count is a number of solutions, so never negative). Run in reverse, that restriction
  is the zero count.

## P. Central pictures (14; fills / moves / proves)

- **LM-P1** ★ **The fan of similar triangles (spiral of powers).** *Fills:* origin at the centre; a
  fan of triangles hinged there, triangle (0, z^k, z^{k+1}) a copy of (0, 1, z) scaled by R and
  turned by t; the vertices 1, z, ..., z^5 glow in their arms' colours; a faint log spiral runs
  through them. *Moves:* drag the single input point z round the circle (the crank) and the fan
  whirls, vertex k going round k times. Drag z outward (the knob) and the fan unfurls: vertex k
  grows like R^k, and below R = 1 it curls inward. One hand on one point does both jobs. Then
  each vertex z^k is picked up by a fixed copier set to a_k and slid tip to tail (LM-T1).
  *Proves:* z^k = z · z^{k−1} turns k times and grows R^k for the same reason; the knob needs no
  extra machinery, only "move the input point outward". Check: consecutive vertex ratios all equal
  z, and all z^k lie on r = e^{bθ} with b = ln R / t (§1). Bridge for the viewer: multiplying
  rotates and scales, which they already know, done five times.
- **LM-P2** **The belt tower (exploded machine).** *Fills:* the chain seen from a three-quarter
  angle, arms stacked on separate layers (a real linkage must stack them so they can cross). At
  the base sit concentric pulleys turning at 0, 1, 2, 5 times the crank, driven from a 60-tooth
  gear through followers of 60, 30 and 12 teeth (§2). A belt climbs from each base pulley up the
  chain over equal-sized pulleys at every elbow. *Moves:* crank; each belt carries its base angle
  up unchanged (equal pulleys on a belt act like a parallelogram: the far pulley keeps the near
  one's absolute angle). Then peel the layers apart: the joint at layer k draws the partial sum
  a_0 + ... + a_k z^k. *Proves:* each arm's absolute speed is set at the base, so arm k turns k
  times whatever the arms below it do. In power order each elbow turns relative to its parent by
  the gap between exponents (1, 1, 1, 1, 1 for a full chain; 2 and 3 for A). The exponents are
  gear ratios twice over. (Partial sums link to LM-P9.)
- **LM-P3** **The radius knob, built: log-spiral cams / slide-rule knob.** *Fills:* the knob
  drives a shaft carrying cams cut as log spirals r = e^{bθ}, cam k geared to turn k times as
  far as the knob; each arm's telescope rides a follower. Variant: a slide rule whose cursor is
  the knob, with scales D (R), A (R^2; real rules have it), K (R^3; real rules have it) and a
  made-up "R^5" scale (check the A and K scales on a real rule; standard, unverified here).
  *Moves:* the knob turns by φ; cam k turns by kφ; on a log spiral, turning by an angle is
  scaling by a factor, so follower k sits at R^k (with bφ = ln R; check at R = 2: followers at
  1, 2, 4, 32, §1). The cursor at R = 0.3 reads 0.09, 0.027, 0.00243. *Proves:* how a machinist
  makes R^k: geared logarithms (P29's racks) plus one exponentiating part. The log spiral is the
  curve that z^k's tips already lie on (LM-P1): the cam is the fan cut out of brass.
- **LM-P4** ★ **The slipped gear (the staircase melts).** *Fills:* the knob sweep stage (P4) with
  the staircase (P5) beneath; the top gear's tooth count shown on it. *Moves:* run A with exact
  gears: 0, 2, 4, 5. Swap the 5:1 gear for one slightly wrong (irrational 5.0618, a 1.2% slip):
  the curve no longer closes, the pen precesses lap after lap, and the average turning per lap,
  drawn beneath, becomes a ramp exactly where no arm wins (the amber rings of P29). At R = 0.575,
  where the exact machine jumps 0 → 2, the slipped one reads 1.00; across 1.348-1.509 it slides
  2.13 → 2.61 → 3.02 → 3.45 → 3.93 → 4.41, and the plateau at 4 is gone. Outside the amber rings
  it reads 0, 2 or 5.06, the winning arm's speed (§3). Then the honest twist: real gears are
  rational. Fit a 61-tooth gear on a 12-tooth pinion (61/12 = 5.083): the curve closes after 12
  laps, and its 12-lap count is a whole number from 0 to 61 that climbs in fine steps (0, 2, 4,
  ..., 24 across the first amber ring; 24 → 61 across the second; never decreasing, §14). At each
  frozen R it is a polynomial of degree 61 in u = e^{it/12}. *Proves:* Q5's "a closed loop ends
  where it started" is a fact about exact gear ratios; the theorem needs integer speeds. A slip
  doesn't break the theorem: it builds a different, bigger polynomial machine.
- **LM-P5** **The fat pen (tolerance bands).** *Fills:* the knob stage with the pen drawn as a
  thick stroke of half-width ε (the machine's slop: backlash, arm-length error); the staircase
  below with grey bands. *Moves:* ε grows 0.01 → 0.05 → 0.25 (in units of the constant arm).
  While the stroke stays clear of the pin the counter is certain; where it covers the pin a grey
  band opens on the staircase. Bands for A: ε = 0.05 → 0.561-0.588, 1.412-1.420, 1.507-1.512, 1.6%
  of the knob 0.3-3; ε = 0.25 → 7.9%; ε = 0.01 → 0.3% (§4). At R = 3 the stroke would have to be
  215 wide to matter. *Proves:* the leash lemma read as an engineering tolerance; the grey bands
  are exactly where the roots hide, so a sloppy machine still traps them, and the bands narrow as
  the machine improves (this is the root hunter P57, done by a machinist).
- **LM-P6** ★ **The back-driven machine (grab the pen).** *Fills:* the machine with a hand on the
  pen instead of the crank; the crank dial and knob dial large; the input plane inset. *Moves:*
  (1) push the pen once round a big circle (|w| = 1000): the crank creeps a fifth of a turn
  (0.199); five pushes bring it home (exactly 1 turn, §5); the reduction gear is the degree. (2)
  Push the pen round a small circle about the pin: the input circles one root and comes back. (3)
  Push the pen round w = 1 (the pen position for z = 0, where p' = 0): the two settings near
  z = 0 trade places. (4) Drag the pen straight in from far away, five times, starting from the
  five settings that put it at the same far spot: it lands on the five roots, one each (§5).
  *Proves:* the n roots are the n assembly modes; each mode lands on its own root.
  Critical values (1, 3.033, −0.016 ± 1.760i) are where modes meet: in robot language, the
  machine's singular configurations. (Grows P54 and P59 into a hands-on machine.)
- **LM-P7** **The one loose joint (dead centre at the pin).** *Fills:* close on the pin, which is
  now a pivot carrying a slotted rod; the pen rides a sleeve in the slot; a turn counter geared
  to the pivot. Everything else in the machine is rigid and grey; the rod alone glows. *Moves:*
  the knob creeps toward 0.575; far from the pin the rod turns lazily; near it, the sleeve
  slides almost to the pivot and the rod whips (P14's needle speeds 6.2 → 112 → 7577 rad per unit
  t); at the crossing the sleeve passes through the pivot and the rod could leave at any angle:
  a steam engine's dead centre, where crank and rod line up and only a flywheel decides which way
  it goes. *Proves:* "move the knob a hair, everything moves a hair" is literally true of every
  rigid part; the counter is the one part joined to the rest by a slider that loses its grip
  exactly when the pen is on the pin. Continuity, felt as rigidity, has exactly one loophole,
  and it is a root.
- **LM-P8** **The differential tree (a root counter from car parts).** *Fills:* the input plane with
  five root pins; a rod pivoted at each root, all passing through one sleeve at the moving point
  z on the circle; under the table, five shafts feed a tree of differentials (each adds two
  angles) into one output shaft with a revolution counter. *Moves:* z goes round |z| = 1: the two
  rods from inside roots spin full turns; the three from outside roots only rock (83°, 90°, 90°);
  the counter reads 2. At R = 1.45 four rods spin and the outside rod rocks 148°; counter 4
  (§13). *Proves:* the angle of p is the sum of the factor angles, done by hardware; spinners
  are inside, rockers outside. (A machine for P42; only angles are needed, so no multiplier is
  required. After the theorem, as P42's FLAG says.)
- **LM-P9** **Sub-machines at the corners, then Graeffe's sharpening.** *Fills:* P29's arm race on
  the right; on the left the belt tower's layers (LM-P2) as separate small machines. *Moves:*
  stop at the corner 0.577: the two-arm sub-machine 1 + 3z^2 has its pen on the pin exactly
  there (its zeros sit at radius 3^{−1/2} = 0.5774); at the corner 1.442, 3z^2 + z^5's three nonzero
  zeros sit at 3^{1/3} = 1.4422 (§7). Then "square the machine" (Graeffe: p(z)p(−z) is a polynomial
  in z^2 with roots r^2): each squaring doubles the log axis, the amber gaps shrink relative to
  the corners, and after 6-7 squarings the corners read 0.5751 (pair), 1.4154 (pair, as a
  geometric mean), 1.5094 (§7). *Proves:* the arm race's guesses are the roots of two-arm
  sub-machines; squaring makes the guess exact. A root-finder that never searches (2swap's
  Connect 4 theme), from hand-computing days (Dandelin 1826, Lobachevsky 1834, Graeffe 1837,
  unverified).
- **LM-P10** **The trapdoor root-finder (the machine stops itself).** *Fills:* the bench machine of
  P11, but the pin is a hole in the table the size of the pen's nib. *Moves:* crank spinning, knob
  creeping; at 0.575 the nib drops into the hole with a clunk and jams the machine; the knob dial
  reads the modulus and the crank dial the angle (91.8°; the mirror one at 268.2° on the next
  try). Enlarge the hole and it stops earlier, with a worse reading. *Proves:* "turn until it
  passes the pin" as an algorithm that halts itself; the hole's size is the precision, the same
  trade as LM-P5. (A variant of P11 that adds halting and precision.)
- **LM-P11** **Kempe's signature test.** *Fills:* a Kempe linkage (dozens of rods) signing a word
  in one half; our forward-only chain trying to trace the same word in the other; each region of
  the ink shaded by its count (P48's region map). *Moves:* Kempe's pen signs anything. Ours copies
  letters whose loops run anticlockwise; on a letter written clockwise round its bowl, that
  region would need count −1, and the chain cannot: it either goes round the other way or adds
  an enclosing loop. *Proves:* forward-only machines can't wind backwards anywhere, because a
  region's count is a number of solutions; the restriction is the theorem in another coat. (Kempe
  1876, Kapovich–Millson 2002 repair, Thurston gloss: unverified.)
- **LM-P12** **The machine's hand-motion matrix.** *Fills:* a small circle traced by the hand at
  the input point; beside it the pen's small path; the 2×2 matrix of the machine there. *Moves:*
  at z = 0.3 + 0.4i the hand's circle becomes a pen circle turned and scaled, the matrix
  [[1.537, −2.232], [2.232, 1.537]], determinant 7.343 = |p'|^2 (§6); move to a critical point and
  the pen circle shrinks to a stall (the cusp of P39: the pen stops while the crank turns); never
  a mirror image. *Proves:* the machine's local matrix is always a rotation-scaling
  [[a, −b], [b, a]] with det a^2 + b^2 ≥ 0, which the viewer can check from linear algebra; so a
  crossing can only add a loop (D10 in matrix form); cusps are the machine's singular
  configurations, as in robot arms.
- **LM-P13** **Toddler crank.** *Fills:* the machine at R = 1.45 with a crank handle and a running
  counter. *Moves:* a hand cranks jerkily, backwards and forwards; the counter wanders between
  −0.2 and 4.36 and ends on 4 exactly; then a full lap backwards: −4 (§12). *Proves:* the count
  depends on the path, not on speed or stops; its sign is the crank's direction. A drawing has no
  time, so it cannot show this; the machine can.
- **LM-P14** **Wilkinson's 20-gear machine.** *Fills:* a 21-arm chain for (z − 1)(z − 2)...(z − 20),
  absurd arm lengths (largest coefficient 1.38 × 10^19) faked to scale; the staircase with steps
  of one at 1, 2, ..., 20. *Moves:* make the z^19 arm (length 210) longer by 2^{−23} ≈ 1.2 × 10^{−7}
  (on a 210 m arm, 0.12 µm, roughly 1/600 of a hair at ~70 µm). Roots 10-19 burst into five
  pairs, 10.095 ± 0.644i, 11.794 ± 1.652i, 13.992 ± 2.519i, 16.731 ± 2.813i, 19.502 ± 1.940i; real roots
  at 8.007, 8.917, 20.847; the staircase now steps 1 at 1-9, then by 2 at 10.12, 11.91, 14.22,
  16.97, 19.60, then 1 at 20.85, and still ends on 20 (§10). *Proves:* LM-D3 in one shot: the
  total is untouchable, the places are not. Wilkinson's example dates from about 1959-63
  (unverified).

## W. Ways of seeing (7)

- **LM-W1** Winding is whole because gear ratios are whole: the curve closes after one lap only if
  every gear turns a whole number of times (LM-P4).
- **LM-W2** Continuity = rigidity: every part is bolted to the knob except the counter's sleeve at
  the pin, which is the one joint that can lose its grip (LM-P7).
- **LM-W3** Roots = assembly modes: the n ways to set the input so the pen sits on the pin (LM-P6).
- **LM-W4** Degree = the reduction ratio when back-driven = the fastest gear's ratio driven
  forwards.
- **LM-W5** The knob and the crank are one complex handle s = ln R + it; arm k is that handle
  geared k:1 (a log spiral turns rotation into scale) (LM-P1, LM-P3).
- **LM-W6** The leash lemma is a tolerance spec: any error smaller than the distance to the pin is
  harmless (LM-P5).
- **LM-W7** A cusp is a kinematic singularity: the pen stalls while the input still moves;
  |p'|^2, the machine's determinant, is zero there (LM-P12).

## M. The math (named results and worked numbers)

- **LM-M1** a_k R^k e^{ikt} = a_k e^{k(ln R + it)}; log spiral r = e^{bθ}: turning by φ scales by
  e^{bφ}. (Callback: e^{rt} with complex r.)
- **LM-M2** Tolerance: if the pen's error is below m(R) = min over the lap of |p|, the count is
  right. A: m(0.3) = 0.73, m(3) = 215; uncertain fractions of the knob 0.3-3: 0.3% (ε = 0.01), 1.6%
  (0.05), 3.2% (0.1), 7.9% (0.25). Leash margins 8.68× at R = 3 and 3.67× at R = 0.3 (§4).
- **LM-M3** Slipped gear (mean motion): with independent speeds, a winning arm sets the average
  turning; otherwise for three arms of lengths forming a triangle, average = Σ ω_k α_k / π, where α_k
  is the triangle's angle opposite arm k (matches simulation to ≤ 0.011 on A with ω = 5.0618; §3).
  An angle-weighted average of gear speeds. For the person or a coda; the viewer gets only "it
  becomes a ramp". Lagrange's mean-motion problem; Bohl, Weyl, Jessen–Tornehave (all
  unverified).
- **LM-M4** Local matrix of the machine = [[a, −b], [b, a]], det = a^2 + b^2 = |p'|^2 ≥ 0 (A at 0.3 +
  0.4i: 7.343; at critical points 0, −1.063, 0.531 ± 0.920i: 0) (§6).
- **LM-M5** Two-arm sub-machine a_j z^j + a_k z^k has its nonzero zeros on radius (|a_j|/|a_k|)^{1/(k−j)},
  the arm-race corner (A: 0.5774, 1.4422) (§7).
- **LM-M6** Graeffe: p(z)p(−z) = (−1)^n q(z^2), with q's roots the squares of p's; A after 7 squarings
  reads 0.5751, 1.4154, 1.5094 (pairs as geometric means; equal-modulus pairs are not split) (§7).
- **LM-M7** Planimeter: signed area of the drawing = π Σ k|a_k|^2 R^{2k} = area weighted by count
  (shoelace agrees to 9 digits at R = 1); divided by the biggest arm's circle it reads 0.146,
  2.56, 5.025 at R = 0.3, 1, 3 (close to the count only where one arm wins; exact for one arm)
  (§8). (Area version of M18.)
- **LM-M8** Back-driving: far out z ≈ (w/a_n)^{1/n}, so one pen lap moves the input ≈ 1/n turn
  (0.199 measured at |w| = 1000; 5 laps → exactly 1); critical values 1, 3.033, −0.016 ± 1.760i (§5).
- **LM-M9** Size and speed at R = 3, 10 cm constant arm, 1 crank turn per second: z^2 arm 2.70 m,
  34 m/s; z^5 arm 24.3 m, tip 763 m/s about its pivot (Mach 2.23, 2,445 g); pen 729-797 m/s;
  subsonic only if a lap takes longer than 2.23 s (speed of sound taken as 343 m/s) (§9).
- **LM-M10** Wilkinson numbers as in LM-P14 (§10, mpmath at 60 digits; the famous pair 16.73 ±
  2.81i agrees with the literature as remembered).
- **LM-M11** Rational slip 61/12: 12-lap counts 0 → 24 → 61, every value within 0.000 of an integer,
  steps of 2 (real coefficients still pair them), never decreasing; per lap 0.50, 1.17, 1.67 at
  R = 0.565, 0.58, 0.595 vs the triangle formula 0.53, 1.17, 1.68 (§14).

## C. Cases (7)

| # | Case | What it adds |
|---|---|---|
| LM-C1 | A with the top gear at 5.0618 (irrational) | the staircase melts into ramps inside the amber rings; plateau 4 vanishes |
| LM-C2 | A with a 61:12 top gear | closes after 12 laps; a degree-61 polynomial in disguise; fine staircase 0 → 61 |
| LM-C3 | A's chain reversed (z^5 arm at the base) | elbows turn −3 and −2 relative to their parents, the pen is identical, count identical: a backward elbow is not a backward arm |
| LM-C4 | A in power order | elbow ratios 2 and 3 = exponent gaps; a full chain has every elbow at 1 |
| LM-C5 | Wilkinson (z − 1)...(z − 20), z^19 coefficient −210 nudged by 2^{−23} | single steps turn into double steps; the total 20 survives |
| LM-C6 | A at R = 1.45, cranked jerkily / backwards | net 4 whatever the speed; −4 backwards |
| LM-C7 | 1 + 3z^2 and 3z^2 + z^5 (A's sub-machines) | their zeros sit on the corners 0.577 and 1.442 |

## X. Connections

- **LM-X1** **Kempe's universality** (1876) and its repair by Kapovich and Millson (2002); Abbott's
  2008 thesis on making it efficient; "a linkage that signs your name" (Thurston?): Kempe's proof
  writes the curve with cosines of sums of angles, i.e. as sums of turning rods: a spirograph
  inside every Kempe linkage. (All unverified.)
- **LM-X2** **Pantographs and copiers**: Sylvester's plagiograph (skew pantograph, 1875,
  unverified) copies a figure turned and scaled by a fixed complex number: the "times a_k" box;
  Kempe's parallelogram "additor" is tip-to-tail addition in bars.
- **LM-X3** **Robot arms**: SCARA-style belt drives carry absolute angles up a chain (LM-P2);
  singular configurations where the Jacobian loses rank = the drawing's cusps; the Jacobian of a
  complex map is |p'|^2, never negative.
- **LM-X4** **Car differential** = angle adder; a tree of them sums factor angles (LM-P8).
- **LM-X5** **Lagrange's mean-motion problem** in celestial mechanics: does the angle of a sum of
  rotating terms with incommensurate speeds have a long-run average speed? A dominant term wins
  (our leash lemma); otherwise Bohl, Weyl, Jessen–Tornehave (unverified). The planets' version of
  LM-P4.
- **LM-X6** **Graeffe–Dandelin–Lobachevsky root squaring**, the hand computer's way to read root
  sizes; the arm race made exact (LM-P9) (dates unverified).
- **LM-X7** **Slide rule A/B (squares) and K (cubes) scales**: the radius knob already on every
  engineer's desk (check on a real rule).
- **LM-X8** **Amsler's polar planimeter** (1854, unverified): a wheel that reads count-weighted area
  from the outline (LM-M7).
- **LM-X9** **Lill's method** (1867, unverified): coefficients laid out as a turtle path turning 90°
  at each step is our arm chain frozen at z = −i, rotated by i^n (endpoint 1 − 2i for A both ways,
  §11); a shot at θ = arctan(−x) that turns 90° at every line lands on the end exactly when x is a
  root (A's −1.5094: θ = 0.9857 rad, misses by 1.7 × 10^{−14}, §11). A graphical machine for real
  roots.
- **LM-X10** **Antikythera mechanism** (c. 2nd-1st century BC, unverified): gear trains computing
  epicycles, including a pin-and-slot for the Moon's varying speed (that part is not a polynomial
  arm).
- **LM-X11** **Mechanical fire-control computers** (WWII era): ball-and-disc integrators,
  similar-triangle multipliers (unverified details); the slider-multiplier is LM-P1's fan in
  steel.
- **LM-X12** **Steam engine dead centre and flywheel** (LM-P7).
- **LM-X13** **Numerical analysis**: Wilkinson's polynomial and ill-conditioning (LM-P14).

## H. Things to hear

- **LM-H1** ★ **Harmonic vs inharmonic.** The exact machine's arms are a harmonic chord (H1); the
  slipped gear is a bell, inharmonic and never repeating, its chord drifting. "A polynomial is a
  harmonic chord; a bell can't count." The 61:12 gear: a chord that repeats only every 12 laps,
  a slow rolling beat.
- **LM-H2** **The needle's shriek.** Pitch follows the counter rod's angular speed: a rising whine
  as the knob nears a root radius, a scream at the dead centre, then a drop (H9 heard as
  machinery).
- **LM-H3** **Trapdoor clunk** and the machine winding down when the nib drops in (LM-P10).
- **LM-H4** **Back-drive ratchet**: one click per pen lap, one bell per crank return: four clicks,
  then a bell on the fifth (5:1 by ear).
- **LM-H5** **Sonic boom gag** as the z^5 tip passes Mach 1 at R = 3 (LM-Q8), then a calm "so we
  shrink the drawing".
- **LM-H6** **Spinners and rockers**: in the differential tree, inside roots' shafts whirr
  steadily, outside roots' shafts tick back and forth.

## T. Transitions

- **LM-T1** **Fan → chain**: the fan's vertices z^k are each picked up by a copier set to a_k (fixed
  scale and turn) and slide tip to tail into P1's chain; the fan fades to a ghost behind.
- **LM-T2** **Shop toy → belt tower**: the ring's teeth become the base gear, the wheel becomes the
  first elbow pulley, belts climb the chain (a mechanical version of T1).
- **LM-T3** **Exact gear → slipped gear**: one tooth is filed off the 60:12 pair on screen; the drawing
  starts to precess and the staircase's risers lean into ramps; refit the tooth and they snap
  upright.
- **LM-T4** **Crank → pen (back-drive)**: the hand lets go of the crank and grabs the pen; the motion
  arrows on every part reverse.
- **LM-T5** **Arm race → Graeffe**: the log axis doubles in width with each squaring, corners
  sharpen, amber gaps shrink to slivers.
- **LM-T6** **Thin pen → fat pen**: the stroke thickens; grey bands bleed onto the staircase; thin it
  again and they shrink onto the root radii.
- **LM-T7** **Knob → slide rule**: the knob's dial unrolls into a cursor sliding over scales D, A, K,
  "R^5".

## E. Endings

- **LM-E1** **The spec sheet.** The theorem as an engineering datasheet beside the machine:
  "fastest gear ratio n; all gears forward; any slop under the near-miss distance: exactly n
  contact settings, guaranteed". The ledger (E1 of the map) in machinist's language.
- **LM-E2** **Five ways to assemble it.** Grab the pen, drag it to the pin five times from five
  settings; each time the machine folds itself into a different shape with the pen on the pin;
  five shapes, five roots, held together like a stop-motion strip.
- **LM-E3** **The theorem lives in the teeth.** Coda: the slipped gear's ramp; refit the right gear
  and the ramp snaps back into 0, 2, 4, 5. "Whole teeth, whole loops."
- **LM-E4** **Kempe signs, ours counts.** Kempe's linkage signs the video's name; our chain tries,
  fails on a clockwise bowl, and draws its five loops instead: "this machine can't write
  everything, and what it can't write is the theorem".
- **LM-E5** **Find all five without searching.** Graeffe squares the machine seven times; the arm
  race reads 0.5751, 1.4154, 1.5094; five pins drop at those radii (angles from the crank dial).

## B. Where the look breaks (machines)

- **LM-B1** **Rigid bars can't stretch.** The fan (LM-P1) needs sliding joints. With only pins and
  bars, the knob needs a whole Kempe-type linkage that takes the point z in and puts p(z) out;
  then the knob is free (move the input point outward). The shop toy lacks the knob because it
  lacks that box, not because knobs are impossible. (Sharper than B1/B19.)
- **LM-B2** **A backward elbow is not a backward arm.** Reorder the chain (LM-C3) and elbows spin
  backwards relative to their parents while every arm still turns forward absolutely: still a
  polynomial, same count. What breaks the theorem (P69, B2) is an absolute backward turn. Say it
  if any reordering appears (B23's sorting).
- **LM-B3** **Ratios must be exact.** Belts and friction drives slip; any non-integer ratio leaves the
  curve open and the count slides (LM-P4). Toothed gears (or toothed belts) keep exact ratios; a
  rational slip quietly turns the machine into a bigger polynomial with more laps.
- **LM-B4** **The counter can't follow near a root.** A real needle has inertia; it cannot whip at
  7577 rad per unit t; near each root radius a physical counter would skip or snap. Outside the
  fat-pen bands it is fine; inside them the idealised machine is the only honest one.
- **LM-B5** **Speed, not only size.** Beyond P70/B13's 100,000-fold growth: at R = 3 the top arm's tip
  goes supersonic and pulls ~2,400 g with a 10 cm base and one turn a second. Real machines would
  slow the crank or shrink the drawing; the video shrinks (honest, since scaling keeps the count).
- **LM-B6** **Lift the pen and the loop slips off.** The pin catches loops only because the pen stays
  on the paper; a pen free in 3D could hop over the pin (in space a loop needs a pole to wrap,
  not a point). The plane is part of the machine (D13 from the machinist's side).
- **LM-B7** **The knob must turn slowly.** A knob turned while the crank spins draws a spiral, not a
  stack of closed laps (B22 for the harmonograph): read the count on laps with the knob still, or
  turn it many laps per step. The idealised sweep is "quasi-static".

## K. Crossings (machine motion on a map shape)

- **LM-K1** **LM-P4's slipped gear on Q5 + P4/P5 (knob sweep and staircase).** Q5 asks "can the count
  go 0, 0.5, 1 smoothly?" and answers no because the loop ends where it started. Fit the slipped
  gear and the answer becomes *yes*: 0 → 0.79 → 1.00 → 1.17 → 1.50 → 2 across 0.56-0.60. Refit the
  true gear and it snaps back to 0 | 2. Shows: Q5's fact has a hidden condition, whole speeds.
  Proves: closure (integer exponents) is what quantises the count, so the theorem is specifically
  about polynomials (pairs with P65's e^z, which fails at the other end: no last gear).
- **LM-K2** **LM-P5's fat pen on P8 (near-miss meter) and P27 (dog on a leash).** The near-miss
  strip becomes a tolerance budget: draw ε as a horizontal line across P8's strip; wherever the
  meter dips below it, a grey band drops onto the staircase. At R = 3 the leash (≤ 28) is 215 short
  of the post: the machine could be 215 units sloppy and still say 5. Proves: the leash lemma and
  a machinist's tolerance are the same inequality; roots hide exactly where the budget runs out.
- **LM-K3** **LM-P6's back-drive on P59 (the swap) and P54 (inverse spirograph).** Hand on the pen:
  circling the pin moves the input round one root (P54's level curves, now dragged); circling the
  critical value w = 1 swaps two settings (P59's swap, done to A rather than z^2 − c); circling far
  out advances the crank a fifth (the reduction gear). Proves: three hand motions, three facts:
  simple zeros, branch points, degree.
- **LM-K4** **LM-P9's sub-machines on P29 (arm race) and D5 (root sizes by eye).** Each corner of the
  arm race is the radius where a two-arm sub-machine's pen hits the pin (0.5774, 1.4422); Graeffe
  squaring turns D5's guesses (0.577 vs 0.575, 1.442 vs 1.415/1.509) into exact readings after
  about 7 squarings. Proves: "zeros hide where arms are neck and neck" sharpened into a method.
- **LM-K5** **LM-P1's fan on P46 (zoom-out equivalence) and P77 (circles in z, lines in s).** Dragging
  the fan's input point outward along a ray is sliding up P77's vertical line; the fan's log
  spiral is the image of a line in s; P46's "the knob is a zoom" is the fan's self-similarity
  (each triangle is the last, scaled). Proves: one picture holds the crank, the knob and the
  zoom.
- **LM-K6** **LM-P8's differential tree on P42 (factor ropes) and E20 (product machine).** The ropes
  get hardware: rocking vs spinning shafts feed differentials; E20's morph from three sum arms to
  five factor arms ends with the factor arms' angles summed under the table. Proves: the argument
  principle (after the theorem) as a gearbox you could build.

## Lens moves (how each item was found)

- **Opposite of the obvious**: hand on the pen, not the crank (LM-P6); exact gears made inexact
  (LM-P4); a fat pen instead of a thin one (LM-P5); a chain that cannot write instead of one that
  can (LM-P11).
- **Another scale**: supersonic arms (LM-M9); atom-scale tolerances (LM-P14); car parts (LM-P8).
- **Another dimension**: the stacked layers and belts (LM-P2); the pen lifted into 3D (LM-B6).
- **Run backwards**: back-driving (LM-P6); the crank reversed (LM-P13).

## Unverified (for the archivist)

Kempe 1876; Kapovich–Millson 2002; Abbott 2008; Thurston "signs your name"; Sylvester's plagiograph
1875; Lagrange's mean-motion problem and Bohl, Weyl, Jessen–Tornehave; Dandelin 1826, Lobachevsky
1834, Graeffe 1837; Wilkinson about 1959-63; Amsler 1854; Lill 1867; Antikythera dating and
pin-and-slot; WWII fire-control mechanisms; slide-rule A/K scales (standard, but check a real
rule). The maths and numbers attached to each are checked in `round2/linkages_checks.py`; the
history is not.
