# Round two: spherical and differential geometer, 2-D and ring arrays (SG)

Lens: the beam as a patch on the sphere of directions; planar arrays and the 2-D Fourier
transform; rings, Bessel functions and 360° steering; spherical arrays and spherical
harmonics; the head as a scattering sphere; curved arrays; solid angle. Only additions not
already in `map.md`. Ids `SG-`. Map ids cited where an idea builds on one.

All numbers below were computed with NumPy/SciPy for this file (c = 343 m/s, head radius
a = 8.75 cm, λ/2 spacing unless stated); flagged **(checked)**. Anything not computed is
flagged **(check)**. Headphone-relevant ideas carry **[HP]**.

## 0. Corrections and resolutions for the map

- **M16 "planar grids not exactly N (check)" is resolved, and the answer is a surprise.** A
  free-standing N×N grid at λ/2, broadside, delay-and-sum: D = 5.11 (2×2), 22.4 (4×4), 94.1
  (8×8), 216 (12×12), i.e. D/N_elements = 1.28, 1.40, 1.47, 1.50 → π/2. A flat array gets
  **more** than one unit of D per element; steered, the 8×8 falls to 81.0 at 30° and 40.7 at 60°
  (≈ (π/2)N cos θ₀). Line arrays at λ/2 stay exactly N (8.000). (checked) See SG-D1.
- **P53 "hex tolerates ~13% wider spacing"**: the grating-free spacing for any steering is
  λ/√3 = 0.577λ for a triangular (hex) lattice against λ/2 for a square one: **15.5% wider
  spacing, 13.4% fewer elements** for the same aperture. (checked)
- **M22 J₀ first zero "~0.38λ (check)"**: J₀(kd) = 0 at kd = 2.405, d = 0.383λ. (checked)
- **P110 "ILD 0 → ~15–20 dB"**: a rigid sphere with ears at ±90° gives at most about 11–13 dB
  (3–8 kHz), and **less at 90° than at 60°** (the bright spot, SG-P9). Real heads with pinnae
  and ears set back reach more (check against measured HRTFs before narrating 15–20).
- **D5 / M15 "D ≈ 41 253/(θ°φ°)"**: that constant is the flat-top cap. A uniform aperture's
  real constant is **32 400**, a Gaussian beam's **36 400** (SG-D8). (checked)
- **C36 spherical array**: an open (transparent) sphere goes deaf at Bessel zeros; the rigid
  sphere the map assumes does not. Say which (SG-D6).

---

## 1. Opening questions (SG-Q)

- SG-Q1 **Why is the best microphone for 3-D sound shaped like a football?** Thirty-two
  capsules on a 4.2 cm ball, one per face of a truncated icosahedron (the em32; face layout
  check). What does a ball know that a row cannot? [HP]
- SG-Q2 **Eight mics, one headband: in a row across the forehead, or in a ring round the
  head?** Predict which hears a voice better at 1 kHz. (Free field, delay-and-sum: ring
  D = 4.0; row broadside 1.3, endfire 2.2 from map M25. checked) [HP]
- SG-Q3 **Fill a shoebox with 64 mics, or lay the same 64 flat on its lid?** Which beams
  harder? (4×4×4 cube at λ/2: D = 27.8; 8×8 sheet: 94.1. checked)
- SG-Q4 **A flat array of 64 mics: can its directivity beat 64?** Everyone who has met
  "D ≤ N" predicts no. (94. checked)
- SG-Q5 **Bend a straight row of speakers into an arc: does the beam get narrower, wider, or
  stop caring about pitch?** (It stops caring: SG-C6.)
- SG-Q6 **A ring of mics round your head: is your head in the way, or is it helping?** (It
  helps: an open ring goes deaf at certain notes; a solid head fills them in. SG-D6.) [HP]
- SG-Q7 **A sound comes from exactly your right. Is your left ear in the deepest shadow?**
  (No: the far point of a sphere is a bright spot; the deepest shadow is about 30° either side
  of it. SG-P9.) [HP]
- SG-Q8 **A smart speaker's ring of mics can turn its beam to any compass point; why can it
  never tell the ceiling from the floor?** (A flat ring is mirror-symmetric in its own plane.)
  [HP]
- SG-Q9 **Every antenna book says D ≈ 41 253/(θ°·φ°). Why is it about 25% too generous for
  every real beam?** (SG-D8.)
- SG-Q10 **A lighthouse paints a stripe round the horizon, a searchlight a spot. What does a
  line paint on the sky, what does a ring paint, what does a ball paint?** (Band or cone;
  a fat ring of rings; a spot anywhere.)
- SG-Q11 **Can a flat array be silent in a single direction and nowhere near it?** A row's
  silences are whole cones; a flat grid's are lines; jiggle the grid and the lines break into
  single points, each with the sound's phase turning round it. (SG-D9.)
- SG-Q12 **How many directions can you tell apart by timing alone, and are they spread evenly
  over the sky?** (By straight-line ITD, exactly evenly: Archimedes on the head, SG-D10.) [HP]
- SG-Q13 **Your head is a ball 17.5 cm across. At what pitch does it start to have an
  opinion about direction, and what happens every 624 Hz after that?** (SG-D7.) [HP]

---

## 2. Destinations (SG-D)

- SG-D1 ★ **Archimedes is exact for a line and fails for a plane.** A line's pattern depends
  on one direction cosine u, and the hat box makes u uniform on the sphere, so Parseval gives
  D = N exactly at λ/2. A flat array's pattern lives on the disc (u, v), the sphere seen from
  far above (orthographic projection), and that map squashes the rim: dΩ = du dv/cos θ. The
  period cell of a λ/2 grid is a 2×2 square; a broadside beam spends its whole budget at the
  centre, where the squash is 1, and the corners of the square (21.5%) are not real
  directions at all. Result: D → (4π/(2·4))·N = (π/2)N broadside, falling as cos θ₀ when
  steered (the array looks smaller from the side). (checked: 94.1, 81.0, 40.7 for 8×8 at 0°,
  30°, 60°)
- SG-D2 **Directivity grows with outline, not with count.** The same 64 mics as a 4×4×4 cube
  give D = 27.8 broadside (45.5 along the diagonal), as an 8×8 sheet 94.1. At λ/2 the inner
  mics add no beam; a beam is made by how wide the array looks from the target, its projected
  area. (The cube's superdirective maximum a₀ᴴΓ⁻¹a₀ is 63: the extra layers are spent on
  options, front/back and nulls, not on width.) (checked)
- SG-D3 **Bend a line and D stays; bending only moves where the beam goes.** A dense ring of
  radius R steered in its plane has D ≈ 2kR = 2·(circumference)/λ, the straight wire's 2L/λ
  (kR = 2, 4, 8, 16, 32: D = 4.5, 8.4, 17.1, 33.4, 65.6). With λ/2 spacing round the rim that
  is D ≈ N again. The ring buys what the line cannot: its in-plane pattern J₀(2kR sin(Δφ/2))
  turns to any azimuth without fattening (steering is a rotation); it pays with high side
  rings (−7.9 dB, the first trough of J₀) and an up/down mirror. (checked) [HP]
- SG-D4 ★ **Beams come from flatness; coverage comes from curvature.** At high frequency
  a curved source sends to each direction mainly from the one patch that faces it, and the
  brightness there is λ × (radius of curvature of that patch) in 2-D, λ²R₁R₂ in 3-D
  (stationary phase; checked on an ellipse to within 6–8%). A flat patch has infinite radius:
  all its points face one way, and that is a beam. A circle has the same radius everywhere:
  even coverage over the angle it spans, whatever the pitch. A 60° arc of radius 1 m keeps a
  −6 dB width of 50–58° from 500 Hz to 16 kHz, where a straight 1 m line goes from 20° to 2°.
  Concave curvature focuses (the dish, the mirror). (checked)
- SG-D5 ★ **Every shape of array has a window, written in its own Fourier basis.** Line: the
  segment |u| ≤ 1 (map P37). Plane: the disc u² + v² ≤ 1 inside a lattice of copies. Ring:
  the circular harmonics e^{imφ} with |m| ≲ kR, because a plane wave puts J_m(kR) of itself on
  mode m and J_m dies fast past m ≈ kR. Sphere: the spherical harmonics with n ≲ ka, through
  j_n(ka) ≈ (ka)ⁿ/(2n+1)!!. The counts are the familiar ones (2L/λ; 4πA/λ²; 2kR + 1;
  (ka + 1)²) and superdirectivity is, in every shape, reaching for modes outside the window.
  (checked) [HP]
- SG-D6 ★ **A solid head is a free upgrade, not an obstacle.** An open ring or sphere of mics
  (in free air) hears mode n with strength j_n(ka) (sphere) or J_m(kR) (ring), and these
  have zeros: an open head-sized sphere's omni channel goes deaf at 1.96 kHz (j₀ zero),
  its dipole channel at 2.80 kHz; an open 9 cm ring's omni mode at 1.46 kHz. On a rigid
  sphere the strength is i/((ka)² h_n′(ka)), which never vanishes. Real spherical arrays are
  rigid for this reason; a headband sits on one. (checked) [HP]
- SG-D7 **624 Hz three times.** For a = 8.75 cm, ka = 1 at 624 Hz: it is where the head starts
  to cast a shadow (map D31), where the first-order mode (left/right/front/back) becomes
  cheap, and where first-order Ambisonics' sweet spot (kr ≈ 1) shrinks to the size of a head.
  Each further order switches on about 624 Hz higher (1.25, 1.87, 2.50 kHz). One number, the
  head's size in wavelengths, runs all three. (checked) [HP]
- SG-D8 **The sky has 41 253 square degrees, but a real beam only gets 32 400 of them.** The
  rule D ≈ 41 253/(θ°φ°) treats the beam as a flat-topped patch. A Gaussian beam's constant is
  36 400; a uniform aperture's is 32 400 (= 4π(0.886·57.3)²), because its beam has a soft
  shoulder and side lobes. Worked: 8×8 at λ/2, half-power 12.8°: the flat-top rule says 126,
  the 32 400 rule 99, the true value 94. (checked)
- SG-D9 (Feel) **Silences have a shape that depends on dimension.** A line's silences are
  cones (map W5); a square grid's are lines crossing in the (u, v) disc; a generic flat array's
  are single points, each a whirl round which the phase turns once (a vortex). On the closed
  sphere of directions the whirls come in opposite pairs, total turning zero. (checked:
  random 10-mic 3-D array, 4 of each sign; a jittered 4×4 breaks its null lines into isolated
  whirls)
- SG-D10 **The ears draw the sky in their own spherical coordinates, and Archimedes makes them
  fair.** Put the sphere's pole through the two ears: ITD depends only on the latitude about
  that pole (cones of confusion are latitude circles, map D32). With the straight-line model
  ITD = (2a/c) sin(lateral angle), the hat box makes ITD uniformly distributed over all
  directions: every microsecond covers the same area of sky. 0.51 ms / 10 µs ≈ 51 equal
  bands. (Woodworth's wrap-round model bunches them toward the middle.) (checked) [HP]

---

## 3. Central pictures (SG-P)

Each: **fills / moves / proves**.

- SG-P1 ★ **The squashed sky (globe onto disc).** *Fills*: a glowing hemisphere of directions
  over a flat 8×8 array, an equal-area latitude mesh on it, the disc (u, v) below, a D
  counter. *Moves*: the hemisphere lowers straight down onto the disc; the mesh's equal tiles
  crowd into thin crescents at the rim; the beam is a fixed round blob on the disc; steering
  slides the blob toward the rim, and lifted back to the globe it stretches into an ellipse,
  then a smear at the horizon; the counter reads 94 → 81 → 41. *Proves* SG-D1: the array
  sees the sky orthographically; D counts it by area; their mismatch is cos θ₀.
- SG-P2 ★ **The prism disc: a planar pattern in domain colouring.** *Fills*: the visible disc
  with AF(u, v) in prism hue (phase) and brightness (|AF|), the periodic copies outside it in
  dim glow (a square lattice of copies for a square grid, a hexagonal one for hex). *Moves*:
  frequency grows the disc relative to the lattice; a copy's bright centre crosses the rim
  (a grating lobe enters) sooner for the square than for the hex lattice; steering slides
  the lattice; for a uniform square grid the zeros are straight dark lines crossing; a slider
  jitters the weights by 5% and each crossing snaps into colour pinwheels. *Proves* 2-D
  grating lobes as lattice points entering a disc (SG-M2), hex's 15.5% margin, and SG-D9.
  Ties to the `prism_primes` look directly: this is domain colouring with a physical meaning.
- SG-P3 **Cube to lid.** *Fills*: 64 beads in a 4×4×4 cube, its 3-D pattern balloon above
  (map P62's glass ghost sphere kept), D counter. *Moves*: the beads flow, layer by layer,
  out of the box into one 8×8 sheet; the balloon's finger lengthens and thins; D 27.8 →
  94.1. Reverse with the target along the diagonal (45.5). *Proves* SG-D2: projected
  outline, not count, buys the beam.
- SG-P4 ★ **Bending the line (curvature dial).** *Fills*: a row of 32 beads with its field and
  polar curve, a curvature dial, a frequency dial, a D counter. *Moves*: curvature 0 → arc →
  half ring → full ring; the broadside pancake swings into a fan, then the ring's 360° pattern;
  D stays near 2L/λ throughout; then at a fixed 60° arc the frequency sweeps 500 Hz → 16 kHz
  and the coverage holds while a ghost of the straight line beside it narrows 10×. *Proves*
  SG-D3 and SG-D4: bending redistributes the beam without changing its budget, and curvature
  makes coverage independent of pitch.
- SG-P5 **The Gauss-map painter.** *Fills*: a curved source outline (an ellipse arc) with its
  outward normals as needles; the sky as a circle round it. *Moves*: each needle flies out to
  the point of the sky it faces and drops a grain of light; grains pile into a brightness
  ring whose height follows the radius of curvature; flatten a segment of the curve and its
  needles become parallel and pile into one spike: a beam; a frequency dial blurs the pile by
  λ/size. *Proves* SG-D4 (I ≈ λR) with no integral on screen until the voice asks for it.
- SG-P6 ★ **The ring's phase cosine (Jacobi–Anger seen).** *Fills*: a ring of 8 mic beads,
  each with a phase clock (map P26's clocks bent into a circle); a plane wave crossing.
  *Moves*: the clock hands, read round the ring, rise and fall as a cosine of position
  (phase = kR cos(φ − φ_s)); the ring unrolls into one period of e^{ikR cos φ}; its Fourier
  bars rise beneath, heights J_m(kR); frequency up: more bars light, roughly m ≲ kR
  (at 1 kHz, R = 9 cm: 0.43, 0.57, 0.27, 0.08, 0.02 for m = 0…4); the wave turns: the bars'
  phases rotate, heights stay. *Proves* the ring's window (SG-D5) and gives the Bessel
  function its definition: "the m-th Fourier coefficient of the ring's phase cosine".
- SG-P7 **The ring lighthouse.** *Fills*: top view, a head outline with an 8-bead headband
  ring, the in-plane pattern (J₀ with its fat side rings), a width readout. *Moves*: the
  weights rotate round the ring like a lit stripe; the beam turns a full 360° with constant
  width (a line beside it fattens and folds at endfire); then the camera tilts down to the
  side: the balloon is a mirror image above and below the band; a talker above and one below
  light identically. *Proves* steering on a ring is rotation (circulant weights), the
  sidelobe price (−7.9 dB), the up/down mirror (SG-Q8). [HP]
- SG-P8 ★ **Open sphere against solid head.** *Fills*: two head-sized spheres side by side, a
  wireframe one (mics in free air) and a solid one (mics on a rigid ball), each with five
  lanterns for orders 0–4 (map P95's lanterns), brightness = mode strength. *Moves*: a chirp
  100 Hz → 8 kHz: on both, lanterns light in turn near ka = n (every 624 Hz); on the
  wireframe the omni lantern blacks out at 1.96 kHz and the dipole at 2.80 kHz, then relight;
  on the solid head nothing blacks out. *Proves* SG-D6 and SG-D7. [HP]
- SG-P9 **The bright spot behind the head.** *Fills*: top view of a rigid sphere in a plane
  wave from the right, the field glowing round it, the surface pressure drawn as a ring of
  light on the sphere, an ILD meter. *Moves*: creeping waves slide round the top and bottom
  of the ball and meet at the far point in step: it lights up (3 kHz: +1.2 dB there, −6.0 dB
  30° away); the source then moves from the front to the side, and the ILD meter rises to
  about 11 dB near 60° and falls to 4 dB at 90° (3 kHz). *Proves* the head's level cue is
  not monotone, and why: two paths of equal length meet at the antipode (the acoustic Arago
  spot). (checked; real ears sit behind the 90° line, which softens it: check) [HP]
- SG-P10 ★ **The tiled sky.** *Fills*: a sphere of directions round a head, tiled with beam
  patches, a tile counter, a frequency dial. *Moves*: as f rises the tiles divide like cells:
  1 → 4 → 9 → 16 → 25, one division per 624 Hz for a head-sized array; each tile is the
  equivalent cap of the best order-n beam (n = 1: cap 60°, null at 109.5°; n = 4: cap 23°,
  null at 43.9°); a talker's tile lights. At n = 4 the 32 faces of a football appear under
  the 25 tiles: one mic per tile and some spare. *Proves* "D counts patches" on the sphere,
  (n + 1)² as the number of mics needed, and frequency as the thing that buys tiles. [HP]
- SG-P11 **The fair globe of the ears.** *Fills*: a globe with its pole through the ears,
  latitude bands of equal ITD step (10 µs), the hat-box cylinder faint round it. *Moves*: the
  bands are projected sideways onto the cylinder and are seen to be equal heights, hence equal
  areas (P63 with the axis turned to the ears); a source slides round one band, the ITD clock
  frozen (cone of confusion); then Woodworth's wrap-round bends the bands so they bunch at the
  equator. *Proves* SG-D10. [HP]
- SG-P12 **The headband's wavefront sag.** *Fills*: a 15 cm headband line, a talker at a
  distance dial, the spherical wavefront touching three beads, an arrival-time parabola,
  phase readouts at 2 and 8 kHz. *Moves*: the talker walks from 0.5 m to 2 m; the sag
  shrinks 5.6 → 2.8 → 1.4 mm (16, 8, 4 µs); at 8 kHz that is 47°, 24°, 12° of phase, at 2 kHz
  12°, 6°, 3°; the three-bead second difference reads L²/(4r). *Proves* that a headband can
  hear distance (focus) only in the treble, and at 1 m must focus there. (checked) [HP]
- SG-P13 **The beam's footprint in three dimensions of array.** *Fills*: three globes, a line,
  a sheet, a ball under each. *Moves*: the frequency rises together; the line's footprint is a
  band (or near endfire a cap) thinning in one direction only, area ∝ λ/L; the sheet's a spot
  thinning in two, area ∝ (λ/L)²; the ball's a spot that can sit anywhere. *Proves* SG-W1: a
  line squeezes the sky once, a plane twice, and only the ball does it in every direction.

---

## 4. Ways of seeing (SG-W)

- SG-W1 **D as a footprint on the sphere, by the dimension of the array**: line → band, area
  2π·(λ/L), D ≈ 2L/λ; plane → spot, area ∝ (λ/L)², D ≈ 4πA/λ² with a baffle, 2πA/λ² free-standing; sphere →
  a spot in any direction, D ≤ (ka + 1)². Directivity grows like size to the power of the
  number of directions the array is long in.
- SG-W2 **The window in three shapes** (SG-D5): a segment, a disc, a ladder of modes.
  "Outside the window" means, respectively, |u| > 1, the lattice copies past the rim, m > kR,
  n > ka. One sentence covers all: the array can make any pattern; the air only carries the
  part inside.
- SG-W3 **The Bessel function as a Fourier coefficient**: J_m(z) = (1/2π)∫e^{i(z cos φ − mφ)}dφ,
  the share of mode m in a ring's view of a plane wave. And, the same line read aloud, FM
  synthesis: a tone whose phase wobbles as β cos φ has sidebands J_m(β) (SG-X3).
- SG-W4 **Steering is the array's symmetry**: line → a shift in u (shape changes: 1/cos θ₀);
  plane → a slide in the disc (spot stretches); ring → a rotation (exact for 360°/N steps,
  circulant weights; at 2 kHz D 7.27 on a mic vs 7.36 between mics, at 8 kHz 6.83 vs 8.67
  once it aliases: checked); sphere → any rotation, shape unchanged. The more symmetric the
  array, the less steering costs.
- SG-W5 **Curvature is built-in delay**: an arc of chord L and radius R is a straight line
  with a quadratic delay of sag L²/(8R); a convex arc is the near-field focus (map P24) run
  backwards, a concave arc is the focus. Bending a line is steering each piece of it
  separately.
- SG-W6 **The head is a rigid-sphere array with two capsules**; a headband is the same
  sphere with eight. Every number for spherical arrays (orders, ka, mode strength) is a
  number about the person's own head.
- SG-W7 **Nulls as topological defects**: cones (1-D), crossing lines (separable 2-D),
  vortices (generic 2-D and on the sphere, signed ±1, summing to 0 on the closed sphere).
- SG-W8 **Two maps of the same sky**: the orthographic disc (how a flat array sees it) and
  Lambert's equal-area cylinder (how D counts it; Archimedes' hat box is exactly Lambert's
  1772 cylindrical equal-area map). The line array sees the cylinder's axis directly, so its
  two maps agree; the flat array does not.

---

## 5. The math (SG-M)

Each with the picture that earns it.

- SG-M1 **Orthographic Jacobian** (SG-P1): u = sin θ cos φ, v = sin θ sin φ ⇒ dΩ =
  du dv/cos θ, cos θ = √(1 − u² − v²). Parseval on the period cell (area (λ/d)² = 4 at λ/2):
  ∬|AF|² du dv = 4N. A broadside beam's energy sits at cos θ ≈ 1, counted on both faces:
  D ≈ 4πN²/(2·4N) = (π/2)N; steered, ×cos θ₀. Worked: 8×8: 100 predicted, 94.1 true; 30°: 81.0;
  60°: 40.7. Baffled one-sided: πN = 4πA/λ² with A = N(λ/2)² (Kraus' aperture gain, map M17).
  (checked)
- SG-M2 **The 2-D array factor is a 2-D DTFT**; a square grid's separates, AF = AF_x(u)AF_y(v)
  (pattern multiplication, map P48); copies sit on the reciprocal lattice, spacing λ/d.
  Grating-free for any steering: square d ≤ λ/2; triangular d ≤ λ/√3 = 0.577λ. Area per
  element 0.25λ² vs 0.289λ²: 13.4% fewer elements. An N×N DFT (Butler) beam set at λ/2 tiles
  the 2×2 square; only those inside the disc are real: 47 of 64 for 8×8, 795 of 1024 for 32×32,
  → π/4. (checked)
- SG-M3 **Jacobi–Anger and the ring** (SG-P6): e^{iz cos φ} = Σ i^m J_m(z)e^{imφ} (checked to
  10⁻¹⁵ at z = 3.3). Delay-and-sum on a continuous ring, in-plane: AF = J₀(2kR sin(Δφ/2)),
  from cos(φ − φₙ) − cos(φ₀ − φₙ) = −2 sin(Δφ/2) sin(…) (checked against N = 32 to 10⁻¹⁵).
  First null 2kR sin(Δφ/2) = 2.405; first side ring J₀ = −0.403, −7.9 dB. Worked, R = 9 cm:
  kR = 0.82, 1.65, 3.30, 6.59 at 0.5, 1, 2, 4 kHz; first null none, ±94°, ±43°, ±21°. (checked)
- SG-M4 **Ring phase modes**: rotational symmetry makes every ring matrix circulant, so the
  DFT diagonalises it (map X10); in a 2-D diffuse field the noise eigenvalues are exactly
  N·Σ_q J_{m+qN}(kR)², in ± twins (8 mics, 9 cm, 500 Hz: 5.61, 1.14 ×2, 0.052 ×2, 0.001 ×2, …).
  Modes up to |m| ≤ (N − 1)/2 need N ≥ 2kR + 1: 8 mics at 9 cm are clean to ~2.1 kHz.
  Open ring deaf where J_m(kR) = 0 (omni mode, 9 cm: 1.46 kHz). Free-field D for that ring
  (delay-and-sum): 1.71, 4.02, 7.27, 7.43 at 0.5, 1, 2, 4 kHz. (checked) [HP]
- SG-M5 **Spherical expansion** (SG-P8): e^{ik·r} = Σ(2n + 1)iⁿ j_n(kr) P_n(cos γ); order n has
  2n + 1 shapes, (n + 1)² in all (map P94); j_n(x) ≈ xⁿ/(2n + 1)!! for x < n (j_n(n/2):
  0.16, 0.062, 0.028, 0.014 for n = 1…4). Rigid sphere: the bracket j_n − j_n′h_n/h_n′
  collapses by the Wronskian to i/(x²h_n′(x)), never zero. Worked, em32-sized (a = 4.2 cm), mode
  strength of orders 1–4 below the omni: 1 kHz 7, 22, 41, 62 dB; 2 kHz 1, 7, 20, 35 dB; 4 kHz
  all within ~8 dB; 200 Hz 22, 52, 84, 119 dB. "Order n arrives at ka ≈ n, and each order below
  that costs about 20 dB more." Rule-of-thumb aliasing kR = n: 5.2 kHz for order 4. (checked) [HP]
- SG-M6 **Best order-n beam** (SG-P10): Σ_{l≤n}(2l + 1)P_l(cos γ) gives D = (n + 1)² (1, 4, 9,
  16, 25: checked), first null 109.5°, 73.1°, 54.9°, 43.9° for n = 1…4 (n = 1 is the
  hypercardioid, map M18), equivalent cap cos α = 1 − 2/(n + 1)² (n = 4: 23.1°). (checked)
- SG-M7 **Sky constants** (SG-D8): 4π sr = 41 252.96 deg²; Gaussian beam 36 407; uniform
  aperture 4π(0.8859·57.30)² = 32 376. (checked)
- SG-M8 **Stationary phase on a curve** (SG-P5): far field from a curved source,
  |∫e^{ik û·r(s)}ds|² ≈ λR(φ), R the radius of curvature where the normal is û; the
  integral near that point is the Fresnel integral ∫e^{iks²/2R}ds = √(λR)e^{iπ/4} (checked
  numerically: 0.702 vs 0.707). On an ellipse 60λ × 30λ: I/(λR) = 1.08, 1.03, 0.94, 0.94 at
  0°, 20°, 40°, 60° (edge ripple). 3-D: λ²R₁R₂ = λ²/K, K the Gaussian curvature (standard;
  not computed). (checked in 2-D)
- SG-M9 **Wavefront sag and range** (SG-P12): extra path at x is ≈ x²/(2r); sag over a line L
  is L²/(8r); second difference across three mics L²/(4r). Headband L = 15 cm: 2.8 mm at
  1 m = 8.2 µs = 24° at 8 kHz, 6° at 2 kHz. (checked) [HP]
- SG-M10 **Ambisonic sweet spot** (run backwards, SG-E2): order n reproduces a plane wave
  within kr ≲ n: order 1 at 1 kHz, 5.5 cm; covers a head (8.75 cm) up to 624·n Hz; a head at
  4 kHz needs order 7 (64 channels), at 8 kHz order 13 (196). (checked arithmetic; rule
  standard)
- SG-M11 **Vortex count** (SG-D9): for a smooth complex pattern on the closed sphere the
  windings of its zeros sum to 0 (checked once: 4 + 4 −, random 10-mic array). A plane wave
  sum has no reason to vanish on a curve unless the array is separable or a line.
- SG-M12 **Rigid-sphere surface pressure** (SG-P9): p(γ) = Σ(2n + 1)iⁿ [i/(x²h_n′(x))] P_n(−cos γ),
  γ from the source direction. Worked, a = 8.75 cm, ears at ±90°: ILD at azimuth 30°, 45°, 60°,
  90°: 1 kHz 4.9, 5.3, 4.3, 2.8 dB; 3 kHz 6.1, 7.4, 11.2, 4.2; 8 kHz 7.9, 11.0, 12.9, 6.1.
  Far-point level at 1 / 3 / 8 kHz: +0.9, +1.2, −0.2 dB, against −0.8, −6.0, −7.1 dB 30° from it.
  Facing point +3.7 to +5.9 dB (pressure doubling at high f). (checked)

---

## 6. Cases (SG-C)

- SG-C1 **8×8 at λ/2, free-standing**: D 94.1 (> 64); half-power 12.8°; flat-top rule 126,
  32 400 rule 99; DFT beams 47 of 64 visible; steered 30°/60°: 81.0/40.7. (checked)
- SG-C2 **64 mics as a cube vs a sheet**: 27.8 (broadside), 45.5 (diagonal), max 63 (cube)
  against 94.1 (sheet). (checked)
- SG-C3 **Headband ring, 8 mics, R = 9 cm, free field**: D 1.7, 4.0, 7.3, 7.4 at 0.5, 1, 2,
  4 kHz; first null ±94° at 1 kHz, ±43° at 2 kHz; chord spacing 6.9 cm (λ/2 at 2.5 kHz),
  phase modes clean to ~2.1 kHz; up/down mirror. With the head inside, the numbers change
  (rigid-sphere scattering): compute with SG-M12 before quoting. (checked free field) [HP]
- SG-C4 **em32-like ball** (32 capsules, a = 4.2 cm, rigid): order 4, D up to 25 (14 dB);
  orders arrive at 1.3, 2.6, 3.9, 5.2 kHz (ka = n); aliasing ~5.2 kHz by kR = n (vendors
  quote higher: check); low-frequency noise per SG-M5. [HP]
- SG-C5 **Open head-sized sphere** (a = 8.75 cm, mics in free air): omni deaf at 1.96 and
  3.92 kHz, dipole at 2.80 kHz, quadrupole at 3.60 kHz. em32-sized open: omni deaf 4.08 kHz.
  (checked)
- SG-C6 **60° arc, R = 1 m, uniform drive**: −6 dB width 50, 54, 52, 56, 56, 58° at 0.5, 1, 2,
  4, 8, 16 kHz; tapered to zero at the ends: 69° at 500 Hz, then 37–40° from 1 to 16 kHz.
  Against a straight 1 m line: 20° at 1 kHz, 2° at 10 kHz (map M7). (checked) The concert
  J-array and the constant-beamwidth transducer (Keele; check) are this case.
- SG-C7 **Hex vs square, same aperture**: 13.4% fewer elements, grating-free to λ/√3 (any
  steer). An 8 kHz planar array: square 2.14 cm, hex 2.48 cm. (checked)
- SG-C8 **The sphere head's ILD** (SG-M12): not monotone in azimuth, maximum near 40–80°
  depending on frequency (1 kHz: 41°, 3 kHz: 66°, 8 kHz: 80°). (checked; sphere only) [HP]
- SG-C9 **Smart-speaker ring** (6–8 mics a few cm across; check a real model's size): through
  much of the speech band kR < 1 (R = 3.5 cm: kR = 1 at 1.56 kHz), so it lives on modes 0 and 1 (a steerable first-order pattern,
  D ≤ 4 in the plane's best case); its "360°" is a rotating cardioid, not a beam.
- SG-C10 **The listener's own head as a two-capsule rigid sphere** (SG-W6): orders 0 and 1
  only, left/right but not front/back, from the capsules' placement on the axis. [HP]

---

## 7. Connections (SG-X)

- SG-X1 **Cartography**: Archimedes' hat box is Lambert's cylindrical equal-area projection
  (1772); the (u, v) disc is the orthographic projection (the Moon as we see it, rim
  foreshortened). Which map a device "sees" decides its D.
- SG-X2 **Spherical harmonics elsewhere**: the CMB power spectrum (multipole ℓ ↔ angular
  scale ≈ 180°/ℓ), hydrogen orbitals (s, p, d: 1, 3, 5), Earth's gravity field, Ambisonics
  (Gerzon, 1970s; check). The odd numbers 1, 3, 5 of map P94 are the shapes per order in all
  of them.
- SG-X3 **Bessel functions elsewhere**: the drumhead's modes (Bessel's equation is an ODE the
  viewer could have met: x²y″ + xy′ + (x² − m²)y = 0); FM synthesis (Chowning; sidebands
  J_m(β) are Jacobi–Anger, so a ring hearing a plane wave *is* an FM tone in space with
  modulation index kR); the piston's J₁ (map M29) and J₀ diffuse coherence (map M22).
- SG-X4 **Hexagonal sampling**: optimal for a disc-limited 2-D signal (Petersen–Middleton
  1962; check); retina mosaics, compound eyes, honeycombs, graphene's Brillouin zone.
- SG-X5 **Points on a sphere**: Thomson's problem, spherical t-designs, the Fibonacci
  (sunflower) sphere, geodesic domes, C₆₀ and the football: how to place mics on a ball evenly
  has no regular answer beyond 20 points.
- SG-X6 **The Arago (Poisson) spot**: the bright point behind an opaque disc in optics is the
  bright spot behind a head in acoustics; also the glint radar sees from the far side of a
  sphere, creeping waves.
- SG-X7 **Phase singularities**: optical vortices and wave dislocations (Nye & Berry 1974);
  amphidromic points in the oceans, places with no tide round which the tide rotates once a
  cycle: the same object as a planar array's point null.
- SG-X8 **Geometric optics and curvature**: a flat mirror makes one blinding glint, a ball
  bearing reflects the whole room dimly; brightness ∝ radius of curvature; caustics. Concert
  J-arrays and curved monitor arrays are the acoustical case.
- SG-X9 **Radio astronomy's naming trap**: astronomers call direction cosines (l, m) and
  baseline coordinates (u, v); this file's (u, v) are their (l, m). Say so if both appear.
- SG-X10 **Gauss and differential geometry**: the Gauss map (normals onto the sphere), the
  Gaussian curvature K = 1/(R₁R₂) as the area-stretch of that map; stationary phase as the
  physics of it.

---

## 8. Things to hear (SG-H)

- SG-H1 **The deaf note of an open sphere**: a chirp through the omni channel of a simulated
  open head-sized sphere: a hole at 1.96 kHz (and 3.92); the same through a rigid sphere:
  smooth. (Simulate from SG-M5; a script-written WAV.) [HP]
- SG-H2 **Hear the Bessel functions (FM)**: a carrier whose phase wobbles as β cos(ω_m t),
  β = kR swept 0 → 7: sidebands bloom one by one; the bars of SG-P6 are those sidebands.
- SG-H3 **Ambisonic order ladder**: a voice circling the listener, rendered binaurally at
  orders 1, 3, 7: blurry → sharp; at order 1 the treble smears first (sweet spot smaller than
  the head above ~620 Hz). Needs an HRTF set (wanted addition). [HP]
- SG-H4 **Arc against line**: pink noise from a straight 1 m line and from a 60° arc, a walker
  crossing ±40°: the line's colour changes with angle (treble leaves first), the arc's barely
  does.
- SG-H5 **The bright spot by ear**: a 3 kHz tone, the source moving round from front to
  exactly right, heard at the far ear of a sphere head: it gets quieter, then louder again in
  the last 30°. (Sphere model only; tell the viewer.) [HP]
- SG-H6 **The ring lighthouse round you**: eight talkers on a circle, a ring beam sweeping
  them at constant width; then a talker above and one below the band passed through at equal
  strength (the up/down mirror). [HP]
- SG-H7 **Orders on a café**: one talker through order 0, 1, 2, 3, 4 beams of a rigid ball
  (DI 0, 6, 9.5, 12, 14 dB); then the same at 300 Hz, where orders 2–4 bring up hiss instead.
  [HP]

---

## 9. Transitions (SG-T)

- SG-T1 **Globe lowers onto the disc** (orthographic), and lifts back (SG-P1); the line
  version: the globe slides into its hat-box cylinder (map P63). Two maps of one sky.
- SG-T2 **Straight → arc → ring → headband → sphere**: the curvature dial bends the row into a
  ring (SG-P4); the ring settles round a head (SG-P7); the ring sweeps through latitudes and
  leaves a ball of mics behind (SG-P8). One continuous object.
- SG-T3 **Segment grows a second axis**: the 1-D window [−1, 1] with its row of copies (map
  P37) gains a v axis; the segment fattens into the disc and the row into a lattice (SG-P2).
- SG-T4 **The ring unrolls**: the clocks round the ring unroll into one period of a curve,
  its Fourier bars rise (Bessel); the bars wrap into lanterns on a sphere (SG-P6 → SG-P8).
- SG-T5 **The wireframe fills in**: the open sphere becomes a solid head; its black-out notes
  heal (SG-P8), and the solid ball becomes the viewer's head in the plane wave (map P110).
- SG-T6 **Zoom into a null**: the disc's colours spin into a pinwheel at the zero; pull out
  onto the whole sphere to find its opposite twin (SG-D9).
- SG-T7 **Normals fly to the sky**: the Gauss-map needles leave the curve and pile into the
  polar curve (SG-P5 → map P4's polar plot).
- SG-T8 **The cube unpacks onto its lid** (SG-P3), the sheet then tilts up to become the
  vertical 8×8 that SG-P1 sits over.

---

## 10. Endings (SG-E)

- SG-E1 **The tiled sky round a head**: the person's own head with a headband ring, the sky
  tiled with beam patches that divide every 624 Hz; one tile lights on the voice: "how many
  directions a device can keep apart is how many tiles fit, and pitch buys the tiles." [HP]
- SG-E2 **Run backwards: a sphere that speaks.** A ring of loudspeakers round the viewer's
  head rebuilds one voice from one direction (Ambisonics, reciprocity on the sphere, map
  P82); the sweet-spot bubble shrinks with pitch to head size at 624 Hz per order. What a
  sphere of mics can hear, a sphere of speakers can say, through the same window. [HP]
- SG-E3 **Three windows in a ledger**: a segment (line), a disc with its lattice (plane), a
  ladder of Bessel modes (ring, sphere), each lit inside and dark outside, with D = N, (π/2)N,
  2kR, (n + 1)² beside them: "the beam lives inside the window; the bill comes from outside."
- SG-E4 **The football and the head**: the 32-capsule ball turning in the prism look, 25 tiles
  glowing; it shrinks and becomes a head with two capsules (two ears): "your head is a
  spherical array with two microphones; everything in this video is how to add more." [HP]
- SG-E5 **Flat makes beams, curved makes coverage**: a flat mirror's single glint, a ball
  bearing's dim whole room, a straight line's beam, a curved concert array's fan, one
  formula, I ≈ λR.
- SG-E6 **The amphidromic coda**: a tide map with its whirling points of no tide; zoom down to
  the prism disc of a flat array, its null pinwheels turning the same way: silence as a place
  the wave turns round.

---

## 11. Crossings (SG-K)

- SG-K1 **SG-P1's orthographic disc on map P63 (Archimedes' hat box) and K2 (darts).** The
  same pattern-painted sphere unrolled two ways side by side: onto the cylinder (equal area:
  uniform darts land uniformly, the line array's D = N exact) and onto the disc (darts crowd
  at the rim). *Shows* the line array lives on the first map, the flat array on the second.
  *Proves* D = N for a line and D = (π/2)N cos θ₀ for a sheet from the one fact "which map the
  array's Fourier transform is drawn on, and which map D counts on". (checked numbers SG-M1)
- SG-K2 **SG-P6's ring Fourier bars on map P102 (the eigenvalue cliff) and P103
  (eigen-patterns).** For a ring the noise matrix is circulant, its eigenvectors are the
  circular harmonics e^{imφ}, and its eigenvalues are N·J_m(kR)² (plus aliases), in twins.
  *Shows* the cliff of P102 as a Bessel staircase: at 500 Hz, R = 9 cm, 5.61 | 1.14 1.14 |
  0.052 0.052 | 0.001 …; the eigen-patterns are omni, a pair of figure-8s, a pair of
  four-leaf clovers. *Proves* the differential mics of P103 reappear on a ring as circular
  harmonics, and the ring's superdirectivity costs 1/J_m(kR)², the same bill. (checked) [HP]
- SG-K3 **SG-P8 (open vs solid sphere) on map P110 (head in a plane wave) and D31 (duplex).**
  The scattering that makes the head's shadow is the same scattering that keeps the
  rigid-sphere modes from going deaf. *Shows* the head's ILD map and the rigid lanterns
  lighting at 624 Hz steps in one frame. *Proves* SG-D7: the shadow onset (ka = 1), the first
  cheap order, and FOA's head-sized sweet spot are one number; a headband should treat the
  head as part of the array, not as an obstacle. [HP]
- SG-K4 **SG-P5's Gauss-map painter on map P24 (the Cornu spiral) and P84 (the dish).** Near
  the patch that faces a direction, the chain of arrows from the curve is a Cornu spiral
  whose chord between the eyes is √(λR): its square is the brightness λR. *Shows* the eye of
  the spiral sliding along the curve as the direction turns, its chord growing on flat parts
  and shrinking on tight bends; a concave curve (the dish) makes the eyes meet: a focus.
  *Proves* SG-D4 from the arrow picture the video already owns. (checked: 0.702 vs 0.707)
- SG-K5 **SG-H2 (FM sidebands) on map P46 (the ψ-strip) and H9 (the Dirichlet buzz).** The
  musician's "play the pattern as a sound" extended to the ring: its mode spectrum is an FM
  tone of index kR. *Proves* the ring's window (m ≲ kR) is Carson's rule for FM bandwidth
  (about 2(β + 1) sidebands, check the exact form), heard.

---

## Bridges these need (introduce, then use)

- **Solid angle and the sphere of directions**: a patch's area on the unit sphere, 4π for all
  (a phrase plus the globe; map lists it).
- **Direction cosines (u, v)**: "look straight down on the sky": one sentence and SG-T1.
- **Bessel J_m**: defined only as the m-th Fourier coefficient of e^{iz cos φ} (SG-P6), from
  the viewer's Fourier series. No Bessel ODE needed; mention it as a callback if at all.
- **Spherical harmonics**: "Fourier on the circle, then on the sphere": on a circle each
  order has 2 shapes (cos, sin), on the sphere 2n + 1; show orders 0–2 as lanterns before
  any count. j_n gets the same treatment as J_m ("how much of order n a plane wave puts on a
  ball of radius a"). Rigid-sphere formula stays off screen; its one fact (never zero) is said.
- **Curvature**: radius of the circle that fits a curve best at a point; ten seconds with the
  osculating circle rolling along the ellipse.
- **Vortex / winding**: the domain-colouring pinwheel the prism look already shows; "walk round
  it and the colour goes round once".

## Wanted additions (for phasor)

- A planar-array pattern on the (u, v) disc as a complex `ctx.field` (domain colouring +
  copies outside, lattice choice), with D in semantics.
- Ring pattern J₀ / phase-mode bars, and curved-line arrays (arbitrary element positions and
  normals) in `ac.Directivity` / `ac.PhasedArray`.
- Rigid-sphere scattering (field and surface pressure; map lacks #9) and spherical-harmonic
  lanterns with mode strength (open / rigid).
- Orthographic-projection morph (hemisphere → disc) on a `geo` surface.
- Binaural HRTF rendering (map lacks #10) for SG-H3, SG-H6.

## For the headphones, in short [HP]

A ring round the head beats a row across it in free field (D 4.0 against 1.3–2.2 at 1 kHz
with 8 mics), steers 360° without fattening, but mirrors up and down and has −8 dB side rings.
The head is not in the way: it is a rigid baffle that keeps every order alive (no deaf notes)
and adds its own shadow; treat headband + head as one rigid-sphere array and design in its
modes, which switch on every ~624 Hz (order 1 at 624 Hz, order 2 at 1.25 kHz …). At 1 m a
talker's wavefront sags 2.8 mm across 15 cm: focus, don't steer, above ~4 kHz. Sphere-model
ILD peaks near 60°, not 90°, so a binaural beamformer that keeps cues must keep that shape.
