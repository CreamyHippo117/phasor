# Fit test (step 3)

Run: /scene-play, deep, no topic (2026-12-31). Fit tester: a fresh agent that wrote none of
the pairings. Inputs: `engines.md` (E1-E5), the four hunts (93 pairings, plus E6-E16 found
by the backwards hunter), `kit/TASTE.md`, the skill.

Method: each pairing went through the five tests of step 3. Pairings that found the same look
were merged; pairings that failed as a card but had one great moment were **folded** into a
survivor as a beat (marked "folded" below). Every number a survivor relies on was recomputed
independently in `fit_checks.py` (plain NumPy, no scipy, about 10 s:
`python3 plans/fun-first.play/fit_checks.py`); the hunters' scripts were not reused. Anything
not recomputed is marked **unchecked**.

Variety rule used: at most two cards per engine (E1 gets three because one is a crossover with
E5 and the person's real project is directional-hearing headphones), every role represented,
no pantry family more than twice.

## Corrections to the hunts (found by re-checking)

- **B6 soap:** a 2 × 1 rectangle has only *one* soap shape (3.732). The "3.732 vs 4.464, soap
  shows the one 20 % too long" claim is false: the second shape's middle bar would have
  length 1 − 2/√3 = −0.155, so it does not exist for aspect ratios above √3. Use a 1.5 × 1
  rectangle: 3.232 vs 3.598 (11 % longer), both real.
- **E3-c spirograph / radius knob:** "the jumps happen one at a time, 0 to n" is false for
  polynomials with real coefficients: complex zeros come in conjugate pairs with the same
  modulus, so the count jumps by two. z⁵ + 3z² + 1 gives 0, 2, 2, 5 turns at R = 0.3, 0.8,
  1.2, 3 (zero radii 0.575 ×2, 1.415 ×2, 1.509). Use complex coefficients for single jumps.
- **E1-c domino bells:** "a few more angles where the clangs line up again" is wrong for one
  click; an impulse has no grating lobes (only a repeating tone does).
- **P5 karaoke:** L − R of a stereo *mix* cancels centre panning, a direction in the mix, not
  in the room; the head does not subtract. The N = 2 DFT beat survives; the karaoke does not.
- **P2 ripple tank:** far field starts at about (8·λ/2)²/λ ≈ **19 cm**, not 13 cm.
- **L:1.4 / P5 "phase cues fail above ~1 kHz because of grating lobes":** the arithmetic is
  right (d = λ/2 at 953 Hz), but the duplex-theory link is a textbook claim, not derived here.
- Minor: Kayles' last exception to period 12 is at n = 70 (confirmed); party map 17 % (hunter
  16 %, different room placement); Langton onset 9,977 (hunters 9,975-9,977).

---

## Survivors (14)

### 1. A traffic cone is a whisper telescope at 1 kHz and useless for bass, so how could headphones ever point?
- **Engine:** "An opening (or array) only picks out a direction once it is wider than the
  wavelength, because from the side its far edges hear the sound out of step and cancel; the
  far-field pattern is the Fourier transform of the opening." **Surprise:** the same cone is
  a torch at high pitch and a plain hole at low pitch; and then a twist: two microphones a
  fingertip apart *can* point at bass, by subtracting, at a price.
- **Looks and roles:** cupped hand and a traffic cone as ear trumpets (vehicle); your own head
  as a two-microphone array, the N = 2 DFT (sum beam / difference beam) (vehicle continued);
  the opening and its pattern as a Fourier pair (new picture, where the beauty lives).
- **Mapping:** cone mouth -> a circular piston of radius a; pitch -> ka; how much the cone
  favours straight ahead -> directivity factor Q; ears -> two elements 18 cm apart; turning
  your head -> steering; a differential pair -> a cardioid microphone.
- **Fun:** challenge (hear a whisper across a park with a cone) and play-along (cup your
  hands, hum low then high). **Dumb fun moment:** the 70 cm cone makes a 1 kHz whisper 16 dB
  louder, then you hum a bass note into it and it does almost nothing (Q 2.6 at 200 Hz, a
  plain wall gives 2). Then two mics 1.5 cm apart beat the cone at 200 Hz (Q 3.0) and the
  joke lands: they are 19 dB quieter, so they hiss.
- **Escalation:** hand -> cone -> head -> "many small ears": an array on a headband (E1 run
  backwards), and the honest headphone trade-off between size, bass and noise.
- **Where it breaks:** a cone is a horn without a baffle, not a piston in a wall, so the
  numbers are a model; the head is not transparent (head shadow and the outer ear give
  level and spectral cues a bare two-mic array lacks), which is how people beat the cone of
  confusion.
- **Truth:** checked: Q = (ka)²/(1 − J1(2ka)/ka) with J1 by quadrature, confirmed by
  integrating the pattern directly (cone at 1 kHz: 40.4 both ways). Hand (10 cm): Q 2.0 at
  300 Hz, 9.0 at 3.4 kHz, 82 at 10 kHz. Cone (70 cm): 2.6 at 200 Hz, 3.7 at 300 Hz, 40 at
  1 kHz, first null 37° at 1 kHz, 9° at 4 kHz, none at 300 Hz. Earbud (4 cm): 2.0 at 1 kHz.
  Head: ITD max 525 µs, d = λ/2 at 953 Hz. Differential pair 1.5 cm: Q 3.00 at 200 Hz,
  −19.2 dB vs one mic; Q 2.5 at 4 kHz. Unchecked: real cone vs piston (within a few dB?).
- **Sources:** B10, L:1.4, P5 (head beat only), and the differential pair added by the fit
  tester. The person's original ask ("why big sources beam", directivity factor) is this card.

### 2. Your hallway light switches can play perfect Nim
- **Engine:** E2, "Nim is won by making the XOR of the piles zero, because from XOR zero every
  move breaks it and from non-zero some move restores it." **Surprise:** a whole game tree
  collapses to a parity rule a machine with no memory can follow.
- **Looks and roles:** a quest, "the smallest machine that never loses": a wall of 120
  matchboxes (the lookup-table bot) against one sentence; then smaller and smaller parity
  machines (stunts): a hallway light with a switch at every door, sunglasses and cellophane, a
  three-toggle marble toy, a billiard-ball computer, and finally one hand. The vehicle that
  explains it: bricks of length 1, 2, 4 where every size must have a twin (or a dance floor
  where equal groups pair off). The beauty: the whole of three-pile Nim as one plaid skyline
  (new picture).
- **Mapping:** pile -> a tower of binary bricks; XOR 0 -> every brick size paired; a bit
  column -> one lamp (or one light window, one toggle); a pile with that bit -> one switch
  on that lamp's circuit; losing position -> the house goes dark; positions (a, b, c) ->
  points above a city grid whose roofs are c = a XOR b.
- **Fun:** stakes (you vs. the house), challenge, absurd smallness. **Dumb fun moment:** "the
  house is dark, so I'm winning"; and the laugh, nim-sum 4 in finger binary is the middle
  finger.
- **Escalation:** the skyline's surprise: from any winning position there are always 1 or 3
  winning moves for three piles, never 2 (the piles with the top bit of the XOR set, an odd
  number). Kayles (bowling pins) is secretly a Nim tower (Sprague-Grundy). Absurd scale the
  other way: 1,000 piles of up to a million need 20,000 people raising hands, against a game
  tree of 10^6000 positions. Carry vs. no carry: a toggle that kicks the next toggle is a
  binary counter; without the kick it is Nim-addition.
- **Where it breaks:** the machines compute the XOR, not the move (finding the pile needs one
  more look: the pile holding the biggest unpaired brick); cellophane is half-wave for one
  colour only, so with white light the windows go coloured instead of dark (the next beat:
  a filter); the billiard-ball computer loses all precision in about seven collisions.
- **Truth:** checked: brute force over piles < 8, losing positions = XOR 0 (all 512); piles
  < 32: 23,808 positions with one winning move, 7,936 with three, none with two; Nim(3,4,5)
  120 positions, 18 losing; Kayles G(0..24) as the hunters quoted, last exception n = 70
  (checked to 200); Jones calculus: 0-4 half-wave plates give 0, 1, 0, 1, 0 through a crossed
  analyser; two sheets at 450/550/650 nm transmit 0.41/0/0.22 (the colour break);
  1e-9 × 20⁷ = 1.3 (the 2L/r growth factor is a textbook estimate, unchecked by simulation).
  Unchecked: redstone size (~1,000 blocks), the matchbox-bot history (MENACE ~304 boxes), the
  Nimatron (1940) details.
- **Stunt sizes:** hallway, three piles < 16: 4 lamps × 3 switches (8 three-way + 4 four-way).
  Sunglasses: 3 windows, at most 9 sheets for piles < 8. Marble toy: 3 toggles, at most 9
  marbles a turn (5 for (3,4,5)). Matchboxes: 120.
- **Sources:** L:2.2 + P11 (merged), G:E2-a, L:2.1, G:E2-b, P7, P9, L:2.3, G:E2-e, G:E2-f,
  G:E2-c, A2.1 (beauty beat), A2.2 (one number, folded).

### 3. Twenty-two footballers are the zeros of a polynomial, and a red card changes the answer from 22 to 21
- **Engine:** E3, "the number of zeros inside a loop equals how many times the colour wheel
  turns as you walk it, because each zero inside adds one turn of phase and each outside
  none." **Surprise:** you count what is inside without looking inside.
- **Looks and roles:** a football pitch: players are zeros, you walk the touchline pointing at
  every player at once (vehicle, and it is the proof: the phase of a product is the sum of
  the pointing angles); the domain colouring of the pitch (new picture, the prism look);
  the plane unrolled into a polar strip where every zero is the birth of a new colour stripe
  (new picture).
- **Mapping:** player -> zero; f = product of (z − player); your arm toward a player ->
  arg(z − player); total arm turns in one lap -> zeros inside; away team -> poles (you point
  away from them); a player on the touchline -> a zero on the contour.
- **Fun:** play-along (walk round your table pointing at a mug: one spin; at the fridge in
  the next room: a wobble and back) and a joke the maths makes. **Dumb fun moment:** make the
  away team poles and the touchline reports 11 − 11 = 0: the polynomial calls it a draw.
- **Escalation:** cut the loop in two and the counts add (search by halving, like
  Minesweeper with any loop you like); grow a circle with a radius knob and watch the count
  step up (the Fundamental Theorem of Algebra: the biggest arm wins on a big circle);
  Rouché's dog on a leash; then e^z − z, where nobody knows where the players are.
- **Where it breaks:** a substitute warming up on the touchline makes the count undefined
  (your arm whips round); for functions with no factor list the pointing proof becomes a
  limit; |f| along the touchline is around 10^40, so only the phase can be drawn.
- **Truth:** checked with my own random positions: 22.000 turns, 21.000 after one walks off,
  0.000 with the away team as poles; radius knob for z⁵ + 3z² + 1: 0, 2, 2, 5 turns at
  R = 0.3, 0.8, 1.2, 3 (steps of two at conjugate pairs; see corrections).
- **Sources:** A3.1, L:3.1, G:E3-a, G:E3-b, G:E3-c, A3.2, G:E3-d + L:3.2 (folded as the
  Rouché beat).

### 4. The pendulum-wave desk toy plays its show backwards halfway through, and that is the same reason speaker arrays grow ghost beams
- **Engine:** E5 in space crossed with E1: "samples spaced too far apart cannot tell a fast
  wave from a slow one, because adding a whole turn per sample changes nothing", so a phase
  ramp past half a turn per element points the other way (grating lobe = spatial aliasing).
  **Surprise:** two unrelated things are secretly the same (a desk toy's palindrome and a
  beam's ghost).
- **Looks and roles:** the pendulum-wave toy (vehicle; one object, two jobs: the pendulums
  are samples of a wave whose spatial frequency grows steadily, and the same phases are the
  recipe that steers a speaker array); the lighthouse stunt: one speaker per pendulum, one
  tone, each speaker's phase taken from its pendulum, and the beam sweeps the room; the beam
  fan (angle against pitch, with ghosts entering above c/2d) as the new picture.
- **Mapping:** pendulum k -> element k; the phase step between neighbours (grows 1 turn per
  show) -> the steering ramp; "two rows" moment (half a turn per pendulum) -> the endfire
  beam and the Nyquist point; second half of the show -> the mirrored beam; a CD's rainbow
  -> the first ghost of an unsteered array, per colour.
- **Fun:** play-along (rewatch any pendulum-wave video: it is a palindrome) and a joke the
  maths makes. **Dumb fun moment:** the jogger who hits every green light on a road timed for
  cars, because they arrive exactly one cycle late at every light (a grating lobe in running
  shoes); and the stadium wave told to go clockwise that is seen going anticlockwise.
- **Escalation:** the Mexican wave cannot beam its shout: a delay ramp points somewhere only
  if it runs faster than sound, and real waves are 29 times too slow; then the person's
  headphones: mics must sit closer than half a wavelength, or the array hears ghosts.
- **Where it breaks:** the toy draws the recipe, it does not radiate (pendulums swing at
  different frequencies; only their phase pattern is borrowed); the palindrome is exact only
  for small swings; the "orderly" moments are the simple-fraction ramps (1/2, 1/3 turn), of
  which the DFT rows are a subset, not "exactly the DFT beams" as P1 claimed.
- **Truth:** checked: positions at T − t equal positions at t, velocities opposite (three
  times tested); lighthouse with 15 speakers at λ/2: a mic at +20° hears the beam once per
  show at t ≈ 10-11 s, one at −50° at t ≈ 37 s; jogger 200 m lights, 60 s cycle, design
  12.5 m/s: 2.63 m/s arrives in phase at all ten lights, 7 m/s does not; 300° per seat looks
  like −60°; CD at 1.6 µm: 14.5°, 20.1°, 25.9° for 400/550/700 nm; Mexican wave 343/12 = 29.
- **Sources:** P1, P22, L:5.1, L:1.2, L:1.5 + A1.3 (the Mexican-wave half, folded), A1.2, P3.

### 5. A person flipping floor tiles by two rules wanders for five and a half hours, then marches off in a straight line, and nobody can prove they always will
- **Engine:** E4, Langton's ant: chaos for about 10,000 steps, then a period-104 highway, from
  an empty grid (observed, not proved). **Surprise:** order from nowhere, and an open problem
  a child can run.
- **Looks and roles:** one person on a 50 × 50 floor of two-sided tiles (stunt, real
  patience); a wall of ants, each tile its own random start, coloured by when its highway
  comes (new picture and a race you can bet on); the ant's turns played as notes, noise that
  locks into a 104-note groove (a new picture in sound); flipping-mirror and turnstile
  cousins as the escalation.
- **Mapping:** tile -> cell; turn right on white, left on black, flip, step -> the rule; the
  person's path with time as height -> a tangled ball then a straight ramp; the groove ->
  the period.
- **Fun:** suspense and stakes (bet on a tile of the wall). **Dumb fun moment:** after hours of
  mess the person finds themselves doing the same little dance over and over, drifting toward
  the car-park exit; on the wall, the empty floor is slower than most messy starts.
- **Escalation:** the wall as a picture of the conjecture; more colours (turmites); two ants;
  why turnstiles make chaos from nothing and fixed-start mirrors do not (P19, partly checked
  by its hunter).
- **Where it breaks:** the floor is finite and the highway is forever; a start that has not
  finished inside the cap looks like a counterexample and is not one; one wrong flip changes
  everything after (unchecked how much).
- **Truth:** checked: periodic from step 9,977, footprint 49 × 45, 1,376 cells visited, then
  (−2, +2) per 104 steps; at 2 s a step, 5.5 h. 60 random 4 × 4 starts (my seeds, 40k cap):
  all found a highway, onset 198 to 18,546, median 2,074, only 5 slower than the empty grid.
- **Stunt size:** 50 × 50 = 2,500 tiles, about 10,000 steps, 5.5 h at 2 s a step, then about
  43 min to walk off the floor.
- **Sources:** A4.2, G:E4-a, L:4.1, L:4.2 (800 km tourist gag, folded), A4.1, G:E4-c, P17,
  G:E4-b + P18, P19.

### 6. Photograph a clock every 59 minutes and the minute hand runs backwards while the hour hand races past it
- **Engine:** E5, "a sampled rotation of f is indistinguishable from f − k·f_s, because a
  whole turn between frames is invisible." **Surprise:** your eyes and every recording can be
  lied to exactly, and the lie is predictable.
- **Looks and roles:** a clock time-lapse (stunt and vehicle, anyone can do it); a row of
  fans at slowly rising speeds filmed at 24 fps, whose apparent speeds trace the folding
  sawtooth (new picture); a phone filming a guitar from inside, where the rolling shutter
  lays time out as space (new picture, play-along); a rising piano run into a cheap sampler
  that comes back down, sour (stunt in sound).
- **Mapping:** hand speed -> frequency; photo interval -> sampling rate; apparent motion ->
  the folded frequency; fan n -> a point on the frequency axis; sensor rows -> instants.
- **Fun:** play-along and a joke the maths makes. **Dumb fun moment:** the "slow" hand
  overtaking the "fast" one in the opposite direction; the time fountain (drips under a
  strobe climbing back into the tap); your birthday creeping one weekday a year because
  365 = 52 × 7 + 1 (and freezing forever on a 364-day calendar).
- **Escalation:** 61 min (both forwards), 55 min (minute hand −30° a frame); the turntable's
  strobe dots (a machine built to use the lie) and the 45 rpm row that is never still; the
  sampler and the anti-aliasing filter; the piano's overtones folding into a clangy chord.
- **Where it breaks:** a piano note has overtones, so use pure tones first; LED lamps may not
  flicker, so the turntable dots stop working; phone readout time is unpublished, so the
  guitar snakes are qualitative unless measured.
- **Truth:** checked: 59 min −6.0° / +29.5° a frame; 61 min +6.0° / +30.5°; 55 min −30.0° /
  +27.5°. Sampler at 6 kHz: F♯7 heard right; G♯7 -> E7 +26 ¢, A♯7 -> C♯7 +41 ¢, C8 -> A♯6
  −48 ¢. Fans (5 blades, 24 fps) at 4.6/4.8/5.0 rps look −1/0/+1 blade-steps a second.
  Turntable: 180 dots at 33⅓ rpm = 100 per s; 45 rpm needs 133.33. 365 mod 7 = 1, 364 mod 7 = 0.
  Guitar (assuming 1/30 s readout): 2.75 / 3.67 / 11 waves down the frame for low E / A /
  high E. Unchecked: real phone readout; the time-fountain build (well-known home build).
- **Sources:** G:E5-a, A5.2, A5.1 + P26, P24, L:5.2 + P21, L:5.3, G:E5-b + P23.

### 7. Drop a Slinky and its bottom hovers in mid-air until the news arrives
- **Engine:** E7, "the bottom of a dropped Slinky stays put until the collapse reaches it,
  because nothing at the bottom has changed until a wave carries the news down." **Surprise:**
  impossible that turns out possible, while the centre of mass falls exactly as it should.
- **Looks and roles:** the Slinky itself, in slow motion (vehicle; the viewer's ODEs: a chain
  of masses and springs); a space-time diagram, each coil's height against time, the front
  a straight line (new picture).
- **Mapping:** coils -> masses; springs between them -> Hooke's law; the collapse front -> a
  wave in mass coordinate; hover time -> √(M/K).
- **Fun:** suspense (when does it move?), play-along (film yours in slow motion). **Dumb fun
  moment:** on the Moon the ideal Slinky hovers exactly as long, because √(M/K) has no g in it.
- **Escalation:** the same delay is the speed of sound; a 100 m Slinky as the slowest
  acoustics lab (ties to the person's acoustics); a tug at the top arriving seconds later.
- **Where it breaks:** a real Slinky's top coils touch (pre-tension), so the front is a shock,
  not a linear wave, and the real hover is about 0.3 s (cited from slow-motion films,
  unchecked).
- **Truth:** checked, ideal zero-rest-length chain, M = 1 kg, K = 30 N/m: the bottom first
  moves at 0.169 s (60 masses) and 0.178 s (200 masses), converging on √(M/K) = 0.183 s; the
  same 0.178 s at g = 1.62 (the Moon); centre of mass falls 0.0491 m in 0.1 s = g t²/2.
- **Sources:** B2.

### 8. Silence is a conga line that comes home
- **Engine:** E1, "N speakers can send N private beams, because each beam's loudest direction
  is every other beam's silence (the weights are the rows of the DFT)." **Surprise:** one
  table of speakers, many private channels.
- **Looks and roles:** a conga line of dancers, each stepping in their arrow's direction
  (vehicle and new picture: the array sum drawn as a walk); eight dippers in a tray of water
  with eight corks round it, one bobbing and seven dead still (stunt, the thing really
  happens and you can see it); the party map, every spot of floor coloured by the song it
  hears (new picture, and the honest break).
- **Mapping:** speaker n -> dancer n, step direction n·ψ(θ); what a listener hears -> where the
  line ends; full volume -> a straight march of length N; silence -> the line closes into a
  star polygon and ends where it began; beam k -> an extra turn of 2πk/N per dancer.
- **Fun:** play-along (predict where the line ends) and a challenge. **Dumb fun moment:** the
  listener walks across the room, the line curls into an octagon and everyone is back at the
  bar: silence. In the tray, flip one phase switch and a different cork bobs.
- **Escalation:** eight conga lines at once (in seat 3 only line 3 marches, the other seven
  close); more dancers -> narrower beams; the phone choir on a dining table, and why it
  needs one sound card.
- **Where it breaks:** the party map: only 17 % of the floor hears one song 10 dB above the
  rest, 0 % at 20 dB; the private songs live on thin spokes and the friend between two
  spokes gets a mash-up. One pitch only (a whole song smears; true delays fix steering,
  not the orthogonality). Phones start their audio tens of ms apart, against a 62.5 µs
  tolerance.
- **Truth:** checked: 8 × 8 crosstalk matrix is the identity (max off-diagonal 7e-16); beam 0
  in seat 3: the walk closes to 9e-16; party map, near field included, 1 kHz, 6 × 5.5 m:
  17 % / 0 %; ripple tank: 20 Hz gives λ 11.9 mm, phase speed 23.9 cm/s (24-26 cm/s over
  10-30 Hz, barely dispersive), 8 dippers span 4.2 cm, far field from about 19 cm; phones at
  λ/2 for 1 kHz span 1.20 m. Unchecked: wall reflections in the tray (needs a sloped beach),
  broadband.
- **Stunt size:** tray: 8 dippers on one bar, 6 mm apart, corks 20+ cm away. Phones: 8 on a
  1.2 m table, one sound card.
- **Note:** the skill's own worked card is the eight-speaker party; this card earns its place
  through the conga picture, the corks and the 17 % map, not the party.
- **Sources:** L:1.1, G:E1-a, P2, A1.1, P4; G:E1-b's true-delay point folded into the break.

### 9. Newton's cradle does not do what the textbook says it does
- **Engine:** E13, "one ball in, one ball out is not forced by conservation of momentum and
  energy (two equations, five unknowns); it comes from how the contacts stiffen, and it is
  exact only when the collisions are separate." **Surprise:** the standard explanation is
  incomplete; soft balls make a cradle that fails.
- **Looks and roles:** the desk toy (vehicle); a bet on what soft balls do (stunt); the
  ODE simulation with one-sided springs and the two-ball phase portrait (new picture).
- **Mapping:** balls -> masses; contacts -> springs that only push, force ∝ squeeze^p; p = 1
  linear, p = 3/2 Hertz (real steel); gaps -> a chain of two-ball collisions.
- **Fun:** stakes (a bet) and a joke the maths makes. **Dumb fun moment:** the soft cradle:
  the last ball leaves at 0.94, the fourth follows at 0.30 and the first three roll back.
- **Escalation:** Hertz (steel) is nearly clean but not quite: watch long enough and the
  middle balls wobble; tiny gaps make it exact; a long chain carries a solitary wave (cited).
- **Where it breaks:** friction and air (small); "gaps" must be larger than the distance a
  ball moves during one contact, not just non-zero.
- **Truth:** checked: touching balls, linear: [−0.13, −0.08, −0.03, 0.30, 0.94]; Hertz:
  [−0.07, −0.03, −0.01, 0.13, 0.99]; momentum and energy conserved in both; linear with gaps of
  0.1 diameters: [0, 0, 0, 0, 1.00]; with gaps of 0.002: still smeared. Solitary wave unchecked.
- **Sources:** B8.

### 10. Eight perfect shuffles put a deck back in order, and a magician sends the top card anywhere by spelling its depth in binary
- **Engine:** E8, "an out-shuffle doubles every position mod 51 and 2⁸ ≡ 1 (mod 51)."
  **Surprise:** the most randomising-looking act is perfectly periodic; binary is a card
  trick.
- **Looks and roles:** a deck of cards and a magician (vehicle and a trick for play-along);
  the shuffle as the wiring of the FFT (new picture); the Rubik's cube as a second machine
  with the same idea (repeat any move and it comes home; the order is the lcm of the cycle
  lengths).
- **Mapping:** position -> a number mod 51; out-shuffle -> ×2; in-shuffle -> ×2 + 1; the
  card's journey -> a binary number written digit by digit; a cube move -> a permutation
  matrix; its order -> lcm of cycles.
- **Fun:** a trick, a challenge (ace to position 37 without looking: 100101 = in, out, out,
  in, out, in), a bet (how many R U until solved?). **Dumb fun moment:** R U repeated 105
  times solves the cube, because its stickers go round in loops of 7, 7, 15 and 3:
  separate clocks, one alarm.
- **Escalation:** in-shuffles take 52; a warehouse deck of 2²⁰ cards; the perfect shuffle
  network computes the FFT (Stone, cited), so E1's beams are shuffled cards.
- **Where it breaks:** nobody shuffles perfectly (real riffles are random: seven mix a deck,
  a different video); the cycle picture explains "comes home", not God's number.
- **Truth:** checked: out-shuffle order 8, in-shuffle 52; the binary trick reaches every
  depth 0-51; my own 54-sticker cube model: R U order 105 with sticker cycles 3, 7, 7, 15;
  R U' 63; R U R' U' 6. Unchecked: the FFT-wiring citation, God's number.
- **Sources:** B3, B4 (folded).

### 11. Salt on a vibrating tray draws an eigenvector
- **Engine:** E16, "salt on a plate driven at a resonance gathers on lines, because each
  resonance is an eigenvector of the plate and salt is thrown off wherever it is not zero."
  **Surprise:** an eigenvector you can see (for a linear-algebra viewer), and equal
  eigenvalues mix into shapes that look like neither.
- **Looks and roles:** a baking tray on a speaker with salt (vehicle, play-along at home); the
  mixing of two equal-frequency patterns turned as a knob (new picture).
- **Mapping:** plate -> a stiffness matrix; resonance -> eigenvalue; salt lines -> the
  eigenvector's zero set; two modes at one frequency -> any combination is a mode.
- **Fun:** play-along (speaker, tray, salt) and a joke the maths makes. **Dumb fun moment:** mix
  two "stripes" patterns that share a frequency and the salt draws a diagonal neither had.
- **Escalation:** sweep the drive frequency through modes; two drums that sound the same and
  look different (isospectral, cited); the room as a matrix (the person's own video) seen
  in salt.
- **Where it breaks:** a real plate obeys the plate equation (fourth order), not the membrane;
  the shapes differ in detail, though degenerate mixing is the same idea.
- **Truth:** checked for the membrane: sin πx sin 2πy − sin 2πx sin πy is exactly zero on
  x = y (max off it 1.54), both modes at √5. Unchecked: plate shapes (needs `pde.Modes` for
  plates, if it has them).
- **Sources:** B11.

### 12. Walk a compass once round a fridge magnet and the needle spins twice
- **Engine:** E3, net version: "the turns of a direction field round a loop count the points
  inside, with sources and sinks +1 and saddles −1, because the turns add over regions."
  **Surprise:** a compass cannot tell north from south (both count +1), and the quiet spot
  between two magnets counts −1, which is exactly why analytic functions count every zero.
- **Looks and roles:** a compass round magnets on a table (vehicle, play-along tonight); the
  silent spots of a room with speakers playing one tone, found by walking a microphone round
  a loop (new picture, acoustics); the tide clocks round a sea (cameo, unchecked).
- **Mapping:** needle direction -> phase; poles -> index +1; null between like poles -> −1;
  silent points of a one-tone sound field -> phase vortices of either sign; the fence -> net
  count.
- **Fun:** play-along and suspense (find the silence). **Dumb fun moment:** two spins of the
  needle for one lap; then with two north poles facing, one spin, because a saddle sneaked in.
- **Escalation:** analytic functions have no saddles, so domain colouring counts every zero
  (back to card 3); a beam pattern's nulls are these vortices traced through space (the
  headphone link); laser speckle; the North Sea's amphidromic points.
- **Where it breaks:** a magnetic or sound field is not analytic, so the fence only gives net
  charge; walking a sound loop needs a phase reference (a cable from the source).
- **Truth:** checked: point dipole in its plane 2.00 turns; bar magnet as two poles: 2.00 round
  both, 1.00 round one; two bars with north poles 0.8 apart: 1.00 round both north poles,
  −1.00 round the null between; three speakers, my own 4 × 4 λ square: 1 vortex +, 1 −, net 0,
  fence 0.00 (the identity holds; the hunter's "five inside, fence says one" is their layout,
  unchecked by me). Tide counts unchecked.
- **Sources:** P12, P14, P13.

### 13. Soap solves the shortest road network in a second, and is sometimes proudly wrong
- **Engine:** E11, "a soap film between pegs finds a network with 120° junctions, because
  surface tension shortens it, and it stops at a local minimum, because it cannot jump between
  shapes." **Surprise:** a hard problem "solved" instantly, then the catch: nature is lazy,
  not clever.
- **Looks and roles:** two plates and pegs dipped in bubble mix (stunt: soap against a
  computer); the relaxation of the film as the beautiful breakdown (new picture).
- **Mapping:** pegs -> cities; film -> roads; 120° -> the Steiner condition; where it settles
  -> a local minimum.
- **Fun:** stakes (soap vs. computer) and a joke. **Dumb fun moment:** a 1.5 × 1 rectangle dipped
  twice: once soap finds 3.232, once it proudly holds 3.598, 11 % longer.
- **Escalation:** square (spanning tree 3, the X 2.828, soap 2.732); 30 pegs and a histogram
  of soap's answers (cited, unchecked); Plateau's films in 3D frames.
- **Where it breaks:** this is the break: soap is a local optimiser; and for long rectangles
  (aspect over √3) the second shape does not exist at all.
- **Truth:** checked: 1 + √3 = 2.732 vs 2√2 = 2.828 vs 3; 1.5 × 1: 3.232 and 3.598; 1.2 × 1:
  2.932 and 3.078; 2 × 1: one shape only (corrected).
- **Stunt size:** two acrylic plates, four pegs, about a litre of bubble mix.
- **Sources:** B6 (numbers corrected).

### 14. Fold a receipt in half ten times, open every crease to a right angle, and it never crosses itself
- **Engine:** E12, "the crease pattern of a strip folded n times is the paperfolding sequence,
  which nests rotated copies of itself, so the opened strip never runs over its own edge."
  **Surprise:** a rule so small it makes something huge, and four copies tile the plane.
- **Looks and roles:** a strip of paper or a receipt folded at the table (vehicle, it really
  is the curve); the dragon with the spectrum along it (new picture, the prism look exactly).
- **Mapping:** crease -> left or right turn; fold n -> a copy turned 90° and glued on; 2^n
  pieces -> 2^n segments.
- **Fun:** play-along and absurd scale. **Dumb fun moment:** 42 folds of receipt paper would
  reach past the Moon; nobody gets past about 12 (cited, unchecked).
- **Escalation:** four dragons tile the plane (unchecked); dragons of other fold angles.
- **Where it breaks:** the Moon: you cannot fold that many times, so the stunt is a promise
  the picture keeps.
- **Truth:** checked: 14 folds give 16,384 segments, all distinct edges; 2⁴² × 0.1 mm =
  439,805 km (Moon about 384,400 km).
- **Sources:** B7.

---

## Variety check

| # | Engine | Roles | Pantry |
|---|---|---|---|
| 1 | E15 (+E1) big ears | vehicle, new picture | body, everyday objects, sound |
| 2 | E2 Nim | stunt quest, vehicle, new picture | house wiring, toys, games |
| 3 | E3 winding | vehicle, new picture | sport |
| 4 | E5 × E1 aliasing in space | vehicle (two jobs), stunt, new picture | physics toy |
| 5 | E4 Langton | stunt, new picture (race), sound | rule world, body |
| 6 | E5 sampling | stunt, new pictures | everyday, music |
| 7 | E7 Slinky | vehicle, new picture | toy |
| 8 | E1 DFT beams | vehicle, stunt, new picture | people, water |
| 9 | E13 cradle | vehicle, stunt | desk toy |
| 10 | E8 (+E9) permutations | vehicle (trick), new picture | cards, puzzle |
| 11 | E16 eigenvectors | vehicle, new picture | kitchen, sound |
| 12 | E3 net index | vehicle, new picture | nature (magnets, sea), sound |
| 13 | E11 Steiner | stunt | nature (soap) |
| 14 | E12 dragon | vehicle, new picture | body (folding paper) |

One board game in fourteen. Directivity: cards 1 (the person's original question), 8, and the
headphone escalations of 4 and 12.

---

## Killed (one line each)

Games hunt
- G:E1-b rhythm game whose PERFECT line tilts — 3 (hat: a note chart is a delay plot in
  costume); its true-delay vs phase point folded into card 8.
- G:E1-c domino delay line rings eight bells — 3 (dominoes only add "delay"; reveals no beam)
  and 2 (domino speed unchecked; grating-lobe claim wrong for a single click).
- G:E1-d wave-rule "cellular automaton" — 3 (ordinary finite differences renamed; the glider
  swap is a gag, not a reveal).
- G:E2-d domino Nim computer — 2 (size scaled from an unchecked citation, fiddly XOR timing)
  and duplicate rung of card 2.
- G:E4-d block-game ant farm — 3 (duplicate of the tile floor; machine size unknown).
- G:E5-c zoetrope — 3 (the engine's own wagon wheel in old clothes).
- G:E5-d game-show wheel on camera — 3 (costume of E5-c, as its hunter said).

Life hunt
- L:1.3 stadium claps for one seat — 1 (shows a 9 dB pile-up of claps by timing, not private
  beams with nulls; humans cannot hold the ~0.1 ms a real focus needs).
- L:2.4 who washes the last plate (misère) — 3 (hat; misère can be one line in card 2).
- L:3.3 stadium card stunt counted from the concourse — 3 (adds nothing to the touchline walk;
  a second stadium); sampling miscount unchecked by me.
- L:4.3 stadium card section as the ant's grid — 3 (duplicate of the tile floor, as its hunter
  said).
- L:5.4 party strobe and spinning dancer — 3 (the engine's own example in party clothes).

Physics hunt
- P5's karaoke moment (L − R removes the singer) — 2 (metaphor: pan position in a mix is not a
  direction in the room); the head-as-N = 2-DFT part folded into card 1.
- P6 flame table — 2 (a closed box shows standing-wave modes, not free beams).
- P8 plumbing Nim engine — duplicate parity rung of card 2 (3: adds no new reveal).
- P10 shishi-odoshi Nim — duplicate of the marble toggle (3); its carry vs. no-carry beat moved
  into card 2.
- P15 Shepard tone round the fence — 3 (a sound costume over the same count; the eye's
  version is stronger).
- P16 liquid-crystal brushes — 1 (half-integer defects: a cousin of the engine, not it).
- P20 fireflies and a moth — 3 (hat, as its hunter flagged).
- P25 moiré combs / strobe tuner — 2 (moiré is sampling only "near enough") and 5 (cameo).

Pictures and backwards hunt
- A1.3 stadium stand of phones whispering into one seat — 2 (rests on an assumed phone SPL and
  per-phone calibration, unchecked; a focus, not E1's private beams); its Mexican-wave
  half folded into card 4.
- B1 two Spirograph gears draw the same star — 5 (a single trick; "epicycles draw anything"
  is a different concept). Nice 20-second cameo for a phasor video.
- B5 only three triangles make a flat kaleidoscope — 3 (the person already has the room
  unfolding into its crystal in reverb A1, and the hyperbolic turn is 2swap's own video).
- B9 wobbly café table — 5 (one intermediate-value trick; rectangular escalation unchecked;
  well covered elsewhere).
- Paper fortune teller — 1 (a parity flap, no surprise).
- Skipping stone — 2 (no model to check; unchecked).
- Coffee-cup cardioid — 2 (same curve for different reasons: a metaphor if used to explain;
  fine as a 10-second gag in card 1).
- Galton board — 1 (too familiar to surprise).

Every other pairing was merged into a survivor (its id is in that card's Sources).

---

## Notes on the skill's process (the person is testing it)

What helped
- The five tests are short and decisive; tests 2 and 3 did most of the killing, test 1 caught
  the new-engine strays, test 5 caught single tricks.
- "Say where the look breaks" made the hunts honest and often supplied the best beat (the
  17 % party map, the seven-bounce billiard computer, soap's wrong answer).
- Hunters quoting their numbers made re-checking fast; the REAL / METAPHOR? flags (physics
  hunt) and the summary table (life hunt) saved the most time.
- The worked card made the target shape clear.

What was confusing or missing
- **Re-checking found real errors.** Of about 60 numbers re-run, four load-bearing claims were
  wrong (soap's second shape, single-step zero jumps, domino grating lobes, the karaoke
  mapping). The fit test's "check" step earns its cost; SKILL.md should say the fit tester
  re-checks independently and does not reuse hunters' scripts.
- **Where check scripts go.** Two hunters left scripts in the session scratchpad ("not kept"),
  so they cannot be re-run. Say: hunters save `plans/NAME.play/hunt_X_checks.py`.
- **New engines from the backwards hunter.** Step 1 asks for three to five engines, but the
  backwards hunter added eleven (E6-E16) with no surprise filter. The skill should say that
  look-to-concept engines go through step 1's surprise test inside the fit test, and how many
  may enter.
- **Merging is really "one card per engine-and-vehicle".** Many pairings shared an engine
  with different looks; the useful move was one card per engine with the other looks as
  beats (stunts, new pictures), plus folding a failed card's one great moment into a
  survivor. SKILL.md has "merge" but not "fold"; add it, and a per-engine cap (I used two).
- **The worked card anchored the hunt.** The example in SKILL.md is the eight-speaker party,
  and four hunters produced variants of it. Use a worked card from a topic unlikely to be
  hunted, or tell hunters not to reuse it.
- **The person's actual question got lost in step 1.** They asked about why big sources beam
  and the directivity factor; `engines.md` turned directivity into the worked card's DFT
  beams, and "big sources beam" only came back through the backwards hunter (B10). Step 1
  should copy the person's stated interest verbatim into an engine.
- **Prior work is wider than `plans/*.play.md`.** The kaleidoscope repeated the person's reverb
  plan and 2swap's own video. Step 1 should also skim existing video plans and the named
  reference videos.
- **Unchecked stunt sizes.** Several sizes rest on citations (redstone ~1,000 blocks, a
  10,000-domino adder, MENACE, the Nimatron). Test 2 does not say whether a card may keep an
  unchecked rung; I kept them as optional rungs marked unchecked when a checked rung carries
  the card.
- **Venue fatigue.** The stadium appeared six times across three hunters; a line telling the
  hunters to vary venues (or the fit tester to cap them) would help.
- **Volume.** 93 pairings is a lot for one fit pass; a required summary table per hunt
  (engine, look, role, real or metaphor, checked or not) would make the pass faster and
  fairer.
