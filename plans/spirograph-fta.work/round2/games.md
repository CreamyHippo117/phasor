# Round two: game designer (fresh outsider) [GD]

Lens: turn the theorem into games the viewer plays along with. Every game below really does the
maths: its rules are the theorem's hypotheses, its score is the winding number, and its "you can't
win" or "you always win" is a theorem. Only additions not already in `map.md`; where an entry extends
a map id, it says which and what is new. Numbers: `round2/games_checks.py` (NumPy; the Szegő check
also needs mpmath). "✓" = checked there.

Counts: 14 opening questions, 14 central pictures, 5 destinations, 7 ways of seeing, 12 math, 9
cases, 8 connections, 8 sounds, 7 transitions, 6 endings, 8 where-the-look-breaks, 6 crossings, plus
3 new moves for `/scene-play`.

What the map already has as games (so not repeated here): guess the loops (Q1, H28), minesweeper /
root hunter / Battleship (Q84, P57), spot the impostor drawing (Q85), build a rootless polynomial
(Q17, P64), drag-and-fail slider (Q83), bet on where the step is ([ST] list). The gaps a game
designer sees: **no opponent** (nobody hides, rigs or cheats, so nothing is at stake), **no score**
(nothing is counted against a par), **no boss** (e^z is a failure exhibit, not a fight), **no level
design** (nobody asks which staircases are buildable), and **no glitches** (nobody tries to break the
counter itself).

---

## GD-Q. Opening questions

- **GD-Q1 Hide a zero.** "I'll give you one zero to hide anywhere on this plane. My only tool is the
  knob. Where do you put it so I never find it?" Viewer picks: far away, right at the centre, exactly
  on a circle, on top of another zero. Each fails on screen (GD-P1). The only hiding place left is
  infinity, and a zero there is no longer a zero of a degree-n polynomial.
- **GD-Q2 The rigged claw machine.** "This arcade claw has two dials, how far out and which angle,
  and drops the pen. The owner swears no setting ever lands on the prize. Is he lying?" (For any
  polynomial machine, yes: there are exactly n winning settings. He can only win by fitting a
  backward arm, GD-P2.)
- **GD-Q3 How does a racing game count your laps?** "You do donuts, reverse over the finish line,
  cut a corner. How does the game know you did three laps?" (A finish line plus a direction check:
  forward crossings minus WRONG WAY crossings. That is the winding number, already in every racing
  game, GD-P3.)
- **GD-Q4 Price is Right.** "Guess how big the smallest root of z^5 + 3z^2 + 1 is, without going
  over." (A safe bid needs no solving: 0.5611 against a true 0.5751, GD-P4.)
- **GD-Q5 The wagon-wheel lie.** "Film this five-loop machine at eight frames per lap and it seems to
  loop three times *backwards*. Which is true?" (Aliasing; the counter needs more than 2n frames per
  lap, GD-P5.)
- **GD-Q6 Operation.** "Grow the circle from nothing to huge without the pen ever touching the pin.
  Move its centre, wiggle, shrink back, any path you like. Fewest buzzes?" (Net buzzes are always n,
  GD-P6.)
- **GD-Q7 Speedrun.** "World record for proving a quintic has a root: how many laps?" (One. With the
  leash lemma, zero. Finding all five to two decimals: 76, GD-P7.)
- **GD-Q8 More arms, more lives?** "Every arm I add gives the machine one more zero. So a machine
  with infinitely many arms has infinitely many zeros, right?" (e^z has none, GD-P8.)
- **GD-Q9 Shell game.** "I spin the constant arm once round the pin and put it back. Same machine,
  same drawing. Did anything change?" (Two of A's zeros have swapped cups, GD-P9.)
- **GD-Q10 Impossible levels.** "Four staircases a level designer sent in. Which can a machine
  actually draw?" (GD-P10. The impossible ones break exactly the clauses of the theorem.)
- **GD-Q11 Lengths against angles.** "You pick how long each arm is, I pick which way each one points.
  Who decides the loop count?" (Lengths, if one arm beats the rest; otherwise the angles, through a
  single secret dial, GD-P11.)
- **GD-Q12 A lifeline.** "You may look only along the real line. How much of the count can you
  learn?" (Exactly whether it is odd or even, GD-P12.)
- **GD-Q13 Cut one wire.** "Make this machine loop zero times at R = 1 by cutting one wire. Which
  one?" (None works, and cutting the middle wire leaves the bomb on a hair trigger: all five zeros
  exactly on the circle, GD-P13.)
- **GD-Q14 Beat the bot.** "This bot never draws a single lap. Can you out-guess it at predicting the
  count?" (On most knob settings it answers instantly and is never wrong; it only has to draw in the
  amber gaps, GD-P14. The 2swap Connect 4 echo: an opening book, not a search.)

## GD-D. Destinations

- **GD-D1 Nobody can hide a zero.** Every hiding place fails: far away (the knob gets there), on a
  circle (the pen hits the pin: found exactly), at the centre (the count starts above 0), on another
  zero (the count jumps by 2: found, twice). The only hiding place is infinity, reached only by
  making the top arm exactly zero, which changes the degree. Shrinking the top arm a millionfold just
  sends three of A's zeros out to radius 144 (✓). Feel: you can choose *where* the zeros are, never
  *whether*.
- **GD-D2 The theorem's fine print is its anti-cheat.** Every way to rig the machine breaks one
  hypothesis: no spinning arm (constant), an arm spinning backwards (z̄), infinitely many arms (e^z),
  an arm that grows without spinning (|z|^2). The statement "every non-constant polynomial of degree
  n has n complex zeros" is exactly the list of patches. And every rig is fragile: the perfect
  backward-arm rig works only when the backward arm is exactly as long as the forward one; 1% wear
  and a zero appears at −100i (✓).
- **GD-D3 Counting is a complete strategy.** Counts on circles (or squares) alone find every zero to
  any precision, at about 15 laps per extra binary digit for all five of A's zeros (✓); and since p =
  a_n(z − r_1)...(z − r_n), the counts recover the whole machine except one number, a_n (its overall
  size and turn). The seeker always wins; the only question is the score.
- **GD-D4 The line sees one bit; the plane sees the whole number.** With real coefficients, the real
  graph tells you only whether the count inside |z| < R is odd or even (sign of p(R) against p(−R)),
  never the count. The second dimension is what turns a parity into an integer.
- **GD-D5 A counter made of samples obeys Nyquist.** A computer, a film or an eye counting loops from
  snapshots must take more than 2n per lap, or the top arm aliases and the count lies (z^5 at 8 frames
  per lap reads −3, ✓). The viewer's signals course, inside the toy.

## GD-P. Central pictures (fills / moves / proves)

- **GD-P1 The hider's playbook.** Fills: the z-plane on the left with a game board's fog and a
  "hider" token, the spirograph on the right, a small lives counter by the pin. Moves: five rounds.
  (1) Hide far away at 4i: the knob turns, the count jumps at R = 4. (2) Hide at the centre: the count
  starts at 1 on the tiniest circle (map C21). (3) Hide exactly on the knob's path at R = 1: the pen
  lands *on* the pin, the board flashes "found" with the exact angle. (4) Hide on top of another zero:
  the jump is 2, the lives counter shows ×2 (multiplicity as "one spot, two lives"). (5) Hide at
  infinity: the hider shrinks the top arm of A by 10^−3, then 10^−6; three zeros fly off the board to
  14.42 and 144.2 (✓; they sit at about (3/ε)^{1/3}); the camera pulls back and the knob follows them
  out and still catches them. Proves: no finite hiding place exists; the knob's reach has no limit.
- **GD-P2 The rigged claw machine.** Fills: an arcade cabinet in the house look, glass front, two
  dials (R, angle) under it, the prize = the pin; inside, the arm chain. Moves: the honest machine A:
  the viewer twiddles, finds 5 winning settings (the root dial readings of map D7). Then the owner's
  rig: f(z) = z + z̄ + i, one forward arm, one backward arm of equal length, a constant. The two equal
  arms turning opposite ways squash every circle flat (the viewer's own cos t = (e^{it} + e^{−it})/2):
  the pen draws a horizontal stroke 2R cos t + i, always exactly 1 above the pin, for every R (✓). Then
  wear: the backward arm shrinks to 0.9 and a zero appears at −10i; to 0.99, at −100i (✓); the count
  is 0 inside that radius and +1 outside; a longer backward arm (1.1) puts it at +10i with count −1
  (✓). Proves: only a backward arm can rig the machine, and only on a knife-edge; the perfect rig hides
  its zero at infinity.
- **GD-P3 Racing-game lap counter.** Fills: the spirograph drawn as a race track seen from a drone,
  pin = the infield's centre post, a chequered finish line running from the post straight out to the
  edge, a lap HUD in the corner. Moves: A at R = 1.2: the pen is a car; it crosses the line forward 3
  times and backward once (WRONG WAY banner) per lap; HUD reads LAP 2 (✓, line pointing straight up or
  down); swing the line to point left: 2 forward, 0 back, still 2 (✓). Donut curls cross nothing.
  Proves: laps credited = signed crossings = loops round the pin; the only way to change the lap count
  without driving a lap is to drive through the post. Extends map P17 with a costume every viewer has
  played and a reason the direction check exists.
- **GD-P4 Price is Right.** Fills: a game-show number line from 0 to 2, contestants' bid markers,
  a curtain hiding the true zero radii. Moves: contestant 1 (the leash on the constant arm) bids 0.5611
  for the smallest zero: safe, it never goes over, because below it the constant arm beats the rest;
  curtain up: 0.5751, 2.4% under (✓). For the largest: contestant 2 (the leash on the top arm) bids
  1.5094 and the curtain shows exactly 1.5094 (✓, settled), a perfect bid, the audience erupts;
  Cauchy's textbook bid of 4 loses by miles. Proves: the biggest-arm rule is a strategy that never
  overbids; zeros live between the two bids.
- **GD-P5 The strobe (wagon-wheel spirograph).** Fills: the five-arm z^5 machine full frame, a
  frame-rate dial (frames per lap) and a count. Moves: dial at 16: five loops, count 5; turn it down:
  12, 11 still 5; at 10 every step is exactly half a turn and the count is a coin toss; 9 reads −4, 8
  reads −3, 6 reads −1 (✓): the strobed arm visibly turns backwards like a wagon wheel in a western.
  Then A at R = 3: right only from 11 frames a lap up; at 8 it reads −3 (✓). Proves: a sampled count
  needs more than 2n snapshots per lap (5 folded into (−N/2, N/2]); counting loops is sampling.
- **GD-P6 Operation (the steady-hand game).** Fills: the z-plane as a game board, five zeros as
  buzzer contacts, a loop in a gloved hand (tweezers), the spirograph inset, a buzz tally (+ in one
  colour, − in another). Moves: the hand grows the loop from a dot to a huge circle by a drunken path:
  centre wandering, radius swelling and shrinking; every time the loop passes over a contact, BZZT.
  One such sweep of A: 9 buzzes, 7 inward and 2 outward, net 5 (✓). The concentric sweep is the
  cleanest: 3 buzz events (two of them double, the mirror twins), net 5. Proves: however you sweep,
  net buzzes = zeros = n; the knob is just the steadiest hand. Generalises circles → any loop family
  (2swap's rectangles → polygons), which the toy itself cannot do (GD-B5).
- **GD-P7 Speedrun splits.** Fills: a square lasso of side 4 round the origin (big enough by the leash
  bound), a split timer and lap counter as a speedrun overlay. Moves: category any%: one lap of the big
  square reads 5 ≠ 0, and since p(0) = 1 ≠ 0 shrinking it would have to cross a zero: a root exists,
  run over in one lap. Category TAS: zero laps (243 > 27 + 1 at R = 3 and 1 > 0.272 at R = 0.3, map M4).
  Category 100%: quarter the square, count each quarter, keep quarters with zeros, repeat; the trick
  "the fourth quarter is free" (it is the parent's count minus the other three) cuts the run from 101
  laps to 76 to box all five zeros in squares of side 1/16, and from 161 to 121 for side 1/128 (✓; 15
  laps per extra binary digit). Proves: counting is an algorithm with a finite, predictable score; no
  formula needed (also Weyl's 1924 constructive proof, to check).
- **GD-P8 Boss fight: e^z.** Fills: a boss bar at the top with an arms counter "∞", the chain of arms
  1, z, z^2/2, ... fading off to the right (map P65), a lives counter (zeros found) at 0. Moves: phase
  1, the knob turns: the boss never loops the pin, lives stay 0 at every R (✓). Phase 2, the hero cuts
  the boss to N arms: a polynomial, so it has N lives, and they appear in a ring at the edge of the
  arena. Phase 3: shrink the arena by N and every truncation's lives sit on the *same* teardrop,
  |z e^{1−z}| = 1 (Szegő's curve; on the scaled zeros this quantity is 1.27-1.41 for N = 10,
  1.13-1.21 for 20, 1.06-1.11 for 40, 1.03-1.06 for 80, ✓), pointed at z = 1, leftmost at −0.2785.
  Unshrink: the teardrop is N times bigger, so as N → ∞ every life escapes to infinity. Final phase:
  move the pin to 1 and the boss is all lives: e^z − 1 loops 1, 1, 3, 3, 5 times at R = 1, 4, 7, 10, 13
  (✓; zeros 2πik). Proves: the theorem needs a last arm; e^z dodges exactly one pin and nothing else.
- **GD-P9 Shell game on the hero.** Fills: the z-plane with A's five zeros under five glowing cups;
  the constant arm in the spirograph inset with a hand on it. Moves: the hand spins a_0 = e^{iφ} once
  round the pin (|a_0| = 1); the cups slide; at φ = π (a_0 = −1) the twin cups at ±0.575i have slid
  onto the real axis at 0.5611 and −0.5992; at φ = 2π the machine is A again, the three outer zeros are
  home, and the twins have swapped (✓). Encore: spin a_0 on a circle of radius 3 (round all four
  branch points: c = 0 and three at |c| = 2.033) and all five cups rotate one place (a 5-cycle, ✓).
  Proves: zeros move continuously with the coefficients and are never lost, only permuted (extends
  map P59 from z^2 − c to the hero machine).
- **GD-P10 Level editor: impossible levels.** Fills: a level-editor grid; staircase blueprints along
  the top, a "BUILD" button. Moves: four submitted staircases for degree 3: (a) 0, 1, 3 (builds: zeros
  at the step radii, map W27); (b) 0, 2, 1, 3 (rejected: a step down needs a backward arm); (c) 0, 1, 2
  and then flat forever (rejected: must end at 3); (d) 1 at the tiniest circle with a_0 ≠ 0 (rejected:
  the constant arm wins near 0). Then the editor's other half: any staircase that starts at 0 (a_0 ≠
  0), never goes down and ends at n builds, by putting zeros at the step radii, even with real
  coefficients (all real zeros). Proves: the theorem's conditions are exactly the possible
  staircases, no more and no fewer.
- **GD-P11 Lengths against angles: the secret dial.** Fills: the arm race bars of A at R = 1.45 (1,
  6.308, 6.410: no arm beats the other two) on the left; on the right one dial ψ coloured by the count
  it gives. Moves: player 1 has fixed the lengths; player 2 owns three angles, but rotating the input
  and output removes two, leaving one dial ψ = arg a_5 − arg a_0 − (5/2)(arg a_2 − arg a_0) (✓ agrees
  with random full phases 300/300). Sweep it: count 3 on 57.5% of the dial, 4 on 42.5%; A itself sits
  at ψ = 0, count 4 (✓). Then player 1 stretches one bar past the others combined and the dial turns a
  single colour. Proves: one dominant arm decides the count whatever the angles; in an amber gap the
  angles decide, and only one combination of them matters.
- **GD-P12 The 50:50 lifeline.** Fills: the spirograph with a game-show lifeline panel; beside it the
  real graph y = p(x) with two probes at ±R. Moves: press 50:50: the probes read the signs of p(R) and
  p(−R); same sign, half the answers (all odd counts) vanish; opposite signs, the even ones vanish. A:
  R = 1.45 both positive (13.72, 0.90) → even, true 4; R = 3 opposite (271, −215) → odd, true 5 (✓; 0
  failures over 2,000 random real polynomials). Proves: with real coefficients, complex zeros pair up,
  so the parity is the number of real zeros in (−R, R), which the real line sees by the IVT; the rest of
  the count needs the plane.
- **GD-P13 Defuse the bomb.** Fills: A's chain as three coloured wires on a bomb (constant, 3z^2,
  z^5), the R = 1 circle as the timer face. Moves: the task is count 0 at R = 1. Cut the constant: z^2(z^3
  + 3), count 2 (two zeros at the pin, three at 1.442). Cut the top: 3z^2 + 1, count 2 (twins at
  0.577). Cut the middle: z^5 + 1, all five zeros exactly on |z| = 1: 0 at R = 0.99, 5 at 1.01, the pen
  through the pin five times at R = 1 (✓): the timer flickers, the bomb is on a hair trigger. Proves:
  the count at a radius is set by which arm dominates there; equal-length survivors put every zero on
  one circle (map B11), here produced by a single snip.
- **GD-P14 Bot against human.** Fills: a scoreboard, a human's guess card and a bot's, the knob
  between them; behind the bot, its book = the arm-race chart (map P29) shaded green and amber. Moves:
  the knob is set at random; the bot answers instantly in green (0 below 0.561, 2 on 0.599-1.348, 5
  above 1.5094) and is never wrong; in amber (0.58, 1.40, 1.45) it says "must draw" and runs a lap
  (true 2, 2, 4, ✓). Proves: the leash lemma is an opening book; drawing is only needed where no arm
  wins, which is exactly where the zeros live.

## GD-W. Ways of seeing

- **GD-W1 Winding = laps credited by a race** (finish line from the pin outward, direction checked).
- **GD-W2 Zeros as lives**: the knob's circle claims them; a double zero is one hiding spot with two
  lives; "game over" at count n means no lives are left anywhere.
- **GD-W3 An unfakeable score**: no wiggle, detour or reversal changes the net count; the only cheat
  is to touch the pin, and touching the pin *is* finding a zero.
- **GD-W4 Achievements as names**: the viewer does the thing first and an achievement toast names it
  ("winding number", "multiplicity"); the house rule "the thing first, then its name" in game form.
  Two words on screen, nothing more.
- **GD-W5 Green = opening book, amber = must search**: where an arm dominates the count is known
  without drawing; zeros can only be in amber.
- **GD-W6 You choose where, not whether**: the hider picks the zeros and the machine is then forced, p
  = a_n Π(z − r_k); the seeker picks circles and the counts are then forced.
- **GD-W7 Rigs are knife-edges**: every machine that dodges the pin forever sits on a set of measure
  zero in its family (equal opposite arms, an exactly-zero top arm); a nudge unrigs it and a zero walks
  in from infinity.

## GD-M. The math

- **GD-M1 Parity rule**: real coefficients and no zero on |z| = R ⇒ count is odd ⇔ p(R)·p(−R) < 0.
  (Non-real zeros pair; real zeros in (−R, R) are odd in number iff the graph changes sign; IVT.) A:
  even at 0.3, 0.8, 1.2, 1.45, odd at 3 (✓).
- **GD-M2 The rig**: f = z + c z̄ + i = (1 + c)x + i((1 − c)y + 1); for c = 1 never zero (pen on Im = 1);
  for c ≠ 1 one zero at −i/(1 − c); winding 0 inside its radius, +1 outside if c < 1, −1 if c > 1 (✓
  for 0.9, 0.99, 1.1).
- **GD-M3 Hiding at infinity**: εz^5 + 3z^2 + 1 keeps twins at ≈ 0.577 and sends three zeros to ≈
  (3/ε)^{1/3}: 14.42 at 10^−3, 144.2 at 10^−6 (✓). General: a vanishing top arm sends zeros to infinity,
  never out of existence.
- **GD-M4 Szegő's curve** (1924, date to check): the zeros of 1 + Nz + (Nz)^2/2! + ... + (Nz)^N/N!
  approach |z e^{1−z}| = 1, |z| ≤ 1 (leftmost −W(1/e) = −0.2785, corner at 1). Convergence is slow and
  from outside (✓ table in GD-P8). Little Picard, one line at most: e^z takes every value except 0.
- **GD-M5 Aliasing of the count**: z^n sampled N times per lap reads n folded into (−N/2, N/2]; at N
  = 2n exactly every step is a half turn (undefined). z^5: 6 → −1, 8 → −3, 9 → −4, 11+ → 5. A: R = 1.2
  right from 6 frames, R = 3 right from 11 (✓). At 30 fps one lap must take more than 11/30 ≈ 0.37 s
  for A's top arm to read right by eye.
- **GD-M6 Speedrun arithmetic**: splitting a square costs 3 laps (the 4th is the parent minus the
  three); with all zeros separated, each extra binary digit of all five costs 5 × 3 = 15 laps. A from
  a side-4 square: 76 laps to side 1/16, 121 to 1/128 (✓; 101 and 161 without the trick).
- **GD-M7 One secret dial**: for arms 0, 2, 5 with fixed lengths, the count depends on the phases only
  through ψ = arg a_5 − arg a_0 − (5/2)(arg a_2 − arg a_0) (defined up to the half-angle choice, which
  gives the same count). A at 1.45: 3 on 57.5%, 4 on 42.5% (✓).
- **GD-M8 Dice machine**: arms 0, 2, 5 with random lengths (log-normal, σ = 1.5) and random phases,
  count at R = 1 over 200,000 machines: 0 28.6%, 1 2.9%, 2 34.0%, 3 4.2%, 4 2.0%, 5 28.3% (✓): the bot's
  three answers (the exponents) cover 91%; every count 0..5 does happen. Shares depend on the length
  recipe.
- **GD-M9 Monodromy of A**: branch points of z^5 + 3z^2 + c at c = 0 and c = −1.8z_c^2 with z_c^3 =
  −6/5 (|c| = 2.0326, at 180°, ±60°); a_0 once round |c| = 1 swaps the twins at ±0.575i; once round |c|
  = 3 cycles all five (✓).
- **GD-M10 Safe bids**: smallest zero ≥ the root of |a_0| = Σ_{k≥1}|a_k|R^k (A: 0.5611 vs 0.5751);
  largest ≤ the root of |a_n|R^n = Σ_{k<n}|a_k|R^k (A: 1.5094, exact). The low bid is exact for the
  machine with a_0 flipped, z^5 + 3z^2 − 1, whose real zero is 0.5611 (✓): the arms close a triangle,
  the same beat as map P27.
- **GD-M11 Counts determine all but one number**: zeros (with multiplicity) fix p up to the factor
  a_n; no count, on any loop, can see a_n.
- **GD-M12 Signed buzzes**: for any continuous family of loops from a point (not a zero) to a loop
  enclosing everything, inward crossings minus outward crossings = n; for one wandering sweep of A: 7
  − 2 = 5 (✓).

## GD-C. Cases

| # | Case | What it adds |
|---|---|---|
| GD-C1 | z + z̄ + i | the perfect rig: a flat stroke 1 above the pin at every R (✓) |
| GD-C2 | z + 0.9z̄ + i, z + 0.99z̄ + i, z + 1.1z̄ + i | wear on the rig: zeros at −10i, −100i, +10i; counts +1, +1, −1 outside (✓) |
| GD-C3 | εz^5 + 3z^2 + 1, ε = 10^−3, 10^−6 | the hider's last trick: zeros at 14.42, 144.2 (✓) |
| GD-C4 | z^5 + 3z^2, z^5 + 1, 3z^2 + 1 | A with one wire cut: counts 2, undefined (0 → 5 across R = 1), 2 at R = 1 (✓) |
| GD-C5 | e^z − 1 | the boss with the pin moved: 1, 1, 3, 3, 5 at R = 1, 4, 7, 10, 13 (✓) |
| GD-C6 | truncated e^{Nz}, N = 10, 20, 40, 80 | the boss's phases: zeros on Szegő's teardrop (✓) |
| GD-C7 | z^5 + 3z^2 + e^{iφ}, and on \|a_0\| = 3 | shell game: twins swap; 5-cycle (✓) |
| GD-C8 | z^5 + 3z^2 − 1 | A with its constant flipped: real zeros 0.5611, −0.5992, −1.348; the exact low bid (✓) |
| GD-C9 | arms 0, 2, 5 with dice for lengths and angles | which counts happen, and how often (GD-M8) |

## GD-X. Connections

- **GD-X1 Racing games' lap counters**: a finish line with a direction check is a signed ray count;
  the WRONG WAY banner is a −1.
- **GD-X2 Wagon-wheel effect / stroboscopes / aliasing**: the viewer's Nyquist rate, now for counting
  loops; the same fold a sound card applies to a harmonic above half the sample rate.
- **GD-X3 Speedrunning categories** (any%, 100%, TAS, glitchless) as the honest ways to score a proof;
  2D bisection with winding counts as Weyl's constructive proof of the theorem (1924, to check) and
  today's quadtree root finders.
- **GD-X4 Monodromy, braids and Galois**: loops of coefficients permute roots; Arnold's topological
  proof that the quintic has no radical formula uses exactly these permutations (to check; a pointer to
  map Q37 and P94, never a detour).
- **GD-X5 Picard's little theorem and Szegő's curve**: what the boss dodges, and where its lives go.
- **GD-X6 Information**: each lap answers "how many inside?" with one of n + 1 answers (at most log2(n +
  1) bits), more than a yes/no; why counting beats probing points one at a time.
- **GD-X7 2swap's Connect 4 bot**: an opening book instead of a search; here the book is the arm race
  and the search is a lap.
- **GD-X8 The board game Operation** (a buzzer when the tweezers touch the edge) as the reference for
  GD-P6, named only, drawn generic.

## GD-H. Things to hear

- **GD-H1 Operation buzz, two pitches**: inward crossings buzz high, outward low; the wandering sweep
  is 7 high, 2 low, and the ear does the subtraction.
- **GD-H2 Race audio**: a lap bell per forward crossing, a WRONG WAY horn per backward one; curls are
  silent.
- **GD-H3 Hear the alias**: the top arm as a tone at 5f sampled at 8f plays back at 3f; the wagon-wheel
  lie is audible as the wrong note, then snaps right when the rate passes 10f.
- **GD-H4 Game-show stings**: a safe-bid ding for 0.5611, a fanfare for the exact 1.5094, a losing
  horn for Cauchy's 4.
- **GD-H5 Boss music with no hits**: every lap against e^z ends without a single hit sound; after the
  pin moves to 1, hits arrive in pairs (2πik and −2πik).
- **GD-H6 Shell-game shuffle**: cup percussion while a_0 circles; a "ta-da" on the reveal that the twins
  swapped.
- **GD-H7 Achievement chime** under each named result, the same sound every time a name lands.
- **GD-H8 Safecracker's stethoscope**: the knob as a safe dial; tumblers fall (clicks) at the zero
  radii, the twins as one double click, the crank angle at each click the second number of the
  combination. "Every degree-5 safe has five tumblers."

## GD-T. Transitions

- **GD-T1 HUD on, HUD off**: game overlays (lives, timer, score) fade in over the plain stage and fade
  out when the beautiful breakdown starts; the costume leaves without a cut.
- **GD-T2 Level clear → ledger**: the "level clear" card shrinks into the result's ledger line.
- **GD-T3 Boss phase change**: N → N + 1, a new arm slides onto the chain's end and a new life lights
  at the arena's edge.
- **GD-T4 Speedrun splits → staircase**: each split's time stacks into the riser it found.
- **GD-T5 Claw machine → stage**: the cabinet glass dissolves, the two dials become the knob and the
  crank, the prize becomes the pin.
- **GD-T6 Cups lift → gems**: the shell-game cups rise and the zeros under them are the gems of map P6.
- **GD-T7 Level-select map**: the cases (z − 2, z^2 + 1, the steps cubic, A, e^z) as nodes on a world
  map; the camera flies from one level to the next.

## GD-E. Endings

- **GD-E1 The leaderboard**: TAS 0 laps (the leash), any% 1 lap, 100% 76 laps (1/16), each with the
  ledger line that earned it; "submit your own run".
- **GD-E2 The fine print assembles**: each failed rig adds one word to the theorem as the voice names
  it: "non-constant" (constant machine), "polynomial" (e^z: a last arm), forward arms only (z̄), "complex"
  (x^2 + 1 on the line). The finished statement is the final ledger line.
- **GD-E3 The hider gives up**: the last zero at radius 144 is caught as the camera pulls back and
  back; the hider's token flips to "found"; "far is not hidden".
- **GD-E4 The challenge to the viewer**: "send five zeros; my circles will find them to three digits
  in 121 laps or fewer", the hide-and-seek left open as a game.
- **GD-E5 Boss epilogue**: e^z with the pin moved to 1, lives lighting up the imaginary axis forever:
  "it only ever dodged one pin".
- **GD-E6 Level select, all stars**: every case on the world map lit, each with its staircase; the last
  node is the real toy from the shop (map P69), greyed out: "this one can't be played: it has no knob".

## GD-B. Where the look breaks

- **GD-B1 The film itself aliases**: a frame-sampled pen is a sampled count; crank faster than one lap
  per 11 frames for A's top arm and the arms visibly turn backwards and the eye miscounts (GD-M5).
  Keep laps slow on screen or use exact motion blur (map appendix: `filt.PhasorField` has it).
- **GD-B2 Don't put the finish line on the +x axis**: with real coefficients p(R) is real and positive
  for large R, so the pen *starts on* that ray and a crossing at t = 0 is missed (the check counted net 1
  instead of 2 at R = 1.2 until the ray was moved). Point map P17's ray anywhere off the real axis.
- **GD-B3 Round numbers are traps**: the cast's tidy cases put zeros on round radii (the steps cubic at
  1, 2, 3; z^5 + 1 and z^2 + 1 at 1); a scene that parks the knob on a round value parks the pen on the
  pin and the count is undefined. Pause just off (0.99, 1.01).
- **GD-B4 Rigs are fragile, so the rigged-cabinet gag must say so**: the perfect rig needs a backward
  arm *exactly* as long as the forward one; the costume implies a robust cheat, the maths says a nudge
  unrigs it (GD-M2).
- **GD-B5 Off the circle the arms stop spinning steadily**: Operation (GD-P6) and the square lassos
  (GD-P7) count on loops that are not circles; there z^k is not an arm turning at constant speed. The
  counter still works; the spirograph look does not. Say it when the circle is first bent.
- **GD-B6 Any drawn e^z is secretly a polynomial**: the screen can draw only finitely many arms, and a
  truncation has zeros. Draw enough arms that its zeros lie outside the knob's range (N = 20 puts them at
  6.5-14.2, map P65, safe for R ≤ 3).
- **GD-B7 Games imply opponents; the polynomial is not one**: the hider chooses zeros, then the machine
  is forced; nothing can bluff the counter. And speedrun scores depend on the rules (start square,
  target size); the numbers are for one rule set.
- **GD-B8 Lives counted with multiplicity**: a double zero is one hiding spot worth two lives; the HUD
  must show ×2 or the "lives" costume undercounts (map C20).

## GD-K. Crossings (citing map ids)

- **GD-K1 The rig is a toy you can buy: [GD] GD-P2 on [ARC] P90 Tusi couple and [GEO/PH] P69 shop toy.**
  A gear of half the ring's radius with the pen on its rim (r = R_ring/2, d = r) gives arms (R_ring/2)
  e^{it} + (R_ring/2) e^{−it} = R_ring cos t: the pen draws a diameter through the centre. That is the
  rigged claw machine with its constant arm missing (the pen passes *through* the pin twice a lap).
  Offset the pin and the shop toy never loops at all. Proves: the backward arm in the shop toy (B2) can
  exactly cancel the forward one; the rig exists in plastic, on one knife-edge setting.
- **GD-K2 Operation inside the tower: [GD] GD-P6 on [TOP/DY] P12 tower.** Stack the images of the
  wandering sweep's loops by sweep time: a crumpled tower whose sheet meets the pin's pole 9 times, 7
  going one way and 2 the other (✓). Proves: the tower's beads count with sign; the straight concentric
  tower is the sweep with the fewest piercings, 3 events and 5 with multiplicity.
- **GD-K3 The shell game breaks the mirror: [GD] GD-P9 on [GEO] P34 fold and the map's K3.** While a_0
  travels round the pin, the coefficients stop being real, the mirror breaks, and A's double riser at
  0.575 splits into two single risers (0.5611 and 0.5992 at a_0 = −1, where the twins sit on the real
  axis, ✓); at the end they merge again, swapped. Proves: a double jump is two single zeros sharing a
  radius, glued by symmetry.
- **GD-K4 The bot's book is the arm race: [GD] GD-P14 on [TW/DH] P29 and [2S] the Connect 4 reference.**
  Green bands are book moves (answer without drawing), amber are searches (draw a lap). Proves: the
  leash lemma replaces search everywhere except where zeros can be.
- **GD-K5 Wagon wheel heard: [GD] GD-P5 on [MU] H1 and P72.** The arm-k-is-harmonic-k picture means
  sampling the pen N times a lap is sampling a chord: harmonic 5 at 8 samples a lap folds to −3, the
  same fold the viewer met in signals. Proves: "more than 2n samples per lap" is Nyquist for the top
  harmonic.
- **GD-K6 The safe bid closes a triangle: [GD] GD-P4 on [PH] P27's 1.509 beat.** The low bid 0.5611 is
  exactly a zero of z^5 + 3z^2 − 1, where 1 = 3R^2 + R^5 lines the arms up on the real axis: the same "not
  a coincidence" as the high bid, now at the inner end. Proves: both leash bounds are tight exactly when
  the arms can line up against the constant.

## New moves for `/scene-play` (noted, not added to the skill)

| Move | Example here |
|---|---|
| Hand it to a cheater | the rigged claw machine: every rig breaks a hypothesis |
| Speedrun it | any%, TAS, 100%: the proof scored in laps |
| Lower the frame rate | the wagon-wheel count: break the observer, not the object |
