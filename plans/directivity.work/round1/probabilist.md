# Round 1: Probabilist lens

Lens question: what does a random one look like? Off the beam, the N phasors point every
which way: a random walk of length about √N, against a straight line of length N on the beam.
Directivity is a ratio of the extreme to the typical. Quantity, not judgment, below.

Numbers marked (check) are my own arithmetic or recollection and must be verified in step 9.

---

## Opening questions

1. Sixteen people in a row shout "hey!" at the same instant. How much louder is that than one
   person? Predict: 16×, 4×, 256×? (Answer: it depends where you stand; that is the video.)
2. Add up a hundred arrows of length 1, each pointing in a random direction. How long is the
   sum? (About 10, not 100 and not 0.)
3. A choir of 100 is not 100 times as loud as one singer in amplitude. How loud is it, and what
   would it take to make it 100 times?
4. Pick a direction at random on the sky around a loudspeaker array. What is the chance you
   are standing in its beam?
5. A beam sends more sound one way. Where does the sound come from? Does it steal it from the
   other directions, and from which ones?
6. In a café, babble arrives from every side. What fraction of it comes from the one direction
   you are facing, and how much of the rest can a pair of microphones ignore?
7. Scatter thirty microphones at random over a table. Can they still listen in a beam? Is the
   beam worse, or only different?
8. Is a big source always directional? Rain on a wide roof is big: does it beam?
9. Two microphones one centimetre apart can cancel a room's noise. Why do they also hiss?
10. How loud is "nowhere in particular"? If you average the sound of an array over every
    direction, what do you get, and does steering change it?
11. Why does a laser spot on a wall sparkle, and why does a tone in a room get louder and
    softer as you walk through it? Is that the same thing as a sidelobe?
12. The random walk was first solved for sound, 25 years before anyone called it a random
    walk. What sound problem was it? (Rayleigh 1880, Pearson's letter 1905.)
13. You record the same faint click 100 times in noise and average. The click gets clearer.
    Is that a beam?
14. If the phasors off the beam of a regular array are not random at all (each turns by the
    same angle), why does treating them as random give the right answer?

## Destinations

1. (Obvious) On the beam the N phasors line up, a straight chain of length N. Off the beam
   they wander like a random walk and end about √N from where they started. So the beam
   stands out by √N in amplitude and N in power: N half-wavelength elements give
   directivity N.
2. Directivity is extreme over typical: the peak power divided by the average over all
   directions. The average is fixed by a budget (the sum of the squares of the element
   strengths); steering and shaping only move power between directions, they never make
   any. A beam is a redistribution.
3. Averaged over all directions, a regular line array at half-wavelength spacing behaves
   exactly as if its phases were random: the cross terms average to sin(kd)/(kd), which is
   zero at d = λ/2. The randomness is in the direction, not in the phasors: "the dice are
   the direction".
4. Beam width is set by size; directivity is set by the number of independent elements. A
   sparse random array spread over 500 wavelengths has a hairline beam but directivity only
   about N: everything the beam did not take goes into a fog of sidelobes at about 1/N of the
   peak.
5. Size alone does not beam; size with order beams. A big surface with random phases (rain,
   a crowd, a breaking-up loudspeaker cone) is a random walk in every direction and has no
   beam.
6. Diffuse noise is sound arriving from every direction with random phase, so the directivity
   index is exactly how much of it the array rejects: in a perfectly diffuse café, D is the
   signal-to-noise gain. The same function sin(kd)/(kd) is the correlation of diffuse noise
   between two microphones.
7. Superdirectivity is cancelling what is correlated: close microphones hear diffuse noise
   almost identically (ρ = sin(kd)/(kd) near 1), so subtracting removes it, but each
   microphone's own hiss is uncorrelated (ρ = 0) and subtraction doubles it.
   Var(X − Y) = 2σ²(1 − ρ) is the whole trade, and the target from ahead is nearly
   correlated with itself too.
8. Order against chance: a regular sparse array makes ghosts (grating lobes, full copies of
   the beam); random positions trade the ghosts for an even fog. Designed "randomness"
   (Gauss sums, golden-angle spirals, quadratic-residue diffusers) gets √N in every
   direction exactly, without luck.
9. (Feeling) A beam is an improbable coincidence made certain: in one direction, N strangers
   agree. Everywhere else they behave like strangers.
10. Beamforming is signal averaging in space: the signal adds as N, the noise as √N, the
    same rule the viewer met in averaging repeated noisy measurements.

## Central pictures

For each: how it fills the frame, how it moves, what it proves.

1. **The two walks (one chain, one dial).** Fills the frame: a chain of N = 16 unit arrows
   tip to tail from the left of centre; a small direction dial at the array (not a second
   panel, a needle on the array itself). Moves: at the beam direction the chain is a straight
   glowing line reaching across the frame; as the needle turns off the beam, the chain
   crumples into a wandering walk that ends near the start; a faint circle of radius √N = 4
   sits around the start, and the walk's tip lives near it. Proves: on the beam |S| = N, off
   the beam |S| is about √N.
2. **The ladder of N.** Fills the frame: the same chain, N = 4, 16, 64, 256, the camera pulling
   back each time. Moves: the straight chain grows four times per step; the crumpled walk's
   typical end distance grows only two times; the ledger writes N, √N and their ratio squared.
   Proves: the ratio of powers is N, so directivity grows with the number of elements.
3. **A thousand walks, one cloud.** Fills the frame: the endpoints of many random walks
   (each N = 16) pile up as a glowing Gaussian blob around the origin; the beam's endpoint
   sits alone far to the right at 16. Moves: walks draw fast one after another, each leaving
   its tip; the blob grows; then the radii squared fall into a histogram that turns into an
   exponential curve with mean 16. Proves: the average power off the beam is N, the power is
   spread exponentially (speckle statistics), the beam is not in that distribution.
4. **Darts on the sphere.** Fills the frame: a sphere of directions around a line array, its
   radiation pattern as a glowing surface. Moves: darts land at random directions; at each,
   that direction's phasor chain flashes; a running average bar rises and settles at N while
   the beam's height is N². Proves: D = peak / average is a Monte Carlo average you can
   watch converge; the average does not depend on the steering.
5. **Ordered curl versus random wander.** Fills the frame: a single chain. Moves: for a
   regular array off the beam, each arrow turns by the same angle ψ, so the chain curls
   into an arc of a circle of radius 1/(2 sin(ψ/2)) and closes on itself at the nulls; then
   element positions are jittered and the same chain unwinds into a random walk. Proves: the
   regular array's off-beam sum is bounded (no √N growth in a fixed sidelobe direction), it
   puts its leftover power into a few near sidelobes and exact nulls, while a random array
   spreads it evenly; on average over directions both have power N.
6. **Archimedes' hat box.** Fills the frame: a sphere of directions sliced into bands of equal
   height, which have equal area; a cylinder wrapped around it. Moves: the bands unroll onto
   a straight segment from −1 to 1 (cos θ is uniform over the sphere); that segment is wound
   onto the phase wheel as ψ = kd cos θ; at d = λ/2 it wraps exactly once around; a single
   cross-term arrow e^(iψ) spins evenly around the wheel and its average shrinks to zero.
   Proves: averaged over all directions, the cross term between two elements is
   sin(kd)/(kd), zero at half a wavelength, so D = N exactly for a λ/2 line.
7. **The sinc of spacing.** Fills the frame: one curve, sin(kd)/(kd) against spacing d, two
   dots for two elements sliding apart below it. Moves: at d = 0 the curve is 1 (two elements
   are one); it crosses zero at λ/2, λ, 3λ/2; the curve gets three labels in turn, each with
   its own picture morphing in: average of the cross term over directions, correlation of
   diffuse noise between two microphones, the push one source feels from the other's sound
   (mutual radiation resistance). Proves: those three things are the same number.
8. **The diffuse sky.** Fills the frame: a listener (two microphone dots) at the centre of a
   dark sphere of tiny twinkling incoherent sources, plane waves arriving from all of them.
   Moves: the two microphone signals scroll as traces; their samples land as a scatter plot
   that is a thin ellipse along the diagonal when the mics are close, rounding into a circle
   as they move apart to λ/2. Proves: diffuse noise is correlated between close points, and
   the correlation is sin(kd)/(kd).
9. **The dimming sky.** Fills the frame: the same diffuse sky. Moves: the array's beam is
   switched on; every source in the sky dims by the pattern's power in its direction, except
   a patch ahead; the total brightness meter falls to 1/D. Proves: directivity index is the
   fraction of diffuse noise rejected, i.e. the SNR gain against a perfectly diffuse crowd.
10. **Ghosts into fog.** Fills the frame: the polar pattern (on a dB scale) of a sparse
    regular line (spacing 5λ). Moves: grating lobes stand at full height, copies of the beam;
    the element positions jitter more and more; the ghosts sink and smear into an even,
    grainy floor at −10 log₁₀ N dB with a few taller grains; the main beam stays; a
    "total power" bar never changes. Proves: randomness trades a few full-height ghosts for
    a uniform fog at 1/N; power is conserved; the beam's width came from the aperture.
11. **The budget in bins.** Fills the frame: p direction bins (diffraction orders of a
    periodic surface, p = 17) as columns, a fixed amount of glowing sand. Moves: a flat
    mirror puts all p² of it in one column; random heights pile it in an irregular,
    exponential-looking skyline; a quadratic-residue pattern (phases 2πn²/p) spreads it
    perfectly flat at p per column. Proves: the total is fixed (Parseval); a beam and a
    diffuser are two ends of the same budget.
12. **The curlicue.** Fills the frame: a phasor walk of e^(2πi n²/p) for n = 0..p−1 (p prime).
    Moves: the walk spirals into curlicues and ends exactly √p from the start; then a random
    walk of the same length draws beside it in time (same frame, faint) ending "about" √p.
    Proves: a deterministic walk hits the random walk's typical length exactly (Gauss sum),
    in every diffraction direction, which is why the diffuser is flat.
13. **The ellipse and the subtraction.** Fills the frame: the scatter plot of two microphone
    signals (X, Y). Moves: diffuse noise makes a long thin ellipse along the diagonal; the
    "subtract" operation projects every point onto the anti-diagonal, and the ellipse
    collapses to a short segment; then microphone self-noise is added, a round blob that
    projects to its full width, now dominant. Proves: Var(X − Y) = 2σ²(1 − ρ); close mics
    cancel correlated diffuse noise and double uncorrelated hiss.
14. **Rain on a roof.** Fills the frame: a wide disc of 200 sources, its far-field pattern as a
    polar curve. Moves: with random phases the pattern is grainy, roughly round, no beam;
    then the phases are slowly ordered (a "temperature" knob turned to zero) and the beam
    grows out of the grain. Proves: big without order has no beam; ordering the phases is
    what converts size into directivity.
15. **Speckle field.** Fills the frame: the intensity map in front of a random array or rough
    wall: bright and dark grains, grain size about λ divided by the source width. Moves: a
    listener dot walks across; its loudness meter flutters; the grains rearrange when the
    source jitters. Proves: off the beam, intensity is random with exponential statistics,
    and its correlation length is the beam width.
16. **The beam as a target.** Fills the frame: the sphere of directions with the beam patch
    lit, area about 4π/D. Moves: darts thrown at random; a counter shows the fraction that
    hit the patch, settling near 1/D. Proves: D counts how many beam-sized patches fit on
    the sphere, the number of independent "looks" the array has.
17. **Near-orthogonal steering vectors.** Fills the frame: arrows in a projected picture of
    C^N, the steering vector for the beam direction and for others. Moves: as N grows, the
    other directions' vectors swing almost perpendicular to the beam's: normalized dot
    product squared about 1/N; for a λ/2 line, N special directions are exactly
    perpendicular (the DFT). Proves: an N-element array has about N independent directions
    to listen in, so D about N; random vectors in high dimension are nearly orthogonal.

## Ways of seeing each insight

- **√N against N:** as a random walk (geometry); as variance adding (each cross term has mean
  zero, so only the N diagonal terms survive); as signal averaging (signal coherent, noise
  incoherent); as a choir (incoherent power adds, +10 log N dB, coherent +20 log N dB).
- **Directivity = peak / average:** as Monte Carlo darts; as a budget redistributed (Parseval);
  as the number of independent looks (beam patches on the sphere); as how unequal the power
  is spread over directions (a beam is a low-entropy distribution, a diffuser a
  maximum-entropy one); as the probability 1/D that a random direction is in the beam.
- **Half-wavelength spacing is special:** as the zero of sin(kd)/(kd); as the hat box making
  ψ sweep exactly one turn; as elements that do not push on each other (zero mutual
  radiation resistance), so each radiates as if alone and total power is N; as the DFT's
  orthogonal columns.
- **Diffuse noise rejection:** as dimming a sky of random sources; as the average over
  directions read as an expectation over where the noise comes from (the directions you
  average over and the directions noise comes from are the same sphere); as coherence
  matrix Γ with entries sin(kd_mn)/(kd_mn), output noise wᴴΓw.
- **Superdirectivity:** as subtracting correlated variables; as inverting a nearly singular
  Γ (close mics give Γ near all-ones); as amplifying the array's own randomness (mismatch,
  hiss) by 1/WNG; as a bet on correlation that loses when the correlation is broken.
- **Random versus regular arrays:** ghosts against fog; extreme-value statistics (the tallest
  of M exponential grains is about ln M times the mean); number theory of periods (grating
  lobes are where all path differences are whole wavelengths at once, impossible without
  a common period).
- **Size versus order:** temperature knob on phases; speckle versus beam; a coherent laser
  versus a light bulb of the same size.

## The math

1. **The walk:** S = Σ_{n=1}^{N} e^(iφ_n). |S|² = S S̄ = Σ_m Σ_n e^(i(φ_m − φ_n)) = N + Σ_{m≠n}
   e^(i(φ_m − φ_n)). On the beam every term is 1: |S|² = N². With random phases the cross
   terms average to zero: E|S|² = N. Ratio N. Each line pairs with the N×N grid of terms,
   diagonal lit, off-diagonal arrows spinning and averaging out.
2. **Worked:** N = 100: beam length 100, typical walk about 10; power 10,000 against 100; 20 dB
   in power, the directivity index 10 log₁₀ 100. Rayleigh: mean |S| = (√(πN))/2 ≈ 0.886√N
   (check); P(|S|² > xN) = e^(−x), so a direction 10 times the average (10 dB above the fog)
   has probability e^(−10) ≈ 4.5 × 10⁻⁵.
3. **Directions as the dice:** for two elements d apart on a line, the phase difference in
   direction θ is kd cos θ, k = 2π/λ. Over the sphere cos θ is uniform on [−1, 1]
   (Archimedes' hat box, ten seconds of picture). So the average cross term is
   (1/2)∫_{−1}^{1} e^(ikdu) du = sin(kd)/(kd): an integral of an exponential, which the viewer
   did in ODEs. Zero at kd = π, i.e. d = λ/2.
4. **Directivity of any array of point sources:** D = N² / Σ_m Σ_n sin(k d_mn)/(k d_mn)
   (uniform, steered weights; for broadside). λ/2 line: D = N exactly. d → 0: all terms 1, D = 1.
   Planar grids are not exactly N (diagonal spacings are not zeros of the sinc) (check).
5. **Endfire at λ/4:** steering phase −kd per element; the averaged cross term becomes
   cos(kd p) sin(kd p)/(kd p) = sin(2kd p)/(2kd p), zero at kd = π/2: D = N again with
   half the length, i.e. D = 4L/λ against 2L/λ broadside (check numerically).
6. **Two-microphone patterns (first order, a + (1−a)cos θ):** cardioid D = 3 (4.8 dB),
   figure-8 D = 3, hypercardioid (1 + 3cos θ)/4 D = 4 (6.0 dB), the maximum for two
   elements (N² = 4). Each D is 1 over the average of the pattern squared with cos θ
   uniform: e.g. cardioid (1/2)∫ ((1+u)/2)² du = 1/3.
7. **Correlation and subtraction:** Var(X − Y) = 2σ²(1 − ρ). Diffuse noise ρ = sin(kd)/(kd)
   ≈ 1 − (kd)²/6; self-noise ρ = 0.
8. **The price, worked:** 1 cm spacing, 500 Hz: k = 2π·500/343 ≈ 9.16 m⁻¹, kd ≈ 0.092.
   Delay-and-subtract cardioid: on-axis output |1 − e^(−2ikd)| ≈ 2kd ≈ 0.18, so after
   equalizing back to unity, uncorrelated hiss is up by about 1/(2(kd)²) ≈ 60 times in power,
   about 18 dB (check), and 6 dB more for every octave down.
9. **Random sparse array:** N elements spread over L ≫ Nλ/2: beam width about λ/L; average
   sidelobe power 1/N of the peak (−10 log₁₀ N dB); M ≈ 2L/λ independent sidelobe cells, the
   tallest about ln M times the average (Gumbel). N = 100, L = 500λ: fog at −20 dB, peak
   sidelobe near −11.6 dB (check), D still about 100.
10. **Budget (Parseval):** for p bins, Σ_m |S_m|² = p Σ_n |x_n|² = p². Mirror: one bin p². QR
    diffuser: each bin p, because the Gauss sum |Σ_{n=0}^{p−1} e^(2πi n²/p)| = √p for odd prime
    p (check sign conventions), and completing the square shows every order has the same
    magnitude.
11. **Superdirective weights:** w = Γ⁻¹a / (aᴴΓ⁻¹a); D = aᴴΓ⁻¹a; white noise gain
    |wᴴa|² / (wᴴw); for N mics as d → 0 endfire, D → N² (check). Diagonal loading Γ + μI is
    "assume a little self-noise".
12. **Results they already know, written beside:** signal averaging (SNR × N in power after
    N repeats); Parseval from their Fourier course; the integral of e^(iωt) over a full
    period is zero (why cross terms vanish); variance of a sum of independent variables.

## Cases to test it on

1. N = 2, 4, 16, 100, 256 at λ/2: D = N each time, the walk ladder.
2. Spacing sweep at fixed N: d → 0 (D → 1, all phasors equal in every direction, no beam);
   d = λ/2 (D = N exactly); d = 5λ regular (grating lobes, D still about N); d = 5λ random
   (fog, D about N).
3. Steering: steer a λ/2 line from broadside to endfire; the average power stays N while the
   beam reshapes; D changes only a little (check how much at endfire with λ/2 spacing:
   grating lobe appears at the back).
4. Endfire λ/4: D = N in half the length.
5. Two microphones: omni (1), figure-8 (3), cardioid (3), hypercardioid (4); and their hiss
   at 1 cm, 2 cm, 5 cm across 250 Hz to 4 kHz.
6. Random-phase big surface (rain): no beam; a loudspeaker cone breaking up at high
   frequency: partly random phases, beam fills with fog.
7. QR diffuser (p = 7, 17): flat in all orders, the opposite of a beam.
8. 2D diffuse field (sound only in a horizontal plane): coherence J₀(kd) in place of the
   sinc, first zero at d ≈ 0.38λ (check); a connection, not a detour.
9. A head-sized pair, ears 18 cm apart: λ/2 = 18 cm at about 950 Hz; below that the pair is
   "small" and needs superdirective weights; above about 1.9 kHz (spacing λ) the pair has
   grating-lobe ambiguity (check).
10. A crowd with one talker ahead: SNR before and after, D = 3 versus D = 4 versus D = 16.

## Connections

- **Mathematics:** random walks and the central limit theorem; Rayleigh distribution and
  exponential intensity; extreme values (Gumbel); Parseval; Gauss sums and quadratic
  residues; Weyl equidistribution and golden-angle (sunflower) spirals, which acoustic
  cameras use for their microphone layouts; near-orthogonality of random vectors in high
  dimension (Johnson–Lindenstrauss); the DFT matrix's orthogonal columns; Archimedes'
  hat-box theorem; Bessel J₀ for the 2D case; compressed sensing's random measurements.
- **History:** Rayleigh 1880 "On the resultant of a large number of vibrations of the same
  pitch and of arbitrary phase"; Pearson's 1905 letter "The problem of the random walk" in
  Nature and Rayleigh's reply that he had solved it for sound (check wording); Einstein's
  Brownian motion the same year.
- **Physics and engineering:** laser and ultrasound speckle; Rayleigh fading in mobile phones
  (multipath is a random phasor sum, two antennas a half wavelength apart fade
  independently: antenna diversity); statistical room acoustics (above the Schroeder
  frequency a room's pressure is Rayleigh-distributed; diffuse-field coherence sinc measured
  by Cook et al. 1955) (check); radio telescopes with sparse, irregular layouts (VLA, SKA);
  random and thinned radar arrays; Schroeder diffusers in concert halls and studios.
- **Everyday:** a choir; crowd noise; spaced-pair stereo recording, which sounds wide because
  spaced omnis hear diffuse reverberation uncorrelated; why one voice in a stadium is lost
  but a chant is heard.
- **Signals course:** stacking or averaging repeated measurements; noise adding in power,
  signals in amplitude.

## Things that can be heard

1. **The choir ladder:** 1, 4, 16, 64 voices summed with random phase (+6 dB per ×4) then the
   same voices made coherent and heard on the beam (+12 dB per ×4). The ear hears √N against N.
2. **Walking through speckle:** a steady tone from 16 speakers with scrambled phases, heard by
   a listener moving sideways: loudness swells and drops irregularly; on the beam it is
   steady and loud.
3. **Off-beam colour:** pink noise from a sparse random array: on the beam a clean flat "shh";
   off the beam rough and phasey, because each frequency takes its own random walk.
4. **The café test:** babble from all around plus one talker ahead; omni, then cardioid
   (about 4.8 dB less babble in a perfectly diffuse field), then hypercardioid (6 dB), then a
   16-element beam (12 dB). The talker stays put while the room quietens.
5. **The price:** the same superdirective pair at 1 cm: as the low end is equalized up, a hiss
   rises and dominates below a few hundred hertz.
6. **Coherence as width:** two microphones in a diffuse field fed to headphones, sliding apart
   from 0 to a few wavelengths: at first the sound sits in the middle of the head (correlated
   L and R), then spreads around it (decorrelated). The ear hears sin(kd)/(kd) as width.
7. **Signal averaging:** a faint click in noise, averaged over 1, 4, 16, 64 repeats, emerging
   by 6 dB per step.
8. **The darts:** each random direction sampled sounds as a short tone with that direction's
   loudness: mostly quiet ticks of random loudness, one loud ping when a dart hits the beam.

## Transitions

1. The straight chain (beam) crumples into a random walk as the direction needle turns; the
   walk's tip leaves a dot, and the dots of many walks build the cloud.
2. The cloud's radii fall into a histogram that flattens into an exponential curve, whose
   mean line becomes the sidelobe floor on a polar pattern.
3. The sphere of directions the darts land on becomes the diffuse sky around the listener: the
   same sphere, first as "directions to average over", then as "directions noise comes from".
4. The hat-box bands unroll onto a line, the line winds onto the phase wheel, the wheel's
   spinning arrow becomes a point on the sinc-of-spacing curve.
5. Grating-lobe ghosts melt into fog as positions jitter; the fog grains become speckle grains
   in the field map.
6. The scatter ellipse of two mics is projected onto the anti-diagonal (subtraction) and the
   leftover blob is the hiss; the hiss grows into the "price" curve versus frequency.
7. The random walk's phases are replaced by n² phases and the walk tightens into a curlicue.
8. A random-phase disc cools (phases ordered) and the grain gathers into a beam.

## Endings

1. The ledger reassembled: N against √N, then D = peak / average, then D = N at λ/2, then
   directivity index = diffuse noise rejected, then Var(X − Y) = 2σ²(1 − ρ), the price.
2. Back to the sixteen shouters: in the beam, 16 times the amplitude (256 in power); in a
   typical direction, about 4 times in amplitude (16 in power), the same as sixteen people
   not coordinating at all. Only the beam is special.
3. The dimming sky: the listener's beam switches on and the whole sky of noise fades except
   one patch; a counter reads 1/D of the noise left.
4. "In one direction, N strangers agree": the chain straightens one last time, and every other
   direction's walk stays crumpled around it.
5. Rayleigh 1880: the random walk was invented to answer a question about sound, and the
   video has just answered it again.
6. The curlicue and the beam side by side in time: the two ways to spend the same budget,
   all in one direction or evenly in all.

## For the headphones

- The directivity index is the SNR gain against a diffuse crowd, so it is the number to design
  for; expect less in a real café, which is not perfectly diffuse (hearing-aid directional
  microphones give a few dB in practice) (check).
- Measure the coherence matrix Γ of the real microphones on a real head in a reverberant room
  (record noise, compute correlations per frequency) instead of assuming sin(kd)/(kd): the
  head scatters and changes it. Design weights w = Γ⁻¹a / (aᴴΓ⁻¹a) from the measured Γ.
- Diagonal loading (Γ + μI) is the knob between directivity and hiss: heavy at low
  frequencies, light at high. Budget the hiss: a 1 cm pair at 500 Hz costs about 18 dB of
  self-noise for a cardioid, falling 6 dB per octave up; 2-3 cm spacing buys 6-10 dB back.
- Mic gain and phase mismatch behave like extra uncorrelated noise multiplied by 1/WNG:
  calibrate the capsules (or pick matched pairs), or the superdirective nulls fill in.
- Endfire (microphones lined up along the look direction: front-back on an earcup or along a
  glasses temple) gets D = N in half the length of broadside, at λ/4 spacing.
- On a headband with spacing above λ/2 at high frequencies (above about 2 kHz for 8 cm), use
  irregular spacing so ambiguous ghost directions turn into a low fog.
- The left-right coherence is a diffuseness detector: high coherence means a direct source,
  low means reverberant babble; it can drive a post-filter that turns diffuse sound down.
