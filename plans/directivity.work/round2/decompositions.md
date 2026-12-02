# Round two: decompositions and high dimensions (sub-lens of the linear algebraist)

Prefix HD-. Only additions not already in `map.md`. Where an idea sits next to a map entry, the
entry is named and the difference is said. Numbers marked (checked) were computed with NumPy in
this round (scripts in the session scratchpad; c = 343 m/s, the map's arrays: 1 kHz demo array
N = 8 at λ/2, headband N = 8 at 2.14 cm, head radius a = 8.75 cm). **[HP]** = useful for the
directional headphones.

**What this lens adds to the map.** The map already has a(θ) as a vector, the beamformer as a
dot product, D as a Rayleigh quotient, whitening, the eigen-cliff, multipoles as eigenvectors,
nulls as an orthogonal complement (P107) and the DFT fan (P69). What it lacks is the *curve
itself* as an object with a shape (its self-similarity, its speed, where it closes and crosses
itself, how many dimensions it really uses), the *decompositions* a device is made of (SVD of
the propagation, adjoint against inverse, Gram–Schmidt as the adaptive beamformer, subspaces
for locating), and *high-dimensional geometry* turned into pictures (almost everything is
perpendicular; each null costs a dimension). It also fills three of the map's "short in kind"
gaps: ring arrays round a head (HD-P3, HD-P12), adaptive beams learning and moving talkers
(HD-P4), and the headphone end to end as a budget of dimensions (HD-P5, HD-E2).

**Bridges this lens needs (introduce before use).** The viewer knows real dot products and
change of basis. Before any of the below: (1) the complex dot product aᴴb = Σ conj(aₙ)bₙ, with
one sentence of reason ("conjugate so that a vector dotted with itself is its length squared,
|z|² = z̄z"); (2) "cos of the angle between two complex vectors" = |aᴴb|/(‖a‖‖b‖), the same
Cauchy–Schwarz they know; (3) every 3-D drawing of Cᴺ is a cartoon (a shadow), and the voice
says so once; (4) for the SVD pictures, the SVD itself as "rotate, stretch, rotate" (a matrix
sends some orthogonal inputs to orthogonal outputs, each scaled), which an introductory course
may not have reached: it is a bridge, built from eigenvectors of GᴴG, which they have.

---

## 1. Opening questions (HD-Q)

- HD-Q1 Where a sound comes from is two numbers (two angles). Eight microphones write it down as
  eight complex numbers. Where does the extra room go, and could you use it? (The sky is a thin
  curve in a big space; the room left over is where nulls, averaging and separation live.)
- HD-Q2 Write "straight ahead" and "10° to the left" as arrows in that eight-dimensional space.
  Is "20° to the left" farther from straight ahead than "10°"? Predict, then watch: no, the
  distance rises, falls back and rises again (sidelobes are the curve swinging back toward you).
- HD-Q3 Can two different directions be *exactly the same arrow* to an array? (Yes: when the
  curve crosses itself. A grating lobe is a self-intersection.) Can two different arrays have
  curves of exactly the same shape? (Yes: homometric arrays, Q67; no listening can tell them
  apart.) [Comb crossing]
- HD-Q4 Pick two directions at random in a space of a thousand dimensions. What angle is between
  them? (Almost exactly 90°.) So in an 8-mic array, how alike does a random direction look to the
  one you are listening to? (Mean cos² = 1/8 exactly at λ/2, checked.) Is that the beam?
- HD-Q5 Four people talk at once into four microphones. Can you get each voice back perfectly?
  Five people? Two of the four standing shoulder to shoulder? (A linear system; square and
  invertible, too few equations, nearly singular.) [HP]
- HD-Q6 You silence a vacuum cleaner with a null. What does that cost the voice you want? Predict
  for the cleaner 30°, 10°, 5° from the talker (8 mics at λ/2: nothing, 0.7 dB, 4.7 dB; at 3°,
  8.7 dB; checked). [HP]
- HD-Q7 How many separate "listening channels" does a head-sized ring of microphones have at
  250 Hz, at 1 kHz, at 4 kHz? Guess before the bars rise (about 1–3, 5, 13; checked, HD-M4). [HP]
- HD-Q8 Delay-and-sum is a transpose. Separating voices needs an inverse. When are a matrix's
  transpose and its inverse the same thing, and what does that have to do with λ/2? (When the
  columns are orthonormal: the DFT beams at λ/2.)
- HD-Q9 Two talkers stand 5° apart, well inside one beam of an 8-mic array (its first null is at
  14.5°). The beam hears one blob. Can the array still tell there are two, and where? (Yes, with
  enough quiet and time: subspaces, HD-P7.) [HP]
- HD-Q10 How precisely can a headband of 8 microphones say where a talker is: to 10°, 1°, 0.1°?
  What sets it: the number of mics, how far apart they are, or how loud the talker is? (All three,
  in one formula; the spread of the mics enters squared.) [HP]
- HD-Q11 Run it backwards: can a soundbar make one seat loud and the seat next to it quiet, with
  no wall between? The best answer is an eigenvector.
- HD-Q12 Your two ears give your brain one complex number per frequency: the right ear's sound
  divided by the left's. Each direction lands somewhere on a sphere. Where do "front" and
  "behind" land? (On the same point.) [HP]

## 2. Destinations (HD-D)

- HD-D1 **The sky is a curve in Cᴺ, and the pattern is a distance on it.** Every direction is a
  point a(u) on one curve (the array manifold). The beam pattern is the cosine of the angle
  between the target's point and every other point: beam = same point, null = perpendicular
  point, sidelobe = the curve swinging back, grating lobe = the curve passing through the target
  point again (self-intersection). At λ/2 a line's curve over all real directions exactly closes
  into a loop (the two endfires are the same vector); closer it is an open arc, wider it laps
  itself. (Map has the dot product D16 and the torus P54; new here: pattern as a distance map on
  the curve, aliasing as self-intersection, λ/2 as closure.)
- HD-D2 **Directivity is the reciprocal of how alike a random direction looks.** For delay-and-sum,
  D = 1/⟨cos²∠(a₀, a(Ω))⟩ over random directions Ω. Random unit vectors in Cᴺ have mean cos² =
  1/N exactly; a λ/2 array makes its sky exactly that spread (D = 8.000 for N = 8, any steering),
  closer spacing makes the sky lean together (λ/4: mean cos² 0.240, D 4.16; λ/8: 0.454, D 2.20;
  checked). "In high dimensions almost everything is perpendicular to what you want; a beam is
  the one direction that isn't."
- HD-D3 **A device has as many channels as its propagation matrix has non-tiny singular values.**
  Sky → mics is a matrix G; its SVD pairs a sky pattern with a mic weighting and a gain. For a
  ring of radius a the pairs are the circular harmonics (cos mφ beams, DFT round the ring) and
  the gains are |J_m(ka)|: about 2ka + 1 usable channels in a plane, (ka + 1)² on a sphere (map
  M30). Using channels past that is superdirectivity (dividing by small singular values). An open
  ring has frequencies where a channel goes deaf (zeros of J_m); a rigid head in the middle
  removes them: **the head is a gift to a headband array, not a nuisance**. [HP]
- HD-D4 **Each null costs a dimension.** N mics are N dimensions: the voice takes one, each nulled
  interferer takes one, what is left averages the diffuse noise. On average each null costs
  exactly one mic of white-noise gain (mean WNG = N − K, checked to two decimals for N = 8), and a
  single interferer costs a factor 1 − |ρ|², ρ the pattern's value at the interferer: free on a
  null, 3 dB on the half-power edge, everything inside the beam. Adaptive beamforming is
  Gram–Schmidt: a fixed beam along a₀ plus a canceller that lives only in a₀⊥ (the generalised
  sidelobe canceller), so it can never hurt the voice. For two mics a₀⊥ is the difference pair
  (1, −1): the hearing aid's adaptive null (P106) is the smallest case. [HP]
- HD-D5 **Adjoint against inverse.** Delay-and-sum is Gᴴ (lean on each source); separating sources
  or superdirectivity is G⁻¹ or G⁺ (undo the mixing). They agree exactly when G's columns are
  orthonormal (DFT directions at λ/2: GᴴG = NI, checked). Otherwise the inverse pays 1/σ²_min in
  noise: superdirectivity (one talker against the diffuse sky), separating two close talkers and
  super-resolution are one bill. Diagonal loading (map M25) is the dial between Gᴴ and G⁻¹.
- HD-D6 **Precision is the speed of the curve; beam width is not the limit of "where".** How finely
  an array can locate a talker is how fast a(u) moves: speed k·σ_x·√N, σ_x the RMS spread of the
  mics (Cramér–Rao). And two talkers inside one beam can still be found apart when you know how
  many there are, because their two points span a plane the curve pierces twice (MUSIC). The beam
  width is the limit of *listening* with one fixed weighting, not of *knowing*. [HP]

## 3. Central pictures (HD-P)

Each: **fills / moves / proves**.

- HD-P1 ★ **The self-similarity map (the curve's Gram matrix).** *Fills:* a square heat map, u
  across and u′ up (u = sin θ, both from −1 to 1), colour = |a(u)ᴴa(u′)|/N in prism glow; a small
  polar plot in the corner is one row of it. *Moves:* spacing grows λ/4 → 2λ: the bright diagonal
  band narrows as 1/L (the beam narrowing); exactly at λ/2 two new bright points touch the far
  corners (u = −1 and u = +1 are the same vector: the curve has closed); past λ/2 those points
  grow into parallel bands sliding in from the corners (grating lobes: the curve meets itself);
  at d = λ they run corner to centre. Then jitter the positions: the side bands crumble into a
  grainy fog. Steer: the corner polar plot is just a different row; every row is the same profile
  shifted. *Proves:* the pattern is the curve's similarity to itself; for any line array the map
  depends only on u′ − u (bands always parallel to the diagonal), which is *why* steering is a
  shift (D6) for every layout, regular or not; aliasing is self-intersection. Callback: the
  viewer's Gram matrix AᴴA. (Music analysts draw exactly this "self-similarity matrix" of a song;
  the chorus repeating is a grating lobe.)
- HD-P2 ★ **The equator of the target (concentration of measure).** *Fills:* a sphere with the
  target a₀ at its north pole; a strip on the right showing where random points fall in cos θ.
  *Moves:* in 3-D, random points spread evenly in height (Archimedes again: cos θ uniform, the
  hat box of P63); a dimension dial turns 3 → 8 → 64 → 1000 and the strip's histogram collapses
  onto the equator (density ∝ (1 − t²)^((N−3)/2) for real vectors; for complex, cos² is
  Beta(1, N − 1) with mean 1/N); the sphere is drawn as a cartoon whose points crowd into a
  glowing equatorial belt. Then the array's own directions are dropped in as beads along their
  curve: most land in the belt, a short run lands in the cap (the beam). Meter: mean cos² of the
  beads reads 0.125 for N = 8 at λ/2, the same as random vectors. *Proves:* off-beam sound is weak
  because, in many dimensions, almost every direction is nearly perpendicular to the target; D =
  1/⟨cos²⟩ = N. And the twist: a curve is not a cloud. Random vectors reach the half-power cap
  with probability 2^−(N−1) (0.8% for N = 8, checked); the array's curve must pass through the
  target continuously, so it spends 11% of the sky there (0.886/N, checked). The beam is the
  stretch where the curve is forced to come home.
- HD-P3 ★ **The SVD of a head (channels of a ring).** *Fills:* left, a head from above with a ring
  of 8 (or 32) mic dots at ear height; right, a row of glowing singular-value bars in dB; above
  each bar its sky pattern (a polar rose cos mφ), below it its mic weighting (one wave round the
  ring: a DFT row). *Moves:* frequency sweeps 200 Hz → 4 kHz. The bars rise in pairs as ka passes
  each m, each bar tracing its Bessel curve |J_m(ka)| as a trail (checked: at −10 dB, 1 channel at
  250 Hz, 3 at 500 Hz, 5 at 1 kHz, 9 at 2 kHz, 13 at 4 kHz for 32 mics; 2ka + 1 = 1.8, 2.6, 4.2,
  7.4, 13.8). With only 8 mics the bars stop at 8 and fold back above ~2.2 kHz (ka = 3.5: mode
  aliasing, the ring's grating lobe). Then the open ring's bars dip to nothing one by one (J₀ at
  1.50 kHz, J₁ at 2.39, J₂ at 3.20, J₃ at 3.98 kHz; checked) and a rigid head slides into the ring:
  the dips fill in (rigid-cylinder mode gain never below 0.26 for m = 0, 1 above 300 Hz; checked,
  2-D model). *Proves:* a device's independent directions = singular values above the noise ≈ 2ka
  + 1 in a plane; the circular symmetry makes GGᴴ circulant, so its eigenvectors are the DFT round
  the ring (checked to 10⁻¹⁵); a baffle in the middle is what keeps every channel alive. [HP]
- HD-P4 ★ **Gram–Schmidt cancels the vacuum cleaner (the generalised sidelobe canceller).**
  *Fills:* Cᴺ as a cartoon R³; the voice's vector a₀ bright, the cleaner's vector b, the plane
  a₀⊥ softly shaded; w drawn as a fixed arrow along a₀ plus an adaptive arrow lying in the plane;
  the polar plot below with a voice meter and a cleaner meter. *Moves:* the adaptive arrow slides
  in the plane, step by step (an LMS learner), until w is perpendicular to b; the cleaner's meter
  falls to zero, the voice's never moves (the adaptive part cannot touch a₀); a null lands on the
  polar plot. Then the cleaner walks toward the voice: b swings toward a₀, the adaptive arrow must
  grow to keep up, a hiss meter (‖w‖²) climbs: 0 dB at 30°, 0.7 dB at 10°, 4.7 dB at 5°, 8.7 dB at
  3° (N = 8, λ/2, checked); when b enters the beam the cost runs away. Then the voice walks (a
  moving talker): the fixed arrow slides along the curve and the plane turns with it. *Proves:*
  adaptive nulling is projection, and the constraint is kept by construction (the blocking part
  lives in a₀⊥); the cost of a null is 1/(1 − |ρ|²), the inverse sin² of the angle between the two
  vectors. For two mics the plane is a line and its direction is (1, −1): the difference pair.
  [HP]
- HD-P5 **The budget of dimensions (slots).** *Fills:* N tall slots like a mixing rack, one per
  dimension of Cᴺ, beside the polar plot and a diffuse-noise meter. *Moves:* the voice claims
  slot 1 (bright); interferers walk on one at a time, each claiming a slot and dropping a null
  onto the polar plot; the unclaimed slots glow as "averaging", the noise meter rising a step per
  claimed slot (mean WNG 8, 7, 5.9, 5.0, 4.0, 2.9, 2.0, 1.0 for K = 0…7 random interferers;
  checked). The median falls much faster near the end (4.4 at K = 4, 0.06 at K = 7; checked): the
  last slots are expensive because crowded interferers lean on the voice. At K = 8 no slot is left
  and the next talker leaks through. *Proves:* N mics = one voice + up to N − 1 nulls; each null
  costs one mic of averaging on average; a headband of 8 can cancel a few loud neighbours and
  still average the café, not seven. [HP]
- HD-P6 **The knot unties (how many dimensions the curve really uses).** *Fills:* the manifold of
  8 mics drawn by its three biggest principal axes as a glowing 3-D curve coloured by u (prism
  spectrum along the curve), slowly turning; eigenvalue bars of the sky's covariance beside.
  *Moves:* spacing shrinks λ/2 → λ/16. At λ/2 the 3-D shadow is a tangle that shows only 43% of
  the curve's spread (every axis equal: Γ = I), at λ/4 89%, at λ/8 99.9%: a smooth arc in a plane
  (checked). The bars collapse in step (λ/8: 3.92, 3.02, 0.96, 0.087, 0.003, …). *Proves:* a small
  array's sky lives in about 2L/λ + 1 dimensions; the rest of Cᴺ is empty, and "superdirective"
  means reaching into those empty directions. (Differs from P101, which shows the cloud and its
  whitening; this shows the curve flattening, a picture of effective dimension.)
- HD-P7 **The curve pierces the plane (MUSIC).** *Fills:* the cartoon space with two talkers'
  points on the manifold, the plane they span (signal subspace), its perpendicular (noise
  subspace); below, two spectra over angle: delay-and-sum (one broad hump) and 1/‖P_noise a(θ)‖²
  (needles). *Moves:* the curve is traced point by point; wherever it passes through the plane its
  distance to the plane drops to zero and a needle shoots up. Talkers 5° apart with N = 8 at λ/2
  (first null 14.5°): the beam shows one peak at 2.5°; MUSIC finds 0° and 5° in 200/200 trials at
  10 dB, 20/200 at 0 dB (100 snapshots, uncorrelated talkers; checked). The noise rises: the plane
  wobbles and the needles blunt and merge. *Proves:* locating needs geometry, not width; a curve
  meeting a subspace gives directions finer than λ/L when the noise is low and the count is known.
  Honest note: echoes are correlated copies and break plain MUSIC (they need spatial smoothing);
  say so. [HP: knowing where talkers are, to steer and to null]
- HD-P8 **Adjoint against inverse (two talkers, one parallelogram).** *Fills:* the two talkers'
  vectors as the sides of a parallelogram (their 2 × 2 Gram), and two outputs, "lean" (Gᴴ) and
  "undo" (G⁺), each with a crosstalk meter and a hiss meter. *Moves:* the talkers drift apart in
  angle: the parallelogram opens into a square. Headband, talkers at 0° and 10°: at 1 kHz the two
  vectors are 8.9° apart in C⁸ (|ρ| = 0.988), the inverse costs 16.2 dB of hiss over delay-and-sum;
  2 kHz 10.3 dB; 4 kHz 4.8 dB; 8 kHz 0.7 dB (vectors 67.6° apart; checked). At the DFT angles of a
  λ/2 array the parallelogram is a square and both outputs coincide. *Proves:* the transpose
  leaks, the inverse doesn't but pays 1/(1 − |ρ|²); frequency opens the angle between voices,
  which is why separation is easy high and hard low. Crossing to superdirectivity: the same flat
  parallelogram is the needle ellipse of P100, seen between two voices instead of voice and sky.
  [HP]
- HD-P9 **The speed of the curve (how precisely a headband locates).** *Fills:* the polar plot of
  the headband with the manifold beside it as a curve carrying a tick every 1° of direction; an
  error arc on the polar plot. *Moves:* a talker walks from broadside toward the end of the band:
  in u the ticks are evenly spaced (the curve has constant speed kσ_x, a helix), but in θ they
  bunch near endfire and the error arc widens as 1/cos θ. Then the mics spread to the two ends
  (σ_x up): ticks spread, error shrinks, until the curve starts to lap itself (grating). Numbers
  (checked by Monte Carlo against the bound): headband (σ_x = 4.9 cm), one snapshot, 10 dB per mic:
  ±5.0° at 1 kHz, ±1.3° at 4 kHz broadside, twice that at 60°; K snapshots divide by √K.
  *Proves:* Var(u) ≥ 1/(2·K·SNR·N·k²σ_x²): precision grows with the mics' spread squared, the
  count, the loudness and the frequency squared; spreading buys speed until the curve crosses
  itself. [HP]
- HD-P10 **The two ears on a sphere.** *Fills:* a glowing Riemann sphere (the complex ratio
  p_R/p_L, stereographically projected), a head from above in the corner with a source walking
  round. *Moves:* free field first (two ear points, no head): the ratio is e^(−iωτ), so the point
  rides the equator, and a full walk round the head traces an arc *forwards and back again*:
  front and behind retrace the same arc (the cone of confusion as a curve folding onto itself).
  Pitch rises: the arc lengthens until near 980 Hz (ear points 17.5 cm apart) it wraps the whole
  equator and different directions share a point (ITD aliasing). Then a rigid head appears: the
  arc lifts off the equator toward the louder ear's pole (level difference: about 3, 10, 21 dB at
  300 Hz, 1, 3 kHz in a 2-D rigid-cylinder model; approx., a real head is less), opening into a
  loop, but the front and back points still coincide exactly (checked, 30° vs 150°). A pinna
  bump: they finally peel apart. *Proves:* two mics give one complex number per frequency, so a
  pair's whole knowledge of direction is a point on a sphere; ambiguity is two directions landing
  on one point; more mics add coordinates (C³, C⁴…) and give the points room. (Map W23 has the
  HRTF pair; the sphere picture is new.) [HP]
- HD-P11 **The sound-zone eigenvector (bright seat, dark seat).** *Fills:* a soundbar of 8 drivers
  (5 cm apart) from above, two seats 2 m away with meters, a Rayleigh-quotient readout "bright ÷
  dark". *Moves:* the weights iterate (power iteration on R_dark⁻¹R_bright) and the dark seat's
  meter sinks while the bright one holds; then the seats slide together and the contrast falls.
  Anechoic model with 10 cm seat zones: at 250 Hz, dark seat 20° off, delay-and-sum gives 0.1 dB
  contrast, the eigenvector 26 dB at about 15 dB more drive (approx., model-dependent, checked in
  that model only). *Proves:* "loud here, quiet there" is a generalised eigenproblem; by
  reciprocity it is also the microphone question "most from the front half, least from the back
  half", whose first-order answer is the supercardioid (HD-M8). Run backwards, a listening picture
  becomes a soundbar.
- HD-P12 **The blocking line in C² (the smallest Gram–Schmidt).** *Fills:* two mic dots; the plane
  C² cartooned as the familiar 2-D (w₁, w₂) plane of P100 with the voice vector (1, 1) for a
  broadside talker; the line perpendicular to it drawn bright. *Moves:* the perpendicular line is
  labelled (1, −1): the difference pair; its polar plot (a figure-8 with its null on the voice)
  appears; the adaptive weight slides along it to null a cleaner at 60°. For endfire pairs, the
  blocking signal is the back-facing cardioid. *Proves:* the hearing aid's "C_F − βC_B" (P106) and
  the general canceller are one construction; the differential pair is the orthogonal complement
  of the look direction. [HP]

## 4. Ways of seeing (HD-W)

- HD-W1 **The pattern as a distance.** |AF(θ)| = cos of the angle between a₀ and a(θ) in Cᴺ (the
  Fubini–Study angle of quantum states): beam = distance 0, null = 90°, sidelobe = partial return.
- HD-W2 **The manifold as one orbit (a helix).** a(u) = exp(iuk·diag(x))·1: one diagonal unitary
  rotation group applied to the all-ones vector. Every point of the curve sees the same view, so
  the beam has the same shape wherever it is steered (in u); a ring's symmetry is cyclic
  permutation, hence circulant, hence DFT modes.
- HD-W3 **λ/2 as closure.** The curve over all real directions closes exactly at λ/2 (open arc
  below, lapping above): the same fact as "ψ sweeps one turn" (W16), seen as topology.
- HD-W4 **D as reciprocal similarity.** D = 1/⟨cos²⟩; λ/2 makes the sky as spread as random
  vectors in Cᴺ (second moment), but a curve is not a cloud: continuity forces it through the beam.
- HD-W5 **Adjoint vs inverse.** Every beamformer in the video is a point on (GᴴG + μI)⁻¹Gᴴ between
  Gᴴ (cheap, blurry) and G⁺ (sharp, noisy).
- HD-W6 **Adaptive beamforming as Gram–Schmidt.** Cᴺ = span(a₀) ⊕ a₀⊥; fixed beam plus blocking
  canceller; the constraint can't be broken because the learner cannot leave the plane.
- HD-W7 **A device as an SVD.** Sky patterns in, mic weightings out, a gain each; channel count =
  gains above the hiss; superdirectivity = using the small ones.
- HD-W8 **Separation and resolution as angles between vectors.** Two voices are separable as far
  as their vectors are not parallel; frequency opens the angle; locating is a curve meeting a
  subspace.
- HD-W9 **Two ears as a point of CP¹** (the Riemann / Bloch sphere): one ratio, one point; front
  and back on one point.

## 5. The math (HD-M)

- HD-M1 **D = 1/⟨cos²⟩.** For w = a₀: D = N²/⟨|a₀ᴴa(Ω)|²⟩ = 1/⟨cos²∠(a₀, a)⟩. Random unit vectors
  in Cᴺ: E cos² = 1/N exactly. N = 8: λ/2 0.125 → D = 8.000 (also steered 60°), λ/4 0.240 → 4.16,
  λ/8 0.454 → 2.20 (checked). Valid for delay-and-sum weights only; optimum weights use the
  Rayleigh quotient (map M23).
- HD-M2 **Concentration.** Random complex unit vectors: P(cos² > t) = (1 − t)^(N−1) (Monte Carlo:
  N = 8, t = ½: 0.0080 vs 0.0078). Real vectors in Rᴺ: density of cos θ ∝ (1 − t²)^((N−3)/2),
  uniform exactly at N = 3 (Archimedes). Array N = 8, λ/2: 11.1% of the sky (uniform u) within half
  power (checked).
- HD-M3 **The cost of nulls.** w = P⊥_B a₀/‖P⊥_B a₀‖²; WNG = ‖P⊥_B a₀‖² = N − a₀ᴴP_B a₀. One
  interferer: N(1 − |ρ|²), ρ = AF at the interferer; −3 dB exactly at the half-power edge. N = 8,
  λ/2: 3° −8.7, 5° −4.7, 10° −0.7, 14.5° 0, 20° −0.2 dB. K random interferers: mean WNG = N − K
  (checked; E|ρ|² = 1/N makes K = 1 exact).
- HD-M4 **Ring SVD.** G_mn = e^(ika cos(φ_m − θ_n)); GGᴴ circulant ⇒ eigenvectors DFT round the ring,
  gains ∝ |J_m(ka)| (checked: mode powers 0.633, 1, 0.204, 0.016 vs J_m² ratios at 1 kHz). a =
  8.75 cm: ka 0.40 / 0.80 / 1.60 / 3.21 / 6.41 at 250 / 500 / 1k / 2k / 4k Hz; singular values in dB
  at 1 kHz: 0, 0, −2.0, −6.9, −6.9, −17.9, −17.9 (checked). Open-ring zeros: J₀ 1.50 kHz, J₁ 2.39,
  J₂ 3.20, J₃ 3.98 kHz. Rigid cylinder surface gain 2/(πka|H′_m(ka)|) (Wronskian), never zero.
  Introduce J_m by its integral (1/π)∫cos(mt − x sin t)dt, "the average of one DFT row round the
  ring", which the viewer can read from the picture; no Bessel theory.
- HD-M5 **Cramér–Rao for a line.** Var(û) ≥ 1/(2·K·SNR·‖P⊥ ∂_u a‖²), ‖P⊥ ∂_u a‖² = k²Nσ_x²;
  in θ divide by cos θ. Headband 1 kHz: ±0.088 in u = ±5.0°; 4 kHz ±1.3° (K = 1, 10 dB per mic;
  Monte Carlo ML gives 0.0897 and 0.0225 against bounds 0.0880 and 0.0220; checked).
- HD-M6 **Two-talker separation.** cond(G) = √((1 + |ρ|)/(1 − |ρ|)); inverse's noise over
  delay-and-sum 1/(1 − |ρ|²). Headband, 0° and 10°: |ρ| 0.988 / 0.952 / 0.816 / 0.382, cond 12.8 /
  6.4 / 3.1 / 1.5, cost 16.2 / 10.3 / 4.8 / 0.7 dB at 1 / 2 / 4 / 8 kHz (checked). λ/2 DFT
  directions: GᴴG = NI, so G⁺ = Gᴴ/N (checked).
- HD-M7 **The generalised sidelobe canceller.** w = a₀/N − B w_a, columns of B spanning a₀⊥, w_a =
  (BᴴRB)⁻¹BᴴR a₀/N (least squares, the normal equations from their course); N = 2: B = (1, −1)ᵀ/√2.
  Learned by LMS: w_a ← w_a + μ·(BᴴX)·conj(output).
- HD-M8 **Front-to-back as a generalised eigenproblem.** In the (omni, dipole) basis with u = cos θ
  uniform: maximise wᵀΓ_F w / wᵀΓ_B w → α = (√3 − 1)/2 = 0.366, ratio 13.9 = 11.4 dB (the
  supercardioid); maximise wᵀaaᵀw / wᵀΓw → α = ¼, D = 4 (the hypercardioid) (both checked). Two
  quadratic forms, two "best" mics: the name depends on which noise you divide by.
- HD-M9 **Homometric = isometric.** |a(u)ᴴa(u′)| = |Σ e^(ikxₙ(u′−u))| depends only on the difference
  multiset; {0,1,4,10,12,17} and {0,1,8,11,13,17} give identical maps (difference 4 × 10⁻¹⁵;
  checked): congruent curves.
- HD-M10 **Effective dimension.** Real-PCA share of the top 3 axes of the N = 8 curve: λ/2 0.43,
  λ/4 0.89, λ/8 0.999 (checked); complex Γ eigenvalues λ/4: 2.00, 1.99, 1.94, 1.49, 0.52, 0.06,
  0.002 (checked).

## 6. Cases (HD-C)

- HD-C1 Headband (8 mics, 2.14 cm) on a talker with a vacuum cleaner at 30°, 10°, 5°, 3°: the null
  cost in dB per frequency (cheap high, ruinous low). [HP]
- HD-C2 A ring of 8 mics round a head (a = 8.75 cm) vs a ring in free air: channel counts at 250 Hz
  – 4 kHz, the deaf frequencies of the open ring (1.50, 2.39, 3.20, 3.98 kHz), aliasing above
  ~2.2 kHz; the head-mounted ring keeps every channel. [HP]
- HD-C3 Two talkers 10° apart through the headband: inverse costs 16 dB at 1 kHz, under 1 dB at
  8 kHz. [HP]
- HD-C4 Two talkers 5° and 3° apart, N = 8 at λ/2: one beam blob; MUSIC resolves at 10–20 dB SNR,
  not at 0 dB (5°: 20/200; 3° at 10 dB: 53/200). [HP]
- HD-C5 A café with K = 0…7 loud talkers and 8 mics: the budget of slots (HD-P5). [HP]
- HD-C6 Two ears (free field, then rigid cylinder) at 300 Hz, 1 kHz, 3 kHz on the Riemann sphere.
  [HP]
- HD-C7 A 1000-element random radio array: mean cos² 1/1000, fog at −30 dB, still a beam (the
  concentration picture at scale).
- HD-C8 Soundbar, two seats 20° and 40° apart at 250 Hz – 2 kHz: delay-and-sum contrast vs the
  eigenvector (HD-P11).

## 7. Connections (HD-X)

- HD-X1 Quantum states: a direction to an N-mic array is a state in CP^(N−1); |AF| is the overlap
  |⟨ψ|φ⟩|; two ears are a qubit's Bloch sphere.
- HD-X2 Least squares, the normal equations, QR and Gram–Schmidt (their course) = the generalised
  sidelobe canceller (Griffiths and Jim, 1982, check) inside hearing aids and phones.
- HD-X3 MIMO wireless and spatial degrees of freedom: streams = significant singular values; a
  region's field has about 2ka + 1 degrees of freedom on a circle (Bucci, Franceschetti, check).
- HD-X4 Fisher information and Cramér–Rao; GPS "dilution of precision" (geometry of the receivers
  sets the precision, as σ_x does here).
- HD-X5 Johnson–Lindenstrauss and compressed sensing: random directions are nearly orthogonal, so a
  few talkers in a sparse sky can be found with randomly placed mics (sparse DOA).
- HD-X6 Self-similarity matrices in music analysis (Foote): the song's repeat is the array's
  grating lobe; kernel (Gram) matrices in machine learning.
- HD-X7 PCA / eigenfaces: the sky's principal components are the eigenbeams; Bessel functions as
  the "eigenfaces" of a ring.
- HD-X8 Capon (1969, MVDR) and Schmidt (MUSIC, 1979/1986) (check dates); personal sound zones by
  acoustic contrast control (Choi and Kim, 2002, check).

## 8. Things to hear (HD-H)

- HD-H1 **The canceller learning**: a voice steady throughout, a vacuum cleaner fading over a few
  seconds as the adaptive arrow converges; then the cleaner walks into the beam and hiss swells
  while the voice thins. [HP]
- HD-H2 **One null per slot**: a beam on a talker while 1, 2, …, 7 neighbours are nulled in turn;
  each neighbour disappears and the café's hiss steps up; the eighth talker cannot be removed. [HP]
- HD-H3 **Lean against undo**: two talkers 10° apart through the headband: delay-and-sum hears both
  (one a bit louder); the inverse hears one clean voice in hiss; band-limited to 1 kHz vs 4 kHz,
  the hiss falls by ~11 dB. [HP]
- HD-H4 **Two in one beam**: delay-and-sum steered between two talkers 5° apart (both, blended);
  then MUSIC finds them and a null on each gives each voice alone. [HP]
- HD-H5 **The head ring's channels**: a café through the m = 0, ±1, ±2 channels of a head-mounted
  ring at 1 kHz band: m = 0 full and roomy, ±1 directional (decoded as left/right and front/back),
  ±2 thin and hissy once equalised; with the open ring, a channel drops out at its deaf frequency.
  [HP]
- HD-H6 **The two ears' point**: a click at 30° and at 150° through a rigid-cylinder head (no pinna):
  identical; turn the head 10°: they part.

## 9. Transitions (HD-T)

- HD-T1 The N phase clocks (P26) leave their dials and become N coordinates of one point; θ sweeps
  and the point draws the curve: the stack becomes the manifold.
- HD-T2 The polar plot is drawn by an arrow a(θ) sweeping past a fixed a₀ in the cartoon space, its
  radius the cosine between them: pattern into geometry and back.
- HD-T3 One row of the self-similarity map lifts out and bends into the polar plot; sliding to
  another row is steering.
- HD-T4 The DFT fan (P69) bends round into a ring: the line's Butler beams become the ring's
  circular-harmonic channels and their bars (HD-P3).
- HD-T5 The plane a₀⊥ in C⁸ shrinks to a line in C²: the blocking vector is (1, −1), and the two
  dots of P90 appear (HD-P12).
- HD-T6 The Riemann sphere of the ears projects down onto the complex plane where the ratio is one
  arrow: the two-arrow chain of P14 with N = 2.
- HD-T7 The equatorial belt's dots become the dimmed sources of the diffuse sky (P74); the cap's
  dots are the patch that stays bright.

## 10. Endings (HD-E)

- HD-E1 **The curve in the dark**: the manifold turning in its 3-D shadow, every bead dimmed by its
  cosine to the target; the camera pulls out until the curve is nearly all dark and one short
  bright run remains: "in many dimensions almost everything is perpendicular to what you want; a
  beam is the one place the curve comes home."
- HD-E2 **The headphone's eight slots, allocated**: one for the voice, two for the loudest
  neighbours, five averaging the café; under each slot its cost in dB at 500 Hz and 4 kHz; beside
  it the head ring's channel bars, "this is the room you have to build in". [HP]
- HD-E3 **The dial between transpose and inverse**: one slider μ, the parallelogram, the polar plot
  and the hiss meter: every beamformer in the video lands somewhere on it.
- HD-E4 **Two inside one**: two voices inside one beam, the curve piercing the plane twice, two
  needles: "the beam is the limit of listening, not of knowing where." [HP]
- HD-E5 **Your two ears, my eight**: the Riemann sphere of the ears (front and back on one point)
  beside the ring's bars (3 channels at 500 Hz, 5 at 1 kHz, 9 at 2 kHz): what a headband adds is
  room for the points to stand apart. [HP]

## 11. Crossings (HD-K)

- HD-K1 **HD-P1 self-similarity map × Comb P59 pair matrix and Q67 homometric arrays.** The map's
  rows are the Fourier transform of the pair histogram (co-array), so two homometric arrays give
  identical maps (checked). *Shows* two different rulers drawing the same curve up to rotation.
  *Proves* the power pattern sees only the shape of the curve, never its position: arrays with the
  same differences cannot be told apart by any listening, and the "phase problem" of
  crystallography (X27) is the curve's missing orientation.
- HD-K2 **HD-P4 Gram–Schmidt × Hear P106 null sweeper (and D27).** The back-facing cardioid C_B has a
  null on the front, so it lies in a₀⊥: C_F − βC_B *is* the generalised sidelobe canceller in C².
  *Shows* the hearing aid's one knob β as the adaptive arrow sliding on the blocking line.
  *Proves* the cheap null of D27 and the textbook adaptive beamformer are one construction; the
  null's cost rises as 1/(1 − |ρ|²) when the cleaner nears the voice. [HP]
- HD-K3 **HD-P2 concentration × Geo/Phy P63 Archimedes' hat box.** In 3-D a random direction's
  height is uniform (the hat box); raise the dimension and it piles onto the equator. *Shows* the
  hat box as the one dimension where nothing concentrates. *Proves* why D = N at λ/2 has the same
  1/N as random vectors in Cᴺ: the hat box turns the sky into a uniform phase, and uniform phases
  make the array's sky look random in the second moment.
- HD-K4 **HD-P9 speed of the curve × Arch P109 loop finder.** Locating by the peak reads cos near 0°
  (flat), by the null reads it near 90° (steepest): the curve's speed turned into a meter's slope.
  *Proves* "nulls locate better" is the shape of the cosine; the Cramér–Rao bound is the same slope
  with noise in it.
- HD-K5 **HD-P3 ring SVD × LA P102 eigen-cliff and Hear P95 lanterns.** The cliff's bars seen from
  the sky side: each bar carries the pattern it listens with (cos mφ for a ring, the lanterns for a
  sphere). *Proves* 2ka + 1 (plane) and (ka + 1)² (sphere) are one count of non-tiny singular
  values, and that a superdirective weight is a weight on a bar below the hiss. [HP]

## Wanted additions (for the phasor expert)

A manifold object (a(u) for any layout, drawn by a 3-D projection with beads and a target, plus its
Gram heat map); a singular-value bar strip linked to patterns; a rigid-cylinder (and sphere)
scattering field for a ring on a head; a Riemann-sphere plot of a complex ratio. Closest substitutes
today: `geo.ParametricCurve` (a 3-D projection computed in the script), `linalg.Matrix` as a heat
map, `ctx.field` for the Gram map, `geo.ParametricSurface` for the sphere.
