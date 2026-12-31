# Round 1, Dynamicist lens: what happens when it repeats or flows?

The lens in one line: an array is a **rotation applied over and over**. Element n's arrow is
element n−1's arrow turned by the same angle ψ. Laid tip to tail, the arrows are the orbit of
a rotation, a walk that either marches straight (beam), curls shut into a polygon (null), or
circles forever on a bounded loop (everything else). Then every knob (angle, frequency,
spacing, steering delay, distance, time) is a parameter that flows, and the pattern's events
(nulls, side lobes, grating lobes) are what happens along that flow.

Notation used below (introduced in the video where it is first used): N sources, spacing d,
length L = N·d, wavelength λ, k = 2π/λ, listening angle θ from broadside (straight ahead of
the line), phase step between neighbours ψ = k·d·sin θ − α (α = steering phase),
c = 343 m/s.

Checked numbers (python, this session): N = 8 at d = λ/2 gives D = 8.0 exactly; a long
uniform line gives D = 2.03·L/λ broadside and 4.03·L/λ endfire (L = 10λ and 20λ); cardioid
D = 3.00, hypercardioid D = 4.00; first side lobe of N = 8 at ψ = 3π/N is 0.225 (−13.0 dB);
the continuous "one and a half turns" estimate is 2/(3π) = 0.212 (−13.5 dB; the true sinc
peak is 0.217, −13.3 dB); maximum ITD for a head of radius 8.75 cm (Woodworth) is 0.66 ms;
a 2-mic differential pair, 1 cm apart, at 200 Hz has front response 2·sin(kd) = 0.073
(−22.7 dB); a 0.18 m line's first null is at 72° at 2 kHz and at 14° at 8 kHz; its
far-field distance 2L²/λ is 1.9 m at 10 kHz; ka for the head at 3 kHz is 4.8.

---

## 1. Opening questions

1. Turn one dial: you walk around a row of eight identical loudspeakers playing the same
   tone. Where is it loud, where is it silent, and why is silence possible at all when every
   speaker is still on?
2. If you add a ninth speaker, does the quiet direction stay quiet? (Predict before the
   reveal: no, the polygon now has the wrong number of sides.)
3. Eight arrows of equal length, each turned a little more than the last. Laid tip to tail,
   what shape do they make? When do they come back to where they started?
4. A tone rises slowly from 100 Hz to 10 kHz through the same row of speakers. You stand
   30° off to the side. What do you hear: steady, fading, pulsing? (A comb of silences.)
5. Pull the speakers apart slowly. At some exact spacing a second beam appears out of
   nowhere, at the far edge. Where is it born, and why at that spacing?
6. Fire a single click from every speaker at once. Standing ahead, you hear one click.
   Standing to the side, what do you hear? (A short smear of eight clicks.)
7. Why can a lighthouse-sized horn throw a narrow beam but your phone's speaker sounds the
   same from every direction?
8. If you delay each speaker a little more than the last, which way does the beam swing,
   and does it swing the same way for every pitch?
9. Walk toward the row from far away. Does the loud direction stay the same shape all the
   way in? (No: the circle of arrows turns into a spiral.)
10. A tiny array, two mics 1 cm apart, can hear only from the front. Where does that come
   from, and what does it cost?
11. If you play the beam backwards in time, what happens? (It focuses back onto the array:
   the same pattern is the listening pattern.)
12. What is the most directional thing you could build from N microphones, and what stops
   you going further?

## 2. Destinations

1. **(Obvious)** A beam is the direction where all the arrows point the same way; a null is
   the direction where they close up into a polygon; the beam is about λ/L wide, because the
   chain has to curl one full turn before it closes, and the total curl is k·L·sin θ.
2. **Bounded versus growing.** Off the beam, the chain can never get far from its start: it
   runs round a circle of diameter 1/sin(ψ/2), however many arrows you add. On the beam it
   grows like N. That one contrast is why big sources beam: the on-axis sum escapes, the
   off-axis sum is trapped. Directivity is the ratio of an escaping orbit to a trapped one.
3. **One landscape, many windows.** For a given N, the pattern is one fixed periodic
   landscape in ψ. Frequency and spacing stretch the window through which the real angles
   see it (width 2kd), steering slides it; grating lobes are the window reaching the next
   mountain (d = λ broadside, d = λ/(1+sin θ₀) steered). All the flows are one picture.
4. **Time domain says the same thing.** A beam is the direction where the clicks from all
   sources arrive together. Off axis they arrive smeared over L·sin θ / c seconds; a tone
   whose period is longer than the smear cannot tell, so the beam can only be as narrow as
   sin θ ≈ λ/L. Low notes do not beam because they cannot hear the smear.
5. **Directivity is not free.** A small array can be made very directive only by long
   arrows that nearly cancel (an accordion chain). The wanted signal is the tiny remainder;
   the mic noise rides on the full length of every arrow. Superdirectivity trades signal
   for hiss, and a cardioid from two close mics is the gentlest case of it.
6. **Listening is the same movie.** Run the beam backwards in time and it focuses onto the
   array; the receive pattern is the transmit pattern (reciprocity). A mic array is a
   loudspeaker array heard in reverse.
7. **Your head is already a two-element array**, with its own "grating lobe" problem: above
   about 1 kHz the phase difference between your ears wraps past a whole turn and becomes
   ambiguous, which is where the ear leans on level differences instead (the head's shadow,
   ka > 1).
8. **Near and far are two shapes of the same chain.** Far away, phase grows linearly along
   the source and the continuous chain is an arc of a circle; close in, it grows
   quadratically and the arc winds into a Cornu spiral. The far field starts where the
   spiral straightens into a circle (about 2L²/λ).
9. The pattern of a row of sources is the Fourier transform of the row (the weights are the
   coefficients, ψ is the frequency); everything they learned about windows, leakage and
   resolution transfers to beams, side lobes and beamwidth.

## 3. Central pictures

Each: fills the frame / moves / proves.

1. **The curling chain (the core picture).** Fills: the full frame is the complex plane, eight
   glowing arrows tip to tail starting at the left of centre, each coloured by its source's
   position in the row (spectrum along the chain), the resultant from start to finish a
   white chord. A small inset at a corner: the row of speakers and a listener on a circle
   around it. Moves: the listener walks round; ψ grows; each arrow turns by n·ψ, so the chain
   curls smoothly from a straight line into an arc, a closed octagon, a spiral of 1.5 turns,
   a closed doubled square, and so on. Proves: loudness at the listener = length of the white
   chord; silence happens exactly when the chain closes (Nψ = 2πm), even though every arrow is
   still there.
2. **The circumscribed circle.** Fills: the same chain, with a faint circle drawn through all
   its joints (it always exists: equal arrows, equal turns lie on a circle). Moves: as ψ
   grows the circle shrinks (radius 1/(2 sin(ψ/2))); the chain slides around it. Proves: the
   chord of a circle of radius R subtending angle Nψ is 2R·sin(Nψ/2), so the array factor
   sin(Nψ/2)/sin(ψ/2) is read straight off the picture, no algebra. Also proves "trapped":
   the chord is never longer than the diameter 1/sin(ψ/2).
3. **The closing polygons and stars.** Fills: a grid of the closed chains at each null for
   N = 5 (pentagon at ψ = 72°, pentagram at 144°) and N = 8 (octagon, square traced twice,
   octagram {8/3}, a segment folded back and forth). Moves: one chain sweeps through ψ and
   pauses at each closure; between closures it opens and a side lobe's chord flares out.
   Proves: the nulls are the N-th roots of unity summing to zero (callback), and the number
   of nulls between beams is N−1.
4. **Escaping versus trapped, N growing.** Fills: two chains side by side across the frame
   (on-axis, off-axis at a fixed ψ), N climbing 8, 16, 32, 64, 128; the camera pulls back to
   keep the on-axis chain in frame. Moves: the on-axis line lengthens without end; the off-axis
   chain loops round its fixed small circle again and again, its chord oscillating inside the
   circle. Proves: on-axis sum ∝ N, off-axis sum ≤ 1/sin(ψ/2); the beam sharpens with N.
5. **The continuous chain: arc of a circle.** Fills: N → ∞ with fixed total length; the
   polygon smooths into a glowing arc of fixed length 1 (one unit of "total arrow"). Moves:
   as the angle sweeps, the arc bends: straight, semicircle (chord 2/π), full circle (null,
   sin θ = λ/L), 1.5 turns (first side lobe, chord 2/(3π), −13.5 dB), two turns (second
   null). Proves: the continuous line source pattern is sin(Φ/2)/(Φ/2) with Φ = kL sin θ;
   first null at sin θ = λ/L.
6. **The ψ-landscape and its sliding window.** Fills: the lower half shows the array factor
   as an infinite periodic mountain range in ψ (period 2π); a bright window marks the part
   the real angles can reach, [−kd − α, kd − α]; the upper half bends the windowed part
   onto a semicircle around the array as the polar plot. Moves: frequency rising widens the
   window; steering slides it; at d = λ the window's edge touches the next peak and a
   grating lobe sprouts at endfire on the polar plot, then slides inward. Proves: one
   function, every pattern; grating lobes exactly at d = λ/(1 + |sin θ₀|).
7. **Polygon spinning in time.** Fills: the chain, rigid, rotating about its start at ω (the
   same e^(iωt) for every arrow), with the real axis lit and a trace of the shadow scrolling
   to the right as a waveform. Moves: at the beam the shadow swings wide; at a null the closed
   polygon spins but its "sum" stays a point, so the shadow is flat. Proves: the pressure at
   the listener is Re(S·e^(iωt)); the amplitude is the chord; a null is silent at every
   instant, not only on average.
8. **The click smear.** Fills: an expanding ring of N clicks from the row (wavefield,
   ac.Interference style, but impulses), with a listener's microphone trace across the
   bottom. Moves: listener on axis: one tall spike. Listener at 30°: N small spikes spread
   over L·sin θ / c. Then a slow sine is drawn through the smear: if its period is much
   longer than the smear, the small spikes add as one. Proves: beamwidth ≈ λ/L from time
   alone; low frequencies cannot beam.
9. **Steering by delay: the wavefront tilt.** Fills: ripple-tank field from 8 sources,
   full frame. Moves: the delay per source τ turns up slowly; each new circle starts a little
   later; their common envelope (Huygens) tilts by sin θ₀ = cτ/d. Proves: a delay steers;
   the beam goes where the late sources point.
10. **Phase shift versus true delay, with frequency flowing.** Fills: two polar plots side by
   side, the same steering target 30°; one steered by a fixed phase step α, the other by a
   fixed time delay τ. Moves: frequency sweeps 500 Hz → 8 kHz. The phase-steered beam swings
   ("squints") as the pitch changes; the delay-steered beam stays at 30° and only narrows.
   Proves: α = ωτ; to steer every pitch at once you must delay, not phase-shift (needed for
   headphones, where speech is broadband).
11. **Accordion chain (superdirectivity).** Fills: the chain with weights from a
   superdirective design: long arrows of alternating sign, the resultant a tiny chord; a
   faint fuzz on each arrow tip shows its mic noise, its size in proportion to the arrow
   length. Moves: the spacing shrinks; the arrows grow longer to keep the same pattern; the
   chord stays the same, the fuzz balloons. Proves: white-noise gain falls; directivity from
   a small array costs noise (D up to N² as spacing → 0, at a price that diverges).
12. **Two-arrow hinge (differential mic).** Fills: two mics 1 cm apart, the pair of
   arrows (one inverted and delayed by d/c) as a hinge, the chord tiny. Moves: listener
   circles: from the back the two arrows exactly cancel (delay matches travel time); from the
   front they differ by phase 2kd. The polar trace that grows beside it is a cardioid.
   Proves: 1 − e^(−ikd(1+cos θ)) ≈ ikd(1 + cos θ): cardioid, and the whole response is
   proportional to kd, so it falls 6 dB per octave toward the bass.
13. **The arc winding into a Cornu spiral.** Fills: the continuous chain for a line
   source; a listener marker walks from far (3·2L²/λ) toward the array. Moves: as phase along
   the source turns from linear to quadratic in position, the circle-arc deforms, its two
   ends winding into the two eyes of a Cornu (Euler) spiral. Proves: the far-field
   pattern is valid only beyond about 2L²/λ; inside, the array can focus on a point, not
   just a direction (1.9 m at 10 kHz for a 0.18 m headband: a talker across a table is in
   the near field at high frequencies).
14. **On-axis piston: rings and Fresnel zones.** Fills: a circular piston seen face on,
   divided into rings of equal area, beside the chain they make for a listener on the axis.
   Moves: the listener slides along the axis toward the piston; equal-area rings give equal
   arrows with equal path increments, so the chain is an exact circle arc that winds tighter
   as the listener approaches; the chord swings between 2 and 0. Proves: the on-axis near
   field of a piston has silent points; the far field begins when the arc is less than half
   a turn (one Fresnel zone).
15. **Tapered chain.** Fills: the chain with arrows long in the middle and short at the
   ends (a window, e.g. Hann). Moves: sweep angle as in picture 1, uniform and tapered
   side by side. The tapered chain closes later (wider beam) but its side-lobe "loops" are
   tiny curls. Proves: tapering trades beamwidth for side lobes; the circular piston's
   2J₁(x)/x is a naturally tapered line (first null 0.61 λ/a, side lobe −17.6 dB).
16. **The tip's trail.** Fills: only the end point of the chain, leaving a glowing trail as ψ
   sweeps through a full 2π, on the plane. Moves: it draws a rosette with N−1 petals passing
   through the origin (each pass is a null). Proves: the pattern is a closed orbit in ψ; the
   periodicity in ψ (and so grating lobes) is visible as the trail closing on itself.
17. **Hansen–Woodyard over-curl.** Fills: endfire line, chain at the look direction and at
   a nearby angle. Moves: add an extra phase step π/N so the forward chain is pre-bent into
   a half circle (chord 2/π): the peak drops, but the neighbouring directions now close much
   sooner. Proves: deliberately curling the chain at the target can narrow the beam (about
   1.8× the directivity of ordinary endfire), the first taste of superdirectivity.

## 4. Ways of seeing each insight

**Why the chain is a polygon / circle**
- Iterating a rotation: z, zw, zw², ... with w = e^(iψ). The joints are an orbit of
  multiplication by w; an orbit of a rotation lies on a circle.
- Geometric series: S = (1 − w^N)/(1 − w). The numerator is "end minus start", the
  denominator is one step; the chord over the step's chord.
- Discrete Fourier: S(ψ) is the DTFT of N ones (a rectangle), the Dirichlet kernel.
- Physics: each source's wave arrives later by d·sin θ / c than its neighbour's; later by a
  fixed time = turned by a fixed angle.

**Why there is a beam of width λ/L**
- Chain curl: the chain closes after one full turn of total curl, kL sin θ = 2π.
- Bounded orbit vs linear growth (picture 4).
- Click smear vs period (picture 8).
- Uncertainty: aperture L and angle spread are a Fourier pair, so Δ(sin θ)·L/λ ≈ 1, the
  same trade they know between a pulse's length and its bandwidth.
- Ripple tank: the beam is where the wavefronts from all sources stay in step.

**Grating lobes**
- Chain: at ψ = 2π every arrow is back in line: a second beam, identical to the first.
- Window on a periodic landscape (picture 6).
- Aliasing: sampling the aperture too coarsely, exactly like sampling a signal below
  Nyquist; d < λ/2 is the spatial Nyquist rate for steering anywhere.
- Ear-to-ear ambiguity (destination 7).

**Steering**
- Pre-twisting the arrows by −α so they line up at a chosen ψ.
- Huygens wavefront tilt (picture 9).
- Sliding the window (picture 6).
- In time: delay the clicks so they arrive together in the chosen direction.

**Directivity factor D**
- Peak over average: the beam's intensity over the intensity the same power would give if
  it were spread evenly on the sphere.
- Counting: N independent sources, power adds as N off-beam (random phases, chain is a random
  walk of length √N), N² on-beam: D ≈ N for spacing λ/2. The random walk picture: on average
  the trapped chain's chord² is N.
- The cardioid's 3 and the hypercardioid's 4 as integrals over the sphere, shown as how
  much of the sphere is lit.

**Superdirectivity cost**
- Accordion chain (picture 11).
- Sensitivity: a near-zero difference of large numbers, like a matrix with a tiny
  eigenvalue being inverted (linear algebra callback: the optimal weights solve Γw = d with
  Γ the noise coherence matrix, which becomes nearly singular as spacing shrinks).
- Hiss: hear it (section 8).

## 5. The math

- **Phase over a path.** A wave of wavelength λ that travels an extra distance Δ arrives
  turned by kΔ = 2πΔ/λ. Example: at 1 kHz, λ = 34.3 cm; 1 cm extra = 10.5°.
- **Far-field path difference.** Neighbours differ by d·sin θ (parallel rays), so
  ψ = kd sin θ. Shown in ten seconds as two rays and a right triangle.
- **The sum as a geometric series.** S = Σ_{n=0}^{N−1} e^(inψ) = (1 − e^(iNψ))/(1 − e^(iψ)),
  |S| = |sin(Nψ/2)/sin(ψ/2)|. Earned by picture 2: chord of a circle of radius
  1/(2 sin(ψ/2)) over the angle Nψ. Callback: the sum of N-th roots of unity is 0 (FFT plan),
  and e^(rt) from their ODE course for e^(iψ).
- **Nulls.** Nψ = 2πm, m ≠ 0 mod N → sin θ = mλ/(Nd) = mλ/L.
- **Main-lobe half-width.** sin θ₁ = λ/L. Worked numbers: L = 0.18 m (a headband), 2 kHz →
  72°; 8 kHz → 14°.
- **Bound off axis.** |S| ≤ 1/|sin(ψ/2)|; on axis |S| = N.
- **Side lobe.** Chain wound 1.5 turns: chord = 2/(3π) of the straight length = −13.5 dB
  (true continuous peak −13.3 dB; N = 8 discrete −13.0 dB).
- **Continuous limit.** sin(Φ/2)/(Φ/2), Φ = kL sin θ: the Riemann sum becomes the arc.
- **Steering.** ψ = kd(sin θ − sin θ₀); α = kd sin θ₀ = ωτ, τ = d sin θ₀ / c.
- **Grating lobe threshold.** d ≥ λ/(1 + |sin θ₀|); broadside d = λ, full steering d = λ/2.
  Worked: 2.57 cm spacing (8 mics on 18 cm) is λ/2 at 6.7 kHz.
- **Directivity factor.** D = 4π·I_max / ∮ I dΩ. Results: N at λ/2 spacing (N = 8 → 8.0);
  long line ≈ 2L/λ broadside, ≈ 4L/λ endfire; cardioid 3 (4.8 dB), hypercardioid 4 (6 dB);
  limit N² as spacing → 0 (endfire, superdirective).
- **Endfire beamwidth.** ψ = kd(cos θ − 1) ≈ −kdθ²/2 near the axis, first null at
  θ = √(2λ/L): wider than broadside but a pencil, not a fan.
- **Differential pair.** 1 − e^(−ikd(1+cos θ)) ≈ ikd(1 + cos θ). Front response 2 sin kd;
  1 cm at 200 Hz: 0.073, −22.7 dB, so the EQ needs +22.7 dB and the two mics' uncorrelated
  noise comes up by about +25.7 dB (√2 more).
- **Time-domain smear.** Off-axis arrival spread L sin θ / c; beam where smear < one period
  ↔ sin θ < λ/L.
- **Near field.** Path from source element x to a listener at distance r:
  √(r² − 2rx sin θ + x²) ≈ r − x sin θ + x² cos²θ/(2r); the quadratic term matters when
  kL²/(8r) is not small; far field from about 2L²/λ (1.9 m at 10 kHz for 0.18 m).
- **ITD.** Woodworth: (a/c)(θ + sin θ), at most 0.66 ms for a = 8.75 cm. Phase difference
  reaches a half turn near 760 Hz; ambiguity sets in around there; ILD grows as ka passes
  1 (ka = 4.8 at 3 kHz).

## 6. Cases to test it on

- N = 2: the chain is a hinge, |S| = 2|cos(ψ/2)|; two speakers in a room: one null fan.
- N = 3: null is an equilateral triangle at ψ = 120°.
- N = 5: pentagon at 72°, pentagram at 144°.
- N = 8 at λ/2: D = 8; at λ: a grating lobe appears at ±90°.
- N = 8 at 1.5λ: three beams in the half plane; predict how many before showing.
- N → ∞: the arc; sinc.
- Circular piston of radius a: first null at sin θ = 0.61 λ/a; a 10 cm loudspeaker cone
  beams above about 3 kHz, a 2.5 cm tweeter stays wide much higher.
- Steering to 30°, then to 90° (endfire): watch the beam fatten.
- Two mics 1 cm apart: cardioid; then vary the internal delay: figure-8 (no delay),
  hypercardioid (delay d/(3c)), cardioid (d/c).
- The human head: ITD 0.66 ms, shadow above ~1 kHz.
- A headband of 8 mics, 18 cm, at 500 Hz, 2 kHz, 8 kHz: almost omni, broad, narrow.
- Broadband speech through a phase-steered vs a delay-steered array.
- A talker 1 m away at 10 kHz: inside the near field of an 18 cm array.

## 7. Connections

- **Geometric series and roots of unity** (their algebra; the FFT plan's bridge).
- **Fourier / DTFT**: array factor = DTFT of the weights; window design = taper design;
  leakage = side lobes; resolution = beamwidth.
- **Sampling and aliasing**: grating lobes = spatial aliasing, d < λ/2 = Nyquist.
- **Rotations and orbits**: iterating multiplication by e^(iψ); rational ψ/2π closes,
  irrational never does but stays bounded (a circle rotation, Weyl equidistribution).
- **Random walks**: N random arrows have chord about √N, so power N off-beam versus N² on;
  directivity of a big random-phase source = N.
- **Optics**: diffraction grating (grating lobes are its orders), single-slit sinc, the
  Airy disk (piston), Fresnel zones and the Cornu spiral, Fraunhofer distance.
- **Radio**: phased-array radar and 5G beam steering, Yagi antennas (endfire,
  Hansen–Woodyard), radio telescopes (huge L → tiny λ/L).
- **Biology**: two ears and the duplex theory; owls' asymmetric ears; bats.
- **Linear algebra**: optimal beamformer weights solve a linear system with the noise
  coherence matrix; superdirectivity = inverting an ill-conditioned matrix; eigenvectors of
  that matrix are the array's natural modes.
- **ODEs**: a phasor is e^(iωt), the oscillator's solution; the whole chain rotating rigidly
  is one complex amplitude times e^(iωt).
- **Comb filtering**: two copies delayed by τ → |1 + e^(−iωτ)|, the off-axis frequency
  response of a pair; the same chain read along frequency instead of angle.
- **Physical world**: line-array concert speakers (tall, narrow vertical fan), sound bars,
  conference-room ceiling mic arrays, hearing aids with two mics per ear (differential
  cardioid), lighthouse foghorns, ultrasonic parametric speakers.

## 8. Things that can be heard

- A tone through 8 virtual speakers while the listening angle sweeps: loud, then a clean
  silence at each null, faint side lobes between them (binaural render or simple level).
- The same at a fixed angle while frequency sweeps up: the comb of nulls passing through,
  each one a silence (picture 1 read along frequency).
- A click from 8 sources heard on axis (one click) and at 30° (a short buzz/smear).
- Spacing growing past λ: a second loud direction "switching on" (sweep listener and hear it
  come back loud at the edge).
- Phase-steered speech vs delay-steered speech off the target: one sounds coloured and
  swinging, the other clean.
- Two-mic cardioid: talker in front clear; behind, gone; then the bass thinning by 6 dB per
  octave, and the hiss when it is equalised back.
- Superdirective design: the target voice stays, but the hiss rises as spacing shrinks
  (the audible cost).
- Binaural ITD: the same sound with 0, 0.3, 0.66 ms between ears moving across the head;
  then a pure tone above ~1.5 kHz where the ITD becomes ambiguous.
- Walking toward a piston (on-axis near field): the tone dips to silence and back at
  Fresnel zone boundaries.

## 9. Transitions

- Ripple-tank field → zoom on one listener point → the arrows arriving there lay themselves
  tip to tail: the field becomes the chain.
- Chain of 8 → more and more arrows with the same total length → the arc (the polygon melts
  into a circle).
- Arc → listener walks closer → the arc's ends wind into a Cornu spiral, then back out.
- The ψ-landscape's window bends up onto a semicircle → it is the polar plot (the window
  unrolls to space).
- Chain spinning in time → its shadow on the real axis becomes the waveform → the waveform
  becomes the sound.
- Transmit beam played backwards → waves converge on the array → the speakers relabel as
  mics (reciprocity).
- Eight-element line → shrink to two → the hinge → the cardioid; or 8 arrows fold into the
  accordion as the spacing shrinks.
- Polar pattern of the two-mic pair → place it on a head → two earcups → the head's shadow.

## 10. Endings

- The ledger reassembled around a single chain: λ/L, N vs √N, d < λ/2, D ≈ 2L/λ, N², each
  term lighting the part of the chain it describes.
- A headband with eight glowing mics; the chain for each direction around the listener;
  the person turns their head and the beam turns with the delays: the listener chooses a
  voice in a crowd.
- Back to the opening row of speakers and the walk around: now the viewer predicts every
  silence before it arrives (N nulls per sweep, where each is, how loud the side lobes
  are).
- The tip's rosette (picture 16) for N = 8 slowly morphing as d grows, petals multiplying,
  music forward, as a showcase coda.
- The accordion: "you can have any beam you like on a small head, if you will pay in hiss":
  the frontier of what is possible, D up to N², and why real devices stop near the cardioid.
- The time-reversed beam converging into the ear.

## 11. For the headphones

- **Delay, do not phase-shift**: speech is broadband; a phase-steered beam squints with
  pitch (picture 10). Fractional-delay filters per mic.
- **Two mics per earcup, ~1-2 cm apart, front-back (endfire)**: a differential cardioid or
  hypercardioid (D = 3 to 4, 4.8 to 6 dB) is the realistic target per side; budget for the
  6 dB/oct bass loss and the noise boost (+22.7 dB EQ at 200 Hz for 1 cm), so roll off the
  directivity below ~300-500 Hz rather than fight it.
- **Headband broadside line of ~8 mics over 18 cm** gives a real beam only above ~2-3 kHz
  (72° first null at 2 kHz, 14° at 8 kHz), and spacing 2.57 cm aliases above 6.7 kHz for
  full steering: combine with the differential pairs for the low and mid band.
- **Near field**: at high frequencies a talker within ~2 m is in the near field of an 18 cm
  array; use focusing (spherical-wave delays), not plane-wave steering.
- **The head is part of the array**: mics on the earcups sit in the head's shadow at high
  frequencies (ka > 1 above ~600 Hz), which already gives directivity and changes each mic's
  pattern; measure per-mic responses (HRTFs) rather than assuming omni elements.
- **Mic matching matters for superdirective designs**: the accordion chain magnifies gain
  and phase mismatch as much as noise; calibrate, or limit the superdirectivity with a
  white-noise-gain constraint.
- **Reproduce binaural cues afterwards**: after beamforming, re-apply ITD/ILD for the chosen
  direction so the voice still sounds like it comes from where it is.
