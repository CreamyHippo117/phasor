# Round 1: Analyst (limits, tiny scales, transforms, polynomials)

Lens: what happens as N → ∞, L/λ → ∞, kd → 0, r → ∞? The far field as a Fourier
transform seen through a window; the sinc and the Dirichlet kernel; the array polynomial
and its zeros on the unit circle. Numbers use c = 343 m/s (λ = 34.3 cm at 1 kHz,
17.2 cm at 2 kHz, 11.4 cm at 3 kHz, 1 m at 343 Hz).

Bridges this lens needs (must be built before use; the viewer lacks them): a wave and its
wavelength; phase delay over a path, Δφ = k·Δpath with k = 2π/λ; superposition of
pressures; the far field as "so far away that the rays from every point of the source are
parallel", so the extra path from a point at x is x·sinθ; intensity ∝ |p|²; 1/r; dB.

---

## 1. Opening questions

1. A 25 cm woofer and a 2.5 cm tweeter play the same 3 kHz tone. Walk around them. Which
   one goes quiet when you step to the side? (Predict before the reveal.)
2. Every point of a loudspeaker cone sends exactly the same sound at the same moment. So
   why should the sum care which direction you stand in?
3. Line up 16 speakers half a wavelength apart. How wide is the beam: 1/16 of a circle?
   1/4? Something else? (It is about 6° to the half-power points, about 7° to the first
   silence.)
4. Where does the sound go at a direction of perfect silence? Energy is not lost; what
   took it?
5. If I make the source twice as long, the beam gets half as wide. If I make it a hundred
   wavelengths long, does sound become a ray of light?
6. If I make it tiny, it sends the same everywhere. Is there any way at all to make a 1 cm
   pair of microphones hear only the front?
7. Is there a largest possible directivity for an array of a given size? (Mathematically:
   no. Physically: yes. Why both?)
8. A polynomial has roots. An array has directions of silence. Are they the same thing?
9. How far away must you stand before "the pattern" of a source stops changing as you
   back away? 1 m? 50 m? (A 2 m concert line array at 2 kHz: about 47 m.)
10. You have met sin(x)/x in your signals course as the spectrum of a box. Why does it
    reappear as the shape of a loudspeaker's beam?
11. Your Fourier course had the trade "short in time, wide in frequency". Is there the same
    trade for sound in space: "small in size, wide in angle"?
12. Your head is 18 cm wide. At what frequency does it start to be big enough to cast a
    sound shadow? (ka = 1 for a = 8.75 cm: about 620 Hz.)
13. Two microphones, one subtraction: why does the difference of two nearly identical
    signals hear only one direction, and why does it hiss?

## 2. Destinations

1. (Obvious) A source of size L beams into an angle of about λ/L; big compared to the
   wavelength beams, small spreads everywhere. The first silence is at sinθ = λ/L.
2. The far-field pattern is the Fourier transform of the source, seen through a window:
   the directions you can stand in are only the spatial frequencies |u| ≤ 1/λ. A small
   source has a wide transform, and the window sees only its flat top: that is why small
   is omnidirectional. Steering is the shift theorem.
3. Directivity counts beams. The visible window has width 2 in sinθ; a beam has width
   λ/L; so about 2L/λ beams fit, and D ≈ 2L/λ for a line, 4πA/λ² for a flat aperture.
   For N elements λ/2 apart that count is exactly N. "You cannot point more finely than
   you are big, counted in half-wavelengths": the uncertainty principle of sound.
4. An array is a polynomial in z = e^{iψ}. Its silences are its roots on the unit circle;
   loudness in a direction is the product of distances from a point to the roots. The
   frequency sets how much of the circle you can see (the visible arc, length 2kd);
   steering rotates it. Every pattern design is root placement.
5. Superdirectivity is real (the window limit is soft) but the beam is built from
   spatial frequencies outside the window, which never radiate: energy stored next to the
   array, enormous weights, hiss and sensitivity to tiny errors. The price is a power law
   in kd: (kd)² per order of differencing. Two mics 1.2 cm apart at 500 Hz cost about
   16 dB of hiss for a 6 dB beam.
6. Sidelobes are spectral leakage; a taper is a window. Every trade they met with
   windowed FFTs (Hann: lower leakage, wider peak) is the same trade for beams.
7. (Feel) The sinc is not a formula but a picture: a chain of equal arrows bending into
   an arc; its loudness is chord over arc length. Silence is a chain that closed into a
   circle.
8. (Feel) Listening and sending are the same sum read in two directions: a microphone
   array's beam is a dot product of its weights with the incoming wave's phase vector, so
   the linear-algebra course already owns beamforming. Delay-and-sum is the Cauchy–Schwarz
   optimum against hiss; the superdirective beam is the optimum against the room; they
   agree only when the mics are exactly λ/2 apart.
9. (Feel) The far field is a Taylor expansion kept to first order. Near the source the
   second-order term draws a Cornu spiral instead of an arc.

## 3. Central pictures

For each: how it fills the frame, how it moves, what the viewer can see is true.

### P1. The curling chain (phasor sum turns into an arc)
- Frame: a chain of N equal arrows, head to tail, owns the centre; the source line and a
  direction ray are a thin glyph in a corner; the sum (chord from first tail to last head)
  glows.
- Motion: the direction θ sweeps from 0 outward. At θ = 0 the chain is straight (full
  length, loudest). As θ grows, each arrow turns by the same extra ψ = kd·sinθ, the chain
  bends into a regular polygon, the chord shrinks, and at L·sinθ = λ the polygon closes
  (silence). It keeps curling past one turn (first sidelobe, a small chord), closes again
  at two turns. Then N grows 4 → 16 → 200: the polygon becomes a smooth circular arc.
- Proves: (a) silence happens when the total phase spread across the source is one full
  turn, L·sinθ = λ; (b) in the limit the chord over the arc length is
  sin(Φ/2)/(Φ/2) with Φ = kL·sinθ: the sinc is chord/arc, derived by geometry;
  (c) the sidelobes are the chain going round more than once, so they must be smaller
  (a chord of an arc that overlaps itself).

### P2. Polygon inscribed in its circle (Dirichlet kernel by geometry)
- Frame: the closed and nearly closed polygons of P1, drawn with their circumscribed
  circle; the half-angle triangles at the centre lit.
- Motion: ψ slides; the circle's radius 1/(2N·sin(ψ/2)) breathes; the chord is
  2R·sin(Nψ/2).
- Proves: |AF| = sin(Nψ/2)/(N·sin(ψ/2)) by two right triangles, no algebra; the same
  expression the viewer can also get from the geometric series (z^N − 1)/(z − 1).

### P3. The unit circle of z (Schelkunoff)
- Frame: the complex plane fills the frame; the unit circle glows; the N−1 roots of the
  array polynomial sit on it as dark beads; a bright arc (the visible arc) is the set of z
  that real directions reach. Beside it, sharing colour, the polar pattern.
- Motion: a point z = e^{iψ} runs along the visible arc as θ goes from −90° to 90°;
  segments from z to each root are drawn and their lengths multiply into |AF|, which is
  traced live on the polar plot. Then (i) raise frequency: the visible arc lengthens
  (2kd) until it wraps the circle and passes roots again (grating lobes); (ii) lower
  frequency: the arc shrinks to a sliver near z = 1, far from every root: the pattern goes
  flat (omni); (iii) steer: the arc rotates; (iv) drag a root: a silence moves to a chosen
  direction.
- Proves: nulls are roots; loudness is a product of distances; frequency and steering
  only move a window; at low frequency no ordinary weighting can make a beam because the
  window never reaches the roots.

### P4. The Fourier window
- Frame: lower third, the source's amplitude across its face a(x) (a box). Upper two
  thirds, its Fourier transform A(u) on a long u axis, mostly dim; the window |u| ≤ 1/λ
  is lit; only what is inside the window is mapped (via u = sinθ/λ) onto a polar plot
  that rides on top.
- Motion: (i) shrink the box: its transform widens; the window sees only the flat top:
  omni. (ii) Grow the box: the transform narrows; many lobes enter the window: beam.
  (iii) Raise frequency with the box fixed: the window widens instead; same result, as
  only L/λ matters. (iv) Put a linear phase ramp on the box (steering): the transform
  slides along u; the window stays; the beam moves and widens as it nears the window edge
  (because sinθ crowds near ±1).
- Proves: pattern = transform of aperture through a window of width 2/λ; beamwidth
  ∝ λ/L (the reciprocal widths of a box and its transform); steering = shift theorem;
  steered beams fatten by 1/cosθ.

### P5. Beam counting (the directivity ledger)
- Frame: the u-axis segment [−1, 1] (= sinθ) drawn large, a row of adjacent beams of
  width λ/L tiling it like coins; for a flat aperture, a hemisphere tiled with spots of
  solid angle ≈ λ²/A.
- Motion: L grows; coins shrink and more fit; a counter shows 2L/λ. For N elements at
  λ/2, the counter reads exactly N and the N beams are the N orthogonal directions of
  the array (the DFT beams).
- Proves: D ≈ 2L/λ (line) and 4πA/λ² (aperture); directivity is the number of
  independent directions the source can tell apart; it equals the number of half-
  wavelength samples across it (Nyquist in space).

### P6. Near field to far field: Cornu spiral becomes arc
- Frame: the phasor chain of a long source as seen by a listener at distance r on axis,
  big in the centre; a small inset shows the listener walking out along the axis.
- Motion: close in, the extra path x²/(2r) is quadratic in x, so the chain curls ever
  tighter at both ends: a Cornu (Euler) spiral; the chord wobbles as r changes (near-field
  ripples in loudness). As r grows past about L²/λ the quadratic curl unwinds, the chain
  straightens on axis and becomes the simple arc of P1 off axis. A marker shows
  r = 2L²/λ.
- Proves: the far field is the first-order Taylor term of distance; the pattern stops
  depending on r once the second-order term is under a fraction of a wavelength; for a
  2 m line at 2 kHz that is about 47 m, so a concert audience is in the near field
  (pressure falls like 1/√r there, cylindrical, before 1/r).

### P7. Grating lobes as aliasing
- Frame: the transform axis of P4 again, but the aperture is now N dots (sampled at
  spacing d); the transform becomes periodic in u with period 1/d; copies of the main
  lobe line up like a comb; the window of width 2/λ sits in the middle.
- Motion: increase d (or frequency): the copies march inward and one enters the window:
  a second full-strength beam appears on the polar plot. Steer: the comb slides, an alias
  enters from the other side sooner.
- Proves: spacing must be d < λ/2 for any steering, d < λ for broadside only; spatial
  aliasing is the same Nyquist rule as in time. Headphone number: d = 2 cm aliases above
  8.6 kHz.

### P8. The derivative microphone (d → 0)
- Frame: a pressure wave sweeping past two dots d apart, very close; the difference
  p(x) − p(x − d) drawn as a thin bar; a polar plot to the side.
- Motion: rotate the incoming wave's direction; the difference is d·∂p/∂x·cosθ: a figure
  eight appears. Add a delay τ = d/c to one mic: the back null closes: cardioid. Slide τ:
  supercardioid, hypercardioid. Then shrink d: the pattern stays exactly the same shape,
  but the bar (output) shrinks in proportion to kd, while the hiss bar (two mics' noise)
  does not.
- Proves: a tiny array can be directional because subtraction takes a spatial derivative
  and a derivative knows direction (cosθ); the shape is free of size, the loudness is not;
  output ∝ kd per order, hence the hiss price.

### P9. The diffuse-field sinc (two mics in a room full of noise)
- Frame: two mic dots in a sphere of noise arriving from everywhere; a plot of their
  correlation versus distance d.
- Motion: slide d apart; correlation follows sin(kd)/(kd); it hits zero at d = λ/2.
- Proves: at λ/2 spacing the mics hear independent room noise, so N of them average it
  down by N: D = N exactly, and delay-and-sum is optimal. Closer than λ/2 the noise is
  shared, which is both the danger and the opportunity (superdirectivity exploits it).

### P10. The ellipse of noise (directivity as a Rayleigh quotient, N = 2)
- Frame: the real plane of two weights (w1, w2); the steering vector a as an arrow; the
  quadratic form w^T B w drawn as nested ellipses (B_mn = sinc(k·d_mn)); a level circle
  for w^T w (hiss).
- Motion: shrink d: the ellipse stretches into a needle (B nearly singular, eigenvalues
  1 ± sinc(kd)); the optimal w (tangent point) runs off along the needle's thin axis, to
  enormous length, with opposite signs; the hiss circle through it balloons.
- Proves: max D = a^T B⁻¹ a grows as the small eigenvalue of B goes to zero (2 mics endfire:
  D → 4 as d → 0); the same weights blow up white noise; diagonal loading (B + μI) is a
  leash on the needle, and sweeping μ traces the trade curve D vs. hiss.

### P11. Taper slider (window design)
- Frame: aperture weights as bars on the bottom; pattern in dB on a wide linear-u plot
  above; the polynomial roots on the unit circle in a corner.
- Motion: morph uniform → triangular → Hann → Dolph–Chebyshev; sidelobes drop from
  −13.3 dB, main lobe fattens; the roots slide along the circle (Chebyshev: roots spaced
  so every sidelobe ties).
- Proves: lower sidelobes cost a wider beam; smoothness of the edge decides how fast
  sidelobes decay (box: 1/u; triangle: 1/u²; Hann: 1/u³); it is the windowed-FFT trade.

### P12. The head as a sphere (ka sweep)
- Frame: a circle (the head) in a plane wave field; pressure magnitude around it as a
  coloured rim; ITD/ILD numbers in the ledger.
- Motion: ka grows 0.2 → 5; at small ka the wave flows round (no shadow, ILD ≈ 0 dB);
  past ka ≈ 1 a shadow forms on the far side and a bright spot (Poisson/Arago) sits behind
  the head at higher ka.
- Proves: the same λ/size rule makes the head itself directional above about 600 Hz to
  1.5 kHz; below it only timing (ITD up to about 0.66 ms) carries direction.

### P13. The invisible region holds the superdirective beam
- Frame: P3's unit circle with a very short visible arc (small kd); |AF| drawn as a
  radial height around the whole circle.
- Motion: crowd all the roots into the tiny visible arc to force a narrow beam there;
  watch the height on the invisible part of the circle shoot up by orders of magnitude.
- Proves: a superdirective beam is the visible sliver of a huge function; the huge part
  is reactive (stored, not radiated), and it is what tolerances and hiss see.

## 4. Ways of seeing each insight

Beamwidth ≈ λ/L:
- Chain closes when the phase spread across the source is 2π (P1).
- Reciprocal widths of a box and its Fourier transform (P4).
- Path difference picture: the two ends of the source differ by one wavelength at the
  first null; pair each point of the front half with the point L/2 behind it: they are
  half a wavelength apart and cancel in pairs (the Fresnel pairing argument, ten seconds).
- Counting beams (P5).

The sinc:
- Chord / arc (P1).
- Fourier transform of a box (P4).
- The N → ∞ limit of the Dirichlet kernel, with N·sin(ψ/2) → Nψ/2 as ψ → 0.
- The integral ∫ e^{ikx sinθ} dx over the aperture, done once.

Nulls:
- Closed polygons (P1, P2).
- Roots of unity of z^N − 1 (P3).
- Pairwise cancellation (Fresnel pairing).
- Zeros of a box's transform at u = m/L.

Directivity limit:
- Beam counting (P5).
- Cauchy–Schwarz: |w·a|² ≤ |w|²|a|² gives D ≤ N when B = I.
- Parseval: power in the aperture = power over all u; only the part in the window
  radiates; the peak cannot exceed what fits.
- Eigenvalues of the noise matrix B (P10).

Superdirectivity:
- Derivatives (P8).
- Invisible region (P13, P4 with a superdirective aperture: an oscillating ±±± aperture
  whose transform lives mostly outside the window).
- Needle ellipse (P10).
- Counting spherical harmonics: order-n differential mic reaches D_max = (n+1)², the
  number of spherical harmonics up to order n.

Steering:
- Shift theorem (P4).
- Rotating the visible arc (P3).
- Delays that line up a tilted wavefront (true time delay) vs. phase (squint with
  frequency).

## 5. The math

1. Path to phase: extra path x·sinθ ⇒ phase k·x·sinθ, k = 2π/λ. (Bridge: one wavelength of
   extra path is one turn.)
2. Array factor as a geometric series: AF(ψ) = (1/N) Σ_{n=0}^{N−1} e^{inψ}
   = (1/N)(e^{iNψ} − 1)/(e^{iψ} − 1), ψ = kd·sinθ + β. Factor out half-angles:
   |AF| = |sin(Nψ/2)| / (N·|sin(ψ/2)|). (Callback: the geometric series; Euler.)
3. Nulls: Nψ/2 = mπ ⇒ sinθ = mλ/(Nd) = mλ/L. Worked number: N = 16, d = λ/2: first null
   at sinθ = 1/8, θ ≈ 7.2°.
4. Continuum limit: N → ∞ with Nd = L: |AF| → |sin(πL·sinθ/λ)| / (πL·sinθ/λ) = |sinc|.
   First sidelobe 0.217 = −13.3 dB. Half-power width Δ(sinθ) ≈ 0.886 λ/L.
5. Aperture integral: AF(θ) = (1/L) ∫_{−L/2}^{L/2} a(x) e^{ikx·sinθ} dx = Fourier
   transform of a(x) at spatial frequency u = sinθ/λ. Visible region |u| ≤ 1/λ.
   (Callback: FT of rect = sinc; shift theorem; convolution theorem → pattern
   multiplication.)
6. Pattern multiplication: array of identical elements = (element pattern) × (array
   factor), because the aperture is a convolution of one element with a comb of points.
7. Schelkunoff: AF(z) = Σ a_n z^n, z = e^{iψ}; |AF| = |a_{N−1}| ∏ |z − z_k|. Uniform:
   roots are the N-th roots of unity except 1. Visible arc: ψ ∈ [−kd + β, kd + β]
   (length 2kd).
8. Polynomial multiplication = convolution of weights: (1, 1) * (1, 1) = (1, 2, 1), the
   binomial array: |AF| = cos²(ψ/2), no sidelobes, a double root at z = −1.
9. Directivity: D = 4π·I_max / ∫ I dΩ = peak over average. For a weight vector w and
   steering vector a: D = |w^H a|² / (w^H B w), with B_mn = sin(k·d_mn)/(k·d_mn), the
   diffuse-field coherence. Max over w: D_max = a^H B⁻¹ a (generalized eigenproblem; the
   viewer's eigenvectors).
10. λ/2 spacing: B = I (sinc(mπ) = 0), so D = |w·a|²/|w|² ≤ |a|² = N by Cauchy–Schwarz,
    equality for w = a (delay-and-sum). Worked: 16 elements → D = 16 → 12 dB.
11. Long line: D ≈ 2L/λ broadside (fan beam), ≈ 4L/λ endfire (pencil, ordinary),
    ≈ 7.2 L/λ Hansen–Woodyard endfire. Flat aperture: D = 4πA/λ². Worked: 2 m line at
    2 kHz: D ≈ 23 (13.7 dB).
12. First-order patterns: g(θ) = α + (1 − α)cosθ; D = 1/(α² + (1 − α)²/3). Calculus
    exercise the viewer can do: dD/dα = 0 ⇒ α = 1/4 (hypercardioid, D = 4, 6 dB);
    cardioid α = 1/2, D = 3; figure-eight α = 0, D = 3; omni D = 1.
13. Order-n differential limit: D_max = (n+1)²; N mics endfire as d → 0: D → N²
    (Uzkov). Two mics: 4.
14. White-noise gain: WNG = |w^H a|² / (w^H w) ≤ N (Cauchy–Schwarz again). First-order
    differential pair: WNG ≈ 2(kd)² for small kd. Worked: d = 1.2 cm, 500 Hz:
    kd ≈ 0.11, WNG ≈ 0.024 ≈ −16 dB; at 100 Hz ≈ −30 dB; +6 dB per octave up.
15. Diagonal loading: w ∝ (B + μI)⁻¹ a; μ = 0 superdirective, μ → ∞ delay-and-sum; the
    curve (WNG(μ), D(μ)) is the whole trade in one line.
16. Fraunhofer distance: drop the x²/(2r) term when it is below about λ/8 over the
    aperture: r > 2L²/λ. Worked: L = 2 m, 2 kHz: 47 m; L = 15 cm earcup-to-earcup at 2 kHz:
    26 cm, so a talker 1 m away is already far field.
17. Piston: 2J₁(ka·sinθ)/(ka·sinθ), first null at sinθ = 0.61 λ/a; beams once ka > 1:
    a = 10 cm cone above about 550 Hz; a = 1.25 cm tweeter above about 4.4 kHz.
18. Head: ka = 1 at about 620 Hz (a = 8.75 cm); Woodworth ITD = (a/c)(θ + sinθ), max
    ≈ 0.66 ms at 90°.
19. Sidelobe decay and smoothness: a jump in a(x) ⇒ sidelobes ∝ 1/u; a kink ⇒ 1/u²;
    Hann ⇒ 1/u³ (Riemann–Lebesgue with integration by parts; one line).
20. Steered beamwidth: Δθ ≈ 0.886 λ/(L·cosθ₀) because Δ(sinθ) = cosθ₀·Δθ.

## 6. Cases to test it on

1. One point source: N = 1, the chain is one arrow: omni at every frequency.
2. Two sources λ/2 apart, in phase: loud straight ahead, silent along the line joining
   them (ψ = π at θ = 90°): a peanut, cos((π/2)·sinθ). Then λ apart: lobes along the line too
   (first grating lobe). Then λ/4 apart, quarter-period delay: cardioid (the endfire pair).
3. 16 speakers at λ/2: 7.2° first null, −13.3 dB sidelobe, D = 16.
4. The same 16 at λ/4: the visible arc covers half the circle; half the roots are
   invisible; D drops to about 8 (2L/λ with L = 4λ): fewer beams fit, even with the same
   N. "Elements don't count; length counts."
5. The same 16 at 1.5λ: grating lobes; D stays about N but the energy is shared among
   copies.
6. Woofer vs. tweeter at 3 kHz: 25 cm cone (ka ≈ 6.9, first null near 34°) vs. 2.5 cm
   (ka ≈ 0.69, nearly omni).
7. Concert line array, 2 m, at 200 Hz and 2 kHz: first null at about 59° vs. 5°; the bass
   still goes everywhere.
8. Two omni mics 1.2 cm apart (earcup), from 100 Hz to 8 kHz: shape fixed, hiss price
   from −30 dB to near 0 dB; alias above about 14 kHz.
9. Four mics across a 18 cm headband, broadside: at 1 kHz L/λ ≈ 0.5, D ≈ 1 to 2 (almost
   nothing); at 4 kHz L/λ ≈ 2, D ≈ 4. Endfire along the look direction does better per cm.
10. The binomial array (1, 2, 1) and (1, 3, 3, 1): no sidelobes at all, wider beam.
11. A plane wave grazing at θ = 90° (endfire) vs. 0°: the steered-beam fattening.
12. The ±1 alternating weights at tiny spacing: a beam that "should" exist, and the
    invisible-region spike it needs.

## 7. Connections

Mathematics:
- Dirichlet kernel of Fourier series partial sums: the same function; Gibbs overshoot
  ↔ the 9% / −13 dB edge behaviour of the box.
- Roots of unity and the DFT: the N delay-and-sum beams at λ/2 are the N columns of the
  DFT matrix; a beam scan is an FFT across the mics.
- Spectral leakage and windows (Hann, Chebyshev) ↔ sidelobes and tapers.
- Uncertainty principle Δx·Δu ≥ const ↔ L·beamwidth ≥ λ.
- Nyquist sampling ↔ λ/2 spacing; aliasing ↔ grating lobes.
- Poisson summation: sampled aperture ⇒ periodic pattern.
- Stationary phase / geometric optics: L/λ → ∞ turns beams into rays.
- Cornu spiral / Fresnel integrals: near field.
- Rayleigh quotient, generalized eigenproblem, Cauchy–Schwarz, ill-conditioning,
  Tikhonov regularization (diagonal loading).
- Chebyshev polynomials (Dolph–Chebyshev arrays: equiripple, minimax).
- Spherical harmonics: count (n+1)² ↔ max directivity of order n.
- Bessel J₁ (piston, Airy), J₀ (ring array): circular arrays decompose into phase modes
  e^{inφ}, the eigenvectors of a circulant matrix (rotational symmetry ⇒ Fourier modes).
- Taylor expansion of √(r² − 2rx·sinθ + x²): far field = first order.

Physical world:
- Light: single-slit diffraction is the same sinc; telescope resolution 1.22 λ/D;
  why radio telescopes are kilometres wide.
- Radar phased arrays, 5G beamforming, sonar, ultrasound imaging (all the same AF).
- Loudspeaker crossovers: why tweeters are small (to stay omni where the woofer beams).
- Concert line arrays live in the near field.
- Bats and dolphins: high frequencies for narrow beams from small heads.
- Hearing aids: directional mic pairs 1 cm apart, ~3 to 5 dB of real-world SNR gain.
- Megaphone, cupped hands, ear trumpet: making L bigger.
- Your own head: ILD above ~1.5 kHz, ITD below.

## 8. Things that can be heard

1. Walk around a single speaker playing a sweep: off-axis it sounds duller (highs beam,
   lows don't). Same sweep from the woofer vs. the tweeter.
2. Fixed off-axis listener, a slow sweep on a line array: the response is the sinc in
   frequency (at fixed angle, u = f·sinθ/c), so the sound dips into silences at
   f = m·c/(L·sinθ): for L = 1 m at 30°, every 686 Hz. With discrete elements it repeats:
   a comb filter you can hear as a "phasey" tone.
3. The Dirichlet kernel as a buzz: N equal harmonics in time make a pulse train whose
   waveform is the Dirichlet kernel; the beam is the same buzz in space. Play the buzz
   while the beam is on screen.
4. A steered beam passing over the listener: a sweeping "whoosh" of loudness as the
   main lobe passes, then the faint sidelobes ticking by.
5. Grating lobe as a sound: raise frequency until a second beam swings onto the listener:
   the sound that had faded comes back at full strength.
6. Differential mic hiss: the cardioid pair's output, equalized flat, with its hiss rising
   toward the bass; turn d down and hear the hiss grow.
7. Superdirective vs. delay-and-sum on a babble recording: the voice clearer, the hiss
   louder: the trade made audible.
8. Binaural ITD: the same click delayed 0 to 0.66 ms between ears, moving across the head.
9. Near-field ripple: walking toward a long source, the on-axis loudness wobbles (the
   Cornu spiral's chord), then settles to a smooth 1/r.

## 9. Transitions

1. The chain of arrows (P1) straightens into the source line itself when θ returns to 0,
   then the line becomes the box a(x) of the Fourier window (P4).
2. The polygon (P2) has its vertices lifted onto the unit circle: each arrow tip becomes
   a power z^n, and the closed polygon becomes the roots of unity (P3).
3. The visible arc of P3 unrolls into the window |u| ≤ 1/λ of P4 (both are "what real
   directions can see"); a point on the arc becomes a point in the window.
4. The beam coins of P5 roll back into the polar plot; zooming in on two elements turns
   it into the derivative mic (P8).
5. The noise ellipse (P10) collapses as d shrinks; its needle direction is the (+1, −1)
   weight: the derivative mic of P8 again, now seen as the needle.
6. P1 with the listener walking in from infinity: the arc twists into the Cornu spiral
   (P6); walking out undoes it, hands back the far field.
7. The head circle of P12 grows out of the two-mic dots of P8 (put a sphere between the
   mics), and the ITD becomes the delay τ that made the cardioid.
8. The polar plot of the line array rotates 90° to become the frequency response heard at
   a fixed angle (sound 2): angle ↔ frequency through u = f·sinθ/c.

## 10. Endings

1. The ledger reassembles: λ/L, D ≈ 2L/λ, D = N at λ/2, D ≤ (n+1)² for n derivatives,
   WNG ∝ (kd)^{2n}: "size buys direction cheaply; cleverness buys it expensively."
2. Return to the unit circle (P3): a headphone array's few roots, its tiny visible arc at
   speech frequencies, and the one root placed exactly at the talker beside you.
3. The limit both ways: L/λ → ∞ the beam becomes a ray and sound behaves like light;
   L/λ → 0 everything is omni, unless you take derivatives, and pay. The two ends of one
   sinc.
4. The window closes on the question from the opening: woofer and tweeter play again,
   and now the viewer predicts the side-step silence by computing ka.
5. Reciprocity flip: the speaker line from the opening turns into a line of microphones,
   all arrows reversed, the same beam now listening; it lands on a headband.
6. Light coda: the same chain of arrows from a telescope mirror; "your ear has a
   resolution limit for the same reason your telescope does".

## 11. For the headphones

- Size budget: what fits is ~18 cm across the head (broadside) and ~1 to 2 cm per earcup
  front-to-back (endfire). By beam counting, broadside across the head gives D ≈ 2L/λ ≈ 1
  at 1 kHz and ≈ 4 at 4 kHz: weak at speech frequencies. So speech-band directivity must
  come from endfire/differential (superdirective) processing, not size.
- A per-earcup endfire pair, d ≈ 1 to 1.5 cm, delay-and-subtract, tuned hypercardioid
  (α = 1/4): D = 4 (6 dB against diffuse babble) with shape independent of frequency; EQ
  by +6 dB/octave toward the bass; budget the hiss: ≈ −16 dB WNG at 500 Hz for 1.2 cm, so
  use mics with low self-noise and roll off the beam below ~200 to 300 Hz.
- Four mics (two per cup) as one array: optimize w = (B + μI)⁻¹ a per frequency, with B
  built from measured head-related steering vectors (the head scatters, so a(θ) is not
  plane-wave), and choose μ per band so WNG stays above a floor (e.g. −10 dB). Diagonal
  loading is the single knob.
- Keep spacing below λ/2 at the top frequency you beamform (2 cm ⇒ 8.6 kHz); above it,
  pass the plain front mic through.
- Use true time delays (fractional-delay filters), not phase shifts, so the beam does not
  squint with frequency.
- Far field holds: with a 15 to 20 cm array, a talker at 1 m is past 2L²/λ for speech
  frequencies, so plane-wave steering vectors are adequate; at 30 cm it is borderline.
- Place a null rather than a beam: a 2-mic pair's one root can be put on the loudest
  interferer (adaptive null steering) for far more than 6 dB against a single point
  source.
- Preserve binaural cues: beamform a mono "focus" signal and mix it into each ear with
  the original ITD/ILD of the look direction, so the talker still sounds where they are.
- The head's own shadow (ILD above ~1.5 kHz) is free directivity: the ipsilateral mic is
  already ~ a few dB directional at high frequencies; the array matters most below that.
