# Weaves across senses (directivity)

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
