# Round 1: 2swap student (craft lens)

The question behind every line: what would 2swap do? One full-frame picture that keeps the
stage and changes slowly with one parameter; two things side by side whose sameness is seen,
not stated; color fields that fill the frame; a playful puzzle up front; the whole space of
configurations drawn at once; a long quiet hold around one fixed anchor.

Numbers used below (checked): c = 343 m/s, so λ = 3.43 m at 100 Hz, 34.3 cm at 1 kHz,
3.43 cm at 10 kHz; k = 2π/λ. Head radius a ≈ 8.75 cm.

---

## 1. Opening questions

1. **Where is it silent?** Two identical speakers, one tone, a dark room. Before anything is
   explained: "put your finger where you think it's quietest." Most people point at the
   middle or far away. The answer is a fan of silent lines radiating from between them.
2. **Eight speakers, one row, same signal. Where does the sound go?** Predict: "straight
   ahead, eight times louder." Half right: straight ahead it is 8× the pressure (64× the
   intensity), but only in a sliver, and on average over all directions it is only 8× the
   intensity of one speaker. Where did the rest go?
3. **Why does the bass come through the wall and the cymbals don't?** Same speaker, same
   loudness; the low notes fill the house, the highs stay in the room in front of it.
4. **The lighthouse with no moving parts.** A row of speakers bolted to a wall. Can you
   swing the beam around the room without touching them? (Yes, with delays; the viewer is
   asked to guess how before seeing it.)
5. **You can hear around a corner but you can't see around it. Why?** Same wave physics,
   wavelengths 34 cm and 0.5 µm.
6. **Two microphones 1 cm apart. Can they hear only what is in front?** A puzzle the viewer
   should think is impossible ("they hear the same thing!"), and then is mostly possible.
7. **How small can a directional thing be?** Is there a law that says "to beam at 200 Hz you
   need a meter of hardware"? (There is one for ordinary arrays; there is a loophole with a
   price.)
8. **Why do you cup your hands to shout, and why do you cup a hand behind your ear to
   listen?** Same trick, both directions: a hint at reciprocity before it is named.
9. **A free-energy puzzle.** If a beam makes the sound 64× more intense in front, is the
   array creating energy? Where is it taken from?
10. **Why do bats squeak in ultrasound?** A bat's mouth is a few millimetres; at 50 kHz the
    wavelength is 6.9 mm. Guess what that buys.
11. **Shut your eyes; someone snaps their fingers. How do you know where?** You have two
    microphones 17.5 cm apart and a head in between. What is the brain measuring?
12. **The stadium wave.** People stand up a moment after their neighbour; the wave travels
    sideways. Could a row of speakers do the same with sound and send it diagonally?

## 2. Destinations

What the viewer could explain or feel at the end that they could not at the start.

1. **(The obvious one.) Big sources beam, small ones don't.** The beam is about λ/L radians
   wide; a source much smaller than a wavelength sends the same everywhere.
2. **A beam is a loan, not a gift.** Total power is fixed; the beam takes from other
   directions. Directivity D = peak / average, D = 4π I_max / ∫ I dΩ. For N speakers half a
   wavelength apart, D = N exactly: each speaker buys one unit. For a long line, D ≈ 2L/λ.
3. **The pattern is the Fourier transform of the source,** in the variable u = sin θ. So
   everything the viewer knows about Fourier is beam physics: wide aperture ↔ narrow beam
   (uncertainty), smooth taper ↔ low sidelobes (windows), spaced-out elements ↔ copies of the
   beam (grating lobes are aliasing), a linear phase ↔ a shift (steering is the shift
   theorem).
4. **Steering is rotating a window on the unit circle.** All of a uniform array's behaviour
   (nulls, beam, grating lobes, steering) is one picture: N−1 roots of unity on a circle
   and an arc that a bead walks along as you look from left to right.
5. **Small can be directional, at a price.** Two mics 1 cm apart can make a cardioid
   (D = 3) or hypercardioid (D = 4, the most for two); N close mics can reach D → N², but
   the signal shrinks like (kd)^(N−1) and noise wins. Physics doesn't forbid tiny beams, it
   bills for them.
6. **A speaker pattern is a microphone pattern** (reciprocity). Run every arrow backwards
   and the transmit beam becomes a listening beam; the viewer's own head is already a
   two-element array with a baffle in the middle.
7. **A feeling: the whole zoo is one landscape.** Every array pattern lives on one map
   indexed by size/λ and steering; the viewer has walked it and knows where the cliffs
   (grating lobes) are.

## 3. Central pictures

For each: how it fills the frame, how it moves, what it proves (the claim the viewer can see
is true in it).

1. **The interference carpet (the opening field).**
   - Fills: the full frame is the pressure field of two point sources, colored as a complex
     field (hue = phase, brightness = amplitude, full spectrum because phase carries
     meaning), sources two small white dots near the bottom centre.
   - Moves: phase flows outward (the colors stream away from the sources); the one
     parameter is the spacing d, slowly growing from 0 to 4λ. Dark rays (black, colorless)
     are born at the edges and swing inward one by one.
   - Proves: silence lies where the two paths differ by half a wavelength; the number of
     dark rays grows like 2d/λ; at d < λ/2 there is no dark ray at all (small sources
     don't beam).
2. **The array searchlight, one anchor, 40 seconds.** (2swap billiards-style hold.)
   - Fills: N = 8 sources fixed at the centre of the frame; the whole frame is the
     intensity field, beam and lobes glowing against black.
   - Moves: only the frequency changes, rising slowly over 40 seconds. The beam starts as a
     fat glow (everything omni), narrows into a needle, then at d = λ new beams bloom at the
     sides and swing in. Nothing moves except the field reorganising around the fixed row.
   - Proves: width ∝ λ/L (watch the beam halve as the pitch doubles); grating lobes appear
     at d = λ (broadside); the array is "the same" hardware making different shapes.
3. **The phasor necklace.**
   - Fills: centre of the frame is one chain of N arrows head to tail (each arrow is one
     speaker's contribution at a chosen far-away direction); a faint polar plot is traced
     around it by the chain's endpoint length.
   - Moves: the listening direction θ sweeps; each arrow turns by ψ = kd sin θ relative to
     the one before, so the straight chain curls into an arc, then into a closed polygon
     (silence), then opens again (a sidelobe).
   - Proves: the null is exactly where the chain closes, Nψ = 2π, so sin θ = λ/(Nd) = λ/L.
     The beam width λ/L is seen as "the moment the necklace closes". A side lobe is "the
     necklace wrapped once and a bit".
4. **The visible arc on the unit circle (all of the array at once).**
   - Fills: one large unit circle centered in frame, N−1 glowing zeros at the N-th roots of
     unity (all but 1); a bright arc of the circle is lit (the directions you can actually
     look in), a bead on it.
   - Moves: θ sweeps, the bead walks the arc; |AF| is drawn as the product of the bead's
     distances to the zeros (thin lines from bead to each zero, their product as a bar).
     Then the parameter: spacing. The arc's length is 2kd; as d grows the arc lengthens and
     at d = λ/2 it is exactly the whole circle; past that it laps itself and the bead passes
     the point 1 twice (two beams). Then steering: the arc rotates.
   - Proves: beam peak = bead at z = 1 (all arrows aligned); nulls = bead on a zero;
     grating lobes = the arc wrapping past z = 1 again, i.e. d > λ/(1 + |sin θ₀|); steering
     is a rotation of the window, nothing else changes.
5. **The atlas of all arrays.** ("The whole space of configurations drawn at once.")
   - Fills: the frame is tiled with a grid of small polar plots, glowing, each its own hue;
     columns are spacing d/λ (0.1 to 2), rows are steering angle θ₀ (0° to 90°). A second
     atlas variant: columns d/λ, rows N.
   - Moves: a slow camera drift across the grid; a glowing cursor wanders; the boundary
     curve d/λ = 1/(1 + sin θ₀) is drawn across the tiles, and every tile on the far side
     has a second beam. In the N-by-d atlas, diagonals of constant Nd/λ light up together.
   - Proves: the grating-lobe frontier is a single curve; the main lobe depends on L/λ
     only (tiles along a diagonal have the same main lobe: sameness seen, not stated);
     beams fatten as they steer toward the end of the line (1/cos θ₀).
6. **Aperture and pattern, side by side.** (2swap's "×i ×j | ×ij".)
   - Fills: two equal panels. Left: the source strength along the line (a bar chart, the
     "window"); right: the far-field pattern plotted against u = sin θ. Labels only "w(x)"
     and "|W(u)|".
   - Moves: the left shape morphs (uniform → triangle → Hann → Gaussian → two narrow
     slits); the right one answers each change. Then a third panel slides in from the
     viewer's Fourier course, a pulse and its spectrum, and the two pairs look identical.
   - Proves: the pattern is the Fourier transform of the source distribution; taper trades
     width for sidelobes; a wider aperture gives a narrower beam (the uncertainty product
     is constant).
7. **The balloon of fixed volume.**
   - Fills: a 3D radiation pattern as a glowing surface (radius = intensity in that
     direction), filling the frame; a faint ghost sphere at the average intensity.
   - Moves: the array grows (N = 1 → 16); the balloon squeezes into a spike while its
     "power content" (shown as a fixed amount of glowing liquid it holds, or a number that
     never changes) stays constant; the ghost sphere does not move.
   - Proves: D = spike length / ghost radius = peak / average; the beam is borrowed from
     other directions, never made. The count D = N appears as the spike lengthens in exact
     steps.
8. **The delay staircase (steering by time).**
   - Fills: a row of speakers along the bottom; above it, Huygens wavelets expanding from
     each, their common envelope a glowing wavefront line.
   - Moves: each speaker gets a small clock dial showing its delay; the delays grow by τ
     per speaker, a staircase; the envelope tilts. The parameter τ slowly increases and the
     wavefront rotates like a lighthouse.
   - Proves: sin θ₀ = cτ/d; steering needs no moving parts; at cτ = d the wavefront runs
     along the line (endfire).
9. **The two-mic cardioid machine.**
   - Fills: two microphone dots 1 cm apart, very magnified, centre frame; plane waves (long
     colored stripes) sweep across from a direction that is the slow parameter; under them
     two time traces and their delayed difference.
   - Moves: the arrival direction circles around; the difference trace's amplitude is
     plotted as a polar curve being drawn, which comes out as a cardioid. From behind, the
     two traces line up exactly after the internal delay and the difference is flat.
   - Proves: delay-then-subtract cancels exactly from behind (rear null); the output scales
     like kd (2kd(…) for small kd): the pattern costs signal at low frequency.
10. **The family slider (first-order patterns).**
    - Fills: a big polar pattern A + B cos θ centre frame, its 3D surface of revolution
      faintly behind; beside it a curve of D against B.
    - Moves: B slides from 0 (omni) to 1 (figure-8) through cardioid (½), supercardioid,
      hypercardioid (¾). The rear lobe grows, the front narrows, D climbs to 4 and falls
      back to 3.
    - Proves: D = (A + B)² / (A² + B²/3); cardioid 3, hypercardioid 4 (the best a pair can
      do), figure-8 3. Seeing the maximum not at the "obvious" cardioid is the surprise.
11. **The cost of superdirectivity: the shattering pattern.**
    - Fills: top half, the element weights as tall bars; bottom half, the narrow pattern
      they make.
    - Moves: the array is squeezed smaller while the pattern is held fixed; the weights
      grow enormous and alternate in sign (+1, −3, +3, −1 scaled up by hundreds). Then a
      tiny random tremor (0.1% noise) is added to each weight: the pattern shatters.
    - Proves: a small array can have a narrow pattern only by subtracting huge nearly-equal
      signals; the signal left over is tiny, so noise (self-noise, mismatch) dominates.
12. **The head in the wind.**
    - Fills: top-down view, a circle (the head) in the centre; a plane wave arrives from the
      left, colored as a complex field like picture 1; the ears are two dots.
    - Moves: frequency rises from 100 Hz to 8 kHz. At low pitch the field flows around the
      head untouched; past ka ≈ 1 (about 620 Hz) a shadow forms on the far side and
      deepens.
    - Proves: low frequencies carry time difference only (up to about 0.66 ms across the
      head); high frequencies carry level difference too; the head is a baffle whose
      directivity turns on at the frequency where its size meets the wavelength, the same
      rule as picture 2.
13. **The piston and the telescope, side by side.**
    - Fills: left, a vibrating disc's sound pattern on a far screen (a bright disc with
      rings); right, a star's image through a telescope (Airy disk). Labels only "speaker"
      and "telescope".
    - Moves: both apertures grow together; both patterns shrink identically.
    - Proves: the same law (first dark ring at sin θ = 1.22 λ/D) governs both: sameness seen.
14. **The grating-lobe lattice (2D arrays).**
    - Fills: the whole frame is a lattice of glowing dots (the reciprocal lattice of the
      array, spacing 2π/d), with a bright disk of radius k (the visible directions) on top.
      Every dot inside the disk is a beam.
    - Moves: steering slides the disk across the lattice; frequency grows the disk. A second
      dot creeps into the disk: a grating lobe. Then the lattice morphs from square to
      hexagonal and the disk can grow larger before a second dot enters.
    - Proves: grating lobes are lattice points in the visible disk; hexagonal arrays
      tolerate wider spacing (about 13% fewer elements for the same scan range).
15. **The directivity ladder, everything on one plot.**
    - Fills: a log-log plot of D against L/λ across the frame, the line D ≈ 2L/λ glowing;
      real things placed on it as small icons: a mouth at 300 Hz, a hi-fi tweeter, a 1 m
      speaker column at 1 kHz, a bat at 50 kHz, a dolphin's melon, a headband array at
      1 kHz, a radio telescope.
    - Moves: each icon slides along the line as its frequency changes (a frequency knob
      common to all).
    - Proves: one rule organises every directional thing in the world; the headband array
      sits at the bottom left, where only the superdirective loophole helps.

## 4. Ways of seeing each insight

- **"Beam width ≈ λ/L"**
  - Geometric: the path difference from the two ends of the source, L sin θ; at L sin θ = λ
    the source splits into pairs that cancel (first half cancels second half).
  - Phasor: the necklace closes.
  - Unit-circle: the bead reaches the first zero, 2π/N around.
  - Fourier: wide signal, narrow spectrum.
  - Optical: single-slit diffraction; the dark fringe of a slit is the null of a line
    speaker.
- **"D = peak / average"**
  - Balloon of fixed volume.
  - Budget: pour the same water into a sphere vs into a spike.
  - Parseval: when d = λ/2 the visible region is exactly one period, so ∫|AF|² over all
    directions equals N (the energy of the weights) while the peak is N², hence D = N.
  - Counting: N independent "looks"; the beam is one of N orthogonal beams (the DFT beams)
    that tile the sky.
- **"Steering"**
  - Delay staircase (time picture).
  - Linear phase ramp (phasor picture: give each arrow a pre-twist).
  - Arc rotation (unit-circle picture).
  - Shift theorem (Fourier picture).
- **"Grating lobes"**
  - Interference carpet: extra bright rays at the sides.
  - Arc lapping the circle.
  - Aliasing: sampling the aperture too coarsely; the same wagon-wheel effect as a too-low
    sample rate.
  - Lattice points in the visible disk.
  - Diffraction grating: the colored orders of a CD are grating lobes.
- **"Differential mics / superdirectivity"**
  - Time traces: delay and subtract.
  - Taylor: p(x + d) − p(x) ≈ d ∂p/∂x, a mic pair measures a derivative; the derivative of
    a plane wave carries cos θ; the pressure carries 1; a + b cos θ is any blend.
  - Spherical harmonics: order n patterns, at most (n+1)² degrees of freedom, max D = (n+1)².
  - Cost: each derivative multiplies by kd.
- **"Reciprocity"**
  - Run the movie backwards: wavefronts converge onto the array instead of leaving it.
  - Swap the arrows in the delay staircase: delay the mics instead of the speakers.
  - Dot product: the mic array computes w · p(θ), the same sum as the speaker array's
    far field.

## 5. The math

- **Phase delay over a path.** A wave e^(i(kr − ωt)); an extra path Δ shifts the phase by
  kΔ. Path difference between neighbours d sin θ, phase ψ = kd sin θ. (Callback: e^(rt)
  with imaginary r from the ODE course.)
- **The sum is a geometric series.** AF(ψ) = Σₙ e^(inψ) = (1 − e^(iNψ)) / (1 − e^(iψ)),
  |AF| = |sin(Nψ/2) / sin(ψ/2)|; normalised, sin(Nψ/2) / (N sin(ψ/2)). Callback: the
  geometric series, and the roots of unity summing to zero.
- **First null.** Nψ = 2π ⇒ sin θ = λ/(Nd) = λ/L. Worked: L = 1 m at 1 kHz, λ/L = 0.343,
  first null at 20° each side.
- **Continuous line.** N → ∞ with Nd = L: sinc(kL sin θ / 2).
- **Piston (disc of diameter D).** 2J₁(x)/x with x = (kD/2) sin θ; first null at x = 3.83,
  sin θ = 1.22 λ/D. Same as the telescope.
- **Steering.** Add phase −nkd sin θ₀ to element n (or delay τ = d sin θ₀ / c):
  AF depends on sin θ − sin θ₀. Shift theorem.
- **Grating lobes.** Peaks where ψ − ψ₀ = 2πm; no extra peak in view iff
  d < λ / (1 + |sin θ₀|). Broadside: d < λ. To scan everywhere: d < λ/2.
- **Directivity.** D = 4π I_max / ∫ I dΩ. Directivity index DI = 10 log₁₀ D dB.
  - N isotropic elements at d = λ/2, broadside: D = N (Parseval line above). N = 8 →
    D = 8, 9 dB.
  - Long line: D ≈ 2L/λ. Endfire line: D ≈ 4L/λ (and Hansen-Woodyard about 1.8× more).
  - First order A + B cos θ, A + B = 1: D = 1 / (A² + B²/3). Cardioid 3 (4.8 dB),
    hypercardioid 4 (6.0 dB), figure-8 3.
  - Order n (n+1 close mics): max D = (n + 1)², reached as spacing → 0 (Uzkov's limit
    N² for N endfire elements).
- **Differential pair.** p₁ − p₂e^(−ikd) for a wave from θ: 1 − e^(−ikd(1 + cos θ)) ≈
  ikd (1 + cos θ) for small kd. Output ∝ frequency (6 dB per octave); worked: d = 1.5 cm,
  1 kHz: 2kd ≈ 0.55 (−5 dB); 200 Hz: 2kd ≈ 0.11 (−19 dB).
- **Head.** Woodworth ITD = (a/c)(θ + sin θ); at 90°: 0.0875/343 × (π/2 + 1) ≈ 0.66 ms.
  Head shadow turns on near ka = 1: f = c/(2πa) ≈ 620 Hz.
- **Beamforming as a dot product.** y = wᴴ x; steering vector v(θ) = (e^(inkd sin θ))ₙ;
  pattern = |wᴴ v(θ)|². The DFT matrix is N orthogonal steering vectors: N beams that tile
  the sky (linear algebra callback: change of basis).
- **White noise gain.** WNG = |wᴴ v(θ₀)|² / (wᴴ w): how much the array improves on
  uncorrelated noise. For delay-and-sum WNG = N; for superdirective weights it can be far
  below 1 (the array amplifies its own hiss).

## 6. Cases to test it on

1. Two speakers, d = λ/2, λ, 2λ (zero, two, four nulls per half circle).
2. 8-speaker column at 300 Hz, 1 kHz, 3 kHz, 6 kHz (fat, beam, needle, grating lobes).
3. A loudspeaker cone (D = 20 cm) at 200 Hz (omni) and 5 kHz (beams; ka ≈ 9).
4. Steering the same column to 30°, 60°, 90° (beam fattens, endfire).
5. Two mics 1.5 cm apart: cardioid at 1 kHz, still cardioid but quiet at 200 Hz, wrong
   at 10 kHz (kd ≈ 2.7, pattern breaks up).
6. The viewer's own head at 300 Hz and 4 kHz.
7. A bat at 50 kHz (λ = 6.9 mm), a dolphin click at 100 kHz, a whale call at 20 Hz
   (λ = 75 m in water at 1500 m/s).
8. A tapered array (Hann weights) versus uniform: sidelobes from −13 dB to −31 dB, beam
   about 1.6× wider.
9. A random array (elements thrown down at random): no grating lobes, but a floor of
   sidelobes.
10. A headband: 6 mics around a 30 cm arc at 2 kHz.

## 7. Connections

- **Mathematics:** geometric series and roots of unity; Fourier transform pairs and the
  uncertainty principle; windows and sidelobes (same as spectral leakage); aliasing and the
  sampling theorem (grating lobes); Parseval; Taylor series (differential mics);
  spherical harmonics and Legendre polynomials; Rayleigh quotient (max directivity is the
  top eigenvalue of a generalised eigenproblem); polynomials with zeros on the unit circle
  (Schelkunoff); FIR filter design (an array is an FIR filter in space; same tools).
- **Physical world:** single-slit and grating diffraction; telescope resolution (Airy);
  phased-array radar and satellite dishes (Starlink terminal); medical ultrasound;
  sonar; bats and dolphins; line-array PA speakers at concerts (the long vertical columns);
  hearing aids (two-mic directional modes); smart speakers (mic rings); noise-cancelling
  earbuds' voice pickup; Wi-Fi beamforming; the Yagi TV antenna (endfire).
- **Inside the viewer's courses:** e^(iωt) from ODEs; dot products and change of basis
  (DFT beams); spectra (pattern as a spectrum of the aperture).

## 8. Things that can be heard

1. **Walking around the array.** A virtual listener circles the 8-speaker column; the tone
   swells and dies as they cross beam and nulls (binaural render of what that ear hears).
2. **The bass/treble split.** Music from a single speaker heard on-axis, then 90° off:
   the off-axis copy loses its top end (a low-pass whose cutoff is where the speaker's size
   meets the wavelength).
3. **The searchlight swept by delays.** A voice played through a steered virtual array; the
   listener stays put and hears the beam sweep across them (loud, quiet, loud).
4. **Grating-lobe surprise.** A high tone sounds from the front, and as frequency rises it
   suddenly also sounds from the side.
5. **Cocktail party.** Three voices around the listener; switch on the delay-and-sum beam
   toward one; then the superdirective beam: the chosen voice is clearer but a hiss rises
   (the noise cost heard).
6. **Two-mic cardioid.** A voice circling the pair; from behind it vanishes; bass-thin
   overall until equalised (6 dB/octave).
7. **ITD on headphones.** A click moved from ear to ear by shifting it 0 to 0.66 ms; the
   viewer hears it travel across their own head.
8. **The comb.** Two sources a metre apart with broadband noise: walking sideways, a
   phasing "whoosh" as the nulls sweep frequencies.

## 9. Transitions

1. **Carpet to polar plot.** In the interference carpet, a ring far from the sources is
   marked; its brightness around the ring unrolls into the polar pattern (the far field is
   "what that ring sees").
2. **Polar plot to necklace.** Pick one direction on the polar plot; zoom into the point;
   the length of the plot there opens into the chain of arrows that adds up to it.
3. **Necklace to unit circle.** Each arrow's turn ψ becomes a point e^(iψ) on a circle;
   the closing polygon's corners become the roots of unity; the necklace dissolves into the
   circle with its N−1 zeros.
4. **Unit circle to atlas.** The circle picture shrinks into one tile; the camera pulls
   back to reveal it is one tile in a grid of every array.
5. **Speakers to microphones.** The wavefronts in the delay staircase run backwards
   (time reversed); the speaker icons turn into mic icons; nothing else in the frame
   changes.
6. **Array to head.** Two of the mics slide to the sides of a circle that grows into a
   head (picture 12).
7. **Aperture/pattern panels into the balloon.** The pattern plot of u lifts off the page
   and spins around its axis into the 3D balloon.

## 10. Endings

1. **The atlas, lit.** Pull back to the whole atlas of patterns, every tile breathing at
   once as the frequency knob turns; the viewer now knows every region.
2. **The ledger reassembled.** ψ = kd sin θ → AF = sin(Nψ/2)/(N sin(ψ/2)) → width λ/L →
   D = N → D ≤ (n+1)²: the column of results reassembles into one line of reasoning over the
   final carpet.
3. **The hold that turns into the listener.** The searchlight hold of picture 2 returns,
   then the arrows reverse: it is now listening, and the beam points at the viewer.
4. **Back to the opening finger.** The first puzzle returns: "where is it silent?". The
   viewer now predicts every dark ray before it appears, for d = 3λ, a case not shown before.
5. **The headband.** A head with a ring of mics; its beam turns as the head turns its
   attention, ending on the question of how small it can be: the ladder plot with the
   headband sitting in the superdirective corner.

## 11. For the headphones

- **Reciprocity is the whole licence:** every transmit-pattern result in the video is a
  receive pattern; delay-and-sum on mics = steering by delays on speakers.
- **Earcup-to-earcup (about 18 cm) is a broadside pair:** half-wavelength at about 950 Hz;
  only two elements, so D ≤ 2 there, and grating lobes above about 1.9 kHz. It's a poor
  beamformer alone; better used for endfire (front/back) with the head in between, or as
  two sub-arrays.
- **On each earcup, an endfire pair 1 to 2 cm apart, front to back:** first-order
  differential, cardioid to hypercardioid (DI 4.8 to 6 dB), steer by changing the internal
  delay ratio. Budget the 6 dB/octave loss and the self-noise boost below about 500 Hz;
  cross over to plain omni (or the head-shadow cue) at low frequencies.
- **Mic matching matters more than count:** the shattering-pattern picture (11) says that
  superdirective weights amplify gain/phase mismatch; calibrate or use MEMS mics from one
  batch; regularise with a white-noise-gain floor.
- **Use the head:** above about 620 Hz the head itself gives ILD; combine a per-ear
  differential pair with the head's shadow and keep each ear's output separate so the
  wearer keeps their own ITD/ILD cues (binaural beamforming).
- **Headband line:** 4 to 6 mics over a 30 cm arc give a real (non-superdirective) beam
  only above roughly 1 to 2 kHz (λ/L < 1); below that rely on differential processing.
- **A test rig suggestion:** the "walking around the array" sound demo, recorded with the
  prototype on a dummy head, is exactly how to measure its polar pattern.
