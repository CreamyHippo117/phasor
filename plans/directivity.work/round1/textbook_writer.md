# Round 1: textbook writer (craft lens)

Lens: which equations, derivations and worked numbers carry directivity; which results the
viewer already owns that it secretly is (geometric series, DFT, shift theorem, Parseval,
Cauchy-Schwarz, Rayleigh quotient, Nyquist, finite differences); which bridges a viewer
who has just finished ODEs, linear algebra and Fourier needs, each built from something on
their list. Every number below was computed (c = 343 m/s, 20 °C) and is marked where it is
an approximation.

Standard numbers used throughout (the "ruler" of the video):

| f | λ = c/f | note |
|---|---|---|
| 100 Hz | 3.43 m | a room; a woofer is tiny here |
| 250 Hz | 1.37 m | |
| 500 Hz | 68.6 cm | |
| 1 kHz | 34.3 cm | the reference tone; period 1 ms; λ/2 = 17.15 cm ≈ a head width |
| 2 kHz | 17.15 cm | λ ≈ head diameter |
| 4 kHz | 8.6 cm | |
| 8 kHz | 4.29 cm | λ/2 = 2.14 cm |
| 20 kHz | 1.7 cm | |

Two arrays that recur:
- **The 1 kHz demo array**: N = 8 point sources, d = λ/2 = 17.15 cm apart, aperture
  L = N d = 1.37 m.
- **The headband array**: N = 8 mics, d = 2.14 cm apart, aperture N d = 17.2 cm (centre to
  centre 15 cm). It is "λ/2-spaced" at 8 kHz and tiny at speech frequencies.

---

## 1. Opening questions (let the viewer predict each)

1. Stand behind a loudspeaker: the voice is still there but dull. Why do the high notes go
   straight and the low ones go round? (Predict: which frequencies reach you behind it?)
2. You can hear someone around a corner but not see them. Light and sound are both waves.
   What is different? (Answer later: λ/L, with λ 500 nm against 1 m.)
3. Two identical speakers play the same 1 kHz tone, 1 m apart. Is the room twice as loud
   everywhere? Four times? Somewhere silent? (Predict where the quiet lines are.)
4. Eight speakers in a row play the same note. Where is it loudest, and how wide is the loud
   part? (Predict: straight ahead, and "about how wide?")
5. Can you aim a sound without moving anything, only by changing *when* each speaker plays?
6. Why are concert speaker stacks tall thin sticks, and why do they hang curved?
7. If a beam is 8 times more intense straight ahead, where did the extra energy come from?
8. How small can a microphone be that listens in only one direction? Could two mics 1 cm
   apart hear a beam 5° wide?
9. You have only two ears. How do you know a sound is on your left, and why can you
   confuse front with back?
10. A cardioid microphone has no moving parts that point. How does one capsule with two
    openings ignore what is behind it?
11. Is there a speed limit on directivity, a number that says "no array this size can do
    better"? And can it be broken?
12. Same array, two frequencies: one octave up, does the beam get narrower, wider, or grow
    extra beams? (Answer: narrower, and past λ/2 spacing, extra beams.)

---

## 2. Destinations (what the viewer understands or feels at the end)

1. **(The obvious one.) Big sources beam, small ones don't.** The beam is about λ/L radians
   wide (first null at sin θ = λ/L), because the sum over the source is a sum of phasors
   that cancels as soon as the path difference across the source reaches one wavelength.
2. **The pattern is the Fourier transform of the source.** The viewer's own transform pair
   (rect ↔ sinc) is the line source; the discrete array is a DTFT of its weights; windows
   lower sidelobes exactly as they lower spectral leakage; beamwidth × aperture ≈ λ is the
   uncertainty principle they already met as time × bandwidth ≈ 1.
3. **Steering is the shift theorem.** A linear phase ramp (a delay ramp) across the array
   shifts the pattern in sin θ, not in θ, so a steered beam is wider (twice as wide at 60°).
   Spacing beyond λ/2 lets extra beams in: that is aliasing, Nyquist in space.
4. **Directivity is peak over average, and a beam borrows.** D = I_max / ⟨I⟩. Total power
   is fixed by the sources, so a tall beam is paid for by every other direction. For N
   elements λ/2 apart, D = N exactly (Parseval). For a line, D ≈ 2L/λ.
5. **Directivity is a ratio of quadratic forms, so its ceiling is an eigenvalue problem.**
   D(w) = (w^H a a^H w)/(w^H R w). With λ/2 spacing R = I and Cauchy-Schwarz gives D ≤ N,
   reached by delay-and-sum. With closer spacing the ceiling a^H R⁻¹ a rises toward N²:
   **superdirectivity**. It lives in the eigen-directions of R below a cliff at about 2L/λ
   eigenvalues, so it costs noise in proportion to 1/(tiny eigenvalue).
6. **A transmitter and a receiver are the same array** (reciprocity): every sentence above
   is also a sentence about microphones. A cardioid is two omni mics and one subtraction; a
   differential mic measures a derivative, which is why its output falls 6 dB per octave
   toward the bass and why its EQ makes it hiss.
7. **Your head is an array obeying the same rules.** Two ears about 22 cm apart (around the
   head) give time differences up to 0.66 ms, ambiguous above about 760 Hz (the ears'
   Nyquist), so above that the brain switches to the head's shadow, which only works once
   the head is big against λ (ka > 1 at 620 Hz). Rayleigh's duplex theory, 1907, from the
   same two numbers.
8. **(Feel.) One sentence explains a woofer, a telescope, a radar, a hearing aid and a
   concert stick**: width ≈ λ/size, and you can only cheat it by paying in noise.

---

## 3. Central pictures (frame, motion, proof)

**P1. The curling chain (the Dirichlet circle).**
- Frame: the complex plane fills the stage, midnight black. N = 8 unit arrows head to tail,
  starting at the origin, each a spectral hue (element 0 red ... element 7 violet, the same
  hues the elements wear in every other picture). The resultant, from origin to tip, is the
  one bright white stroke.
- Motion: a dial (the listening angle θ) turns slowly; each arrow turns ψ = k d sin θ more
  than the one before. At θ = 0 the chain is a straight line of length 8. As ψ grows the
  chain bends into an arc of a circle (the circle drawn faintly), the resultant shortens;
  at Nψ = 2π the chain closes into a regular octagon and the resultant vanishes; at
  Nψ ≈ 3π it wraps one and a half times and the resultant is a diameter; at 4π it closes
  twice round.
- Proves: (a) the arrows are equal chords of one circle of radius ρ = 1/(2 sin(ψ/2)), so the
  resultant, the chord over the total angle Nψ, is 2ρ sin(Nψ/2) = sin(Nψ/2)/sin(ψ/2), the
  array factor, with no algebra; (b) nulls are closed regular polygons, i.e. sums of roots
  of unity; (c) sidelobes are about a diameter, 1/sin(3π/2N) ≈ 2N/3π of the peak
  (≈ 0.21, −13.5 dB; exact for N = 8: 0.229, −12.8 dB).

**P2. The chain draws the pattern.**
- Frame: a polar plot centred on the stage; P1's chain sits at its centre, small.
- Motion: as the dial sweeps θ from −90° to +90°, the resultant's length is carried out
  along the ray at angle θ and leaves a glowing trace: main lobe, nulls, sidelobes. Then
  N changes (2, 4, 8, 16) and the trace re-draws, the main lobe thinning.
- Proves: the polar pattern is nothing but |resultant| vs angle; doubling N halves the
  width (first null sin θ = λ/(N d)).

**P3. The field becoming a beam (the showcase).**
- Frame: full-frame wave field (intensity heat map, or the real pressure with phase colour)
  of 8 sources on a horizontal line at the bottom centre, 1 kHz, λ/2 spacing.
- Motion: sources switch on one by one; rings interfere; then the camera pulls out slowly,
  ten array lengths, a hundred: the ripples near the array blur into a few straight rays,
  then into a single cone of light with faint side cones. A circle of probe dots at large r
  shows the same profile at every radius once past 2L²/λ (8.4 m for a 1.2 m array at 1 kHz).
- Proves: the beam is built from nothing but superposition; past the far-field distance the
  pattern depends on direction only, which licenses everything that follows.

**P4. The staircase of path differences.**
- Frame: the array at the left, horizontal; parallel rays leave it at angle θ toward a far
  point off-frame right; a dashed wavefront line perpendicular to the rays.
- Motion: at each element a small right triangle lights up whose short leg is x_n sin θ;
  the legs stack into a staircase; each step converts to a phase step k d sin θ shown as a
  little arrow turning (the arrows of P1); θ changes and the staircase steepens.
- Proves: r_n ≈ r₀ − x_n sin θ; phase is linear in n; ψ = k d sin θ is the one number that
  controls everything.

**P5. Archimedes' hat box.**
- Frame: a unit sphere of directions, the pattern painted on it as brightness, inside a
  snug cylinder.
- Motion: horizontal slices of equal height light up; each band's area is shown equal to
  the matching cylinder band (2π·dh, curvature and slope cancelling); then the sphere's
  paint is projected sideways onto the cylinder and the cylinder unrolls into a flat strip
  whose height axis is u = cos(angle to the array axis) ∈ [−1, 1].
- Proves: averaging over all directions = averaging over u uniformly. This turns D into a
  1-D integral, and (for λ/2 spacing) into exactly one period of ψ, where Parseval gives
  ⟨|S|²⟩ = N.

**P6. The paint budget.**
- Frame: the strip from P5 (u horizontal, intensity vertical), with a fixed area of glowing
  "paint" under the curve.
- Motion: N goes 1 → 2 → 4 → 8; the peak rises as N², the width shrinks as 1/N, but the area
  under the curve stays fixed at N (the paint never grows beyond what the sources pour in).
  The height-to-average ratio is read off live: 1, 2, 4, 8.
- Proves: D = N for λ/2 spacing; a beam borrows from every other direction; directivity is
  redistribution, not amplification.

**P7. The periodic pattern and its window.**
- Frame: the ψ axis across the whole stage; |AF(ψ)| drawn as an endless periodic row of
  main lobes (period 2π) with sidelobes between; a bright slot shows the visible region
  ψ ∈ [−kd, kd] (the real directions); everything outside the slot is dim.
- Motion: raise the frequency: the slot widens; at d = λ the slot reaches the next main
  lobe and a grating lobe walks in. Steer: the periodic row slides sideways under the slot.
  Above the axis a semicircle of real directions is projected down onto the u axis, its
  ticks crowding near the edges, so the same lobe width in u is wide in θ near endfire.
- Proves: grating lobes are aliasing (d ≤ λ/2 is Nyquist in space); steering is a shift in
  ψ (shift theorem); a beam steered to 60° is twice as wide in θ (1/cos 60°).

**P8. Delay-and-sum in time (a click across the mics).**
- Frame: eight mic traces stacked vertically, time to the right, the array drawn sideways
  at left with a plane wavefront of a single click sweeping across it.
- Motion: the click hits each mic a little later: the traces show a slanted line of
  spikes. Delays slide each trace to align for the chosen direction; summed trace below:
  one spike of height 8. Change the source direction: the aligned spikes become a staircase
  of 8 small spikes spread over N τ; their spectrum appears to the right: a Dirichlet
  kernel in frequency, passing the bass, killing the treble.
- Proves: the array at a fixed off-axis angle is an FIR moving-average filter with spacing
  τ = d sin θ / c; its frequency response is the same geometric series; this is why
  off-axis sound is dull (opening question 1) and why steering by true delays works at all
  frequencies while phase shifts work at one.

**P9. The R matrix and the eigenvalue cliff.**
- Frame: left two thirds, an N × N heat map of R_mn = sin(k d_mn)/(k d_mn); right third, its
  eigenvalues as bars, sorted. (This is one picture: the bars grow out of the matrix's
  diagonal.)
- Motion: spacing shrinks from λ/2 (R = identity, all bars height 1) to λ/16: R blurs into a
  band, the bars split into a plateau of about 2L/λ tall ones and a cliff of tiny ones
  (N = 16, L = 2λ: 4.00, 3.99, 3.85, 2.91, 1.08, 0.16, 0.011, 0.0005, ...). Then the
  superdirective weights R⁻¹a are drawn as a bar row: huge alternating values, the cliff
  directions blown up.
- Proves: the number of independent beams a line of length L can form is about 2L/λ
  (the plateau count); going past it uses cliff directions, amplifying uncorrelated mic
  noise by about 1/eigenvalue. Same as the time-bandwidth count 2WT.

**P10. Two dots and a cardioid.**
- Frame: two mic dots 1 cm apart at centre; a polar plot around them; a slider for the
  internal delay T; a small meter row: D and "sensitivity vs one mic".
- Motion: a plane wave arrives from angle θ; the rear signal is delayed by T and subtracted;
  the output's magnitude traces the polar plot. T slides: T = 0 figure-8 (D = 3), cT = d/3
  hypercardioid (D = 4), cT = d cardioid (D = 3, a null exactly behind). Then frequency
  sweeps and the sensitivity meter falls 6 dB per octave toward the bass (−14.7 dB at 1 kHz,
  −34.7 dB at 100 Hz).
- Proves: a cardioid is a difference, i.e. a derivative; D peaks at the hypercardioid; the
  price of being small is a weak, bass-shy signal that must be boosted along with its hiss.

**P11. One array, a frequency sweep.**
- Frame: a single polar pattern of the 1 kHz demo array (8 elements, 17.15 cm apart), with a
  frequency readout.
- Motion: f glides 125 Hz → 4 kHz. At 125 Hz a near circle; 500 Hz a fat lobe; 1 kHz the
  14.5° first null; 2 kHz (d = λ) grating lobes appear at ±90°; 4 kHz (d = 2λ) a fan of five
  equal beams.
- Proves: width ∝ λ/L, and spacing must shrink with frequency; a fixed array is only good
  over about one octave unless designed otherwise.

**P12. The chain near the array (Cornu).**
- Frame: P1's chain again, but now the listener walks toward the array from far away.
- Motion: at large r the chain's turns are equal (circle arcs); as r falls below 2L²/λ the
  quadratic term x²/(2r) adds a growing turn rate along the chain and it curls into an
  Euler (Cornu) spiral.
- Proves: what the far-field approximation drops, and where (2L²/λ); also that "the
  pattern" is a far-field idea.

**P13. The head in a wave.**
- Frame: top view of a head (circle, radius 8.75 cm) and two ear dots; a plane wave from the
  left; the field around it.
- Motion: at 300 Hz the wave wraps around unchanged; at 4 kHz a shadow forms on the far
  side; two paths (straight to near ear, around the head to far ear) light up and their
  difference a(θ + sin θ) grows as the source moves round.
- Proves: ITD up to 656 µs; ILD only once ka > 1 (620 Hz); the duplex split.

**P14. The fan of DFT beams.**
- Frame: polar plane; N = 8 beams drawn at once in eight hues, like a hand of cards.
- Motion: they appear one at a time; each new beam's peak lands exactly on every other
  beam's null; then the 8 × 8 DFT matrix assembles beside them, one column per beam.
- Proves: the λ/2 array's beam directions u_m = 2m/N are orthogonal (DFT columns); an FFT
  forms all N beams at once (Butler matrix); element space ↔ beam space is a change of basis.

**P15. Doorway: sound vs light.**
- Frame: a 1 m doorway from above, wave arriving from below.
- Motion: two waves at once in different colours: sound at 343 Hz (λ = 1 m) floods the room
  beyond; light (λ = 500 nm, drawn by a zoomed inset of the same formula) leaves a beam
  0.5 µrad wide.
- Proves: one formula (θ ≈ λ/L) gives both everyday facts.

**P16. Two speakers, a room of quiet lines.**
- Frame: top view of a room, two speakers 1 m apart, 1 kHz, intensity map.
- Motion: a listener dot walks across; a loudness meter dips at the dark hyperbolas.
- Proves: superposition and path difference; nulls where d sin θ = (m + ½)λ: 9.9°, 31.0°,
  59.0° for d = 1 m at 1 kHz.

---

## 4. Ways of seeing each insight

**"Big sources beam" (width ≈ λ/L)**
1. Phasor chain closing (P1): the null is where the chain first closes, i.e. where the path
   difference across the whole source is one wavelength: L sin θ = λ.
2. Fourier: the pattern is the transform of the aperture; a wide rect has a narrow sinc.
3. Pairing argument (no formulas): split the source into two halves; at L sin θ = λ each
   point of the left half has a partner in the right half half a wavelength further away;
   pairs cancel. (Nice, short, checkable, and it gives the first null directly.)
4. Uncertainty: Δ(sin θ) · L/λ ≈ 1, like Δt · Δf ≈ 1.
5. Huygens: a long flat wavefront can only stay flat; a short one curls into a sphere.
6. Time domain: a click from off-axis is smeared over L sin θ / c; a smear that long
   averages out any period shorter than it (P8).
7. Energy: D grows as 2L/λ and the paint budget is fixed, so the beam must narrow (P6).

**Steering**
1. Delay the elements so the wavefront leaves tilted (time picture).
2. Shift theorem: multiply weights by e^(−inβ) ↔ shift AF by β in ψ (Fourier picture).
3. P1's chain: steering pre-rotates each arrow by −nβ so the chain is straight at θ₀.
4. P7: the periodic pattern slides under the visible window; why grating lobes appear
   earlier when steered: d < λ/(1 + |sin θ₀|).
5. Projection: sin θ is the shadow of a direction on the array axis, so equal steps in sin θ
   are big steps in θ near endfire: steered beams widen as 1/cos θ₀.

**D = N (and D ≈ 2L/λ)**
1. Paint budget (P6).
2. Parseval after the hat-box (P5): ⟨|S|²⟩ = Σ|w_n|² = N.
3. Cauchy-Schwarz: with R = I, D = |w·a|²/|w|² ≤ |a|² = N; delay-and-sum is the matched
   filter.
4. Counting: an aperture of length L has about 2L/λ independent directions (P9 plateau);
   the beam can be at most one of them out of 2L/λ, so D ≈ 2L/λ.
5. Orthogonal beams (P14): N orthogonal beams share the sphere evenly; each gets 1/N of it.

**Superdirectivity and its cost**
1. Eigen-cliff (P9): weights in tiny-eigenvalue directions, noise × 1/eigenvalue.
2. Subtracting nearly equal numbers: the weights are huge and alternate; the wanted signal
   is the small difference, the mics' independent hiss is not cancelled.
3. Derivatives: an nth difference is an nth derivative, multiplying the spectrum by (iω)ⁿ,
   so the signal falls as (kd)ⁿ while noise stays; D can reach (n + 1)².
4. Reciprocity: as a transmitter, the same weights drive sources that nearly cancel and
   radiate almost nothing (a close antiphase pair radiates about (kd)²/6 of the power of
   its two sources apart, see M11): inefficient radiator ↔ noisy receiver.
5. Mismatch: a 1 % gain error between two mics 1 cm apart at 250 Hz is as large as the
   signal difference itself (kd = 0.046, so a 1 % mismatch is about a fifth of it; at
   100 Hz, kd = 0.018 and 1 % is more than half): superdirective designs need matched mics.
   (Numbers: check against a full mismatch model before use.)

**Reciprocity**
1. Paths are the same length both ways; phase delay k·path is symmetric.
2. The weights that make a transmit beam make the identical receive beam (w^H a either way).
3. Green's function symmetry G(a, b) = G(b, a) (one line, stated, not derived).
4. Echo: a sonar uses the same array both ways; its two-way pattern is the square.

---

## 5. The math (full derivations, each line with its picture change)

Convention: θ is measured from broadside (the perpendicular to the array); u = sin θ is
the direction's shadow on the array axis. For a line array the pattern depends only on u
(the cone of confusion: rotating around the axis changes nothing).

### M1. Bridge: from the oscillator to a travelling wave (introduces λ, k, phase delay, 1/r)

| line | picture change |
|---|---|
| p₀(t) = A cos ωt (a speaker cone at the origin; callback: the oscillator x'' = −ω²x, its solution) | a dot pumps; beside it a point on a circle turns (the phasor) |
| sound moves at c = 343 m/s, so the air at distance r does now what the cone did r/c ago: p(r,t) = A cos ω(t − r/c) | rings leave the dot; a probe at r copies the cone, late |
| ω r/c = k r, with k = ω/c = 2π/λ and λ = c/f | freeze; the crest spacing gets a ruler: 34.3 cm at 1 kHz (343 m/s × 1 ms) |
| state the line: cos x = (e^(ix) + e^(−ix))/2, so p = Re[A e^(iωt) e^(−ikr)] | the probe's turning arrow is the cone's arrow, rotated back by k r |
| reason: a delay becomes a multiplication by e^(−ikr); every source shares e^(iωt), so drop it | the common spin stops; only the frozen arrows stay |
| the same power spreads over a sphere 4πr², so I ∝ 1/r² and p ∝ 1/r: p = (A/r) e^(−ikr) | the rings fade as they grow |
| intensity ∝ |p|²; decibels: 10 log₁₀ of an intensity ratio = 20 log₁₀ of a pressure ratio | a meter: doubling r → −6 dB |

Worked numbers: 1 kHz → period 1 ms, λ = 34.3 cm. A 17 cm path difference at 1 kHz is
0.17/0.343 = 0.496 λ: half a wave, 180°. At 1 kHz a path 8.5 cm longer is 89° late.

### M2. Two sources (introduces superposition, path difference, interference)

| line | picture change |
|---|---|
| p = (A/r₁) e^(−ikr₁) + (A/r₂) e^(−ikr₂) | P16: two ring sets overlap |
| far away, 1/r₁ ≈ 1/r₂ ≈ 1/r and r₂ ≈ r₁ + d sin θ | rays become parallel; the extra path d sin θ is a little leg |
| p ≈ (A/r) e^(−ikr₁) (1 + e^(−ikd sin θ)) | two arrows, the second turned by kd sin θ |
| |1 + e^(−iφ)|² = 2 + 2 cos φ = 4 cos²(φ/2) | the two-arrow sum shrinks to zero as the second arrow points backward |
| silence where d sin θ = (m + ½) λ | the dark lines of P16 light up as labels |

Worked: d = 1 m, 1 kHz: sin θ = 0.1715, 0.5145, 0.8575 → nulls at 9.9°, 31.0°, 59.0°.
d = λ/2: only null at θ = ±90°, the pattern cos(π/2 · sin θ). d = λ: also a full-strength
lobe at ±90° (the first grating lobe; seed for M9). Energy check for the viewer: on average
over all directions, |1 + e^(−iφ)|² averages to 2 when d = λ/2 (no more total power than two
separate sources), but peaks at 4: the first sighting of the paint budget.

### M3. The far-field approximation (with the reason for each drop)

| line | picture change |
|---|---|
| law of cosines: r_n² = r₀² + x_n² − 2 r₀ x_n sin θ | P4: a long thin triangle from element n to the far point |
| √(1 + ε) ≈ 1 + ε/2 − ε²/8 (Taylor, callback) | — (off-screen: rearranging) |
| r_n ≈ r₀ − x_n sin θ + x_n² cos²θ /(2 r₀) | three terms, coloured: distance, staircase step, a small curl |
| drop the curl when its phase k(L/2)²/(2r₀) < π/8, i.e. r₀ > 2L²/λ | P12 runs backwards: the Cornu spiral relaxes into the circle |
| keep 1/r₀ in the amplitude but not in the phase. Reason: x_n changes the amplitude by the fraction x_n/r₀ (tiny), but changes the phase by k x_n radians (large) | all arrows the same length, only their angles differ |

Worked: 1.2 m array at 1 kHz: 2L²/λ = 2(1.44)/0.343 = 8.4 m. Headband (0.17 m) at 4 kHz:
0.67 m. Headband (0.15 m centre span) at 8 kHz: 1.05 m. So a talker across a table is in
the near field of the headband at high frequencies (a point for the headphones).

### M4. The array sum is a geometric series

| line | picture change |
|---|---|
| S(θ) = Σ_{n=0}^{N−1} w_n e^(i n ψ), ψ = k d sin θ | P1: eight arrows, each turned ψ from the last (P4's staircase handed over) |
| w_n = 1: S = Σ zⁿ with z = e^(iψ) | the arrows are powers of one unit complex number |
| S = (1 − z^N)/(1 − z) (callback: the geometric series) | the chain's start and end points circled |
| 1 − e^(iNψ) = −2i e^(iNψ/2) sin(Nψ/2); same for the denominator with N = 1 | half-angle: the chord of a unit circle has length 2 sin(half the angle) |
| |S| = |sin(Nψ/2) / sin(ψ/2)| | the resultant's length gets its formula |
| the same with no algebra: equal chords turning equally lie on a circle of radius ρ = 1/(2 sin(ψ/2)); the resultant is the chord over Nψ: 2ρ sin(Nψ/2) | P1's faint circle appears; the resultant drawn as its chord |
| peak at ψ = 0: |S| = N (a straight chain) | the chain straightens |
| nulls at ψ = 2πm/N: z is an Nth root of unity, the chain is a closed regular polygon | octagon closes; its vertices are the 8th roots of unity |
| normalise: AF = S/N | the polar trace of P2 |

Worked, the 1 kHz demo array (N = 8, d = λ/2): ψ = π sin θ. First null: Nψ = 2π → sin θ =
1/4 → 14.5°. Half-power beamwidth 12.8° (numerical). First sidelobe 0.229 of the peak,
−12.8 dB (continuous limit: 0.217, −13.3 dB); the "diameter" estimate 1/(8 sin(3π/16))
= 0.225 is a viewer-checkable approximation.

### M5. Width ≈ λ/L

| line | picture change |
|---|---|
| first null: Nψ/2 = π | P1 closes |
| k d sin θ = 2π/N | — |
| sin θ_null = λ/(N d) = λ/L | P2's first null marked; L drawn as a bar under the array |
| small: θ_null ≈ λ/L radians | |

Worked: demo array (L = 1.37 m) at 1 kHz: λ/L = 1/4 → 14.5°. Woofer cone (L ≈ 0.3 m) at
100 Hz: λ/L = 11 > 1: no null, so no beam, sound goes everywhere. Same cone at 4 kHz:
λ/L = 0.29 → 17° (as a line; a round piston: see M14). Doorway 1 m: sound at 343 Hz λ/L = 1
(spreads into the whole room); light 500 nm: 5 × 10⁻⁷ rad. A 1 mm pinhole for light:
0.5 mrad.

### M6. Continuous line → sinc → Fourier transform of the aperture

| line | picture change |
|---|---|
| N → ∞, d → 0, N d = L; sum → integral: S/N → (1/L) ∫_{−L/2}^{L/2} e^(i k x sin θ) dx | P1's chain refines into a smooth arc of the same circle |
| = sin(πL u/λ) / (πL u/λ), u = sin θ | the arc's chord over arc length: sin(Φ/2)/(Φ/2) |
| with a weight w(x): P(u) = ∫ w(x) e^(i2π x u/λ) dx: the Fourier transform of the aperture at spatial frequency u/λ | the aperture's weight profile drawn under the array; its transform drawn as the pattern |
| rect ↔ sinc (callback, written beside it); a taper ↔ lower sidelobes, wider beam (callback: windows) | weights morph rect → Hann; sidelobes sink (to about −31 dB), main lobe doubles |
| (discrete version) AF(ψ) = Σ w_n e^(inψ) is the DTFT of the weights; sampled at ψ_m = 2πm/N it is the DFT | P14's fan |

Do not belabor: the viewer has the transform; the new content is only "the variable is
sin θ / λ, and the transform pairs they know are patterns".

### M7. Steering is the shift theorem

| line | picture change |
|---|---|
| choose w_n = e^(−i n β) | each arrow pre-rotated (P1), the chain straight at a new angle |
| S(ψ) = Σ e^(in(ψ − β)) = S₀(ψ − β) (callback: multiply by e^(iat) ↔ shift) | P7: periodic row slides by β |
| peak where ψ = β: sin θ₀ = β/(k d) | beam swings to θ₀ |
| β = k d sin θ₀ = ω τ with τ = d sin θ₀ / c: a phase ramp is a delay ramp at one frequency | P8: delays slant the traces |
| true delays steer every frequency at once; phase shifts only one ("beam squint") | sweep f: phase-steered beam wanders, delay-steered holds |
| width in u is unchanged, so in θ it is Δθ ≈ Δu / cos θ₀ | P7's semicircle-to-axis projection |

Worked: demo array beamwidth 12.8° at broadside → about 25.6° steered to 60° (1/cos 60° = 2;
approximation valid while the beam is narrow). Delays for steering the demo array to 30°:
τ = 0.1715 × 0.5 / 343 = 0.25 ms per element.

### M8. Delay-and-sum in time = an FIR filter

| line | picture change |
|---|---|
| off-axis click: mic n hears δ(t − nτ), τ = d sin θ / c | P8: slanted spikes |
| sum: h(t) = Σ δ(t − nτ) | staircase of 8 spikes |
| H(ω) = Σ e^(−iωnτ) = the geometric series of M4 with ψ = ωτ | the Dirichlet kernel appears on a frequency axis |
| callback: the N-tap moving average has |H| = sin(Nωτ/2)/(N sin(ωτ/2)) | written beside it |
| low ω passes, high ω is cut: off-axis sound is dull | the opening question 1 answered |

Worked: headband array (d = 2.14 cm), source at 90°: τ = 62.5 µs; first notch where Nωτ = 2π
→ f = 1/(Nτ) = 2 kHz. So a talker to the side comes through the broadside headband array
almost unchanged below about 1 kHz: why the headband alone does not help speech.

### M9. Visible region and grating lobes = aliasing

| line | picture change |
|---|---|
| AF(ψ) is 2π-periodic (callback: a DTFT is periodic) | P7's endless row |
| real directions: u ∈ [−1, 1] ↔ ψ ∈ [−kd, kd] | the bright slot |
| a second main lobe enters when kd(1 + |u₀|) ≥ 2π | slot meets next lobe |
| no grating lobe: d < λ/(1 + |sin θ₀|); any steering: d ≤ λ/2 (callback: sample at least twice per period; Nyquist) | the rule written |

Worked: steering to 60°: d < 0.536 λ. Headband (d = 2.14 cm): alias-free for every steering
up to 8.0 kHz, broadside up to 16 kHz. Demo array (17.15 cm) at 2 kHz: d = λ, lobes at ±90°;
at 4 kHz: d = 2λ, lobes at u = ±½, ±1 → ±30°, ±90°.

### M10. The directivity factor; Archimedes; D = N (bridge to solid angle)

| line | picture change |
|---|---|
| D = I_max / ⟨I⟩ (peak over the average over all directions) | P6: peak and a dashed average line |
| bridge: directions are points on a unit sphere; "solid angle" is area on it; all directions = 4π (callback: sphere area 4πr²); so D = 4π I_max / ∮ I dΩ | the pattern painted on the sphere |
| Archimedes: the band of the sphere between heights u and u + du has area 2π du, the same as the cylinder | P5: slice, compare, equal |
| so u is uniform on [−1, 1]: ⟨I⟩ = ½ ∫_{−1}^{1} I(u) du | cylinder unrolls to the strip |
| d = λ/2: ψ = π u runs over [−π, π] once: ⟨|S|²⟩ = (1/2π) ∫ |Σ w_n e^(inψ)|² dψ | the strip becomes one period of P7 |
| = Σ |w_n|² (callback: Parseval) = N for unit weights | paint area = 8 |
| D = N² / N = N | meter reads 8 |
| decibels: DI = 10 log₁₀ D | 8 → 9.0 dB |

Worked: N = 8 → D = 8, 9.0 dB. A continuous line: ⟨|P|²⟩ ≈ ½ · (λ/L) (sinc² has area
λ/L in u), so D ≈ 2L/λ; check: L = Nλ/2 gives D = N. Same formula for the headband at 8 kHz:
2(0.1715)/0.0429 = 8.

Simple patterns (the viewer computes with ⟨u²⟩ = 1/3, from the uniform u):
- omni 1: D = 1.
- figure-8, u: ⟨u²⟩ = 1/3 → D = 3 (4.8 dB).
- cardioid (1 + u)/2: ⟨⟩ = ¼ + 1/12 = 1/3 → D = 3 (4.8 dB).
- a + (1 − a) u: ⟨⟩ = a² + (1 − a)²/3; derivative 2a − 2(1 − a)/3 = 0 → a = ¼:
  hypercardioid ¼ + ¾u, ⟨⟩ = 1/16 + 3/16 = ¼ → D = 4 (6.0 dB). One derivative from their
  calculus, the best first-order mic.
(Here u is the cosine from the axis, endfire convention; say so when switching.)

### M11. D is a ratio of quadratic forms (linear algebra payoff)

| line | picture change |
|---|---|
| steering vector a(u)_n = e^(i k x_n u); output S = w^H a (a dot product) | the 8 arrows of P1 become the entries of a column vector |
| I_max = |w^H a₀|² = w^H (a₀ a₀^H) w | numerator: a rank-one matrix drawn as an outer product |
| ⟨|w^H a|²⟩ = w^H ⟨a a^H⟩ w = w^H R w | denominator: average of outer products over the sphere |
| R_mn = ⟨e^(ik(x_m − x_n)u)⟩ = ½ ∫ e^(ik d_mn u) du = sin(k d_mn)/(k d_mn) (the hat-box again) | P9's heat map fills in |
| D(w) = (w^H a₀ a₀^H w) / (w^H R w) (callback: Rayleigh quotient) | the two matrices side by side |
| d = λ/2: sin(mπ) = 0, R = I | heat map becomes the identity |
| D = |w·a₀|² / |w|² ≤ |a₀|² = N (Cauchy-Schwarz), equality at w = a₀ | w drawn parallel to a₀: delay-and-sum, the matched filter |
| R ≠ I: max D = a₀^H R⁻¹ a₀ at w ∝ R⁻¹ a₀ (change of basis R^(−½) whitens it back to Cauchy-Schwarz) | heat map blurs; bars of P9 split |
| as d → 0 at endfire: max D → N² (Uzkov 1946) | meter climbs toward 64 |

Meaning of the denominator: w^H R w is also the total power the array radiates as a
transmitter (R_mn is how much source n's pressure pushes on source m). Worked:
- in-phase pair, w = (1, 1): 2 + 2 sinc(kd) → 4 as d → 0 (one source of double strength,
  four times the power), = 2 at d = λ/2.
- antiphase pair, w = (1, −1): 2 − 2 sinc(kd) ≈ (kd)²/3 for small kd. A woofer's front and
  back 20 cm apart at 50 Hz: kd = 0.18 → the antiphase pair radiates 0.0028 of what the
  in-phase pair would (−25.5 dB): why a bare loudspeaker has no bass and lives in a box.

Worked D (computed):
- 2 mics, any small spacing, endfire: delay-and-sum D ≈ 1; optimum → 4 (hypercardioid).
- Headband 8 mics, 2.14 cm, delay-and-sum: broadside D = 1.29 (1.1 dB) at 1 kHz, 2.20
  (3.4 dB) at 2 kHz, 4.16 (6.2 dB) at 4 kHz, 8 (9.0 dB) at 8 kHz. Endfire: 2.20 (3.4 dB) at
  1 kHz, 4.16 at 2 kHz, 8.0 at 4 kHz.
- Headband, optimum: endfire at 1 kHz D = 63 (18.0 dB), close to N² = 64; broadside 4.8
  (6.8 dB). Both useless as they stand (next).

### M12. The cost: white-noise gain

| line | picture change |
|---|---|
| each mic adds its own hiss, independent: noise power out ∝ w^H w | each mic dot gets a small fizz |
| WNG = |w^H a₀|² / (w^H w): signal gain over noise gain | a second meter beside D |
| delay-and-sum: WNG = N (the best possible, Cauchy-Schwarz again) | |
| R = Σ λ_i v_i v_i^H; w = R⁻¹a₀ = Σ (v_i^H a₀ / λ_i) v_i: the cliff directions get 1/λ_i | P9: the cliff bars invert into towers |
| constrain WNG ≥ floor: w = (R + μI)⁻¹ a₀ (callback: ridge regression / Tikhonov) | slider μ: D falls, WNG rises |

Worked (computed):
- 2 mics 1 cm, endfire hypercardioid (D ≈ 4): WNG −15.3 dB at 1 kHz, −27.3 dB at 250 Hz.
  Rule: falls 6 dB per octave toward the bass.
- Headband endfire at 1 kHz: unconstrained D = 18 dB with WNG −108 dB (the hiss would be
  108 dB louder than with one mic: impossible). With WNG ≥ 0 dB (no noisier than one mic):
  DI = 9.4 dB. With WNG ≥ −10 dB: 11.3 dB. With WNG ≥ −20 dB: 12.4 dB.
- Headband broadside at 1 kHz with WNG ≥ 0 dB: 3.2 dB. Endfire wins on a small array.
- Headband endfire at 500 Hz: DI 6.9 / 9.4 / 10.4 dB at WNG ≥ 0 / −10 / −20 dB.
- Eigen-cliff (computed): N = 8, L = λ/2 (headband at 1 kHz with these numbers,
  approximately): 6.28, 1.63, 0.085, 0.0014, then below 10⁻⁴. Each step down the cliff
  costs a factor of 20 to 60.

### M13. Two mics make a cardioid (differential = derivative)

| line | picture change |
|---|---|
| plane wave from angle θ (from the axis); rear mic hears it later by d cos θ / c | P10: wave sweeps the two dots |
| delay the rear by T and subtract: Y(ω) = 1 − e^(−iω(T + d cos θ / c)) | two arrows, difference arrow |
| small ω: |Y| ≈ ω (T + d cos θ / c) = k d (cT/d + cos θ) (callback: e^x ≈ 1 + x) | polar trace |
| cT = 0: cos θ, figure-8; cT = d/3: hypercardioid; cT = d: 1 + cos θ, cardioid | slider T, three shapes |
| the factor k d = ωd/c: output ∝ ω (callback: a difference ≈ a derivative; d/dt ↔ iω) | sensitivity curve, rising 6 dB/oct |
| second order: two differences, (cT/d + cos θ)², D up to 9; order n: up to (n + 1)² | a second pair, petals sharpen |

Worked: d = 1 cm (kd = ωd/c): 100 Hz −34.7 dB, 250 Hz −26.8 dB, 1 kHz −14.7 dB, 4 kHz
−2.7 dB below one mic. (These are the bare difference before EQ; with EQ they become noise.)

### M14. The round piston (a loudspeaker cone)

| line | picture change |
|---|---|
| 2-D aperture: P = ∫∫ over the disc of e^(i k x sin θ) dA | the line becomes a disc |
| result: 2 J₁(ka sin θ)/(ka sin θ) (Bessel; stated, not derived: "the round sinc") | pattern next to the sinc, wider null |
| first null: ka sin θ = 3.83 | |
| large ka: D ≈ (ka)² | |

Worked: 30 cm woofer (a = 15 cm): ka = 0.27 at 100 Hz (omni), 2.75 at 1 kHz (no null,
gentle beam), 11.0 at 4 kHz (null at 20.4°, D ≈ 120). Optics callback: the Airy disc,
telescope resolution 1.22 λ/D.

### M15. The head (ITD, ILD)

| line | picture change |
|---|---|
| far ear's extra path: a sin θ (straight) + a θ (around the head) | P13: two paths |
| ITD = (a/c)(θ + sin θ) (Woodworth) | arc length grows |
| max at θ = 90°: (0.0875/343)(π/2 + 1) = 656 µs | |
| phase is ambiguous once ITD > half a period: f > 1/(2 × 656 µs) ≈ 760 Hz (the ears' Nyquist; fully ambiguous near 1.5 kHz) | P7's grating lobes callback |
| shadow needs ka > 1: f > c/(2πa) = 624 Hz | P13's shadow forms |

Worked: the duplex split falls between these two numbers, around 1-1.5 kHz (measured
psychoacoustic values; check the exact figure against a source before narrating).

---

## 6. Cases to test it on (come back to the same picture)

1. Two sources at λ/2, λ, 2λ (P16/P2): figure-8 → grating lobe → three lobes.
2. The demo array at 1 kHz, then the same array at 250 Hz, 2 kHz, 4 kHz (P11).
3. N = 2, 4, 8, 16 at fixed d = λ/2: width halves, D doubles (P2, P6).
4. Steering to 0°, 30°, 60°, 90° (endfire): beam widens, then at endfire becomes a cone
   round the axis; first null of ordinary endfire at θ = arccos(1 − λ/L) (60° for L = 2λ,
   41° for L = 4λ), D ≈ 4L/λ (twice broadside).
5. Taper: rect, triangle, Hann (P1 with unequal arrow lengths: the chain curls less evenly,
   sidelobes sink).
6. The headband array at 1, 2, 4, 8 kHz broadside vs endfire (numbers in M11-M12).
7. Two mics 1 cm apart as a cardioid at 100 Hz, 1 kHz, 4 kHz (P10).
8. A woofer and a tweeter (M14): same formula, opposite verdicts.
9. The head (M15).
10. Random spacing (8 elements scattered over 1.37 m): no grating lobes even when sparse,
    but a raised floor of sidelobes (an outsider's case, but it tests M4 and M9).
11. A crowd at a cocktail party: talker at 0°, two interferers at 40° and 70°: steer, null.
12. The near field: the same 8-element array listened to at 1 m vs 20 m (P12).

---

## 7. Connections (to mathematics and the physical world)

Mathematics:
1. Geometric series (M4); roots of unity (nulls).
2. DTFT/DFT (M6); FFT = all N beams at once (Butler matrix, P14).
3. Shift theorem (M7); Parseval (M10); windows and leakage (M6).
4. Nyquist and aliasing (M9).
5. FIR moving-average filter (M8): the array in space is the filter in time.
6. Cauchy-Schwarz and the matched filter (M11); Rayleigh quotient, generalised eigenvalue
   problem (M11); ridge regression (M12).
7. Uncertainty Δu · L/λ ≈ 1; the count 2L/λ of degrees of freedom = Slepian's 2WT (P9).
8. Finite differences and derivatives (M13); Taylor (M3, M13).
9. Archimedes' hat-box theorem (M10, M11).
10. Spherical harmonics: an order-n differential array, D ≤ (n + 1)²; Ambisonics.
11. Fresnel integrals and the Cornu spiral (P12).

Physical world:
1. Optics: single slit (sinc), many slits (the array factor, diffraction grating), Airy disc,
   telescope resolution; why light goes straight and sound bends (P15).
2. Antennas, radar, 5G phased arrays; radio interferometry (VLA: L = kilometres).
3. Loudspeakers: woofers omni, tweeters beam, line arrays at concerts, the box (antiphase
   pair, M11).
4. Hearing aids (differential pairs 10-12 mm apart), cardioid studio mics, conference
   ceiling arrays, smart-speaker ring arrays.
5. Hearing: ITD, ILD, cones of confusion (the line array's rotational symmetry), the pinna
   breaking it.
6. Sonar, ultrasound imaging, seismic arrays, bats and dolphins (high f, small heads).

---

## 8. Things that can be heard

1. Two speakers, one 1 kHz tone, a slow walk across (binaural render): loudness dips at
   9.9°, 31°, 59°.
2. The demo beam swept past the listener: a tone swelling and vanishing; a pink noise swept
   past instead: off-axis it is dull (the bass survives, M8).
3. The click smear: an off-axis click through the array becomes 8 ticks so close they are a
   short buzz at 1/τ.
4. Cocktail party: three talkers, single mic vs delay-and-sum headband vs endfire
   superdirective; then superdirective with too little regularisation: the talker clean and
   a roar of hiss underneath (M12 heard).
5. Cardioid from two mics: a voice walking round behind the pair disappears; the bare
   difference sounds thin and quiet (6 dB/oct); the EQ'd version full but hissy.
6. ITD in headphones: the same tone delayed by 0.3, 0.6 ms in one ear moves the image to the
   side; at 2 kHz the same delays make it jump or blur (ambiguity).
7. Grating lobe: steer to a talker, and a second talker at the grating angle comes through
   just as loud.
8. Frequency sweep while standing 30° off a woofer-plus-tweeter: highs fall away.

---

## 9. Transitions (one animation becomes the next)

1. P16's two speakers → add six more → P3's field (the rings multiply).
2. P3 zooms out → the probe ring shrinks to a point per direction → P4's parallel rays.
3. P4's staircase steps become arrows → handed head-to-tail into P1's chain.
4. P1's resultant length swung out along its angle → P2's polar trace.
5. P2's polar pattern lifted into 3-D, revolved round the array axis → painted on P5's
   sphere → unrolled onto the strip → P6's paint budget.
6. P6's strip extended periodically → P7's ψ axis and window.
7. P7 sampled at the 8 null positions → P14's fan; the DFT matrix forms beside it.
8. The steering vectors of P14 stacked → averaged → P9's R heat map.
9. P9 with N = 2 → zoom into two dots → P10's cardioid.
10. P10's two dots placed either side of a circle → P13's head; earcups appear: the
    headphone sketch.
11. P8's time traces are the same staircase as P4, turned 90°: hand off by rotation.

---

## 10. Endings

1. The ledger reassembles into one line: θ_width ≈ λ/L, D ≈ 2L/λ, so width × D ≈ 2 (in u):
   "a beam is a Fourier pair with its source", with the woofer, the tweeter, the telescope
   and the head each placed on it.
2. The eigen-cliff as the last picture: the plateau is what size buys; the cliff is what
   noise buys; a hearing aid lives on the first step of the cliff.
3. Back to opening question 1: behind the speaker, now the viewer predicts the dullness and
   computes its corner frequency.
4. The headphone sketch with its numbers (section 11), drawn as P13's head with the arrays
   on it, each array's polar pattern blooming as f rises.
5. P14's fan, all beams lit at once, each a different hue, the listener sweeping a knob
   through them: hearing the room one direction at a time.
6. Reciprocity flip: the same picture played backwards: the speaker array becomes a mic
   array; nothing in the ledger changes.

---

## 11. For the headphones

1. **A headband broadside array barely helps speech.** 8 mics over 17 cm: delay-and-sum
   D = 1.29 (1.1 dB) at 1 kHz, 6.2 dB at 4 kHz, 9.0 dB only at 8 kHz. Speech energy sits
   around 300-3000 Hz.
2. **Put the arrays endfire, pointing where you look**: along each earcup front-to-back, on
   glasses temples, or a short boom. Endfire D ≈ 4L/λ (twice broadside) and superdirective
   gains are much larger along the axis: the 15 cm 8-mic endfire line reaches DI 9.4 dB at
   1 kHz with white noise no worse than one mic, 11.3 dB if 10 dB more hiss is accepted.
3. **Always regularise**: w = (R + μI)⁻¹ a₀ with a WNG floor (0 to −10 dB); unregularised
   optimum weights are unusable (WNG −108 dB in the headband example). Design per frequency
   band: superdirective below ~2 kHz, delay-and-sum above.
4. **Spacing rule**: alias-free steering needs d ≤ λ/2 at the top frequency: 2.14 cm for
   8 kHz, 1.7 cm for 10 kHz. Closer spacing does not hurt alias-wise but raises the WNG cost.
5. **Mic matching matters** below ~500 Hz for any differential/superdirective design (kd is
   only 0.02-0.05 at 1 cm); calibrate gain and phase per mic.
6. **Near field**: a talker 1 m away is inside 2L²/λ for a 15 cm array at high frequencies;
   focus (curved delays) rather than plane-wave steering if the target is close.
7. **Use both ears' arrays together** (binaural beamformer): the aperture becomes the head
   width (≈ 17-22 cm) for broadside sounds, and the head's own shadow adds ILD at high
   frequencies for free. Keep low frequencies (below ~1 kHz) with their ITD intact in the
   output so the wearer still localises the enhanced sound (preserve interaural cues).
8. **Steer with true delays, not phase**, to avoid squint across the band; fractional-delay
   FIR or frequency-domain per-bin weights.
9. **Expected realistic target** from these numbers: about 6 dB at 500 Hz to 10 dB at 1-4 kHz
   in diffuse noise with a handful of endfire mics per side, more only by paying in hiss.
   (A rough planning figure from the computed cases; verify with the real geometry and the
   head's scattering, which these free-field numbers ignore.)
