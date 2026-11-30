# Round 1, lens: Geometer

Question asked of the topic: what shape or space is this? Directivity is a function on the
sphere of directions. Path difference is a projection (a dot product with a unit vector). A
far-field pattern is the aperture's Fourier transform read off a sphere (or a circle, or a
segment) of radius k = 2π/λ. Everything below comes back to one of these.

Numbers used throughout: c = 343 m/s. λ = c/f: 34.3 cm at 1 kHz, 17.2 cm at 2 kHz, 10 cm
at 3.43 kHz. k = 2π/λ (18.3 rad/m at 1 kHz).

---

## 1. Opening questions

1. Two loudspeakers play the same tone. Walk in a circle around them: where is it loud,
   where is it silent, and what shape are the silent places? (Answer: hyperbolas, which far
   away straighten into rays: cones in 3D.)
2. A sound arrives at your left ear 0.3 ms before your right. Where can it be? (Not a
   direction: a whole cone of them. You cannot tell front from back with time alone.)
3. Why does a megaphone, a cone, make speech go one way, while a phone's tiny speaker
   sprays it everywhere? Is it the cone's shape or its size?
4. If you painted the loudness of a loudspeaker onto a globe around it, what would the
   map look like, and how much of the globe would be bright?
5. A mic that "hears only what is in front of it": how big a patch of the sky of
   directions can it really be limited to? Could a perfect one hear only a 1° circle?
6. Can you steer a beam without moving anything? (Delays tilt a wavefront the way a
   supersonic plane tilts its shock cone.)
7. Make an array of mics bigger and bigger at fixed spacing, or raise the pitch: at some
   point a ghost beam appears pointing somewhere you never asked for. Where does it come
   from?
8. Can any arrangement of mics with no delays, only volume knobs, tell a sound in front
   from the same sound behind? (No: its pattern is the same at every pair of opposite
   points; it lives on the projective plane.)
9. Why is a laser beam narrow but a flashlight's wide, and why does a radio telescope
   need to be kilometres across? Same reason a phone cannot beam bass.
10. Does a line of speakers beam into a disc, a fan, a cone or a pencil? (A solid of
    revolution around the line: a disc when steered broadside, a cone when steered at an
    angle, a pencil only at endfire.)
11. You have a 20 cm headband. How narrow a cone of directions can it listen to at
    1 kHz, and does it help to point the mics along the band or across it?
12. Where is a sphere's shadow loudest? (Behind a rigid ball, exactly opposite the source,
    there is a bright spot: the far ear is not in full shadow.)

## 2. Destinations

1. **(Obvious)** A source beams when it is big compared to the wavelength: the beam is
   about λ/L radians wide, because the first silence is where the path difference across
   the source is one whole wavelength.
2. Directivity is a ratio of areas on a sphere: D = 4π / Ω, where Ω is the solid angle of
   the "flat-top" beam that would carry the same power. A D of 4 (the best two mics can do)
   is a cone of half-angle 60°; D = 3 (cardioid) is 70.5°.
3. By Archimedes' hat-box theorem, the sphere of directions around a line flattens onto a
   segment [−1, 1] with no distortion of area. So a line array's directivity is an average
   over a segment, and D ≈ 2L/λ (broadside) falls out of the area under sinc². Endfire is
   the same picture with the main lobe sitting on the segment's end, half of it off the
   edge, so D ≈ 4L/λ: twice as much, for free.
4. A far-field pattern is the array's Fourier transform seen through a window. The window is
   the circle/sphere |k| = 2π/λ ("the visible region"). Frequency scales the window, steering
   slides it, spacing sets the period of the copies outside it; a grating lobe is a copy
   sliding into view.
5. Without a delay you cannot tell front from back: real weights give |f(û)| = |f(−û)|.
   A cardioid needs time. (Headphones: static mixing of mics cannot reject what is behind.)
6. Superdirectivity is spectrum hidden outside the window: the array builds a pattern
   mostly out of parts that do not radiate, so it must drive them huge, and its own noise
   is amplified. In weight space: the weight vector tilts away from the signal vector, and
   the noise gain is cos² of that angle.
7. One pair of ears (or mics) measures one number, an angle to one axis: a cone. Each extra
   pair is another axis, another cone; directions are where cones cross on the sphere.
   Localization is triangulation on a sphere.
8. Steering a line by delays is the same as tilting it in your mind: the beam widens by
   1/cos θ₀ because the line, seen from the steered direction, looks shorter (projected
   aperture L cos θ₀).

## 3. Central pictures

Each: how it fills the frame, how it moves, what it proves.

1. **The direction globe.** A large translucent sphere fills the frame, the source a point
   at its centre. Loudness is painted on it as glow (dark = silent, bright = loud). The
   source grows from a dot to a long line along the vertical axis: the glow collects into a
   bright equatorial band that tightens to a thin ring as L/λ grows.
   *Proves:* directivity is a function on the sphere; a line beams into a solid of
   revolution; the band's width falls as λ/L.

2. **Path difference as a shadow (projection).** A line of sources along x; a unit arrow û
   for the listening direction swings around. From every source a dashed perpendicular drops
   onto û's line; the feet of those perpendiculars are spaced d sin θ apart and glow as a
   ruler of delays. Plane wavefronts (parallel lines perpendicular to û) sweep across.
   *Proves:* path difference = x·û, a dot product; each source's extra path is its shadow
   on the direction line; at θ = 0 all shadows coincide (all in phase, loud).

3. **The phasor chord (arc of fixed length).** Upper half: the line array and û. Lower
   half: the N unit phasors laid head to tail, each turned ψ = kd sin θ from the last; they
   lie on a circle of radius 1/(2 sin(ψ/2)). The resultant is a chord of that circle. As θ
   grows the chain curls: chord shrinks; at Nψ = 2π the chain closes into a regular polygon
   (silence); at about 1.5 turns the chord is the circle's diameter (first sidelobe).
   *Proves:* |AF| = sin(Nψ/2)/sin(ψ/2) is a ratio of two chords of the same circle; nulls are
   closed polygons; first sidelobe ≈ 2/(3π) ≈ 0.21 (−13 dB) for a long uniform line.

4. **Half-and-half cancellation (the first null).** A long aperture of length L, a right
   triangle drawn on it with hypotenuse L and short side λ (the path difference end to end).
   The aperture splits into two halves; every point in the first half is paired with the
   point L/2 further on, each pair joined by a thin arc, half a wavelength apart, cancelling.
   *Proves:* the first null is at sin θ = λ/L; beam width ~ λ/L follows from one triangle.

5. **Archimedes' hat box.** The direction globe sits inside a cylinder touching it at the
   equator, axis along the array. Horizontal slices of equal height are lit one at a time:
   each band of the sphere and the matching band of the cylinder have the same area. Then
   the cylinder unrolls and squashes down to a vertical segment from −1 to 1; the painted
   intensity becomes a graph over u = cos θ.
   *Proves:* the solid angle between two cones of the axis is 2π·Δu; ∫ I dΩ = 2π ∫ I(u) du;
   the whole directivity of a line array is a 1D integral.

6. **The visible window over the Fourier transform (1D).** The array factor drawn as a
   long periodic curve along a horizontal axis u (copies every λ/d). A bright bracket of
   width 2 (from u = −1 to u = 1) is the window; everything outside is dimmed. Raise the
   frequency: the curve's period in u shrinks (equivalently the window grows, |k| = 2π/λ),
   and the neighbouring copy's peak slides toward the bracket edge, then in: a grating lobe.
   Apply a phase ramp (steering): the whole curve slides sideways under a fixed window.
   *Proves:* steering is a translation in k-space; grating lobes enter when d > λ/(1+|sin θ₀|);
   λ/2 spacing keeps copies out for any steering.

7. **The Ewald sphere of an array (3D k-space).** The array's Fourier transform drawn as a
   glowing 3D fog in k-space: for a line, flat sheets perpendicular to the line's axis (it
   depends only on k_z); for a discrete line, a stack of copies (a reciprocal lattice of
   sheets); for a planar array, rods perpendicular to the plane. A thin sphere of radius
   k = 2π/λ is centred at the origin; where the sphere cuts the fog is the pattern, and it
   is lifted out onto the direction globe. Frequency inflates the sphere: at low frequency it
   sits inside the central blob (omni); as it grows it cuts sheets in rings (sidelobe cones),
   then reaches the next lattice copy (grating lobe). Steering shifts the sphere's centre.
   *Proves:* the far field is the FT on a sphere; why a line makes rings (planes cut a
   sphere in circles); why a planar array cannot tell front from back (rods cut the sphere
   twice symmetrically); same geometry as X-ray diffraction (Ewald, Bragg).

8. **The equivalent cap.** The direction globe with a real pattern painted on it (cardioid,
   then hypercardioid, then a long line). The glow "pours" into a uniformly lit cap around
   the peak whose brightness equals the peak: the cap shrinks until total light matches.
   Its half-angle α is read off: cos α = 1 − 2/D.
   *Proves:* D = 4π/Ω; cardioid ≡ 70.5° cap, hypercardioid ≡ 60°, a line L = 1 m at 1 kHz
   (D ≈ 5.8) ≡ about 49°.

9. **Cones of confusion.** Two mics on an axis (two ears). A hyperbola family drawn in the
   plane around them: each curve = constant arrival-time difference. Zoom out: they
   straighten into asymptote pairs; spin around the axis: cones. Now a sound source slides
   along one cone (front, over the top, behind): the time-difference readout does not change.
   *Proves:* one pair measures cos θ to its axis only: Δt = (d/c) cos θ; front/back and
   up/down are invisible to it.

10. **Triangulation on the sphere.** The direction globe. Pair A's measured Δt draws a
    circle of latitude around axis A (cone ∩ sphere). Pair B (another axis) draws a second
    circle; they cross at two points. Pair C (non-coplanar) picks one. Mics placed on a
    headband/earcups, the three axes drawn through the head.
    *Proves:* direction needs three non-coplanar baselines (or a pinna, or a head turn); each
    mic pair is one coordinate on the sphere.

11. **The projective fold.** A symmetric array with real weights (no delays): the globe's
    pattern shown, then each point is joined by a chord through the centre to its antipode;
    both ends glow identically. The globe folds onto a hemisphere (projective plane picture).
    Then a delay is introduced between two mics: the antipodal symmetry breaks and the pattern
    becomes a cardioid.
    *Proves:* f(−û) = conj f(û) for real weights, so |f| cannot tell opposite directions apart;
    a delay is the only way to make a front/back difference.

12. **Huygens envelope → Mach cone.** Elements along a line each emit a circular wavelet,
    each started a little later than its neighbour. The envelope of the wavelets is a
    straight wavefront, tilted. Increase the delay per metre: the front tilts more, reaching
    endfire at delay = 1/c per metre. Then morph: a single source moving along the line at
    speed v leaves the same envelope, the Mach cone, with sin μ = c/v.
    *Proves:* steering by delays is a moving virtual source; beam angle sin θ₀ = c·(delay per
    metre); a delay "slower than sound" (> 1/c per metre) has no real angle (it is outside the
    visible region): a subsonic plane has no shock cone.

13. **Weight-space ellipsoid (superdirectivity).** Weight space for 2 (then 3) mics drawn as
    a plane (space). The plane of "unit response to the look direction" (wᴴa = 1) is a line
    (plane). Two families of level sets: spheres ‖w‖ (white, self-noise) and ellipsoids wᴴΓw
    (diffuse room noise, Γᵢⱼ = sin(kd)/(kd)). Delay-and-sum = where a sphere first touches the
    constraint; maximum directivity = where an ellipsoid first touches. Shrink the spacing:
    the ellipsoid becomes a needle along (1,1), the touching point runs off far away, the
    weights become huge with alternating signs.
    *Proves:* D_max = aᴴΓ⁻¹a (an eigen/Cauchy-Schwarz problem the viewer can solve);
    superdirective weights blow up as spacing shrinks; white-noise gain = ‖a‖² cos²(angle(w,a)).
    At d = λ/2 the ellipsoid becomes a sphere (Γ = I) and the two answers coincide: D = N.

14. **Wavefront sag (near versus far).** A spherical wavefront from a nearby source arrives at
    an aperture of length L; the arc's sag over the chord, s ≈ L²/(8r), is drawn as a gap.
    Move the source away: the arc flattens until the gap is a small fraction of λ.
    *Proves:* "far field" is a geometric statement: r ≳ 2L²/λ. For L = 20 cm at 2 kHz,
    0.47 m; your own mouth (10 cm) is in the near field of a headband array.

15. **Pattern shapes as spherical harmonics.** The 3D amplitude patterns built from a
    constant plus multiples of cos θ: omni (a sphere), dipole r = |cos θ| (two spheres kissing
    at the origin; r = cos θ is a circle through the origin), cardioid (a limaçon of
    revolution), hypercardioid (a big lobe and a small back lobe). Then second order (cos² θ
    terms), sharper again.
    *Proves:* first-order patterns are affine in û (a + b·n̂·û); N-th order patterns are
    polynomials of degree N in cos θ; the best possible D grows as (N+1)².

## 4. Ways of seeing each insight

- **Beam width λ/L.**
  (a) A triangle: hypotenuse L, short side λ. (b) The phasor chain closing into a full
  circle. (c) Uncertainty: a narrow thing in space is wide in angle, the FT width relation
  the viewer knows (narrow pulse ↔ wide spectrum). (d) Half-and-half pairing cancellation.
  (e) The width of the central blob of the FT fog compared to the sphere's radius.
- **Path difference.**
  (a) Projection onto û (shadow). (b) Dot product x·û. (c) The time between a plane
  wavefront touching one element and touching the next. (d) The tilt of the wavefront
  relative to the array, measured in wavelengths.
- **Directivity.**
  (a) Peak over average on a globe. (b) Equivalent flat-top cap. (c) A 1D average over
  Archimedes' segment (for lines). (d) A Rayleigh quotient |wᴴa|²/wᴴΓw: how well the weight
  vector lines up with the signal against the noise's ellipsoid. (e) The fraction of the
  sky "you hear": 1/D.
- **Steering.**
  (a) Slide the FT under the window. (b) Move the k-sphere's centre. (c) A virtual source
  moving along the line (Mach). (d) Rotate the array in your mind; the shadowed length is
  L cos θ₀, so the beam widens.
- **Grating lobes.**
  (a) A periodic copy sliding into the window. (b) The k-sphere touching the next lattice
  sheet. (c) Two directions with the same shadow modulo λ: path differences of d sin θ and
  d sin θ − λ cannot be told apart (spatial aliasing, the wagon wheel in space).
- **Front/back ambiguity.**
  (a) The cone of confusion. (b) Antipodal symmetry of real-weight patterns (projective
  plane). (c) Planar array's FT rods cutting the sphere twice.
- **Superdirectivity's cost.**
  (a) Spectrum outside the visible window (evanescent, does not radiate). (b) Needle
  ellipsoid in weight space. (c) The tiny difference of two big nearly-equal numbers (two
  close mics subtracted).

## 5. The math

- Plane wave: p(x, t) = e^{i(ωt − k·x)}, |k| = 2π/λ, k pointing along the travel. Callback:
  e^{iωt} from the ODE course; here the exponent also has space in it.
- Path difference of element n at position xₙ toward direction û: xₙ·û. Phase: k xₙ·û.
  For a line along x, xₙ = n d x̂: ψ = kd sin θ (θ from broadside), or kd cos θ (θ measured from the line's axis).
- Array factor: AF(ψ) = Σ_{n=0}^{N−1} e^{inψ} = e^{i(N−1)ψ/2} sin(Nψ/2)/sin(ψ/2).
  Geometric derivation: N unit chords of a circle of radius R = 1/(2 sin(ψ/2)), resultant
  chord 2R sin(Nψ/2). Callback: geometric series from the ODE/linear algebra course (or a
  sum of roots of unity: at Nψ = 2π the phasors are the N-th roots of unity, summing to 0).
- Continuous line: AF = L sinc(πLu/λ) with u = sin θ; first null u = λ/L.
  Worked: L = 1 m at 1 kHz → first null at sin θ = 0.343, θ ≈ 20°. L = 20 cm at 1 kHz →
  λ/L = 1.7 > 1: no null at all, nearly omni.
- First sidelobe: chain of ~1.5 turns; chord = diameter = L/(1.5π) → 2/(3π) ≈ 0.21;
  exact −13.3 dB.
- Archimedes: area of a spherical zone between heights u₁ and u₂ (unit sphere) = 2π(u₂ − u₁).
  So ∫ I dΩ = 2π ∫_{−1}^{1} I(u) du for any pattern symmetric about an axis.
- Directivity: D = 4π I_max / ∫ I dΩ; for axisymmetric patterns D = 2 I_max / ∫_{−1}^{1} I(u) du.
  Worked (viewer can do each in a line):
  - omni: D = 1.
  - dipole cos² θ: ∫u² du = 2/3 → D = 3 (4.8 dB).
  - cardioid ((1+u)/2)²: ∫ = 2/3 → D = 3 (4.8 dB).
  - hypercardioid ((1+3u)/4)²: ∫ = 1/2 → D = 4 (6.0 dB), the maximum for a first-order
    (two-mic) pattern.
  - broadside line, L ≫ λ: ∫ sinc² ≈ λ/L → D ≈ 2L/λ. L = 1 m at 1 kHz: 5.8.
  - endfire line: half the main lobe off the window: D ≈ 4L/λ.
  - N elements at λ/2 broadside: D = N exactly (and Γ = I explains why).
- Equivalent cap: Ω = 2π(1 − cos α) = 4π/D → cos α = 1 − 2/D. D = 2: hemisphere;
  D = 3: 70.5°; D = 4: 60°; D = 10: 36.9°; D = 100: 11.5°.
- Visible region and grating lobes: AF periodic in u with period λ/d; visible u ∈ [−1, 1];
  steering by phase ramp ψ₀ shifts u by u₀ = sin θ₀; no grating lobe iff d < λ/(1 + |sin θ₀|).
  Worked: d = 5 cm, broadside: grating lobes enter at f = c/d = 6.86 kHz; for steering to
  endfire need f < c/(2d) = 3.43 kHz.
- Steering by delay: delay between neighbours τ = d sin θ₀ / c. Mach: sin μ = c/v; the line
  "moves" at v = d/τ.
- Steered beam width ≈ λ/(L cos θ₀) (projected aperture).
- Cone of confusion: Δt = (d/c) cos θ. Free-field ears 18 cm apart: max 0.52 ms; Woodworth's
  head-around-a-sphere formula (a/c)(θ + sin θ) with a = 8.75 cm gives up to 0.66 ms.
- Near-field hyperbola: |PA| − |PB| = cΔt, asymptotes at cos θ = cΔt/d.
- Antipodal symmetry: f(û) = Σ wₙ e^{ik xₙ·û}; real wₙ ⇒ f(−û) = conj f(û) ⇒ |f(−û)| = |f(û)|.
- Diffuse-field coherence (average of e^{ikd cos θ} over the sphere, by Archimedes a 1D
  average): (1/2)∫_{−1}^{1} e^{ikdu} du = sin(kd)/(kd). Zero at d = λ/2, λ, ...
- Max directivity of N mics: D = |wᴴa|² / (wᴴΓw), maximised by w ∝ Γ⁻¹a, D_max = aᴴΓ⁻¹a
  (generalised Cauchy-Schwarz / eigenvalue problem: callback to linear algebra).
  Coincident limit: D_max → N² at endfire (N = 2 → 4, the hypercardioid).
- White-noise gain: WNG = |wᴴa|²/‖w‖² = ‖a‖² cos²∠(w, a) ≤ N.
  Worked: a two-mic dipole, d = 2 cm, 500 Hz: kd = 0.18; equalised output loses
  20 log₁₀(0.18/√2) ≈ −18 dB of signal-to-self-noise vs one mic; 6 dB worse per octave down.
- Far-field distance 2L²/λ; sag L²/(8r). L = 20 cm, 2 kHz: 0.47 m.
- Head as a rigid sphere: shadowing begins near ka = 1, f = c/(2πa) ≈ 620 Hz for a = 8.75 cm.
- Piston (disk radius a): weight of each strip = its chord length 2√(a² − x²) (the disk's
  projection onto the direction line); first null at ka sin θ = 3.83, i.e. sin θ = 0.61 λ/a.
  Same number as the Airy disk.

## 6. Cases to test it on

1. Two sources, spacing d = λ/2, λ, 2λ, 0.1λ: count the lobes on the globe each time.
2. A line of 8 at λ/2 spacing, steered 0°, 30°, 60°, 90° (endfire): the band becomes a cone
   that tightens into a pencil; beam widens as cos θ₀ falls, until endfire where it narrows
   again (different geometry: half the lobe).
3. The same line at 2× the frequency: grating lobes appear; at 0.5× the band fattens.
4. Cardioid, supercardioid, hypercardioid, figure-8: four caps, four α's (70.5°, about 62°,
   60°, 70.5°). Note the figure-8 and the cardioid tie at D = 3 with different shapes.
5. A disk (loudspeaker cone) of radius 5 cm at 500 Hz, 3 kHz, 10 kHz: ka = 0.46, 2.7, 9.2;
   omni, mildly beaming, a narrow beam with rings.
6. Two ears on a sphere head: a voice in front vs exactly behind (same ITD); a voice at
   ear level vs one above on the same cone.
7. Headband array 20 cm across vs earcup pair 2 cm front-to-back: which wins at 300 Hz,
   1 kHz, 4 kHz, and what each costs in noise.
8. A square planar array (2D grid): FT rods cut the sphere; front/back mirror; then put a
   rigid back on it (a baffle) and the mirror disappears.
9. A circular ring of mics (common in smart speakers): its FT is a Bessel ring; pattern
   steerable in azimuth with no change of shape (rotational symmetry).
10. Radio telescope interferometer (two dishes): fringes on the sky are exactly the cones
    of confusion of a two-mic pair, at 10⁶ times the scale.

## 7. Connections

- **Mathematics.**
  - Archimedes' hat-box theorem (uniform projection of the sphere onto an axis); also why a
    random direction has uniformly distributed cos θ.
  - Fourier duality: aperture ↔ pattern; width × width ≈ constant (the viewer's FT course).
  - Ewald sphere and reciprocal lattice (crystallography): grating lobes = Bragg peaks.
  - Roots of unity summing to zero = a null of the array.
  - Projective plane: patterns of real-weight arrays are functions on RP².
  - Spherical harmonics / multipoles: dipole lobe = p-orbital shape (|Y₁₀|² = cos²θ up to scale).
  - Rayleigh quotient and generalised eigenvectors (max D), with ellipsoids from linear algebra.
  - Conics: hyperbolas of constant difference of distances (foci = the two mics), asymptotic
    cones; the limaçon and cardioid as plane curves (a cardioid is the envelope of circles
    through a fixed point centred on a circle).
  - Uncertainty principle (narrow in x ↔ wide in k).
- **Physical world.**
  - Optics: diffraction gratings, Airy disk, single-slit pattern = line source.
  - Radar phased arrays, sonar, radio interferometers (VLA, Earth-rotation synthesis sweeping
    baselines through k-space).
  - Sonic booms and Mach cones (steering as a moving virtual source); boat wakes.
  - Animal hearing: owls with asymmetric ears (left/right ear heights differ, tilting the
    confusion cones to read elevation); bats' noseleaf and ears as apertures; the human pinna
    breaking the cone.
  - GPS and LORAN: positions from time differences = hyperbolas/hyperboloids.
  - The acoustic bright spot behind a rigid sphere (Poisson/Arago spot): the far ear is not
    fully shadowed for a source exactly to one side.

## 8. Things that can be heard

1. A ring of instruments around the listener (one per direction); a steered beam sweeps
   around and each instrument comes forward in turn, the others dim.
2. The cone of confusion: a binaural source with only an ITD (no head filtering) moved from
   front to back along its cone: the sound does not change at all. Then add a pinna filter
   (an HRTF): now front and back differ.
3. A frequency sweep through a fixed 5 cm-spaced array aimed forward, with a second talker
   at the side: the side talker is rejected, then at ~6.9 kHz (grating lobe) suddenly leaks
   back in, a "ghost" entering the window.
4. Cardioid vs omni vs hypercardioid in a busy room (diffuse noise): 4.8 dB and 6 dB less
   room, audibly; the voice in front unchanged.
5. Superdirective pair at low frequency: the hiss rising as the frequency falls (6 dB per
   octave), the sound of weights running off to infinity in the ellipsoid picture.
6. Two tones, one from each of two speakers, walking across the room (simulated): pass
   through the hyperbolic silent lines; the rhythm of nulls gets faster as you get nearer
   the speakers' axis.
7. A Mach-like sweep: delays scanned from broadside to endfire make a sound source "fly"
   from in front to the side.

## 9. Transitions

1. Phasor chain closing into a polygon → the polygon's vertices are the roots of unity on
   a circle → that circle grows into the visible circle |k| = 2π/λ of k-space.
2. The equatorial band on the direction globe → slide the globe into Archimedes' cylinder →
   unroll to the segment [−1, 1] → the segment is the window over the 1D FT (picture 6).
3. Huygens wavelets tilting a front → the front becomes a Mach cone around a moving dot →
   the cone, seen around the array axis, is the cone of constant path difference (picture 9).
4. Weight-space ellipsoid needle → its long axis is the Γ eigenvector of tiny eigenvalue →
   back in k-space it is the part of the spectrum outside the visible sphere (the same cost
   seen twice from two spaces: picture 13 ↔ picture 7).
5. The 1D window (picture 6) → spin it about its axis to make the 3D k-sphere (picture 7)
   → read the cut as rings on the direction globe (picture 1).
6. Cones of confusion of one pair → second pair's cones → circles on the globe crossing →
   mics on a headband (the ending).
7. A wavefront's sag flattening as the source recedes → the flat front sweeping across the
   array (the far field starts) → path difference as shadow (picture 2).

## 10. Endings

1. The ledger on the right, the direction globe in the centre: caps for omni (whole sky),
   cardioid (70.5°), hypercardioid (60°), a 1 m line at 1 kHz (49°), each nested, and the
   formula cos α = 1 − 2/D beside them.
2. The k-sphere inflating slowly through the FT fog as the frequency sweeps up, rings
   appearing and the first grating lobe arriving, silently, music forward (showcase).
3. A head with a headband; mic pairs light up one after another, each drawing its circle on
   a globe around the head; the circles converge onto one bright point, the chosen voice;
   that voice comes forward in the sound.
4. Back to the opening: two speakers, the hyperbolic silences; now the viewer names them
   (cones of constant path difference) and predicts where a third speaker's lines would go.
5. The projective fold reversed: a delay is added and the globe "unfolds" into a cardioid,
   the front and back finally different: "to tell ahead from behind, you need time."

## 11. For the headphones

- **Front/back needs delays.** Any mic combination without delays (or frequency-dependent
  filters) has |f(û)| = |f(−û)|. A rear-rejecting earcup needs a delay-and-subtract pair
  (cardioid/hypercardioid) along the front-back axis.
- **Endfire beats broadside for the same length.** D ≈ 4L/λ along the look direction vs
  2L/λ across it. Mics spaced front-to-back along the earcup or headband side are worth twice
  as much per centimetre as mics across the head (when L ≫ λ; at small L/λ the first-order
  differential limit D = 4 applies).
- **Spacing for no ghosts:** d < λ/2 at the highest frequency steered to endfire: 5 cm
  works up to 3.43 kHz; 2 cm up to 8.6 kHz.
- **Small arrays are superdirective, so watch self-noise.** A 2 cm pair at 500 Hz loses
  about 18 dB of signal-to-self-noise when equalised to flat; constrain the weights (a
  white-noise-gain floor, i.e. regularise Γ + μI) and let low frequencies fall back towards
  omni.
- **Use the head.** Each earcup's two mics define one axis; the two earcups together give
  the cross-head axis; a mic on the headband top adds a third non-coplanar baseline, enough
  to resolve the cone of confusion without HRTFs. Above ~600 Hz the head's shadow already
  gives several dB of free directivity to each ear.
- **Near-field caution:** a 20 cm array is in the far field of talkers beyond about half a
  metre at 2 kHz, but your own mouth is in its near field: focus (curved delays) can
  reject or capture your own voice specifically.
- **Design tool to compute:** D_max = aᴴΓ⁻¹a with Γᵢⱼ = sin(k dᵢⱼ)/(k dᵢⱼ) for the actual mic
  positions on the headset, alongside WNG = |wᴴa|²/‖w‖²; plot both against frequency to pick
  the regularisation.
