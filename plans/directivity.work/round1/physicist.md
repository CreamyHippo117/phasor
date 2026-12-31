# Round 1, lens: Physicist (home field)

The physicist's questions: what machine makes a beam; what is conserved (the energy a beam
concentrates is borrowed from other directions); waves, superposition, near and far field,
wavelength against size. Mechanics and optics analogies wherever they are the same sum.

Numbers below use c = 343 m/s (air, 20 °C), so λ = c/f: 100 Hz → 3.43 m, 1 kHz → 34.3 cm,
4 kHz → 8.6 cm, 10 kHz → 3.4 cm. Head radius a ≈ 8.75 cm.

---

## 1. Opening questions

1. A friend talking turns away from you. You still hear them, but they go dull. Why does
   the treble leave and the bass stay?
2. Why does nobody care which way a subwoofer points, while a tweeter has to aim at your
   ears?
3. Can a loudspeaker be made louder in one direction without using more power? If yes,
   where does the extra come from?
4. Two speakers play the same steady tone. Why are there spots in the room where it
   vanishes, and why do they move when the pitch changes?
5. A lighthouse throws a beam; a foghorn fills the sea. Same job, warning ships. Why is one
   narrow and the other everywhere?
6. A parabolic mic at a football match hears the quarterback. A phone has two mics 1 cm
   apart. Why can't the phone do the same at 200 Hz? How big must something be to listen
   in a beam?
7. Can a row of microphones turn its head without moving?
8. How do you know a sound came from your left, with two ears and no dish? And why can't
   you always tell front from back?
9. Cup your hand behind your ear. It helps. By how much, and why mostly for high sounds?
10. A megaphone makes you louder in front. Does it amplify? (It has no battery.)
11. A radar dish turns to look; the new radars are flat and still. What replaced turning?
12. What is the narrowest beam 20 cm of headband can buy at 1 kHz? (Prediction prompt:
    most viewers guess "fairly narrow". The answer is "almost none".)
13. If you put two microphones closer and closer together, can you make them more and more
    directional? What stops you?
14. Is a microphone's pattern the same as the pattern of the same shape used as a speaker?

## 2. Destinations

What the viewer can explain or feel at the end that they could not at the start, obvious
first.

1. **Big sources beam, small ones don't, and only the ratio size/wavelength matters.** A
   beam is waves from across the source arriving in step in one direction and out of step
   in the others; the beam is about λ/L radians wide. The tweeter/woofer and
   lighthouse/foghorn questions answer themselves.
2. **A beam is borrowed, not made.** Interference moves energy between directions; it
   creates none. Directivity D = peak / average over the sphere, so a beam of D = 10 is ten
   times louder there because it is quieter almost everywhere else. The "area under the
   pattern" on the sphere is the budget.
3. **Steering is just delay.** A tilted wave reaches the elements at staggered times;
   undo the stagger and they add. Delay-and-sum, phased arrays, flat radars: one move.
4. **Listening is the same picture run backwards (reciprocity).** A transmit pattern is a
   receive pattern. A mic array listens in exactly the beam it would shout in. So D also
   says how much a listening beam turns down a room full of babble coming from everywhere.
5. **Angle and frequency are one variable.** The phase step is ψ = kd sin θ = 2π f d sin θ
   / c, so a fixed array off-axis is a comb filter, and beams narrow as pitch rises. The
   dulling of the turned-away friend is the same fact heard instead of seen.
6. **The pattern is the Fourier transform of the source** (in u = sin θ), seen through a
   window |u| ≤ 1 of real directions. Narrow aperture ↔ wide pattern is the
   uncertainty principle the viewer already met as "short pulse, wide spectrum".
7. **Small arrays can cheat, and the cheat has a price.** Subtracting close mics
   (differential arrays) gives a cardioid from two omnis at any size, up to D = (n+1)² for
   order n, but the wanted signal shrinks like (kd)ⁿ while mic noise does not: about 6 dB
   of hiss per octave per order. Superdirectivity hides huge energy in directions that do
   not exist (outside the window), like an oscillator with very high Q.
8. **Your head is an array with a baffle.** Two ears 17.5 cm apart: time differences up to
   0.66 ms, a shadow above ~600 Hz (ka = 1). A two-element line has rotational symmetry
   about its axis, so it cannot tell front from back: the cone of confusion is that
   symmetry.
9. **A budget the viewer can compute**: given aperture, frequency and mic count, what D is
   possible, and what it costs in noise. (The headphone builder's table.)

## 3. Central pictures

Each: how it fills the frame / how it moves / what it proves.

1. **The ripple tank.** Top-down, whole frame is the water: phase as brightness (or the
   prism wheel for phase, glow for amplitude). One point source: rings march outward. A
   second source appears; dark rays (nodal lines, hyperbolas) open up. *Moves:* the spacing
   d slides apart, the rays multiply; the frequency rises, the rays multiply the same way.
   *Proves:* superposition alone makes loud and silent directions; a silent ray is where
   the two paths differ by λ/2; only d/λ matters (sliding d and sliding f give the same
   film).

2. **The phasor chain for one direction.** A row of N sources on the left third; a ray
   leaves toward direction θ; on the right, each source's contribution is an arrow,
   laid tip to tail. *Moves:* as θ sweeps, each arrow turns by ψ more than its neighbour;
   the chain curls from a straight line (all in step, length N) into an arc, into a closed
   polygon (null), opens again (side lobe), closes again. A polar plot is traced at the same
   time from the chain's tip-to-tail length. *Proves:* the first null is where the chain
   closes into one full turn, i.e. the path difference across the whole source is one λ,
   so sin θ = λ/L. The array factor sin(Nψ/2)/(N sin(ψ/2)) is the chord of that arc.

3. **Huygens' wall.** A long flat source across the bottom of the frame, every point
   emitting a small ring (faint), their envelope a bright flat front climbing the frame;
   near the ends the front frays and curls. *Moves:* the source shrinks from 10λ to λ/4; the
   flat front turns into a circle. *Proves:* a big source makes a flat front, a flat front
   goes straight (a beam), and the edges leak by an angle about λ/L. Small source: nothing
   flat to keep, so it radiates everywhere.

4. **The L/λ dial.** The polar pattern alone, full frame, glowing; a single dial (L/λ,
   log scale from 0.1 to 20). *Moves:* the circle squeezes into a lobe, side lobes bud off
   one at a time each time L passes another λ, the main lobe thins as 1/L. *Proves:* beam
   width ≈ λ/L; the count of side lobes ≈ L/λ; a 20 cm woofer at 100 Hz (L/λ ≈ 0.06), a 3 cm
   tweeter dome at 10 kHz (≈ 0.9) and the same 20 cm woofer at 10 kHz (≈ 6) sit on the
   same dial.

5. **The balloon and its ghost sphere.** 3D: the radiation pattern as a glowing balloon
   (radius = intensity in that direction), and a translucent sphere whose radius is the
   average intensity (same total power). *Moves:* as the array grows, the balloon pushes
   out a long finger forward while its body deflates; the ghost sphere stays the same
   size, because the power is the same. A power gauge never moves. *Proves:* conservation:
   the finger is paid for by the body; D = (finger length)/(ghost radius).

6. **The hat box (sphere → strip).** A sphere sliced into horizontal bands of equal
   height; the bands unroll into a straight strip u = cos θ from −1 to 1, all bands the
   same width. *Moves:* the balloon's surface intensity paints onto the sphere, then onto
   the strip. *Proves:* Archimedes' hat-box theorem: equal heights cut equal areas, so
   averaging over the sphere is just averaging over u. Makes ∫ dΩ = 2π∫du honest, and opens
   the next picture.

7. **The window of real directions (u-space).** A long horizontal axis u; the pattern
   |AF(u)| drawn far past ±1 (periodic for discrete arrays, every λ/d); a bright window
   frame marks −1 ≤ u ≤ 1, everything outside dimmed. *Moves:* (a) steering slides the
   whole curve sideways through the window; (b) widening the spacing past λ/2 shrinks the
   period until a copy of the main lobe walks in from the edge (a grating lobe); (c)
   superdirective weights: inside the window a modest beam, outside two towering lobes.
   *Proves:* steering is a shift; grating lobes come from spacing; superdirectivity puts
   most of its effort into directions that do not exist (evanescent, stored near-field
   energy).

8. **Delay-and-sum on traces.** A row of 8 mics drawn as dots on the left; a tilted plane
   wave sweeps across them; on the right, 8 stacked waveform traces (a short clap or a
   voice) arrive staggered. *Moves:* small sliders delay each trace, the stagger lines up,
   the summed trace at the bottom grows N-fold; a sound from another direction stays
   staggered and its sum stays small. *Proves:* steering without moving; a time delay
   per element is the whole beamformer; N-fold amplitude for the target, √N for random
   noise.

9. **Two dots, one heart (the differential pair).** Two mic dots 1 cm apart at the centre;
   wavefronts from a direction that rotates around them; a polar plot drawn live around
   them. *Moves:* signal B is delayed by d/c and subtracted from A; the trace draws a
   cardioid; changing the internal delay morphs cardioid → supercardioid → hypercardioid →
   figure-8. Then the frequency slides down: the heart keeps its shape but shrinks toward
   the centre while a fixed grey disc (mic noise) does not shrink. *Proves:* directivity
   from subtraction does not need size; its price is a signal that shrinks like kd while
   noise stays.

10. **The power-vs-spacing curve (two monopoles talking to each other).** Two pulsating
    spheres; a gauge of total radiated power. *Moves:* push them together: in step, the
    power climbs to 4× one source (2× expected) as they touch; out of step, it collapses
    toward zero. The curve P/P₀ = 2(1 ± sin kd / kd) draws itself. At d = λ/2, exactly 2×.
    *Proves:* sources at λ/2 do not feel each other (the cross term integrates to zero),
    which is why D = N there; closer than that they push on each other's pressure, and
    out-of-phase close pairs (the superdirective trick) barely radiate at all: you must
    drive them hard for little sound, the transmit-side face of the noise cost.

11. **The head in a plane wave.** Top-down circle (a head) with two ear dots; a plane wave
    arrives from an angle. *Moves:* at 200 Hz the wave flows round the head almost
    untouched; at 4 kHz a shadow forms behind it (the far ear several dB quieter); the
    arrival times at the two ears tick on a clock (Δt up to 0.66 ms). Then 3D: the set of
    directions with the same Δt is a cone around the ear-to-ear axis, glowing. *Proves:*
    the head is a baffle above ka ≈ 1 (≈ 620 Hz); ITD is a two-element array; the cone of
    confusion is the axial symmetry of any line array.

12. **Near field to far field.** A single source close to a line array, its curved
    wavefronts crossing the row; the arrival-time curve drawn above the array (a
    parabola). *Moves:* the source walks away; the parabola flattens toward a straight
    tilted line. A marker at 2L²/λ where the sag across the aperture falls below λ/8.
    *Proves:* "direction" only exists far away; near a big array you focus on a point,
    not a direction (the talker at 1 m from a headband).

13. **The piston (continuous limit).** A vibrating disc (loudspeaker cone) seen from the
    side, its pattern 2J₁(x)/x as a 3D balloon. *Moves:* frequency sweeps up; the balloon
    goes from sphere to forward finger once ka passes ~3.8 (first null). *Proves:* the
    array sum turns into an integral as N → ∞ with L fixed; the loudspeaker you own beams
    above f = 3.83c/(2πa) (≈ 2.1 kHz for a 10 cm radius cone).

14. **The frequency twin.** The same 8-mic array at a fixed off-axis angle; the summed
    output's spectrum drawn live, notches appearing at regular frequencies. *Moves:* the
    angle tilts; the notches slide. Side by side with the polar plot at fixed f. *Proves:*
    the same function sin(Nψ/2)/sin(ψ/2) of ψ = 2πfd sin θ/c, read one way it is a beam,
    read the other a comb filter.

15. **The spotlight of hearing.** A room seen from above with eight talkers in a ring
    (each a glowing dot with its own colour); a beam (a soft cone of light) sweeps round
    from the listener and each talker brightens as the beam passes. *Moves:* steering by
    delays only; the array never turns. *Proves:* a receive beam is a selector; D tells how
    much the others are turned down (diffuse noise rejection).

## 4. Ways of seeing each insight

**Why a big source beams**
- Geometry: path difference d sin θ across the source; when it reaches λ the far edges
  cancel the middle.
- Phasors: the chain curls closed (picture 2).
- Wavefronts: a flat front can only go one way (picture 3).
- Fourier: the pattern is the transform of the aperture; wide aperture, narrow transform.
- Uncertainty: knowing where the wave left (Δx = L) blurs where it goes (Δθ ≈ λ/L).
- Optics: single-slit diffraction; a laser pointer's spot grows with distance, a wider
  beam spreads less.

**Energy is borrowed**
- Balloon and ghost sphere (picture 5).
- Cross terms: |Σ aₙ|² = Σ|aₙ|² + Σ cross terms; averaged over the sphere the cross terms
  vanish at λ/2 spacing: same as orthogonality of sines over a period.
- Mechanics: a lens doesn't make light; it redirects it. A megaphone doesn't amplify; it
  matches impedance and narrows the angle.
- Bookkeeping: D × (beam solid angle) ≈ 4π. A beam of 1/10 of the sky is ten times louder.

**Steering**
- Delay lines on traces (picture 8).
- Sliding the curve through the window (picture 7).
- Tilted wavefront: delays make a "virtual tilted array".
- Mechanical: a marching band turning by having the far end take bigger steps. (Same as
  refraction: the wave front pivots because one side is slower.)

**Reciprocity**
- Time reversal: run the transmit film backwards and the outgoing beam becomes incoming
  wavefronts converging on the array.
- Helmholtz reciprocity: swap source and receiver, the transfer function is the same.
- Linear algebra: the transfer matrix between points is symmetric, G(a,b) = G(b,a).

**Superdirectivity and its cost**
- Hidden lobes outside the window (picture 7c).
- Shrinking heart over fixed noise disc (picture 9).
- Multipoles: monopole, dipole, quadrupole; each order a derivative in space, each
  derivative a factor of k.
- Oscillator Q: a high-Q oscillator stores much energy per cycle and is narrowband;
  a superdirective array stores reactive energy in its near field and is narrowband and
  fragile.

**The head**
- Two-element array with a sphere between (picture 11).
- Cone of confusion as the axial symmetry of a line.
- Pinna as a tiny reflector making direction-dependent notches above ~5 kHz (a comb
  filter again).

## 5. The math

Introduce in this order where used (all wave physics must be introduced: the viewer has
oscillators and complex exponentials, not waves).

1. **A wave.** One oscillator pushing air: p(r, t) = (A/r) cos(ω(t − r/c)). Each point
   farther away repeats the source late by r/c. Wavelength λ = c/f; wavenumber
   k = 2π/λ = ω/c. *Numbers:* 1 kHz → 34 cm; 10 kHz → 3.4 cm; 100 Hz → 3.4 m.
   *Callback:* the ODE solution cos ωt, now with a delay.
2. **1/r and intensity.** The same power spreads over a sphere of area 4πr², so intensity
   I ∝ 1/r² and pressure ∝ 1/r; I = p²_rms/(ρc). dB: 10 log₁₀ of an intensity ratio; +6 dB is
   twice the pressure, +3 dB twice the power.
3. **Going complex.** p = Re[(A/r) e^{i(ωt − kr)}]; the e^{iωt} is shared by every
   source of the same tone, so drop it and keep the arrow (A/r) e^{−ikr}. Reason: adding
   delayed cosines is adding arrows. *Callback:* Euler, cos ωt = (e^{iωt} + e^{−iωt})/2.
4. **Far field.** For a distant point, the paths from two sources d apart differ by
   d sin θ (parallel rays). Phase step ψ = k d sin θ.
5. **Two sources.** |1 + e^{iψ}| = 2|cos(ψ/2)|. Nulls where ψ = π: d sin θ = λ/2.
   *Case:* d = λ/2 → nulls along the line (endfire), maximum broadside.
6. **N sources: a geometric series.** Σₙ₌₀^{N−1} e^{inψ} = (e^{iNψ} − 1)/(e^{iψ} − 1)
   = e^{i(N−1)ψ/2} · sin(Nψ/2)/sin(ψ/2). *Callback:* geometric series; roots of unity
   (the null is where e^{iψ} is an N-th root of unity other than 1).
7. **First null and beam width.** Nψ/2 = π → sin θ₁ = λ/(Nd) = λ/L. Half-power beam width
   ≈ 0.886 λ/L rad ≈ 51° · λ/L. *Numbers:* L = 20 cm: at 1 kHz, λ/L = 1.7 > 1, no null at
   all; at 4 kHz, λ/L = 0.43, null at 25°; at 8 kHz, null at 12°.
8. **Steering.** Add a delay τₙ = n d sin θ₀ / c: ψ = kd(sin θ − sin θ₀). Pattern slides
   in u = sin θ. Beam broadens by 1/cos θ₀ near endfire.
9. **Grating lobes.** AF is periodic in u with period λ/d; a copy enters real space
   unless d < λ/(1 + |sin θ₀|). For full steering d < λ/2. *Number:* 8 kHz → d < 2.1 cm.
10. **Directivity.** D = 4π I_max / ∮ I dΩ (peak over the average over all directions).
    DI = 10 log₁₀ D. Omni: D = 1.
11. **Hat box.** dΩ = 2π du with u = cos θ (measured from the line's axis): every band of
    equal height has equal area. So ∮ I dΩ = 2π ∫₋₁¹ I du.
12. **D = N at half-wave spacing.** ∮|Σ e^{i(...)}|² dΩ = Σₘₙ 4π sinc(kd(m−n)) with
    sinc x = sin x / x. At kd = π, every cross term is sin(π(m−n)) = 0, so the integral is
    4πN; the peak is N²; D = N, *for any steering angle*. *Number:* 8 mics → 9 dB.
    *Callback:* orthogonality of sines; the DFT.
13. **Long line.** D ≈ 2L/λ broadside (check: L = Nλ/2 gives N); endfire D ≈ 4L/λ
    (Hansen–Woodyard tuning ≈ 1.8× more). *Numbers:* L = 20 cm broadside: 1 kHz → 1.2
    (nothing), 4 kHz → 4.7 (6.7 dB), 8 kHz → 9.3 (9.7 dB).
14. **Aperture formula.** D ≈ 4πA/λ² for a large flat aperture of area A (piston: D = (ka)²).
    *Number:* 20 cm dish at 4 kHz: D ≈ 54 (17 dB). Parabolic mic of 50 cm: beams only
    above ≈ 700 Hz. Same formula as antenna gain and telescope collecting area.
15. **Piston.** p(θ) ∝ 2J₁(ka sin θ)/(ka sin θ); first null ka sin θ = 3.83. Only state the
    result; the integral stays out. *Callback:* the line sum's sinc, now for a disc.
16. **Two-source power with coupling.** P(d) = 2P₀(1 ± sin kd / kd). In step and touching: 4P₀;
    out of step and close: P ≈ 2P₀ (kd)²/3.
17. **Differential pair.** Output A − B·e^{−iωτ}. For small kd: ≈ ikd[(cτ/d) + cos θ]
    → first-order pattern a + (1 − a) cos θ. D = 1/(a² + (1 − a)²/3).
    Cardioid a = ½: D = 3 (4.8 dB). Hypercardioid a = ¼: D = 4 (6.0 dB, the maximum for
    two mics). Figure-8 a = 0: D = 3. Order n: D_max = (n + 1)².
18. **Noise cost (white noise gain).** WNG = |wᴴv|²/‖w‖² (signal power gain over the
    uncorrelated-noise power gain). Delay-and-sum: WNG = N. Cardioid pair: (2 sin kd)²/2.
    *Numbers:* d = 1 cm: 2 kHz → −6 dB; 200 Hz → −26 dB. Each octave down costs 6 dB
    (12 dB for second order).
19. **Array gain against babble.** Against noise arriving equally from everywhere
    (diffuse), the beamformer's gain is D. Against uncorrelated mic noise, it is WNG. The
    whole design is the trade between them.
20. **Head numbers.** ITD = (a/c)(θ + sin θ) (Woodworth), max ≈ 0.66 ms; head shadow
    from ka = 1 at ≈ 620 Hz.
21. **Fraunhofer distance.** r_F = 2L²/λ. *Number:* L = 20 cm at 4 kHz → 0.93 m. A talker
    at conversation distance sits at the edge of the far field.
22. **Beam solid angle.** Ω_A ≈ 4π/D. A D = 10 beam covers a tenth of the sky.

## 6. Cases to test it on

1. Two sources λ/2 apart, in step: maximum broadside, nulls along the axis.
2. Same, out of step: the opposite (endfire maximum).
3. λ/4 apart with a quarter-period delay: a heart with an exact null behind
   (|AF| = 2|cos(π(cos θ − 1)/4)|). The bridge from arrays to differential mics.
4. λ apart: four lobes, the first grating-lobe pair.
5. Woofer vs tweeter of the same 10 cm radius: at 200 Hz (ka = 0.37) a sphere; at
   8 kHz (ka = 15) a pencil.
6. A human mouth (radius ~2 cm) for vowels (500 Hz, ka ≈ 0.18) and sibilants
   (8 kHz, ka ≈ 2.9): why "s" disappears when someone turns.
7. Headband line of 8 mics across 20 cm at 500 Hz, 1, 4, 8 kHz: from nothing to a beam,
   spacing 2.86 cm, which is λ/2 at 6.0 kHz: above that, steered beams grow grating lobes
   (broadside ones only from 12 kHz, where d = λ).
8. Steering the same line to 0°, 30°, 60°, 90°: the beam fattens toward endfire, and the
   broadside-at-90° pattern is a disc, not a pencil (rotational symmetry).
9. Concert line arrays: a tall stack beams vertically and is wide horizontally.
10. Hearing aid: two mics 12 mm apart on one device, a hypercardioid that falls apart
    below ~300 Hz.
11. Bat at 50 kHz: λ = 6.9 mm, mouth ~5 mm across: a bat's call is a beam. Dolphin's melon:
    a lens of fat. Owl facial disc: a dish.
12. Radio telescope arrays (VLA, VLBI): an aperture the size of the Earth.
13. Cupping a hand: a small dish of ~10 cm, D gains a few dB above ~1–2 kHz.
14. A parabolic sports mic at 200 Hz (no beam) and 4 kHz (a strong one).

## 7. Connections

- **Optics:** single slit, diffraction grating (grating lobes are its orders), telescope
  resolution 1.22 λ/D, Fraunhofer and Fresnel diffraction, Huygens' principle, Babinet.
- **Fourier:** far field = Fourier transform of the aperture weights; tapering an array
  (Hann, Chebyshev) is window design in FIR filters: lower side lobes, wider main lobe,
  the same trade. Delay-and-sum on a grid of directions is a DFT over space (Butler
  matrix).
- **Uncertainty:** Δx Δk ≥ ... ; short pulse/wide spectrum = small source/wide pattern.
- **Roots of unity and geometric series:** nulls of the array are N-th roots of unity.
- **Linear algebra:** steering vectors, beamformer weights as w; D and WNG are Rayleigh
  quotients; MVDR = minimize wᴴRw subject to wᴴv = 1 (an eigen/constraint problem);
  reciprocity = symmetric Green's matrix.
- **ODE oscillators:** Q factor, stored energy, bandwidth: superdirective arrays are
  high-Q and narrowband; Chu's limit for small antennas, Q ≳ 1/(ka)³.
- **Multipoles and spherical harmonics:** monopole, dipole, quadrupole ↔ differential
  orders; (n + 1)² = number of spherical harmonics up to order n.
- **Archimedes' hat-box theorem** for averaging over a sphere.
- **Evanescent waves:** total internal reflection; the near field of superdirective arrays.
- **Antennas and radio:** gain = 4πA/λ², phased-array radar, 5G beamforming, Starlink
  dishes (flat, electronically steered).
- **Biology:** ears, pinnae, owl discs, bat calls, dolphin melons; the ear's ITD/ILD
  duplex theory (Rayleigh, 1907).
- **Mechanics:** coupled oscillators pushing on each other (mutual radiation impedance),
  a marching band wheeling, a refracting wavefront.
- **Quantum:** a single photon through N slits gives the same sin(Nψ/2)/sin(ψ/2).

## 8. Things that can be heard

1. A voice or music walking around a loudspeaker (or a talker turning): highs leave
   first. Hear the dulling, then see the polar plot that explains it.
2. Two speakers with a steady tone, a listener walking across the room: the tone fades
   and returns at nulls; then a chirp, and the nulls sweep past.
3. The comb filter: an array sum off-axis of noise or a voice, the "jet/flanger" sound;
   tilting the angle moves it.
4. A spotlight beam sweeping a ring of eight talkers: each voice comes forward in turn
   (the cocktail party, solved by delays).
5. Differential pair at low frequency: the hiss rising as the beam is pushed more
   superdirective, or as the pitch falls. Hear the noise cost.
6. Binaural: a sound circling the head; then two sounds front and back with the same
   ITD and no pinna cue, indistinguishable (cone of confusion).
7. Head shadow: a low hum and a high hiss from the side, heard through each ear in turn.
8. Grating lobe: a beam aimed at one talker that also lets in a second talker from a
   specific other direction at high frequencies only.
9. The near-field difference: a whisper close to an array versus the same far away.

## 9. Transitions

1. The ripple tank zooms out until the rings are tiny; the dark rays become spokes; a
   circle at the edge reads off the brightness and becomes the polar plot.
2. The phasor chain's tip-to-tail length leaves a trail that is the polar plot.
3. The polar plot spins about the array axis into a 3D balloon (a line array's pattern
   is a body of revolution).
4. The balloon's sphere slices into hat-box bands that unroll into the u-strip.
5. The u-strip widens past ±1 to show the invisible part (window).
6. Time reverses: outgoing wavefronts run back into the array: transmit becomes receive.
7. The row of sources shrinks to two dots and the dots slide together: arrays become
   differential pairs.
8. A head circle grows around the two dots: the pair becomes the ears.
9. The angle slider and the frequency slider swap places (beam ↔ comb filter).
10. The single source from the opening is replaced by the piston as N → ∞.

## 10. Endings

1. Back to the friend turning away, now with the polar balloon around their mouth
   shrinking its finger as frequency falls; the dulling is the balloon.
2. The ledger reassembled into one budget line: beam ≈ λ/L, D ≈ 2L/λ, D ≤ N at λ/2,
   D ≤ (n+1)² for order n at a noise cost of ~6n dB per octave.
3. The spotlight of hearing landing on one talker in a crowd: the headphones as the
   video's machine.
4. Zoom out from the ripple tank to radio telescopes on the Earth: the same sum at
   every scale.
5. The window of real directions: everything outside it is what a beam costs.
6. "A beam is a debt that other directions pay": the balloon with its ghost sphere.

## 11. For the headphones

1. **Orientation matters more than mic count.** Mics on the two earcups form a
   left–right line, whose broadside is front *and* back (axial symmetry: the cone of
   confusion). To pick "front only" you need extent front-to-back: an endfire pair on each
   earcup (1–2 cm, like hearing aids), or mics along the headband arc.
2. **Budget per band.** Broadside 20 cm: D ≈ 1.2 at 1 kHz, 4.7 at 4 kHz, 9 at 8 kHz.
   Below ~1.5 kHz a delay-and-sum headband does almost nothing; use differential
   (superdirective) pairs there, regularized.
3. **Regularize the noise cost.** Constrain WNG (e.g. ≥ −10 dB) per frequency: hypercardioid
   down to where WNG hits the floor, relax toward omni below. With 1 cm spacing, a
   first-order pair costs ~26 dB at 200 Hz.
4. **Matching.** Differential arrays need mics matched to ~0.1–0.5 dB and a few degrees of
   phase, or calibration per unit; mismatch fills the rear null.
5. **Wind is the enemy.** Wind noise is uncorrelated between mics, so superdirective
   arrays amplify it exactly like mic self-noise; detect and fall back to omni.
6. **Near field.** A talker at 1 m is inside 2L²/λ for a 20 cm aperture at ≥ 4 kHz: focus
   on a point (spherical delays), not a direction.
7. **Use the head.** Mics on a head are not free-field: steering vectors should be measured
   on a head (HRTF-based), and the head shadow gives free directivity above ~1 kHz.
8. **Nulls are cheaper than beams.** N mics can place N − 1 nulls; adaptive MVDR on a few
   interferers can beat a fixed beam in a café.
9. **Spacing ceiling.** Spacing below λ/2 at the top frequency (2.1 cm at 8 kHz) or grating
   lobes let in other talkers; or low-pass the beamformer and pass high frequencies
   through the head-shadowed ear mic.
10. **Keep the listener's cues.** Output the beam binaurally (apply the beam as a common
    gain per time-frequency bin to both ears) so ITD/ILD survive and the listener still
    knows where the talker is.
11. **Latency.** Hear-through needs end-to-end latency under ~5–10 ms or the direct sound
    leaking past the earcup combs with the processed one: favour short filters or
    low-latency filterbanks.
