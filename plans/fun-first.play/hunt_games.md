# Hunt: games, toys and machines, worlds with rules (step 2)

Hunter's pantry: board, card, video, sports and playground games; marbles, dominoes, bricks,
chain reactions, vending machines, clocks; block-game circuits, cellular automata, ant farms.
Engines from `engines.md` (E1 beams, E2 Nim, E3 winding, E4 Langton's ant, E5 wagon wheel).

Truth checks were run in NumPy (script in the session scratchpad, numbers quoted below):
Langton's ant highway onset and footprint, Kayles' Grundy period, Nim state counts, the
DFT clock-hand sums, the clock sampled every 59 minutes, the turntable strobe dot counts,
the domino delay, and winding counts for zeros and poles. Anything not computed is
marked **unchecked**. Real products and games are named only as references; every
animation would draw a generic version in the phasor look.

22 pairings: E1 ×4, E2 ×6, E3 ×4, E4 ×4, E5 ×4. **Metaphor** flags are kept in so the fit
test can throw them out.

---

## E1. Many private beams from one array (the beam weights are the DFT)

### E1-a. Eight clocks, set eight ways: the clock shop (vehicle / new picture)
- **Mapping:**
  - speaker n's phase → a clock hand on an 8-hour dial
  - beam k → set clock n to hour n·k (mod 8)
  - what a listener in direction m hears → turn clock n back by n·m hours, then add the
    hands tip to tail
  - silence → the hands close into a polygon (a star {8/j}) and add up to nothing
  - full volume → all hands point the same way, a straight line 8 long
- **Fun:** play-along (the viewer sets the clocks and predicts where the line will be
  straight); a joke the maths makes: seven ways of setting the clocks give *nothing* in this
  seat, one gives everything.
- **Dumb, delightful moment:** a wall of eight cuckoo clocks; you walk past and exactly one
  setting makes all eight cuckoos pop out together. In every other seat they pop out in a
  closed star and cancel to silence.
- **Escalation:** the table of all 8 settings × 8 seats is the DFT matrix; each row's star
  polygon {8/k}; then 8 songs at once, one per setting, each clock wearing eight hands.
- **Where it breaks:** real clocks all run one way at one speed. At another pitch the clocks
  run at another speed, the stars stop closing and beams smear (the second half of the
  worked card).
- **Truth:** checked: for N = 8, the summed hands for beam 0 are [8, 0, 0, 0, 0, 0, 0, 0]
  across the eight beam directions (the clock sum is the exact array sum, not a metaphor).
  Draws with `ac.PhasedArray`, `ac.Directivity`; clocks are phasors, so arrows chained tip
  to tail.

### E1-b. A rhythm game where the "perfect" line tilts (vehicle)
- **Mapping:**
  - a lane on the note highway → a speaker
  - a note's arrival time in lane n → that speaker's delay
  - the line of simultaneous "PERFECT!" hits → the wavefront
  - tilting the hit line → steering the beam
- **Fun:** play-along (you can "play" a beam); stakes (miss the timing, lose the beam).
- **Dumb moment:** the chart is a staircase of notes. A listener standing off to the side
  hears all eight notes land as one huge chord. Straight ahead, you hear a drum roll.
- **Escalation:** this game uses *true delays*, so it steers every pitch the same way. The
  DFT beams use *phase*, which is cheaper and smears with pitch. Same game, two scoring
  rules; the difference is the squint problem, and it matters for headphones.
- **Where it breaks:** a rhythm chart is clicks. The DFT's perfect orthogonality (beam k
  silent in seat m) holds for one pure tone only, so "private channels" needs the pure-tone
  version, not the click version.
- **Truth:** delay-and-sum is exact for clicks: a straight line of arrival times is a plane
  wavefront. The orthogonality is checked (as in E1-a).

### E1-c. A domino delay line rings eight bells (stunt)
- **Mapping:**
  - domino chain length to bell n → delay n·τ
  - the bells → the speakers
  - one push → one click from the array
  - which spot hears one CLANG and not a ragged rattle → the beam direction
- **Fun:** absurd scale, suspense (do the eight bells ring "together" from where we stand?).
- **Dumb moment:** the camera at the beam angle hears one clang; a camera ten degrees off
  hears *ding-ding-ding-ding-ding-ding-ding-ding*.
- **Escalation:** add a second set of chains with the opposite staircase: two beams from one
  push; put a microphone at each and race them.
- **Where it breaks:** dominoes are hopelessly slow for sound. That is the joke and the honest
  edge.
- **Size:** a domino wave runs at about 1.2 m/s with 1.5 cm spacing, so one domino is
  τ ≈ 12.5 ms. To steer 30° with one extra domino per bell: d = τ·c / sin 30° ≈ 0.0125 ×
  343 / 0.5 ≈ **8.6 m between bells**: eight bells along 60 m, a football pitch. Chains:
  0 to 7 extra dominoes, about 28 dominoes of delay in all (plus the feed to make all eight
  chains start together, about 8 × 8 m ≈ 64 m of dominoes ≈ 4,300 dominoes at 1.5 cm).
  Spacing that is far more than a bell's wavelength gives grating lobes for a pure tone. For a
  click it only means a few more angles where the clangs line up again; worth showing.
  **Unchecked**: domino speed depends on spacing; measure or cite.

### E1-d. The wave rule world: a cellular automaton that makes beams (new picture / vehicle)
- **Mapping:**
  - the grid → the air; each cell holds a height (real number), not just on/off
  - the rule "new = 2·me − old + c²·(neighbours − 4·me)" → the wave equation, one step
  - eight cells pulsed with clock-hand phases → the array
  - the beam → a stripe of loud cells that marches out
- **Fun:** a joke the maths makes: a rule as small as the Game of Life's draws a radio
  station's beam. Play-along: "here are the 8 starting phases, where will it go?"
- **Dumb moment:** start with Conway-style black and white cells and a glider; swap the rule
  for the wave rule and the same eight cells throw a beam across the board.
- **Escalation:** walls in the grid (the room), a head-shaped blob in the grid (shadowing,
  the headphone direction), two arrays fighting.
- **Where it breaks:** a "real" CA has a finite set of states; this one has real numbers, so it
  is a cellular automaton in name only. Also grid dispersion: very short waves go
  diagonal-dependent (the cells show).
- **Truth:** the update is the standard finite-difference wave equation (exact up to
  dispersion). Draws with `pde.Field`, `ac.Interference`.

---

## E2. Nim: a whole game won by one bit-rule

### E2-a. Make every brick have a twin (vehicle)
- **Mapping:**
  - a pile → a tower built from bricks of length 1, 2 and 4 (its binary digits)
  - XOR = 0 → every brick size appears an even number of times across all towers
  - a winning move → take bricks from one tower so every size has a twin again
  - your opponent's move → always breaks at least one pair (you can't remove a brick
    without unpairing it)
- **Fun:** play-along (the viewer plays the bot from home in seconds); stakes (you vs. the
  rule).
- **Dumb moment:** the "unbeatable bot" is a child pairing bricks by size, no thinking.
- **Escalation:** Kayles (knock down one pin or two neighbouring pins from a row of bowling
  pins) is *secretly a Nim tower*. Every impartial game is (Sprague–Grundy), so a row of n
  pins is worth a tower of height G(n). G(n) for Kayles is periodic with period 12 from
  n = 71 on.
- **Where it breaks:** the bricks find the XOR; finding *which* tower to cut needs one more
  look (the tower with the biggest unpaired brick).
- **Truth:** checked: Nim(3, 4, 5) has 120 positions and 18 losing ones (XOR 0). Kayles'
  Grundy values G(0..24) = 0 1 2 3 1 4 3 2 1 4 2 6 4 1 2 7 1 4 3 2 1 4 6 7 4; the last break
  of period 12 is at n = 70, none up to 200 after it.

### E2-b. A three-switch marble toy that never loses at Nim (stunt)
- **Mapping:**
  - one column of binary digits (the 1s, the 2s, the 4s) → one flip-flop toggle on a
    marble run
  - a 1 in that column → drop one marble through that toggle
  - the toggle's final side → that bit of the XOR
  - all toggles left → you're in a losing position, pass the turn with a sigh
- **Fun:** challenge ("can a toy with no memory beat you?"), a joke (the toy is a parity
  counter and nothing more).
- **Dumb moment:** you drop five marbles for (3, 4, 5), clack-clack-clack, and the toy shows
  "010": take 2 from the pile of 3.
- **Escalation:** bigger piles need only one toggle per binary digit (piles up to 1,000 need
  10 toggles); compare with a lookup-table bot that needs one box per position.
- **Where it breaks:** the toy tells you the XOR, not the move. Turning it into "take 2 from
  pile 1" needs a few more gates (or you).
- **Size:** piles up to 7 → **3 toggles**, at most 3 × 3 = **9 marbles** a turn; for (3, 4, 5)
  it's 2 + 1 + 2 = 5 marbles. Generic marble-logic toys (Digi-Comp II, Turing Tumble are the
  references) really have such toggles. **Truth:** a toggle is a mod-2 counter, so this is
  exact.

### E2-c. Block-game redstone Nim machine (stunt; the direct 2swap echo)
- **Mapping:**
  - piles → three 3-bit lever banks
  - XOR → redstone XOR gates (6 of them for s = a ⊕ b ⊕ c)
  - "which pile and how many" → highest bit of s (a small priority encoder), then pile ⊕ s
  - the bot's move → lamps
- **Fun:** stakes, and the Connect 4 parallel the person loves: no search, just wires.
- **Dumb moment:** a lamp lights "TAKE 2 FROM PILE 1" a few ticks after you pull a lever.
- **Escalation:** the search bot for the same game would need 120 states remembered (a
  lookup table) and grows as the product of pile sizes. The wire bot grows as the *sum of
  their bit-lengths*.
- **Where it breaks:** a real block game's redstone is slow and fussy, and that is part of
  the charm.
- **Size (unchecked, rough):** 6 XORs for s, 3 more for the target pile ⊕ s, a priority
  encoder and selection logic of ~10 gates: ~20–25 gates × ~30 blocks a gate, plus wiring:
  **about a thousand blocks**. Generic block world, not any game's art.

### E2-d. A domino computer you have to re-stand every turn (stunt)
- **Mapping:**
  - XOR → two domino chains that meet head-on and annihilate (the standard domino XOR)
  - inputs → you knock over the chains for the 1-bits
  - output → which end-chains fall
- **Fun:** absurd scale, a joke (the opponent who must be rebuilt after each move), suspense.
- **Dumb moment:** you win a Nim game against the domino computer only because it takes an
  hour to set up its next move; then it beats you anyway.
- **Escalation:** "Nim wins by a rule simple enough for *dominoes*": compare with chess or
  Connect 4, which nothing this size could play.
- **Where it breaks:** single use; and a domino XOR is fiddly (timing of the collision).
- **Size (unchecked, scaled):** the reference build (a 4-bit adder of ~10,000 dominoes,
  Matt Parker and volunteers, 2014; check the figure) is roughly 10 gate-equivalents, so
  ~1,000 dominoes a gate with its wiring. Nim(3, 4, 5) XOR alone is 6 gates → **~6,000
  dominoes**, and the full move-finder ~20,000. Just the XOR read-out is the honest stunt.

### E2-e. The matchbox bot vs. the rule bot (stunt with stakes)
- **Mapping:**
  - a lookup-table bot → one matchbox per position, beads for each move (the historic MENACE
    learnt noughts and crosses with about 304 boxes; check the figure)
  - Nim(3, 4, 5) → 120 boxes, trained over many games
  - the rule bot → no boxes, one sentence
- **Fun:** a race/bet (who becomes unbeatable first?), absurd scale (a wall of matchboxes).
- **Dumb moment:** the matchbox bot has a bead count running over hundreds of games while the
  rule bot sits there with a note card that says "XOR".
- **Escalation:** add one pile of 10: the table needs 120 × 11 = 1,320 boxes; the rule card
  doesn't change. This is exactly "search vs. rule" from the Connect 4 video.
- **Where it breaks:** a learning bot is a different idea (learning) from the lookup table;
  keep them apart or it is muddled.
- **Size:** 4 × 5 × 6 = **120 matchboxes** (checked), of which 18 are "you are lost" boxes.

### E2-f. A one-tonne arcade machine that plays Nim (historical stunt / cold open)
- **Mapping:** a relay cabinet at a world's fair, lamps for objects, the visitor plays it.
  Reference: the Nimatron (1940 New York World's Fair), and Nimrod (1951). The animation
  draws a generic cabinet.
- **Fun:** stakes (thousands of fairgoers losing to a box), a joke (a room-sized machine for
  a rule that fits on three marble toggles; see E2-b).
- **Dumb moment:** a cut from the one-tonne relay cabinet to the three-switch marble toy doing
  the same job.
- **Escalation:** smaller and smaller machines doing the same game: cabinet → redstone →
  dominoes → marbles → a child with bricks.
- **Where it breaks:** history is not maths; it's a frame, not a model.
- **Truth:** **unchecked** history (weight, games played, win rate, all to cite before use).

---

## E3. Counting hidden zeros from the fence

### E3-a. Complex Minesweeper (vehicle / game)
- **Mapping:**
  - the fogged board → the complex plane, colours hidden
  - a mine → a zero of f
  - drawing any loop → the board reports the number of phase-wheel turns along it
  - a pole → an **anti-mine** (counts −1)
- **Fun:** challenge (find all mines in the fewest loops), play-along, a joke the maths makes:
  a loop round a mine and an anti-mine reads 0, a trap square that looks empty.
- **Dumb moment:** you draw a gigantic loop around the whole board and it says "5", because a
  degree-5 polynomial always has exactly 5 mines (the Fundamental Theorem of Algebra as a
  game rule).
- **Escalation:** cut a loop in two and the counts add, so bisect to find mines (a quadtree:
  real root-finding); then anti-mines; then a mine on your own fence ("BOOM": the count is
  undefined).
- **Where it breaks:** real Minesweeper counts the 8 neighbours; here you pick any loop, which
  is more powerful. Generic game, not the Windows art.
- **Truth:** checked: for (z−1)(z+i)(z−0.3−0.2i) a circle of radius 2 turns 3.0 times, a small
  circle around 0.3+0.2i turns 1.0; (z−0.5)/(z+0.5) inside |z| = 1 turns 0.0 (mine +
  anti-mine). Draws with `cx.DomainColoring`, `calc.LoopIntegral`.

### E3-b. A toy train with a weathervane (vehicle)
- **Mapping:**
  - the track → the closed loop
  - the vane on the train → the direction of f(z) (the colour under the train)
  - full spins of the vane in one lap → zeros inside
  - a zero on the track → the vane spins infinitely fast: derailment
- **Fun:** suspense (will the vane spin?), a joke (count passengers without opening the station).
- **Dumb moment:** the train derails when you lay a track straight over a zero.
- **Escalation:** squeeze the track (homotopy): the count only changes when the track crosses
  a zero, so you can sweep the track to *find* them.
- **Where it breaks:** a vane points in one direction, but f also has a size; the train ignores
  it (that's fine for counting, and the point).
- **Truth:** exact (it is the definition of the winding number along the loop).

### E3-c. Spirograph proves the Fundamental Theorem of Algebra (new picture / stunt)
- **Mapping:**
  - f(Re^{it}) = Σ a_k R^k e^{ikt} → a chain of n gears/arms turning at speeds 1..n
    (a spirograph / epicycle toy)
  - the drawn curve → the image of the circle
  - loops round the centre pin → zeros inside the circle
  - big R → the biggest, fastest arm wins → the pen goes round n times
  - tiny R → the constant arm wins → 0 times
- **Fun:** play-along (a toy many people owned), a joke (a children's drawing toy proving a
  theorem Gauss cared about).
- **Dumb moment:** turn the radius knob up slowly; somewhere in between the loop count jumps,
  and each jump is the circle passing over a zero.
- **Escalation:** the jumps happen one at a time, from 0 to n, so there are n zeros: the FTA.
- **Where it breaks:** a real spirograph has fixed gear ratios and no "radius knob";
  this is an idealised linkage (arm lengths |a_k|R^k change with R).
- **Truth:** checked: z⁵+3z²+1 winds 5.0 times on |z| = 3 and 0.0 on |z| = 0.3. Draws with
  `geo.ParametricCurve` plus chained arrows.

### E3-d. Tetherball: the dog on a leash (vehicle for Rouché)
- **Mapping:**
  - the pole → 0
  - the owner walking → g(z) round the loop
  - the dog → f(z) = g(z) + small
  - the leash → the small part
  - rope wraps round the pole → winding number
- **Fun:** a playground rule ("if your leash is shorter than your distance from the pole, you
  and the dog wrap it the same number of times").
- **Dumb moment:** the dog runs crazy circles yet the wrap count never changes.
- **Escalation:** Rouché counts zeros of an ugly polynomial by comparing it with a simple one
  (z⁵ dominates on the big circle → 5 zeros).
- **Where it breaks:** a real tetherball rope wraps on a pole of thickness; also this is the
  image plane, one step removed from where the zeros live (needs a split screen).
- **Truth:** exact (Rouché's theorem; "dog on a leash" is its textbook nickname).

---

## E4. Langton's ant: two rules, chaos, then a highway

### E4-a. A robot on a floor of Othello discs (stunt)
- **Mapping:**
  - the grid → a floor of two-coloured discs, all white side up
  - the ant → a small toy robot that turns right on white, left on black, flips the disc,
    steps
  - the highway → a diagonal strip of discs marching off the board
- **Fun:** suspense and stakes (bet when it escapes), absurd scale.
- **Dumb moment:** two hours of a toy robot clearly lost, then it leaves in a straight line.
- **Escalation:** two robots; then multicolour discs (RL → LLRR, symmetric worlds).
- **Where it breaks:** the floor is finite and the highway is forever; a real robot drifts.
- **Size:** checked: the highway starts at step ≈ 9,975 (displacement (−2, +2) every 104
  steps from then on). The ant has visited **1,376 cells** by then (bounding box 49 × 45),
  717 of them black. Each highway period adds ~22 cells. So ≈ **1,400 discs** to the start of
  the highway, ~2,500 for 50 highway periods: about **22 Othello sets** of 64 discs, or 40
  at a full 49 × 45 floor. At one step a second: 2 h 46 min before the highway.

### E4-b. A pinball lost in a field of flipper paddles (vehicle / new picture)
- **Mapping:**
  - each cell → a two-way paddle that deflects the ball right or left and flips over as the
    ball passes (a "flipping rotator")
  - the ball → the ant
  - the highway → the ball escaping in a straight line
- **Fun:** a joke (the worst pinball table ever: 10,000 bounces, then it leaves); "can't stop
  seeing it".
- **Dumb moment:** the slow-motion replay of 10,000 bounces in 10 seconds.
- **Escalation:** the ant is the "flipping rotator" model of a lattice gas; a whole family of
  mirror models (fixed mirrors, flipping mirrors) with different fates.
- **Where it breaks:** a real ball bounces at speed and loses energy; this one moves one
  square per tick on a grid.
- **Truth:** exact rewording of the ant's rules (a deflector that alternates R/L as it
  flips). **Unchecked:** whether to name it "flipping rotator model" without a citation check.

### E4-c. Place your bets: an ant race (stakes / play-along)
- **Mapping:** several ants started on slightly different floors (a few black cells
  pre-placed) → horses; the "finish" → reaching a highway.
- **Fun:** stakes, suspense, a joke the maths makes: nobody can prove every horse finishes (it
  is an open problem; it *is* proved the trajectory is unbounded, Cohen–Kong).
- **Dumb moment:** one horse that never seems to leave (a hard starting floor); the
  commentator has to admit maths can't say if it ever will.
- **Escalation:** the open problem itself; a gallery of turmites.
- **Where it breaks:** the race is fair only as a metaphor of "time to highway"; the timings
  are real if computed.
- **Truth:** mostly **unchecked** (needs a sweep over seeds to find slow and fast ones); the
  unboundedness theorem is a known result to cite.

### E4-d. A block-game ant farm (stunt)
- **Mapping:** a block world with two block colours; a little machine (pistons and observers
  in the reference game) that does the two rules → the ant.
- **Fun:** the 2swap echo again, absurd scale.
- **Dumb moment:** the highway runs out past the edge of the loaded world.
- **Where it breaks:** the game's loaded area; slow ticks.
- **Size:** same footprint as E4-a, ~1,400 blocks flipped before the highway; the machine
  itself is **unchecked** (people have built it; size unknown to me).
- Overlaps E4-a; keep the better one.

---

## E5. Fast looks slow or backwards (sampling folds frequencies)

### E5-a. Photograph a clock every 59 minutes (stunt / play-along)
- **Mapping:**
  - the clock → two signals at two frequencies (1 turn/hour, 1 turn/12 hours)
  - one photo every 59 min → the sampling rate
  - what the time-lapse shows → the folded (aliased) frequencies
- **Fun:** a joke the maths makes: in the time-lapse the **minute hand runs backwards and the
  hour hand forwards, and faster**. Play-along: anyone can do it with a phone.
- **Dumb moment:** the "slow" hand overtaking the "fast" one, in opposite directions.
- **Escalation:** 61 minutes: both forwards, the hour hand still faster; 55 minutes: the minute
  hand back 30°/frame. Fold diagram (frequency wrapped on a circle).
- **Where it breaks:** nothing really; a nearly perfect stunt.
- **Truth:** checked: every 59 min the minute hand moves −6.0°/frame, the hour hand +29.5°/frame;
  every 61 min +6.0° and +30.5°; every 55 min −30.0° and +27.5°.

### E5-b. The turntable's strobe dots (vehicle / machine that really does the maths)
- **Mapping:**
  - the rings of dots on the platter's rim → a spinning signal of known frequency
  - mains-powered lamp flicker (100 or 120 flashes/s) → the sampling rate
  - a ring that stands still → frequency an exact multiple of the sample rate (folds to 0)
  - a ring that drifts backwards → you're slightly slow
- **Fun:** a machine designed on purpose to fool your eyes; "can't stop seeing it".
- **Dumb moment:** the speed dial being tuned until the dots freeze, a 1970s ritual.
- **Escalation:** one ring per speed and mains frequency; then wagon wheels, helicopter blades.
- **Where it breaks:** LED lamps may not flicker at mains frequency; then no dots stand still.
- **Size / truth:** checked: 180 dots for 33⅓ rpm at 100 flashes/s, 216 at 120 flashes/s;
  45 rpm needs 133.3 at 100 flashes/s (not whole, so a real platter compromises or uses a
  different ring; worth checking real platters).

### E5-c. Zoetrope: a Victorian toy that is a sampler (vehicle)
- **Mapping:** slits → shutter; slit rate → frame rate; the strip of pictures → the signal;
  put a spinning spoked wheel inside → the wagon wheel effect in a toy from the 1830s.
- **Fun:** play-along (make one from a cereal box), a joke (the wagon-wheel effect is older than
  film).
- **Dumb moment:** a zoetrope whose drawings show a wheel turning forwards, which spins
  backwards when the zoetrope turns faster.
- **Escalation:** a 3D zoetrope with a strobe light (generic; real ones exist at museums);
  dripping water under a strobe that seems to fall upward (physics family overlap).
- **Where it breaks:** a zoetrope has few frames (12–24 slits) and blurs.
- **Truth:** exact (an 8-spoke wheel at 2.9 rev/s filmed at 24 fps steps −0.033 spoke a frame,
  backwards; 3.0 rev/s freezes; 3.1 creeps forwards; checked).

### E5-d. A game show prize wheel on camera (stakes / play-along)
- **Mapping:** the prize wheel → a signal; the broadcast frame rate → the sampling rate;
  "which prize did the camera say it landed near during the spin?" → aliased motion.
- **Fun:** stakes (bet on the spin direction you'll see on TV), play-along.
- **Dumb moment:** the contestant's wheel spins forward in the studio and backwards on screen.
- **Escalation:** the viewer computes the folded speed before seeing it.
- **Where it breaks:** a wheel slowing down passes through all aliases (forwards, freeze,
  backwards, freeze); that's actually the best beat, not a flaw.
- **Truth:** same arithmetic as E5-c; mostly a costume for E5-c, so likely merges.

---

## Notes for the fit test
- Strongest by "really does the maths": E1-a clocks, E2-a bricks (+ Kayles), E2-b marble
  toggles, E3-a Minesweeper, E3-c spirograph, E4-a Othello floor, E5-a clock time-lapse,
  E5-b turntable dots.
- Natural pairs: E2 has a whole ladder of stunts (E2-f → E2-c → E2-d → E2-b → E2-a), all the
  same rule on smaller and smaller machines; a quest arc ("the smallest machine that never
  loses at Nim") falls out of it.
- E1-a (clocks) and E5-a (a clock photographed) both use clocks as phasors: a possible shared
  costume if two cards are made.
- Merge candidates: E4-d into E4-a; E5-d into E5-c.
- Weakest: E2-f (history frame, not a model), E4-c (needs a seed sweep to be real),
  E1-c (honest but ridiculous; the grating-lobe caveat needs care).
