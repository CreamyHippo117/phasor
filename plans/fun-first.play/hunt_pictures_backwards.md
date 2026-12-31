# Hunt: new pictures and absurd scale (A), and look to concept (B)

Run: /scene-play deep, step 2, one hunter (2026-12-31). Engines E1-E5 from `engines.md`.
Every number marked "checked" comes from `hunt_pictures_backwards_check.py` in this folder
(plain NumPy, about 3 s: `python3 plans/fun-first.play/hunt_pictures_backwards_check.py`);
the piston numbers in B10 used scipy (`uv run`), formula given there. "Unchecked" means no
script tested it; "estimate" means arithmetic on assumed figures, stated.

Roles: **V** vehicle, **S** stunt, **P** new picture.

---

## Part A. New pictures and absurd scale, per engine

### A1.1 The party map: every spot in the room coloured by the song it hears (E1) - P
- **Mapping:** a point on the floor -> one pixel; which of the 8 beams is loudest there ->
  hue; how much louder than all the others together -> brightness; the 8 beam directions ->
  8 bright rays fanning out of the table.
- **Fun:** play-along (find your seat on the map before the party starts; "where would you
  sit to hear only song 3?") and a joke the maths makes: the map is honest where the party
  pitch is not.
- **Dumb, delightful moment:** the map is mostly mud. Eight speakers at half-wavelength
  spacing at 1 kHz, room 6 m x 5.5 m in front: only **16 %** of the floor hears one song
  10 dB above all the others, and **0 %** hears it 20 dB above (checked, near field
  included). The private songs live on thin bright spokes; everywhere between the spokes is
  a mash-up. The friend who sits between two rays is the laugh.
- **Escalation:** sweep frequency and the spokes swing (beam squint); add more speakers and
  the spokes thin; switch from beams to *focus* (aim each song at a seat, not a direction)
  and the bright regions become blobs at the chairs. Then the true question for the person's
  headphones: how big must the array be for a spot one head wide?
- **Where it breaks:** a real room reflects; the map is free field. That break is a second
  map (ImageSources) and is worth showing as the fall from grace.
- **Truth:** checked at 1 kHz free field (8x8 beam-centre crosstalk matrix is the identity
  to 6 decimals; floor fractions above). Broadband unchecked.
- **Draws with:** `ac.PhasedArray`, a heat map of the floor (the BEAUTY heat maps); missing:
  several beams carrying their own signals at once (already in the worked card).

### A1.2 The beam fan: every pitch against every angle (E1) - P
- **Mapping:** x -> sin(angle); y -> frequency; hue -> which song wins; beam k -> the
  curve sin θ = k·c/(N·d·f) (a hyperbola in this plane); the half-wavelength limit
  f = c/(2d) -> a horizontal line above which ghost copies appear.
- **Fun:** suspense: turn the pitch up and watch for the moment the second copy of every
  beam comes in from the edge.
- **Dumb, delightful moment:** above c/(2d) every song is heard in two places at once: the
  grating lobe. It is the wagon wheel of space (E5): spacing samples space, too-coarse
  samples fold the angle. One picture joins E1 and E5.
- **Escalation:** the same plane for a phone choir (A1.3), where the line sits at 343 Hz
  for phones 0.5 m apart (checked arithmetic: c/(2·0.5)), i.e. below almost everything a
  phone speaker can play.
- **Where it breaks:** far field only; it says nothing about distance.
- **Truth:** formula standard; ghost-onset frequency checked by arithmetic. Picture
  unchecked as an image (straightforward to compute).
- **Draws with:** `ac.PhasedArray` swept in frequency into a heat map; nothing missing
  except a 2D (angle, frequency) heat-map wrapper.

### A1.3 A stadium stand of phones that whispers into one seat across the pitch (E1) - S
- **Mapping:** each phone -> one array element; its delay -> distance from that phone to the
  target seat (focusing, not beaming: see the size note); the stand -> the aperture; the
  seat -> the focus.
- **Fun:** absurd scale and stakes (one person across the pitch hears a secret; their
  neighbours do not).
- **Dumb, delightful moments, two:**
  1. *The Mexican wave cannot beam.* A wave of people shouting as it passes is a
     delay-steered line array; the shouts pile up in the direction where cos θ = c/v. For
     any real direction that needs v ≥ c: the wave must run at **686 seats a second** (0.5 m
     seats; a real stadium wave runs about 20 seats a second, about 12 m/s). The crowd is
     34 times too slow. If everyone shouts at once (v = infinity) the beam goes straight
     out, broadside, both ways.
  2. *Humans are too sloppy anyway.* With 10 ms of timing jitter, coherence halves by
     **19 Hz** (5 ms: 38 Hz; 30 ms: 6 Hz; checked). People can only beam infrasound. Phones,
     with a calibrated clock, can.
- **Size (estimate):** stand 100 m long. Phones 0.5 m apart -> 200 phones per row, but
  ghost copies above 343 Hz: at 1 kHz the whisper reaches about 3 seats (d/λ = 1.46 -> main
  beam plus two ghosts). Pack three phones per seat (17 cm) -> about 590 phones per row,
  clean to 1 kHz. Far field would start at L²/λ = 100²/0.343 ≈ **29 km**, so this is a
  focus: spot width about λ·R/L = 0.343·50/100 ≈ **17 cm at 50 m**, one head. Loudness
  (rough, assuming one phone gives about 80 dB SPL at 10 cm at 1 kHz): at 50 m one phone
  gives about 26 dB; 590 in step add +55 dB -> about 81 dB at the focus; elsewhere they add
  in power, +28 dB -> about 54 dB. Timing: each phone within about 0.1 ms (a tenth of a
  1 kHz period); phone audio latency varies by tens of ms, so each phone must be measured
  first with a chirp.
- **Escalation:** two seats, two secrets at once (E1 proper); then run it backwards, a
  stand of phones as a microphone that hears one fan.
- **Where it breaks:** wind and temperature bend the paths by more than 0.1 ms over 50 m
  (unchecked); the crowd scatters sound; bass impossible.
- **Truth:** delays-and-sum maths is exact; the numbers above are arithmetic on stated
  assumptions (phone SPL is the weakest one).
- **Draws with:** `ac.PhasedArray` (focus mode may be missing), `ac.Wavefront3D`; a crowd
  of dots via `cloud.PointCloud`.

### A2.1 The whole of three-pile Nim is one plaid skyline (E2) - P
- **Mapping:** piles (a, b) -> a square of a city grid; the building height there -> a XOR b;
  a position (a, b, c) -> a point in the air above square (a, b) at height c; the losing
  positions -> exactly the rooftops (c = a XOR b); a move -> sliding down one of three axis
  lines (shrink one pile).
- **Fun:** play-along (find the rooftop below you) and a joke the maths makes.
- **Dumb, delightful moment:** the rooftop surface meets every axis line exactly once (each
  coordinate is the XOR of the other two), so it looks as if every position has three ways
  to land. But only lines that meet a roof *below* you count, and the count is **always 1
  or 3, never 2** (checked for piles < 32: 23,808 winning positions with one winning move,
  7,936 with three, none with two or zero). The reason fits in a breath: the piles that
  have a 1 in the top bit of the XOR are the ones you can shrink, and there is an odd number
  of them.
- **Escalation:** zoom out and the skyline repeats itself at every power of two (the XOR
  texture; colour it by height and it is a fractal plaid); four piles -> a 3D "building" of
  rooftops in 4D, shown as slices; then Connect-4 spirit: a whole game tree collapsed into a
  picture you can read in one glance.
- **Where it breaks:** only for Nim-like games (sums of games: Sprague-Grundy). Connect 4
  has no skyline; say so.
- **Truth:** checked (exhaustive, piles < 32).
- **Draws with:** `geo.ParametricSurface` or a voxel/bar city (missing: a bar-city object
  "height field as blocks"); `Dot` for the position, `Line` for the three axis lines.

### A2.2 A stadium that computes the winning Nim move by raising hands (E2) - S
- **Mapping:** each pile -> one row of people; each person -> one binary digit (hand up = 1);
  each column -> one bit; "is this column's count odd?" -> the XOR; the winning move -> the
  row that has a hand up in the highest odd column flips every hand in the odd columns.
- **Fun:** absurd scale; challenge (the crowd plays a grandmaster and wins).
- **Dumb, delightful moment:** 1,000 piles of up to a million each need **20,000 people**
  (1,000 rows x 20 columns) and one second of hand-raising; the game tree has about
  **10^6000** positions (checked arithmetic: (10^6)^1000). Nobody in the crowd knows what
  game they are playing.
- **Escalation:** replace people with dominoes (domino XOR gates exist; size unchecked) or
  with a row of light switches; the crowd's "parity" is the whole brain.
- **Where it breaks:** a person who miscounts once flips the result: no error tolerance.
- **Truth:** checked (the XOR rule, exhaustive for small piles); crowd size is arithmetic.
- **Draws with:** a grid of `Dot`s (people) coloured on/off; `Text` for the pile sizes.

### A3.1 The polynomial of a football match (E3) - V (with a stunt inside)
- **Mapping:** each player -> one zero of f; f(z) = product of (z - player); the direction
  you point at a player from where you stand -> arg(z - player); multiplying -> adding all
  those pointing angles; walking the touchline once -> the contour; the total number of
  turns your pointing arms make -> the number of zeros inside.
- **Fun:** play-along at home tonight: walk round your table pointing at a mug and you spin
  once; point at the fridge in the next room and you wobble and come back. A joke the maths
  makes, below.
- **Dumb, delightful moment:** walk the touchline of a 105 x 68 m pitch with 22 players on
  it: the colour wheel turns **22.000** times; a player is sent off and walks out ->
  **21.000** (checked, random positions, 40,001 samples). The red card is a change of
  winding number.
- **Escalation:** the away team are poles, f = (home factors)/(away factors): you point
  *away* from them, so they count negatively, and the touchline reports **11 - 11 = 0**:
  the polynomial calls it a draw. Walk only round one half: home minus away in that half,
  "who is dominating". Then off the pitch into the complex plane, the domain colouring
  (the prism look) and the argument principle for any analytic function.
- **Where it breaks:** a substitute warming up *on* the touchline is a zero on the contour:
  the count is undefined and your arm whips round. And for f like e^z there are no players
  to point at; the pointing proof becomes a limit.
- **Truth:** checked (winding of the product = sum of pointing turns = 22; 21 after the
  send-off). |f| along the touchline is 10^34 to 10^40, so only the phase is drawable.
- **Draws with:** `cx.DomainColoring` (a polynomial with 22 zeros; `function` text could
  be long: check its limits), `Dot`s for players, `Line` for the touchline, `calc.LoopIntegral`.

### A3.2 Unroll the loop: the zero-counting staircase (E3) - P
- **Mapping:** walking a circle of radius r -> one horizontal ribbon of colour (angle across,
  phase as hue); every radius stacked bottom to top -> the plane in polar coordinates, cut
  open; colour stripes across one row -> number of zeros inside that radius; a zero ->
  the point where a new stripe is born.
- **Fun:** suspense (grow r and wait for the next stripe), play-along (count stripes).
- **Dumb, delightful moment:** the rows are boring and constant, then suddenly every row
  above one height has one more stripe. You found a zero's distance without solving
  anything.
- **Escalation:** a staircase plot of stripes vs r (Jensen's formula is the beautiful
  continuous version: log |f| averaged on the circle climbs with kinks at the zeros); then
  the same unrolling for a filter (the person's signals interest): count the zeros of
  its denominator inside the unit circle by counting stripes, i.e. check stability without
  finding a single pole.
- **Where it breaks:** a zero exactly on a circle: the ribbon has a black point and the
  stripe count is undefined for that row.
- **Truth:** standard (argument principle in polar form); image unchecked.
- **Draws with:** `cx.DomainColoring` of f(r·e^{iθ}) drawn in an (θ, r) rectangle; the
  function text allows it (`function` takes z; the scene would pass z = exp(...) form or a
  new mapping option; missing: a polar "unroll" parameter).

### A4.1 A wall of 120 ants, each square its own start, coloured by when its highway comes (E4) - P (and a race)
- **Mapping:** each tile -> one Langton's ant from a different random 4x4 starting pattern;
  tile colour -> step at which its highway begins; all ants run together -> a race board.
- **Fun:** stakes and suspense: the viewer bets on a tile; the last one to finish is the
  laugh; and it is an experiment on an open problem (nobody has proved every start ends in
  a highway).
- **Dumb, delightful moment:** all 120 found the highway; arrival from **215** to
  **18,543** steps, median **1,873** (checked). The blank grid (9,975 steps) is slower than
  most "messy" starts: mess helps.
- **Escalation:** bigger seeds, then the sky's the limit: 50,000 phones in a stadium each
  running one seed and lighting up when its highway comes (absurd scale; each needs at most
  a few hundred thousand steps, seconds on a phone). The wall is a picture of the
  conjecture.
- **Where it breaks:** a seed that never finishes inside the cap looks like a
  counterexample and is not one (it may finish later). Say so: the wall cannot prove
  anything.
- **Truth:** checked for 120 random 4x4 seeds with a 60,000-step cap.
- **Draws with:** missing: a grid cellular-automaton object (a `Simulation` with a cell
  grid drawn as a heat map); `Text` for step counters.

### A4.2 One person, a floor of flip tiles, five and a half hours (E4) - S
- **Mapping:** a 50 x 50 floor of reversible tiles (black one side, white the other) -> the
  grid; the person -> the ant; turn right on white, left on black, flip, step -> the rule.
- **Fun:** suspense (will order appear before the building closes?) and absurd patience.
- **Size (checked):** the chaos before the highway fits in **49 x 45** cells; the highway
  (period 104, two cells diagonally per period) locks in from about step **9,975**; at
  2 s a step that is **5.5 hours**. Then the highway walks off a 50-wide floor in about
  25/2·104 ≈ 1,300 steps (43 min).
- **Dumb, delightful moment:** after five hours of mess, the person suddenly finds
  themselves doing the same 104-step dance over and over, drifting towards the car park
  exit.
- **Escalation:** two people (two ants) on one floor; a time-lapse of the floor with the
  person's path as a glowing thread with time as height (chaos is a tangled ball, the
  highway a straight ramp: a third picture, time as space).
- **Where it breaks:** the floor is finite; the highway walks off it. One mistaken flip
  changes everything after (unchecked how much: worth a test).
- **Truth:** checked for the blank grid.
- **Draws with:** same missing grid object; a 3D `Line` for the time-as-height thread.

### A5.1 A phone inside a guitar: rolling shutter lays time out as space (E5) - P (and a play-along)
- **Mapping:** each row of the phone's sensor -> one instant (rows are read one after
  another); a string crossing the rows -> a strip of space read at many times; the string's
  vibration -> a wave drawn down the frame; apparent wavelength in rows -> row rate / string
  frequency.
- **Fun:** play-along (anyone can film their own guitar) and "can't stop seeing it":
  propellers become bananas, fans become pinwheels.
- **Dumb, delightful moment:** the strings look like slow wiggly snakes. With 1,080 rows
  read in 1/30 s, low E (82.4 Hz) shows **2.75** waves down the frame, A **3.67**, high E
  **11** (checked arithmetic). The thickest string is the laziest snake: the picture is a
  spectrum you can read by counting humps.
- **Escalation:** the sensor is a sampler; change the readout speed and the snakes change;
  then the wagon wheel (whole frames as samples) and the folding rule f_apparent =
  f - k·f_s; then the grating lobe (A1.2): space sampled too coarsely.
- **Where it breaks:** readout time differs by phone (often 10-30 ms) and is not published;
  the snakes are qualitative unless you measure it (a film of a known tuning fork does).
- **Truth:** arithmetic checked; the phenomenon is well known; my numbers assume 33 ms
  readout.
- **Draws with:** `pde.Modes` or `pde.Profile` for the string, a raster "sensor" sweep line
  (missing: a scan-line sampler that paints rows over time).

### A5.2 A warehouse of a thousand fans: the folding map you can walk along (E5) - P / S
- **Mapping:** fan n -> true speed n·0.05 rps; its apparent speed on film -> the fold of its
  true speed; walking along the row -> walking along the frequency axis; the places where
  fans stand still -> multiples of the frame rate.
- **Fun:** absurd scale; play-along (predict which fan looks frozen).
- **Dumb, delightful moment:** five-bladed fans at 4.6, 4.8 and 5.0 rps filmed at 24 fps
  look like **-1, 0 and +1** turns-of-a-blade per second (checked): the fan between two
  others looks frozen, and its neighbours spin opposite ways. Along the row, apparent speed
  is a sawtooth: the wagon wheel's graph built from real objects.
- **Size (estimate):** desk fans run roughly 15-25 rps; 500 fans from 0 to 25 rps in
  0.05 rps steps give a standstill every 4.8 rps: five frozen fans along the row.
- **Escalation:** sound: the same fold is why audio needs 44.1 kHz; then space (A1.2).
- **Where it breaks:** a fan with 5 identical blades hides which blade is which, so the fold
  period is 24/5 rps, not 24; that is a feature to explain, not a flaw.
- **Truth:** checked (fold formula, three speeds).
- **Draws with:** rows of rotating `Line` stars; missing: a "camera frame-rate" sampler
  (render the scene at a chosen fps without motion blur).

---

## Part B. Look to concept: toys and everyday wonders, and what hides inside

New engines are numbered E6+.

### B1. Spirograph -> E6: two different gears draw exactly the same star - V
- **Engine:** "A gear rolling in a ring draws the same curve as a second, different gear,
  because the pen's path is a sum of two spinning arrows and you may swap which arrow is
  the ring." **Surprise:** two unrelated things are secretly the same (double generation).
- **Mapping:** the ring and the wheel -> two phasors, z = (R-r)e^{it} + d·e^{-i(R-r)t/r};
  teeth counts -> frequencies; petals -> R/gcd(R, r); trips round the ring -> r/gcd(R, r).
- **Fun:** play-along (predict the petals) and a joke: the wheel almost as big as the ring
  draws the busiest star (96-tooth ring, 95 wheel: **96 petals, 95 trips**); 84 draws a
  lazy **8** (checked).
- **Dumb moment:** ring 5 with wheel 2 and ring 5 with wheel 3, pens on the rim: the same
  star, maximum gap **0.00000** (checked).
- **Escalation:** more arrows -> draw anything (epicycles, Fourier series of a drawing: the
  library is called phasor for a reason).
- **Where it breaks:** with the pen inside the wheel (how the toy works) the partner curve
  needs a pen *outside* its wheel (ring 3, wheel 1.8, pen at 3: gap 0.008 at coarse
  sampling, i.e. the same curve; checked), which no toy wheel has. The break is the hook.
- **Draws with:** `geo.ParametricCurve`, `Line` with `hue_along`; phasor arrows exist in
  the fourier domain.

### B2. A Slinky dropped -> E7: the bottom hovers because the news has not arrived - V
- **Engine:** "The bottom of a dropped Slinky stays in mid-air until the collapse reaches it,
  because nothing at the bottom has changed until a wave carries the news down."
  **Surprise:** impossible that turns out possible (hovering), and the centre of mass falls
  normally the whole time.
- **Mapping:** coils -> masses in a chain of springs (an ODE system, which the viewer knows);
  the collapse front -> a wave in mass coordinate; the hover time -> √(M/K).
- **Fun:** suspense (when does it move?), play-along (film yours in slow motion).
- **Dumb moment:** checked in an ideal (zero-rest-length) chain, total mass 1 kg, stiffness
  30 N/m: with 200 masses the bottom moves **0.0000 m** until 0.17 s and starts at about
  **0.18 s = √(M/K)** (0.0007 m at 0.18 s, 2.8 cm at 0.19 s; 60 masses give the same to
  within a millimetre); the centre of mass falls **0.0491 m** in 0.1 s, exactly g·t²/2.
- **Escalation:** the same delay is the speed of sound: a stretched Slinky as the slowest
  acoustics lab; a tug at the top of a 100 m Slinky (absurd scale) arrives seconds later.
  Ties to the person's acoustics interest.
- **Where it breaks:** real Slinkies have coils touching at the top (pre-tension), so the
  front is a shock, not a linear wave; my attempt to model the collisions gave a numerical
  artefact and is not used. Unchecked for a real Slinky (published slow-motion videos
  show the hover; about 0.3 s for a toy one).
- **Draws with:** `pde.Profile` / a chain of `Dot`s and `Line` springs; a space-time
  diagram (time as space: each coil's height against time, the front a straight line).

### B3. A deck of cards -> E8: eight perfect shuffles put it back, and binary moves any card - V / S
- **Engine:** "Eight perfect out-shuffles return a 52-card deck to order, because an
  out-shuffle doubles every card's position mod 51 and 2^8 = 256 ≡ 1 (mod 51)."
  **Surprise:** the most randomising-looking act is perfectly periodic; and a magician
  moves the top card to any depth by writing the depth in binary (1 = in-shuffle,
  0 = out-shuffle).
- **Mapping:** deck position i -> a number mod 51; out-shuffle -> ×2; in-shuffle -> ×2+1
  (mod 53); a card's journey -> a binary number being written digit by digit.
- **Fun:** a trick (play-along with a real deck), a challenge (put the ace at position 37
  without looking).
- **Dumb moment:** out-shuffle order **8**, in-shuffle order **52** (checked); the binary
  trick works for every position 0-51 (checked). Thirty-seven is 100101: in, out, out,
  in, out, in.
- **Escalation:** the perfect shuffle is the wiring of the FFT (Stone's shuffle network:
  bit-reversal is shuffles); E1's DFT beams are computed by literally shuffling a deck.
  Absurd scale: a deck of 2^20 cards in a warehouse, 20 shuffles to its home.
- **Where it breaks:** nobody shuffles perfectly; real riffles are random (and seven of
  those mix a deck: Bayer-Diaconis, a second, different video).
- **Draws with:** cards as `Line` rectangles with `Text`; missing: a "card/tile" object;
  `nw.Network` for the butterfly.

### B4. A Rubik's cube -> E9: repeat any move and the cube comes home - V (play-along)
- **Engine:** "Repeat any sequence of turns and the cube returns to solved, because there are
  finitely many states and every turn is a reversible permutation of the stickers."
  **Surprise:** chaos that must come back; and the times are odd numbers you would never
  guess.
- **Mapping:** stickers -> 54 points; a turn -> a permutation (a 54x54 permutation matrix,
  for the linear-algebra viewer); a sequence -> a product; its order -> the lcm of its
  cycle lengths.
- **Fun:** play-along (do R U 105 times on camera, time-lapse), a bet ("how many?").
- **Dumb moment:** R then U, repeated: home after **105**; R U': **63**; R U R' U': **6**
  (checked with a 54-sticker model). The stickers of R U move in loops of 7, 7, 15 and 3
  (checked): seven edges go round a loop, five corners go round with a twist, one corner
  stays put and only twists; 105 = lcm(7, 15, 3). Separate clocks, one alarm.
- **Escalation:** the graph of all states as a picture (absurd scale: 4.3·10^19 states;
  spread over 8.1 billion people, about **5.3 billion positions each**, checked
  arithmetic); God's number 20 (cited, not checked).
- **Where it breaks:** the cycle picture explains "comes home" but not God's number, which
  took enormous computer search.
- **Draws with:** 3D cubes (`geo.ParametricSurface` or a missing cubie object);
  `linalg.Matrix` for the permutation matrix.

### B5. A kaleidoscope -> E10: only three triangles make a flat kaleidoscope - V
- **Engine:** "Three mirrors make a seamless kaleidoscope only when their angles are π/p,
  π/q, π/r with 1/p + 1/q + 1/r = 1, because each corner's images must close up after a
  whole number of reflections." **Surprise:** exactly three answers: (3,3,3), (2,4,4),
  (2,3,6).
- **Mapping:** a mirror -> a reflection; a corner of angle π/n -> 2n images around it; the
  angle sum = π -> the flat plane.
- **Fun:** a challenge (build a kaleidoscope from any triangle: watch it glitch), escalation
  into a joke: sum > 1 closes into a ball (the polyhedral kaleidoscope), sum < 1 opens into
  the hyperbolic plane: 2swap's "bad at billiards, ended up in the hyperbolic plane"
  (TASTE.md).
- **Truth:** the integer solutions are elementary (checked by hand); glitches for bad
  angles unchecked as images.
- **Where it breaks:** a real kaleidoscope's tube is finite and mirrors lose light per
  bounce (dimmer copies far out: honest and pretty).
- **Overlap warning:** the person's reverb plan A1 already unfolds a room into its crystal
  of image sources; use this only if it adds the "only three" surprise, or as a callback.
- **Draws with:** `Line` triangles reflected (an `obj.always` composite); a hyperbolic
  tiling object is missing.

### B6. A soap film between pegs -> E11: soap solves the shortest road network, and gets stuck - S
- **Engine:** "Soap film stretched between pegs finds a network with 120° junctions, because
  surface tension shortens it; it stops at a local minimum, because it cannot jump between
  shapes." **Surprise:** a hard problem "solved" in a second, then the catch.
- **Mapping:** pegs between two plates -> cities; the film -> the roads; 120° -> the Steiner
  condition; the shape it falls into -> a local minimum.
- **Fun:** stakes (soap against a computer), a joke (nature is lazy, not clever).
- **Dumb moment:** unit square: spanning tree 3, the X 2.828, soap's answer **2.732**
  (1 + √3; checked). A 2 x 1 rectangle has two soap shapes, **3.732** and **4.464**: dip it
  the wrong way and soap proudly shows you the one 20 % too long (arithmetic: w + √3·h vs
  h + √3·w).
- **Escalation:** 30 pegs, many dips, a histogram of soap's answers; the computer scientist
  who tried this found soap stuck often (cited, not checked).
- **Where it breaks:** this is the break: soap is a local optimiser. 3D films and bubbles in
  frames (Plateau) are the beautiful sequel.
- **Size:** two acrylic plates and pegs; about 1 litre of bubble mix.
- **Draws with:** `nw.Network` for roads, `Line`; a film-relaxation simulation is missing.

### B7. Folding a strip of paper -> E12: fold, fold, fold, open: a dragon that never crosses itself - V / S
- **Engine:** "Folding a strip in half n times and opening every crease to 90° traces a curve
  that never runs over itself, because the crease pattern is the paperfolding sequence,
  which nests copies of itself turned by 90°." **Surprise:** a rule so small it makes
  something huge, and four dragons tile the plane.
- **Mapping:** a crease -> a left or right turn; fold n -> a copy of the curve rotated and
  glued on; 2^n segments -> 2^n strip pieces.
- **Fun:** play-along (fold a receipt five times at the table); absurd scale: 42 folds of
  0.1 mm paper would be **440,000 km** thick, past the Moon (checked arithmetic).
- **Dumb moment:** 14 folds -> **16,384** segments, no edge used twice (checked).
- **Where it breaks:** nobody folds paper more than about 12 times (the record, with a very
  long strip; cited, not checked), so the stunt is the moon, and the moon cannot be done.
- **Draws with:** `Line` with `hue_along` (the spectrum along the curve is the prism look
  exactly).

### B8. Newton's cradle -> E13: conservation laws do not explain it - V
- **Engine:** "One ball in, one ball out is not forced by conservation of momentum and
  energy (two equations, five unknowns), it comes from how the contact force stiffens as
  the balls squeeze." **Surprise:** the textbook explanation is incomplete; soft balls
  make a cradle that fails.
- **Mapping:** balls -> masses; contacts -> one-sided springs with force ∝ squeeze^p;
  p = 1 (linear) vs p = 3/2 (Hertz, real steel).
- **Fun:** a bet ("what do soft balls do?"), a joke the maths makes.
- **Dumb moment:** linear contacts, final velocities **[-0.13, -0.08, -0.03, 0.30, 0.94]**;
  Hertz **[-0.07, -0.03, -0.01, 0.13, 0.99]** (checked; momentum and energy conserved in
  both). Real steel is close to clean but not exact: watch a cradle long enough and the
  middle balls start to wobble.
- **Escalation:** a long chain of Hertz balls carries a solitary wave (cited); tiny gaps
  between balls make it exact (a chain of separate two-ball collisions).
- **Where it breaks:** friction and air; small effects.
- **Draws with:** `Dot`s, `dyn` phase portraits for two balls; a `Simulation`.

### B9. A wobbly café table -> E14: turn it less than a quarter turn and it stops wobbling - V (play-along)
- **Engine:** "A square table on any smooth floor stops wobbling somewhere within a quarter
  turn, because the wobble f(θ) = h1 + h3 - h2 - h4 changes sign after 90° and a continuous
  function that changes sign has a zero." **Surprise:** works on any floor; and the
  linear-algebra fact under it: four heights at a square's corners lie on one plane exactly
  when h1 + h3 = h2 + h4 (the two diagonals share a midpoint height).
- **Mapping:** the four legs -> four floor heights; rotating -> θ; the wobble -> f(θ);
  f(θ + 90°) = -f(θ) -> the sign change.
- **Fun:** play-along tonight at any café; the dumb moment is fixing the table with maths
  in front of friends.
- **Truth:** checked on a random smooth floor: f(0) = +0.0083, f(90°) = -0.0083, zero at
  **53°**; plane test h1 + h3 - h2 - h4 = 0.0 for a plane (checked).
- **Escalation:** rectangular tables (also true, harder proof; cited, unchecked); a floor
  with a step breaks it.
- **Where it breaks:** steep floors (legs slide) and steps; cheap tables with unequal legs.
- **Draws with:** `geo.ParametricSurface` for the floor, a table from `Line`s, `calc.Graph`
  for f(θ).

### B10. Cupping your hand to your ear, or a traffic cone as an ear trumpet -> E15: big sources (and big ears) beam - V (directivity, the person's interest)
- **Engine:** "An opening only picks out a direction once it is wider than the wavelength,
  because from the side its edges hear the sound out of step and cancel." **Surprise:**
  the same cone is a torch at high pitch and useless at low pitch.
- **Mapping:** the cone mouth -> a circular aperture of radius a; pitch -> k = 2πf/c;
  directivity factor Q -> (ka)² / (1 - J1(2ka)/(ka)) for a baffled piston (receiving works
  the same way by reciprocity).
- **Fun:** a challenge (hear a whisper across a park with a traffic cone), play-along
  (cup your hands, hum low then high).
- **Numbers (computed with scipy, baffled-piston model):** hand, about 10 cm across: Q 2.0
  at 300 Hz (no gain beyond a wall), 9 at 3.4 kHz, 82 at 10 kHz. Traffic cone mouth
  70 cm: Q 3.7 at 300 Hz, **40 at 1 kHz** (16 dB). A 4 cm earbud: Q 2.0 at 1 kHz.
- **Escalation:** the far field is the Fourier transform of the opening; then the honest
  conclusion for directional headphones: a head-sized device cannot beam bass with one
  opening, so use many small ears (E1 run backwards, a microphone array).
- **Where it breaks:** a cone is not a piston in a wall (no baffle, a horn); numbers are a
  model, flag them; within 2 dB at high ka is plausible, unchecked.
- **Draws with:** `ac.Directivity` (baffled piston exists), `ac.Wavefront3D`.

### B11. Salt on a speaker-driven plate -> E16: you can see an eigenvector - P
- **Engine:** "Salt on a plate driven at a resonance collects into lines, because each
  resonance is an eigenvector of the plate and salt is thrown off everywhere the eigenvector
  is not zero." **Surprise:** an eigenvector you can see; and equal eigenvalues mix into
  shapes that look like neither.
- **Mapping:** plate -> the matrix (stiffness); a resonance -> an eigenvalue; the pattern ->
  the eigenvector's zero set; two modes with the same frequency -> any mix of them.
- **Dumb moment:** on a square membrane sin πx·sin 2πy - sin 2πx·sin πy =
  2 sin πx sin πy (cos πy - cos πx): the mix of two "stripes" patterns gives a **diagonal**
  line (checked by hand).
- **Fun:** play-along (a speaker, a baking tray, salt); escalation to "two drums that sound
  the same but look different" (isospectral drums; cited).
- **Where it breaks:** a real plate obeys the plate (biharmonic) equation, not the membrane
  one; the formula above is the membrane. Real Chladni figures need `pde.Modes` for plates
  (check if it supports them).
- **Draws with:** `pde.Modes`, `pde.Field`, `cloud.PointCloud` for salt grains.

### Weak or dropped (kept for the fit test to see)
- **Paper fortune teller:** a two-state parity machine (the count's parity picks which four
  flaps you see). Real but no surprise; fails "is the concept cool".
- **Skipping stone:** the "best angle about 20°" is experimental; no NumPy check without a
  fluid model. Unchecked, dropped.
- **Coffee-cup cardioid:** the light curve in a mug (point source on the rim) and a cardioid
  microphone's pickup pattern are the same curve, r = 1 + cos θ, for different reasons.
  A 10-second gag inside a directivity video, not a card; a metaphor if offered as an
  explanation.
- **Galton board:** real, but too familiar (bell curve from coin flips).

---

## Cross-links worth a beat
- **Grating lobe = wagon wheel in space** (A1.2 with A5.1/A5.2): spacing samples space.
- **The perfect shuffle wires the FFT** (B3 with E1): the DFT beams are shuffled cards.
- **Spirograph = two phasors** (B1), the library's name; and winding numbers (E3) count
  how often the pen goes round the centre.
- **Slinky front = the speed of sound** (B2 with acoustics); **ear trumpet** (B10) is the
  directivity video the person first asked for, in costume.

## This hunter's favourites (for the fit test, not a ranking of cards)
1. **A3.1 Football polynomial**: grin sentence "22 players are the zeros of a polynomial, and
   a red card changes the answer from 22 to 21"; really does the maths; the draw (11 - 11 = 0)
   is the laugh; the prism domain colouring is the beauty.
2. **A2.1 Nim skyline**: the whole game in one picture, and the 1-or-3-never-2 surprise is new
   to most viewers.
3. **A5.1 Guitar rolling shutter**: everyone can film it tonight; it is literally time laid
   out as space.
4. **B9 Wobbly table**: shortest path from a café to a theorem, with a linear-algebra fact
   inside.
5. **B3 Card shuffles**: a real trick, binary, and it lands on the FFT.
6. **A1.1 Party map**: the honest map (16 % private) is the best "where it breaks" beat in
   the directivity family, and leads straight to the headphone question.
