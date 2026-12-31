# Simulated viewer: the 21 paths

I know intro ODEs (e^(rt), characteristic equations, Euler), intro linear algebra (vectors,
matrices, eigenvectors, det(A − λI)), complex numbers as arrows (tip to tail, multiplying rotates
and scales, e^(iθ), z^k turns k times as fast), polynomials and roots (x^2 + 1, the quadratic
formula, long division), and intro signals (harmonics, Fourier series, Nyquist, aliasing). I do
not know winding number, argument principle, Rouché, Liouville, continuity proofs, topology,
local linearisation of complex functions, companion matrices.

## Gaps nearly every path shares

These three steps carry the proof. A path that skips one leaves me taking the theorem on trust,
however good the pictures are.

1. **"The count can change only when the pen passes through the pin."** I need the reason in
   picture form: the count is a whole number, the drawing slides smoothly as R turns, so the
   count cannot jump unless the curve sweeps over the pin. The rubber band and nail (P19), the
   needle (P14) and the tripwire (P17) give this. Paths that only name the count and then assert
   the rule leave a hole right at the hinge.
2. **"Biggest arm wins" (0 on a tiny circle, n on a huge one).** I can see 243 dwarf 27 + 1, but
   *why* the small arms cannot drag the pen round the pin needs the leash, the wedge or the
   triangle inequality: one line and one picture. Several paths use it with no bridge, or say it
   "returns" when it was never introduced.
3. **"Count = number of zeros inside" / "exactly n".** Existence needs only 1 and 2. Counting
   needs either +1 per simple zero (the local rotate-and-stretch matrix, det = a^2 + b^2 > 0) or
   "divide it out and repeat" (factor theorem, which I know). Many paths count jumps to n, or say
   the zeros "live in the rings", without either. And if det > 0 is used, I also need one line
   that **the sign of det says whether a shape is flipped**. My course may only have taught det as
   area or as invertibility.

Smaller recurring ones:
- **The pin's note / pin's ear** (direction from pin to pen played as sound) shows up in weaves
  (S1, Sen-1, Sen-3) on paths that never build it.
- **"Four is the average, and nobody plays it."** Average pitch = count is asserted. It needs one
  line: pitch is how fast the needle turns, so the average over a lap is the turns per lap.
- **Argand's tiny spirograph / the crescent / "locally a mirror"** all need the expansion
  p(z0 + h) ≈ p(z0) + p'(z0)h (from the binomial expansion). Only A2, B3 and C7 list that bridge.
- **Pencil marks at 90°/270°, then 60°/180°/300° (Scales 2).** I would have to solve
  1 + 3h^2 = 0 and z^3 = −3 by angle. That is doable, but nobody shows me how.
- **Conjugate** (p(z̄) = conj p(z), z̄ as a backward arm). One line is fine. I know conjugates as
  mirror images.

## Path by path

**A1. Shop toy fails → shop toy counts in the c-plane.** Introduced well: winding (rubber band),
the leash (243 > 27 + 1), the fan of powers, the fold for double clicks. Used without
introduction: +1 per zero crossed (the count reaches n by counting jumps, but nothing says a jump
can't be +2 or −1); the hypotrochoid's backward arm (96/84 teeth giving −1 after 7 laps), stated,
not shown; a **negative power z^{−2}** as a backward arm (needs "1/z turns backwards"); and the
big one, **moving into "the plane of one coefficient"**: solving A = 0 for c, and why the answer
is "2 + loops". The 2 is really a pole subtracting, which I could only get if +1 per crossing had
been built and the small-circle −2 were shown first. There is room for the first sweep. The coda
has no room for its own new construction. **Fall off:** the c-plane coda: "why does solving for
the middle coefficient give a curve whose loops plus 2 count A's zeros?" **6**

**A2. Two drawings → every crossing is +multiplicity; spot the impostor.** Introduced well: the
needle tally, the fan, the leash ends, "turns add, there-and-back adds nothing", the binomial
expansion for p'(z0), multiplying by a + bi as a 2×2 matrix. Used without introduction: det sign
= orientation (only det = a^2 + b^2 is written); solving 1 + 3h^2 = 0 and z^3 = −3 for the dial
marks; "multiplicity" (carded, but the double zero's picture comes late); the mirror arm z̄ as a
gear; IVT (I half-know it). This one teaches the most, and it is the densest: Sc2, Sc5, Sc1 + W3
and the converse all land in one video. **Fall off:** the frozen first chime, where two slivers
become two tiny anticlockwise loops *because* det = 12.56 > 0. Three new moves in one beat. **6**

**A3. Venus → arm lengths cage the zeros.** Introduced well: winding by the turning astronomer,
the wedge lemma with tangent lines, logs as a ruler, the triangle inequality, the arm race chart.
Used without introduction: **the pin's note** (S1's chord, "four is the average"); the **bot's lap
sampling and "3,778 samples"** (F4 assumes I know a computer counts by sampling a lap and needs
more samples near a zero); Cauchy's bound (fine as a gag); count = zeros inside, so the zeros
"live in the rings". The cage rattle itself follows cleanly from the lemma. Three sideshows,
each needing its own unbuilt idea. **Fall off:** S1/F4, where sound and sample counts arrive from
nowhere in a path about lengths. **6**

**A4. Clock → your ODE's roots and every matrix's eigenvalue.** Introduced well: winding (third
hand + tally), the spring polynomial (my course), product of roots = 1 (my quadratic), cos θ =
(e^{iθ} + e^{−iθ})/2, the eigenvector definition, te^{−t} as a double count. Used without
introduction: +1 per crossing (exactly n); **the 5×5 matrix's construction** (why put A's arms
negated in the bottom row?); and the direction of the last claim. "Every matrix has an
eigenvalue" needs det(A − λI) to be a degree-n polynomial, while the column-of-powers scene shows
the *reverse* (this matrix's eigenvalues are A's roots). I'd mix them up. The 11-fold clock crash
is fun but needs z^11 = −a/b solved by angle. **Fall off:** the 5×5 matrix: why this matrix, and
which way the implication runs. **7**

**A5. Teacup → the fine print, word by word.** Introduced well: the lap gate (forward/backward
crossings), curls vs loops, the leash, Euler's cos for the flattened rig, x^2 + 1 on the real line.
Used without introduction: conjugate z̄ as a backward cup (one line needed); e^z as infinitely many
turntables (needs e^z's series, or at least "e^z = e^x e^{iy} never reaches 0"); "counted with
multiplicity" in the footnote; and the whole **S4 coda**: a per-lap count for a curve that never
closes (0 → 0.79 → 1.00 → 2), the ride's "chord" (sound never built here), and a 61 : 12 gear
"being a bigger polynomial" (substitution z = w^12). The fine-print game itself is followable
throughout. **Fall off:** S4's slipped gear and fractional count per lap. **7**

**A6. Singing pen → counting is sampling; degree is bandwidth.** The best fit to my signals
course: arm k = harmonic k, Fourier series beside the blueprint, the wagon wheel, Nyquist, 5 − 9 =
−4 that I can compute myself. Introduced well: tick/tock, the needle's sound, DC. Used without
introduction: **average pitch = count** ("four is the average, and nobody plays it"); the
**certified-sample effort map** (36 vs 3,778, with no safety rule stated); "an AC-coupled card
counts 2" (OK if shown); +1 per crossing. The leash is used for the ghost machine but never
bridged. **Fall off:** the amber-ring chord "whose average is the count". **6**

**A7. Hand on the pen → n settings pulled to n roots by y' = −y.** Introduced well: the rope
winding, the ratchet, the fan (far out z^5 wins, so pen laps backwards = 1/5 crank), y' = −y, the
2×2 rotation-scale matrix, shrinking keeps direction. Used without introduction: **why the straight
pull exists and converges** (that the crank can follow the pen, and doesn't run off); **why two
settings can't land on one simple zero** (needs the complex derivative as the local matrix; the
binomial bridge is missing); **stuck points / critical values** (p' = 0 for a complex machine);
and Sc4's input loop pinching into figure eights, which is monodromy and far past me. Lots of
mechanism that I would watch but couldn't explain. **Fall off:** F7: five ghosts pulled straight
in, each to its own root. **5**

**B1. Does i need a sibling? → the line hears one bit.** Introduced well: Cardano's rectangle,
x^2 + 1 and ±i by the quadratic formula, the tripwire drum bar before the name, the quarter turn,
z^k, divide out (M6, which I know), the fold p(z̄) = conj p(z), the mirror forcing a real root of
an odd quintic (clean!). Used without introduction: **why the count is 0 on tiny and n on huge
circles** (no leash or triangle-inequality bridge is listed); and **the parity claim**, "the real
line sees only odd or even". From p(3) > 0, p(−3) < 0 to "count is odd" needs the mirror
half-lap argument, and one beat of IVT doesn't give it. Few gaps, all on ground I nearly hold.
**Fall off:** "p(3) = 271, p(−3) = −215, so the count is odd". I can't see why yet. **7**

**B2. No formula → counting is a program that halts.** Introduced well: binary search as twenty
questions, the safety rule ("a step shorter than your distance can't jump the pin"), the ledger
count(parent) = sum of children. Used without introduction: **the arm race and leash** (F4 says
the chart "returns", but it was never built; "TAS 0 laps by the leash"); **counts add on joined
loops** (the shared-edge cancellation has no bridge); **Argand's tiny spirograph** in a leaf (needs
re-expanding p around z0); the bot opening book's lap-drawing. **Fall off:** the dive into a lit
leaf, "one arm turning once", with no expansion behind it. **5**

**B3. Who promised your courses? → every matrix has an eigenvalue.** Introduced well: e^{rt} and
its polynomial, det(A − λI) (so the final direction is right here), the rotation's ±i, the
binomial power rule for the local matrix, the eigenvector definition, the spring toy. Used without
introduction: **the count itself**. No tally, tripwire or band is listed, and "no short cards"
means winding is never named or built. Also unbuilt: the leash; det sign = orientation; why S
looks the way it does. Excellent payoff for me, missing its foundation. **Fall off:** at the first
knob sweep. What exactly is being counted, and why does it start at 0 and end at n? **6**

**B4. Hide a zero → the fine print assembled from failed cheats.** Introduced well: the rounds
(centre starts at 1, ×2 on a double zero, shrinking top arm), the wagon wheel, cos for the rig.
Used without introduction: the count (no lap gate or tripwire listed); **the leash lemma** ("returns
as a tool" in Fields 3, never built); **"z̄ is a mirror, the one thing a forward machine cannot do
locally"** (no local-linear picture); e^z truncations as arms (series); sampling/aliasing in the
middle of a hiding game. The level-editor quiz is a good check of what I learned. **Fall off:**
the crescent round's "locally a mirror", and the camera detour that leans on an unbuilt lemma.
**6**

**B5. Count a sealed box → n assembly modes.** Introduced well: the racing lap counter, the pin
walking home along the finish line (a real reason that crossings = loops), the region map, the
ratchet, y' = −y, "the machine is rigid, so the input follows the pen". Used without
introduction: the leash (why 0 tiny, n huge); **why each ghost lands on a different root** (local
invertibility at a simple zero, so the complex derivative); **stuck points** where two assemblies
meet. **Fall off:** Fields 7's pull, same as A7, though the opening half is clearer. **6**

**B6. Can you hear it? → the count is the average pitch.** Introduced well: the pin's ear,
Fourier from the blueprint, Euler, the slow ticks, the polyrhythm-to-chord speed-up. Used without
introduction: **average pitch = count** (power centroid 4.000); tremolo "index 0.5 / index 2"
(modulation jargon); **the metal detector's lassos and quadtree children**, which never appear
earlier in B6 (counts add, tiny loops round a root, a parent square); the leash; a 61 : 12 gear
"closing after 12". **Fall off:** Senses 3: "the quadtree children's notes add up to the
parent's". I've never seen a quadtree in this video. **5**

**B7. Venus at midnight → counting solid, finding fragile.** Introduced well: Venus, the wedge
with tangent lines, the triangle inequality, log scale as slope k, the arm race, M6 for the last
step, Wilkinson shown not asserted. Used without introduction: **count = zeros inside** (so the
rings "hold two and three"); **Scales 2's dial marks** (90°/270°, 60°/180°/300° from solving
by angle); the bot's lap drawing; 2^−23 as a "hair" (say "the last digit a computer keeps"). One
rule carries the whole path, which helps me a lot. **Fall off:** the pencil marks: where do 90°
and 270° come from? **7**

**C1. Build a rootless polynomial → the fine print is the cheat list.** Introduced well: rubber
band and nail before "winding number", arrows → chain, z^k → gear speeds, the wedge for the far
end, Euler's cos for the rig, the tripwire (inside Sen-2). Used without introduction: **the mirror
matrix [[1, 0], [0, −1]] and "a forward machine never mirrors locally"** (local linear behaviour is
never built); e^z's infinitely many arms (one line); "counted with multiplicity" in the footnote.
The quest is existence, so "exactly n" isn't owed. **Fall off:** the Crs-W3 line on the rig,
"locally a forward machine never mirrors". **7**

**C2. Find all five → Wilkinson's count survives.** Introduced well: the tripwire, the needle's
"turns add, there-and-back adds nothing", binary search, the checksum multiplying the gems back.
Used without introduction: the leash (why 0 and 5); **the trapdoor table** (LM-P10: what is it,
and why does it give angles only on circles round 0?); **Argand's tiny spirograph** (local
expansion) in the leaf dive; **the pin's note** for Sen-3's humming squares. **Fall off:** the
leaf dive, "a leaf can only read 0 or a whole number" from a tiny spirograph I was never shown how
to build. **6**

**C3. Two and a half loops? → two bits and a counter; Gauss's curves.** Introduced well: rubber
band and nail, the tripwire, ticks by ear, the passage through the pin, the four lamps as four
tripwires (I already know the whole program), "left or right, above or below" in place of Re and
Im. Used without introduction: **the leash** ("because the biggest arm wins" with no bridge);
**why the click stubs join into two curves** as the circle shrinks (one line: "every radius leaves
its stubs; stack them"); sampling "safe from 22" (one phrase). Few new ideas and each is built from
the previous one. **Fall off:** "the biggest arm wins", stated, not shown. **8**

**C4. Can the pen go backwards? → only for a slow camera; Nyquist; the shop toy.** Introduced
well: the dog on a leash, Venus's wedge with tangent lines (so the lemma is *shown*), the wagon
wheel, Nyquist and aliasing (my signals course), "a repeating lap is a stack of whole harmonics",
5 − 9 = −4 that I compute before the polygon shows it, and the shop toy's negative count predicted
from the same lemma. Used without introduction: **"every arm turns forwards, so the count only
climbs"**. Forward arms don't obviously force each step to be +1, and the real reason is the local
rotate-and-stretch matrix, never built; winding is "spoken, not carded" with no tally or band
named. **Fall off:** "so the count only climbs from 0 to n". **8**

**C5. Hide a zero (game) → e^z dodges one pin.** Introduced well: the racing lap counter, the
rounds, multiplying out (z − r_1)…(z − r_n) to show the hider picks the zeros, ×2 lives via the
sliver going round twice (plausible from "h^2 turns twice"). Used without introduction: **the arm
race's green/amber and the leash** behind the bot and the Price-is-Right bids; **the pin's note**
(Sen-1 is heard here, never built); e^z truncations as arms; Szegő (named only). **Fall off:** the
bot's "answers instantly in green, must draw a lap in amber". Green and amber of what? **6**

**C6. The lap as a chord → the count is the average pitch.** Introduced well: a spinning arrow's
shadow is a pure tone, whole harmonics built in miniature, the pin's ear, ticks before the name,
the tremolo failure as the reason for direction. Used without introduction: **why one clean note
means one arm beats all the others** (no leash); **average pitch = count**, which the coda shows
balancing numerically without the one-line reason; the slipped gear's ramp. I'd follow the ear,
but at the end I couldn't explain why the theorem holds. **Fall off:** "between winners it is a
chord whose average pitch is the count". **6**

**C7. Who promised n? → the gear train is your ODE's matrix; np.roots.** Introduced well: the
spring toy with the friction bet, Euler and cos, the binomial power rule for the local matrix, the
eigenvector definition, the ledger beside my course lines, the np.roots gag (which runs the
companion direction correctly). Used without introduction: **how the count is built** (only a
"winding number" card); the leash; **det sign = orientation**; **why S has bottom row (−1, 0, −3,
0, 0)**; and for "every square matrix has an eigenvalue", **det(A − λI) is a degree-n polynomial**
(B3 lists that bridge, C7 does not). **Fall off:** the jump from "the gear train is the ODE's
matrix" to "every square matrix has an eigenvalue". **7**

## Ranking for this viewer

1. C3 (8): fewest new ideas, each built from the last; the stunt reuses the tripwire I already know.
2. C4 (8): the lemma is shown, and the stunt lands on my own signals course.
3. B1 (7): starts from x^2 + 1 and the quadratic formula, and ends with M6, which I know.
4. C1 (7): the band before the name; existence only, so nothing big is owed.
5. A5 (7): the lap gate and the fine-print game are fully followable, until the S4 coda.

Also 7: A4, B7, C7. Their payoffs are strong for me, but each skips one construction (the 5×5
matrix's reason and direction; the dial marks; det(A − λI)). Lowest: A7, B2, B6 (5), which lean on
local behaviour, quadtrees or lassos that are never built.

The cheapest fix across the board is to give every path the leash bridge, the band/needle reason
for "changes only at the pin", and, where exactly n is claimed, either M6 or det = a^2 + b^2 with
the line "positive det means no flip".

SCORES: A1=6, A2=6, A3=6, A4=7, A5=7, A6=6, A7=5, B1=7, B2=5, B3=6, B4=6, B5=6, B6=5, B7=7, C1=7, C2=6, C3=8, C4=8, C5=6, C6=6, C7=7
