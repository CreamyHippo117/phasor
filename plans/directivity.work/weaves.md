# Weaves

Four weavers, each with one way of pairing. Full files in weaves/. Numbers to fix before narration are noted in each file.

## Weaves across senses

### Weaves across senses (directivity)

Pairing: **across senses**: a picture with a sound, a motion with a rhythm; the thing seen is
the thing heard. Read: `brief.md`, `kit/TASTE.md`, the house rules and the weave paragraph of
`scene-plan/SKILL.md`, and in `map.md` the counts, sections 8 (H), 11-14, every ★ item in place,
and every round-two section's pictures, destinations, crossings and things to hear.

Test applied to every candidate: the second idea must follow from the first *inside one object*,
so that removing either weakens the other; and the sound must be that object's own output, not
a soundtrack laid over it. Numbers marked (computed) I recomputed here with NumPy (c = 343 m/s);
the rest are the map's checked values with their ids.

Candidate spine sentences the weaves serve (from the map's destinations; paths may word them
differently):

- **S1** Loudness in a direction is the length of a sum of arrows; a silence is a closed
  polygon (D2, D36).
- **S2** Only size in wavelengths matters, and angle and pitch are one variable, so a direction
  is a filter: off-axis sound is duller, not just quieter (D1, D9, TW-D1, TW-D5).
- **S3** Steering is delay; a phase knob is a delay that is right at one pitch (D6, TW-D2).
- **S4** A beam borrows energy from other directions; it never creates it (D4).
- **S5** Small sensors can be directional by subtraction; smallness is paid for in noise, not in
  shape (D21, D22, D26, D44).
- **S6** An aperture has about 2L/λ cheap beams; the others exist but neither hear the room nor
  reach it (D13, EG-D2, EG-D7).
- **S7** Your head is a two-element array with a baffle; a headphone is a second, steerable
  head (D31, D43).

---

## Ranked weaves

### 1. The tone is the chain, spinning

- **Object.** The chain of N arrows for one listener (P14), on the complex plane.
- **Idea 1.** Loudness is the chord of the chain; a null is the chain closed into a polygon or
  star (P14, P15, P16, D2).
- **Idea 2.** Every arrow is the same tone, so every arrow turns at the same rate ω: the whole
  chain spins rigidly, and its shadow on the real axis is the pressure at the listener's ear
  (P20, Re(S e^{iωt})).
- **Why the second follows from the first in this object.** Because each element sends the same
  tone delayed, its arrow is the same rotation started at a different angle. A rigid rotation
  cannot change the chord, so the time factor drops out: the polygon drawn at one instant is the
  loudness for all time. A closed polygon spins as a single point, so its shadow is flat: silence
  at every instant, not only on average. Without idea 1 the spinning chain is a waveform with no
  geometry; without idea 2 the chord is an abstract "magnitude" and the viewer has no reason to
  believe that a complex number is what reaches the ear. This is also the place the video earns
  "going complex" (TASTE: state Euler and cos ωt = (e^{iωt} + e^{−iωt})/2 first).
- **Seen and heard.** First slow: the chain turns once a second, its shadow scrolls as a slow
  wave, and the voice says that the real ear hears only the shadow. Then the rate climbs to 1 kHz,
  the shadow blurs into a bright band whose height is the chord, and the tone sounds. The
  listener walks round the array (H6): the chain curls, and the tone swells and vanishes exactly
  when the polygon closes (for 4 sources: the square at ψ = π/2, the folded segment at π, the
  square again at 3π/2); at the "polygon and a half" a faint tone returns (the sidelobe).
- **Serves.** S1.
- **Returns.**
  - *Steering, heard (P14's pre-rotated arrows, P78).* The arrows are pre-turned by delays and
    the loud place moves onto the standing listener while no speaker moves. Gain: a delay in
    time is a turn of an arrow, and the viewer hears the beam arrive at them, which is steering
    from the receiving end.
  - *Random phases (P28 two walks, P30, H28).* The arrows are scrambled and the chain crumples to
    about √N long; heard as N noise sources in step against N independent ones, +6 dB against
    +3 dB per doubling (8 sources: +18 dB against +9 dB). Gain: off the beam is not silence but
    √N, so the beam is N times the average, D = N heard as a loudness ratio of 9 dB.
  - Dropped: "N grows to 200 and the silences come faster". It restates beam narrowing (P19)
    unless the path has no other picture for λ/L.
- **Doubt.** The walk must be rendered in the far field. At a 2 m walking circle the 1 kHz demo
  array (1.37 m, 2L²/λ ≈ 11 m) is in its near field and the nulls fill in (TP-P2, TP-M7: the
  8-element row's first null is only −18 dB at 20λ). Either use the far-field formula for a
  virtual listener and say so, or use 4 sources at λ/2 walked at 5 m or more. Say "almost silent"
  for any finite distance.

### 2. The pattern is a timbre

- **Object.** The ψ-strip with its cursor (P46), which is one row of the angle × frequency beam
  map (P45, TW-P2).
- **Idea 1.** Angle and pitch are one variable: ψ = 2πf d sin θ/c, and for any line array with
  fixed weights the response depends on f and u = sin θ only through f·u (D9, P46, TW "one fact
  under everything", TW-K1).
- **Idea 2.** At a fixed seat, broadband sound is filtered by the pattern itself: the main lobe
  becomes a low-pass (a turned-away voice goes dull, Q1, P75's moving average, TW-P8, TW-D5), and
  the grating lobe becomes a resonance heard as a pitch (P77, H7, H8; "grating lobe = repetition
  pitch").
- **Why the second follows.** If only f·u matters, then holding u fixed and moving f slides the
  same cursor along the same curve. A seat's frequency response is therefore the polar pattern
  laid along the frequency axis: the lobe round ψ = 0 is a low-pass whose corner falls as
  1/sin θ, and the next main lobe, at f = c/(d sin θ), is a band where every element agrees again.
  Remove idea 1 and the timbre is an unexplained filter; remove idea 2 and "one variable" is a
  bookkeeping fact with no consequence the viewer can hear.
- **Seen and heard.** Three passes over one strip. (1) A 1 kHz tone, the listener walks: the
  cursor moves by angle, the tone swells and drops. (2) The listener stands at 30° and the tone's
  pitch sweeps: the cursor moves by pitch and the same rhythm of swells and silences plays again,
  "the same song twice". (3) Pink noise, every cursor at once: the strip is redrawn along the
  frequency axis. On axis the noise is a plain "shh"; at 30° from the demo array (8 at 17.15 cm)
  it turns dark (corner 223 Hz, TW-C2) with a ringing band at 4.0 kHz and 8.0 kHz (computed,
  c/(d sin 30°), width about c/(N d sin θ), Q ≈ 8), and walking on to 90° the ring falls to
  2.0 kHz: the viewer hears the grating lobe as a note that falls as they walk.
- **Serves.** S2.
- **Returns.**
  - *The headband [HP] (TW-P8, TW-C1).* A side talker through the delay-and-sum headband: corner
    1.79 kHz at 30°, 1.03 kHz at 60°, 0.89 kHz at 90°; what survives is vowels without
    consonants. Gain: the headband rejects by colouring, so for intelligibility it is better
    than its DI number says, a fact about the device the viewer could not read off a polar plot.
  - *The ghost pushed out of speech [HP] (H13, P37).* The headband's ring would sit at
    c/(d sin θ) = 16.0 kHz at 90° (computed, d = 2.14 cm), above the speech band. Gain: the
    reason for 2.14 cm spacing becomes a pitch the viewer can name: the spacing is chosen so the
    ghost sings above the voice.
  - *Two sources, the opening case (P2, Q24, H4, H5).* With N = 2 the strip is a plain cosine, the
    seat's filter is a comb, and walking through the dark rivers with noise is a flanger. Use
    this only if the path opens on Q24; then it is the first appearance and the 8-element pass
    is the return. Gain of the 8-element pass over N = 2: the comb's teeth sharpen into one
    pitch, so "more elements" is heard as a whistle getting purer.
  - *The latency comb [HP] (CS-P12, CS-K4).* Inside the headphone the passive leak and the
    processed copy, τ later, are the two sources again: 1 ms puts notches at 0.5, 1.5, 2.5 kHz
    (a mirror 17 cm away); leak at −10 dB gives 5.7 dB of ripple, at −20 dB 1.7 dB. Gain: the
    device's own lateness is the opening's two-speaker comb inside the ear, which turns into a
    design rule (short delay or quiet leak) the viewer could not have predicted.
- **Doubt.** P77's 8-at-5 cm case flashes at 13.7 kHz at 30°: too high for many listeners; use the
  demo array. Render to one ear or mono (the map's listening rule): with two ears a two-source
  comb is partly decoloured (H5's own doubt). TW-H2's "equal loudness" match is needed before
  claiming "duller, not quieter" against a frequency-invariant beam.

### 3. Two dots, one heart, and the hiss it costs [HP]

- **Object.** The equalised difference of two mics 1 cm apart (P90), drawn as a two-arrow hinge
  (front arrow, delayed rear arrow, their difference).
- **Idea 1.** Delay and subtract, and two blind dots make a cardioid at any size (P90, P91, D21).
- **Idea 2.** The two signals are nearly equal, so their difference is tiny (∝ kd); restoring the
  voice by EQ lifts the mics' own hiss, which does not cancel because it is independent in each
  capsule: hiss rising 6 dB per octave toward the bass (P97, P99, D22, D26).
- **Why the second follows.** The near-equality that lets the rear cancel exactly also makes the
  front nearly cancel: the hinge's opening angle is kd, so the heart shrinks with pitch while
  keeping its shape. Hiss is the one thing in the picture that is not a copy of the same wave, so
  subtraction cannot touch it (Var(X − Y) = 2σ²(1 − ρ)). Remove idea 1 and the hiss is a generic
  "mics are noisy"; remove idea 2 and the heart is free magic.
- **Seen and heard.** A voice through the pair (H23): the sum, louder and round; the difference,
  thin and directional; the voice walks behind the pair and disappears into the heart's notch.
  Equalised, the voice is full again and a hiss appears. Then the pitch falls (a voice sliding
  down, or the same sentence band by band): the heart shrinks, a grey hiss disc stays, and the
  hiss rises in the ear: +11.8 dB at 1 kHz, +17.8 at 500 Hz, +23.8 at 250 Hz (1 cm cardioid,
  hiss after EQ, the convention R2 recommends; computed).
- **Serves.** S5.
- **Returns.**
  - *The box (TW-P6, TW-M4, TW-K3).* A click through the equalised pair is a rectangle of length
    T + d cos θ/c, at most 58 µs, whose area draws the cardioid; heard: a voice from 90° through
    the pair is half as loud at every pitch, quieter and not duller. Gain: why the differential
    pattern does not change with pitch (the box is shorter than any audible period), set against
    weave 2's dull side talker; it hands the headphone its split, differential below ~2 kHz and
    delay-and-sum above (TW-D3).
  - *The near talker behind (TP-Q12, TP-M7, TP-H3).* A voice 0.5 m behind returns at about
    −12 dB in the bass (1/(2kr), whatever the spacing). Gain: the notch is perfect only for a far
    talker, a limit the heart picture cannot predict.
- **Doubt.** H24's "wind into a roar" is true in kind (turbulence is independent at each port)
  but its level is model-dependent; don't quote dB. The absolute hiss depends on the capsules'
  self-noise; quote it relative to one mic.

### 4. Hue is pitch: the sound prism [HP]

- **Object.** A phase-steered row of 16 speakers fed white noise, its fan of beams drawn in the
  prism spectrum, hue = frequency (P80); in the beam map, the hyperbola u = f₀u₀/f (TW-P2).
- **Idea 1.** Phase steering squints: a fixed phase step points each pitch somewhere else,
  sin θ ∝ 1/f (D6, P80, TW-M3; set for 30° at 1 kHz: 500 Hz to 90°, 2 kHz to 14.5°, 4 kHz to
  7.2°).
- **Idea 2.** A listener at angle θ therefore receives only the band whose beam lands on them:
  each seat hears a coloured band, and walking slides it; with true delays the fan folds into one
  white beam and every seat hears plain noise (H15, H16, TW-Q4).
- **Why the second follows.** The colour the eye sees at a seat is, literally, the frequency
  whose beam points there; so the pitch the ear hears at that seat is that colour. The look's
  spectrum along curves carries meaning here (TASTE: hue that means something keeps the wheel).
  Without idea 1 there is no rainbow; without idea 2 the rainbow is a diagram, not something a
  bystander suffers.
- **Seen and heard.** A walker crosses the fan: band-pass noise whose centre glides (16 speakers,
  5 cm, phase step 0.9π: from 9.0 kHz at 20° to 3.1 kHz at 90°, Q ≈ 8, computed). Switch to true
  delays: the colours fold into one white beam, and the walker hears the same "shh" swell at the
  beam and fade either side, uncoloured.
- **Serves.** S3.
- **Returns.**
  - *The target itself [HP] (TW-P4, TW-H3, TW-C4).* On the headband steered sideways with phases
    set at 2 kHz, the target's own voice keeps only 1.1-2.9 kHz (100 Hz is −25 dB): a telephone
    voice. Gain: squint does not only spray colours at bystanders, it strips the very talker the
    beam is aimed at, which is why the headphone needs true, fractional delays (TW-M9).
  - *The hyperbola (TW-P2, TW-K1).* The rainbow redrawn as one curve on the beam map, true delay
    as a vertical ridge. Gain: every seat at once, and the cure seen as "the phase must grow with
    frequency".
- **Doubt.** The "sliding whistle" is only a whistle for a large phase step: the band's Q is about
  N·φ/2π (computed: φ = π/2 gives Q ≈ 4.5, a tint like a wah; φ = 0.9π gives Q ≈ 8). Use a large
  step or N ≥ 24, or say "a sliding colour". A constant phase shift on noise has to be done per
  frequency (FFT domain); the mirror band (m = −1) appears on the other side.

### 5. The head hands timing to level at one pitch [HP]

- **Object.** The listener's head in a plane wave with two ear beads (P110), seen from above,
  with two phasor hands at the ears for the timing (P111) and a level strip.
- **Idea 1.** Two ears are a two-element array; their timing wraps once half a period is shorter
  than the largest delay, above ~760 Hz for a = 8.75 cm (D31, P111, R3).
- **Idea 2.** The same head is an obstacle; it starts to shadow once ka ≈ 1, at 624 Hz (P110,
  SG-D7).
- **Why the second follows.** The two "mics" are separated by the obstacle itself, so the spacing
  and the obstacle are one length. For a sphere the timing limit and the shadow onset stand in a
  fixed ratio, π/(π/2 + 1) = 1.22, whatever the head's size (computed: 762 Hz against 624 Hz).
  Level takes over just where timing fails, and that is geometry, not luck of anatomy. Without
  idea 1 the shadow is just a shadow; without idea 2 the ears' aliasing would leave a gap.
- **Seen and heard (headphones).** A tone from 60° on the right. With timing only: at 300-500 Hz
  clearly right; as the pitch rises past ~800 Hz the image wobbles or jumps to the left (the
  hands' gap passes half a turn on screen at that moment); by 1.5 kHz it has no place. With level
  only (sphere model): low tones barely move, high tones go clearly right, while the picture
  shows the wave wrapping round the head below 624 Hz and the shadow growing above.
- **Serves.** S7.
- **Returns.**
  - *Picket fence into spike (TW-P9, TW-M7, TW-C7).* The interaural cross-correlation of the tone
    is a fence with two teeth inside ±0.66 ms; for speech, whitened, it is one spike (nearest
    rival 0.06). Heard: the same delay on noise or speech lands firmly on the right, where the
    tone jumped. Gain: why daily life is not ambiguous, and how the headphone finds a talker
    before it listens (bandwidth removes the ghost: find in time, listen in frequency, TW-D4).
  - *The bright spot (SG-P9, SG-H5).* At 3 kHz, as the source moves to exactly 90°, the far ear
    gets louder again over the last 30°. Gain: the shadow is not monotone (sphere ILD peaks near
    60°), which a binaural headphone must preserve. Keep only if the path has room; see doubt.
- **Doubt.** The tone's flip is real but varies between listeners (roughly 800-1200 Hz;
  fine-structure timing fades by ~1.3-1.5 kHz); needs headphones and an honest "you may hear it
  jump, or just blur". Sphere-model level differences are smaller than real heads' (SG
  correction: at most 11-13 dB, not 15-20). The bright spot is muted by real ears set behind the
  90° line: sphere model only, say so. K7's "the ears' grating lobe heard as a repetition pitch"
  should not be used as a sound: each ear gets one click, the ears are not summed, so no pitch is
  heard; and 1/ITD (1.5 kHz) is the full-period condition, not the 760 Hz half-period one.

### 6. One number, two sounds: an eigen-beam as a microphone and as a loudspeaker [HP]

- **Object.** Eigen-beam n of a close array: its weights, its pattern (P103, EG-P2) and its
  eigenvalue bar (P102, EG-P6 braid).
- **Idea 1.** The eigenvalue is the diffuse noise the beam collects (unit-norm weights); it falls
  as (kd)^{2n} below the cliff (D17, D23, P102, EG-W1).
- **Idea 2.** By reciprocity the same eigenvalue is the far-field power those weights radiate as
  loudspeakers per unit drive; cliff modes stay home as near field (EG-P9, EG-D2, P82, K14).
- **Why the second follows.** wᴴΓw is the average of |pattern|² over all directions (P63, P73's
  "three names" of the sinc). Read as listening it is how much of the room comes in; read as
  speaking it is how much sound leaves. One integral, two acts; and the beams the room cannot
  reach are the ones that are all hiss.
- **Seen and heard.** (a) Listening: a diffuse café (pink) through the headband's eigen-beams,
  band by band (EG-H1, H25): mode 0 full and bassy, mode 1 thinner, mode 3 only sizzle. The
  spectrum heard is the eigenvalue curve seen in the braid, with corners near 1, 2, 4 kHz where
  each mode crosses the cliff; add mic hiss and below each corner the mode is hiss alone.
  (b) Speaking: the same weights on a row of 8 loudspeakers one wavelength long (at 200 Hz a
  1.7 m row, so the walk is human-sized), the near halo and the dark far ring on screen (EG-P9).
  Walking away, mode 0 fades as 1/r; mode 5, driven hard enough to match mode 0 near the row,
  loses about 18 dB more within the first wavelength and a half, then trails far below, ~45 dB
  under mode 0 per unit drive (computed).
- **Serves.** S6.
- **Returns.**
  - *Climbing the staircase (EG-H2, EG-P7).* A café through the sum of the first 1, 2, 3, 4
    eigen-beams aimed at a talker: each plateau beam sharpens the talker; the moment a beam past
    the cliff switches on, a layer of hiss arrives (four close endfire mics, kd = 0.3: WNG +5.5,
    −1.4, −19.5, −45 dB). Gain: superdirectivity defined by ear, the cliff heard as the instant
    the hiss comes.
  - *Leakage control (EG-X4).* Not a return in the video, but for the builder: the headphone's
    own speakers could drive cliff modes to keep sound in the cup.
- **Doubt.** EG-H5's "present up close, gone a step later" overstates it (computed, 8 sources
  over 1 λ, equal drive power): mode 5 is ~27 dB quieter than mode 0 even at 0.55 λ, and both fall
  as 1/r beyond ~2 λ. Say "falls away much faster in the first step, then stays far below", and
  normalise the drive. Odd modes are silent on broadside, so render on a circle, not the axis.

### 7. The click that cannot be silenced

- **Object.** The angle × time image: at each angle, the clicks the array delivers (TW-P1, P76),
  beside the tone's polar plot with a band slider (TW-P3).
- **Idea 1.** Off the axis, the array plays its own aperture back in time: N clicks spread over
  L sin θ/c (P76, TW-P1, D12).
- **Idea 2.** So a click has no nulls: copies that do not overlap cannot cancel, and the off-axis
  energy is N·(1/N)² = 1/N, the ghost sphere's average drawn directly (TW-P3, TW-K2, D4).
- **Why the second follows.** Cancellation needs overlap; the time picture shows the copies
  apart. Nulls and sidelobes are how one frequency arranges a budget that the click shows plainly
  (the third route to the fixed average, after the hat box and randomness: TW-W3).
- **Seen and heard.** Walk round the array with a tone: silences. Walk again with a click train:
  on axis a crisp click, off axis a spread one that never vanishes. On screen the band slider
  widens and the nulls fill into a flat plateau at −9.0 dB = 1/N (demo array, 100 Hz-8 kHz: within
  −10.4 to −8.4 dB), and the plateau rises into P62's glass ghost sphere.
- **Serves.** S4.
- **Returns.**
  - *The ghost sphere (P62).* Gain: the budget shown with no interference at all, so the viewer
    sees why the average cannot change without any integral.
  - *Run backwards (TW-E3, P82).* The off-axis spread replayed in reverse from the array becomes N
    clicks that meet at the listener as one. Gain: a beam is a meeting in time, reciprocity heard.
- **Doubt.** TW-H1 flagged: the demo array at 30° spreads a click over only 1.75 ms, heard as a
  tinted click, not a rattle. For a clearly spread click use a long, wide array (H8): 16 elements
  at 0.5 m give, at 90°, clicks 1.46 ms apart over 22 ms, a short buzz near 690 Hz (computed).
  Claim "never silent", not "equally loud": loudness of a spread click is not just its energy. If
  weave 2 is also used, its whistle is this buzz's pitch; let this weave's surprise be the missing
  silence, not the pitch, or the two repeat each other.

### 8. The null's price, heard as the arrow grows [HP]

- **Object.** The weight vector drawn as a fixed arrow along the voice's direction plus an
  adaptive arrow confined to the plane perpendicular to it (HD-P4; for two mics the plane is the
  line (1, −1), HD-P12, the hearing aid's back cardioid of P106).
- **Idea 1.** Adaptive nulling is projection: the adaptive arrow slides in the plane until the
  weights are perpendicular to the cleaner, and it cannot touch the voice (HD-D4, P106, P107).
- **Idea 2.** The cost of the null is the adaptive arrow's length: the noise gain ‖w‖² rises as
  1/(1 − |ρ|²), ρ the pattern's value at the interferer: 0 dB at 30°, 0.7 at 10°, 4.7 at 5°,
  8.7 dB at 3° (N = 8 at λ/2; HD-M3, recomputed).
- **Why the second follows.** As the cleaner nears the voice, its vector leans toward the voice's;
  to stay perpendicular to it while keeping unit gain ahead, the adaptive arrow must reach
  further, and its length squared is exactly the hiss multiplier. Seen length is heard hiss.
- **Seen and heard.** A voice ahead, a vacuum cleaner behind (H27, HD-H1): the cleaner fades as
  the arrow settles, the voice never moves. Then the cleaner walks round toward the voice: the
  arrow grows, the hiss rises in step, the voice stays and thins against it; inside the beam the
  cost runs away.
- **Serves.** S5 or S6 (nulls are cheap far from the voice and ruinous near it, D27).
- **Returns.**
  - *The slow valley (CS-P4, EG-P8, TW-P13).* The same arrow learning by gradient flow: it drops
    fast along the steep direction and crawls along the thin one; heard (CS-H3), the cleaner goes
    in a tenth of a second, a side hum much later. Gain: the hissy directions are also the slow
    ones to learn (one eigenvalue, two costs), from the viewer's own x' = Ax.
- **Doubt.** In a room, or with a cleaner within a metre, the null depth is limited (TP note on
  H27: about 1/(2kr), −12 dB at 0.5 m, 200 Hz); anechoic and far, and say so. Time-compress the
  slow mode and say so (CS-H3).

---

## Real but lower: the ring heard as FM

- **Object.** A ring of mics round the head read in turn (a commutated ring, CS-P10, TW-P12),
  whose phase round the ring is kR cos(φ − θ_s) (SG-P6).
- **Ideas.** The ring's window (orders up to about kR, SG-D5) and FM synthesis: hopping round the
  ring fast makes a tone whose phase wobbles with index β = kR, and its sidebands have heights
  J_m(kR), the very bars SG-P6 draws (SG-W3, SG-K5, SG-H2). The sidebands heard bloom as the pitch
  rises because more ring modes fit the window; the bearing is the wobble's phase.
- **Why lower.** It needs the Bessel bridge and a fast hop rate (slow hopping is only vibrato,
  31 cents at TW-P12's numbers); valuable mainly if a path builds the ring headband. Carson's rule
  as the window's size is "check" in the map.

## Staples left out (good ideas side by side, not one consequence)

- Cocktail-party ring (P81, H19), critical-distance bubble (P108, H22), the café test (H21): the
  beam heard as the payoff. One idea shown twice; use as endings.
- Leslie (P88, H40) and the chord beams (P85, H17): fine illustrations of λ/L; the sound adds no
  second idea.
- Listen-and-reply power iteration (EG-P13, EG-H6): the "reply" is physical only for scatterers
  (time-reversal mirrors, DORT); for talkers it is computed, w ← R̂w, so the sound is not the
  object's own output.
- Two clocks (CS-H5), bits falling off (CS-H4), the clicking dial (CS-H2): good builder demos of
  one idea each (error = steering error; 1/WNG), not a weave across senses.
- Envelope ITD (TW-H5), Jeffress ladder (TW-P10): one idea each, and the first is
  listener-dependent.

## Listening demos whose physics or perception I doubt

- **H6, H4, P2/Q24 walks:** rendered at walking distance they are near field; nulls fill (TP-P2,
  TP-M7). Render far-field or say "almost silent".
- **H5 comb whoosh:** strong in one ear, weakened by two (binaural decolouration). Mono or one ear.
- **K7 "the ears' grating lobe heard as a pitch":** no; dichotic click pairs give no repetition
  pitch. Its 1/ITD (1.5 kHz) and the 760 Hz half-period limit are different conditions (R3).
- **H8 / TW-H1 click smear "rattle":** needs tens of cm spacing and many elements; the demo array
  gives a tinted click.
- **H15 sound prism "whistle":** Q ≈ N·φ/2π; a small phase step gives a tint, not a whistle.
- **EG-H5 "gone a step later":** overstated (see weave 6); mode 5 is never loud at equal drive.
- **TW-H2 "duller, not quieter":** needs loudness matching; strength with real speech unknown.
- **TW-H3 phase vs delay on a click:** for N = 8 the thud may read only as "duller"; use speech
  (the 1.1-2.9 kHz band is surely audible).
- **H42 / weave 5 ITD flip:** listener-dependent band; headphones required.
- **H41 "10 µs steps":** at threshold for the best listeners with broadband clicks; through
  consumer headphones many viewers will not hear single 10 µs steps. Show them; don't promise them.
- **SG-H5 bright spot by ear:** sphere model only; real ears soften it.
- **H28 N vs √N with tones:** random-phase sums of one tone fluctuate (speckle); the 3 dB per
  doubling is an average. Use independent noises.
- **H27 / HD-H1 / H23 nulls on a near interferer or talker:** limited to about 1/(2kr).
- **H24 wind, TW-H8 "dry treble, wet bass", TP-H6 ears across a pinwheel, SG-H3 Ambisonic
  ladder, H36 primes:** model-dependent, subtle, unverified, needs HRTF data, or speculative
  (each flagged in the map); render and listen before scripting.
- **H19 cocktail party:** keep the map's honest version (a few dB below ~1.5 kHz on a headband).

## Weaves across fields

### Weaves across fields (one lens's object doing another lens's job)

Weaver: across fields. Read: `brief.md`, `kit/TASTE.md`, the scene-plan house rules and step 2
"Weave", and `map.md` (counts, sections 11 to 14, every ★ item in place, every round-two
section's destinations, central pictures and crossings). Map ids are cited as they appear there.
Numbers marked (checked) were recomputed for this file with NumPy (c = 343 m/s); the others are
quoted from the lens that computed them.

**The test used.** The second idea must happen inside the first idea's object, as a consequence
of it, so that removing either weakens the other. A pair of ideas that only sit next to each
other is a staple, and staples are listed at the end with the reason they were left out.

**Spine sentences these could serve** (candidates from the map's destinations, not a chosen spine):

- S1 Big sources beam because their arrows can line up; small ones can't (D1, D2, D3).
- S2 A beam is borrowed, not made: on average over the sky, D = N (D4, D17).
- S3 An aperture has about one cheap beam per half wavelength (2L/λ); past that, physics bills
  you in hiss (D13, D22, EG-D7).
- S4 Listening is sending run backwards (D8).
- S5 Two tiny mics hear direction by subtraction and pay for it in the bass (D21, D22).
- S6 [HP] A headphone finds where to aim by timing, listens with a beam and cancels with nulls
  (CS-D1, CS-D2, TW-D4, D27).

**How they connect.** Weave 1 is the root. Its average over pairs of arrows *is* the matrix Γ,
and weaves 2, 3, 4 and 5 all read Γ. A path that uses any of those gets Γ from weave 1 with no
new definition. Weaves 5 and 6 both put a price on the two-mic pair. They answer different
questions (5: why the room is rejected and the hiss is not; 6: why the shape does not change
with pitch), so a path would normally take one of them, or take 6 and use 5's two-ear swap as a
return.

---

## 1. The darts that turn the chain into a random walk

- **The object.** The phasor chain (P14) with its direction ray driven by darts thrown
  uniformly on the sphere and read through Archimedes' hat box (P63). This is K2 made into a
  scene.
- **Idea 1** (P14, P15, P17; Dyn, Ana). On the beam the chain is straight and has length N.
  Off the beam it is trapped on a small circle.
- **Idea 2** (P28, D4, D17; Prob, Phy, LA). Off the beam the chain's length is about √N. On
  average over the sky the power is exactly N, so D = N²/N = N at λ/2. The average alignment
  of each pair of arrows over the sky is the matrix entry Γ_nm = sin(k d_nm)/(k d_nm).
- **Why the second follows from the first.** |chord|² = Σ_n Σ_m e^{i(n−m)ψ} = N + the cross
  terms. Each cross term is the dot product of two arrows, which turn against each other at the
  rate (n − m)ψ. Darts that land uniformly on the sphere land uniformly in u (hat box), so ψ
  is uniform on [−kd, kd]. At λ/2 that range is exactly one turn: every pair of arrows turns
  through whole turns, its alignment averages to zero, and the mean squared chord is N. The
  chain is deterministic, yet averaged over real directions it behaves like a random walk in
  its second moment. The probabilist's √N therefore comes from the dynamicist's orbit with no
  randomness in the source. Without the chain, √N is only a statistic. Without the darts, the
  trapped circle is a fact about one direction and says nothing about the budget.
- **What the viewer sees and hears.** The chain of 8 fills the frame in element hues, with a
  white chord. In a corner is the hat box, and one dart lands on it per beat. Each dart swings
  the chain into its shape. The squared chord drops into a running mean in the ledger, which
  wobbles and then settles at 8.000 (checked). A faint circle of radius √8 = 2.83 fades in
  around the chain's foot. Two arrows (0 and 3) get a small alignment dial, and its running
  mean goes to 0. On the beam the chord is 8 long (64 in power), against an average of 8: D = 8.
  Heard: each dart is a soft tick whose loudness is the chord, so the rare loud tick is the
  beam. The equations build line by line beside the picture:
  |S|² = N + Σ_{n≠m} e^{i(n−m)ψ}, then ⟨e^{imψ}⟩ = sin(mkd)/(mkd) = 0 at kd = π, then D = N²/N.
- **Serves** S2, and S1 by contrast (escaping against trapped, now on average).
- **Returns.**
  - Same darts at d = λ/4. The darts sweep ψ over only half a turn, neighbours stay aligned
    on average (0.64), and the mean settles at 15.4 instead of 8, so D = 4.16 (checked).
    *Gain:* why λ/2 is special. It is the spacing at which the sky turns every pair of arrows
    through whole turns, so closer arrays cannot reach D = N with equal weights.
  - Same darts at d = λ, with grating lobes in the sky. The mean comes back to exactly 8.000
    and D = 8 (checked; TP-P7). *Gain:* an outcome the viewer will likely predict wrong (ghosts
    cost no directivity here). The rule is "whole turns", not "no ghosts".
  - The table of pair alignments, coloured, *is* Γ: the identity at λ/2, a blurred band
    closer in. *Gain:* the noise matrix of weaves 2 to 5 arrives as something the viewer has
    already measured with darts, not as a definition. Use this return only if the path goes on
    to Γ.
  - Optional, a flat 8 × 8 sheet under the same darts: the mean settles *below* 64 and
    D = 94 > N (SG-D1, checked there). *Gain:* the unpredictable "more than one unit of D per
    element", explained because the sky seen from above is squashed at the rim (the
    orthographic disc). It needs SG-P1's disc, so keep it only in a path that has 2-D arrays.
- **Bridges.** Solid angle; the hat box (bands of equal height have equal area); "average over
  the sky". Phasor lacks `ac.PhasorChain` (a composite of arrows).

## 2. The learner's clock is the hiss bill (the slow valley)

- **The object.** The output-power bowl wᴴRw over weight space, with a ball (the weights)
  rolling down it (EG-P8, CS-P4).
- **Idea 1** (CS-D3, EG-D5, EG-M4; builder, LA, the viewer's ODE course). An adaptive
  beamformer is gradient flow, ẇ = −η(Γw − a₀). In eigen-coordinates each mode solves its own
  first-order ODE: c_i(t) = c_i*(1 − e^{−ηλ_i t}).
- **Idea 2** (P102, P104, D22; LA, Phy, Hear). Superdirective modes have tiny eigenvalues, and
  using one multiplies hiss by about 1/λ_i.
- **Why the second follows from the first.** The bowl's curvature along an eigen-direction is
  λ_i. Curvature sets the mode's time constant, 1/(ηλ_i), and the weight needed to buy that
  mode's gain, which scales as 1/λ_i (w = Γ⁻¹a₀). So the flat floor of the valley is slow and
  expensive at once, for one reason. Mic hiss adds σ²I, which tilts every floor up by σ². The
  ball then stops at the diagonally loaded answer, and stopping early is loading with
  μ = 1/(ηt). The physicist's "too expensive" becomes "never learned". Without the ODE, the
  bill is an algebra fact. Without the bill, the slowness is a numerical nuisance.
- **What the viewer sees and hears.** A long, thin glowing bowl, with a steep wall (the cheap
  modes) and a nearly flat floor (the cliff modes). The ball drops at once and then crawls.
  Beside it, a small polar plot snaps into a broad front-facing beam and then freezes. A
  logarithmic clock races. For the headband at 1 kHz the eigenvalue ratios are
  1 : 3.9 : 74 : 4.5 × 10³ : 6.0 × 10⁵ : 1.6 × 10⁸ : 8.2 × 10¹⁰ : 1.1 × 10¹⁴ (checked). If
  mode 1 settles in 1 ms, mode 4 takes 4.5 s, mode 6 about 43 hours and mode 8 about 3 000
  years. The equations build with the ball: ẇ = −η(Γw − a₀), then c_i' = −ηλ_i(c_i − c_i*),
  then the solution. Heard (EG-H3): a café through the learning headband thins within tens of
  milliseconds, and then nothing more happens.
- **Serves** S3, and S6 (a headband that learns).
- **Returns.**
  - "Fast-forward": force the slow modes in. The café drowns in hiss. *Gain:* the beam the
    learner never reaches is exactly the one the viewer could not afford. The clock and the
    bill are one number, now heard.
  - A hiss dial (mic hiss at −30, then −20 dB). The floor tilts, the ball stops short, and the
    polar plot settles on the loaded optimum. *Gain:* diagonal loading, which otherwise looks
    like an engineer's fudge, is what an honest learner finds on its own (CS-D3, EG-E3).
- **Bridges.** Gradient descent from the ODE course ("roll downhill": dw/dt = −∇J); Γ (from
  weave 1). Note: CS-P4's ratio of 2 320 for three 1 cm mics is the curvature ratio of the
  bowl restricted to the constraint line. The plain Γ eigenvalue ratio is 1 329 (checked).
  Say which one is meant if either is used.

## 3. The window counts the eigen-beams (the concentration gauge)

- **The object.** P37's long periodic ψ axis with the lit window of real directions
  |ψ| ≤ kd (EG-P1).
- **Idea 1** (P37, D10, P35; Geo, Ana, Phy). The pattern is periodic in ψ. Only the window is
  real, and superdirectivity puts its light outside the window.
- **Idea 2** (P102, D13, EG-D2, EG-M1; LA, Comb, Dual). There is an eigenvalue cliff at about
  2L/λ. Each eigenvalue equals (λ/2d) × the fraction of that eigen-beam's light that falls
  inside the window.
- **Why the second follows from the first.** Γ is the average over real directions. So wᴴΓw
  is the light inside the window, while ‖w‖² is the light over a whole period (Parseval).
  Their ratio, the Rayleigh quotient, is therefore the fraction inside, scaled by λ/2d. Count
  beams: a beam is 2π/N wide in ψ and the window is 2kd wide, so 2kd/(2π/N) = 2Nd/λ = 2L/λ of
  them fit side by side. The cliff is where beams stop fitting into the window. Without the
  window, the cliff is a bar chart with no reason. Without the eigenvalues, the window is a
  drawing with no count.
- **What the viewer sees and hears.** One eigen-beam's |pattern|² glows along the axis in its
  mode hue, and a gauge at the side reads "light inside". The array is 32 mics over 4λ. Modes
  0 to 5 keep 100 % inside, mode 6 keeps 94 %, mode 7 70 %, mode 8 30 % and mode 10 0.7 %; the
  light of the later modes towers in the dark outside the window (checked: 1.00 … 0.993, 0.94,
  0.70, 0.30, 0.06, 0.007). The eigenvalue bars in the corner light in step (4.00 six times,
  3.76, 2.81, 1.19, 0.24, …). Then eight beams of width 2π/N are laid tile by tile into the
  window: eight fit, and 2L/λ = 8. Heard: one soft tone per mode at a level set by its
  eigenvalue. The last tones fall below the hiss bed.
- **Serves** S3.
- **Returns.**
  - Hold mode 7 and lower the pitch. The window narrows and the gauge drains. *Gain:*
    frequency alone moves the same weights from cheap to superdirective, so one headband is
    superdirective at 250 Hz and ideal near 8 kHz (K6). That is a new question asked of the
    same strip.
  - Only after weave 1: raise d to λ/2. The window becomes a whole period, every beam is 100 %
    inside, and every eigenvalue is 1. *Gain:* "the cloud is round" (Γ = I) is seen as
    "nothing can fall outside", which joins weave 1's exact D = N to the cliff without a new
    object.
- **Overlap.** P35 and P34's circle carry the same fact with the axis wrapped. Use the strip
  *or* the circle, not both (see "left out", first item).

## 4. The cliff mode stays home (an inefficient speaker is a noisy microphone)

- **The object.** A row of 8 transducers driven, and then listening, in one eigen-pattern
  (EG-P9 with P82).
- **Idea 1** (EG-P9, W14 Chu; Phy, Arch, Dual). Driven in a cliff mode, the row's sound
  sloshes in a near-field halo and the far ring stays dark. The far power per unit drive is the
  eigenvalue: 3.93 for mode 0, 0.086 for mode 3, 4.6 × 10⁻⁵ for mode 5 (EG, checked there).
- **Idea 2** (P104, P97, K14; LA, Hear). A mic array weighted in that same mode collects the
  room's diffuse sound weakly but its own hiss in full. Its noise cost is 1/eigenvalue.
- **Why the second follows from the first.** Reciprocity: the power a weight set sends to the
  far field for unit drive is the diffuse power it collects for unit hiss. Both are wᴴΓw with
  ‖w‖ = 1. Run the film backwards (EG-T7): the halo collapses into the mics, and they hear only
  their hiss. Without reciprocity, the microphone's bill is an algebra fact. Without the
  speaker, "where did the signal go?" has no answer. The sound the mic cannot hear is the sound
  the speaker could not send.
- **What the viewer sees and hears.** A ripple-tank field around the row (`ac.Interference`)
  with two meters, one on a near ring and one on a far ring. The modes step 0 → 5 at equal
  drive. The near/far ratio climbs 1.03, 1.12, 1.29, 1.83, 3.74, 13.4. At mode 5 the halo boils
  and the far ring is black. Heard (EG-H5): walking away from the row, mode 0 fades gently,
  while mode 5 is there up close and gone one step later. Then time runs backwards: the
  wavefronts converge, the speakers become mics, and the output is grey hiss with no voice.
  The smallest case is two transducers in antiphase. Their share is 1 − sinc(kd) = 0.0056 at
  1 cm and 1 kHz (−22.5 dB, checked), both as power sent and as room picked up per unit hiss.
- **Serves** S4 and S3.
- **Returns.**
  - The film run backwards, if the path showed P82 earlier with a beam. *Gain:* reciprocity
    now carries a cost, not only a shape. A superdirective microphone's bill is a speaker that
    cannot speak.
  - [HP] Drive the headphone's own speakers in a cliff mode: loud at the ear, dark across the
    room (EG-Q3, EG-X4, personal sound zones). *Gain:* an outcome the viewer cannot predict.
    The same small eigenvalue that ruins a microphone is a privacy feature when the listener
    is close.
- **Check before narrating.** K14's "2P₀(kd)²/3" for the antiphase pair does not match. With
  strengths ±1 the pair radiates 2P₀(1 − sinc kd) ≈ P₀(kd)²/3 (checked). Reconcile the
  convention or quote the eigenvalue form.

## 5. The cardioid is a box (shape free, loudness billed, orders convolve)

- **The object.** A click through a delayed, subtracted and integrated two-mic pair, drawn in
  time (TW-P6, TW-K3).
- **Idea 1** (TW-P6, P76; Mus, TW). In time, the equalised pair turns a click into a box of
  length τ(θ) = T + d cos θ/c, at most 2d/c = 58 µs for 1 cm (checked).
- **Idea 2** (P90, M19, P96, K5; Hear, Comb, Ana). Two tiny mics make a cardioid at any size
  (D21). The price falls on the bass, as (kd)ⁿ for order n. Order n is (1 − z)ⁿ (Pascal's
  rows with signs), giving cosⁿ-type patterns.
- **Why the second follows from the first.** The pattern is the box's area: proportional to
  T + d cos θ/c, which is 1 + cos θ when cT = d. The box is far shorter than any audible
  period (its first spectral zero is at 17.15 kHz, checked), so every pitch sees the same area
  and the shape does not change with frequency. But a box can only be made from a difference
  by an integrator (a lift of 1/ω), and that lift raises the hiss just as much. The box's
  tininess is both why the shape is free and why the loudness is billed. For order n, n boxes
  convolve. The area of a convolution is the product of the areas, so
  (T₁ + d cos θ/c)(T₂ + d cos θ/c) gives the second-order patterns, and each extra box
  multiplies in one more factor of tininess, kd.
- **What the viewer sees and hears.** Two dots 1 cm apart, with a click arriving from a
  direction that turns. Below them: the front trace, then the rear trace delayed by T and
  flipped, then their sum (one spike up, one spike down). The integrator sweeps the pair into a
  glowing rectangle, and its area becomes the radius of a polar curve that draws a heart as
  the direction turns. A T slider: T = 0 gives the figure-8 (a signed box, with negative area
  behind), cT = d/3 the hypercardioid, cT = d the cardioid. Heard: a voice walking round the
  pair keeps its timbre everywhere and only grows quieter behind. Then the EQ'd output at
  200 Hz has a hiss bed under it (cardioid 1 cm: −8.8 dB at 1 kHz, −22.7 dB at 200 Hz before
  EQ; map R2 convention).
- **Serves** S5, and S6 [HP].
- **Returns.**
  - Second order: a second box convolves in, and the rectangle becomes a triangle. The spikes
    before integration carry Pascal's signs (1, −2, 1). *Gain:* the viewer sees, through the
    convolution they know, why each order multiplies both the pattern (another cos factor) and
    the price (another kd).
  - Only if the path showed delay-and-sum's click smear (P76, TW-P8): set the box beside the
    smear at the same angles. The box stays a box and only its length changes, while the smear
    is a low-pass. *Gain:* why a differential pair rejects without colouring and a big array
    rejects by colouring. That is the headphone rule "differential below ~2 kHz, delay-and-sum
    above" (TW-D3) [HP].
- **Bridges.** An impulse (thing first, then name); the integrator as the inverse of a
  difference (the ODE course has it).

## 6. The cloud of samples (subtraction keeps the voice and drops the room, not the hiss)

- **The object.** The scatter of the two mics' simultaneous samples (X, Y) (K8, D26).
- **Idea 1** (D26, K8; Prob). Var(X − Y) = 2σ²(1 − ρ), and for diffuse sound ρ = sinc(kd).
  Close mics' room noise lies in a thin ellipse along the diagonal, while independent hiss is
  a round blob.
- **Idea 2** (P90, P97; Hear, Phy). Subtraction makes a directional pair at any size, and its
  price is a hiss cliff toward the bass.
- **Why the second follows from the first.** X − Y projects each sample onto the anti-diagonal
  (1, −1). A voice from endfire is a thin line whose width along that axis is 2 sin(kd/2) ≈ kd.
  The room's ellipse has squared width 2(1 − sinc kd) ≈ (kd)²/3 along the same axis. Both
  shrink together, so the voice beats the room by a fixed factor of 3 at every pitch (the
  figure-8's endfire D = 3; checked 2.997 at 1 cm and 1 kHz). That is the directivity. The hiss
  blob does not shrink, so voice over hiss falls as (kd)²: that is the cliff. Directivity and
  its bill are one projection of one cloud.
- **What the viewer sees and hears.** One dot per sample, in three hues: voice (a line), room
  (an ellipse) and hiss (a disc). The anti-diagonal lights up, and the dots project onto it as
  a histogram. A frequency dial falls from 2 kHz to 200 Hz: voice and room fold onto the
  diagonal together while the hiss disc stays, so in the histogram the voice and room humps
  sink under the hiss hump. Heard: the EQ'd difference is clean at 2 kHz and drowning at
  200 Hz.
- **Serves** S5 [HP].
- **Returns.**
  - [HP] The two-ear swap (EG-P16): widen the pair to the earcups' 18 cm and sweep the pitch.
    At 953 Hz the room's cloud is round (ρ = 0). At 1.4 kHz it tilts the other way (ρ = −0.22),
    and now the difference collects *more* of the room than the sum (1.22 against 0.78; both
    checked). *Gain:* an outcome the viewer cannot predict. Because of the sinc's negative
    lobe, subtracting can be worse than adding, so the spacing in wavelengths decides whether
    the sum or the difference rejects the room.
  - Only if the path shows P100's noise ellipse in weight space: the cloud's covariance is σ²Γ,
    the same matrix. *Gain:* the matrix of the linear-algebra pictures is literally the shape
    of the room's noise as recorded. That is another field's view of what Γ means.
- **Bridges.** A scatter plot, variance, and ρ as "how much two signals move together".
  ρ = sinc(kd) comes from weave 1's pair alignment (one pair, two mics); without weave 1 it
  needs its own ten-second derivation.

## 7. The ears' picket fence (the grating lobe as a timing ambiguity, cured by bandwidth)

- **The object.** The cross-correlation of the two ear (or earcup) signals over the band of
  real delays (TW-P9).
- **Idea 1** (K7, P46, D9; Mus, Dyn). A grating lobe is a repetition pitch. A tone's
  correlation repeats in delay with period 1/f.
- **Idea 2** (D31, R3; Hear, Phy; with CS-D2 and TW-D4, builder). Interaural timing becomes
  ambiguous above a frequency set by the head (≈ 760 Hz for 0.66 ms, Woodworth; ≈ 953 Hz for a
  straight 18 cm baseline; checked). Speech is still located, and a device finds its talker by
  a wideband delay estimate before it beams.
- **Why the second follows from the first.** The fence's teeth sit at τ_true + m/f. The shaded
  window of real delays holds a second tooth once 1/f < 2τ_max: that is the ears' "Nyquist",
  the timing half of duplex theory. Teeth with m ≠ 0 move as f changes and the true tooth does
  not. Summed over a band, after whitening so that each frequency gets an equal vote, they leave
  one spike. The failure and its cure are both read off the one fence.
- **What the viewer sees and hears.** Two traces, one sliding over the other; their summed
  product draws the correlation curve over a delay axis whose real window (±0.52 ms for 18 cm)
  is shaded. At 500 Hz one tooth stands in the window; at 2 kHz two or three do, depending on
  the source. Then a chord: each tone draws its own fence in its own hue (a spectrum along the
  curves, the prism look). Stacked and summed, only the true tooth adds up. Whitened speech
  gives one spike with neighbours at 0.06, half-width 72 µs ≈ 8° at broadside (TW, checked
  there), and the spike lights a cone round the ear axis (P112). Heard, binaural: a 500 Hz tone
  lateralised by ITD alone sits clearly to one side; a 1.5 kHz tone wanders; a click is sharp.
  (Phasor lacks binaural rendering, item 10: script-written stereo WAV.)
- **Serves** S6 [HP], and D31 if the path has the head.
- **Returns.**
  - Only if P101's whitening was shown: PHAT divides each frequency by its own strength, as
    Γ^{−½} squashes the noise cloud (TW-K4). *Gain:* the move that made the optimal beam fair
    in space makes the delay estimate fair in frequency; another field's view that turns a
    trick into a principle.
  - Alternative, not in addition: TW-P3's polar plot, where a ghost lobe melts into the plateau
    as the band widens, is this fence in the array's own picture. A path takes one of the two.
- **State the condition** with every crossover number (R3).

## 8. The canceller that cannot touch the voice (Gram–Schmidt inside a hearing aid)

- **The object.** Weight space Cᴺ drawn as a 3-D cartoon, the voice's vector a₀, the plane a₀⊥
  shaded, and w = a fixed arrow along a₀ + an adaptive arrow lying in the plane (HD-P4). In the
  smallest case, C², the plane is the line (1, −1) (HD-P12).
- **Idea 1** (P106, D27; Hear). The null sweeper C_F − βC_B: minimising output power swings a
  null onto the vacuum cleaner.
- **Idea 2** (HD-D4, HD-P4, HD-K2; LA). A null costs 1/(1 − |ρ|²) in hiss, where ρ is the
  delay-and-sum pattern's value at the interferer, and each null uses up one dimension.
- **Why the second follows from the first.** The back-facing cardioid C_B has its null on the
  front, so it lies in a₀⊥: whatever β does, the voice is untouched. The constraint holds by
  construction. To cancel the cleaner, the adaptive arrow must cancel the cleaner's component
  inside a₀⊥. When the cleaner leans toward the voice that component shrinks as √(1 − |ρ|²),
  and the arrow must grow by its inverse, lifting the hiss. So the cost is read off the pattern
  the viewer already has: free on a null, 3 dB on the half-power edge, unbounded inside the
  beam.
- **What the viewer sees and hears.** The cartoon (said once to be a shadow of Cᴺ), with the
  polar plot below and a voice meter and a cleaner meter. The adaptive arrow slides in the
  plane until the cleaner meter reads zero, and the voice meter never moves. Then the cleaner
  walks toward the voice, and a hiss meter reads 0 dB at 30° (on a null), 0.7 dB at 10°,
  4.7 dB at 5° and 8.7 dB at 3° (N = 8 at λ/2; checked). The cartoon then collapses to two
  mics: the plane becomes the line (1, −1), and the hearing aid's β is the arrow sliding along
  it. Heard: the cleaner vanishes behind the voice; as it nears the talker, hiss swells.
- **Serves** S6 [HP].
- **Returns.**
  - More interferers, each taking a dimension: the mean WNG reads 8, 7, 5.9, 5.0, … (HD-P5,
    checked there). *Gain:* a new question answered on the same stage. A headband of 8 can
    cancel a few loud neighbours and still average the café, not seven.
  - A hard reflection of the voice arrives from the side (TW-P13). It lies partly in a₀⊥ and is
    correlated with the voice, so the adaptive arrow uses it to cancel the voice in the fixed
    branch. *Gain:* an unpredicted failure built into the same construction. A canceller's blind
    spot is the target's own echo, which is why it must learn only while the target is silent
    (CS-P9) [HP].

---

## Considered and left out

- **Schelkunoff circle's blaze × the builder's bits** (P35 × CS-P7, CS-K5). Rounding the
  superdirective weights to 8 bits throws the crowded roots off the circle (D 15.8 → 2.7). This
  is vivid, but its second idea is 1/WNG again, which weaves 2 to 4 already make. It is a case
  worth quoting inside weave 3 or 2, not a weave of its own.
- **Reciprocity iterated = power iteration** (EG-P13, EG-K3). Reciprocity supplies one step;
  the convergence comes from iterating, which is outside the object. It also locks onto the
  loudest talker, not the chosen one. A near miss; a good standalone curiosity [HP].
- **Möbius band = an even symmetric FIR filter is deaf at Nyquist** (TP-P3 × TP-K4). The FIR
  half restates D11 (the array is an FIR filter); the surprise lives in the topology alone.
  Keep TP-P3 as a picture (the earcup pair's forced endfire null at 953 Hz).
- **Latency comb × the opening's two sources** (CS-P12, CS-K4 × P2, P10). The second idea is
  the first moved inside the ear: a return, not a weave. As a return it earns its place in an
  ending. *Gain:* the headphone's own lateness is the opening's fan of dark rivers, heard as a
  comb.
- **The self-similarity map × a song's self-similarity matrix** (HD-P1). An analogy (a chorus
  as a grating lobe), side by side.
- **Speckle × the search map's threshold** (CS-K2). The ln M rule is a separate statistic
  placed next to the map.
- **The hat box makes ITD fair over the sky** (SG-D10). True, but the viewer builds nothing on
  it.

## Checks run for this file (NumPy, c = 343 m/s)

- N = 8, uniform u: mean |AF|² = 8.000 at λ/2 and λ (D 8.000); 15.37 at λ/4 (D 4.163); 5.54 at
  0.75λ (D 11.5).
- 32 mics over 4λ (d = λ/8): eigenvalues 4.00 ×6, 3.76, 2.81, 1.19, 0.243, 0.029; in-window
  fractions …, 0.993, 0.940, 0.702, 0.296, 0.061, 0.007; 8 above half the plateau = 2L/λ.
- Headband (8 mics, 2.14 cm) at 1 kHz: eigenvalues 6.29, 1.63, 0.0848, 1.38e-3, 1.04e-5,
  4.0e-8, 7.7e-11, 5.7e-14; ratios to the top as quoted in weave 2. Three mics, 1 cm, 1 kHz:
  ratio of the two small Γ eigenvalues 1 329.
- Two mics: 1 cm at 1 kHz ρ = 0.9944, 1 − ρ = −22.5 dB, endfire voice/diffuse 2.997;
  18 cm: ρ = 0 at 952.8 Hz, −0.2156 at 1.4 kHz (sum 0.784, difference 1.216).
- Antiphase pair, unit strengths: 2(1 − sinc kd) = 0.01117 ≈ (kd)²/3 at 1 cm, 1 kHz.
- Box: 2d/c = 58.3 µs for 1 cm; first zero 17.15 kHz. ITD ambiguity onset 952.8 Hz (18 cm
  straight), 757.6 Hz (0.66 ms).
- Null cost, N = 8 at λ/2: ρ = 0, 0.380, 0.814, 0.931 at 30°, 10°, 5°, 3° → 0, 0.68, 4.72,
  8.72 dB.

## Weaves across scales

### Weaves: across scales or states (directivity)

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

## Weaves across courses

### Weaves: across the viewer's own courses

Pairing: an object from directivity that is secretly an object the viewer already owns from
introductory ODEs, linear algebra, or signals/Fourier, so that seeing one is seeing the other.
A weave here is one object doing both jobs; the second job has to follow from the first inside
that object. Map ids are as in `map.md`. Numbers are the map's checked values unless marked
(check). **[HP]** = useful for the directional headphones.

Spine sentences the weaves can serve (taken from the map's destinations, so that paths can pick):

- **S1** Big sources beam: across the source the arrows curl a full turn (D1, D2).
- **S2** A beam is borrowed, not made: D = peak over average, and the count of half
  wavelengths across the source is what you get cheaply (D4, D13).
- **S3** Size buys direction cheaply; cleverness buys it in hiss (D22, D24).
- **S4** An array is a filter you already own, with its taps laid out in space (D9, D11).
- **S5** Two close mics hear direction by subtraction (D21). [HP]

Ranked strongest first. Weaves 3, 4 and 1 share one matrix (Γ), and 2, 6 and 7 share one sum
(the chain in ψ). Each group is best built in one order, with the shared object introduced
once (see "How they chain" at the end).

---

## 1. The learner is x′ = Ax (the cliff is slowness as well as noise)

**The one object.** The weight vector w of an adaptive headband, as a ball rolling on the
output-power bowl wᴴΓw (EG-P8, CS-P4).

**Idea 1 (LA, the bill).** Γ's eigenvalues fall off a cliff at about 2L/λ, and a weight
leaning on eigen-beam i pays 1/λᵢ in hiss (P102, D24, EG-D3).
**Idea 2 (ODEs).** Letting the array learn by going downhill is the linear system
ẇ = −η(Γw − a₀), which the viewer solves by eigenvectors: each eigen-beam relaxes on its own as
e^{−ηλᵢt} (EG-D5, EG-M4, CS-D3, CS-M3).

**Why 2 follows from 1.** The matrix of the ODE *is* Γ, so its eigenvectors are the
eigen-beams and its rates are the same λᵢ that set the hiss bill. A mode that is expensive
in hiss is, for the same number, slow to learn. Nothing new is assumed; the learner inherits
the cliff. Two results then come for free: stopping the learner at time t keeps a mode by
1 − e^{−ηλt} ≈ λ/(λ + 1/(ηt)), which is diagonal loading with μ = 1/(ηt) (D24, EG-W6); and
mic hiss tilts the flat valley floor so the learner stops at the loaded answer by itself
(CS-M3: three mics 1 cm apart at 1 kHz, curvature ratio 2320; with −30 dB hiss 85, with
−20 dB 9.7). Without the bill, the slowness is a numerical curiosity. Without the slowness,
the bill is a warning label. Together they say the adaptive device finds the cheap beams and
can never reach the expensive ones.

**What the viewer sees.** The glowing bowl, long and thin along the cliff direction, the ball
at rest at the top; beside it the polar pattern the ball's position makes and a log clock. The
ball drops down the steep wall at once (a broad front-facing beam appears), then crawls along
the valley while the clock races: headband at 1 kHz, if mode 1 settles in 1 ms then mode 4
needs 4.5 s, mode 6 about 43 hours, mode 8 thousands of years (eigenvalue ratios 1 : 3.9 : 74
: 4.5 × 10³ : 6 × 10⁵ : 1.6 × 10⁸ : 8 × 10¹⁰ : 10¹⁴, EG-P8). Heard (EG-H3): a café thins within
tens of milliseconds, then nothing more happens.
**Callback written beside it.** `x′ = Ax  ⇒  x(t) = Σ cᵢ e^{λᵢt} vᵢ` from the ODE course, and
under it the beamformer's `w(t) = w* + Σ cᵢ e^{−ηλᵢt} vᵢ`, each term coloured with its
eigen-beam's hue. The integrating factor, once per mode, for the two-mic case (CS-M3:
β(t) = β* + (β₀ − β*)e^{−μE|C_B|²t}).

**Spine.** S3 (cleverness costs hiss *and* time); also the ending for a headphone path
(EG-E3: "it found the cheap beams on its own"). [HP]

**Returns.**
- The eigen-cliff bars (P102) come back as the bowl's curvatures. Gain: the viewer learns that
  the cliff is a clock as well as a price, which they could not have predicted from the bars.
- The diagonal-loading knob μ (P105) comes back as the stopwatch. Gain: the one design knob
  turns out to be what any learner does when it stops early, so the viewer sees why real
  devices land on the loaded answer without being told to.

**Introduce first.** Γ and its eigen-beams (weave 3), the hiss bill 1/λᵢ, gradient descent
("go downhill": one sentence). The ODE solution is pure callback.

---

## 2. One chain, two dials: off the beam, the array is a moving average

**The one object.** The chain of N arrows, Σ e^{−inψ} with ψ = 2πf d sin θ/c (P14, P46).

**Idea 1 (directivity).** Turn the *angle* dial: the chain curls, closes into a polygon at
sin θ = λ/L, and its chord draws the polar pattern (P14, P19, M6).
**Idea 2 (signals).** Turn the *pitch* dial at a fixed angle: the same chain is the frequency
response of the N-tap moving average with tap spacing τ = d sin θ/c (M11, D11, P44, P76).

**Why 2 follows from 1.** ψ depends on f and sin θ only through their product (TW-D1), so the
chain cannot tell which dial turned. The closed polygon that is a silent direction is, read
the other way, a notch of a filter the viewer has met. Everything about the moving average
then becomes a fact about directivity: the off-axis click is N clicks spaced τ (the taps), its
spectrum is the chain's chord (the frequency response), and so sound from off the beam comes
out duller, not just quieter. That is the answer to "why does a voice turned away go dull"
(Q1). Worked: headband, source at 90°: τ = 62.5 µs, first notch 2 kHz (M11); off-axis −3 dB
corner 0.443c/(L sin θ): headband 1.79 kHz at 30°, demo array 223 Hz at 30° (TW-M1). And
because only f·sin θ matters, every fixed array's beam narrows as 1/f (TW-P2's hyperbolas).

**What the viewer sees.** The P14 chain owns the stage with the polar plot drawing from its
chord. The dial under it is relabelled from "angle" to "pitch" with the angle frozen at 30°;
the chain curls exactly as before, and the trace it leaves is now a frequency response with its
notches. Then the time face: the click fan (P76, TW-P1), eight clicks at that angle spread over
L sin θ/c, the taps of the filter, in the element hues of the chain.
**Callback written beside it.** `H(ω) = (1/N) Σₙ e^{−iωnτ}` (the moving average's frequency
response, the DTFT of N ones) under `AF(θ) = (1/N) Σₙ e^{−inkd sin θ}`, with `ωτ` and
`kd sin θ` both boxed as the same ψ.

**Spine.** S4; also S1 (the chain is what explains beaming in the first place).

**Returns.**
- The chain returns with the pitch dial. Gain: the viewer can now predict what a turned-away
  voice sounds like (dull, with a corner at a computable frequency), which the angle dial
  alone never told them.
- A Hann taper on the arrows (P22) returns in the click fan as a Hann-shaped burst. Gain:
  sidelobes in angle turn out to be ripples in the off-axis tone colour, and the taper lowers
  them from −13.3 to −31.5 dB (TW-M1), so the window the viewer met for spectra has a job here.

**Introduce first.** ψ and phase delay (M1, M3); "a click is an impulse", thing first. The
moving average is callback; say "filter" before using it.

---

## 3. The ghost sphere is a quadratic form: D is a Rayleigh quotient

**The one object.** The average loudness over the sphere, the ghost sphere inside the
balloon of fixed volume (P62), which is wᴴΓw (M23, P101).

**Idea 1 (directivity).** D = peak / average; a beam borrows, it does not make (D4, P62).
**Idea 2 (LA).** Peak / average = |wᴴa₀|² / wᴴΓw is a Rayleigh quotient; Cauchy–Schwarz bounds
it, and the bound is reached by matching w to a₀ in the basis where Γ is round (D17, P101).

**Why 2 follows from 1.** The average over directions of |Σ wₙ e^{ikxₙu}|² expands into cross
terms whose sphere averages are sin(k|xₘ − xₙ|)/(k|xₘ − xₙ|); collecting them *is* the matrix
Γ. So the balloon's fixed volume is a quadratic form, and "how big can the finger get for the
volume" is the course's "maximise xᴴAx over xᴴBx". The consequences the viewer could not have
guessed from the balloon alone: at λ/2 every sinc vanishes, Γ = I, Cauchy–Schwarz gives
D ≤ N with equality only for delay-and-sum; closer than λ/2 Γ is a cigar, and the best D
is a₀ᴴΓ⁻¹a₀, reached by leaning on its thin axes (two endfire mics: D 1.0 → 4.0, P101). That
is the door to superdirectivity, opened by a change of basis (Γ^{−½}) the viewer already owns.

**What the viewer sees.** The balloon (P62) with its glass ghost sphere; the ghost's volume
unfolds into an N × N grid of sinc tiles (P102's heat map); the steering vectors as a point
cloud with its inertia ellipsoid (P101), the target a bright arrow. Spacing closes: ball →
cigar. Whitening inflates it to a sphere, the best w is the matched arrow, mapped back it
swings onto the thin axes.
**Callback written beside it.** `|⟨w, a⟩|² ≤ ‖w‖² ‖a‖²` (equality iff w ∥ a), then
`max xᴴAx / xᴴx = λ_max`, then the change of basis `x = Γ^{−½} y`.

**Spine.** S2 (D ≤ N, and exactly N at λ/2); opens S3.

**Returns.**
- The balloon returns as a matrix. Gain: the "fixed volume" becomes something the viewer can
  compute and bend, and the new question "can we beat N?" gets a yes with a recipe.
- Parseval returns as the λ/2 case (P63, M16, TP-M4): the hat box makes u uniform, so ψ = πu
  sweeps exactly one period and the average is Σ|wₙ|². Gain: the viewer can predict, wrongly
  at first, that grating lobes at d = λ must cost; they do not, D = N again at λ and 3λ/2
  (whole periods), and not at 0.75λ (N = 4: 5.58). Use this return only if the path builds
  the hat box; otherwise Cauchy–Schwarz alone carries the point.

**Introduce first.** Complex dot product wᴴa with its reason (HD bridges 1–2); the sinc as the
sphere average of one cross term (P63 or M22); D (M15).

---

## 4. Gram–Schmidt builds the square: N² = 1 + 3 + 5 + …

**The one object.** The eigen-beams of a tiny array (three or four mics much closer than λ),
which are Legendre polynomials in u = cos θ (EG-D1, EG-W4, EG-P7).

**Idea 1 (directivity).** N close mics at endfire reach D = N² (Uzkov, M19; hypercardioid
1 + 3 = 4, M18; odd numbers make a square, P94).
**Idea 2 (LA).** Gram–Schmidt on 1, u, u², … with the inner product "average over the
sphere" gives orthonormal patterns √(2n + 1)Pₙ(u) (EG-W4, EG-X3).

**Why 2 follows from 1, and back.** A tiny array can only make patterns that are polynomials
in u of degree N − 1, and the hat box makes "average over the sphere" equal to "average over u
uniform on [−1, 1]" (P63). That is exactly the inner product of the Gram–Schmidt exercise, so
the eigen-beams are the Legendre polynomials. In an orthonormal basis, the best |pattern(u₀)|²
for unit average is the sum of the basis patterns' squared heights at u₀ (Cauchy–Schwarz in
coordinates, weave 3). The heights at endfire are √(2n + 1), so D_max = 1 + 3 + 5 + … = N²
(computed 4.00, 9.00, 16.0, 25.0, 36.0, EG-M3). At broadside the odd polynomials are zero,
so only the even ones help: 1, 1, 2.25, 2.25, 3.52 for N = 1 … 6. This is why endfire beats
broadside on a small array, read off the polynomials. And the Gram–Schmidt step itself is a
visible correction: u² minus its projection on 1 is u² − ⅓, which moves the quadrupole's
silence from 90° to the magic angle 54.74° and makes it blind to the diffuse field's omni part
(EG-P4, EG-M5). The bare stencil cos²θ would not.

**What the viewer sees.** Gain bars and bill bars (EG-P7): one column per eigen-beam, its
little pattern on top. Four mics at endfire, kd = 0.3: gold bars rise 0.93, 2.93, 5.01, 7.02
and stack as L-shapes into a 4 × 4 square (D 15.9). Before the bars, the Gram–Schmidt step is
drawn on the pattern itself: cos²θ (a peanut) has ⅓ of an omni sphere poured out of it; its
nulls slide from 90° to 54.7° and a dim inverted girdle appears at the equator.
**Callback written beside it.** `v₂ = u² − ⟨u², 1⟩/⟨1, 1⟩ · 1 = u² − ⅓` (Gram–Schmidt from the
LA course), then `1 + 3 + 5 + 7 = 4²`.

**Spine.** S3 (cleverness reaches N², the square); S2 (D counts).

**Returns.**
- The grey bills return beside the gold: eigenvalue n is the n-th difference's power,
  ∝ (kd)^{2n} (three mics: 3, (2/3)(kd)², (kd)⁴/67.5, M24), which is the derivative's
  d/dt ↔ iω applied n times. Gain: the viewer sees each new layer of the square priced in
  6 dB per octave per order (grey 0.24, 20, 6900, 8.3 × 10⁶; WNG +5.5 → −1.4 → −19.5 →
  −45.2 dB), so "how much of the square can I afford" becomes a number. [HP]
- Broadside's zeroed odd columns. Gain: the viewer learns why a headband should listen along
  its length (endfire) for the same mic count, which they had no way to predict.

**Introduce first.** Weave 3 (Γ, Cauchy–Schwarz); the hat box (u uniform); "polynomial in u"
for a tiny array (Taylor of e^{ikxu}, one line, an ODE-course move).

---

## 5. The cardioid is a box (the integrator that undoes the subtraction)

**The one object.** The equalised two-mic click response: front minus delayed rear, then an
integrator, which leaves a rectangle of length τ(θ) = T + d cos θ/c (TW-P6, TW-M4). [HP]

**Idea 1 (directivity).** Delay-and-subtract on two dots 1 cm apart makes a cardioid at any
size (P90, M19, D21).
**Idea 2 (signals and ODEs).** (1 − e^{−iωτ})/(iω) = ∫₀^τ e^{−iωt} dt: dividing by iω is
integration, and what remains is the Fourier transform of a box of length τ.

**Why 2 follows from 1.** The difference of two clicks τ apart is a spike up and a spike down;
the integrator the pair needs anyway (its output rises with ω, M19) turns that pair into a
box. The pattern is then the box's area, which at audio pitches is just its length τ(θ):
full at the front, half at 90°, zero behind (checked against the exact form to 0.02 % at
200 Hz). Three things follow that the cardioid alone does not say. The box is at most 2d/c
= 58 µs long, far shorter than any audible period, so every pitch sees the same pattern (why
differential mics do not change with frequency). The box's first spectral zero, 1/τ_max =
c/2d, is the comb that breaks the top of the noise cliff (17.2 kHz for 1 cm, 14.3 kHz for
12 mm; P97). Second order is two boxes convolved, a trapezoid whose area is the product
(cT₁/d + cos θ)(cT₂/d + cos θ) (TW-K3), so cardioid² reads 1, ¼, 0 at 0°, 90°, 180°.

**What the viewer sees.** Two dots magnified, a click arriving from a direction that turns;
the front trace, the rear trace delayed and subtracted (spike up, spike down), then the
integrator fills between them into a glowing rectangle whose length breathes with the
direction while its area draws the heart beside it.
**Callback written beside it.** `∫₀^τ e^{−iωt} dt = (1 − e^{−iωτ}) / (iω)` and, for order 2,
`box ∗ box = trapezoid`.

**Spine.** S5, and S3 for the price.

**Returns.**
- The noise cliff (P97) returns as the integrator's own gain. Gain: the 6 dB-per-octave hiss
  lift is no longer a fact to remember; it is 1/ω, the integrator the viewer just watched
  (1 cm cardioid: −14.8 dB at 500 Hz, hiss +17.8 dB after EQ for two mics, R2).
- The comb at the top of the cliff returns as the box's first zero. Gain: the viewer can now
  predict where a wider pair breaks (2 cm: 8.6 kHz), which is the spacing trade for the
  headband in one number. [HP]

**Introduce first.** Two dots and a plane wave (P90); "a click is an impulse"; the integrator
as the inverse of iω (ODE callback: d/dt ↔ iω).

---

## 6. The sampling theorem, both ways: spacing makes ghosts, length counts directions

**The one object.** The pair (aperture, pattern): weights along the line and their transform
along u, the window |u| ≤ 1 lit (P36, P37, D10).

**Idea 1 (signals: sampling makes copies).** Mics every d sample the aperture, so the pattern
repeats in u with period λ/d; a copy enters the window when d ≥ λ/(1 + |sin θ₀|), and any
steering is safe only at d ≤ λ/2: grating lobes are aliasing (M13, D7, P37).
**Idea 2 (signals: a band-limited thing is fixed by its samples).** The aperture is L long, so
the pattern is band-limited in u, and the sampling theorem says it is fixed by samples λ/L
apart (Woodward, EG-W2). The window is 2 wide, so the array has 2L/λ independent directions,
which is broadside D ≈ 2L/λ (M17) and exactly the number of Γ's eigenvalues above half the
plateau (EG-M2, checked six cases).

**Why 2 follows from 1.** It is the same theorem with the roles of aperture and pattern
swapped, and the swap is forced by the transform pair the viewer already drew. The payoff is
where the two counts meet: N mics at λ/2 means N = 2Nd/λ = 2L/λ, so the mic count equals the
pattern's sample count, and that is why D = N there. Closer than λ/2 there are more mics than
the pattern has samples; the surplus N − 2L/λ mics can buy only modes outside the window,
which is superdirectivity. Headband (8 mics, L = 17.2 cm): 2L/λ = 1, 2, 4, 8 at 1, 2, 4, 8 kHz,
and the eigen-count matches (EG-C2): at 1 kHz seven of the eight mics are surplus. [HP]

**What the viewer sees.** P37's long u-axis with its endless row of lobes and the lit window.
First spacing grows: the row squeezes until lobe m = ±1 walks into the window (a wagon wheel
spins backwards in a corner). Then length grows: the lobes thin, and coins of width λ/L tile
the window (P68), counted. Last, the coins' count and the mic count are written side by side
as the pitch sweeps; they agree at the λ/2 pitch and part below it.
**Callback written beside it.** `f_s ≥ 2 f_max` beside `d ≤ λ/2`; then
`2B × T = 2BT samples` beside `2 × L/λ = 2L/λ directions`.

**Spine.** S2 (the count of half wavelengths); S3 (the surplus mics are the expensive ones).

**Returns.**
- The window (P37) returns as a ruler for counting. Gain: "about λ/L wide" becomes "about
  2L/λ beams fit", so D stops being a formula and becomes a count the viewer can do.
- The ears (D31, K7) return as a two-sample array: their ~18 cm spacing is λ/2 near 950 Hz,
  and timing goes ambiguous from about 760 Hz (where ITD reaches half a period, R3: say which
  condition). Gain: the head's switch to level cues is predicted from the course's Nyquist
  rule, a result the viewer could not have reached from hearing science alone. [HP]

**Introduce first.** The window of real directions (P37), the aperture's transform (D10, not
belaboured), "aliasing" as the wagon wheel.

---

## 7. Steering is the shift theorem, and a delay is a phase that grows with frequency

**The one object.** The phase ramp on the weights, wₙ = e^{−inβ}, the delay staircase (P78,
M10).

**Idea 1 (directivity).** The staircase steers the beam without moving anything (P78, D6).
**Idea 2 (signals).** The shift theorem: multiplying by e^{−inβ} slides the transform,
AF(ψ − β); and its time twin, x(t − τ) ↔ e^{−iωτ}X(ω): a true delay is a phase *proportional
to frequency*.

**Why 2 follows from 1.** Because the ramp is a shift in ψ (in u, not in θ), two consequences
follow from the first half of the theorem: the beam widens as 1/cos θ₀ (demo array: 12.8° to
about 25.6° at 60°) since the window's ticks crowd at its edges, and a grating lobe walks in
sooner from one side (60° needs d < 0.536λ). From the second half: a phase step set at one
frequency is a delay only at that frequency. For any other pitch it points elsewhere,
sin θ(f) = (f₀/f) sin θ₀ (set at 1 kHz for 30°: 2 kHz 14.5°, 4 kHz 7.2°, 500 Hz 90°; TW-M3).
White noise through phase steering fans into a rainbow; true delays fold it white (P80, K16).
For speech on a headband the fill time L sin θ₀/c (0.44 ms at endfire) times a several-kHz band
is not small, so it must steer with delays (TW-D2). [HP]

**What the viewer sees.** P37's row sliding through the window as the staircase tilts, the
beam on the polar plot swinging and fattening. Then the sound prism (P80): sixteen speakers,
white noise in, a fan of beams coloured by frequency under phase steering; switch to true
delays and the fan folds into one white beam. In the beam map (TW-P2) the same move stands a
hyperbola upright.
**Callback written beside it.** `x[n] e^{iω₀n} ↔ X(ω − ω₀)` beside `wₙ = e^{−inβ} ⇒
AF(ψ − β)`, then `x(t − τ) ↔ e^{−iωτ} X(ω)` with the ω in the exponent lit.

**Spine.** S4 (steering is a filter fact); feeds a headphone path's "steer by delays". [HP]

**Returns.**
- The window returns under steering. Gain: the viewer sees why steering costs width and
  invites ghosts sooner, which the staircase alone does not show.
- The rainbow returns as white light. Gain: the viewer learns a design rule they could not
  have predicted from narrowband pictures: steer wideband sound with time, not phase.

**Introduce first.** Phase delay (M1), the window (P37). The shift theorem is callback, stated
once without belabouring.

---

## 8. The cosine between two directions prices every null

**The one object.** The steering vectors a(θ) as a curve in Cᴺ, and the cosine of the angle
between the target's vector and any other (D16, HD-D1).

**Idea 1 (LA, the pattern).** Delay-and-sum's pattern is |cos ∠(a₀, a(θ))|: beam where the
vectors coincide, null where they are perpendicular (D16, HD-D1).
**Idea 2 (LA, Gram–Schmidt).** Placing a null on an interferer b while keeping the voice is a
projection: w ∝ a₀ minus its component along b, a fixed beam plus an adaptive part that lives
only in a₀⊥ (P107, HD-D4, HD-P4, the generalised sidelobe canceller).

**Why 2 follows from 1.** The projection removes the part of a₀ along b, and what it removes is
cos² of the angle between them, which is the pattern value at the interferer that idea 1 has
already drawn. So the null's cost in hiss is 1/(1 − |ρ|²), ρ read off the polar plot: free on
an existing null, exactly 3 dB on the half-power edge, unbounded inside the beam (N = 8, λ/2:
10° −0.7 dB, 5° −4.7 dB, 3° −8.7 dB; HD-M3). The viewer can price any null by looking at a
picture they already own. For two mics a₀⊥ is the line (1, −1), the difference pair, so the
hearing aid's one adaptive knob C_F − βC_B is this same construction in C² (HD-K2, P106). [HP]

**What the viewer sees.** Cᴺ cartooned as R³ (said once to be a shadow): the voice's vector
bright, the cleaner's vector b, the plane a₀⊥ shaded; w as a fixed arrow along a₀ plus an
adaptive arrow sliding in the plane until w ⊥ b. The polar plot below grows a null on the
cleaner; the voice meter never moves. Then the cleaner walks toward the voice, the adaptive
arrow grows, and the hiss meter climbs exactly as the polar plot's height at the cleaner rises.
**Callback written beside it.** `cos ∠(a, b) = |aᴴb| / (‖a‖ ‖b‖)` and the Gram–Schmidt step
`w = a₀ − (bᴴa₀ / bᴴb) b`, with `‖w‖² = ‖a₀‖² sin² ∠(a₀, b)`.

**Spine.** S3 (nulls are cheap outside the beam, D27); a headphone path's "silence the vacuum
cleaner". [HP]

**Returns.**
- The polar plot returns as a price list. Gain: every point of a curve the viewer already
  knows now answers "what would it cost to silence a talker there".
- The same cosine returns with the roles swapped, the beam sweeping and the talker fixed: the
  search map is the pattern mirrored, because |aᴴb| = |bᴴa| (CS-D2, CS-M2). Gain: the viewer
  learns how a device finds where to point, and that it can tell apart about as many talkers
  as beams fit, from a symmetry of the dot product they already know. [HP]

**Introduce first.** The complex dot product and its cosine (HD bridges 1–3); the polar plot
(P19).

---

## Real but smaller

- **Two mics are two coupled oscillators' normal modes.** The 2 × 2 matrix [[1, s], [s, 1]],
  s = sin kd/kd, has eigenvectors (1, 1) and (1, −1) for every s, as two equal coupled masses
  do; its eigenvalues 1 ± s are the diffuse noise each mode collects (EG-P16) and, by
  reciprocity, the power two speakers radiate in and out of step, P = 2P₀(1 ± s) (M28, P70,
  K14). Consequence: the difference mode is quiet to the room because it barely radiates
  (close antiphase 2P₀(kd)²/3), and the two modes swap at λ/2 (18 cm ears: 953 Hz). Say that
  the coupling here is shared sound, not a spring: the matrix has the same symmetry, the
  physics differs. Serves S5. [HP]
- **The headband ring is time-invariant in angle.** Rotating a ring of mics leaves its noise
  matrix unchanged, so its eigen-beams are the e^{imφ} pinwheels, for the same reason e^{iωt}
  is an eigenfunction of every time-invariant filter (EG-P10, HD-P3, SG-K2, X10). Consequence:
  each ±m pair can be turned to any azimuth at no cost, and the cheap count is about 2kR + 1
  (16 mics, R = 9 cm: at 500 Hz m = 0 and ±1 stand; at 1 kHz up to ±2). Needs one bridge
  ("rotation commutes with the matrix"). [HP]

## Left out (staples or not true enough)

- Beam width ≈ λ/L as the Fourier scaling rule (D10): a connection, used inside weaves 2 and 6;
  on its own it restates "big sources beam".
- Pattern multiplication = the convolution theorem (P48): the earcup cardioid × cross-head pair
  could kill the rear mirror of a front ghost, but no number in the map checks it (check before
  use).
- GCC-PHAT as whitening (TW-K4): two different objects with a similar move, an analogy.
- Schelkunoff's polynomial as a characteristic polynomial (TP-M1): the root-counting is real,
  but the z-transform and argument principle are beyond the viewer's courses.
- Chu's Q ≳ 1/(ka)³ as an oscillator's stored energy (W14, X24): needs the reactive part of the
  mutual impedance, which no lens computed.
- e^{ikx} in space as e^{rt} in time (M3): a bridge, not a weave.

## How they chain

- **Γ group: 3 → 4 → 1.** Weave 3 builds Γ and the Rayleigh quotient; weave 4 spends it on the
  square and prices each layer; weave 1 puts the same eigenvalues on a clock. Show the eigen
  bars once (in 4); weave 1 brings them back only as curvatures of the bowl.
- **Chain group: 2 → 7 → 6.** Weave 2 gives the pitch dial; weave 7 slides the pattern through
  the window; weave 6 counts what fits in it and ties into weave 3's D = N at λ/2 (the meeting
  of the two counts is the same fact as Γ = I, TP-K3), so a path that has both groups can
  cross there once instead of proving λ/2 twice.
- **Headphone thread:** 5 (the pair), 8 (the null), 7 (steer by delays), 1 (it learns).
