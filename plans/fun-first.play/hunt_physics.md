# Hunt: physics toys, nature, sound and music (step 2)

Hunter's family: billiards, mirrors, pendulums, light, water, magnets; sand, slime mould,
birds, crystals, fireflies; instruments, choirs, rooms, speakers, records, tape.
Engines from `engines.md` (E1 beams, E2 Nim, E3 winding, E4 Langton's ant, E5 aliasing).
24 pairings. Quantity over judgement; flags say which ones only look like the maths.

Checks were run with NumPy (scripts in the session scratchpad, not kept; the numbers are
quoted here so the fit tester can re-run them).

Legend: **REAL** = the look does the maths itself; **SONIFY** = an honest representation
(a new picture in sound), not a mechanism; **METAPHOR?** = at risk of being only a costume.

---

## E1. Many private beams from one array (beam weights = rows of the DFT)

Check run: N = 8, spacing λ/2, beam m aimed at sin θ = 2m/N. Crosstalk matrix (beam m's
level at beam m′'s peak): diagonal 1, largest off-diagonal 3.7e-16. Exact zeros, confirmed.

### P1. The pendulum-wave toy is a beam sweeping through every DFT row (new picture, vehicle) REAL
- **Look:** the classic row of pendulums of slowly increasing length (pendulum k makes
  N0 + k swings in T seconds), which snakes, splits into two rows, three rows, chaos, and
  comes back in line.
- **Mapping:**
  - pendulum k's swing phase -> speaker k's drive phase
  - the phase step between neighbours (grows steadily, 2πt/T) -> the beam's steering ramp
  - time t = mT/N -> DFT row m (beam m)
  - "two rows" moment (t = T/2) -> the Nyquist beam, alternate speakers opposite (endfire)
- **Check:** with N0 = 51, T = 60 s, N = 8: neighbour phase step at t = 7.5, 15, 22.5 s is
  exactly 1/8, 2/8, 3/8 of a turn. So the toy visits every DFT row in order, once per T/N.
- **Fun:** play-along (people have seen this toy; "you already own a phased array"); a joke
  the maths makes (the most hypnotic desk toy is a beam steerer).
- **Dumb moment:** wire a speaker to each pendulum (phase taken from its swing) and a
  microphone across the room hears a beep exactly when the toy "lines up" in each pattern.
- **Escalation:** the second half of the show replays the first half backwards (see P22,
  E5); the moments the toy looks "orderly" are exactly the DFT beams; in between it is the
  steered beam pointing between the orthogonal set.
- **Where it breaks:** pendulums swing at different frequencies, speakers in an array all
  share one; only the *phase pattern* is borrowed, so the toy is a phase-ramp clock, not
  itself a radiating array. Honest framing: "the toy draws the recipe; the speakers cook it".

### P2. Ripple tank with eight dippers (vehicle) REAL
- **Look:** a shallow tray of water, eight wire dippers on one bar driven at 20 Hz, each
  with its own phase; light from above draws the ripples on the floor.
- **Mapping:** dipper -> speaker; dipper phase -> DFT weight; the bright ray of ripples ->
  beam; a cork at the tray edge -> a listener in a seat.
- **Check:** capillary-gravity waves at 20 Hz: λ ≈ 11.9 mm, phase speed 23.8 cm/s; at 10 Hz
  23.7 cm/s, at 30 Hz 25.7 cm/s. Near the minimum phase speed, so the tank is barely
  dispersive in 10-30 Hz. Dippers at λ/2 = 6 mm; eight span about 4 cm. Buildable.
- **Fun:** absurd smallness (a party for eight corks); suspense (does cork 3 stay still while
  cork 5 bobs?).
- **Dumb moment:** eight corks round the tray, one bobbing, seven dead still; flip one
  phase switch and a different cork bobs.
- **Escalation:** drive all eight beams at once, each modulated by its own slow rhythm, and
  each cork bobs its own rhythm (the private channels). Then a pebble dropped in the tray
  as "noise" and the beams still sort it.
- **Where it breaks:** damping (ripples die in tens of wavelengths), reflections off the
  tray walls (the tray is a room; needs a sloped beach edge), and the far field is barely
  reached in a tray (far field starts near (aperture)²/λ ≈ 4²/1.2 ≈ 13 cm). Good beat: the
  near field is where the beams have not formed yet.

### P3. The rainbow on a CD is the party's broadband smear (new picture, stunt) REAL
- **Look:** a CD (or a hair comb) in a torch beam throws rainbows on the wall.
- **Mapping:** track pitch (1.6 µm) -> speaker spacing; one colour -> one frequency; the
  angle each colour leaves at -> the beam direction for that frequency; the full rainbow ->
  a whole song smeared across the room.
- **Check:** sin θ = λ/d, d = 1.6 µm: 400 nm at 14.5°, 550 nm at 20.1°, 700 nm at 25.9°.
  Same law as the speaker array: at fixed phase ramp, 8 speakers at 17 cm aim beam 1 at
  14.5° for 1 kHz, 7.2° for 2 kHz, 30.0° for 500 Hz.
- **Fun:** play-along (go get a CD); a joke the maths makes (the rainbow is the bug).
- **Dumb moment:** the eight-speaker party plays a whole song and we draw the room in colour
  by pitch: a rainbow fan, exactly the CD's.
- **Escalation:** the fix (true time delays instead of phase steps) is the prism that
  un-rainbows; a "blazed" grating (each groove tilted) is the steered beam of P1 in light.
- **Where it breaks:** a CD has thousands of grooves and no per-groove control; it shows the
  smear, not the private channels. At 2 kHz the 17 cm array is a full wavelength apart and
  grows grating lobes, which the CD shows too (second-order rainbow).

### P4. A choir of eight phones on a table (stunt) REAL at one pitch
- **Look:** eight phones in a row, each playing its own pre-computed track; friends round the
  room each hear only their song.
- **Mapping:** phone -> array element; track k on every phone with phase step 2πk/8 -> beam k;
  friend's chair -> beam direction.
- **Size:** at 1 kHz, λ/2 = 17.2 cm, eight phones span 1.20 m (a dining table). Timing
  tolerance for clean nulls, about 1/16 period = 62 µs.
- **Fun:** challenge (no headphones); absurd scale gag (a choir of phones).
- **Dumb moment:** you lean over the table between two beams and hear a mash-up of two songs.
- **Escalation:** 16 phones, 16 friends; then the same phones listening (the reverse).
- **Where it breaks:** separate phones start their audio tens of milliseconds apart, a
  thousand times the 62 µs tolerance; the real stunt needs one sound card driving eight
  cheap speakers (or a clap-sync calibration, unchecked). Song smears per P3.

### P5. Your head is the smallest DFT (new picture) REAL
- **Look:** two ears. N = 2: the DFT is [[1, 1], [1, −1]]: the sum beam (straight ahead) and
  the difference beam (null straight ahead, loudest to the side). Recording engineers call
  it mid/side.
- **Mapping:** ears -> two elements; L + R -> beam 0; L − R -> beam 1; head width 18 cm ->
  spacing, which is λ/2 at 343/(2 × 0.18) ≈ 950 Hz.
- **Fun:** play-along (listen to L − R of any stereo song: the singer, panned centre,
  vanishes; karaoke for free).
- **Dumb moment:** the karaoke trick: subtract your two ears and the lead singer disappears.
- **Escalation:** from 2 ears to 8 microphones on a headband: directional-hearing headphones
  that pick one talker (the person's own project). Above about 950 Hz the head is more than
  λ/2 wide and beams alias; below it the two beams blur.
- **Where it breaks:** real ears sit on a head that shadows sound (not free-field points),
  and the brain uses time and level differences, not a literal L − R. Say so.

### P6. Flame table: eight speakers under a fire board (stunt) METAPHOR?
- **Look:** a two-dimensional Rubens' tube (a gas-filled box with a grid of flame holes),
  eight speakers along one side; flames leap where the pressure swings.
- **Fun:** fire. **Dumb moment:** the beam drawn in flame.
- **Where it breaks:** the box is a closed cavity, so it shows standing-wave modes, not free
  beams. Truthful only if the far wall is made absorbing; otherwise it is a picture of a
  room, not of the array. Flagged.

---

## E2. Nim solved by XOR

Check run: brute-force game tree, three piles of 0-7: losing positions are exactly XOR = 0
(all 512 positions agree).

Key observation for this family: XOR is *parity*, and physics does parity whenever something
flips: a half-turn of phase, a toggle, a tip. Every look below computes "is the count in
this bit column odd?" for each column.

### P7. Win at Nim with sunglasses and cellophane (stunt) REAL
- **Look:** a torch, a polariser, a stack of clear "half-wave" sheets, and sunglasses
  (a crossed polariser). One light per bit column (1s, 2s, 4s).
- **Mapping:** each pile whose bit j is set -> one sheet in column j's light path; parity of
  the column -> the light's polarisation (horizontal or vertical); crossed sunglasses
  -> "dark = even"; all three columns dark -> a losing position for the player to move.
- **Check (Jones calculus):** half-wave plate at 45° maps H -> V; through a crossed analyser
  the light is 0, 1, 0, 1, 0 for 0-4 plates. Exact parity.
- **Size:** three piles of up to 7: 3 columns, at most 9 sheets.
- **Fun:** challenge (beat a person at Nim with stationery); play-along (cellophane and
  sunglasses at home).
- **Dumb moment:** the opponent moves, you slide a sheet out, all three windows go black:
  "I'm fine".
- **Escalation:** the brightest window tells you the move (the highest odd column picks the
  pile to take from); then more piles, more columns.
- **Where it breaks:** cellophane is a half-wave plate for one colour only, so with white
  light the windows go *coloured*, not dark: the beautiful stressed-plastic colours are the
  break (and the next beat: use a coloured filter). Sheet angle must be near 45°.

### P8. A plumbing Nim engine that hums when you are winning (stunt) REAL
- **Look:** one tone, one bit column per pipe; each pile adds a U-bend half a wavelength
  long to every column where its bit is set; each pipe's end meets a reference pipe at a
  T-junction.
- **Mapping:** U-bend -> a phase flip (−1); parity -> sound at the junction (two waves in
  phase add, opposite cancel); silence in every pipe -> XOR 0.
- **Check:** |1 + (−1)^count| = 2, 0, 2, 0 for count 0-3.
- **Size:** at 500 Hz a half-wavelength bend is 34 cm of pipe; 3 columns, ≤9 bends.
- **Fun:** a joke (noise cancelling as a strategy guide); stakes (play a human).
- **Dumb moment:** the pipes go quiet and the bot says nothing, which means it has already won.
- **Escalation:** the same pipes in reverse are noise-cancelling headphones (a hook to the
  person's project): the anti-noise is a half-wave flip.
- **Where it breaks:** one frequency only (a bend is a half-wave at one pitch); losses make
  "silence" a dip, not zero.

### P9. Billiard-ball Nim computer (stunt) REAL, then wonderfully fragile
- **Look:** the Fredkin-Toffoli billiard-ball computer: a ball present = 1, balls collide at
  junctions, fixed mirrors route them.
- **Mapping:** the interaction gate (two balls in, four paths out) gives A∧B, A∧¬B, ¬A∧B;
  merging the paths A∧¬B and ¬A∧B (never both occupied) gives A XOR B; one gate per XOR.
- **Check:** truth table verified; the merge never holds two balls.
- **Size:** detecting a losing position for three piles of 0-7: 3 columns × 2 XORs = 6
  gates (plus copy gates to fan out bits, ~10-20 more, uncounted); the full move-finder,
  rough estimate tens to a hundred gates.
- **Fun:** absurd (a pool table that never loses at Nim); suspense.
- **Dumb moment:** the break: angle errors grow by about 2L/r per collision; at L/r = 10
  that is ×20 per collision, so a 1e-9 radian error is order one after about 7 collisions.
  The pool table computes perfectly for seven bounces, then forgets everything.
- **Escalation:** connects to the person's billiards reference (2swap) and to chaos.
- **Where it breaks:** above; needs perfect elastic balls and no friction. The break is the
  best beat.

### P10. A Japanese garden plays Nim (stunt) REAL, calm
- **Look:** a row of bamboo tippers (shishi-odoshi) that tip and empty at two scoops: one
  tipper per bit column. Each pile pours one scoop into each column whose bit it has.
- **Mapping:** a tipper that empties at 2 -> a counter mod 2; half-full tipper -> odd column;
  all empty -> XOR 0. (Rain gauges count by the same tipping bucket.)
- **Size:** 3 tippers, ≤9 scoops for three piles of 0-7.
- **Fun:** play-along; the sound (the clack each time a tipper empties).
- **Dumb moment:** the opponent pours, clack, clack, silence; you pour once more, clack:
  every tipper empty.
- **Escalation:** a tipper that tips into the *next* tipper instead of away is a binary
  counter (carry); without the carry it is XOR: the whole difference between adding and
  Nim-adding, shown as where the water goes.
- **Where it breaks:** a real shishi-odoshi tips by weight with some slop; tune it to tip
  between 1.5 and 2 scoops.

### P11. Your staircase light is a Nim engine (stunt) REAL (cross-family: everyday life)
- **Look:** a hall light with a switch at every door (two-way and intermediate switches):
  the light is on iff an odd number of switches are flipped.
- **Mapping:** one lamp per bit column; one switch per pile in each column; flip iff the bit
  is set; all lamps off -> XOR 0.
- **Size:** 3 lamps, 9 switches.
- **Dumb moment:** the house is dark, so you are winning.
- **Where it breaks:** nothing breaks; it is too ordinary to be a vehicle, a quick gag.

---

## E3. Count hidden zeros from the fence (winding number)

Checks run: polynomial with 3 zeros inside |z| = 1, winding 3.0. Compass in the field of a
point dipole (in its own plane), winding round it 2.0; bar magnet as two opposite poles,
round both 2.0, round the north pole alone 1.0. Two like charges: round both 1.0, small
loop round the null point between them −1.0. Acoustic field of three point sources at one
frequency on a 4 × 4 λ square: 3 phase singularities of + sign, 2 of −, net 1; winding round
the square's edge 1.0.

### P12. Walk a compass round a bar magnet: the needle turns twice (vehicle) REAL
- **Look:** a compass, a fridge magnet, a table. Walk the compass round the magnet once.
- **Mapping:** compass direction -> the phase of the field; each pole -> a "zero" with index
  +1 (outward and inward both count +1); the quiet null point between two like magnets ->
  index −1 (a saddle); turns of the needle -> count inside.
- **Fun:** play-along (everyone can try this tonight); a joke the maths makes (the compass
  cannot tell north from south: both count +1).
- **Dumb moment:** the needle does two full spins while you walk round once.
- **Escalation:** two magnets: three things inside (two poles and the null between) and the
  needle turns 1 + 1 − 1 = 1. Then the analytic case, where every zero counts +1 and the
  colour wheel of domain colouring is exactly this compass, painted.
- **Where it breaks:** a magnetic field is not an analytic function: saddles count −1, so the
  compass counts *net* index. Analytic functions have no saddles of the field, which is why
  the argument principle counts every zero. Great beat.

### P13. Tide clocks round the North Sea count the places with no tide (vehicle) REAL, unchecked numerically
- **Look:** harbour tide tables round a sea. High tide arrives at each harbour at a time; walk
  round the coast and the time of high tide sweeps round the clock.
- **Mapping:** tidal phase of the twice-daily tide -> phase of a complex field; points in the
  sea where the tide does not rise or fall (amphidromic points) -> zeros; how many times
  high-tide time goes round the clock along the coast -> count inside.
- **Fun:** a challenge (count what is in the middle of the sea without a boat); play-along.
- **Dumb moment:** a harbour master who never leaves port says "there are three."
- **Escalation:** the North Sea has three amphidromic points (standard oceanography);
  globally the tide map is a domain-colouring picture of Earth's oceans.
- **Where it breaks:** the North Sea is open to the Atlantic in the north, so the loop must
  cross open water there (use offshore gauges or a model); the count is net (a clockwise
  amphidrome would count −1). Check: an M2 tidal-constituent table for coastal gauges.

### P14. Silent spots in a room of speakers (new picture) REAL, ties to acoustics
- **Look:** three speakers playing one tone; a microphone dragged round a loop on the floor,
  reading phase.
- **Mapping:** the complex pressure at one frequency -> the field; points of exact silence
  (in 2D they are points) -> phase singularities; phase winding round the loop -> net count.
- **Fun:** suspense (find the silence); play-along (walk a room with a test tone, ears find
  the dead spots).
- **Dumb moment:** the check above: five silent points inside, and the fence says "one",
  because three wind one way and two the other.
- **Escalation:** the same dark points in laser speckle (optical vortices); in directivity, a
  null of a beam pattern is the line in space these points trace when you move up a
  dimension.
- **Where it breaks:** not analytic, so it counts net charge, not total; walking the loop
  needs a phase reference (a cable from the source).

### P15. Hear the winding: a Shepard tone round the fence (new picture) SONIFY
- **Look:** a Shepard tone, the endlessly rising tone whose pitch is circular.
- **Mapping:** phase angle -> position on the Shepard pitch circle; walking the loop -> the
  tone rising or falling; full octaves climbed -> zeros inside.
- **Fun:** play-along (close your eyes and count octaves); a joke (a circle-valued quantity
  gets the one circle-valued sound).
- **Dumb moment:** three zeros inside: the tone climbs for ever, exactly three "octaves",
  and lands where it started.
- **Escalation:** a pole is a falling octave; a zero and a pole inside cancel to a tone that
  wanders up and comes back.
- **Where it breaks:** it is a representation, not a mechanism; honest as a new picture only.
  Pairs well with P12 (compass for the eye, Shepard for the ear).

### P16. Liquid crystal brushes (new picture) REAL, line field (cross-family light)
- **Look:** a nematic film between crossed polarisers shows dark "brushes" meeting at
  defects; the number of brushes round a defect is 4 × |index|.
- **Mapping:** director angle -> phase (but a line, so half-turns count); brushes -> how the
  phase turns.
- **Where it breaks:** half-integer indices (a line has no arrow), so it is a cousin of the
  argument principle, not it. Probably a cameo, not a vehicle.

---

## E4. Langton's ant: chaos, then a highway

Check run (empty grid, RL ant): the turn sequence becomes periodic with period 104 from step
9,977; each period moves the ant (−2, +2) cells, one diagonal. Flipping-mirror model (each
cell a / or \ mirror that flips after each bounce): from all-"/" it shoots off the
600-cell half-grid in 1,197 steps (no chaos at all); from random mirrors on a 3000² grid it
wanders, then escapes after 611k, 845k, 611k, 797k steps (4 seeds), mostly along an axis.

### P17. The ant's first song: 10,000 notes of noise, then a 104-note loop (new picture) SONIFY
- **Look:** each step plays a note (pitch from the turn and the heading); the needle on a
  record.
- **Mapping:** step -> note; chaotic phase -> noise-like melody; highway -> a loop of exactly
  104 notes, like a record's locked groove.
- **Size:** at 100 steps/s the chaos lasts about 100 s; slow to 26 steps/s once it locks and
  the 104-note loop is a 4 s bar.
- **Fun:** suspense (when does it lock?); play-along (listeners hear the groove before they
  see the highway).
- **Dumb moment:** after a minute and a half of noise, a beat drops.
- **Escalation:** other turmites (LLRR, RLR, ...) give other songs: some never lock, some
  grow symmetric. The open problem becomes: "does every start give a groove?"
- **Where it breaks:** it is sonification, not a mechanism; and "it always ends in a
  highway" is unproved, which is the whole point.

### P18. A marble table of flip-turnstiles (vehicle) REAL
- **Look:** a ball rolls on a grid of turnstiles; a white one turns it right, a black one
  left, and each flips colour after the ball passes.
- **Mapping:** turnstile -> cell; turn right/left -> the rule; flipping -> colour change.
  (In physics this is the "flipping rotator" model; it is the ant exactly.)
- **Fun:** challenge (build it); suspense.
- **Dumb moment:** after ten thousand rolls the ball finds a rhythm and wanders off the edge
  of the table diagonally, never to return.
- **Escalation:** swap turnstiles for mirrors (P19), and the behaviour changes completely.
- **Where it breaks:** a real ball needs a motor for each step; 10,000 steps needs a table
  about 80 × 80 cells for the chaos blob (unchecked size; the blob's extent at the highway's
  start would check it).

### P19. A laser in a hall of flipping mirrors (look-to-concept) REAL, partly checked
- **Look:** a corridor of tiny mirrors, each at / or \, each flipping after it reflects.
- **Mapping:** mirror -> cell; reflection -> the turn, which now depends on the incoming
  direction (unlike the ant).
- **Fun:** a joke the maths makes: start with every mirror the same and the laser shoots
  straight out (1,197 steps to cross 600 cells); start random and it wanders for ~600k-850k
  steps, then escapes.
- **Escalation:** "why do turnstiles make chaos from nothing and mirrors don't?" is a real
  question with a picture.
- **Where it breaks:** whether the escape is a periodic highway was not checked, only that
  it leaves. Physically, flipping mirrors fast enough is hard; it is a thought machine.

### P20. Fireflies and a moth (vehicle reskin) METAPHOR?
- **Look:** a field of fireflies; a moth lands, turns right at a lit firefly, left at a dark
  one, and toggles it.
- **Truth:** literally the rule, so not false, but the look reveals nothing the grid does not.
  Probably a hat; kept for the glow, which suits the prism look.

---

## E5. Fast looks slow or backwards (aliasing)

Checks run: drips at 30 Hz under strobes of 30.0, 29.5, 30.5 Hz look still, falling at
0.5 Hz, rising at 0.5 Hz. Pendulum wave: positions at T − t equal positions at t exactly.
Turntable strobe dots: 180 (33⅓ rpm, 50 Hz), 216 (33⅓, 60 Hz), 160 (45, 60 Hz) are exact;
45 rpm at 50 Hz needs 133.33, so the usual 133 row creeps −0.25 dot-steps/s at correct
speed. Piano through a sampler at fs = 6 kHz: G♯7 (3322 Hz) is heard as E7+26¢, A♯7 as
C♯7+41¢, C8 (4186 Hz) as A♯6−48¢.

### P21. The time fountain: water that falls upwards (stunt, vehicle) REAL
- **Look:** a dripping tap under a strobe light.
- **Mapping:** drip rate -> signal frequency; strobe rate -> sampling rate; apparent drop
  motion -> f − k·fs.
- **Fun:** absurd (water climbing back into the tap); play-along (phone torch strobe apps).
- **Dumb moment:** the strobe slows by half a flash per second and the drops float back up
  into the tap.
- **Escalation:** strobe at twice the drip rate: every drop seen twice, a ghost halfway;
  strobe at half: frozen, with every other drop missing. All the fold-over rules as water.
- **Where it breaks:** real drips are not perfectly periodic, so the frozen drops shimmer;
  that shimmer is jitter, the next topic.

### P22. The pendulum wave is aliasing, and the show is a palindrome (new picture) REAL
- **Look:** the same toy as P1.
- **Mapping:** the pendulums -> samples (at integer k) of a wave whose spatial frequency
  grows steadily, t/T cycles per pendulum; past half a cycle per pendulum (t > T/2) the
  samples cannot tell it from a slower wave: aliasing.
- **Check:** cos(2π(N0 + k)(T − t)/T) = cos(2π(N0 + k)t/T) for whole N0 + k, so the second
  half is exactly the first half run backwards (positions equal, velocities reversed).
- **Fun:** play-along (rewatch any pendulum-wave video and see the palindrome); a joke the
  maths makes.
- **Dumb moment:** play the second half of a pendulum-wave video in reverse beside the first
  half: they are the same film.
- **Escalation:** links E1 and E5: the same toy is a DFT-beam sweeper and an aliasing machine,
  and the two are the same fact (a sampled phase ramp).
- **Where it breaks:** pendulum frequencies only approximately follow the design (large swings
  slow down); the palindrome is exact only in the small-swing model.

### P23. The turntable's strobe dots (vehicle) REAL
- **Look:** the rows of dots round a record player's platter edge, lit by mains light that
  flickers at 100 or 120 Hz.
- **Mapping:** dots passing -> signal; light flicker -> sampler; a still row -> the speed is
  exactly right; a creeping row -> the alias, its creep rate the speed error.
- **Check:** 180 dots × 33⅓/60 rev/s = 100 per s = the 50 Hz flicker; a 1 dot/s creep is a
  1% speed error. 45 rpm at 50 Hz cannot be exact with whole dots (133.33).
- **Fun:** play-along (anyone with a record player); a joke the maths makes (the 45 rpm row
  that is never still).
- **Dumb moment:** the row that should be still slowly crawls, at a correct speed, because
  nobody can print a third of a dot.
- **Escalation:** the strobe tuner for instruments (P24); the hummingbird with frozen wings
  in a phone video; propellers.
- **Where it breaks:** LED lamps on modern drivers may not flicker at all, and the dots stop
  working: sampling needs a sampler.

### P24. A piano played into a cheap sampler: the tune comes out upside down (stunt) REAL
- **Look:** a keyboard, a sampler set to 6 kHz; play up the top octave.
- **Mapping:** key -> frequency; sample rate -> fold line at fs/2 = 3 kHz; heard note ->
  |f − fs·round(f/fs)|.
- **Check:** up to F♯7 notes are heard right; then G♯7, A♯7, C8 come out as E7+26¢,
  C♯7+41¢, A♯6−48¢: a rising run returns *falling*, and out of tune (the fold is linear in
  hertz, music is logarithmic).
- **Fun:** a joke (aliasing inverts melodies); play-along (guess what the next key sounds
  like).
- **Dumb moment:** a rising scale climbs, hits a ceiling and walks back down, sour.
- **Escalation:** a bird call (a rising chirp) sampled too slowly sings backwards; the
  anti-aliasing filter as the bouncer at the door.
- **Where it breaks:** a piano note has overtones, each folding to its own place, so the
  real result is a clangy chord rather than one wrong note; use pure tones first, then the
  piano as the punchline.

### P25. Moiré combs and the strobe tuner (new picture, cameo) REAL
- **Look:** two combs (or window screens) slid over each other: big slow bands; a mechanical
  strobe tuner, a striped disc lit by the instrument's own sound, still when in tune.
- **Mapping:** comb spacing -> spatial frequency; overlap -> sampling in space; band speed
  -> f − fs. Tiny slide, huge band motion (moiré magnifies).
- **Fun:** play-along (two combs); absurd magnification.
- **Where it breaks:** moiré from overlap is a product of patterns, which is sampling only in
  the thin-slit limit; say "near enough".

### P26. Rolling-shutter guitar strings (new picture) REAL, size estimated
- **Look:** a phone filming inside a guitar: the strings wobble in slow waves.
- **Mapping:** the shutter scans the frame top to bottom in about 30 ms (time laid out as
  space); a 110 Hz A string makes 0.030 × 110 ≈ 3.3 cycles across the frame; frame to frame
  the bands crawl at the alias rate.
- **Fun:** play-along (everyone has seen these clips). **Dumb moment:** the low E looks like
  a lazy snake while making a loud note.
- **Where it breaks:** readout time varies by phone (estimate only); the wobble is a mix of
  rolling shutter (space) and frame aliasing (time); that mix is the fun of explaining it.

---

## Notes for the fit tester

- Strongest REAL looks: P1/P22 (one toy, two engines), P7 (sunglasses Nim), P9 (billiard
  Nim and its seven-bounce collapse), P12 (compass spins twice), P14 (net count of silent
  spots), P21 (time fountain), P23 (strobe dots), P24 (upside-down tune).
- Near the person's acoustics/headphones interest: P2, P3, P4, P5 (head as N = 2 DFT, mid/side,
  aliasing above ~950 Hz), P8 (noise cancelling as XOR), P14.
- Flagged as possible hats: P6 (flame table is a cavity), P20 (fireflies reskin). P15 and
  P17 are honest sonifications (new pictures), not mechanisms.
- Unchecked: tide counts (P13, needs a tidal-constituent table), phone sync tolerance in
  practice (P4), marble-table size (P18), whether flipping mirrors end in a periodic highway
  (P19), rolling-shutter readout time (P26).
