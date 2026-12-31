# Fun-first video ideas (/scene-play, deep, 2026-12-31)

Fourteen ideas survived the fit test (`plans/fun-first.play/fit.md`). Each is ranked
here, with an arc sketched for it. Every number below is one the fit test re-ran in
`plans/fun-first.play/fit_checks.py` (plain NumPy, about 10 s), unless it says **unchecked**.
None was dropped: each still had somewhere to go once its arc was sketched. The bottom three are
the weakest, and their cards say why.

## The list

| # | The pitch | In one plain line |
|---|---|---|
| ★1 | **Count the footballers without looking: walk the touchline and point** | Players are hidden points on a colourful pitch; you count them just by how many times your arm spins as you walk round the edge. A red card makes it 21, and if the away team are "anti-players" the count says it's a draw. |
| ★2 | **A traffic cone hears a whisper across the park but is deaf to bass, so how could headphones ever point?** | Why big openings pick out one direction and small ones can't, told with cupped hands, a traffic cone and your own two ears. It ends on the real trade-off inside directional headphones. |
| ★3 | **Your hallway light switches can play a perfect game** | A matchstick game that seems to need a huge rulebook is won by one tiny rule. The rule is so simple that hallway light switches, cellophane or one hand can play it without ever losing. |
| 4 | **The pendulum desk toy plays its show backwards halfway through, and speakers grow ghost beams for the same reason** | One desk toy explains two things: why its second half is its first half in reverse, and why a row of speakers spaced too far apart beams sound in two directions at once. |
| 5 | **Silence is a conga line that comes home** | Eight speakers on a table send eight private songs to eight seats. What you hear is drawn as a conga line of dancers, and silence is the line closing into a star and ending where it began. |
| 6 | **Walk a compass once round a fridge magnet and the needle spins twice** | A compass on a walk counts what's inside the loop. Two magnets facing each other hide a "minus one" spot, and the same counting finds the silent places in a room full of speakers. |
| 7 | **Photograph a clock every 59 minutes and the minute hand runs backwards** | Taking pictures too slowly makes spinning things lie, in a way you can predict exactly: clocks, fans, your birthday's weekday, and a piano run that comes back down out of tune. |
| 8 | **Drop a Slinky and its bottom hangs in mid-air until the news arrives** | The bottom of a falling Slinky doesn't move until a wave carries the news down, and on the Moon it would hang exactly as long. |
| 9 | **Newton's cradle doesn't do what the textbook says** | "One ball in, one ball out" isn't forced by the rules everyone quotes. Soft balls make a cradle that fails, and why steel works is the real story. |
| 10 | **A person flipping floor tiles by two rules wanders for five and a half hours, then marches off in a straight line** | Two tiny rules make hours of mess and then a sudden straight road, and nobody can prove that always happens. You can bet on it. |
| 11 | **Eight perfect shuffles put a deck back in order, and a magician spells a card's new place in binary** | The most random-looking act with a deck is perfectly regular, and the same idea solves a twisty cube after 105 identical turns. |
| 12 | **Soap finds the shortest road network in a second, and is sometimes proudly wrong** | Dip pegs in bubble mix and the film draws the shortest roads joining them, except when it gets stuck on a worse answer and stays there. |
| 13 | **Salt on a humming baking tray draws the shapes the tray likes to wobble in** | Each special pitch makes salt gather on still lines, and two patterns that share a pitch mix into a shape that looks like neither. |
| 14 | **Fold a receipt in half ten times, open every crease to a right angle, and it never crosses itself** | Folding paper builds a dragon-shaped curve that never runs over itself, and 42 folds would reach past the Moon. |

**My top three.**
- **★1 Footballers:** the complex analysis and colour-wheel pictures you love, carried by a
  costume that *is* the proof (your arm's angles really do add up to the colour at your feet).
  The red card and the 11 − 11 draw are good laughs that come from the maths itself.
- **★2 Traffic cone:** this is your own question (why big sources beam, the directivity
  factor) and your own project (directional headphones). The cone that fails at bass and the
  tiny microphone pair that wins but hisses make a real twist, with a real answer at the end.
- **★3 Light switches:** the closest to 2swap's Connect 4 bot. It is a quest for the
  smallest machine that never loses: a cool shortcut first, then dumber and smaller machines
  as the punchline, and one new picture of the whole game (the skyline) for the beauty.

They could also run as series. Cards 2, 4 and 5 make a directivity trilogy (one opening,
spacing and ghosts, many private beams), and cards 1 and 6 are one counting idea seen twice
(colour on a pitch, a needle on a table).

---

## The cards

### 1. Count the footballers without looking: walk the touchline and point

**What you see:** A football pitch seen from above, with 22 glowing players on it. You aren't
allowed to look inside the lines; all you can do is walk once round the touchline while
pointing one arm at every player at the same time. Arms pointing at players on the pitch
sweep all the way round as you walk; arms pointing at someone in the car park wobble a bit
and come back. Count the full spins and you get 22. Then the pitch lights up as a field of
colour, each player a bright point where every colour meets. Walking the edge now means
watching the colour at your feet go round the rainbow, once per player inside.

**Why it works:** the colour at any spot is just the sum of the directions from that spot to
every player, so one lap adds one full turn of colour for each player inside and nothing for
anyone outside.

**The laugh:** a red card: one player walks off and the count drops to 21. Then make the away
team "anti-players", so you point *away* from each one, and the touchline reports
11 − 11 = 0. The maths calls it a draw.

**Where it goes:** cut the pitch in two and the counts add up, so you can hunt for players
by halving, like Minesweeper with any shape you like. Then a circle grows from the centre
spot and the count climbs as it swallows players. On a huge circle the farthest player's arm
wins, which is why every polynomial has exactly as many hidden points as its highest power
says. Finally a pitch where nobody knows where the players are, and the walk still counts
them.

**Where it breaks:** a substitute warming up *on* the touchline: your arm whips round at
them and the count can't be read. And for functions that aren't a neat list of players, the
pointing story becomes a limit.

**For the planner:**
- Concept: "the number of zeros inside a loop equals the turns of arg f round it, because
  arg of a product is the sum of the args, and each zero inside adds 2π" (argument principle,
  winding number). Surprise: you count what is inside without looking inside.
- Look and role: football pitch and the walker's arms (vehicle; it is the proof); the domain
  colouring of the pitch and its unrolling into a polar strip, where each zero starts a new
  colour stripe (new pictures).
- Mapping: player -> zero; your arm toward a player -> arg(z − z_k); colour at your feet ->
  arg f; full arm spins in one lap -> zeros inside; away team pointed away from -> poles.
- Arc (vehicle arc):
  1. Cold open: the pitch, 22 players, the rule "no looking inside, only walk the edge".
     The viewer predicts what the arms do.
  2. The walk with all 22 arms; the counter reaches 22. Play-along: walk round your table
     pointing at a mug (one spin), then at the fridge next door (a wobble and back).
  3. Why: arg of a product is a sum of args, built term by term from two players, then 22.
  4. ★beauty: the pitch dissolves into the prism domain colouring, players as glowing points
     where all hues meet; the lap is a walk round the wheel; the plane unrolls into a polar
     strip where each zero is the birth of a stripe.
  5. ☺laugh: the red card (21), then the away team as poles: 11 − 11 = 0, a draw.
  6. Escalate: halve the loop (counts add); the radius knob on z⁵ + 3z² + 1 counts 0, 2, 2, 5
     at R = 0.3, 0.8, 1.2, 3. It steps by two because zeros of a real polynomial come in
     mirror pairs at the same distance. Then "the biggest arm wins": the Fundamental Theorem
     of Algebra.
  7. Break and back in the look: the substitute on the touchline; e^z − z, where nobody
     knows the players and the fence still counts.
- Truth: checked (`fit_checks.py`, E3 winding, `turns()`): 22.000 turns with random
  positions, 21.000 after one walks off, 0.000 with the away team as poles; radius knob
  0, 2, 2, 5 (zero radii 0.575 ×2, 1.415 ×2, 1.509; the hunt's "one at a time" was wrong,
  see fit.md corrections). Unchecked: any count for e^z − z; the |f| ≈ 10^40 remark on the
  touchline.
- Draws with: `cx.DomainColoring` (f as a product of 22 factors; prism `radius` makes each
  zero glow; `a` can move one player), `Dot` (players), `Line` with `progress` (the
  touchline walk), `linalg.Arrow` (arms), `cx.ComplexMap` for the polar unrolling (unchecked
  that its formula grammar takes `log`). Missing: a domain colouring whose zeros and poles
  are a list of movable points (now only the one constant `a`); a turn counter that walks a
  loop and shows the running turns of arg f.

### 2. A traffic cone hears a whisper across the park but is deaf to bass, so how could headphones ever point?

**What you see:** Someone cups their hands behind their ears in a park and a far-off whisper
gets clearer. They swap their hands for a traffic cone held to one ear like an old ear
trumpet, and the whisper jumps right up. Then a friend hums a deep note into the same cone
and it makes almost no difference at all. Next, their own head: two ears a hand-width apart,
turning to find a sound. Last, two tiny microphones a fingertip apart beat the cone at the
deep note, but only by going very quiet, so they hiss.

**Why it works:** sound coming from the side reaches the far edges of an opening at
different moments and cancels itself. That only happens when the opening is wider than the
sound's wave, and deep notes have waves longer than a traffic cone.

**The laugh:** the 70 cm cone makes a 1 kHz whisper about 16 dB louder, then you hum a bass
note into it and it does almost nothing: barely better than standing with your back to a
wall.

**Where it goes:** from hand, to cone, to head, to "lots of small ears", meaning a row of
microphones on a headband. Then the honest trade-off every directional headphone faces: you
can have small, deep notes and low hiss, and you get to pick two.

**Where it breaks:** a real cone is a horn, not a flat disc in a wall, so the numbers come
from a model. And your head isn't see-through: its shadow and the folds of your ear give
clues a bare pair of microphones doesn't have. That is how people tell front from back.

**For the planner:**
- Concept: "an opening (or array) picks out a direction only once it is wider than the
  wavelength, because from the side its far edges are out of step and cancel; the far-field
  pattern is the Fourier transform of the opening." Surprise: the same cone is a torch at
  high pitch and a plain hole at low pitch; then a differential pair *can* point at bass, at
  a price.
- Look and role: cupped hands and traffic cone as ear trumpets (vehicle); your head as a
  two-element array, its sum and difference beams being the N = 2 DFT (vehicle continued);
  the opening and its pattern as a Fourier pair (new picture).
- Mapping: cone mouth -> circular piston of radius a; pitch -> ka; how much the cone favours
  straight ahead -> directivity factor Q; ears -> two elements 18 cm apart; turning your head
  -> steering; two close mics subtracted -> a cardioid.
- Arc (vehicle arc):
  1. Challenge: hear a whisper across the park. Play-along: cup your hands, hum low then high.
  2. ☺laugh: the cone. A 1 kHz whisper gains about 16 dB (Q 40); a 200 Hz hum gains nearly
     nothing (Q 2.6, where a wall alone gives 2).
  3. Why: the edges cancel from the side; build the piston pattern from two edge points, then
     a whole disc; Q as "how much louder straight ahead than on average".
  4. ★beauty: opening and pattern side by side in the prism polar flower; a pitch knob from
     200 Hz to 10 kHz narrows the beam and grows nulls (first null 37° at 1 kHz, 9° at
     4 kHz, none at 300 Hz); widen the opening and the pattern shrinks, a Fourier pair.
  5. The head: two ears, sum and difference beams; at 953 Hz the ears are half a wave apart
     (the textbook link to why timing cues fade above about 1 kHz is cited, unchecked).
  6. ☺laugh (twist): two mics 1.5 cm apart subtracted beat the cone at 200 Hz (Q 3.0 against
     2.6), and are 19 dB quieter than one mic, so they hiss.
  7. Back in the look: a headband of small ears, and the size, bass and hiss triangle of
     your headphones.
- Truth: checked (`fit_checks.py`, E15, `Q()`): Q = (ka)²/(1 − J1(2ka)/ka), confirmed by
  integrating the pattern directly (cone at 1 kHz: 40.4 both ways). Hand (10 cm): Q 2.0 at
  300 Hz, 9.0 at 3.4 kHz, 82 at 10 kHz. Cone (70 cm): 2.6 / 3.7 / 40 at 200 / 300 /
  1,000 Hz. Earbud (4 cm): 2.0 at 1 kHz. Head: largest timing gap 525 µs. Differential pair
  1.5 cm: Q 3.00 at 200 Hz, −19.2 dB against one mic; Q 2.5 at 4 kHz. Unchecked: a real cone
  against the piston model (within a few dB?); the duplex-theory link.
- Draws with: `ac.Directivity(kind="piston", radius=, frequency=)` (tween `frequency`),
  `ac.Directivity(kind="cardioid")` (the ideal pair), `ac.PhasedArray(count=2)` and
  `ac.Interference` (the two-ear field). Missing: Q (directivity factor) in
  `ac.Directivity`'s semantics and as an on-screen readout; a finite-spacing differential
  pair with its level loss; an opening-and-its-pattern pair object; cone, hands and head as
  scene-local drawings.

### 3. Your hallway light switches can play a perfect game

**What you see:** A simple game: three piles of matches, and on your turn you take as many
as you like from one pile. Whoever takes the last match wins. First comes the brute-force
robot: a wall of 120 matchboxes, one for every position the game can be in, each with the
right move written inside. Then we shrink the machine. Write each pile as a stack of bricks
of sizes 1, 2 and 4, and you're winning exactly when every brick size has a twin. Now a
hallway light with a switch at every door can keep track, and so can sunglasses with
cellophane, a marble toy with three flip-flops, and finally one hand.

**Why it works:** if every brick size has a twin, any move you make breaks a pair. If some
size is unpaired, there's always a move that pairs everything up again. So the game is just
"leave the twins".

**The laugh:** "the house is dark, so I'm winning." And when you count the unpaired bricks on
your fingers, a score of 4 is the middle finger.

**Where it goes:** the whole game drawn as one city, where every possible position is a spot
on the map and the winning positions are the rooftops. From the city comes a surprise: from
any position that isn't already lost, there are always exactly one or three winning moves,
never two. Then bowling pins turn out to be this same game in disguise. And a huge version:
1,000 piles, played by a stadium of people raising their hands.

**Where it breaks:** the machines tell you *whether* you're winning, not *which* move to
make; finding the pile takes one more look (the pile holding the biggest unpaired brick).
Cellophane only works for one colour, so in white light the windows go tinted instead of
dark. And the marble-and-billiard machines are too touchy to last: after about seven bumps
they've lost all accuracy.

**For the planner:**
- Concept: "Nim is won by making the XOR of the piles zero, because from XOR zero every move
  makes it non-zero and from non-zero some move restores zero." Surprise: a whole game tree
  collapses to a parity rule a memoryless machine can follow (the Connect 4 spirit: no
  search).
- Look and role: quest "the smallest machine that never loses"; a matchbox lookup-table bot
  against ever smaller parity machines (stunts); brick towers with twins (vehicle for the
  why); the three-pile game as a plaid skyline with roofs c = a XOR b (new picture).
- Mapping: pile -> tower of binary bricks; XOR 0 -> every brick size paired; one bit column
  -> one lamp (one window, one toggle); a pile with that bit -> a switch on that lamp's
  circuit; positions (a, b, c) -> points above a grid whose roofs are c = a XOR b.
- Arc (quest arc):
  1. The challenge: you against the house at Nim(3, 4, 5); the 120-matchbox bot as the
     baseline. "How small can a machine that never loses get?"
  2. The rule: bricks of 1, 2 and 4 must come in twins. The why, in two lines (every move
     breaks a pair; some move restores them).
  3. ★beauty: the plaid skyline of all three-pile Nim, repeating at every power of two; the
     1-or-3-never-2 surprise read off the rooftops.
  4. The shrinking machines: hallway lamps (4 lamps × 3 switches for piles under 16),
     sunglasses and cellophane, the marble toggle toy, the billiard-ball computer and its
     seven-bump limit.
  5. ☺laugh: "the house is dark, so I'm winning"; then one hand, and nim-sum 4 is the
     middle finger.
  6. Escalate: Kayles (bowling pins) is secretly a Nim tower; carry versus no carry (a toggle
     that kicks the next is a counter; without the kick it is Nim addition); 1,000 piles as a
     stadium raising hands.
  7. The win, honestly: the machine knows *whether*, one more look finds *which*.
- Truth: checked (`fit_checks.py`, E2 Nim): brute force over piles under 8, losing positions
  = XOR 0 (all 512); piles under 32: 23,808 positions with one winning move, 7,936 with
  three, none with two; Nim(3, 4, 5) has 120 positions, 18 losing; Kayles G(0..24) as quoted,
  last exception at n = 70 (checked to 200); cellophane (Jones calculus): 0-4 half-wave
  sheets give dark, light, dark, light, dark between crossed polarisers; two sheets pass
  0.41 / 0 / 0.22 at 450 / 550 / 650 nm (the colour break). Unchecked: the seven-bump figure
  (1e-9 × 20⁷ = 1.3 is arithmetic on a textbook growth factor); a block-game redstone size
  (~1,000 blocks); MENACE and Nimatron history; "20,000 people" and the 10^6000 game tree.
  Stunt sizes: hallway 4 lamps, 8 three-way and 4 four-way switches; sunglasses 3 windows, at
  most 9 sheets for piles under 8; marble toy 3 toggles, at most 9 marbles a turn (5 for
  (3, 4, 5)); matchboxes 120.
- Draws with: `nw.Network` (the Nim(3, 4, 5) game tree from a node-link `.json` with an
  `outcome` attribute; `layout="radial"`, `color_by="outcome"`, `grow`), the `heat_shade`
  kernel with `cells=True` through a scene-local type (the flat XOR table). Missing: a 3D bar
  city (boxes with heights) for the skyline; a lamp-and-switch circuit object; brick towers
  (scene-local from `Line`s is fine).

### 4. The pendulum desk toy plays its show backwards halfway through, and speakers grow ghost beams for the same reason

**What you see:** The desk toy with a row of pendulums of slowly changing lengths. Let go,
and they make snakes, then two rows, then chaos, then patterns again. Ask the viewer to
guess the second half, then show it: it's the first half played backwards. Then put a small
speaker under each pendulum, each beeping in time with its own pendulum's swing, and a beam
of sound sweeps round the room like a lighthouse. Past the halfway point the beam swings
back, and when the speakers sit too far apart there are two beams, a ghost one included.

**Why it works:** each pendulum gets exactly one more swing per show than its neighbour, and
once neighbours are more than half a swing apart your eye (and the room) can't tell
"slightly ahead" from "slightly behind", because a whole extra swing is invisible.

**The laugh:** a jogger hits every green light on a road timed for cars, because they arrive
exactly one light-cycle late at every single one: a ghost beam in running shoes. And a
stadium wave told to go clockwise that everyone sees going anticlockwise.

**Where it goes:** a CD's rainbow is the same ghost, one for each colour. A Mexican wave
can't aim its shout, because to point sound a wave of timing has to run faster than sound
does, and crowds are 29 times too slow. Then the headphones: their microphones must sit
closer than half a wave, or the array hears ghosts.

**Where it breaks:** the toy only shows the recipe; pendulums don't make sound, and their
swings are all at different speeds. Only their timing pattern is borrowed. And the backwards
trick is exact only for small swings.

**For the planner:**
- Concept: "samples spaced too far apart cannot tell a fast wave from a slow one, because a
  whole turn per sample changes nothing; so a steering phase ramp past half a turn per
  element points the other way" (grating lobe = spatial aliasing). Surprise: two unrelated
  things are secretly the same.
- Look and role: the pendulum-wave toy (vehicle with two jobs: samples of a wave whose spatial
  frequency grows steadily, and the phase recipe that steers an array); the lighthouse,
  one speaker per pendulum (stunt); the beam fan, angle against pitch with ghosts entering
  above c/2d (new picture).
- Mapping: pendulum k -> element k; phase step between neighbours (grows one turn per show)
  -> the steering ramp; the "two rows" moment (half a turn) -> endfire and the Nyquist point;
  second half of the show -> the mirrored beam; a CD's rainbow -> the first ghost per colour.
- Arc (vehicle arc):
  1. Cold open: the toy runs; predict the second half. It is a palindrome (play-along: rewatch
     any pendulum-wave video).
  2. Why: one extra swing per show, so the neighbour step grows steadily; past half a turn
     it reads as going backwards.
  3. Stunt: the lighthouse. With 15 speakers at λ/2, a mic at +20° hears the beam once per
     show at about 10-11 s, one at −50° at about 37 s.
  4. ★beauty: the beam fan in prism, every pitch against every angle, ghost copies sliding in
     from the edge as the spacing passes half a wave.
  5. ☺laugh: the jogger (200 m between lights, 60 s cycle, timed for 12.5 m/s: 2.63 m/s is in
     step at all ten lights, 7 m/s is not); the clockwise wave seen anticlockwise (300° per
     seat looks like −60°).
  6. Escalate: a CD at 1.6 µm sends 400 / 550 / 700 nm to 14.5° / 20.1° / 25.9°; the Mexican
     wave is 343 / 12 ≈ 29 times too slow.
  7. Back: the headphone mic spacing rule, the same ghost.
- Truth: checked (`fit_checks.py`, pendulum wave E1 × E5): positions at T − t equal positions
  at t with velocities reversed; lighthouse times; jogger; 300° per seat; CD angles; 29.
  Note (from fit.md): the orderly moments are simple-fraction ramps (1/2, 1/3 turn), of which
  the DFT beams are a subset, not "exactly the DFT beams".
- Draws with: `ac.PhasedArray(steer=, spacing=)`, `ac.Directivity(kind="array", spacing=)`
  (ghost lobes show when spacing passes half a wave), `ac.Interference(phases=)` (the
  lighthouse field), `fourier.Aliasing` (the half-turn fold, `turns_per_sample`). Missing: a
  pendulum row (scene-local, `Line`s and `Dot`s driven by expressions); an angle × frequency
  beam map (a heat map wrapper over the array pattern).

### 5. Silence is a conga line that comes home

**What you see:** Eight cheap speakers in a row on a table, and someone walking slowly
round the room. What they hear is drawn as a conga line of eight dancers, each taking one
step in the direction their speaker "points" from where the listener stands. Straight in
front, everyone steps the same way and the line marches far off: loud. A few steps to the
side, the line curls up into an octagon and everyone ends up back at the bar: silence. Then
a tray of water with eight little dippers in a row and eight corks round the edge: one cork
bobs, seven sit dead still, and flipping one switch moves the bobbing to a different cork.

**Why it works:** each song is set up so that its loudest spot is exactly where every other
song's line closes into a loop, so at that seat the other seven are silent.

**The laugh:** the listener walks a few steps, the line curls round, and the whole conga is
back at the bar. And at the party, the friend who sits between two songs gets a mash-up.

**Where it goes:** eight conga lines at once; in seat 3 only line 3 marches and the other
seven close up. More speakers make narrower beams. A choir of eight phones on a dining
table, and why they all have to play from one sound card.

**Where it breaks:** honestly, at the party. Coloured by which song each spot of floor
hears, only 17 % of the room hears one song clearly louder than the rest, and none of it
hears one song really cleanly. The private songs live on thin spokes. It also works for only
one pitch at a time, so a whole song smears.

**For the planner:**
- Concept: "N speakers can send N private beams, because each beam's loudest direction is
  every other beam's silence (the weights are the rows of the DFT)." Surprise: one table of
  speakers, many private channels.
- Look and role: the conga line, each dancer's step being one element's phasor, so the sum
  is a walk (vehicle and new picture); the ripple tray with corks (stunt; it really happens);
  the party map coloured by the loudest song (new picture and the honest break).
- Mapping: speaker n -> dancer n, step direction n·ψ(θ); what a listener hears -> where the
  line ends; full volume -> a straight march of length N; silence -> a closed star polygon;
  beam k -> an extra turn of 2πk/N per dancer.
- Arc (vehicle arc):
  1. The table, the walker, the question "what do you hear here?"; the conga line appears.
     Play-along: predict where the line ends.
  2. ☺laugh: a few steps sideways, the line becomes an octagon and everyone is back at the
     bar. Silence.
  3. Why: the extra turn per dancer; when the turns add to whole loops, the line closes.
  4. ★beauty: eight conga lines at once in prism; in seat 3 one marches, seven close into
     stars.
  5. Stunt: the ripple tray. Eight dippers 6 mm apart at 20 Hz, corks 20+ cm away; one bobs,
     the switch moves it.
  6. Break: the party map, 17 % at 10 dB, 0 % at 20 dB; one pitch only (true delays fix the
     steering, not the privacy).
  7. Back at the party: the phone choir on a 1.2 m table, one sound card.
- Truth: checked (`fit_checks.py`, E1 DFT beams): 8 × 8 crosstalk is the identity (max
  off-diagonal 7e-16); beam 0 in seat 3 closes to 9e-16; party map with near field, 1 kHz,
  6 × 5.5 m: 17 % / 0 %; tray at 20 Hz: wavelength 11.9 mm, 23.9 cm/s, 8 dippers span 4.2 cm,
  far field from about 19 cm; phones at λ/2 for 1 kHz span 1.20 m. Unchecked: tray wall
  reflections (needs a sloped beach), broadband, the 62.5 µs phone timing tolerance.
  Stunt size: tray, 8 dippers on one bar; phones, 8 on a 1.2 m table.
- Draws with: `ac.PhasedArray`, `ac.Directivity(kind="array")`, `ac.Interference(phases=)`
  (tray ripples, corks as `Dot`s riding the field), `linalg.Arrow` (steps head to tail).
  Missing: a head-to-tail arrow sum driven by angle (the conga walk); a map coloured by which
  of several beams is loudest; several beams each carrying their own signal (also missing
  for the skill's worked card).
- Note: the skill's worked card is the eight-speaker party; this card earns its place
  through the conga picture, the corks and the 17 % map.

### 6. Walk a compass once round a fridge magnet and the needle spins twice

**What you see:** A fridge magnet on a table and a little compass. Walk the compass once round
the magnet and the needle spins round twice. Put down two magnets with their north ends
facing, walk round both, and the needle only spins once, because a quiet spot between them
counts as minus one. Then the same walk in a room where three speakers play one note: carry
a microphone round a loop and the count finds the silent spots inside, which swirl one way or
the other.

**Why it works:** the number of times a direction spins round a loop adds up over everything
inside. Every pole counts +1 (a compass can't tell north from south), and every quiet
crossing point counts −1.

**The laugh:** two spins for one lap. Then the "missing" spin with two norths facing, because
a minus-one sneaked in between them.

**Where it goes:** back to the football pitch, where colour-wheel functions never have
minus-one spots, so the fence counts every player. The silent spots of a speaker pattern
turn out to be these swirls traced through the room (the headphone link). Then laser
speckle, and the points in the North Sea that the tides swirl round.

**Where it breaks:** a magnet's field or a sound field can have both kinds of spot, so the
walk only gives the total, plus spots minus minus spots. And walking a sound loop needs a
timing reference, a cable back to the source.

**For the planner:**
- Concept: "the turns of a direction field round a loop count the singular points inside
  (sources and sinks +1, saddles −1), because the turns add over regions" (index theorem).
  Surprise: the compass is blind to north versus south, and saddles are exactly why analytic
  functions count every zero (they have none).
- Look and role: a compass round magnets on a table (vehicle, play-along tonight); the silent
  spots of a one-tone sound field found by walking a mic (new picture, acoustics); tide
  clocks (cameo, unchecked).
- Mapping: needle direction -> the field's angle; a pole -> index +1; the null between like
  poles -> −1; silent points of a one-tone field -> phase vortices of either sign; the fence
  -> the net count.
- Arc (vehicle arc):
  1. Play-along: compass and fridge magnet; predict the spins. ☺laugh: two.
  2. Why: a bar magnet is two poles, each +1 (2.00 round both, 1.00 round one).
  3. Two norths facing: one spin round both, and −1 round the quiet spot between.
  4. ★beauty: the field coloured by direction; sources, sinks and saddles glow; cut the loop
     and the counts add.
  5. Acoustics: three speakers, one tone; vortices of both signs in the interference
     pattern; the mic's loop counts the net.
  6. Escalate and back: analytic functions have no saddles, so domain colouring counts every
     zero (card 1); beam nulls as vortex lines.
- Truth: checked (`fit_checks.py`, E3 winding, `field()` and `pressure()`): point dipole in
  its plane 2.00 turns; bar magnet as two poles 2.00 / 1.00; two bars, norths 0.8 apart:
  1.00 round both norths, −1.00 round the null; three speakers in a 4 × 4 λ square: one
  vortex +, one −, net 0, fence 0.00. Unchecked: the hunter's own layout claim; tide counts.
- Draws with: `calc.VectorField` (the magnet field as formulas), `geo.FlowLines`,
  `dyn.FixedPoints` (labels the saddle), `ac.Interference` (dark cancelling lines).
  Missing: the turn counter from card 1, carried by a compass needle on a path; a
  phase-coloured complex sound field (perhaps `cx.DomainColoring` with a formula, unchecked
  that the grammar allows it).

### 7. Photograph a clock every 59 minutes and the minute hand runs backwards

**What you see:** A time-lapse of a wall clock, one photo every 59 minutes. The minute hand
creeps *backwards* while the hour hand races forwards, overtaking it the wrong way round.
Then a row of desk fans, each a little faster than the last, filmed on an ordinary camera:
some seem to spin forwards, some stand still, some go backwards, in a neat zigzag along the
row. A piano plays a rising run into a cheap recorder and the top notes come back *falling*,
and out of tune.

**Why it works:** a camera only sees where the hand is at each photo, so any whole turns in
between are invisible and only the leftover shows; if the leftover is a little short of a
turn, it looks like a small step backwards.

**The laugh:** the "slow" hand overtaking the "fast" one going the wrong way. Your birthday
creeps forward one weekday a year because a year is 52 weeks and one day, and on a 364-day
calendar it would be frozen forever.

**Where it goes:** 61 minutes (both forwards), 55 minutes (the minute hand jumps back 30° a
frame). Record turntables have printed dots made to use this lie to check their speed. The
cheap recorder, and the filter that stops it. And a phone filming a guitar from inside,
where the picture is taken row by row and the strings turn into snakes.

**Where it breaks:** real piano notes have overtones that fold too, so start with pure
tones. LED lamps may not flicker, so the turntable dots stop working. Phones don't publish
how fast they read rows, so the guitar snakes are only roughly right.

**For the planner:**
- Concept: "a sampled rotation of f is indistinguishable from f − k·f_s, because a whole turn
  between frames is invisible" (aliasing). Surprise: the eye and every recording can be lied
  to exactly, and the lie is predictable.
- Look and role: the clock time-lapse (stunt and vehicle); the row of fans whose apparent
  speeds trace the folding sawtooth (new picture); rolling-shutter guitar, time laid out as
  space (new picture, play-along); the piano into a cheap sampler (stunt in sound).
- Mapping: hand speed -> frequency; photo interval -> sampling rate; apparent motion -> the
  folded frequency; fan n -> a point on the frequency axis; sensor rows -> instants.
- Arc (stunt arc, the clock as the hook):
  1. Cold open: the 59-minute time-lapse. ☺laugh: the hands overtaking the wrong way. Predict
     61 and 55 minutes.
  2. Why: whole turns vanish; −6° a frame for the minute hand, +29.5° for the hour hand.
  3. ★beauty: the fan row as the sawtooth, the whole fold in one picture (5 blades at 24 fps:
     4.6 / 4.8 / 5.0 turns a second look −1 / 0 / +1 blade-steps a second).
  4. Everyday lies: the birthday weekday (365 mod 7 = 1, 364 mod 7 = 0); turntable dots
     (180 dots at 33⅓ rpm = 100 a second; 45 rpm would need 133.33, so its row never stands
     still).
  5. Sound: the sampler at 6 kHz. F♯7 is heard right, G♯7 comes back as E7 (+26 ¢), A♯7 as
     C♯7 (+41 ¢), C8 as A♯6 (−48 ¢). Then the filter that prevents it.
  6. Last picture: the guitar filmed from inside, strings as snakes.
- Truth: checked (`fit_checks.py`, E5 sampling): clock angles for 59 / 61 / 55 min; sampler
  notes and cents; fans; turntable; weekdays. Guitar, assuming 1/30 s readout: 2.75 / 3.67 /
  11 waves down the frame for low E / A / high E (the readout is unchecked). Unchecked: real
  phone readout; the time-fountain build (a well-known home build, folded in as a cameo).
- Draws with: `fourier.Aliasing` (wheel, spectrum, fold arcs, `reversed`), `fourier.Spectrogram`,
  `s.cue(..., "tone")` for the notes. Missing: clock face and fan row (scene-local); a
  rolling-shutter picture (rows of an image taken at successive instants).

### 8. Drop a Slinky and its bottom hangs in mid-air until the news arrives

**What you see:** A Slinky hanging from a hand, then let go, in slow motion. The top falls,
the coils pile up, and the bottom just hangs there in mid-air, not moving at all, until the
falling pile reaches it. Then a picture where each coil's height is drawn against time: the
pile-up is a straight line sweeping down, and the bottom's line stays flat until that line
hits it.

**Why it works:** the bottom coil is held up by the coil just above it, and that coil hasn't
changed yet. Nothing down there "knows" the hand has let go until a wave carries the news
down the spring.

**The laugh:** on the Moon an ideal Slinky hangs in mid-air for exactly as long, because the
wait doesn't depend on gravity at all.

**Where it goes:** the speed of that news is the Slinky's own speed of sound. A 100-metre
Slinky would be the slowest acoustics lab ever, and a tug at the top would arrive seconds
later at the bottom.

**Where it breaks:** in a real Slinky the top coils already touch each other, so the falling
front is more of a pile-up than a smooth wave. The real hang time (about 0.3 s, from
slow-motion films) is taken from others, not checked here.

**For the planner:**
- Concept: "the bottom of a dropped Slinky stays put until the collapse front reaches it,
  because nothing there has changed until a wave carries the change down." Surprise:
  impossible-looking, while the centre of mass falls exactly as it should.
- Look and role: the Slinky in slow motion (vehicle; the viewer's ODEs, a chain of masses and
  springs); a space-time diagram of every coil, the front a straight line (new picture).
- Mapping: coils -> masses; springs between them -> Hooke's law; the collapse front -> a wave
  in mass coordinate; hover time -> √(M/K).
- Arc (vehicle arc):
  1. Suspense: let go; predict what the bottom does. It hangs.
  2. Model: a chain of masses and springs; the centre of mass still falls g t²/2 (0.0491 m in
     0.1 s), so who is falling? Only the top.
  3. Why: the news has to travel down.
  4. ★beauty: the space-time diagram, every coil a line; the front straight; the hover time
     √(M/K).
  5. ☺laugh: the Moon, the same hang time.
  6. Escalate: the front's speed is the speed of sound in the spring; the 100 m Slinky; a tug
     arriving late (ties to acoustics).
- Truth: checked (`fit_checks.py`, E7 Slinky), ideal zero-rest-length chain, M = 1 kg,
  K = 30 N/m: the bottom first moves at 0.169 s (60 masses) and 0.178 s (200 masses),
  converging on √(M/K) = 0.183 s; the same 0.178 s at g = 1.62 (the Moon); centre of mass
  0.0491 m in 0.1 s. Unchecked: the real 0.3 s hover.
- Draws with: `Line` and `Dot` for coils and the space-time diagram. Missing: a mass-spring
  chain `Simulation` with gravity (the nearest, `pde.Profile(kind="wave")`, has no gravity
  and no free end).

### 9. Newton's cradle doesn't do what the textbook says

**What you see:** The office toy: lift one ball, let it go, and one ball flies out the other
end. The textbook says "that's because momentum and energy are conserved". Then we count:
two rules and five balls' worth of unknown speeds, so the rules alone don't force it. Place a
bet on soft rubber balls, and they make a cradle that fails: the last ball leaves, the one
next to it follows slowly, and the first three roll back.

**Why it works:** what actually decides it is how the balls press on each other. If each hit
happens on its own, one pair at a time, you get one-in-one-out exactly; if they all squash
together at once, the motion smears across the row.

**The laugh:** the soft cradle: last ball at 0.94, the fourth tagging along at 0.30, and the
first three drifting backwards like they've changed their minds.

**Where it goes:** steel balls (which stiffen as they squash) are nearly clean but not quite.
Watch long enough and the middle balls wobble. Tiny gaps between the balls make it perfect.
A long chain carries a single travelling bump (taken from others, unchecked).

**Where it breaks:** friction and air (small). And "gaps" have to be bigger than how far a
ball squashes during one hit, not just bigger than zero.

**For the planner:**
- Concept: "one in, one out is not forced by momentum and energy (two equations, five
  unknowns); it comes from the contact law, and is exact only when collisions are separate."
  Surprise: the standard explanation is incomplete.
- Look and role: the desk toy (vehicle); the soft-ball bet (stunt); the ODE simulation with
  one-sided springs and the two-ball phase portrait (new picture).
- Mapping: balls -> masses; contacts -> springs that only push, force ∝ squeeze^p (p = 1
  linear, 3/2 Hertz for steel); gaps -> a chain of separate two-ball collisions.
- Arc (vehicle arc with a bet):
  1. The toy and the textbook line; count equations and unknowns: not enough.
  2. The bet: what do soft balls do?
  3. ☺laugh: the soft cradle, [−0.13, −0.08, −0.03, 0.30, 0.94].
  4. Model: one-sided springs, linear against Hertz ([−0.07, −0.03, −0.01, 0.13, 0.99]);
     both conserve momentum and energy, so the textbook rules can't tell them apart.
  5. ★beauty: the simulation side by side; gaps of 0.1 diameters give [0, 0, 0, 0, 1.00]
     while gaps of 0.002 still smear; the two-ball phase portrait.
  6. Escalate: the long chain's solitary wave (cited).
- Truth: checked (`fit_checks.py`, E13, `cradle()`): the three velocity lists above, momentum
  and energy conserved; gaps 0.002 still smeared. Unchecked: the solitary wave.
- Draws with: `dyn.PhasePortrait` for the two-ball contact system (unchecked that its formula
  grammar has `max(0, ·)`), `Dot`s for balls. Missing: a ball chain with one-sided contact
  springs as a `Simulation`.

### 10. A person flipping floor tiles by two rules wanders for five and a half hours, then marches off in a straight line

**What you see:** One person on a car-park floor of 2,500 tiles, white on one side and black
on the other. The rules: on white, turn right; on black, turn left; flip the tile, step
forward. For hours (sped up) they make a growing mess. Then, after about 10,000 steps, they
catch themselves doing the same little dance over and over, drifting in a straight line
toward the exit. Then a wall of thousands of tiny floors, each starting from its own random
pattern, each lighting up when its walker finds the road, and you can bet on one.

**Why it works:** nobody knows. Every start anyone has tried ends in the same road, but no
one has proved that it always will. That is the hook.

**The laugh:** after five and a half hours of chaos the person realises they're on autopilot
heading for the car-park exit. And on the wall, the empty floor turns out to be slower than
most messy starts.

**Where it goes:** the walker's turns played as notes, noise that suddenly locks into a
104-note groove. More tile colours, two walkers. And why turnstile-style rules make chaos
from nothing while simpler mirror rules don't.

**Where it breaks:** a real floor ends, and the road goes on forever. A start that hasn't
found its road by the time you stop looks like a counterexample but isn't one. And one wrong
flip changes everything after it.

**For the planner:**
- Concept: "Langton's ant makes about 10,000 steps of chaos and then a period-104 highway from
  an empty grid (observed, not proved)." Surprise: order from nowhere, and an open problem a
  child can run.
- Look and role: one person on a 50 × 50 tile floor (stunt, real patience); a wall of ants
  coloured by when their highway comes (new picture, a race to bet on); turns as notes (new
  picture in sound).
- Mapping: tile -> cell; the two rules -> the ant; the path with time as height -> a tangled
  ball then a straight ramp; the groove -> the period.
- Arc (quest arc: will they ever get out?):
  1. The challenge and the bet: two rules, one floor.
  2. The mess, sped up (5.5 h at 2 s a step); the path with time as height, a tangle.
  3. ☺laugh: step 9,977, the same dance on repeat, drifting toward the exit (2 tiles over and
     2 up every 104 steps).
  4. Sound: turns as notes, noise locking into the 104-note groove.
  5. ★beauty: the wall of ants coloured by onset; the empty floor slower than most.
  6. The open problem, and the escalations (turmites, two ants).
- Truth: checked (`fit_checks.py`, E4 Langton, `ant()`): periodic from step 9,977, footprint
  49 × 45, 1,376 cells visited, then (−2, +2) per 104 steps; 5.5 h at 2 s a step. 60 random
  4 × 4 starts (40k cap): all found a highway, onset 198 to 18,546, median 2,074, only 5
  slower than the empty grid. Unchecked: how much one wrong flip changes; the turnstile
  claim (partly checked by its hunter). Stunt size: 2,500 tiles, about 10,000 steps, then
  about 43 min to walk off the floor.
- Why tenth: it is great fun and you can bet on it, but the reason can't be explained (it is
  unproved), so the beautiful breakdown has less maths to carry than the cards above, and
  the ant is well known.
- Draws with: `Line` (the path, time as height, with an orbit camera), `s.cue(..., "tone")`
  (the groove), the `heat_shade` kernel with `cells=True` through a scene-local type (the
  wall). Missing: a grid cellular-automaton object (cells, a rule, a walker) as a
  `Simulation`.

### 11. Eight perfect shuffles put a deck back in order, and a magician spells a card's new place in binary

**What you see:** A magician splits a deck exactly in half and interleaves it perfectly,
again and again. It looks more and more scrambled, and after the eighth shuffle the deck is
back in its original order. Then the trick: to send the top card to any position you like,
write the position in binary and read it as "in" or "out" shuffles. Then a twisty cube, where
the same two turns repeated over and over bring it back to solved after exactly 105 goes.

**Why it works:** a perfect shuffle just doubles each card's position (counting round 51),
and doubling eight times gets you back where you started.

**The laugh:** the cube: 105 boring identical moves and it's solved, because its stickers go
round in separate loops of 3, 7, 7 and 15. Separate clocks, one alarm.

**Where it goes:** shuffling the other way (keeping the top card inside) takes 52. A
warehouse deck of a million cards. And the perfect shuffle is the wiring inside the fast
method for splitting sounds into notes (cited), so the speaker beams of card 5 are shuffled
cards.

**Where it breaks:** nobody shuffles perfectly; real shuffles are random, which is a
different video (seven of those mix a deck). The loops explain why moves come home, not how
to solve a cube fastest.

**For the planner:**
- Concept: "an out-shuffle doubles every position mod 51 and 2⁸ ≡ 1 (mod 51)." Surprise: the
  most randomising-looking act is periodic; binary is a card trick.
- Look and role: deck and magician (vehicle, trick for play-along); shuffle as FFT wiring
  (new picture, cited); the cube as a second machine (order = lcm of cycle lengths).
- Mapping: position -> a number mod 51; out-shuffle -> ×2; in-shuffle -> ×2 + 1; a card's
  journey -> a binary number written digit by digit; a cube move -> a permutation; its order
  -> lcm of its cycles.
- Arc (vehicle arc):
  1. Eight shuffles, the deck returns; predict the count first.
  2. Why: doubling mod 51; 2⁸ = 256 = 5 × 51 + 1.
  3. The trick: ace to position 37 = 100101 = in, out, out, in, out, in. Play-along.
  4. ★beauty: every card's path drawn as loops round a circle of 51 (and the FFT wiring as
     a cameo, cited).
  5. ☺laugh: R U × 105 solves the cube (loops 3, 7, 7, 15; R U' 63; R U R' U' 6).
  6. Break: real riffles are random.
- Truth: checked (`fit_checks.py`, E8 shuffles, `order()`, `cycles()`): out-shuffle order 8,
  in-shuffle 52; the binary trick reaches every depth 0-51; a 54-sticker cube model gives
  R U order 105 with cycles 3, 7, 7, 15; R U' 63; R U R' U' 6. Unchecked: the FFT-wiring
  citation, God's number, "seven riffles".
- Draws with: `algebra.Permutation(perm=, progress=)` (tokens travel; semantics give cycles
  and order), `nw.Network(edges=, layout="circle")` (the ×2 loops), `Dot`s for cards.
  Missing: a cube with stickers (3D, scene-local).

### 12. Soap finds the shortest road network in a second, and is sometimes proudly wrong

**What you see:** Four pegs between two clear plates, like four towns. Which roads join
them all with the least tarmac? Dip the plates in bubble mix and pull them out: the soap
film draws a road network in a second, with every junction meeting at three equal angles.
Then a slightly longer rectangle, dipped twice: once soap finds the best answer, once it
holds a different one that's 11 % longer and refuses to budge.

**Why it works:** the film pulls itself as short as it can, but only by small adjustments,
so it settles in the nearest good-enough shape and can't jump to a better one.

**The laugh:** soap proudly holding the wrong answer, 3.598 instead of 3.232.

**Where it goes:** the square (three sides: 3; the X: 2.828; soap: 2.732), then 30 pegs and
a pile of soap's different answers (unchecked), then films in 3D wire frames.

**Where it breaks:** that *is* the break: soap is lazy, not clever. And for rectangles
longer than about 1.73 to 1, the second shape doesn't exist at all.

**For the planner:**
- Concept: "a soap film between pegs finds a network with 120° junctions, because surface
  tension shortens it, and stops at a local minimum, because it cannot jump between shapes"
  (Steiner trees). Surprise: a hard problem "solved" instantly, then the catch.
- Look and role: plates, pegs and bubble mix (stunt: soap against a computer); the film
  relaxing (new picture).
- Mapping: pegs -> cities; film -> roads; 120° -> the Steiner condition; where it settles ->
  a local minimum.
- Arc (stunt arc):
  1. The problem, and the computer's answer for the square: 3, 2.828, 2.732.
  2. Why 120°: three pulls balancing.
  3. Stunt: soap does it in a second.
  4. ★beauty: the film relaxing from a messy start into the network.
  5. ☺laugh: the 1.5 × 1 rectangle dipped twice, 3.232 and 3.598.
  6. Break and escalate: local minima; no second shape past √3; 30 pegs (unchecked).
- Truth: checked (`fit_checks.py`, E11 soap): 1 + √3 = 2.732, 2√2 = 2.828, 3; 1.5 × 1:
  3.232 and 3.598; 1.2 × 1: 2.932 and 3.078; 2 × 1 has one shape only (the hunt's 2 × 1
  claim was wrong, see fit.md). Stunt size: two acrylic plates, four pegs, about a litre of
  bubble mix.
- Why twelfth: soap Steiner trees are a well-worn demo; the "proudly wrong" twist is what
  keeps it.
- Draws with: `Line`, `Dot`. Missing: a soap-film (Steiner) relaxation `Simulation`.

### 13. Salt on a humming baking tray draws the shapes the tray likes to wobble in

**What you see:** A baking tray on top of a speaker, sprinkled with salt. Sweep the tone up
slowly: most of the time the salt just buzzes, but at certain pitches it suddenly runs into
crisp lines and patterns. Two different striped patterns that happen to share a pitch get
mixed, and the salt draws a diagonal line that neither of them had. A knob turns the mix and
the pattern rotates through shapes in between.

**Why it works:** at each special pitch the tray wobbles in one fixed shape, and salt is
thrown off wherever the tray moves and gathers on the lines that stay still. If two shapes
share a pitch, any blend of them is also a shape the tray can wobble in.

**The laugh:** "stripes plus stripes equals a diagonal."

**Where it goes:** for a viewer who knows linear algebra, these shapes are the special
vectors of the tray's stiffness, made visible in salt. Then two drums that sound exactly the
same but look different (cited), and a room seen as a matrix (your own video), in salt.

**Where it breaks:** a real metal plate bends by a stiffer rule than a drum skin, so the
real shapes differ in detail; the blending idea is the same.

**For the planner:**
- Concept: "salt on a plate driven at a resonance gathers on nodal lines, because each
  resonance is an eigenvector and salt leaves wherever it is non-zero; equal eigenvalues mix."
  Surprise: an eigenvector you can see, and degenerate ones that look like neither parent.
- Look and role: tray, speaker, salt (vehicle, play-along); the mix knob (new picture).
- Mapping: plate -> a stiffness matrix; resonance -> eigenvalue; salt lines -> the zero set of
  the eigenvector; two modes at one frequency -> any combination is a mode.
- Arc (vehicle arc):
  1. Play-along: tray, speaker, salt; sweep the tone.
  2. Why salt gathers where the tray is still; the word eigenvector arrives after the thing.
  3. ☺laugh: mix two stripes, get a diagonal.
  4. ★beauty: the mix knob turning, the salt lines rotating through every blend.
  5. Escalate: drums that sound the same (cited); the room as a matrix.
- Truth: checked for the membrane (`fit_checks.py`, E16 Chladni): sin πx sin 2πy − sin 2πx sin πy
  is exactly zero on x = y (max off it 1.54), both modes at √5. Unchecked: real plate shapes.
- Why thirteenth: Chladni plates are very familiar, and the plate maths is unchecked; the
  degenerate-mix knob is the one fresh thing.
- Draws with: `pde.Field(kind="wave", mode=(m, n))` and `pde.Surface` (as
  `examples/prism_drum_3d.py`), `cloud.PointCloud(source="points")` for salt grains. Missing:
  a sum of two modes with a mix knob (both objects take one `mode`); plate (fourth-order)
  modes.

### 14. Fold a receipt in half ten times, open every crease to a right angle, and it never crosses itself

**What you see:** A strip of receipt paper folded in half, then in half again, over and
over. Open it up so every crease makes a right angle, and the strip forms a twisting,
dragon-shaped curve that never once runs over itself. Each extra fold adds a copy of the
whole thing turned a quarter turn and stuck on the end. With the colours of the spectrum
running along it, the curve grows into a glowing dragon.

**Why it works:** every fold doubles the strip by gluing on a copy of itself turned 90°,
so the pattern of left and right turns nests copies inside copies, and they fit together
without overlapping.

**The laugh:** 42 folds of receipt paper would stack past the Moon, and nobody gets past
about a dozen (cited).

**Where it goes:** four dragons fit together to tile the floor (unchecked), and dragons
folded at other angles.

**Where it breaks:** the Moon: you can't fold that many times, so the stunt is a promise
the picture keeps.

**For the planner:**
- Concept: "the crease pattern of a strip folded n times is the paperfolding sequence, which
  nests rotated copies of itself, so the opened strip never crosses itself." Surprise: a
  tiny rule makes something huge.
- Look and role: a receipt folded at the table (vehicle; it really is the curve); the dragon
  with the spectrum along it (new picture, the prism look exactly).
- Mapping: crease -> left or right turn; fold n -> a copy turned 90° and glued on; 2^n pieces
  -> 2^n segments.
- Arc (quest arc: how far can the folds go?):
  1. Fold a receipt; predict whether the opened strip crosses itself.
  2. Fold by fold, each a quarter-turn copy hinged on.
  3. ★beauty: 14 folds, 16,384 segments, the dragon in prism.
  4. ☺laugh: 42 folds reach 439,805 km, past the Moon (about 384,400 km).
  5. Escalate: tiling and other angles (unchecked).
- Truth: checked (`fit_checks.py`, E12 paper dragon): 14 folds give 16,384 segments, all
  distinct edges; 2⁴² × 0.1 mm = 439,805 km. Unchecked: tiling, the "about 12 folds" record.
- Why last: the dragon curve is familiar and its escalations are unchecked; it is a lovely
  short prism piece more than a whole video.
- Draws with: `Line` with `hue_along` (the prism spectrum along the curve), `HingedCopy`
  (each fold as a 90° hinge turn, `turn` animated). Nothing essential missing.

---

## Missing from phasor

Objects and features the cards need that phasor does not have (for the main session to put in
`kit/WISHLIST.md`):

- **Movable zeros and poles for `cx.DomainColoring`**: a list of zero and pole positions as
  parameters, each animatable (card 1's players, the red card; now only the one constant `a`).
- **Turn counter on a loop**: a walker on a closed path that shows the running turns of
  arg f (or of a vector field's direction), with an optional needle or arms (cards 1, 6).
- **Directivity factor in `ac.Directivity`**: Q (and the directivity index in dB) in the
  semantics and as a readout, plus a pitch/ka sweep (card 2).
- **Finite-spacing differential pair**: an `ac.Directivity` kind with spacing, showing the
  pattern and its level loss against one mic (card 2; `cardioid` is only the ideal).
- **Opening ↔ pattern pair**: an aperture drawn beside its far-field pattern, linked, so
  widening one narrows the other (card 2).
- **Head-to-tail arrow sum**: N arrows added tip to tail, their directions driven by an angle
  or a parameter, closing into a star polygon at a null (card 5's conga line).
- **Beam-winner map**: a heat map coloured by which of several beams is loudest, brightness by
  how much louder (card 5's party map); and **several beams each carrying their own signal**
  (also missing for the skill's worked card).
- **Angle × frequency beam map**: an array pattern swept over pitch as a heat map, ghost
  lobes entering (card 4).
- **Pendulum row**: pendulums of graded length swinging, with the phase pattern exposed
  (card 4; scene-local is possible).
- **3D bar city**: boxes on a grid with heights from a table (card 3's Nim skyline).
- **Switch-and-lamp circuit**: lamps toggled by switches on shared circuits (card 3).
- **Cellular automaton grid**: cells with a rule and a walker as a `Simulation`, plus a wall
  of many small runs coloured by an outcome (card 10).
- **Mass-spring chain with gravity**: a 1D chain of masses and springs with a free end, as a
  `Simulation` (card 8).
- **One-sided contact chain**: balls with push-only springs (force ∝ squeeze^p) as a
  `Simulation` (card 9).
- **Soap-film (Steiner) relaxation**: a network shortening itself to 120° junctions from a
  start (card 12).
- **Mode mix**: `pde.Field`/`pde.Surface` taking a sum of two (or more) modes with a mix
  knob; and plate (fourth-order) modes (card 13).
- **Rolling-shutter picture**: an image built row by row from successive instants (card 7).
- **Clock face, fan row, twisty cube**: small scene-local drawings (cards 7, 11); low priority.
