# Round 1, lens: linear algebraist

The question this lens keeps asking: which transformation is this, and what are its
special directions? A microphone array at one frequency is a vector space C^N. Each
direction of arrival is a vector in it, a(θ). A beamformer is one more vector, w, and
what it hears from θ is a dot product, w^H a(θ). Everything else (beams, nulls, steering,
directivity, superdirectivity, its noise cost) is geometry of these vectors and of one
matrix, the diffuse-field correlation Γ.

Numbers below were checked with NumPy (sinc-matrix eigenvalues, optimal D, white noise
gain) unless marked "to check".

---

## 1. Opening questions

1. Two microphones, one sound. The sound reaches the second a little late. That lateness
   is all the information there is about direction. How much can two numbers know?
2. You hear a voice from the left. Write down "from the left" as a list of N complex
   numbers. What does "from the right" look like? Are those two lists perpendicular?
3. A beamformer is a dot product. What does a dot product have to do with listening?
4. If every direction is a vector, all directions together make a curve. Which way does
   that curve point, and how much room is left over that no direction uses?
5. With 4 microphones, how many directions can you silence completely, while still
   hearing the one you want? (Predict: 3. Each null is one linear condition.)
6. Half-wavelength spacing is the textbook rule. What is special about it? (Answer the
   lens finds: at d = λ/2 the noise from everywhere is "round"; the correlation matrix is
   the identity.)
7. Squeeze the microphones closer and the best possible directivity goes *up*, toward N²
   (endfire). Why doesn't every hearing aid do that? Where does the bill arrive?
8. Is there a set of beams that don't overlap at all, so that every sound is heard by
   exactly one of them? (Orthogonal beams: the DFT basis.)
9. Directivity is a ratio of two quadratic forms. Where has the viewer seen "maximize a
   ratio of quadratic forms" before? (The Rayleigh quotient, eigenvalues.)
10. What does the room's noise look like as a shape in C^N, and can we squash it into a
    ball?
11. Your two ears are a two-element array with a head in the middle. Is the head a
    nuisance or a free extra set of weights?
12. A sound arrives from everywhere at once (diffuse noise, a café). Two microphones 2 cm
    apart hear almost the same thing. How similar, exactly? (sin(kd)/(kd).)

---

## 2. Destinations (what the viewer can explain at the end)

1. **Obvious one:** an array turns direction into phase; adding the phases makes a beam;
   its width is about λ/L; steering is just changing the phases you add with.
2. **The pattern is a shadow.** The beam pattern is |w^H a(θ)|: the length of the shadow of
   one fixed vector w on a moving vector a(θ) as θ sweeps. Steering is rotating w;
   a null is a direction where a(θ) is perpendicular to w.
3. **Directivity is a Rayleigh quotient.** D(w) = |w^H a₀|² / (w^H Γ w): "how much of the
   target you catch" over "how much of the whole sphere you catch", and Γ is the average
   of a(Ω)a(Ω)^H over all directions: the inertia of the cloud of steering vectors.
4. **λ/2 spacing makes the cloud round** (Γ = I, because sinc(πm) = 0), so the best
   beamformer is the matched filter w = a₀ (delay-and-sum) and D ≤ N by Cauchy–Schwarz.
   The textbook "D = N" is Cauchy–Schwarz.
5. **Closer spacing flattens the cloud** into a pancake. The best w = Γ⁻¹a₀ (a generalized
   eigenvector) aims at the thin directions. Endfire D → N² (2 mics: 4, i.e. 6 dB; 3 mics:
   9; 4 mics: 16).
6. **The thin directions are the multipoles.** For closely spaced mics, Γ's eigenvectors
   are (1,1,1), (−1,0,1), (1,−2,1): sum, difference, second difference = monopole, dipole,
   quadrupole: the differential microphones. Their eigenvalues fall as 1, (kd)², (kd)⁴. A
   cardioid lives in the second eigenvector.
7. **Superdirectivity's bill is 1/eigenvalue.** Microphone self-noise is a round cloud
   (identity), not the pancake. Weights aimed at a thin direction must be huge (|w| ~
   1/(kd)ⁿ), and the round noise is amplified by |w|². White noise gain falls: 4 mics,
   kd = 0.5: D = 15.7 but WNG = −32 dB. The trade-off curve between D and WNG is one
   knob: Γ + μI.
8. **Orthogonal beams = change of basis.** At λ/2 spacing the steering vectors at
   ψ = 2πm/N are the DFT columns; N beams at once is multiplying by the DFT matrix: a
   rotation of C^N, nothing lost (Butler matrix).
9. **Reciprocity is a transpose.** The transfer matrix from points to points is symmetric
   (G = Gᵀ), so the speaker pattern of an array is its microphone pattern.

---

## 3. Central pictures

Each: how it fills the frame / how it moves / what it proves.

### P1. The phasor stack (C^N made visible)
- **Frame:** N small complex planes in a row across the bottom (one per microphone), each
  with one arrow on its unit circle; above them a wide arc of directions with a sound
  wavefront arriving. Midnight black, each mic's arrow in its own hue (hue = element index,
  kept for the whole video).
- **Moves:** as the arrival angle θ sweeps, the arrows turn at different rates: arrow n
  turns by n·kd·cos θ. Broadside: all point the same way. Endfire: a perfect staircase of
  phases.
- **Proves:** a direction *is* a list of N phases, linear in the element index. That list
  is a(θ) ∈ C^N, and it is the only thing the array ever knows.

### P2. Head-to-tail sum (the dot product as a walk)
- **Frame:** one large complex plane, centered; the N arrows of P1 lift off their planes
  and lay down head to tail; the ledger column sits at the right.
- **Moves:** θ sweeps; the walk curls up into a closed polygon (a null) or straightens into
  a line of length N (the beam). A second track: the weights w turn each arrow back before
  it is laid down.
- **Proves:** w^H a(θ) = Σ w̄ₙ e^{inψ} is a walk; the beam is where the walk is straight;
  steering is pre-rotating the arrows. The array factor sin(Nψ/2)/(N sin(ψ/2)) is the
  length of a chord of a regular polygon (callback: geometric series).

### P3. The shadow on a curve
- **Frame:** a 3D view (N = 3 shown with real coordinates of a slice, or N = 2 shown as
  two phase angles on a torus). The torus fills the frame; a(θ) for every direction is a
  bright curve wound on it; w is one fixed glowing arrow.
- **Moves:** a(θ) slides along the curve; the length of its projection onto w is drawn as a
  bar that becomes the polar pattern being traced beside it. Then w rotates (steering)
  and the polar pattern swings.
- **Proves:** the pattern is the shadow of one vector on a curve of others; steering moves
  the vector, not the array; the pattern's shape is the curve's geometry.

### P4. The visible window (grating lobes)
- **Frame:** the phase-progression line ψ ∈ [−π, π) wrapped into a circle (the array factor
  is periodic in ψ). A bright arc on it is the "visible window" ψ = kd cos θ, θ ∈ [0, π],
  of half-width kd.
- **Moves:** frequency rises (kd grows); the window widens; at kd = π it covers the whole
  circle; past π it wraps round and the beam's peak is entered twice: a grating lobe
  appears in the polar pattern beside it.
- **Proves:** d ≤ λ/2 is exactly "the window never laps the circle"; aliasing in space is
  aliasing in time (callback: sampling). For 17.5 cm ear-to-ear spacing that is 980 Hz.

### P5. The cloud of directions and its ellipsoid (Γ as inertia)
- **Frame:** a cloud of points, one steering vector per direction on the sphere (projected
  to 3 real axes chosen by Γ's eigenvectors), with its inertia ellipsoid drawn around it.
  Full frame, slowly rotating.
- **Moves:** spacing d shrinks: the cloud collapses from a round ball (d = λ/2, Γ = I) to a
  cigar along (1,1,…,1), with thin wings along the dipole and quadrupole axes.
- **Proves:** Γ = average of a aᴴ over the sphere = the shape of the noise from
  everywhere; its entries are sinc(k d_ij) (two numbers checkable on screen: d = 2 cm,
  1 kHz: kd = 0.37, sinc = 0.98: nearly identical signals).

### P6. Whitening: squash the pancake into a ball
- **Frame:** the ellipsoid of P5 with the target vector a₀ as a bright arrow and the
  current w as a second arrow; numerator and denominator as two bars at the side.
- **Moves:** apply Γ^{-1/2}: the ellipsoid inflates into a sphere, a₀ stretches along the
  thin axes. In the round space the best w is simply a₀ (matched filter); map back and w
  swings toward the thin directions. D read off: 2 mics endfire 1.0 → 4.0 as kd → 0.
- **Proves:** the optimum w = Γ⁻¹a₀ is a generalized eigenvector; D_max = a₀ᴴΓ⁻¹a₀;
  "delay-and-sum is optimal" is exactly "the cloud is already round".

### P7. The eigen-patterns (multipoles fall out)
- **Frame:** three polar patterns side by side, each above its eigenvector drawn as N
  bars: (1,1,1) omni; (−1,0,1) figure-eight; (1,−2,1) four-leaf (cos²-like) pattern.
  Eigenvalue bars beside them in log scale.
- **Moves:** kd decreases; the eigenvalue bars fall at slopes 0, 2, 4 (on a log-log ruler);
  the eigenvector bar shapes freeze into the difference stencils.
- **Proves:** differential microphones are not a trick: they are the eigenvectors of the
  noise. Orders of difference = orders of multipole = powers of (kd). Callback: finite
  differences approximate derivatives; a dipole mic measures the pressure gradient.

### P8. The cardioid as a vector sum of two eigen-patterns
- **Frame:** one large polar plot. Omni circle (monopole) and figure-eight (dipole) drawn
  faint, their sum bright.
- **Moves:** a slider mixes α·omni + (1−α)·dipole; the pattern walks through omni →
  subcardioid → cardioid (α = ½, D = 3) → hypercardioid (α = ¼, D = 4, the 2-mic maximum)
  → figure-eight (D = 3).
- **Proves:** first-order patterns are a 1-parameter family in the 2-D eigen-space; the
  best one (hypercardioid, D = 4 = N²) is a Rayleigh-quotient maximum you can see as the
  tallest point of the D(α) curve drawn beneath.

### P9. The bill: weights blowing up
- **Frame:** the weight vector w drawn as N bars (heights to scale) next to the polar
  pattern, and a noise floor (white hiss) as a rising grey sea below.
- **Moves:** kd shrinks for N = 4 endfire: pattern stays beautiful (D 14.7 → 15.7 → 16),
  but |w| grows 5 → 40 → ~5000 and alternates in sign; the grey sea (self-noise times |w|²)
  rises over the signal. WNG readout: −14, −32, −74 dB.
- **Proves:** superdirectivity costs 1/eigenvalue in noise power. Aiming at a direction
  the cloud is thin in requires dividing by its thinness.

### P10. Orthogonal beams: the DFT fan
- **Frame:** N = 8 beams drawn as a fan of polar lobes, each in its own hue; below, the DFT
  matrix as an 8×8 grid of small phasors.
- **Moves:** one sound sweeps around; exactly one lobe lights at its peak while every other
  is at a null; then the matrix multiplies a snapshot vector and the 8 outputs light up
  as the 8 beam outputs.
- **Proves:** at λ/2 spacing the beams ψ_m = 2πm/N are orthogonal; listening in all of them
  is a change of basis (unitary, invertible, nothing lost). Callback: DFT/roots of unity
  from the viewer's Fourier course.

### P11. Nulls as an orthogonal complement
- **Frame:** C^N cartoon as R³ (N = 3): two unwanted steering vectors as dim arrows, the
  plane they span as a glowing sheet; the target as a bright arrow.
- **Moves:** w is forced perpendicular to the sheet (one line left); among that line pick
  the one with unit gain on the target. The polar pattern beside it shows two exact zeros.
- **Proves:** N mics can place N−1 nulls; each null costs one dimension. This is the cocktail
  -party trick: silence two talkers with three mics.

### P12. The D-vs-WNG frontier (Γ + μI)
- **Frame:** a single curve on a plane, WNG on the x-axis, D on the y-axis; a bead on the
  curve; the matching pattern and weight bars inset beside.
- **Moves:** μ runs from 0 (superdirective, top-left) to ∞ (delay-and-sum, bottom-right);
  the bead slides; the pattern relaxes; the weights shrink.
- **Proves:** there is no free lunch, but there is a smooth menu; adding μI to the matrix is
  "pretend the noise is a bit rounder", which pulls w out of the thin directions.

---

## 4. Ways of seeing each insight

**Direction = vector**
- Phases on N clocks (P1); a point on an N-torus; a sampled complex exponential
  e^{inψ}, i.e. a single "spatial frequency" (callback: Fourier); a column of a
  Vandermonde matrix.

**Beam pattern**
- Dot product / shadow (P3); a walk of arrows (P2); a polynomial in z = e^{iψ} evaluated on
  the unit circle whose roots are the nulls (Schelkunoff); the Fourier transform of the
  aperture weights (the viewer has FT: a uniform aperture → sinc beam, a tapered aperture →
  lower sidelobes, wider beam).

**Directivity**
- Peak over average, 4π I_max / ∫ I dΩ; signal-to-diffuse-noise gain; Rayleigh quotient;
  "how round is the cloud along w"; a weighted Cauchy–Schwarz.

**Why D ≤ N at λ/2**
- Cauchy–Schwarz on |w^H a₀|² ≤ ‖w‖²‖a₀‖² = N‖w‖²; N independent noises averaging down
  (variance /N) while the signal adds coherently; the cloud is a ball and every direction
  catches the same share.

**Superdirectivity**
- Generalized eigenvector; whitening; multipole expansion; finite differences of high
  order (a 3rd-difference of nearly equal numbers loses three digits); ill-conditioning
  (condition number of Γ ~ 1/(kd)^{2(N−1)}); a polynomial forced to have all its roots
  crammed into a tiny arc.

**Steering**
- Rotate w; phase-shift each clock; a time delay per element (true-time delay: one
  delay works at every frequency, which phase alone does not); shift in ψ (the Fourier
  shift theorem).

**Reciprocity**
- G = Gᵀ; swap source and receiver, same number; the transpose of the beamformer is the
  transmitter.

---

## 5. The math

### Introductions this lens needs (from what the viewer has)
- Wavelength, speed of sound (343 m/s), k = 2π/λ, phase delay over a path k·Δr.
- Far field: wavefronts look flat, so the extra path to mic n is n·d·cos θ.
- Complex amplitude of a tone at one frequency (Euler; cos ωt = (e^{iωt}+e^{−iωt})/2).
- Hermitian dot product u^H v (just: conjugate the first, so |v|² is real). The viewer had
  real dot products; one line extends it.
- Expectation of a product = correlation (one sentence: average over many random tones).

### Equations, each paired with a picture
1. a(θ) = (1, e^{−iψ}, …, e^{−i(N−1)ψ}), ψ = kd cos θ. (P1)
2. y = w^H x; for a plane wave from θ, y = s · w^H a(θ). (P2)
3. AF(ψ) = Σₙ e^{inψ} = e^{i(N−1)ψ/2} · sin(Nψ/2)/sin(ψ/2). (P2, geometric series
   callback.) First null at ψ = 2π/N; broadside N = 8, d = λ/2: sin θ = 2/N → 14.5°.
4. Steering: w = a(θ₀) ⇒ |w^H a(θ)| peaks at θ₀. (P3)
5. Diffuse field: E[x xᴴ] = σ² Γ, Γ_ij = sin(k d_ij)/(k d_ij). Derivation in miniature:
   average e^{ik r·u} over the sphere = sinc. (P5) Worked: 2 cm, 1 kHz → 0.98.
6. D(w) = |w^H a₀|² / (w^H Γ w). (P6)
7. λ/2: Γ = I ⇒ D ≤ N, equality at w = a₀. (Cauchy–Schwarz.)
8. Max: w* = Γ⁻¹a₀, D_max = a₀ᴴ Γ⁻¹ a₀; Γw = λ a₀a₀ᴴ w (generalized eigenproblem).
9. Small kd, N = 3: Γ eigenvalues ≈ 3, (2/3)(kd)², (kd)⁴/67.5; eigenvectors (1,1,1),
   (−1,0,1), (1,−2,1). (P7, checked numerically at kd = 0.05.)
10. Endfire limit D_max → N² (Uzkov). Checked: N = 2 → 3.997 at kd = 0.1; N = 3 → 8.99;
    N = 4 → 15.99. Broadside small-spacing gains far less (N = 3 or 4 at kd = 0.1: 2.25).
11. White noise gain WNG = |w^H a₀|² / (w^H w). Delay-and-sum: WNG = N. Superdirective:
    N = 2, kd = 0.5 → −6.7 dB; N = 4, kd = 0.5 → −32 dB; kd = 1.0 → −14 dB.
12. Robust: w_μ = (Γ + μI)⁻¹a₀; D and WNG both monotone in μ. (P12)
13. DFT beams: a(ψ_m) with ψ_m = 2πm/N are orthogonal, a(ψ_m)ᴴa(ψ_l) = N δ_ml. (P10)
14. Nulls: w ⊥ a(θ₁),…,a(θ_{N−1}), w^H a₀ = 1: N linear equations, N unknowns.
15. Cardioid from two omnis: w = (1, −e^{−ikd}) (delay by d/c, subtract):
    pattern ∝ |1 − e^{−ikd(1+cos θ)}| ≈ kd(1 + cos θ) for small kd. D = 3 (4.8 dB).
    Hypercardioid D = 4 (6.0 dB).
16. Continuous limit: D ≈ 2L/λ for a long uniform line (broadside); the bridge from N to L
    is N = L/(λ/2), so "D = N at λ/2" and "D ≈ 2L/λ" are the same statement.

### Numbers the viewer can compute
- kd for 2 cm at 1 kHz: 2π·1000·0.02/343 = 0.37.
- Cardioid on-axis level vs one omni, 1.5 cm spacing: 250 Hz −17 dB, 1 kHz −5 dB,
  4 kHz +5 dB (6 dB/octave). Lifting it back with EQ lifts the mic hiss too.
- Ear-to-ear 17.5 cm: the "λ/2" frequency is 343/(2·0.175) = 980 Hz.
- Half-wavelength array of 8: D = 8 = 9 dB.

### Results they already know, written beside the new ones
- Geometric series (array factor).
- Cauchy–Schwarz (D ≤ N).
- Rayleigh quotient / maximum eigenvalue of a symmetric matrix (D_max).
- Change of basis by a unitary matrix (DFT beams).
- The FT of a box is a sinc (aperture → beam).
- Finite differences approximate derivatives (dipole = gradient).
- Ill-conditioned linear systems from their linear algebra course (small eigenvalues amplify
  errors) ↔ superdirective noise.
- From ODEs: e^{rt} guesses; here e^{ikx} is the guess in space.

---

## 6. Cases to test it on

1. **Two mics, broadside vs endfire, kd from π down to 0.1** (D: 2 → 1 broadside;
   2 → 4 endfire). The smallest array where everything already happens.
2. **Three mics: the first quadrupole** (D_max 9; WNG −46 dB at kd = 0.1). Shows the next
   eigenvalue and its steeper price.
3. **Eight mics at λ/2:** clean beams, Γ = I, D = 8, the DFT fan.
4. **Eight mics at λ (kd = 2π):** grating lobes; the visible window laps twice.
5. **Same array across frequency:** one physical headband array is superdirective at 250 Hz,
   ideal around λ/2, aliased at 4 kHz. The same matrix Γ(kd) deforms with frequency.
6. **Two talkers + one target, three mics:** null-steering two voices (P11).
7. **A coherent interferer vs diffuse noise:** for a single loud interferer R = Γ + σ² b bᴴ;
   MVDR w ∝ R⁻¹a₀ automatically drives a null at b (the rank-one update; Sherman–Morrison).
8. **Mismatch:** mics with 0.5 dB gain error; the superdirective pattern collapses back to
   omni-ish while delay-and-sum barely moves (robustness = small |w|).
9. **The head as array:** two ears 17.5 cm apart, with a sphere between them; steering
   vectors no longer pure phases (level differences grow with frequency). Same algebra,
   a measured a(θ, f).

---

## 7. Connections

**Mathematics**
- Rayleigh quotients, generalized eigenproblems, whitening (Mahalanobis distance; the
  matched filter in colored noise).
- Vandermonde matrices and polynomial interpolation; roots on the unit circle as nulls.
- Prolate spheroidal sequences (Slepian): the best-concentrated beams are eigenvectors of
  a sinc matrix, the same matrix up to a change of interval (to check how far the
  analogy goes before saying it).
- Condition number and numerical linear algebra: superdirectivity is an ill-posed inverse
  problem; diagonal loading is Tikhonov regularization (ridge regression).
- Uncertainty principle: aperture L × beamwidth ≥ about λ; superdirectivity cheats it only
  by spending energy in evanescent/invisible space (the ψ-circle outside the window).
- PCA / Karhunen–Loève: Γ's eigenvectors are the principal components of diffuse noise.
- Spherical harmonics: the continuous version of the multipole eigenvectors (ambisonics).
- MUSIC / subspace methods: signal subspace vs noise subspace; direction finding as
  "which a(θ) is perpendicular to the noise subspace".

**Physical world**
- Hearing aids with two mics per ear (first-order differential, D ≈ 4 max).
- Phased-array radar and 5G beams (DFT/Butler beams).
- Telescopes and interferometers: same Fourier relation between aperture and beam.
- Loudspeaker line arrays at concerts (big L → narrow vertical beam).
- Bats and owls: the head and ears as an evolved array; owls' asymmetric ears.
- Ultrasound imaging: delay-and-sum at every pixel.
- Reciprocity: why a megaphone is also an ear trumpet.

---

## 8. Things that can be heard

1. **Eigen-listening:** a café recording, played through each eigen-beamformer of a
   closely spaced 3-mic array: the monopole is full and loud, the dipole is thin, the
   quadrupole is quiet and bass-less. You hear the eigenvalues fall (equalize to taste to
   hear the shape, then without EQ to hear the level).
2. **The hiss bill:** the same voice through delay-and-sum vs the superdirective weights:
   the background café drops, but a steady hiss rises; turn μ and hear the trade.
3. **Steering by ear:** a ring of talkers; the beam sweeps; each voice comes forward in
   turn while the others recede (real binaural rendering).
4. **Nulling:** two talkers on; a null is placed; one of them vanishes mid-word.
5. **The DFT fan as eight channels:** each beam output as a channel; pan them around the
   listener: the array "decodes" the room into directions.
6. **Grating-lobe confusion:** at high frequency a voice from 30° is heard in the beam aimed
   at −40°; the same aliasing, heard.
7. **The cardioid's bass loss:** 1.5 cm delay-and-subtract on music: thin, quiet bass
   (6 dB/octave), then EQ'd flat with hiss lifted.

---

## 9. Transitions (no hard cuts)

1. P1's N clock faces lift off and lay head to tail: P2.
2. P2's walk length, traced as θ sweeps, unrolls into the polar pattern; the polar pattern
   folds into the shadow picture P3.
3. The torus curve of P3 is sampled at every direction on the sphere; the samples become the
   cloud of P5.
4. The cloud of P5 is squashed into a ball (P6); the axes of the squashing become the bar
   stencils of P7.
5. P7's dipole and monopole patterns slide together into the single polar plot of P8.
6. P8's hypercardioid tightens as N grows; its weight bars grow (P9); the noise sea rises.
7. P9's bead-on-a-knob becomes the frontier curve P12.
8. Back at λ/2, the ball of P5 is cut by N orthogonal axes: each axis lights up as a lobe of
   the DFT fan (P10).
9. The visible window circle of P4 is the same circle as the roots of unity of P10.

---

## 10. Endings

1. **The ledger reassembled:** a(θ) → w^H a → D = |w^H a₀|²/(w^HΓw) → Γ = I ⇒ D ≤ N →
   Γ⁻¹a₀ → N² and its bill 1/λ_min. One line: "directivity is how well one vector can
   lean on the thin directions of the world's noise".
2. **The round ball returns:** the café's noise cloud, whitened into a sphere; the target
   arrow glows; "every beamformer is a matched filter, once you look at the noise the
   right way".
3. **The headband:** the array drawn on a head; frequency sweeps; the cloud morphs from
   pancake (low f, superdirective, hissy) through ball (≈1 kHz) to aliased (high f); the
   chosen weights change with it; the voice from the front stays.
4. **Reciprocity close:** the same beam, run backward: the listening array becomes a
   speaker array throwing sound to the same spot. Transpose.
5. **The eigenvalue staircase:** 1, (kd)², (kd)⁴, … on a log axis, each step a new
   microphone order and one more 6 dB/octave of hiss: "each new direction you lean on is
   one more derivative of the air".

---

## 11. For the headphones

- Design per frequency band: at each band, form Γ(kd) for the actual mic geometry
  (or measure it in a diffuse room), and compute w = (Γ + μI)⁻¹a₀ with μ chosen to keep
  WNG above a floor (e.g. −10 dB to 0 dB given the mics' self-noise). This is the whole
  design recipe in one line.
- Two mics per earcup (1.5–2 cm apart, fore-aft = endfire toward the front) give at most
  D = 4 (6 dB) but pay heavily below ~1 kHz (cardioid −17 dB at 250 Hz for 1.5 cm). Expect
  to let low frequencies fall back toward omni (μ large there).
- Ear-to-ear pair (17.5 cm) is λ/2 at ~980 Hz: good broadside (front/back ambiguous!) gain
  around 1 kHz, grating lobes above. Combine: earcup pairs for fore-aft, cross-head pair
  for left-right.
- Use measured steering vectors with the head present (HRTF-style), not free-field phases:
  the head shadow adds level differences that make a(θ) more distinct at high frequency
  (free extra directivity). Same algebra, measured a.
- Calibrate mic gains/phases; superdirective weights amplify mismatch like self-noise.
- An adaptive MVDR (R⁻¹a₀ with R measured live) nulls a loud nearby talker automatically;
  limit its adaptation with diagonal loading for robustness.
- Keep the binaural cues: output w_L and w_R that share the beam but preserve interaural
  differences for the target, so the wearer still hears where it is (binaural MVDR; to
  check the literature for the exact constraint form).
