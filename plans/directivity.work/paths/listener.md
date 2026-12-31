# Paths C1–C7: from the listener's side, and unusual structures

Family: paths that open from the listener's side (the café, reciprocity, the head as an
array, the cocktail party) and paths with an unusual structure (told only in clicks; ending
on the price of superdirectivity; starting with the ending picture and rewinding; built
around one quiet showcase picture). The person's headphones appear where they help, but each
path explains directivity, not a product.

Conventions as in `map.md`: c = 343 m/s; the **demo array** is 8 elements at 17.15 cm
(λ/2 at 1 kHz, L = 1.37 m); the **headband** is 8 mics at 2.14 cm; head radius a = 8.75 cm;
two-mic levels use R2's convention (cardioid, 1 cm, hiss after EQ). Corrections respected
throughout: walk-round nulls are rendered for a far-field (virtual) listener or called
"almost silent" (TP-P2, TP-M7); the head gives almost no forward beam on its own but keeps a
head-worn ring's channels alive (SG-D6, `headphones.md` §1); an ear-to-ear line is
front/back blind (cone of confusion, P112, HD-P10); sphere-model ILD is at most 11–13 dB;
the ITD "flip" is listener-dependent and needs headphones; no "ears' grating lobe heard as a
pitch" (weaves, K7 note); click smears are only audible from long, wide arrays; nulls on a
near talker or interferer are limited to about 1/(2kr).

---

## C1. The café row (derivation)

**A:** your phone cannot hear your friend across a loud café, though you can → **B:** a
beam dims the room by D, and √D is how much farther you can stand (P74, P108, K13).

Record your friend in a loud café on your phone and play it back: the room drowns them,
though you followed every word, so can a few microphones listen in one direction? The path
starts with one mic (P1 in reverse: sound from everywhere lands alike) and builds the wave it
needs: the oscillator's cos ωt copied outward at c, wavelength, and the phase delay of a longer
path (M1). With two mics, a voice from the side reaches one of them late by d sin θ/c, a dot
product of position with direction (P7). Eight mics come as eight tapes on a mixing desk
(P75): slide each tape by its delay and the friend's clap stacks into one spike of 8, while
the babble, still staggered, adds only like a random walk of √8, which gives the first
number, 9 dB for eight mics (D29). Going complex is earned here (TASTE): each mic's tone is a
turning arrow, and the output for a friend walking round the row is the chain of arrows
(P14), whose chord draws the polar plot (P19) and closes into a polygon at sin θ = λ/L. The
ending averages the chain's power over the whole sphere of directions with Archimedes' hat box
and darts (P63, K2): D = N at λ/2. Read as listening, D is the factor by which the room's
babble dims (P74), so you could stand √D farther away (P108). A last turn shrinks the demo
array eight times into the headband and the beam blooms back into a blob: an honest close,
and the question the other paths answer.

- **Spine.** A row of mics listens in one direction by delaying each mic so that one
  wavefront lines up: that voice adds as N, the room as √N. How narrow the direction is
  depends only on the row's length in wavelengths (first silence where the edge-to-edge
  delay is one period). D, peak over average, is how much of a diffuse room the beam dims,
  and √D is how much farther you can stand.
- **Central picture.** P75 (delay-and-sum on sliding tapes), turning into P14 (the chain)
  once the voice goes complex.
- **Weaves and returns.**
  - Senses 1, "the tone is the chain, spinning". The chain spins rigidly and its shadow is
    the pressure at the mic. *Adds:* why a complex number is what the ear (or mic) receives,
    and that a closed polygon is silent at every instant. Render the walk for a far-field
    virtual talker and say so: the 1.37 m row's far field starts near 11 m at 1 kHz.
  - Senses 1's return, random phases. N independent noises against N copies in step: +3 dB
    against +6 dB per doubling (8: +9 against +18 dB). *Adds:* off the beam the sum is not
    silence but √N, so the 9 dB is heard as a loudness ratio.
  - Fields 1, darts on the hat box. The running mean of the squared chord settles at 8.000.
    *Adds:* D = N exactly, with the random walk made exact by geometry.
  - Courses 2, one chain with two dials. The friend's neighbour at 30° is not silenced but
    dulled; the off-axis row is a moving average. *Adds:* a side talker loses consonants
    first (headband corner 1.79 kHz at 30°, TW-M1).
  - Scales 3, shrink the demo array eight times. *Adds:* the headband at 1 kHz is the demo
    array at 125 Hz (D 8 → 1.29), so the honest ending needs no new math.
- **Bridges.** Wave from the oscillator (M1), wavelength, phase delay ("one wavelength of
  extra path is one turn"), superposition, far field as parallel rays (M4), Euler and
  cos ωt = (e^{iωt} + e^{−iωt})/2 before going complex, intensity ∝ |p|², dB (one phrase),
  solid angle and the hat box (ten seconds of picture), "a random walk of N unit steps ends
  about √N away" (from their probability sense, shown with P28).
- **Equations, in order.** p = A cos ω(t − r/c), λ = c/f; Δ = d sin θ (= x·û), phase kΔ;
  S = Σ e^{−inψ} = sin(Nψ/2)/sin(ψ/2) (chord of the circumscribed circle, P15, beside the
  geometric series); sin θ₁ = λ/L; ⟨|S|²⟩ = N off the beam; D = 4π I_max/∮I dΩ = N²/N = N;
  DI = 10 log D (8: 9.0 dB); r_c ∝ √D (50 m³, 0.5 s room: 0.57 m omni, 1.14 m at D = 4).
- **Headphone thread.** Light, at the end: the café test numbers (H21) and the headband's
  honest D (1.29 at 1 kHz, 8 at 8 kHz; a 30° beam at 1 kHz needs 58 cm, TW-P7).

---

## C2. The beam run backwards (derivation)

**A:** cup your hand behind your ear: why does it help a whistle more than a hum, and is a
speaking trumpet an ear trumpet played backwards? → **B:** a superdirective microphone's
bill is a loudspeaker that cannot speak (EG-P9, K14, fields weave 4).

The path opens on a prediction (Q8, Q71): is a speaker's pattern the same as the pattern of
a microphone of the same shape? It answers in time before any formula: eight mics hear a
click from 30° as a staggered rhythm and the listener lines it up with delays (P75); then the
film runs backwards (P82), the mics become speakers sending the same clicks with the delays
reversed, and the wavefronts converge on the spot where the talker stood, N clicks meeting as
one (TW-E3). One stated line, G(x, y) = G(y, x), turns every sending picture in the video into
a listening picture, so from then on the ripple tank (`ac.Interference`) is the one stage for
both acts. The budget comes next: as a speaker the beam borrows energy from other directions
(P62), as a mic its average is how much room it hears (P74), and both are one average of
|pattern|², which the hat box turns into the matrix Γ with sinc entries (P63, M22). Two
pulsating spheres pushed together show Γ's transmit face (P70): in step they radiate
2P₀(1 + sinc kd), in antiphase 2P₀(1 − sinc kd), which is exactly the diffuse noise that the
sum and the difference of two mics collect. The climax drives a row of 8 speakers in its
eigen-patterns at equal drive (EG-P9). Mode 0 leaves for the far ring, while mode 5 boils in a
near halo and the far ring stays dark (far power 3.93 against 4.6 × 10⁻⁵). The film then runs
backwards once more: the halo collapses into the mics, and they hear only their hiss (EG-T7).

- **Spine.** Listening is sending run backwards: the delays that make a row of mics hear one
  direction make the same row, as speakers, shout into it. So costs come in pairs: one
  number, wᴴΓw, is both the sound a weighting sends away and the room it hears. A beam that
  a speaker array cannot send, because it stays home as near field, is one that a mic array
  can only hear as its own hiss.
- **Central picture.** P82 (reciprocity, the film run backwards) on the ripple tank, ending
  in EG-P9 (radiation modes: sound that stays home).
- **Weaves and returns.**
  - Fields 4, "the cliff mode stays home". This is the destination. *Adds:* the
    microphone's bill (1/eigenvalue) is explained by a speaker's failure to radiate. Use
    K14 only in the reconciled form: unit ±1 strengths give 2P₀(1 − sinc kd) ≈ P₀(kd)²/3.
  - Senses 6, one number with two sounds. A café through the headband's eigen-beams (mode 0
    full, mode 3 only sizzle), then the same weights on a 1.7 m speaker row at 200 Hz.
    *Adds:* the eigenvalue heard twice. Say "falls away much faster in the first step, then
    stays far below", not "gone a step later" (the weave's correction), and render on a
    circle, because odd modes are silent on broadside.
  - Senses 7's return, the click run backwards. *Adds:* a beam is a meeting in time.
  - Courses, "two mics are two coupled oscillators' normal modes" (real but smaller). Γ for
    two mics has eigenvectors (1, 1) and (1, −1) at every spacing (say that the coupling is
    shared sound, not a spring). *Adds:* the smallest cliff, and, through EG-P16, the
    earcups' swap at 953 Hz, where the difference starts collecting more room than the sum.
  - Fields 4's return [HP]. The headphone's own speakers are driven in a cliff mode: loud at
    the ear, dark across the room (EG-X4). *Adds:* the outcome the viewer cannot predict,
    that the eigenvalue which ruins a mic is a privacy feature for a speaker close to the
    listener.
- **Bridges.** Wave, wavelength, phase delay, superposition, far field, 1/r and dB; an impulse
  (the click first, then the name); time reversal ("run the film backwards; the air obeys
  the same law", one sentence); reciprocity stated with its proof left out (say so); solid
  angle and the hat box; the sinc as the sphere average of one cross term, an exponential
  integral from their ODE course; eigenvectors of a symmetric matrix and "the eigenvalues sum
  to the trace" (on their list).
- **Equations, in order.** τₙ = xₙ sin θ/c; G(x, y) = G(y, x); D = 4π I_max/∮I dΩ;
  ½∫₋₁¹ e^{ikdu} du = sin kd/kd; P = 2P₀(1 ± sin kd/kd); Γ_mn = sin(k d_mn)/(k d_mn);
  P_far = wᴴΓw (sent per unit drive) = diffuse power heard per unit hiss; WNG ∝ 1/λᵢ for
  eigen-beam i.
- **Headphone thread.** Yes. A headband can be designed as loudspeakers (D8). The earcups'
  sum/difference swap. The coda turns the same eigenvalue into leakage control from the
  cups' own drivers.

---

## C3. Rewind: the second head (narrative)

**A:** the ending picture first, a person in a café wearing a ring of mics, who turns their
head while one voice steps forward (E7, SG-P7), held in silence → **B:** the same picture
again, now every part readable: two ears, a baffle, cones, and a ring the head keeps alive
(D43, SG-E1).

The path opens on its own last picture and lets it run as a showcase: the café field glows,
the person turns, one voice comes forward, and nothing is explained. Then it rewinds,
literally: the beam dissolves into the ring's channels, the ring lifts off into a bare head in
a plane wave (P110), the head fades and leaves two ear points in free air, one point goes, and
a single dot sits in the café knowing nothing. Played forward again, each stage earns one
result. Two points hear a delay d sin θ/c, which is Young's fringe spun about the ear axis into
a cone (P112). Front 30° and back 150° land on the same point (HD-P10), and a 10° head turn
un-glues them (261 µs splits into 176 against 342 µs, scales weave 7). The head arrives as a
rigid ball: waves wrap round it like water round a post until ka ≈ 1 (624 Hz), and then a
shadow forms, so timing and level share the work in a ratio fixed by geometry (senses
weave 5). Last, a ring of mics settles onto the head, and its channels light every ~624 Hz
(SG-D7) without ever going deaf, where an open wire ring blacks out (SG-P8). The opening
picture returns with its numbers spoken: the head alone gives left/right but no forward beam,
and the ring and cups buy the rest.

- **Spine.** Your two ears are a two-element array: their timing tells left from right up to
  about 760 Hz, and above about 624 Hz the head's shadow takes over, both set by the head's
  size in wavelengths. Two points on one axis cannot tell the directions on a cone apart; a
  head turn (or a third axis) un-glues them. The head is not in a head-worn array's way: as a
  rigid baffle it keeps every listening channel alive, one new order about every 624 Hz.
- **Central picture.** P110 (the head in a plane wave), grown at the end into SG-P8/SG-P10
  (solid head against open sphere; the tiled sky dividing).
- **Weaves and returns.**
  - Senses 5, "the head hands timing to level at one pitch". *Adds:* the 1.22 ratio
    (762 Hz against 624 Hz) for any spherical head. Heard on headphones with the honest
    wording "you may hear it jump, or just blur", and sphere ILD quoted as at most 11–13 dB.
  - Senses 5's return, picket fence into spike (TW-P9). *Adds:* why speech is never
    ambiguous where a tone is; bandwidth removes the ghost.
  - Scales 7, "the turning head un-glues front from back". *Adds:* motion as a new
    coordinate, the same job a third mic would do (P113).
  - Scales 6, "the shadow and the channels are one scattering". *Adds:* the shadow met as an
    obstacle is what keeps the ring's channels alive. 624 Hz returns twice more.
  - The opening picture returns at the end. *Adds:* the showcase is now a ledger. The
    sphere-model ceilings for two mics per cup are about 7–9 dB DI from 500 Hz to 4 kHz
    (ideal, `headphones.md` §2). The ring mirrors up and down (SG-P7).
- **Bridges.** Wave, wavelength, phase delay, plane wave and far field; Young's two-source
  fringe, reversed as two receivers; "size in wavelengths", ka, in one phrase; a wave bends
  round an obstacle of about its own size (ten seconds of picture); level differences in dB;
  the phase round a ring as one period of a cosine, whose Fourier bars are what the Bessel
  functions are named for (SG-P6, named and not derived; say so); spherical harmonics as
  "Fourier on the circle, then on the sphere", shown as lanterns.
- **Equations, in order** (key results only). ITD = (a/c)(θ + sin θ), 656 µs at 90°;
  timing wraps where ITD exceeds half a period, f ≈ 1/(2·ITD) ≈ 760 Hz (condition stated,
  R3); ka = 1 ↔ 624 Hz; phase round a ring kR cos(φ − θ_s); usable orders ≈ ka, so
  D ≲ (ka + 1)² and tiles 1, 4, 9, 16, 25.
- **Headphone thread.** Central and honest. A headphone is a second, steerable head. The
  head gives free left/right but about 0 dB toward the front. Front/back needs a front/back
  offset, a head turn or an IMU-held look.

---

## C4. Who is talking? Finding and listening are one dot product (derivation)

**A:** eight people talk at a party; point an ear in every direction and keep the loudest
(CS-Q4) → **B:** the party played as an algorithm, search, then beam, then null, with a
budget of N dimensions spent one per null (CS-E2, HD-E2).

The path opens on brute force: a beam sweeps a party, and a soft tone swells at each talker
(CS-H6). Before the beam can be explained, a direction has to become something an array can
hold: N phase clocks under a passing wavefront (P26) leave their dials and become the N
coordinates of one point, a(θ) in Cᴺ (HD-T1). The complex dot product gets its reason (the
conjugate makes a vector dotted with itself its length squared), listening is then wᴴx, and
the beam pattern is the cosine of the angle between the target's vector and every other
(D16). The picture that carries the path is CS-P3: first the beam is fixed and a talker walks
round, then the roles swap, and the same curve redraws itself mirrored, because
|a(θ)ᴴa_s| = |a_sᴴa(θ)|. The peak is found by an argmax, two talkers inside one beam blur
into one peak, and a quiet talker hidden under a loud one's sidelobe surfaces only after a
null is placed on the loud one (deflation). The null itself is Gram–Schmidt: a fixed arrow
along the voice plus an adaptive arrow confined to the voice's perpendicular plane (HD-P4) can
never touch the voice. Its price in hiss, 1/(1 − |ρ|²), is read off the pattern already
drawn: free at 30°, 0.7 dB at 10°, 4.7 dB at 5°, 8.7 dB at 3° (N = 8 at λ/2). Collapsed to two
mics, the plane becomes the line (1, −1), and the hearing aid's one knob β is that arrow
(HD-P12, P106).

- **Spine.** To an array, a direction is a vector of N phases, and listening is a dot product
  with it, so the beam pattern is the cosine between two directions. Because the dot product
  is symmetric, finding a talker is the same curve read the other way: the search map is the
  beam pattern mirrored, and an array can tell apart about as many talkers as beams fit. A
  null is a projection: free where the pattern is already dark, ruinous inside the beam, and
  each one spends one microphone.
- **Central picture.** CS-P3 (the search map, the beam pattern mirrored), with HD-P4's
  cartoon of Cᴺ beside it for the nulls.
- **Weaves and returns.**
  - Courses 8 and fields 8, "the cosine between two directions prices every null" and "the
    canceller that cannot touch the voice". *Adds:* the polar plot becomes a price list.
  - Courses 8's return, the cosine with roles swapped. *Adds:* the search map is the
    pattern mirrored (CS-D2), so resolution is beamwidth. The headband separates 1, 2 and 4
    talkers within ±30° at 2, 4 and 8 kHz (EG-P14).
  - Fields 8's returns. (1) More interferers, each taking a dimension: mean WNG 8, 7, 5.9,
    5.0 (HD-P5). *Adds:* an 8-mic headband can silence a few loud neighbours and still
    average the café, not seven. (2) The target's own wall echo (TW-P13). *Adds:* the
    canceller's blind spot is the target's echo, so it learns only while the target is
    silent, from about 2N snapshots (40 snapshots, 53 ms, CS-P9).
  - Fields 7, the ears' picket fence. Two earcups find a talker by cross-correlation: a tone
    is a fence, and whitened speech is one spike (rival 0.06, about 8° at broadside, 18 cm).
    *Adds:* "find in time, listen in frequency" (TW-D4), the device's search step in its
    cheapest form.
- **Bridges.** Wave, phase delay and far field (shortly, from M1–M4); a direction as a list of
  phases (P26); the complex dot product with its reason, and its cosine (HD bridges 1–2);
  "every 3-D drawing of Cᴺ is a shadow" (said once); argmax in one phrase; Gram–Schmidt
  (callback); a reverberant echo as a delayed copy of the voice.
- **Equations, in order.** a(θ)ₙ = e^{ikxₙ sin θ}; y = wᴴx; cos ∠(a, b) = |aᴴb|/(‖a‖‖b‖);
  P(θ) = |a(θ)ᴴa_s|² = |a_sᴴa(θ)|²; w = a₀ − (bᴴa₀/bᴴb) b; ‖w‖² = ‖a₀‖² sin²∠(a₀, b), so the
  hiss rises as 1/(1 − |ρ|²); mean WNG = N − K; for two mics y = C_F − βC_B.
- **Headphone thread.** Yes, as the device's loop. It ends on honest numbers: a few dB
  against babble below about 1.5 kHz on a headband (H19). A null on one far, loud
  interferer can buy much more, but only in an anechoic, far setting; at 0.5 m it is limited
  to about −12 dB at 200 Hz (TP-M7). Say so.

---

## C5. Only clicks (derivation)

**A:** clap once in front of a row of eight microphones and walk round it: what rhythm does
the row record? (Q40, TW-Q12) → **B:** a tone has a pattern, a voice has a film: the bowtie
holds every polar plot, and the headphone is a box below 2 kHz and a shrinking bowtie above
(TW-E1).

The whole path stays in time, using frequency only as each row's spectrum, which the viewer
already owns. A clap is a single sharp strike (mathematicians call it an impulse); one mic
hears it at distance/c, and eight mics hear it all at once from straight ahead but from 30° as
a staircase of clicks spaced d sin θ/c. Stacking the rows for every angle draws a fan of
straight lines through one point (TW-P1), and for a continuous row a bowtie: off the axis the
array plays its own shape back in time, and delaying each tape (P75) rotates the fan about a
new pivot, which is steering. Energy comes next: copies that do not overlap cannot cancel, so
off the axis the eight clicks of height 1/8 carry 8·(1/8)² = 1/8, a click has no silences, and
the budget D ≈ N appears with no interference at all (TW-W3). Only then does a tone come in, as
the special case where the copies overlap; its silences sit where the smear L sin θ/c is
exactly one period, so sin θ = λ/L (D12, M40). A band slider widens the tone back into a
click, and the nulls fill into a flat plateau at −9.0 dB = 1/N (TW-P3). Last, the row shrinks
to two mics 1 cm apart: delay, subtract and integrate, and the click becomes a box whose length
draws a heart (TW-P6). The box is shorter than any audible period, so the shape holds at every
pitch, while its tiny area is the bill.

- **Spine.** Off the axis an array plays its own shape back as a rhythm of clicks spread over
  L sin θ/c, so a direction is a filter. Copies that do not overlap cannot cancel: a click
  has no silences, and its off-axis energy is 1/N, the budget D = N seen directly. A pure
  tone is the case where copies overlap; a beam exists only where the smear is shorter than
  one period. Two tiny mics turn a click into a box whose length is the pattern: the shape is
  free at every pitch, and the loudness is billed.
- **Central picture.** TW-P1 (the angle × time image, the fan of lines and the bowtie),
  returning as TW-P3 (the pin on the plateau) and closing as TW-E1 (the bowtie and the bar).
- **Weaves and returns.**
  - Senses 7, "the click that cannot be silenced". *Adds:* the surprise the viewer will
    predict wrong, that there is no null for a drum hit. Heard only with a long, wide array:
    16 elements at 0.5 m give, at 90°, clicks 1.46 ms apart over 22 ms, a buzz near 690 Hz.
    The demo array gives only a tinted click (TW-H1 doubt). Claim "never silent", not
    "equally loud".
  - Senses 7's return, the ghost sphere (P62) rising out of the plateau. *Adds:* why the
    average cannot change, without any integral.
  - Courses 2, one chain with two dials. Each row of the bowtie is the N-tap moving
    average, and its spectrum is the chain's chord. *Adds:* off-axis sound is duller, not
    only quieter (headband corners 1.79, 1.03, 0.89 kHz at 30°, 60°, 90°; TW-P8).
  - Fields 5, courses 5 and scales 5, "the cardioid is a box". *Adds:* why a differential
    mic's shape does not change with pitch (box ≤ 58 µs, first zero 17.15 kHz) and why its
    price is per order. Box ∗ box is a trapezoid, cardioid² reads 1, ¼, 0 (TW-K3), and
    Pascal's signs 1, −2, 1 appear before integration.
  - Fields 5's second return, the box beside the smear at the same angles. *Adds:* a
    differential pair rejects without colouring and a big array rejects by colouring, which
    is the headphone's split, differential below ~2 kHz and delay-and-sum above (TW-D3).
  - An optional beat on the headband, phase knobs against true delays: a click that phase
    knobs cannot re-stack (TW-P4). The peak falls to 0.28, and speech keeps only 1.1–2.9 kHz.
    *Adds:* steering wide sound needs time, not phase. Use speech, which is surely audible,
    rather than the click alone (TW-H3 doubt).
- **Bridges.** Wave and speed of sound (arrival = distance/c); far field as a plane wavefront;
  the impulse, thing first; the dot product x·û as an arrival time; the moving average as a
  filter (callback); energy as the sum of squares (Parseval, callback); "dividing by iω is
  integrating" (ODE callback d/dt ↔ iω); dB; solid angle in one phrase (for "average over all
  directions").
- **Equations, in order.** tₙ = xₙ sin θ/c; h_θ(t) = (1/N) Σ δ(t − xₙ sin θ/c); off-axis
  energy N·(1/N)² = 1/N, so D ≈ N; H(θ, f) = (1/N) Σ e^{−i2πf xₙ sin θ/c} depends only on
  f·sin θ (TW one fact); smear L sin θ/c < 1/f ⇔ sin θ < λ/L; corner f_c ≈ 0.443c/(L sin θ);
  (1 − e^{−iωτ})/(iω) = ∫₀^τ e^{−iωt} dt with τ(θ) = T + d cos θ/c; area(box ∗ box) =
  τ₁τ₂.
- **Headphone thread.** Yes, as the ending. The design in one picture is a box below ~2 kHz,
  a shrinking bowtie above, ghosts held off by the 2.14 cm spacing, and true delays because
  the fill time (0.44 ms at endfire) is not short against speech.

---

## C6. Why your phone is not a spy mic (derivation; ends on the price)

**A:** your phone has two or three mics a centimetre apart, and Uzkov (1946) says N tiny mics
can reach D = N², so why is it not a perfect spy mic? (Q78) → **B:** the square is built
1 + 3 + 5 + 7, and each layer's bill is heard as hiss, read as lost bits and timed in hours
(EG-E2, EG-H2, scales weave 2).

The path opens at the smallest scale and stays there: two omni dots 1 cm apart hear almost
the same wave, so their sum is one louder omni while their difference grows a figure-8 (P91,
"why does minus do what plus cannot?"). Delay the rear and subtract, and the two-arrow hinge
draws a heart at any size (P90); but the hinge opens only by kd, so the voice is nearly
cancelled too. Equalised flat, the voice is full again and a hiss arrives that subtraction
cannot touch: +11.8 dB at 1 kHz, +17.8 at 500 Hz, +23.8 at 250 Hz for a 1 cm cardioid (senses
weave 3). The scatter of the two mics' samples says why (fields weave 6): the room is a thin
diagonal ellipse and the hiss a round blob, and subtraction projects both onto the
anti-diagonal, where voice and room shrink together (a fixed ratio of 3) and the hiss does
not. A third mic brings the quadrupole: Gram–Schmidt on 1, u, u² pours a third of an omni out
of cos²θ and moves its silences to the magic angle 54.7° (EG-P4, courses weave 4). These
patterns are the eigenvectors of the room's noise matrix, each one (kd)² quieter than the last
(P103). On the stage of gold and grey bars (EG-P7), four close mics at endfire add 0.93, 2.93,
5.01, 7.02 to D, which stack into a 4 × 4 square (D 15.9), while their bills run 0.24, 20,
6900, 8.3 × 10⁶ and WNG falls +5.5 → −1.4 → −19.5 → −45.2 dB. The path ends on the price three
ways: the hiss heard arriving when the cliff beam switches on, the 7.5 bits of a 16-bit
converter that −45 dB eats (one bit per 6.02 dB, CS-Q12), and a learner that would need about
76 minutes to find the last layer.

- **Spine.** Two close mics hear direction by subtraction, and the shape of the pattern is
  free at any size. The room's diffuse noise has shapes of its own, and the multipoles, the
  differential mics, are its eigenvectors, each order (kd)² quieter than the last. Adding
  orders builds directivity as 1 + 3 + 5 + … = N², but each layer divides by its
  eigenvalue, so the bill in hiss, and in time to learn, grows by orders of magnitude.
- **Central picture.** EG-P7 (gain bars and bill bars), entered through P90 (two dots, one
  heart) and P99 (the ellipse and the subtraction).
- **Weaves and returns.**
  - Senses 3, "two dots, one heart, and the hiss it costs". *Adds:* the hiss is the one
    thing in the picture that is not a copy of the wave.
  - Senses 3's return, the near talker behind (TP-M7). A voice 0.5 m behind returns at
    about −12 dB at 200 Hz (1/(2kr)). *Adds:* the heart's notch is perfect only for a far
    talker.
  - Fields 6, the cloud of samples. *Adds:* directivity and its bill are one projection of
    one cloud: Var(X − Y) = 2σ²(1 − ρ).
  - Fields 6's return [HP], the two-ear swap. At 18 cm and 1.4 kHz the difference collects
    more room than the sum (1.22 against 0.78). *Adds:* spacing in wavelengths decides
    whether minus helps at all.
  - Courses 4, Gram–Schmidt builds the square. *Adds:* N² read off Legendre heights √(2n + 1).
  - Courses 4's returns. (1) The grey bills, ∝ (kd)^{2n}. *Adds:* "how much of the square
    can I afford" becomes a number. (2) Broadside's zeroed odd columns. *Adds:* a small
    array should listen along its length (endfire), the headphone rule "line the mics up
    along the look".
  - Senses 6's return, climbing the staircase (EG-H2). *Adds:* superdirectivity defined by
    ear, the cliff heard as the instant the hiss comes.
  - Scales 2, the bowl that learns, as the last return. Four close mics at kd = 0.3 have
    eigenvalues 3.85, 0.145, 7.2 × 10⁻⁴, 8.4 × 10⁻⁷: if mode 1 settles in 1 ms, mode 2
    takes ~27 ms, mode 3 ~5 s and mode 4 ~76 min. *Adds:* the costly beams are also the slow
    ones, and hiss tilts the floor so the learner stops at the loaded answer. Diagonal
    loading is found, not imposed.
- **Bridges.** Wave, phase delay and kd as "the spacing in turns of phase"; Euler before the
  hinge; the impulse is not needed. A scatter plot, variance and correlation ρ ("how much two
  signals move together"). The diffuse field (sound from every direction at once) and the
  hat box for the sinc (or the ten-second derivation fields weave 6 asks for). The Rayleigh
  quotient (callback: maximise xᴴAx/xᴴBx). Gram–Schmidt and orthogonal polynomials on
  [−1, 1] (callback). "A polynomial in u" for a tiny array (Taylor of e^{ikxu}, one line).
  Gradient descent as dw/dt = −∇J (ODE callback). One bit = 6.02 dB (one phrase).
- **Equations, in order.** Y = 1 − e^{−iω(T + d cos θ/c)} ≈ kd(cT/d + cos θ); D = 3 for the
  cardioid, 4 for the hypercardioid (⟨u²⟩ = 1/3); Var(X − Y) = 2σ²(1 − ρ), ρ = sin kd/kd;
  D = |wᴴa₀|²/(wᴴΓw); eigenvalues 3, (2/3)(kd)², (kd)⁴/67.5 with eigenvectors (1,1,1),
  (−1,0,1), (1,−2,1) + correction; v₂ = u² − ⅓; D_max = Σ|qᵢ(u₀)|² = 1 + 3 + 5 + 7 = 16;
  hiss Σ|qᵢ(u₀)|²/λᵢ; w(t) = w* + Σ cᵢe^{−ηλᵢt}vᵢ beside x′ = Ax.
- **Headphone thread.** Yes. It is the per-cup pair's physics: 2 cm buys back 6 dB of the
  1 cm cost, there is the ≈ 6 dB hypercardioid ceiling per cup, and the design is endfire.
  The ending is the reason real devices stop near the cardioid.

---

## C7. The room's skeleton (narrative; one quiet showcase picture)

**A:** at one steady tone, how many places in your living room are perfectly silent right
now? (TP-Q13) → **B:** the room's skeleton, a café's sound field in phase colour threaded
with pinwheels of exact silence, and a listening beam passing between them toward one voice
(TP-E5).

The whole path lives on one stage, a sound field drawn in domain colouring with hue as phase
and brightness as loudness (the prism look, where the full wheel carries meaning); sources are
added and the camera rides it, and nothing else is cut in. One speaker paints rings whose
colour turns once per wavelength and dims as 1/r (P1), which is where waves, phase and going
complex are introduced. Two speakers paint the fan of dark rivers (P2), but a meter riding a
river's floor never reaches black, sinking −23, −32, −42, −52 dB at 3, 10, 30, 100 wavelengths
(TP-P2), because equal loudness needs equal distance and at equal distance the two are in
step. A third speaker fades in and, near 0.865λ spacing, the floor touches zero and opens into
two pinwheels turning in opposite senses (TP-P1, TP-T1): an exact silence, born only in pairs.
More speakers in a row and a long camera pull-back turn the field into one bright spear between
dark cones (P8), and the chain inset (P14) says why: in one direction every arrow agrees, and
the dark cones are silences that exist only at infinity, falling 12 dB per doubling of
distance against 6 dB everywhere else (TP-D1, TP-H1). The balloon of fixed volume (P62) gives
the budget, D = N at λ/2, as a key result on screen. Then the walls come in: a room's
reverberation is many plane waves at random, and the stage fills with speckle whose dark grains
are pinwheels, about π per square wavelength, 27 per m² at 1 kHz (TP-P11). Last, a listening
beam threads this lattice toward one voice, rejecting the room by weighting directions, not by
finding quiet places.

- **Spine.** A perfect silence in a sound field is a point where every phase meets, and it
  comes and goes only in pairs that turn opposite ways. A beam is the one direction in which
  every source agrees; the dark directions beside it are silences that exist only at
  infinity. A room is threaded with such points, about π per square wavelength, and a
  listening beam rejects the room by how it weights directions, not by finding the quiet.
- **Central picture.** TP-P11 (the room's skeleton), grown on one domain-colouring stage from
  P1, P2 → TP-P2 → TP-P1.
- **Weaves and returns.**
  - Scales 1, "the pair already decides where the crowd can beam". Two speakers' bright
    fringes are where eight at the same spacing beam (1 m at 1 kHz: 0°, ±20.1°, ±43.3°).
    *Adds:* the viewer predicts the row's beams from the pair they already watched, and
    grating lobes need no new idea.
  - Senses 1, "the tone is the chain, spinning". A closed polygon spins as a point, so the
    shadow is flat. *Adds:* why the far-field null is silent at every instant, with the
    stated caveat that this holds only at infinity (TP note on P20).
  - Senses 1's return, random phases. *Adds:* the room's speckle is the random-phase chain;
    off the beam ≈ √N, and its darkest grains are exact zeros, not dips (TP-K2).
  - The far field, returning at the end as a listener. *Adds:* "silence in a direction" is a
    statement about infinity, so a near talker behind a null is never cancelled past about
    1/(2kr) (TP-W8).
- **Bridges.** Wave from the oscillator, wavelength, 1/r; phase as hue (Euler on the colour
  wheel, so going complex is earned at the first frame); superposition; dB in one phrase; far
  field as a limit ("walk away for ever"); winding, "walk round it and the colour goes round
  once" (one sentence); a diffuse field as many plane waves from random directions; speckle.
- **Equations, in order** (key results only). P = (A/r)e^{−ikr} (hue = phase);
  |1 + e^{iψ}| = 2|cos ψ/2|, with the finite-distance depth ≈ λ/(4R); sin θ₁ = λ/L;
  D = N at λ/2; density of silent points = π/λ² (27 per m² at 1 kHz, about 1 per m² at
  200 Hz).
- **Headphone thread.** Touches it once, at the close, with two rules from pictures already
  seen (TP-E4): a near talker is never nulled past about 1/(2kr), and nulling mics should not
  sit on one line (a line's null fills in under mismatch; off the line it only moves,
  TP-P9). TP-H6, ears drifting across a pinwheel, is unverified perceptually: render and
  listen before scripting.

---

## How the seven differ

| Path | Opening | Central picture | Destination | Kind | Headphones |
| --- | --- | --- | --- | --- | --- |
| C1 | phone in a café (Q93) | P75 → P14 | D dims the room; stand √D farther (P74, P108) | derivation | light, at the end |
| C2 | cupped hand, ear trumpet (Q8, Q71) | P82 → EG-P9 | a superdirective mic is a speaker that cannot speak | derivation | yes (leakage coda) |
| C3 | the ending picture, then rewind (E7) | P110 → SG-P8/P10 | the same picture, read: a second head | narrative | central |
| C4 | brute-force search at a party (CS-Q4) | CS-P3 | find, beam, null; one dot product, N dimensions | derivation | yes (the loop) |
| C5 | a clap at a row of mics (Q40) | TW-P1 | a voice has a film; box below 2 kHz, bowtie above | derivation | yes (ending) |
| C6 | why your phone is no spy mic (Q78) | EG-P7 | the price: 1 + 3 + 5 + 7 and its bills in hiss, bits and time | derivation | yes |
| C7 | silent points in your room (TP-Q13) | TP-P11 | the room's skeleton; silence lives only at points and at infinity | narrative | once, at the close |
