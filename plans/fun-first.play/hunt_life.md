# Hunt: everyday life, people and the body (step 2)

Hunter's family: kitchens, traffic, lifts, queues, parties, post; crowds, voting, gossip, a
stadium; juggling, dancing, folding paper, clapping, walking. Engines E1-E5 from
`engines.md`. Quantity over judgement; silly ones are in. Each pairing says whether it
**really does the maths** (faithful model / working stunt) or is **only a metaphor**.

Truth checks: `/tmp/claude-0/s/941267601588/scratchpad/checks.py` (NumPy; numbers quoted
below come from it). Anything not run there is marked "unchecked".

Summary table (19 pairings):

| # | Engine | Look | Role | Real maths? |
|---|---|---|---|---|
| 1.1 | E1 | The conga line that comes home | new picture / vehicle | faithful |
| 1.2 | E1 | Green-wave traffic lights (a road's beam pattern) | vehicle | faithful (binary, not sinusoidal) |
| 1.3 | E1 | The stadium claps for one seat | stunt | works (statistically checked) |
| 1.4 | E1 | Your head is a two-microphone array | vehicle | faithful at low pitch; head shadow ignored |
| 1.5 | E1 | The Mexican wave that would need Mach 1 | stunt (thought experiment) | true; not performable |
| 2.1 | E2 | The dance floor where couples cancel (wallflowers = winning move) | vehicle + stunt | faithful |
| 2.2 | E2 | Hallway light switches that play Nim | stunt | works (real house wiring) |
| 2.3 | E2 | Finger binary: the winning move is a rude gesture | stunt | faithful |
| 2.4 | E2 | Who washes the last plate (misère Nim in a kitchen) | vehicle | faithful but hat-ish |
| 3.1 | E3 | Friends pointing at trees on a park walk | vehicle | faithful (it is the proof) |
| 3.2 | E3 | Walking the dog round a lamppost (Rouché) | vehicle | faithful |
| 3.3 | E3 | Stadium card stunt of a domain colouring, counted from the concourse | stunt / new picture | faithful; breaks by sampling (checked) |
| 4.1 | E4 | The guest who dances on a light-up floor and leaves through the wall | vehicle | faithful |
| 4.2 | E4 | The lost tourist who always finds the highway | vehicle + absurd scale | faithful |
| 4.3 | E4 | A stadium card section as the grid, a runner as the ant | stunt | works (size checked) |
| 5.1 | E5 | The stadium wave that goes backwards | stunt | works (checked) |
| 5.2 | E5 | The dripping tap and the phone strobe (kitchen time fountain) | stunt / vehicle | works (known home experiment) |
| 5.3 | E5 | Your birthday is a wagon wheel | new picture | faithful |
| 5.4 | E5 | The party strobe and the spinning dancer / levitating juggler | vehicle | faithful |

---

## E1. Many private beams from one array

### 1.1 The conga line that comes home
- **Look / role:** new picture that can carry the whole thread (vehicle). Each speaker is a
  dancer holding an arrow card; the line walks head-to-tail, each dancer taking one step in
  the direction of their arrow. Where the line ends is the sound a listener hears.
- **Mapping:**
  - speaker n's contribution at angle θ -> dancer n's step, direction n·ψ(θ)
  - array output (the sum of phasors) -> where the conga line ends up
  - beam peak -> the line marches off dead straight (all steps aligned, length N)
  - null -> the line curls into a closed regular N-gon and ends exactly where it started
  - beam k's weights -> an extra turn of 2πk/N per dancer
- **Fun:** play-along (the viewer predicts where the line ends) and a joke the maths makes:
  silence is a conga line that comes home.
- **Dumb, delightful moment:** the listener walks across the room; the conga line curls up,
  closes into an octagon, and everyone is back at the bar; silence.
- **Escalation:** eight beams = eight conga lines with eight curl rates. Stand in beam 3's
  seat: line 3 marches straight while lines 0,1,2,4..7 each close into a polygon (they are
  curled by 2π(k−3)/N per dancer, a whole number of turns in total). That *is* the DFT
  orthogonality, and it is why there is no crosstalk. Then: more dancers = narrower beam
  (the line straightens over a narrower range of angles) -> "big sources beam".
- **Where it breaks:** one pitch only; at another pitch every dancer's turn changes and the
  octagon no longer closes (broadband smear). Also only the far field.
- **Truth:** faithful; it is the array factor drawn as a walk. Checked: DFT rows orthogonal
  to 1e-15.

### 1.2 Green-wave traffic lights: a road has a beam pattern
- **Look / role:** vehicle. A road with N traffic lights, each offset from the last so a car
  at the design speed meets every light green (a "green wave", real traffic engineering).
- **Mapping:**
  - lights -> array elements (spacing d)
  - offset per light τ -> steering phase
  - a car's speed v (through d/v) -> listening direction (sin θ)
  - fraction of greens hit -> the beam pattern
  - light cycle T (lights are periodic) -> the wrap of phase, giving grating lobes
- **Fun:** stakes (who gets home first) and a joke the maths makes: a jogger also gets all
  greens.
- **Dumb, delightful moment:** with lights 200 m apart, cycle 60 s, designed for 12.5 m/s
  (45 km/h), a jogger at 2.6 m/s also hits all ten greens: they arrive one whole cycle late
  at every light. That speed is d/(τ+T) exactly. A grating lobe, in running shoes.
  (Checked: all-green speeds 10.4-12.5 m/s and 2.53-2.63 m/s.)
- **Escalation:** more lights -> narrower range of speeds that get all greens (main lobe
  ∝ 1/N); the two-way street problem (a green wave in both directions only works for
  special spacings) is steering two beams with one set of weights; a grid city.
- **Where it breaks:** a light is on/off (a square wave), not a sinusoid, so the pattern is
  "fraction of greens", not a smooth lobe; cars do not superpose. It does steering and
  grating lobes faithfully, not the "N private beams" part of E1.
- **Truth:** checked (fraction-of-greens vs speed).

### 1.3 The stadium claps for one seat
- **Look / role:** stunt. 60,000 people each clap once, at a time scheduled by their earpiece
  (t_i = T − r_i / c, r_i = their distance to seat 23F). Seat 23F hears one enormous CLAP;
  everyone else hears a rattle of applause.
- **Mapping:**
  - people -> array elements; their clap times -> delays (focusing = steering to a point)
  - seat 23F -> the beam's focus
  - the rattle elsewhere -> sidelobes (incoherent)
  - eight target seats, each person clapping eight times -> eight private channels
- **Fun:** absurd scale, challenge, stakes (can 60,000 strangers whisper to one person?).
- **Dumb, delightful moment:** the person in 23F gets one gunshot-loud clap; their
  neighbour three seats away hears "brrrrap".
- **Escalation:** each person claps a rhythm (eight seats, eight different rhythms) -> eight
  private Morse messages from one crowd. Run backwards: the stadium of microphones that
  hears one fan.
- **Where it breaks:** humans jitter ~20 ms, which is 7 m of sound travel, so the focus is a
  blob, not a seat; claps are impulses so the gain is from timing coherence (a crowd of
  arrivals in one instant), not exact phase cancellation. No true silent nulls.
- **Size (honest arithmetic):** bowl ~200 m across, so travel times span 200/343 ≈ 0.58 s.
  Simulated 60,000 clappers in an elliptical bowl, 20 ms timing jitter: at the target,
  11,785 claps land in the loudest 10 ms; at the opposite seat only 1,526 (arrivals smeared
  over 0.84 s). About 8× denser, ~9 dB, and a crack instead of a rumble. Works; checked.
- **Real maths?** yes for focusing by delay-and-sum; metaphor-free.

### 1.4 Your head is a two-microphone array (directional hearing)
- **Look / role:** vehicle, and the person's own headphone project.
- **Mapping:**
  - ears -> two elements 0.18 m apart
  - interaural time difference (max ≈ 525 µs) -> phase difference across the array
  - the cone of confusion (front/back mix-ups) -> a line array's rotational symmetry about
    its axis: two points can only tell you an angle from the axis
  - turning your head -> steering
  - phase cues failing above ~1-1.5 kHz -> spatial aliasing / grating lobes: at 1 kHz
    d/λ = 0.52, at 2 kHz 1.05, so one phase difference fits several directions
- **Fun:** play-along (close your eyes, a friend snaps fingers directly in front and behind;
  you can't tell), a joke the maths makes (your brain switches to loudness cues exactly
  where the array starts aliasing).
- **Dumb, delightful moment:** a friend clicks behind you and you point in front.
- **Escalation:** eight microphones on a headband = eight DFT beams = eight people at a
  dinner party heard separately (the cocktail-party problem): the headphones.
- **Where it breaks:** the head is not transparent: head shadow and the outer ear's shape
  give level and spectral cues that a bare two-mic array lacks (that is how real people
  break the cone of confusion). The model is faithful only for the time/phase cue.
- **Truth:** arithmetic checked (d/λ, ITD); duplex theory is textbook, not re-derived.

### 1.5 The Mexican wave that would need to go Mach 1
- **Look / role:** stunt as a thought experiment (and a great "why" beat).
- **Mapping:**
  - people in a row -> elements; each shouts "HEY" as they stand -> each element fires
  - the wave's speed along the row -> trace velocity of the array's phase
  - direction of the shout's beam -> sin θ = c / v_wave (trace-velocity matching)
- **Fun:** a joke the maths makes, absurd scale.
- **Dumb, delightful moment:** real stadium waves travel ~12 m/s (about 20 seats/s;
  Farkas et al., Nature 2002), so sin θ = 343/12 ≈ 29: no angle exists, the HEY beams
  nowhere. To beam its shout, the wave must go faster than sound, round the stadium in under
  two seconds.
- **Escalation:** this is exactly why a slow bending wave on a big panel radiates badly and
  a fast one beams (coincidence); and a supersonic wave's beam is a Mach cone.
- **Where it breaks:** humans cannot react in the ~1 ms per seat it needs (0.73 ms per 0.5 m
  seat for 30° off broadside). Not performable; true as physics.
- **Size:** any row; the limit is 1 ms timing, which no crowd has.

---

## E2. Nim: one bit-rule, no search

### 2.1 The dance floor where couples cancel
- **Look / role:** vehicle, with a stunt at the end. Piles are parties of guests who arrive
  in groups of 1, 2, 4 and 8 (each pile written in binary as groups). On the dance floor,
  groups of the same size pair up and dance off. Whoever is left without a partner is a
  wallflower.
- **Mapping:**
  - pile size -> a party of guests arriving in binary-sized groups (13 = 8 + 4 + 1)
  - XOR -> equal-size groups pairing off (a ⊕ a = 0: couples leave the floor)
  - nim-sum -> the wallflower groups left standing
  - losing position (nim-sum 0) -> nobody left on the floor
  - winning move -> send home guests from one party so that no wallflowers remain
- **Fun:** play-along (the viewer pairs groups faster than the narrator), challenge, and the
  stunt: a room of people who know nothing about Nim beats you, just by pairing up.
- **Dumb, delightful moment:** "the wallflowers tell you the winning move."
- **Escalation:** the whole stadium as the dance floor; misère (last-move-loses) changes
  only the ending; Grundy numbers (every impartial game turns into a party of this kind).
- **Where it breaks:** turning a pile into binary groups is the step a real crowd fumbles;
  and why some single party can always absorb the wallflowers (it must contain the biggest
  wallflower group) needs one honest proof beat, not dancing.
- **Size:** three piles up to 15 -> at most 45 guests. Real.
- **Truth:** faithful: per-bit parity is XOR (trivial check).

### 2.2 Hallway light switches that play Nim
- **Look / role:** stunt (the redstone moment, in a house). A staircase light switched from
  top and bottom is an XOR gate; a hotel corridor light switched from N doors (two 3-way
  switches + N−2 intermediate/4-way switches) is an N-input XOR. Every home already has the
  Nim computer in its hallway.
- **Mapping:**
  - bit b of pile p -> one switch on bulb b's circuit
  - nim-sum bits -> four bulbs
  - losing position -> the house goes dark
  - a move -> flip some switches of ONE pile so that every bulb goes out, while the pile's
    number goes down
- **Fun:** challenge ("can my hallway beat me at Nim?"), and a joke: "when the house goes
  dark, you're losing".
- **Dumb, delightful moment:** an electrician's diagram from a DIY manual, captioned "Nim
  engine".
- **Escalation:** add a counter (a dial per pile) and it plays alone; Grundy values need
  more than XOR wiring.
- **Where it breaks:** the switches show the binary, they don't make it: someone must set
  each pile's switches to its binary size (a rotary dial per pile). The bulbs say whether
  you are winning; finding the move is still you flipping switches until the lights die.
- **Size:** 3 piles up to 15 -> 4 bulbs × 3 switches = 12 switches (8 three-way + 4 four-way).
  Hardware-store sized. Works (multiway switching is XOR).

### 2.3 Finger binary: the winning move is a rude gesture
- **Look / role:** stunt. Each player's hand shows a pile in finger binary (thumb 1, index 2,
  middle 4, ring 8, little 16; 0-31 on one hand). Put two hands side by side: a finger up on
  both cancels (fold it), up on one stays. That is XOR, done under the table.
- **Mapping:** pile -> a hand; bit -> a finger; XOR -> fingers that are up on an odd number
  of hands; nim-sum 0 -> a closed fist.
- **Fun:** play-along (the viewer does it now), a joke the maths makes.
- **Dumb, delightful moment:** the nim-sum comes out 4: the only raised finger is the middle
  one. The game flips off the losing player. (The "4 in finger binary" joke is old and
  well-known; it is still funny.)
- **Escalation:** three piles need three hands (borrow a friend); a stadium of hands.
- **Where it breaks:** piles above 31 need toes. More than two hands: you must count raised
  fingers per position, mod 2.
- **Size:** one hand per pile. Truth: faithful.

### 2.4 Who washes the last plate (misère Nim in a kitchen)
- **Look / role:** vehicle (weak). Flatmates take any number of dirty plates from one stack;
  whoever takes the last plate has to wash up, so last-move LOSES (misère).
- **Mapping:** stacks -> piles; taking plates -> a move; last plate -> misère loss.
- **Fun:** stakes (chores); the joke the maths makes: the winning strategy is identical to
  normal Nim until every stack has at most one plate, then flips.
- **Dumb, delightful moment:** the flatmate who always wins washing-up "fairly".
- **Escalation:** the misère twist is famously hard for most games but trivial for Nim.
- **Where it breaks:** the kitchen adds little beyond the stakes: close to a hat. Keep only
  as the misère beat inside 2.1.
- **Truth:** faithful (it is Nim), but the look reveals nothing extra.

---

## E3. Counting hidden zeros from the fence

### 3.1 Friends pointing at trees on a park walk
- **Look / role:** vehicle; it is literally the proof. f(z) = ∏(z − z_k): each zero is a
  tree. A group of friends walks the park fence together; each friend keeps one arm pointed
  at "their" tree. arg f is the sum of their arm angles (the phase of a product is the sum of
  phases).
- **Mapping:**
  - zero z_k -> a tree; factor (z − z_k) -> the friend assigned to that tree
  - arg(z − z_k) -> that friend's arm angle
  - arg f -> the sum of all arm angles (what one observer sees as the colour)
  - a tree inside the loop -> its friend spins one full turn; outside -> wiggles and returns
  - a pole, factor 1/(z − p) -> a friend who mirrors their arm (angle −arg(z − p)), so a
    pole inside subtracts a turn
- **Fun:** play-along (guess which friend gets dizzy), a joke (the inside friends spin, the
  outside friends just wave).
- **Dumb, delightful moment:** after one lap, three friends have spun round once and
  stagger; the rest stand exactly as they started. Three trees inside.
- **Escalation:** fire the friends: you only see the total (the domain colour on the fence),
  and the count still works; then an analytic function whose "trees" nobody knows (count
  zeros of e^z − z inside a circle).
- **Where it breaks:** the friends need to know where the trees are, which is the very thing
  we don't know; the twist is that the sum is visible without them.
- **Truth:** faithful (standard argument).

### 3.2 Walking the dog round a lamppost (Rouché)
- **Look / role:** vehicle for robustness. You walk a path round a lamppost; your dog's leash
  is always shorter than your distance to the post; so the dog goes round the post as many
  times as you do. (A standard picture of Rouché's theorem.)
- **Mapping:**
  - lamppost -> 0 in the w-plane
  - your path -> f(z) as z walks the fence (e.g. z^n on a big circle)
  - the dog -> f + g (the full messy polynomial)
  - leash length -> |g|, which must stay below |f|
- **Fun:** suspense (will the dog sneak round the wrong side?), a joke.
- **Dumb, delightful moment:** the dog tries to cut back round the post and the leash just
  isn't long enough.
- **Escalation:** count zeros of z^5 + 3z + 1 in a circle by walking z^5 (or 3z) with the
  rest as the dog; the fundamental theorem of algebra on a big enough walk.
- **Where it breaks:** if the leash ever gets longer than your distance to the post, the
  count is off; picking the walker is the art.
- **Truth:** faithful.

### 3.3 Stadium card stunt: a domain colouring counted from the concourse
- **Look / role:** stunt and new picture. Every seat holds up the card whose colour is
  arg f at that seat (the stadium becomes a domain colouring). Zeros sit on the pitch, where
  nobody is. You walk the concourse and count how many times the colours cycle.
- **Mapping:** seat -> sample point z; card colour -> arg f(z); the pitch -> the region;
  colour turns round the concourse -> zeros on the pitch.
- **Fun:** absurd scale, play-along (count the rainbows), a joke: counting players on the
  pitch without looking at it.
- **Dumb, delightful moment:** a fan who never looked at the pitch announces "five".
- **Escalation:** poles wind the colours backwards; a moving zero walking off the pitch makes
  the count drop by one as it crosses the concourse.
- **Where it breaks:** sampling. If neighbouring seats differ by more than half a turn, you
  miscount. Checked: five zeros times a fast factor e^{8iz} on a square concourse: 20 seats
  counted 0; 40 seats counted 5. (This links E3 to E5: aliasing round the fence.)
- **Size:** a 360-seat concourse ring is plenty here; any stadium works. Real maths.

---

## E4. Langton's ant

### 4.1 The guest who dances on a light-up floor and leaves through the wall
- **Look / role:** vehicle. A generic light-up disco floor; a dancer follows the rule: lit
  tile -> turn left, dark -> turn right, the tile toggles under the step.
- **Mapping:** tile -> cell; lit/dark -> black/white; dancer -> ant; leaving -> the highway.
- **Fun:** suspense (when will they leave?), absurd duration.
- **Dumb, delightful moment:** after ~10,000 steps of chaos (checked: highway begins at
  step ~9,975), the dancer heads off diagonally and keeps going, straight through the wall.
- **Escalation:** other floors: start with some tiles lit, the dancer still always leaves
  (proven: the ant's path is unbounded from any finite start, Cohen-Kong), but whether it
  always leaves by a highway is open. More colours (LLRR makes symmetric patterns; RLR
  stays chaotic). Two dancers.
- **Where it breaks:** a finite floor; the ant's rule is deterministic but the "why 10,000"
  has no answer.
- **Size:** the chaos fits in a 49 × 45 box (checked) -> 50 × 50 tiles; at 0.5 m tiles a
  25 m floor; at one step a second, 2.8 hours of dancing. Faithful.

### 4.2 The lost tourist who always finds the highway
- **Look / role:** vehicle with absurd scale. In a grid city, a tourist's rule at each
  junction: no flag -> turn right and plant one; flag -> turn left and take it.
- **Mapping:** junctions -> cells; flags -> black; tourist -> ant; highway -> the highway.
- **Fun:** a joke the maths makes (the attractor really is called a highway), absurd scale.
- **Dumb, delightful moment:** "after 800 km of walking in circles they find the highway
  out of town": 10,000 blocks × 80 m ≈ 800 km.
- **Escalation:** two tourists; a river (obstacle) in the city; the open problem.
- **Where it breaks:** a real city is not an infinite grid; the highway leaves town.
- **Truth:** faithful (same rule).

### 4.3 A stadium card section as the grid, a runner as the ant
- **Look / role:** stunt. A 50 × 50 block of seats (2,500 fans, each with a two-sided card);
  a runner moves seat to seat, the fan flips their card, the runner turns by the card.
- **Fun:** absurd scale, suspense, the crowd sees the highway emerge.
- **Dumb, delightful moment:** the runner exits the section diagonally into the hot dog
  queue.
- **Where it breaks:** seats are not on a square grid (aisles); 10,000 flips at a few
  seconds each is 8+ hours.
- **Size:** 50 × 50 = 2,500 cards (checked box 49 × 45); ~10,000 steps. Works, slowly.
  Weak as a separate card; merge with 4.1 as its absurd-scale escalation.

---

## E5. Fast looks slow or backwards (sampling folds frequencies)

### 5.1 The stadium wave that goes backwards
- **Look / role:** stunt (and a new picture: a crowd is a sampled signal). Each person bobs
  up and down with period T; person n lags person n−1 by a fixed phase. If the lag is more
  than half a cycle per seat, the wave you see runs the other way.
- **Mapping:** people -> samples in space; bob phase lag per seat -> spatial frequency;
  visible wave -> the alias; half a cycle per seat -> Nyquist.
- **Fun:** challenge ("we tell the crowd clockwise; it goes anticlockwise"), a joke the
  maths makes.
- **Dumb, delightful moment:** wavelength 1.2 seats (300° lag per seat) looks exactly like
  a wave of wavelength 6 seats travelling backwards (−60° per seat). Checked.
- **Escalation:** the same crowd as a speaker array: speakers more than half a wavelength
  apart beam in wrong directions too (grating lobes ARE spatial aliasing): ties E5 to E1
  and to the ears (1.4). Then time sampling (filming the crowd at a frame rate).
- **Where it breaks:** people must keep a precise lag (a per-seat metronome in an earpiece);
  a real crowd improvises.
- **Size:** one row of ~30 people, period 2 s, each following a click track offset by
  1.67 s from their neighbour. Performable.

### 5.2 The dripping tap and the phone strobe (kitchen time fountain)
- **Look / role:** stunt / vehicle at home. A tap drips at a steady rate; a phone strobe
  app flashes at nearly the same rate; drops hang still, or crawl upward.
- **Mapping:** drip rate -> signal frequency; strobe -> sampling rate; apparent drop motion
  -> alias frequency f − k f_s (negative -> drops rise).
- **Fun:** play-along (try it tonight), suspense.
- **Dumb, delightful moment:** water falling up into the tap.
- **Escalation:** tune the strobe to half the drip rate (drops appear doubled); then
  helicopter blades that "hover" on film when rotor rate matches frame rate.
- **Where it breaks:** a tap rarely drips evenly enough; the classic build vibrates the
  stream with a speaker at a fixed frequency to make drops regular.
- **Size:** one tap, one phone. Unchecked here, but a well-known home build ("time
  fountain").

### 5.3 Your birthday is a wagon wheel
- **Look / role:** new picture. The weekday wheel spins once a week; you look at it once a
  year (your birthday). 365 = 52 × 7 + 1, so the wheel has turned 52 1/7 times between
  looks and you see it creep forward one day per year (two after a leap day).
- **Mapping:** weekday wheel -> the spinning wheel; your birthday -> the frame; apparent
  creep -> the alias.
- **Fun:** a joke the maths makes, play-along (check your own).
- **Dumb, delightful moment:** with a 364-day calendar (a real reform proposal: 13 months of
  28 days), the wheel would freeze: your birthday on a Tuesday forever (364 mod 7 = 0).
- **Escalation:** the moon rising ~50 min later each day (a 24.84 h cycle seen every 24 h),
  the leap-year jitter, the 28-year calendar cycle.
- **Where it breaks:** leap years make the sampling uneven.
- **Truth:** faithful (checked: 365 mod 7 = 1, 366 mod 7 = 2, 364 mod 7 = 0).

### 5.4 The party strobe and the spinning dancer / levitating juggler
- **Look / role:** vehicle. A dancer spins at 2.1 turns/s under a 2 Hz club strobe and seems
  to turn slowly at 0.1 turns/s; at 1.9 turns/s, slowly backwards.
- **Mapping:** spin rate -> f; strobe -> f_s; apparent spin -> f − k f_s.
- **Fun:** play-along, a joke (the dancer moonwalks without moving their feet).
- **Dumb, delightful moment:** a juggler under a strobe matched to the throw rate: the balls
  hang in the air.
- **Escalation:** sweep the strobe: the apparent spin is a sawtooth in the true rate (the
  folding diagram, which is where the beauty can live).
- **Where it breaks:** a human cannot spin at a constant rate; a juggler's balls are not
  identical (a frozen juggle still shows colours swapping).
- **Truth:** faithful. Close to the engine's own wagon-wheel example, so the least new.

---

## Notes for the fit test

- **Strongest (my view):** 1.1 conga line (the cleanest new picture of E1; null = the line
  comes home), 2.2 hallway switches (a true redstone-style stunt in every house), 5.1 the
  backwards stadium wave (performable, and it ties E5 to E1's grating lobes and the ears),
  1.4 the head as an array (the person's headphone project), 1.3 the stadium clap
  (absurd scale that genuinely works, ~8× denser at the focus), 3.1 pointing friends (it is
  the proof).
- **Recurring venue:** the stadium appears in 1.3, 1.5, 3.3, 4.3 and 5.1. One video could
  use a stadium as its world; a fit tester should avoid five stadium cards.
- **Cross-links worth a card:** grating lobes = spatial aliasing (1.2, 1.4, 5.1, 3.3's
  miscount): one engine seen from two sides.
- **Weak / hat-ish:** 2.4 (kitchen misère: only stakes), 4.3 (merge into 4.1), 5.4 (the
  engine's own example in party clothes). 1.5 is true but unperformable; best as a single
  beat inside an E1 video.
- **Only metaphors (dropped before writing):** a roundabout "counting zeros" (heading turns
  once for any loop, it counts nothing); lawn-mower stripes as Langton cells (a mower sets
  direction, it doesn't toggle); "gossip as beams" (no superposition).
