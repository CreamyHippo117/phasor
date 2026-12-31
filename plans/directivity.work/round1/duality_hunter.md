# Round 1: Duality hunter

Lens: what other object is secretly the same as this one? The answer here is "almost
everything": a row of microphones is an FIR filter with its taps laid out in space; the
beam pattern is a Fourier transform; beam width × aperture ≈ λ is the uncertainty
principle; a loudspeaker's lobes are a telescope's Airy rings; a speaker and a microphone
are the same object run forwards and backwards in time. The video could make the viewer
see one object wearing six costumes.

Numbers use c = 343 m/s. Numbers marked (check) need a source in step 9.

## The duality table (the spine of this lens)

| Directivity | Its twin | What carries across |
| --- | --- | --- |
| N mics, spacing d, weights w_n | FIR filter, taps h_n, one sample apart | sum Σ w_n e^(−inψ) with ψ = kd sinθ ↔ Σ h_n e^(−inΩ) |
| beam pattern vs angle | frequency response vs frequency | the same curve; ψ = 2π (d/λ) sinθ plays Ω |
| uniform weights | moving average | Dirichlet kernel sin(Nψ/2)/(N sin(ψ/2)) |
| taper (Hann, Chebyshev) | window in filter design | lower sidelobes, wider main lobe; same tables |
| steering by a phase ramp | modulation / frequency-shift theorem | the pattern slides along u = sinθ |
| spacing > λ/2 → grating lobes | sampling below Nyquist → aliasing | d ≤ λ/2 is the spatial Nyquist rate |
| nulls of the pattern | zeros of H(z) on the unit circle | Schelkunoff 1943: AF(z) = Σ w_n z^n |
| visible region |sinθ| ≤ 1 | a window on the frequency axis | only an arc of the unit circle is "real" |
| continuous aperture a(x) | continuous-time signal | pattern = Fourier transform of a(x) at k sinθ |
| aperture L × beamwidth ≈ λ | duration × bandwidth ≈ 1 | the uncertainty principle |
| directivity D ≈ 2L/λ | Shannon number 2BT | degrees of freedom; beams that fit in the sky |
| element pattern × array factor | convolution ↔ product | pattern multiplication |
| differential mic (subtract two mics) | first-difference filter 1 − z^(−1) | high-pass; d/dx ↔ ik cosθ |
| superdirectivity | inverting an ill-conditioned matrix | tiny Slepian eigenvalues; noise blows up |
| loudspeaker pattern | microphone pattern | reciprocity; time reversal |
| mic near a wall | 2-tap comb filter 1 + z^(−D) | image source; the same object in space and time |
| baffled circular piston | Airy disk, telescope | 2J₁(x)/x, first null 1.22 λ/D |
| a lens / dish focal plane, Butler matrix | the FFT | direction → position; all beams at once |
| your two ears | a 2-element array with the head as baffle | ITD/ILD; phase ambiguity = spatial aliasing |
| crystal, X-ray diffraction | 3D array, grating lobes | Bragg spots = grating lobes of a 3D lattice |

## Opening questions

1. Here are eight arrows of a filter's impulse response and eight microphones in a row.
   Which picture is which? (They are the same picture rotated: the time axis laid down
   into space.)
2. Why does a radio telescope have to be the size of a valley when your eye is 3 mm
   across? (Your eye, at the diffraction limit, out-resolves Arecibo at 21 cm: 0.77
   arcmin against 2.9 arcmin. Same formula, 1.22 λ/D.)
3. If you play a megaphone backwards in time, does it become an ear trumpet? Does a
   loudspeaker "hear" in the same shape it "speaks"?
4. Walk around a big loudspeaker: why does it sound duller off to the side? Is turning
   your head the same as turning a treble knob?
5. Two speakers play one tone; step sideways and it goes loud, quiet, loud. Is that a
   frequency response, drawn in the room?
6. Why do the rings around a star in a telescope photo look exactly like the lobes around
   a loudspeaker?
7. Mics spaced too far apart hear a ghost talker in a second direction. Where have you
   seen that ghost before? (A wagon wheel spinning backwards in a film: aliasing.)
8. Can a 20 cm headband hear a narrow beam of a man's voice at 200 Hz, where the
   wavelength is 1.7 m? What law says no, and what does cheating it cost?
9. Your phone has three mics a few cm apart. How can it pick out your voice when every
   mic is smaller than the wavelength?
10. Where does a filter's stopband go when the filter is made of microphones? (Into the
    sky: the directions it refuses.)
11. Why can a pulse not be both short and pure in pitch, and why can a speaker not be
    both small and directional? Is that one question?
12. How many different directions can an array of length L tell apart? (About 2L/λ: the
    same count as the number of independent samples in a signal of bandwidth B and length
    T, 2BT.)
13. You hear where a sound comes from with two ears 18 cm apart. Why are you bad at it for
    bass and for one band in the middle? (The ears alias.)
14. A beam that points 60° off to the side is twice as wide as one pointing straight
    ahead. Why should turning a beam fatten it?

## Destinations

1. (Obvious) Big sources beam because sound from across the source adds in step only in a
   few directions; the beam is about λ/L wide, and small sources (L ≪ λ) spray everywhere.
2. A row of microphones is an FIR filter whose taps sit in space instead of time.
   Everything the viewer knows about filters is beam design: averaging is a broadside beam,
   windows are sidelobe control, the shift theorem is steering, aliasing is grating lobes,
   zeros are nulls.
3. The beam pattern is the Fourier transform of the aperture, seen through a window
   |sinθ| ≤ 1. That window is the only thing acoustics adds; it is why small sources
   cannot beam (the whole visible window fits inside the main lobe of a narrow transform)
   and where superdirectivity hides its energy (outside the window, in "invisible space").
4. Beamwidth × aperture ≈ λ is the uncertainty principle, the same one as duration ×
   bandwidth ≈ 1 and as Δx·Δk ≥ ½ for a photon through a slit. Optics' diffraction limit and
   a loudspeaker's beam are one fact.
5. Directivity counts degrees of freedom: D ≈ 2L/λ for a line, (ka)² = 4πA/λ² for a disk,
   N for N elements at λ/2: the number of distinct beams that fit in the sky. Beating it
   (superdirectivity, up to N² for endfire) means inverting a matrix whose small
   eigenvalues amplify noise.
6. Speaking and listening are the same object: reciprocity makes a mic array's listening
   pattern the pattern it would have as a speaker array. So every beam picture in the video
   is a listening picture too, and the person can design their headphones by thinking of
   them as loudspeakers.
7. (Feeling) The sky is a frequency axis. Directions are frequencies, a beam is a band-pass,
   a null is a notch, and the whole hemisphere is one period of a spectrum.
8. (Feeling) One picture at every scale: earbud mics, a loudspeaker, a pupil, a radio dish,
   the Event Horizon Telescope (λ/D ≈ 21 µas), a crystal under X-rays. Only L/λ changes.
9. Your own head is a 2-element array with a baffle; its ITD ambiguity is spatial aliasing
   and its level difference is a piston's beam growing as ka passes 1 (about 620 Hz).

## Central pictures

1. **The axis that lies down.** Frame: an FIR impulse response, eight vertical arrows
   (taps h_n) standing along a horizontal time axis, centred, glowing. Motion: the time axis
   tilts and lies down into a row of eight microphones on a floor plane; the arrows become
   the mics' weights; a plane wave sweeps in. Proves: the array sum and the filter sum are
   the same expression, term for term, with ψ = kd sinθ in place of Ω.
2. **The phasor chain closing into a polygon.** Frame: full screen, N unit arrows laid head
   to tail, each turned by ψ from the last; beside it (small) a polar plot dot at the
   current angle. Motion: θ sweeps from broadside; ψ grows; the chain curls; at ψ = 2π/N it
   closes into a regular N-gon and the resultant vanishes (first null); it opens again
   (sidelobe), closes into a star polygon (second null); at ψ = 2π every arrow points the
   same way again: a grating lobe. Proves: nulls are closed polygons; first null at
   ψ = 2π/N, so sinθ = λ/(Nd) = λ/L; grating lobes appear when ψ can reach 2π (d ≥ λ for an
   unsteered beam, d > λ/2 once it may be steered anywhere); the same chain is the
   frequency response of a moving average.
3. **The unit circle with zeros (z-plane).** Frame: a large unit circle, N−1 zeros as
   beads on it, a bright arc marking the visible region from angle −kd to +kd; a point z
   walks the arc as θ goes from −90° to +90°; lines from z to every zero. Motion: the
   product of the distances is the gain, drawn live as the polar pattern beside it. Change
   d: at d = λ/2 the arc is exactly the whole circle; d < λ/2 leaves part of the circle
   "invisible"; d > λ/2 the walk overlaps itself (grating lobes). Drag a zero: a null
   moves in the room. Proves: |AF| = Π|z − z_m| (factoring a polynomial, which they know);
   null steering = placing zeros = notch filter design; spatial aliasing = the arc
   wrapping past 2π.
4. **Unrolling the polar plot.** Frame: a polar beam pattern centred, then unrolled onto a
   horizontal u = sinθ axis with a bright window |u| ≤ 1 and, faintly beyond it, the
   pattern continuing periodically (for an array) or decaying (for a continuous
   aperture). Motion: steering slides the whole periodic pattern under the fixed window;
   increase spacing and the period shrinks so a second peak slides into the window; shrink
   the array and the main lobe widens until it fills the window. Proves: steering = shift
   theorem (a shift in u, not in θ; mapping back to θ fattens the beam by 1/cosθ₀, twice at
   60°); grating lobes = aliases; small source = omni because the window is inside the main
   lobe.
5. **Space-time stripes (the slant stack).** Frame: a plane with mic position x across and
   time t up; a passing wave is a set of tilted stripes, slope = sinθ/c. Motion: delay-and-
   sum shears the picture until the stripes for the chosen angle stand vertical, then
   collapses each row by summing; stripes from other angles stay tilted and sum to grey.
   Then the 2D Fourier transform of the same picture: plane waves become lines through the
   origin in (k_x, ω); all real sound lives inside the cone |k_x| ≤ ω/c. Proves: a
   beamformer is a fan filter in (k, ω) (seismic "f-k filtering", the Radon transform /
   slant stack of geophysics); the visible region is the cone.
6. **The angle-frequency map.** Frame: a heat map, angle θ across, frequency f up, colour =
   |AF|. Contours are hyperbolas f·sinθ = const. Motion: a horizontal slice is the beam
   pattern at one frequency; a vertical slice is the filter the array applies to a talker
   at one angle. Slide the slice. Proves: angle and frequency enter only as (d/λ) sinθ, so
   off-axis sound is low-pass filtered: walking around a speaker is turning a treble knob;
   at low f every slice is flat (no beam).
7. **Fourier pairs, aperture ↔ pattern.** Frame: split, aperture weights on the left (the
   source seen face-on as glowing stripes), pattern on the right (unrolled on u). Motion:
   morph the aperture: rect → sinc pattern; Hann → low sidelobes; Gaussian → Gaussian (no
   sidelobes: a laser's beam); two points → cosine fringes (Young's two slits; two mics);
   comb → comb (a grating; grating lobes); comb × rect → periodic sinc (Dirichlet). Widen
   the aperture and the pattern narrows. Proves: the pattern is the FT of the aperture, and
   each property they know (scaling, shift, modulation, convolution) is a beam fact.
8. **Pattern multiplication.** Frame: an aperture built as (one element) ⊛ (comb of
   positions); above it the element's own pattern and the array factor; below, their
   product. Motion: change the element (omni, cardioid capsule, a piston) and watch the
   product reshape; grating lobes get cut by the element's pattern. Proves: convolution ↔
   product; so "directional capsules in an array" multiply their patterns.
9. **The ladder of scales.** Frame: one Airy pattern (2J₁(x)/x, rings) fills the centre and
   stays; around it, objects swap in at the same apparent size: a 30 cm woofer at 4 kHz,
   a 3 mm pupil at 550 nm, Arecibo at 21 cm, the Earth for the EHT at 1.3 mm, a tweeter, an
   ultrasonic "audio spotlight". Motion: only the label L/λ changes; zoom from Earth size
   down to a pupil without the rings changing. Proves: directivity depends only on L/λ;
   1.22 λ/D is the same for light, radio and sound.
10. **Reciprocity: the film run backwards.** Frame: a loudspeaker array emitting a steered
    beam, wavefronts spreading. Motion: time reverses; the same wavefronts converge back
    into the array; the drivers become mics; the pattern overlay stays the same. Then a
    talker in the beam direction: the mics' summed output is loudest exactly there.
    Proves: the receive pattern equals the transmit pattern (same delays, negated); a
    mic array listens through the same beam (the person's headphones are a loudspeaker
    design problem).
11. **Counting beams in the sky.** Frame: the u-axis window |u| ≤ 1 with N orthogonal
    beams (DFT columns) packed side by side, each a sinc of width 2/N in u; below them the
    butterfly wiring of a Butler matrix / FFT. Motion: lengthen the array; beams narrow and
    more of them fit; count them: about 2L/λ. Proves: D ≈ 2L/λ (broadside line) is the
    number of independent beams = degrees of freedom; an FFT across the mics forms them all
    at once.
12. **Invisible space and the cost of superdirectivity.** Frame: the u-axis extended far
    past ±1, the visible window bright, the rest dark. Motion: design a superdirective
    pattern: inside the window a narrow beam; outside it, enormous lobes towering off the
    top of the frame; near the array, those lobes are evanescent fields hugging the mics,
    storing energy that never leaves. Then add mic self-noise: the output is buried.
    Proves: a beam narrower than λ/L is paid for by gain in invisible space, which amplifies
    uncorrelated noise; the Chu-limit idea for small antennas is the same object.
13. **Differential mic as a derivative.** Frame: a plane wave passing two mics close
    together; their difference drawn as a third trace. Motion: rotate the wave direction;
    the difference traces ik d cosθ: a figure-8; add one omni: cardioid; add a delay τ:
    move the null from 90° to 180°. Proves: subtracting = differentiating in space = the
    FT derivative rule d/dx ↔ ik_x with k_x = k cosθ; the 6 dB/octave loss of a first-order
    differential mic is the derivative's ω in front.
14. **The image source and the comb filter.** Frame: a source above a hard floor, its
    mirror image below; interference lobes drawn in the room; beside it, a spectrum with
    comb notches. Motion: raise the source; lobes multiply in space and notches multiply in
    frequency together. Proves: a reflecting surface makes a 2-element array (in space) and
    a 2-tap comb filter (in time) at once; boundary mics gain 6 dB on the wall because the
    image adds in phase.
15. **The Slepian eigenvalue plunge.** Frame: the N×N matrix of correlations between mics
    in a diffuse field (sinc(k d_mn)), drawn as a heat map, with its eigenvalues as a bar
    chart beside it. Motion: lengthen the array; about 2L/λ eigenvalues sit near the top,
    then the rest plunge toward zero. Proves: only ~2L/λ patterns are "cheap"; the rest
    (the superdirective ones) cost 1/λ_small in noise; the same matrix concentrates a
    signal in time and band (prolate spheroidal functions).
16. **The head as an array.** Frame: a head seen from above, two ears, a sound coming in
    from an angle; ITD drawn as a path difference, ILD as a shadow. Motion: raise the
    frequency; the shadow deepens past ka ≈ 1 (620 Hz) — the head becoming a beaming
    piston; the phase of the path difference wraps around once delay exceeds half a period —
    two directions now give the same phase: a grating lobe inside your head. Proves:
    Rayleigh's duplex theory is directivity plus aliasing.

## Ways of seeing each insight

**Why big sources beam**
- Phasor chain: across a big source the phases sweep through many turns, so the chain
  curls shut for every direction but one.
- Fourier: a wide aperture is a "long signal", its transform is narrow.
- Huygens: every point of the face is a little source; the array sum is Huygens' sum.
- Counting: a beam narrower than the sky fits only once L > λ (the first null needs
  λ/L < 1 to land at a real angle).
- Uncertainty: knowing "where along the face" the sound came from fuzzes "which way it
  went", and the reverse.

**Steering**
- Shift theorem: multiply weights by e^(inψ₀), slide the pattern.
- Time delays: shear the space-time stripes so the chosen slope stands vertical.
- Geometry: tilt the virtual "face" of the array; the wavefront it would emit is tilted.
- z-plane: rotate all zeros around the circle by ψ₀.
- Phase vs true delay: phase-only steering squints with frequency (the beam moves with f),
  true time delay does not; this is a filter's linear phase vs constant phase shift.

**Sidelobes**
- Windows: the same Hann/Hamming/Chebyshev tables; the first sidelobe of a uniform array is
  about −13.3 dB, Hann about −31.5 dB.
- Gibbs: sharp edges in the aperture ring in the pattern, as a sharp edge in time rings in
  frequency.
- Dolph-Chebyshev (1946): equal-ripple sidelobes, designed for antennas and later used for
  filters (check the direction of borrowing).

**Directivity**
- Peak over average: D = 4π I_max / ∫ I dΩ.
- Antenna area: D = 4π A / λ² (A in units of λ²/4π): for a piston, (ka)².
- Degrees of freedom: Shannon number 2L/λ.
- Noise averaging: N mics in isotropic noise at λ/2 spacing gain N, as averaging N
  independent noisy readings gains N in power.

**Superdirectivity**
- Energy parked in invisible space |u| > 1.
- Zeros crowded into the visible arc of the unit circle (Schelkunoff).
- Huge alternating weights that nearly cancel: a high-order derivative filter.
- Small eigenvalues of the noise matrix inverted (MVDR with isotropic noise).

**Reciprocity**
- Time reversal of the field.
- Symmetry of the Green's function G(a, b) = G(b, a): source at a, listen at b, is the
  same as source at b, listen at a.
- Linear algebra: the transfer matrix from drivers to far field and the one from far field
  to mics are transposes.

## The math

- **The array sum.** A plane wave from angle θ reaches mic n (spacing d) with path delay
  n d sinθ / c, phase n·kd sinθ = nψ, k = 2π/λ. Output Σ w_n e^(−inψ). Callback beside it:
  H(e^(iΩ)) = Σ h_n e^(−inΩ) from their signals course.
- **Geometric series.** Uniform weights 1/N: Σ e^(−inψ)/N = e^(−i(N−1)ψ/2) · sin(Nψ/2)/(N
  sin(ψ/2)). Callback: the finite geometric series and the moving-average filter.
- **First null:** Nψ/2 = π → ψ = 2π/N → sinθ = λ/(Nd) = λ/L. Worked: N = 8, d = λ/2 →
  sinθ = 1/4 → 14.5°.
- **Continuous limit:** Σ → ∫ a(x) e^(−ikx sinθ) dx: the Fourier transform of the aperture
  at spatial frequency k sinθ/2π = sinθ/λ. Uniform a(x) of length L: sinc(L sinθ/λ).
  Callback: FT of a rectangular pulse is a sinc.
- **Uncertainty:** first null sinθ = λ/L; L·Δ(sinθ) ≈ λ. Callback: T·B ≈ 1 for a pulse.
  Physics: p = ħk, so Δx Δp ≥ ħ/2 is the same statement for a photon through a slit.
- **Steering:** w_n = e^(inψ₀)/N → pattern(ψ − ψ₀): shift theorem. Width in θ: Δθ ≈
  λ/(L cosθ₀). Worked: at θ₀ = 60°, cosθ₀ = ½, twice as wide.
- **Spatial Nyquist:** no grating lobe when steering anywhere needs d ≤ λ/2 (generally
  d ≤ λ/(1 + |sinθ₀|)). Grating equation d(sinθ − sinθ₀) = mλ, the diffraction-grating
  equation of optics. Worked: top frequency 8 kHz, λ = 4.3 cm → d ≤ 2.1 cm.
- **Zeros:** AF(z) = Σ w_n z^n, z = e^(iψ). |AF| = |w_{N−1}| Π |z − z_m|. Visible arc:
  arg z ∈ [−kd, kd].
- **Piston:** circular, radius a, baffled: pattern 2J₁(ka sinθ)/(ka sinθ). First null
  ka sinθ = 3.832 → sinθ = 1.22 λ/D. Worked: 30 cm woofer at 4 kHz (λ = 8.6 cm): 20°;
  at 1 kHz, 1.22 λ/D = 1.4 > 1: no null, nearly omni. Callback: Airy disk, eye resolution
  0.77 arcmin at 550 nm with a 3 mm pupil.
- **Directivity:** D = 4π I_max/∫I dΩ. Large piston D ≈ (ka)² = 4πA/λ²; long broadside
  line D ≈ 2L/λ; ordinary endfire line ≈ 4L/λ, Hansen-Woodyard ≈ 7.2L/λ (check); N
  isotropic elements at λ/2, broadside: D = N exactly; endfire with d → 0: Uzkov's limit
  N² (check).
- **Differential mics:** p(x + d) − p(x) ≈ d ∂p/∂x = ikd cosθ p: figure-8, D = 3. With
  internal delay τ: 1 − e^(−iω(τ + d cosθ/c)); τ = d/c gives cardioid ∝ 1 + cosθ, D = 3
  (4.8 dB); hypercardioid D = 4 (6.0 dB); n-th order max (n+1)²: second order 9 (9.5 dB).
  On-axis level |1 − e^(−2ikd)| = 2 sin kd ≈ 2kd. Worked: d = 1 cm, 500 Hz: kd = 0.092,
  level ≈ −15 dB relative to one mic, and it falls 6 dB per octave below that.
- **Fraunhofer distance** 2L²/λ (where "far field" begins). Worked: L = 20 cm at 4 kHz:
  0.93 m. A talker across a table is at the border; nearer, beamforming becomes focusing
  (quadratic phase: a lens, a chirp).
- **Slepian/Shannon:** the diffuse-noise correlation matrix R_mn = sinc(k|x_m − x_n|)
  (sin x/x) has about 2L/λ eigenvalues near their maximum and the rest near zero.
  Superdirective weights w ∝ R⁻¹v; white-noise gain |wᴴv|²/‖w‖² collapses.
- **Head:** Woodworth ITD = (a/c)(θ + sinθ); a = 8.75 cm → 0.66 ms at 90°. Head shadow
  from ka ≈ 1: f ≈ c/(2πa) ≈ 620 Hz. Interaural path up to ~22 cm: phase is unambiguous
  for every direction only while λ/2 ≥ 22 cm, below about 780 Hz (check against hearing
  data: fine-structure ITD use fades around 1-1.5 kHz).
- **EHT:** λ = 1.3 mm, D = Earth (12 742 km): λ/D ≈ 1.0×10⁻¹⁰ rad ≈ 21 µas.
- **Arecibo:** 1.22 × 0.21 m / 305 m ≈ 2.9 arcmin, worse than a 3 mm pupil's 0.77 arcmin.
- **Audio spotlight:** 40 kHz, λ = 8.6 mm, 20 cm face: λ/L ≈ 0.043 rad ≈ 2.5°.

## Cases to test it on

1. N = 2, d = λ/2: pattern cos(ψ/2), two lobes, nulls at ±90° (broadside); the same pair
   with a delay: endfire cardioid.
2. N = 8 uniform, d = λ/2: first null 14.5°, sidelobe −13 dB; then Hann-tapered: sidelobes
   gone, beam wider.
3. Same array steered to 60°: beam twice as wide; then d = λ: a grating lobe appears where
   d(sinθ − sinθ₀) = −λ → sinθ = 0.866 − 1 = −0.134 → −7.7°: a ghost almost straight ahead.
4. Continuous aperture L = λ, 2λ, 10λ: no null, one null, many sidelobes.
5. Gaussian taper: no sidelobes at all (a laser beam's profile).
6. Baffled piston at ka = 1, 3, 10 (D ≈ 1-ish, ~9, ~100).
7. Random sparse array (a radio interferometer): a sharp beam on a speckled sidelobe
   floor about 1/N in power.
8. 2D square array: grating lobes form the reciprocal lattice; crystal X-ray spots are the
   same thing in 3D.
9. A talker at 1 m (near field) vs 10 m (far field) for a 20 cm array at 4 kHz.
10. The head: a sphere with two ears, 200 Hz (nothing), 700 Hz (shadow begins, phase
    still good), 3 kHz (shadow strong, phase ambiguous).
11. Superdirective 2-mic endfire at d = 1 cm across 100 Hz – 4 kHz: perfect hypercardioid
    shape at every frequency, and the noise floor climbing as f falls.
12. A speaker near a floor (image): comb notches in frequency and lobes in space together.

## Connections to other mathematics and the physical world

- **DSP:** FIR design (windows, Parks-McClellan equiripple), the z-transform, aliasing,
  the DTFT. A beam pattern can be designed with a filter-design routine by renaming Ω to ψ.
- **Fourier analysis:** aperture ↔ pattern pairs; convolution theorem (pattern
  multiplication); scaling theorem (bigger aperture, narrower beam); Gibbs ringing.
- **Quantum mechanics:** Δx Δk ≥ ½; single-photon double slit; electron diffraction.
- **Optics:** Fraunhofer diffraction, the single slit (sinθ = λ/a), Airy disk, Rayleigh
  criterion, diffraction gratings (grating lobes), Fourier optics (a lens takes a Fourier
  transform in its focal plane), holography.
- **Radio:** phased-array radar, 5G and satellite-internet antennas (electronic steering),
  Yagi-Uda (endfire, near-superdirective), the VLA and LOFAR, the Event Horizon Telescope,
  aperture synthesis: correlations between pairs of antennas sample the Fourier transform
  of the sky (van Cittert-Zernike theorem), Earth's rotation sweeps the baselines.
- **Linear algebra:** steering vectors as columns; delay-and-sum = a dot product; for
  d = λ/2 the beams at u = 2m/N are the DFT basis, so beamforming is a change of basis;
  superdirectivity = inverting an ill-conditioned matrix; Slepian's prolate functions.
- **Information theory:** degrees of freedom of a field on an aperture, 2L/λ, = Shannon's
  2BT.
- **Crystallography:** X-ray diffraction is the 3D array factor of the atoms; Bragg's law
  is the grating equation; Photo 51's X is the transform of a helix.
- **Geophysics:** slant stacks and f-k filters on seismometer lines; the Radon transform
  and CT scanning (projection-slice theorem).
- **Medical ultrasound:** focused delay-and-sum on transmit and receive; time-reversal
  mirrors (Fink) as reciprocity made into a machine.
- **History:** Butler matrix (1961, Butler & Lowe) forms N beams with butterfly wiring, four
  years before Cooley-Tukey's FFT (1965) (check); Schelkunoff 1943 (polynomial view);
  Dolph 1946; Uzkov 1946; Rayleigh's duplex theory 1907.
- **Animals:** bat and dolphin sonar (high frequencies so a small head can beam); owls'
  asymmetric ears; elephants' low rumbles that do not beam and carry everywhere.

## Things that can be heard

1. **Angle is a treble knob.** White noise (or a cymbal) from a speaker array; the
   listening point walks from on-axis to 60°; the sound darkens (off-axis low-pass,
   a vertical slice of the angle-frequency map). Then turn a real low-pass knob on the
   on-axis sound: the two sound the same.
2. **The two-speaker tone walk.** One tone from two speakers; the listener walks sideways;
   loud-quiet-loud. Then the same walk with noise: a swirling comb, a flanger. The flanger
   is a delay sweeping; the walk is a position sweeping; same sound.
3. **The beam picking a voice.** Five talkers (or instruments) placed around a circle; a
   beam sweeps; each comes forward in turn. Then shrink the array: the selection blurs into
   a mix (uncertainty). Then spread the mics past λ/2: a second talker leaks in through a
   grating lobe (aliasing heard).
4. **The comb of a floor bounce.** Pink noise from a source near a floor; lift it slowly;
   the "phasey" coloration slides: the image-source array heard.
5. **The cost of superdirectivity heard.** A two-mic endfire hypercardioid on a voice:
   shape perfect, but hiss rising as the voice goes lower; push the order up and the hiss
   swamps it.
6. **Reciprocity heard.** Record a talker through a mic array beam; then play a tone out
   of the same array with the same (negated) delays and walk around it: the loud direction
   is where the talker stood.
7. **The ear's aliasing.** A tone panned with ITD only at 400 Hz (clear left/right) and at
   1.5 kHz (confused, jumps): your ears' grating lobe.
8. **Music:** the pattern sweep as a sung vowel: a beam sweeping across a harmonic tone
   imposes a moving formant-like filter; a calm drone under the angle-frequency map.

## Transitions

1. The polar plot unrolls onto the u = sinθ axis, which is then recognized as a frequency
   axis; wrap it round onto the unit circle and it is the z-plane.
2. The FIR impulse response's time axis tilts down and becomes a row of mics (and back:
   a row of mics stands up into taps).
3. A speaker array's outgoing wavefronts reverse into a mic array's incoming ones
   (reciprocity) without a cut.
4. Zoom out from a loudspeaker's Airy rings to a pupil's, to a dish's, to the Earth's: the
   rings stay still while the source around them changes.
5. The phasor chain for N mics thickens as N → ∞ into a smooth arc (the continuous
   aperture), and the arc closing into a circle is the first null of the slit.
6. The space-time stripe picture Fourier-transforms into the (k, ω) cone; the cone's
   edge is the visible region; tilt a line = steer.
7. The image-source mirror folds: a floor bounce becomes a 2-element array becomes a
   2-tap comb filter.
8. The aperture widens while its pattern narrows in a split frame; the product of the
   widths is written and stays constant.

## Endings

1. **The costume parade.** The ledger reassembles: one equation Σ w_n e^(−inψ) in the
   centre, and around it each costume returns for a beat: filter, polygon, z-plane,
   telescope rings, crystal spots, a head with two ears. One object, many names.
2. **The sky as a spectrum.** The hemisphere above the array is drawn as one period of a
   spectrum; beams as bands; the viewer's own two ears as the shortest array there is.
3. **The scale ladder closes on the viewer.** EHT → Arecibo → pupil → loudspeaker → a
   headband with mics: "and this one you can build".
4. **Run it backwards.** The final speaker beam reverses into listening; the last sound is
   a single voice pulled out of a crowd.
5. **What you cannot beat.** L·Δ(sinθ) ≈ λ written large; beside it T·B ≈ 1 and
   Δx·Δp ≥ ħ/2; then superdirectivity's price as the one door through it, and its noise.
6. **Count the beams.** End on the number 2L/λ for the person's own headband at a few
   frequencies: 200 Hz: about 0.2 (no beam without superdirectivity); 1 kHz: about 1.2;
   4 kHz: about 4.7; 8 kHz: about 9.3. (L = 20 cm; check.)

## For the headphones

- **Design beams with filter-design tools.** Rename Ω → ψ = kd sinθ and use window or
  equiripple FIR design for the mic weights; nulls are zeros, so null-steering toward a
  loud neighbour is a notch.
- **Spatial Nyquist budget.** d ≤ λ_max-f/2: 2.1 cm for 8 kHz, 4.3 cm for 4 kHz. Above that,
  accept grating lobes or let the natural ear (head shadow, pinna) take over: a hybrid with
  the beam below and the ears above.
- **Broadside on a 20 cm headband cannot make a null below c/L ≈ 1.7 kHz**; endfire (along
  the look direction, on glasses arms or earcup fronts) gets ≈ 4L/λ and the superdirective
  N² limit, so endfire is the shape that fits a head. (Hearing glasses with mics along the
  arms exist; check product names before citing.)
- **The price of small:** a 2-mic differential pair 1 cm apart is −15 dB at 500 Hz and
  falls 6 dB/octave; mic self-noise decides how low the beam can go. Use a white-noise-gain
  constraint (diagonal loading) when designing superdirective weights.
- **Filter-and-sum, not delay-and-sum:** a short FIR per mic (a 2D filter in space and time)
  makes a frequency-invariant beam; true time delays avoid beam squint.
- **Near field:** a talker within ~1 m is inside 2L²/λ at 4 kHz; focus (curved delays)
  rather than steer to infinity.
- **Use the head:** pattern multiplication: mics on the head have the head's (HRTF) pattern
  as their element pattern; the head is a free directional baffle above ~620 Hz.
- **Reciprocity for measurement:** measure the array's beam by playing sound from known
  directions, or reciprocally by driving a small speaker at the mic position (the
  reciprocal HRTF method); a design can be reasoned about as a loudspeaker array.
- **Keep the cues:** the beam's output is mono; render it back binaurally (apply the
  target direction's HRTF/ITD) so the wearer still hears where it is.
- **An FFT across mics** gives all beams at once (Butler-matrix idea): show the wearer
  where sound is coming from, then pick one.
