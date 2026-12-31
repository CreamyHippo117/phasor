# Weaves: across scales or states (directivity)

Pairing: the small with the whole (a pair and the array it grows into; one array and the same
array shrunk; two ears and the ring round the same head; a room-sized pair and an ear-sized
one), and a still shape with a process (the noise ellipse and the learner rolling in it; the
heart and the click that draws it; the cone of confusion and the head turning).

Read: `brief.md`, `kit/TASTE.md`, the House rules and Weave paragraphs of the scene-plan skill,
`map.md` counts and sections 11–14, every ★ item in place, and the destinations, central
pictures and crossings of all six round-two lenses (EG, HD, SG, TW, TP, CS).

Every number below is from `map.md` (its "checked" values) or was recomputed for this file
with NumPy (c = 343 m/s, a = 8.75 cm); recomputed ones say so.

## Spine sentences these weaves can serve (proposed wording; the paths choose their own)

- **S1** A direction's loudness is a sum of arrows, one per piece of the source; a beam is
  where they line up, and size in wavelengths decides how few directions that is.
- **S2** A beam redistributes a fixed budget (D = peak over average), and an aperture has
  about 2L/λ cheap directions to spend it on.
- **S3** Past those, directivity is bought with noise (superdirectivity), and each eigenvalue
  sets the bill.
- **S4** Listening is the same sum run backwards, so a headphone that hears one direction is
  an array, and the head is part of it.

## Ranking

| # | Weave | One object | Ideas | Spine | Kind |
| --- | --- | --- | --- | --- | --- |
| 1 | The pair already decides where the crowd can beam | the chain of arrows for one direction | P2/Q24 → P15 + P17 (+ P37) | S1 | small → whole |
| 2 | The bowl that learns: the costly directions are the slow ones | the output-power bowl over weight space | P100/P102/P103 → EG-P8/CS-P4 (+ EG-P7) | S3 | still shape → process |
| 3 | Shrink the demo array eight times: it is the headband, three octaves down | the 8-bead row and its polar plot | P40/P43 → P52/R6/EG-Q1 | S2, S3 | whole → small |
| 4 | One headband, every microphone | the headband's eight eigen-beams and their budget | P103 → P69/D17 (via EG-P3, EG-P5, K6) | S2, S3 | small → whole, in wavelengths |
| 5 | The heart's box at every size | two sources/mics with a delay and a subtraction | P9 + P90 → TW-P6 + P97 (+ TW-K3) | S3, S4 | whole → small; still shape → process |
| 6 | The shadow and the channels are one scattering | a rigid head in a plane wave, with beads on it | P110/D31 → HD-P3/SG-P8/SG-D6 (+ SG-D7) | S4 | two ears → ring |
| 7 | The turning head un-glues front from back | the head, two ears and their cone of confusion | P112/HD-P10 → CS-P10 turn/TP-K6 | S4 | still shape → process |
| 8 | The opening, heard again inside the ear | two copies of one sound, one delayed | Q24/P2/P10 → CS-P12/CS-K4 | S1, S4 | room-sized pair → ear-sized pair |

Weaves 3 and 4 share the headband; 3 is the doorway (no eigenvectors needed) and 4 is the
deeper return. A path that uses both must give 4 its own new question (see its returns).

---

## 1. The pair already decides where the crowd can beam

**One object.** The chain of arrows for one listening direction, tip to tail, hue by element
(P14), with the faint circle through its joints (P15).

**Idea 1 (P2, Q24, small).** Two speakers 1 m apart at 1 kHz: a listener's loudness is the
length of two arrows added; dark rivers where they point opposite (9.9°, 31.0°, 59.0°),
bright fringes where they agree.

**Idea 2 (P15 + P17, whole).** Add arrows at the same spacing: on the beam the chain is
straight and grows as N; off it the chain is trapped on a circle of radius 1/(2 sin ψ/2) and
can never be longer than that circle's diameter. Why big sources beam.

**Why the second is a consequence of the first.** Two arrows with relative turn ψ are three
consecutive corners of a regular polygon, so they already fix the circle: radius
1/(2 sin ψ/2), set by ψ alone. Every arrow added with the same turn walks round that same
circle. So the pair's picture decides, direction by direction, which way the crowd can grow:
only where the pair's two arrows agree (ψ = 2πm, the circle's radius is infinite) can the
chain escape. With the opening's 1 m spacing at 1 kHz those are the pair's bright fringes at
0°, ±20.1° and ±43.3° (recomputed: sin θ = m·0.343): eight speakers at 1 m spacing make five
beams, exactly on the pair's fringes, and everything between is trapped. Close the spacing
to λ/2 and only one fringe (broadside) is left in real directions: one beam. Grating lobes
(P37) need no new idea; they are the pair's other bright fringes.

**What the viewer sees and hears.** The opening ripple tank of two beads, a listener dot on
a fringe and one on a river, each with its two-arrow chain. A third bead appears, then a
fourth, up to eight; each listener's chain gets a new arrow. The river listener's chain
curls round its small fixed circle (the circle drawn faint, unmoving); the fringe listener's
chain shoots straight out of frame. Heard: a tone at each listener, the fringe one swelling
by about 6 dB per doubling of N (pressure ∝ N), the trapped one wobbling within a fixed band.
Then the spacing closes to λ/2 and four of the five escaping fringes leave the window.

**Spine.** S1 (and the doorway to P37's grating lobes as aliasing).

**Returns.**
- The opening pair returns as the first two arrows of the chain. *Gain:* the viewer learns
  that the pair's own picture already contains the whole array's verdict for every
  direction, so "why big sources beam" is answered from a picture they predicted at the
  start, not from a new formula.
- The circle returns at the λ/2 spacing. *Gain:* the extra beams of a wide array are seen to
  be the pair's own fringes, so the viewer can predict how many beams any spacing gives
  (fringes inside the window) before the array is drawn.

---

## 2. The bowl that learns: the costly directions are the slow ones

**One object.** The output-power surface over weight space: P100's (w₁, w₂) noise ellipse
tilted back into a glowing bowl (EG-P8, CS-P4), with the constraint line wᴴa = 1 across it, a
bead for the weights, and the polar pattern that the bead's position makes, small beside it.

**Idea 1 (P100, P102, P103, still shape).** The bowl's curvatures are the noise matrix's
eigenvalues; its thin axes are the multipoles (differential mics) that buy directivity and
cost hiss as 1/eigenvalue; superdirectivity is leaning on them.

**Idea 2 (EG-P8, CS-P4, CS-D3, EG-D5, process).** An adaptive beamformer is gradient flow on
the bowl, dw/dt = −μRw (on the constraint): the viewer's x′ = Ax, solved by eigenvectors,
each mode settling as e^{−μλᵢt}.

**Why the second is a consequence of the first.** The same eigenvalue is both a curvature and
a rate: a steep wall is where the bead falls fast, a flat valley is where it crawls. So the
directions that cost the most hiss (small λᵢ) are, by the same number, the ones a learner
takes longest to find. And the learner's state at time t is the beam with the cheap
eigen-beams switched on and the costly ones not yet: watching it learn is watching EG-P7's
bars stack mode by mode. Mic hiss adds μ to every eigenvalue, which lifts the flat floor and
stops the bead short: diagonal loading is what the learner finds by itself (CS-P4).

**What the viewer sees and hears.** Four close mics at endfire (kd = 0.3). The bead drops
down the steep wall at once and the pattern becomes a broad front-facing blob; then it
crawls. A log clock races beside it. Eigenvalues recomputed for this case: 3.85, 0.145,
7.2 × 10⁻⁴, 8.4 × 10⁻⁷ (ratios 1 : 27 : 5 300 : 4.6 × 10⁶). If the first mode settles in
1 ms, the second needs about 27 ms, the third about 5 s, the fourth about 76 minutes. In step
with the clock, EG-P7's numbers: D 0.93 → 3.85 → 8.86 → 15.9 while WNG falls +5.5 → −1.4 →
−19.5 → −45.2 dB. Heard: a talker and a babble; the babble drops in the first tens of
milliseconds, and after that each further gain in D is bought with rising hiss. Then a
"hiss" dial: the floor tilts up and the bead stops at the loaded answer.

**Spine.** S3 (superdirectivity's price, now also as time).

**Returns.**
- P100's noise ellipse returns as a bowl with a bead in it. *Gain:* the viewer can now
  predict how long each piece of a superdirective beam takes to learn, a cost of time that
  the still ellipse could not show.
- P103's eigen-pattern gallery returns as a sequence in time. *Gain:* the order in which a
  learning array acquires its patterns is the gallery's order, so the viewer learns why a
  real adaptive headphone never reaches the textbook superdirective beam.
- The hiss (P97) returns as a tilt of the floor. *Gain:* the noise the viewer feared turns
  out to be what keeps the learner stable, and it is the same knob (μ) as loading.

---

## 3. Shrink the demo array eight times: it is the headband, three octaves down

**One object.** The 1 kHz demo array (8 beads, 17.15 cm apart, L = 1.37 m) and its polar
plot, with a size dial.

**Idea 1 (P40, P43, P51, small and whole share one rule).** The pattern depends only on size
in wavelengths: shrinking the array and lowering the pitch are the same move.

**Idea 2 (P52, R6, EG-Q1, TW-P7).** The headband (8 mics, 2.14 cm) sits bottom-left on the
directivity ladder: at speech frequencies it can make about one cheap beam, and a 30° beam
would need 58 cm at 1 kHz.

**Why the second is a consequence of the first.** The headband is the demo array scaled by
1/8.01 (recomputed: 17.15/2.14). Since only L/λ matters, the headband at 8 kHz is the demo
array at 1 kHz exactly, and the headband at 1 kHz is the demo array at 125 Hz. The viewer has
already watched the demo array's pitch sweep (P40), so they know what it does three octaves
down: it blooms into a near-circle. Recomputed delay-and-sum broadside D: headband 1.29 /
2.20 / 4.16 / 7.99 at 1 / 2 / 4 / 8 kHz, which are the demo array's values at 125 / 250 / 500
/ 1000 Hz. The headphone's whole problem follows from the rule without new math.

**What the viewer sees and hears.** The demo array's familiar beam at 1 kHz, full frame. The
size dial turns: the row shrinks eight times toward a head drawn at true scale; at 1 kHz the
beam blooms into a soft blob (D 8 → 1.29). A pitch dial then climbs three octaves and the
same slim beam comes back, now at 8 kHz on a 17 cm row. Heard: the voice in the demo beam,
then through the shrunk row (the side talkers come back), then a high whistle that the
little row beams as sharply as the big one beamed 1 kHz.

**Spine.** S2 (size in wavelengths counts the cheap directions), and it poses S3's question.

**Returns.**
- The demo array returns at headband size. *Gain:* the viewer can predict the headband's
  pattern at any pitch from pictures they already saw, and sees why the device needs
  something other than delay-and-sum below a few kHz.
- P40's pitch sweep returns as the cure in reverse. *Gain:* the viewer learns that for the
  headband, only high pitch restores the beam, which is why speech (most energy below 2 kHz)
  is the hard case.

---

## 4. One headband, every microphone

**One object.** The headband's eight mics (2.14 cm apart) with their eight eigen-beams drawn
as lanterns above, and below them the eigenvalue budget as glass tubes (EG-P5), a pitch dial
across the frame.

**Idea 1 (P103, small).** For close mics the eigenvectors of the diffuse-noise matrix are the
differential stencils: omni, figure-8, the magic-angle quadrupole (EG corrections), with
eigenvalues falling as (kd)², (kd)⁴: differential mics are the noise's own eigenvectors.

**Idea 2 (P69, D17, whole).** At λ/2 the noise cloud is round (Γ = I), delay-and-sum is
optimal, and the fan of DFT beams is a set of orthogonal beams.

**Why the second is a consequence of the first.** The tubes always hold N = 8 between them
(the trace). At 250 Hz the monopole tube holds 7.87; as pitch rises the liquid pours into
tube 1 (1.63 at 1 kHz), tube 2 (0.95 at 2 kHz), tubes 3 and 4 (1.48, 0.51 at 4 kHz); at
8.0 kHz all eight stand at 1. Equal eigenvalues mean any orthonormal set is an eigenbasis, so
the multipole lanterns lose their shapes and snap to the DFT beams (EG-P3). The differential
mic and the steerable array are the two ends of one family, and the headband passes from one
to the other as the pitch rises. Past 8 kHz the tubes slosh unevenly again and a ghost beam
enters (K6). The design rule "differential below ~2 kHz, delay-and-sum above" (TW-D3) is read
off the tubes.

**What the viewer sees and hears.** Low pitch: one bright tube, the lanterns a sphere, a
figure-8, a magic-angle quadrupole (dark cones at 54.7°) and higher multipoles, all but the
first dim. The pitch climbs; tubes fill one by one; lanterns flatten into beams; at 8 kHz
eight equal tubes and a hand of eight DFT beams in eight hues. Heard (K6): hiss falling as
the pitch rises for a fixed target D, then a ghost talker arriving above 8 kHz.

**Spine.** S2 (how many cheap directions) and S3 (the rest cost noise).

**Returns.**
- P103's multipoles return on the headband. *Gain:* the viewer learns that the differential
  mic is not a separate trick but the low-pitch state of the very array they will build.
- P69's DFT fan returns at 8 kHz. *Gain:* the round cloud of D17 is seen as the moment all
  tubes level, so "delay-and-sum is optimal at λ/2" becomes a state the headband passes
  through, not a special design.
- If weave 3 was used, the headband's return here must ask the new question "how many beams
  can it hold at this pitch?" (one at 250 Hz, all eight at 8 kHz), not "how wide is its
  beam?", which weave 3 already answered.

---

## 5. The heart's box at every size

**One object.** Two sources (or mics) a distance d apart, the rear one delayed by T = d/c and
subtracted: the cardioid builder (P90), with a size dial running from a concert sub pair
(P9) down to an earcup pair 1 cm apart, and under it TW-P6's click trace: the up-down pair
of spikes, integrated into a glowing box.

**Idea 1 (P9, P90, still shape).** Two blind sources plus one delay make a heart with an
exact rear null at any size; a concert puts a dark pool behind the subwoofers this way, and
a headphone can do it with two dots.

**Idea 2 (TW-P6, P97, TW-K3, process).** In time, the pair's response to a click is a box of
length T + d cos θ/c; its area draws the pattern, and its tininess is the loudness price
(the noise cliff after EQ).

**Why the second is a consequence of the first.** The heart's shape depends only on the ratio
cT/d, so it is the same at every size; what changes with size is how the box's length
compares with the period. Recomputed for a sub pair 1.43 m apart (λ/4 at 60 Hz): the box is
up to 8.3 ms long; on-axis gain 2|sin kd| is +6 dB at 60 Hz, +3 dB at 30 Hz and zero at
120 Hz, where the box is exactly one period long and the front goes silent too (the pattern
turns sideways). The big pair is loud, but its heart lasts about an octave. The 1 cm pair's
box is at most 58 µs, shorter than any audible period, so its heart holds at every pitch;
the price is that the box's area is tiny: −8.8 dB at 1 kHz, −14.8 dB at 500 Hz, −22.7 dB at
200 Hz (P90, R2), and after EQ the self-noise rises into P97's cliff. One box gives both
facts: shorter than a period buys a frequency-proof shape and costs loudness, in proportion.
With n differences the boxes convolve (TW-K3) and the price is paid once per order.

**What the viewer sees and hears.** A concert field from above, two subs, the stage flooding
until the delay is switched on and a dark pool opens behind (P9). The camera dives down the
size dial to two dots on an earcup; the heart keeps its shape all the way. Then the click:
spikes up and down, the box glowing, its length tracing the heart as the direction turns. A
pitch sweep at both sizes: the big pair's heart swells and then falls apart at 120 Hz; the
small one's never changes shape, but its level sinks under a hiss band. Heard: a voice
through the small pair, clean at 1 kHz, thin and hissy as it is lowered toward 200 Hz.

**Spine.** S3 (directivity from a small aperture is paid in noise) and S4 (the two-mic
headphone tool).

**Returns.**
- P90's two dots return as the bottom of a size dial that began at a concert. *Gain:* the
  viewer learns why the shape survives shrinking (only cT/d matters) and why the level does
  not, from one variable they can see, the box's length against the period.
- The click (P75/P76's tapes) returns as a box. *Gain:* the viewer can read a pattern off a
  time trace as an area, and sees that "frequency-invariant" and "quiet" are one fact.
- The noise cliff (P97) returns as the box's area. *Gain:* the 6 dB/octave slope becomes the
  shrinking area of a box rather than a formula, and its per-order rule (TW-K3) is seen.

---

## 6. The shadow and the channels are one scattering

**One object.** A rigid head (a = 8.75 cm) in a plane wave from the side, the field glowing
round it (P110); first with two ear beads, then with a ring of mic beads round it (HD-P3,
SG-P8), mode-strength lanterns above.

**Idea 1 (P110, D31, small: two ears).** Past ka ≈ 1 (about 620 Hz) the head casts a shadow;
level differences take over from timing (duplex theory).

**Idea 2 (HD-P3, SG-D6, SG-P8, whole: a ring or sphere on the head).** A ring or sphere of
mics in free air goes deaf to whole modes at Bessel zeros (open 9 cm ring's omni mode at
1.46 kHz; open head-sized sphere's at 1.96 kHz); on a rigid head no mode ever vanishes. The
head is a gift to a headband array.

**Why the second is a consequence of the first.** The wave that bends round the head to make
the shadow is the same scattered field that adds to each mode's strength on the surface.
Without the head there is nothing to scatter, so the open ring's modes can cancel; with it,
the scattered part fills each zero. And the onset is one number (SG-D7): ka = 1 at 624 Hz is
where the shadow starts, where the first-order (left/right/front/back) mode becomes cheap,
and each further order switches on about 624 Hz higher.

**What the viewer sees and hears.** The head in a side wave, pitch rising from 200 Hz: waves
wrap like water round a post, then a shadow forms (sphere-model ILD up to about 11–13 dB,
SG's correction to P110). Beads multiply round the head into a ring; the camera pulls to
show a wireframe twin with no head beside it. A chirp: on the wireframe the omni lantern
blacks out near 1.5 kHz and relights; on the solid head nothing blacks out. Heard: through
the open ring's omni channel the chirp drops out for a moment; on the head it does not.

**Spine.** S4 (the head is part of the array).

**Returns.**
- The head in a plane wave returns with mics on it. *Gain:* the viewer learns that the
  shadow they met as an obstacle is what keeps every listening channel alive, which changes
  the head from a nuisance into part of the design.
- 624 Hz returns twice more. *Gain:* the viewer can predict when a head-worn array gains each
  new order (every ~624 Hz) from the same number that predicted the shadow.

---

## 7. The turning head un-glues front from back

**One object.** A head from above with two ears, a source, and the cone of confusion drawn
through it (P112); in the corner HD-P10's sphere, where a pair's whole knowledge of
direction is one point.

**Idea 1 (P112, HD-P10, TP-P6, still shape).** Two ears glue each direction to its mirror
across the ear axis: a source at 30° in front and one at 150° behind give the same ITD, and
on HD-P10's sphere their points coincide exactly, even with a rigid head.

**Idea 2 (CS-P10's head-turn variant, TP-K6, Wallach X36, process).** A head turn is a
motion that makes two ears act like a larger array: time traded for space.

**Why the second is a consequence of the first.** The cone is symmetric about the ear axis,
so when the head turns, a front source and its back twin slide across the cone in opposite
senses: one's ITD falls while the other's rises. Recomputed (Woodworth, a = 8.75 cm): both
read 261 µs; a 10° turn toward the right moves the front source to 176 µs and the back one to
342 µs. The gluing that the still picture shows is exactly what makes the sign of the change
informative. For the headphones: an IMU-held look plus head motion resolves front/back
without more mics; a still headband needs a third, off-axis baseline to do the same (P113).

**What the viewer sees and hears.** A source walks round the cone and the ITD clock stays
frozen (the confusion). Then the head turns 10° back and forth; two ghost sources, front and
back, flash with their ITD clocks running opposite ways. On the sphere inset the two
coincident points peel apart as the head moves. Heard (binaural, script-written stereo): the
same click, still head, ambiguous; with the turn, the click "settles" in front.

**Spine.** S4 (listening is geometry; motion adds a dimension).

**Returns.**
- The cone of confusion returns with the head moving. *Gain:* the viewer learns a free way
  out of an ambiguity that geometry alone cannot break, and why it works (the opposite signs).
- HD-P10's sphere returns with the two points moving apart. *Gain:* the viewer sees motion
  as a new coordinate added to the pair's one complex number, the same role a third mic
  would play.

---

## 8. The opening, heard again inside the ear

**One object.** Two copies of one sound, the second delayed, drawn as two arrows on a phasor
dial at each frequency: first as the opening's two speakers (Q24, P2), finally as the
passive leak round the earcup and the processed beam arriving τ later (CS-P12).

**Idea 1 (Q24, P2, P10, the room-sized pair).** Two sources make a pattern of loud and dark
in space; a wall makes a 2-element array and a 2-tap comb at once.

**Idea 2 (CS-P12, CS-K4, the ear-sized pair).** A headphone's processing latency is a comb
filter at the eardrum: a short delay or a quiet leak, pick one.

**Why the second is a consequence of the first.** The leak and the beam are two copies of one
sound, which is the opening's two-source sum with the path difference replaced by a
latency: a delay τ is an image source c·τ/2 away (1 ms: 17 cm, about a head). So the second
arrow turns 2πfτ and the notches fall at odd multiples of 1/(2τ) (1 ms: 0.5, 1.5, 2.5 kHz;
5 ms: every 200 Hz from 100 Hz), and the leak's level sets the depth of the ripple (−10 dB:
5.7 dB; −20 dB: 1.7 dB). The viewer predicted the opening's dark places; they can predict
these notches with the same rule.

**What the viewer sees and hears.** The finished headphone in the crowd (E7, CS-P1), then the
camera dives into the ear canal: two wavefronts, one early and faint (the leak), one late
and strong (the beam). The phasor dial shows the two arrows turning against each other as a
frequency cursor climbs; the spectrum at the eardrum combs. A latency dial slides 0.5 → 5 ms
and the notches crowd down. Heard: the voice through the headphone with 5 ms latency
(a hollow, phasey colour), then 1 ms, then with the leak turned down.

**Spine.** S1 (the two-arrow sum) and S4 (the headphone is an array, including the ear).

**Returns.**
- The opening's two sources return inside the ear. *Gain:* the viewer learns a design limit
  of their own device (latency budget against leak) from the first picture of the video,
  with an outcome (the comb at the eardrum) they could not have predicted at the start.

---

## Considered and left out

- **Tones alias, voices don't (P115/D31 with TW-P9, TW-P3).** Real, but TW-P9 already holds
  both states (a tone's picket fence, speech's single spike) in one lens's picture; the
  weave adds only the name "grating lobe" to it. A path can use TW-P9 as it stands.
- **Listen-and-reply finds the talker (P82 → EG-P13).** A process converging to a still
  eigenvector, but it is reciprocity doing linear algebra's job (across fields, not scales);
  the across-fields weaver should judge it.
- **The near field for the headband (P24 Cornu spiral → CS-P11, SG-P12).** Real small/whole
  contrast (the 1.37 m array focuses at 3 m, the headband cannot range), but the outcome is
  a non-event for the headphone ("treat talkers as directions"); one sentence, not a weave.
- **Archimedes' hat box against concentration in Cᴺ (P63 → HD-P2, HD-K3).** The 3-D sphere
  and the N-dimensional one are a genuine change of scale, but the second idea needs complex
  N-space as a new bridge and adds a second proof of D = N the video may already have.
- **Two budgets (P62's balloon and EG-P5's tubes, EG-K5).** Two objects side by side: a
  staple. EG-P5 is used inside weave 4, where the budget is the mechanism.
- **The twisted ring's forced hole (TP-P10, TP-K1).** The chain's N-gon on the ring's axis and
  the topological hole are one object, but the pairing is across fields; flagged for that
  weaver.
