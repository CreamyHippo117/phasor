# Round two: roots in motion (sub-lens of the dynamicist), ids RM-

Lens: coefficients as knobs, roots as particles. The map already holds the seeds of this lens:
P58 (x^2 + c collision), P59 / M16 (z^2 − e^{iφ} swap), P60 (roots born from z^5 by `blend`),
P46 (the radius knob as a zoom), K3 (q → A merges risers), W30 (homotopy continuation), X5 (root
locus, one line), D23, P63 (a c-plane whose border is a spirograph), K10 (moving pin = Nyquist).
Everything below is new to the map or turns one of those seeds into a different picture or claim.
Numbers marked ✓ are printed by `round2/roots_motion_checks.py` (section number in brackets).

**Two warnings before the ideas.**
1. **2swap has already made the monodromy video.** His *Quintic* project (part titles
   "Quadratics are Multi-Valued", "Cubics have Commutators", see `text_on_screen.md` S2) is roots
   braiding as coefficients loop, ending at "no quintic formula". 3Blue1Brown's 2022
   roots-and-coefficients scenes (G1) are the two-plane drag. Anything here about braids or dragging
   roots must be a *callback* or a short aside, not a core segment, or this video retells the
   person's favourite creator's video. What those videos do **not** have is the spirograph: the cage,
   the snag when a root crosses the circle, and the shop-toy curve in the coefficient plane. Those
   are the parts worth keeping.
2. **Introduce, then use.** Root motion needs the two-plane picture (P6) first, with the roots
   already found. So almost everything here lives *after* the theorem (as P42 does), or is an
   aside that does not carry the proof. The one exception that strengthens the proof itself is the
   **cage** (RM-P1, RM-D2), because it is the leash lemma (D4) seen from the roots' side.

### Names used below

- **F_c** = z^5 + c·z^2 + 1, the hero's family; A = F_3.
- **Twist knob**: c = 3e^{iφ}, φ from 0 to 2π. Every arm keeps its length (1, 3R^2, R^5); only the
  z^2 arm's starting angle turns. (A gear re-meshed one tooth at a time.)
- **Gain knob**: c = K, real. K = 0 is z^5 + 1 (the starburst, P37); K = 3 is A.
- **Braid cubic**: z^3 − 3z + c (collisions at c = 2, double root at z = 1, and c = −2, double root
  at z = −1; RM-C3).

---

## Q. Opening questions (new)

- **RM-Q1** "Turn one gear's starting angle round once. No arm changes length. Do the five roots end
  where they started?" (No: the pair swaps and the trio rotates a third; they come home only after
  **six** laps ✓[2].) Answerable by prediction from the arm race, which is the fun.
- **RM-Q2** "Two knobs: the radius, or one coefficient. Which one finds the roots?" (Both: the count
  changes when a root and the circle meet, whichever of them moves.)
- **RM-Q3** "With the radius knob the count only climbs. Turn a *coefficient* instead: can the count
  go down?" (Yes. At R = 1.2, turning K from 0 to 3 takes it 5 → 4 at K = 1.034 → 2 at K = 1.769;
  at R = 0.8 it goes 0 → 2 at K = 1.270 ✓[13]. Roots can walk out of a fixed circle; a growing circle
  can only take roots in.) A clean twist on Q28.
- **RM-Q4** "Start from z^5 + 1: five roots sitting exactly on the unit circle, the pen through the
  pin five times a lap. Turn up the z^2 gear a hair. Which roots step in, which step out?" (Two in,
  three out ✓[5]; the arm race says so before the knob moves.)
- **RM-Q5** "I'll rattle the coefficients' angles as wildly as you like but never change an arm's
  length. Can a root escape?" (Not past the cage walls; RM-P1.)
- **RM-Q6** "Name the roots: number one, two, three. Can you keep the names while a knob turns?"
  (Not round a loop: monodromy. The reason the roots have no formula; RM-X2.)
- **RM-Q7** "Grab a root and drag it. What does the machine do?" (Every arm changes at once; the
  drawing snags the pin the instant the root crosses the circle.)
- **RM-Q8** "Five roots are five particles. Do they have a centre of mass, and does it move?"
  (A's sum is 0 and stays 0 under any z^2 or constant knob, because there is no z^4 arm ✓[2].)
- **RM-Q9** "An engineer turns a gain knob and watches roots crawl (root locus). A child turns a
  radius knob and watches a pen loop. Same event?" (Yes; RM-K1.)
- **RM-Q10** Run it backwards: "Here are five roots flying together into a perfect ring. Which
  polynomial is that, and what knob did I turn?" (The film of K: 3 → 0, landing on z^5 + 1.)

## D. Destinations (new)

- **RM-D1** **Two times, one event.** The count is "roots inside the circle". It changes when a root
  and the circle meet, whether the circle grows (radius knob) or the root walks (coefficient knob).
  The radius knob is a one-way ratchet (count only climbs); a coefficient knob is not (RM-Q3). This
  is the toy-versus-Nyquist sameness of D24 and K10 made into a 2-knob map (RM-P4).
- **RM-D2** ★ **Lengths cage the roots; angles only rattle them.** The leash lemma uses only arm
  *lengths*, so twisting any arm's angle cannot move a root across a winning window. A's roots live
  in two cages, 0.5611 ≤ |z| ≤ 0.5992 (two) and 1.3480 ≤ |z| ≤ 1.5094 (three), for **every** twist
  ✓[2], exactly the amber rings of P29. In a green window (R = 1.0, R = 2.0) the count is immune to
  every twist; in an amber ring it flickers (R = 1.45: 3 or 4) ✓[2]. The walls are touched only when
  the arms fold flat onto one line (c = −3: real roots −0.5611, 0.5992, 1.3480) ✓[15], the same
  "arms close into a line" event as P27's tight 1.509. This strengthens the proof's own lemma.
- **RM-D3** **Roots braid, so they can't be named.** Driving a coefficient round a loop returns the
  same polynomial with its roots permuted. For the twist knob the permutation is (pair swap)(trio
  3-cycle), home after lcm(2, 3) = 6 laps ✓[2], and 2 and 3 are the lengths of the two edges of
  Newton's roof (P29). Round single collisions every loop is a swap; the five collisions of F_c
  generate all 120 shuffles ✓[4]. For the person: this is Arnold's topological reason there is no
  quintic formula (and 2swap's video; warning 1).
- **RM-D4** **The theorem says every machine has strings.** Pick any five points; multiplying out
  (z − r_1)...(z − r_5) builds a machine (Vieta). The fundamental theorem is the converse: *every*
  machine is built this way, so dragging roots reaches every polynomial. "Roots → arms" is easy
  algebra; "arms → roots" is the theorem.
- **RM-D5** **Vieta's formulas are conservation laws.** Under any knob that leaves a_4 and a_0 alone,
  the roots' centre of mass stays at −a_4/(5a_5) = 0 and their product stays −a_0/a_5 = −1, so their
  log-radii always sum to zero ✓[1][2]: a seesaw that never tips (RM-P10).

## P. Central pictures (fills / moves / proves), new

- **RM-P1** ★ **The cage rattle.** Fills: the z-plane with A's five roots as gems, the two amber
  annuli of P29 drawn as faint glass rings (0.561-0.599, 1.348-1.509), green space between; small
  spirograph at R = 1.0 in the corner / moves: the twist knob turns; gems skate round inside their
  rings, pressing the walls exactly when the z^2 arm points straight back (φ = π); the corner
  drawing wobbles wildly and its count never leaves 2; then put the circle at R = 1.45 (inside the
  outer cage) and the count flickers 3 ↔ 4 as gems skate across it ✓[2] / proves: the leash lemma
  only reads lengths; roots are trapped in the annuli the arm race predicted, and the count changes
  only where a root can reach the circle.
- **RM-P2** **Six laps home.** Fills: the z-plane, five gems with comet trails, a lap counter for
  the twist knob / moves: lap 1: the inner pair trade places, the outer trio each move one seat
  anticlockwise; laps 2-6 the trails close into two curves: the inner one goes round the origin
  *clockwise* once in 2 laps, the outer one *anticlockwise* once in 3 laps ✓[2] (each inner root
  turns −3 times in 6 laps, each outer +2) / proves: a loop of the knob shuffles roots; the shuffle
  is read off the arm race (inner roots ≈ (−1/c)^{1/2}, outer ≈ (−c)^{1/3}: guesses 0.577 and 1.442,
  true 0.575, 1.415/1.509 ✓[1]); same machine at every lap end, different labels.
- **RM-P3** **The braid tower (P12's twin).** Fills: 3D, the z-plane as floor, the knob angle φ
  rising, each root a glowing strand; a translucent vertical cylinder |z| = R / moves: strands rise
  and twist (two plaited round each other inside, three spiralling outside); the cylinder's radius
  slides; where a strand pierces the cylinder, a bead / proves: count at (R, φ) = strands inside the
  cylinder at that height; it changes only at a piercing. P12 is the pen's tube pierced by the pin;
  this is the circle's cylinder pierced by roots: one event, two towers (RM-T1).
- **RM-P4** **The knob plane (two times on one map).** Fills: a chart, R across (log), the gain K up
  (0 to 3), each point tinted by the count of roots of F_K inside |z| = R; borders are the curves
  R = |root(K)| / moves: a cursor moving right is the radius knob (always climbs); moving up is the
  gain knob (crosses borders either way: at R = 1.2 it drops 5 → 4 → 2) ✓[13]; any path, closed,
  returns its count / proves: a count change is a border crossing, whoever moves; the staircase
  (P5) is one horizontal slice of this map.
- **RM-P5** **Spaghetti chart (root sizes vs a knob).** Fills: x = gain K, y = log |root|, five
  strands from a single point at height 1 (z^5 + 1) fanning to 0.575 (two, one doubled strand),
  1.415 (doubled), 1.509; a horizontal line at height R / moves: the line slides (radius knob) or a
  vertical cursor slides (gain knob); count = strands below the line; then switch on 0.4i (q) and
  every doubled strand splits into two, so double clicks become single ✓[12] / proves: a jump of two
  is two strands drawn on top of each other (conjugate pairs share a modulus), a jump of one is a
  strand alone; the single outer strand stays above the outer pair for all K > 0 ✓[13].
- **RM-P6** ★ **The starburst splits.** Fills: two planes: left z^5 + 1's roots on the unit circle
  (dashed), right its drawing through the pin five times per lap (P37) / moves: the z^2 gear grows
  from 0; the gem at 180° and the pair at 36°/324° step out, the pair at 108°/252° steps in (radial
  speeds +0.200, +0.062, −0.162 at K = 0 ✓[5]); on the right the five pin-passages peel off at once:
  two curls swallow the pin, three let go; count at R = 1 is 2 for every K > 0 ✓[5]; at K = 3 it is
  A / proves: the hero is the starburst with one gear turned; "which way does each root go" is
  answered by which arm wins near R = 1. A strong way *into* A (T-route from P37).
- **RM-P7** **Puppet strings (drag a root).** Fills: three panels: roots plane (gems as handles),
  the arms (coefficients as bars or as the chain), the spirograph / moves: a hand drags one gem
  outward across the circle |z| = R; every arm swings and resizes at once (Vieta), and the drawing
  snags the pin on the frame the gem touches the circle; drag a mirrored pair together and the
  arms stay real (no phase), drag one alone and they take on angles / proves: roots → arms is
  multiplication; the snag is the root on the circle; real arms ⇔ mirrored roots. FLAG: 3b1b's
  two-plane drag (G1) does the first two panels; the third panel is ours.
- **RM-P8** **The coefficient's-eye view (the shop toy comes back).** Fills: the c-plane, a pin at
  c = 3 (A's own coefficient), and the curve b_R(t) = −(R^3e^{3it} + R^{−2}e^{−2it}): two arms
  turning *opposite* ways, the shop toy's shape (P69: ring : wheel = 5 : 3) / moves: the radius knob
  turns; the toy-curve swells from a small backward-wound flower (round 3: −2) to a big forward one
  (+3); it sweeps across the pin exactly at R = 0.5751, 1.4154, 1.5094 (closest approach < 0.0003
  ✓[7]) / proves: count of A's roots inside |z| = R = 2 + (winding of the toy-curve round c = 3);
  checked 0, 2, 2, 4, 5 at R = 0.3, 0.8, 1.2, 1.45, 3 ✓[7]. Every c inside a region of the c-plane
  has that many roots inside; P63 for the hero, with the backward gear finally doing honest work.
- **RM-P9** **The collision map (the knob's minefield).** Fills: the c-plane with five red points on
  a circle of radius 1.960 at 36°, 108°, 180°, 252°, 324° ✓[3], A's c = 3 outside them / moves: a
  coefficient path wanders; passing *near* a red point, two gems in the root plane rush together
  and swerve at right angles; looping *round* one swaps those two; looping round all five (the
  twist knob) is RM-P2 / proves: collisions are isolated points you can steer round; each loop is a
  swap; together they make every shuffle ✓[4]. A side road for the person, not the spine.
- **RM-P10** **The seesaw of log-radii.** Fills: a balance beam, five weights at log|r_k| (two at
  −0.553, two at +0.348, one at +0.412, which sum to 0 ✓[1]), a cross-hair at the roots' centroid in
  the z-plane / moves: turn the z^2 knob any way (twist or gain): weights slide, beam stays level, cross-hair
  never leaves 0 ✓[2] / proves: Vieta as conservation laws; why "the radii multiply to 1" (W37) is
  not a coincidence but a balance.
- **RM-P11** **Root velocity arrows.** Fills: A's roots with an arrow on each, −z^k/p'(z) for a nudge
  of a_k (k = 2: arrows 0.135 on the real root, 0.170 on the outer pair, 0.093 on the inner pair
  ✓[8]) / moves: switch k (nudge a different arm); then move toward a collision and watch the arrows
  blow up as p' → 0 / proves: a root's speed is the push its arm gives the pen divided by how fast
  the pen wipes across the pin (P7's windscreen-wiper speed |p'|); a slow wiper means a skittish
  root; at a double root (P36's cusp) the speed is infinite, which is why collisions scatter at 90°.
- **RM-P12** **Wilkinson's choir (order with a hair trigger).** Fills: twenty gems on the real line
  at 1, 2, ..., 20 / moves: the x^19 arm (−210) is nudged by 2^−23 ≈ 0.00000012; roots 10-19 leap
  off the line into five mirrored pairs as far as 16.731 ± 2.813i, and 20 slides to 20.847 ✓[10] /
  proves: roots move continuously, but continuity is not gentleness; in a crowd (p' small) a hair
  moves them a mile. Chaos-like sensitivity in a perfectly orderly motion. An aside.

## W. Ways of seeing (new)

- **RM-W1** **Count = strands inside a cylinder** (braid tower), dual to "twists of the tube" (W10).
- **RM-W2** **Roots as caged particles**: the cage is made of arm lengths, the rattle of angles; a
  green window is a cage wall nothing crosses.
- **RM-W3** **Root locus = preimage of a ray.** Roots of p + K (K > 0) are exactly the z where p(z) is
  on the negative real axis ✓[9]: the left half of P17's tripwire, pulled back to the z-plane
  (P43's spokes for arg p = π). Each left-side tick at crank angle t on circle R marks a root of p + K
  at Re^{it} with K = the tick's distance from the pin (at R = 1.2: ticks at ±100.4°, K = 5.0, and
  z^5 + 3z^2 + 6 has roots of modulus 1.2001 at ±100.4° ✓[14]).
- **RM-W4** **Roots as handles, coefficients as followers** (puppet): the easy direction is
  multiplying out; the theorem is that the strings reach every puppet.
- **RM-W5** **Monodromy as a sorting machine**: a coefficient loop is a shuffle; a loop round one
  collision is a swap; the order of two loops can matter (braid cubic, RM-C3).
- **RM-W6** **Sensitivity = 1/(wiper speed)**: a root moves fast when the pen crosses the pin slowly.

## M. The math (new)

- **RM-M1** **Root velocity** (one line of implicit differentiation; viewer has the chain rule):
  p(z(c), c) = 0 ⇒ dz/dc_k = −z^k / p'(z). Checked against a finite difference for all five roots of
  A ✓[8]. Blows up exactly when p'(z) = 0, i.e. a double root.
- **RM-M2** **Collisions of F_c**: a double root needs p = p' = 0: z^3 = −2c/5 and z^2 = −5/(3c), so
  c^5 = −3125/108, |c| = 1.960, angles 36° + 72°k ✓[3]. The real one, c = −1.960, has its double
  root at z = (2/3)^{1/5} = 0.9221 ✓[3]. **The same 1.960 is where the z^2 arm's green window closes**:
  min_R (1 + R^5)/R^2 = 1.960 at R = 0.9221 ✓[3]. The cage door opens exactly at the collision
  radius, because both are the arms folding flat.
- **RM-M3** **Monodromy of the twist knob**: one lap = (2-cycle)(3-cycle), order 6 ✓[2]; from the
  large-|c| guesses z^2 ≈ −1/c (inner, turns −1/2 per lap) and z^3 ≈ −c (outer, +1/3 per lap), the
  Newton-polygon edge lengths. Each loop round one collision = a single swap; the five swaps
  generate S5 (120) ✓[4].
- **RM-M4** **The cage** (leash lemma applied to every φ): 0.5611 ≤ |z| ≤ 0.5992 and 1.3480 ≤ |z| ≤
  1.5094 for all roots of z^5 + 3e^{iφ}z^2 + 1, attained at φ = π ✓[2][15].
- **RM-M5** **Vieta as conservation**: Σ r_k = −a_4/a_5 = 0, Π r_k = −a_0/a_5 = −1 for every F_c ✓[2].
- **RM-M6** **Coefficient's-eye count**: F_c = z^2(c − b(z)) with b(z) = −(z^5 + 1)/z^2, so
  #{roots in |z| < R} = 2 + wind(b_R round c), b_R(t) = −(R^3e^{3it} + R^{−2}e^{−2it}) ✓[7]. The "2"
  is the z^2 factor's two turns; the backward R^{−2} arm wins small R (−2 + 2 = 0), the forward R^3
  arm wins large R (3 + 2 = 5).
- **RM-M7** **Starburst split rates**: at K = 0, dz/dK = −z^2/(5z^4) = −1/(5z^2); radial speeds +0.200
  (180°), +0.062 (36°, 324°), −0.162 (108°, 252°) ✓[5]. Strand crossings along K: R = 0.8 at K = 1.270
  (inner pair), R = 1.2 at K = 1.034 (real root) and 1.769 (outer pair), R = 1.45 at K = 2.573 ✓[13].
- **RM-M8** **Evans' root-locus rules, met on the hero** (for the person): F_K as K → ∞ sends three
  roots off along asymptotes at 60°, 180°, 300° (angles of (−1)^{1/3}; n − m = 5 − 2 = 3) and two
  into the zeros of z^2 at 0 ✓[6]; negative K brings the outer pair down onto the real axis, meeting
  at the break-in point 0.922 at K = −1.960 and splitting along the axis (K = −2: real roots
  −0.661, 0.848, 1.000) ✓[6].
- **RM-M9** **Wilkinson (1963)**: (x − 1)...(x − 20) with the x^19 coefficient −210 changed by −2^−23:
  roots 10.095 ± 0.644i, 11.794 ± 1.652i, 13.992 ± 2.519i, 16.731 ± 2.813i, 19.502 ± 1.940i, 20.847
  ✓[10] (Newton-polished in long double; matches the published table).

## C. Cases (new; same stage, new question)

| # | Case | What it adds |
|---|---|---|
| RM-C1 | z^5 + 3e^{iφ}z^2 + 1 (twist knob) | the cage; six laps home; count immune at R = 1, 2, flickers at 0.58, 1.4, 1.45, 1.5 ✓[2] |
| RM-C2 | z^5 + Kz^2 + 1, K from 0 to 3 | the starburst splitting into A; count at R = 1.2 *falls* 5 → 4 → 2 ✓[13] |
| RM-C3 | braid cubic z^3 − 3z + c | the smallest viewer-checkable braid: base c = 0 roots −√3, 0, √3; collisions c = 2 (double root at 1) and c = −2 (double at −1); a loop round +2 swaps 0 and √3, a loop round −2 swaps 0 and −√3, and the two loops don't commute (+2 then −2 ≠ −2 then +2) ✓[11]. The commutator is 2swap's "Cubics have Commutators": callback only |
| RM-C4 | F_c with \|c\| shrinking from 3 to 1.960 | the green window narrows and closes; at the closing the cage walls touch and two roots collide on the line at 0.922 ✓[3] |
| RM-C5 | z^5 + Kz^2 + 1 with K negative | root-locus break-in at K = −1.960; at K = −3 the three real roots sit exactly on the cage walls ✓[6][15] |
| RM-C6 | Wilkinson's 20 | continuity without gentleness ✓[10] |
| RM-C7 | A + K (constant knob) | the root locus is the tripwire's left half pulled back ✓[9][14] |

## X. Connections (new)

- **RM-X1** **Evans' root locus, fully**: breakaway / break-in points = collisions (discriminant
  zero), asymptotes = Newton-polygon slopes, the locus itself = where p is a negative real (W3). The
  person drew these in EE; here every rule is a spirograph fact.
- **RM-X2** **Arnold's topological proof of Abel–Ruffini** (V. I. Arnold's 1963 lectures, written up
  by V. B. Alekseev; attribution to check): formulas built from radicals can only follow
  "solvable" shuffles; the quintic's loops make all of S5 ✓[4]. 2swap's *Quintic* video tells this
  story (warning 1); a one-line callback beside D20/Q37 at most.
- **RM-X3** **Eigenvalues braiding**: the companion matrix's eigenvalues are the roots, so turning a
  matrix entry moves eigenvalues exactly like this (viewer's linear algebra); in physics, circling
  an "exceptional point" swaps two eigenvalues (non-Hermitian optics), and von Neumann–Wigner level
  repulsion is RM-P11's 90° scatter for real symmetric matrices. (Check wording before narrating.)
- **RM-X4** **Pole-zero design by dragging** (filter design tools; phasor's `filt.PoleZero`): the
  puppet direction is what a filter designer does daily; zeros dragged onto the unit circle are
  notches (P78).
- **RM-X5** **Braid groups (Artin 1925)**: the braid tower is literally a braid; six laps home is a
  pure braid. Knot pictures as a side road.
- **RM-X6** **Numerical conditioning**: Wilkinson's "perfidious polynomial"; why software prefers
  eigenvalue methods (companion matrix) and continuation (W30) over expanding the coefficients.
- **RM-X7** **Perturbation theory from the viewer's ODE course**: a small parameter moves a
  characteristic root by −(∂p/∂c)/p'(r); repeated roots are where the te^{rt} modes appear, which
  is the collision of RM-M1 seen in an ODE.

## H. Things to hear (new)

- **RM-H1** **The homecoming hemiola**: each root rings its own bell when it returns to its own
  starting seat: the inner pair every 2 laps, the outer trio every 3, all five together on lap 6
  ✓[2]: a 3 : 2 polyrhythm that *comes from* the arm race's edge lengths (different from MU's
  2-against-5 of the arm speeds).
- **RM-H2** **Voices under a drone**: each root a voice whose pitch is log2 |r| octaves from a drone
  at radius 1; the radius knob is the drone's pitch; count = voices below the drone; a crossing is a
  unison (beats slow to zero, then the voice is above). A's voices: two at −9.58 semitones, two at
  +6.01, one at +7.13 ✓[16]: the three outer roots are a **1.11-semitone cluster** ✓[16], which is why
  the "4" lives in such a narrow band (M32's "did you hear it?" made literal). With q the doubled
  voices detune into separate notes (log2 −0.961, −0.639, 0.471, 0.534, 0.596 ✓[12]).
- **RM-H3** **Cage vibrato**: under the twist knob each voice wobbles in pitch but stays inside its
  band; in a green window the drone sits between bands and nothing ever crosses it.
- **RM-H4** **Wilkinson's choir**: twenty voices in a just scale; one inaudible nudge and ten of them
  fall into five beating pairs (complex pairs = a voice split into two beating partners).
- **RM-H5** **Root-locus ticks**: the constant knob as a slow rising sweep; a tick each time a root of
  p + K crosses the circle, the same ticks as P17's left-side tripwire (W3).

## T. Transitions (new)

- **RM-T1** **Tower ↔ braid tower**: same 3D frame and orbit; the vertical axis relabels from R to φ;
  the pen's tube fades and the root strands rise; the pin-pole widens into the cylinder |z| = R.
- **RM-T2** **Staircase → knob plane → spaghetti**: the staircase (P5) is pulled sideways into a
  sheet (RM-P4), the sheet turned 90° shows its borders as strands (RM-P5).
- **RM-T3** **Starburst → hero**: from P37's z^5 − 1 (or z^5 + 1) the z^2 gear grows and the five
  gems leave the circle (RM-P6): a seamless way to meet A after the starburst.
- **RM-T4** **Ink → trails**: freeze R; the pen's ink holds; the gems in the left plane begin leaving
  trails as the twist knob takes over: the camera's attention passes from pen to roots.
- **RM-T5** **Two planes → three**: P6's pair slides left; a c-plane opens on the right with the
  pin at c = 3 and the toy-curve (RM-P8); "now watch from the coefficient's side".
- **RM-T6** **Knob hand → drag hand**: the hand that turned the knob lets go and grabs a gem (RM-P7).

## E. Endings (new; none is "replay the knob")

- **RM-E1** **Six laps home**: the twist knob runs six laps over the final drawing; the drawing is
  identical at every lap end while the gems braid underneath; on lap six they click back into
  their seats: "the machine never knew which root was which; it only ever counted."
- **RM-E2** **Every machine has strings** (RM-D4): the viewer's last image is a hand dragging five
  gems anywhere and the arms following; "multiplying out was always easy; the theorem is that
  every machine comes with strings."
- **RM-E3** **The cage door**: shrink |c| toward 1.960; the green window narrows; at 1.960 the walls
  touch, two roots collide on the line at 0.922, and the leash lemma has no winner there: "the
  proof needed one arm to win; here, for the first time, none does" (sets up RM-X2 or 2swap's video
  as the next watch).
- **RM-E4** **The hero's root locus**: five glowing paths from the starburst's ring to A's roots
  drawn as K runs 0 → 3, the circle |z| = R sweeping over them, every crossing ringing (for the
  person: "the root locus you drew in EE, inside a spirograph").
- **RM-E5** **Run the hero backwards to the starburst**: K: 3 → 0; the five roots return to the unit
  circle; the pen goes back through the pin five times per lap: "A was z^5 + 1 with one gear turned."
- **RM-E6** **Wilkinson's warning** (coda): roots always exist and always move continuously, and yet
  a hair can send them flying: existence is not the end of the story.

## B. Where the look breaks (new)

- **RM-B1** **A toy can't twist one gear while running**: the twist knob is re-meshing a gear by a
  fraction of a tooth continuously; a linkage can do it, gears can't.
- **RM-B2** **The braid is invisible in the drawing**: after each lap of the twist knob the pen draws
  exactly the same curve, but the roots have swapped; the spirograph sees only the set of roots,
  never their names. The roots' plane must be on screen for any monodromy beat.
- **RM-B3** **Collisions are invisible too**, unless they sit on the circle: a double root off the
  circle changes nothing in the drawing; on it, the pen makes the cusp through the pin (P36).
- **RM-B4** **Constant knob speed lies near collisions**: roots move like √(c − c*) and their speed
  diverges (RM-M1); a uniform animation makes them teleport. Slow the knob near a collision, and
  say why ("the roots are racing here, so I've slowed the knob").
- **RM-B5** **Colour per root is a lie across a loop**: giving each gem its own hue (P6's gems)
  suggests identities; after a monodromy loop the hues sit on swapped roots. Either colour gems by
  their angle (hue means direction, as in P18) or make the swap the joke.
- **RM-B6** **A coefficient knob isn't the radius knob**: the radius knob rescales every arm by its
  own power (one zoom); a coefficient knob changes one arm only and leaves the circle fixed. They
  must look different on screen (a knob on one arm vs the bench knob).
- **RM-B7** **The shop-toy curve in the c-plane has the right shape, not the right knob**: RM-P8's
  curve is a 5 : 3 hypotrochoid, but sweeping R changes both arm lengths and the overall size, which
  the toy's single pen hole cannot do (B1 again, in the dual picture).

## K. Crossings (new)

- **RM-K1 [P17 tripwire] × [X5 root locus] × [P43 spokes].** The root locus of the constant knob
  (A + K, K > 0) is exactly the set where p lands on the negative real axis ✓[9], i.e. the left half
  of the tripwire ray pulled back through the machine (P43's spokes at arg p = π). Each left-side
  tick on circle R at crank angle t is a root of A + K at Re^{it}, and the tick's distance from the
  pin is K (R = 1.2: ±100.4°, K = 5.0; roots of z^5 + 3z^2 + 6 at modulus 1.2001 ✓[14]). Shows: the
  child's tick counter and the engineer's root locus are one drawing. Proves: a tripwire crossing on
  the left is a root of a shifted polynomial, so the tick count is a root count for a whole family.
- **RM-K2 [P69 shop toy] × [P63 family border] × [P27 dog].** In the c-plane, A's root count inside
  |z| = R is 2 + the winding of a two-arm, opposite-spinning curve (the shop toy's shape, ring :
  wheel = 5 : 3) round the pin c = 3 ✓[7]. Small R: the backward arm (the toy's pen arm) wins, −2;
  large R: the forward arm wins, +3. Shows: the backward gear that broke the toy (B2) is the right
  gear in the coefficient's picture. Proves: count = 0 and 5 at the ends by the same leash rule, in
  a plane where the leash is a shop spirograph.
- **RM-K3 [P29 arm race / Newton's roof] × [P59 swap, M16 monodromy] × [P27 tight bound].** The
  roof's edges have lengths 2 and 3; twisting c round once swaps the inner two and cycles the outer
  three, home after 6 laps ✓[2]; the roof's amber rings are the cages the roots rattle in ✓[2]; and
  the roof's corner disappears (window closes) at |c| = 1.960, exactly where roots collide ✓[3].
  Shows: one chart predicts root sizes, how they shuffle, and when they can collide. Proves:
  monodromy and cages are both the leash lemma, applied with angles free.
- **RM-K4 [P12 tower] × [RM-P3 braid tower].** Put both towers side by side: piercings of the tube
  by the pole (radius knob) and of the cylinder by root strands (coefficient knob) are the same
  events in a 2-knob space. Proves: "who moves doesn't matter" (K10) as one 3D object.

---

## Notes for the weavers

- **Strongest for the spine**: RM-P1 / RM-D2 (the cage) and RM-P6 (starburst splits into A). The cage
  makes the leash lemma's amber rings physical and shows *why* the count is safe in green windows;
  it needs only the two-plane picture and the arm race, both already in the map. RM-P6 gives A an
  origin story from the starburst with a prediction the viewer can make.
- **Best fun**: RM-Q1 (six laps home), RM-H1 (the 3 : 2 bells), RM-P8 (the shop toy doing honest work
  in the coefficient plane, a callback that rescues the "where it breaks" beat).
- **For the person** (EE): RM-K1 (root locus = tripwire), RM-M8 (Evans' rules on the hero), RM-X2
  (Arnold, but 2swap owns it).
- **Exactly-n pictures** (the map's stated gap): RM-P10 (the seesaw: five weights, sum zero, all
  accounted for), RM-D4 (strings reach every machine: n roots build any degree-n machine), RM-P5
  (five strands, total five at every K).
- **Risks**: monodromy and braids are a different video (2swap's); a root-motion segment before the
  theorem would use roots before they are proved to exist. Keep RM- material after the knob sweep,
  or as the cage inside the arm race.
