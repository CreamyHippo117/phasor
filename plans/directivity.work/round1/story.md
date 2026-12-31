# Round 1, lens: Story (skeptic, newcomer, puzzle-setter, misconception collector)

The question this lens asks: why would anyone doubt that sound can be beamed, what looks
strange to someone meeting it for the first time, which game leads here on its own, and
what do people wrongly believe. Feel: calm and playful. Numbers use c = 343 m/s, so
λ = 3.4 m at 100 Hz, 34 cm at 1 kHz, 3.4 cm at 10 kHz.

Every number below was worked out for this file; the ones that need a second check are
marked (check).

---

## 1. Opening questions

The obvious ones first, then past them.

1. **Skeptic.** Sound goes around corners: you hear someone in the next room through the
   open door. So how can anything send sound in a beam?
2. **Newcomer.** Why can you never tell where the subwoofer is, but you can point straight
   at the tweeter with your eyes closed?
3. **Newcomer.** A phone's speaker sounds the same from the front, the side and the back.
   A big concert speaker sounds dull when you walk round behind it. What changes?
4. **Misconception.** Isn't a bigger speaker just a louder speaker?
5. **Puzzle.** Two speakers play the same note. You can stand anywhere in a big field.
   Where is it loudest, and where is it silent? (Predict before the map appears.)
6. **Puzzle.** Here is a row of eight speakers and one dial labelled "delay". Turn the dial
   so the beam lands on your friend standing off to the side. Which way do you turn it, and
   how far?
7. **Skeptic.** If a beam sends more sound forward, where did the extra sound come from?
   Did the array make energy?
8. **Newcomer.** Why do people talking with their backs to you sound muffled, but not
   quieter in the bass? (A voice beams its consonants and spreads its vowels.)
9. **Misconception.** Can adding more microphones let you hear a sound that one microphone
   could not? A microphone either hears a sound or it doesn't.
10. **Puzzle.** You have two microphones and a computer. Can you build a microphone that
    hears the front and is deaf to the back, without any box, foam or baffle?
11. **Newcomer.** Why do people cup a hand behind their ear? How much does it help, and
    why does it help more for a whistle than for a drum?
12. **Skeptic.** A bird-recording dish is half a metre across. Why do recordists say it is
    useless for an owl's hoot but wonderful for a wren?
13. **Puzzle.** With your eyes closed, someone snaps their fingers exactly in front of you
    or exactly behind you. Can you tell which? (Most people often can't, and the reason is
    the same shape a line of speakers makes.)
14. **Misconception collector, as a quiz.** True or false, five in a row, the viewer votes
    in their head: a bigger speaker is just louder; a dish works at every pitch; more mics
    always means a narrower beam; a cardioid mic needs a sealed box behind it; directivity
    makes extra sound. All five are false, and the video is the reasons.
15. **Headphones motive, as an opening.** In a noisy café, can a pair of headphones let you
    hear only the person across the table? What would have to be true about sound for that
    to work?
16. **Newcomer.** Why do lighthouses, radio telescopes, bats and dolphins all have big
    "mouths" or "dishes" compared with the waves they use? Is size the whole trick?
17. **Puzzle.** One loudspeaker, one wall of silence: can two speakers make a quiet spot
    behind them without anything in between? (Yes: the cardioid subwoofer pair used at
    concerts so the stage stays quiet.)

## 2. Destinations

What the viewer can understand or feel at the end that they could not at the start.

1. **The obvious takeaway.** Directivity is interference: sound from different parts of a
   source arrives with different delays, and it adds up in some directions and cancels in
   others. A beam is a direction where everything agrees.
2. **Size is measured in wavelengths, not metres.** A source beams when it is many
   wavelengths across and spreads evenly when it is much smaller than one. The same
   speaker is omni in the bass and a torch in the treble. Beam width ≈ λ/L.
3. **Steering is just delay.** The beam points where the delays say, not where the box
   faces. A flat panel can aim anywhere by timing alone (delay per element d·sin θ₀/c).
4. **Directivity redistributes, it never creates.** Averaged over all directions the
   pattern always gives the same total: D = peak over average, and its average over the
   sphere is 1. What goes to the beam is taken from the sides.
5. **Listening is the same pattern run backwards (reciprocity).** A row of microphones,
   delayed and added, hears in exactly the beam a row of speakers would send. Everything
   learned about speakers is a fact about ears and mics too.
6. **Small can still be directional, but it pays in noise.** Two mics a couple of
   centimetres apart can make a cardioid at any pitch by subtracting, but at low pitch the
   difference is tiny and the mic's own hiss is boosted to match. Superdirectivity is
   possible and costly; the cost is a number the viewer can compute.
7. **The limit.** With half-wavelength spacing, N elements give D = N at best; packed
   tighter, the ceiling rises toward N² but only by fighting the noise. Size and count set
   what is possible; cleverness buys a little more at a steep price.
8. **Your head is a directional array you already own.** Two ears 18 cm apart are a
   two-element line array; the head is a baffle that shades high pitches; the brain
   resolves time differences near 10 µs. Front-back confusion is the same cone that a line
   of speakers beams into.
9. **A feeling.** Bass is everywhere and treble beams, and now that feels obvious rather
   than strange: the viewer can hear a room and predict which sounds will follow them
   round a corner.
10. **The Fourier sentence (callback).** The far-field pattern of a line source is the
    Fourier transform of how strongly each point of it sings. A wide aperture gives a
    narrow beam for the same reason a long signal gives a narrow spectrum. The viewer
    already knows this pair; they just had not met it in space.

## 3. Central pictures

For each: how it fills the frame, how it moves, what it proves.

1. **The ripple tank of two sources.** Fills the whole frame: two glowing points near the
   bottom centre, circular wavefronts rolling outward in a phase colour, the field coloured
   by instantaneous pressure. It moves by the waves travelling; then the spacing slider
   between the two points grows from 0 to 3λ. Bright fingers (agreement) and dark lanes
   (cancellation) fan out and multiply as the spacing grows. **Proves:** quiet directions
   exist and are set by spacing in wavelengths; at spacing ≪ λ there are no dark lanes at
   all (small sources can't beam).
2. **The phasor chain at a listener.** Fills the frame as a large complex plane; in a
   corner a small map of N sources and a far listener on a circle. Each source contributes
   one arrow; arrows are laid head to tail. As the listener walks around the circle, each
   arrow turns a little more than the one before (by ψ = kd sin θ), and the chain curls.
   Straight ahead the chain is a straight line N long; at the first null it closes into a
   regular N-gon and the total is zero; past it, it opens again into a small loop (a side
   lobe). **Proves:** the beam is a sum of phasors; nulls are where the chain closes, which
   happens first at Nψ = 2π, so sin θ = λ/(Nd) = λ/L.
3. **The polar pattern drawn by the walker.** The same listener walking the circle leaves
   behind a glowing curve whose radius is the length of the chain's total. Fills the frame
   as a large polar plot; the chain from picture 2 shrinks into a corner and drives it.
   **Proves:** the polar pattern is not a new object, it is the length of a sum, traced
   direction by direction.
4. **The frequency sweep on one speaker.** A single round piston (a cone) at the centre,
   its polar balloon around it. A chirp plays from 50 Hz to 16 kHz; the balloon starts as a
   perfect circle and squeezes into a forward lobe, side lobes budding off. A ruler of one
   wavelength shrinks beside the piston as the pitch rises. **Proves:** the same speaker is
   omni at low pitch and beams at high pitch; it beams once its width passes about one
   wavelength (ka ≈ 1, for a 30 cm woofer about 360 Hz).
5. **The balloon of fixed volume.** The 3D radiation pattern as a glowing surface (intensity
   by direction, the radius pinned to the sphere's area-average). Squeezing it sideways
   pushes out a long nose forward; a counter beside it shows the average over the sphere
   staying at 1 while the peak D climbs to 2, 4, 10. **Proves:** directivity redistributes;
   D = 4π·I_max/∫I dΩ is peak over average; no energy is made.
6. **The beam steered by a delay dial.** Top-down view filling the frame: a row of eight
   glowing sources along the bottom, the field above in phase colour. A dial in the ledger
   corner sets a delay per element; each source's pulses go out a little later than its
   neighbour's, and the tilted wavefront and the beam swing across the frame. A small figure
   ("the friend") stands off-axis; the beam lands on them. **Proves:** steering is timing,
   delay per element = d sin θ₀ / c; the boxes never turn.
7. **The line's beam is a disk, not a pencil.** 3D: a vertical line of sources at centre;
   the pattern is a flat glowing pancake around the line (broadside). Turn the delay dial
   and the pancake folds into a cone, and at full steering it closes into a pencil along
   the line (endfire). Camera orbits slowly. **Proves:** a line array only knows the angle
   to its own axis, so its beam is symmetric around the line; broadside is a fan, endfire
   is a pencil.
8. **The cone of confusion on a head.** Same 3D shape as picture 7, now around a head whose
   two ears sit on the axis. A cone of constant time difference grows out of one ear; two
   sound sources, one in front, one behind, both sit on it and flash the same ITD reading.
   Turn the head and the cone swings and the two sources separate. **Proves:** two ears are
   a two-element line array, and front-back confusion is the line's cone; turning the head
   breaks it.
9. **Reciprocity as the film run backwards.** A speaker row sends a wavefront out to a
   listener; then the footage plays in reverse: the wavefront comes in from that direction
   and arrives at each element at the delays the speakers used. Delay and add: the pulses
   line up and stack. From another direction they do not stack. **Proves:** a mic array with
   the same delays hears in exactly the same beam (delay-and-sum receive pattern = transmit
   pattern).
10. **Two mics, one subtraction.** Close-up filling the frame: two small mics a few cm
    apart on a horizontal axis, a plane wave arriving from an angle that turns slowly round
    them. Two waveform traces stacked beside them: front mic, rear mic delayed by d/c, and
    their difference. From behind, the two traces are identical and the difference is flat;
    from the front, they differ most. The difference amplitude traced by angle draws a
    cardioid. **Proves:** delay-then-subtract makes a broadband null at the back; a cardioid
    needs no box, only a delay.
11. **The tiny difference.** The same two traces at 200 Hz: almost on top of each other,
    the difference a thin sliver; a hiss band (the mic's self-noise) is drawn at fixed
    height, and the sliver sinks below it. Then gain is turned up to make the sliver usable
    and the hiss rises with it. **Proves:** superdirectivity costs noise: with 1 cm spacing at
    200 Hz the cardioid's best output is about 23 dB below one mic, so its hiss is boosted
    about 23 dB.
12. **The dish as a delay machine.** A parabola with plane waves coming in; every path from
    the wavefront to the focus has the same length, drawn as equal glowing threads. Then
    the parabola unbends into a straight row of mics with delays written on each, the same
    threads becoming delay bars. Then the wavelength grows until it is wider than the dish
    and the focus spot smears into the whole bowl. **Proves:** a dish is delay-and-sum done
    by geometry, and like any aperture it only works when it is many wavelengths wide.
13. **Grating-lobe ghosts.** The steered row of picture 6, but the spacing grows past λ/2;
    a second beam (a ghost) appears on the other side and grows as bright as the real one.
    **Proves:** spacing must stay below about half a wavelength, or the array cannot tell
    two directions apart (the chain closes and reopens straight: aliasing in space).
14. **The aperture and its transform.** Split along the frame's height: below, the source
    strip (aperture) with a brightness profile; above, the far-field pattern against
    sin θ. Widen the aperture: the pattern narrows. Taper the edges (a Hann window): the
    side lobes sink and the main lobe widens. **Proves:** pattern = Fourier transform of the
    aperture; beamwidth × aperture ≈ λ; tapering trades side lobes for width, exactly the
    window trade-off from signals.
15. **The concert field from above.** A whole venue seen from the sky: stage, crowd as tiny
    dots, the subwoofer pair at the front making a cardioid so the stage area is a dark
    pool of quiet while the crowd glows. Toggle the delay off and the stage floods.
    **Proves:** two sources and one delay can make a quiet place without any wall.

## 4. Ways of seeing each insight

**"A beam is where everything agrees."**
- As arrows: the phasor chain is straight on axis and curls elsewhere.
- As waves: crests from all sources line up along the beam (ripple tank).
- As delays: along the beam all paths from the sources have equal length modulo λ.
- As a sound: one note that swells and dims as a microphone walks round the array.
- As a game: a crowd clapping; in only one direction do the claps land together.

**"Beam width ≈ λ/L."**
- Geometric: the first null is where the path difference across the whole source is one
  wavelength (L sin θ = λ), so the far edge and near edge pair off and cancel half by half.
- Pairing argument: split the source in two halves; at L sin θ = λ each point of the left
  half has a partner half a wavelength away in the right half, and they cancel in pairs.
- Fourier: wide aperture, narrow pattern; the uncertainty pair the viewer already knows.
- Polygon: N arrows close into an N-gon at Nψ = 2π.
- Numbers: 1 m array at 1 kHz: first null at sin θ = 0.34, about 20°. At 10 kHz: 2°.

**"Steering is delay."**
- As a tilted wavefront built by pulses fired in sequence (a stadium wave of sound).
- As a phase ramp: each element's arrow pre-turned so the chain is straight in the new
  direction.
- As a slide: steering shifts the pattern along the sin θ axis without changing its shape
  (a shift theorem: delay ↔ phase ramp, now in space).

**"Directivity redistributes."**
- A balloon of fixed volume squeezed into a nose.
- A budget: the area average of D over the sphere is always exactly 1.
- Sum of intensities: N sources spaced λ/2 radiate N times one source's power, but on axis
  the pressures add to N, so intensity N²: the ratio is D = N.

**"Reciprocity."**
- Film played backwards.
- The same equation read left to right or right to left: the sum Σ wₙ e^(ikxₙ sin θ) does
  not care whether the arrows are going out or coming in.
- A conversation: if I can hear you through this array, you can hear me through it.

**"Small and directional costs noise."**
- As a difference of two almost equal numbers (precision lost, as in numerical
  differentiation: the viewer's ODE course has seen (f(x+h) − f(x))/h blow up noise).
- As a derivative: two close mics subtracted measure the pressure gradient, and the
  gradient of a slow wave is small (∝ ω).
- As a linear-algebra condition number: the optimal weights solve a system whose matrix
  is nearly singular when mics are close, so the weights are huge and opposite.

## 5. The math

Equations, derivations, numbers to compute, results the viewer already knows.

- **Wave basics, introduced in the video.** λ = c/f with c = 343 m/s. A path difference Δ
  is a phase difference kΔ with k = 2π/λ. Far field: rays to a distant listener are
  parallel, so the path difference between two sources d apart is d sin θ.
- **Two sources.** p ∝ 1 + e^(iψ), ψ = kd sin θ; |p| = 2|cos(ψ/2)|. Puzzle numbers: d = 1 m
  at 343 Hz (λ = 1 m): silent where d sin θ = λ/2, so θ = ±30° and ±150°; loud at 0°, 180°
  and also at ±90°, because there the path difference is exactly one wavelength. (A
  surprise for the viewer who predicted "loudest in front only".)
- **N sources, a geometric series.** Σₙ e^(inψ) = (e^(iNψ) − 1)/(e^(iψ) − 1), so
  |AF| = |sin(Nψ/2)/(N sin(ψ/2))|. Callback: the geometric series from any first course,
  and the roots of unity (the null directions are where e^(iψ) is an N-th root of unity
  other than 1). Callback for signals: this is the Dirichlet kernel.
- **First null and beam width.** sin θ₁ = λ/(Nd) = λ/L. Worked: a 1 m line at 1 kHz,
  θ₁ ≈ 20°; at 10 kHz, θ₁ ≈ 2°. Puzzle: to put the first null at 5° at 1 kHz you need
  L = λ/sin 5° ≈ 3.9 m. (Why concert line arrays are several metres tall.)
- **Steering.** Delay per element τ = d sin θ₀/c; the pattern becomes a function of
  sin θ − sin θ₀. Worked: d = 5 cm, θ₀ = 30°: τ = 0.025/343 ≈ 73 µs.
- **Grating lobes.** For steering anywhere in front without a ghost, d < λ/2 (strictly,
  d < λ/(1 + |sin θ₀|)). At 8 kHz, λ/2 ≈ 2.1 cm.
- **Piston.** Circular piston radius a: first null at sin θ = 0.61 λ/a (3.83/(ka)); beams
  once ka > 1: 30 cm woofer above about 360 Hz; a 1.5 cm phone speaker at 2 kHz has
  ka ≈ 0.28 and is omni. Callback: Rayleigh's 1.22 λ/D for telescopes is the same number.
- **Directivity factor.** D = 4π·I_max/∫I dΩ; directivity index DI = 10 log₁₀ D. Omni D = 1;
  cardioid and figure-8 D = 3 (4.8 dB); hypercardioid D = 4 (6.0 dB). Broadside line,
  L ≫ λ: D ≈ 2L/λ. Ordinary endfire: D ≈ 4L/λ. N elements at λ/2 spacing, broadside: D = N
  exactly, because the cross terms integrate to zero (sin(kd)/(kd) = 0 at kd = π).
- **The ceiling, as linear algebra.** Diffuse noise coherence between two points r apart is
  Γ = sin(kr)/(kr). Best directivity over all weights w: maximise |wᴴa|²/(wᴴΓw), a Rayleigh
  quotient, the generalised eigenvalue problem the viewer met; D_max = aᴴΓ⁻¹a. At λ/2
  spacing Γ = I and D_max = N. Packed closer, Γ becomes nearly singular, D_max rises toward
  N² for endfire, and the weights blow up. Callback: eigenvectors, Rayleigh quotient,
  condition number.
- **Differential pair.** Two omnis d apart, rear one delayed τ and subtracted: output
  ∝ 1 − e^(−iω(τ + (d/c)cos θ)) ≈ iω(τ + (d/c) cos θ) for small kd. τ = d/c: cardioid
  (1 + cos θ); τ = 0: figure-8; τ = d/(3c): hypercardioid. Worked noise cost: at 500 Hz,
  d = 2 cm, peak output 2kd ≈ 0.37, about −9 dB; at 200 Hz, d = 1 cm, about −23 dB.
  (6 dB more per octave down: the derivative's ω.)
- **Array gain against self-noise.** N mics, coherent signal adds as N in amplitude,
  independent hiss as √N: SNR improves by N (10 log₁₀ N dB). 8 mics: 9 dB. This is the
  honest answer to "can more mics hear what one can't": yes, against their own hiss and
  against diffuse noise, never by creating sound.
- **The head.** ITD max ≈ (a/c)(θ + sin θ) at θ = 90°, a ≈ 8.75 cm: about 0.65 ms. Minimum
  audible angle about 1°, i.e. ITD about 10 µs (check: 0.18 m · sin 1° / 343 ≈ 9 µs).
  ILD is near zero at 200 Hz and up to about 20 dB at high frequency (check).
- **Far-field distance.** The far field begins around L²/λ: a 1 m array at 10 kHz is only
  "far field" beyond about 29 m. (Why the beam near a concert line array is a slab, not a
  wedge.)

## 6. Cases to test it on

1. **A phone speaker** (1.5 cm): omni across the speech band. Prediction game: does it
   sound the same behind? Yes.
2. **A 30 cm woofer**: omni at 100 Hz, beaming above about 360 Hz. Why two-way speakers
   hand the treble to a small tweeter.
3. **A human voice**: vowels (low) spread, sibilants (high) beam forward. Why speech from
   behind sounds dull.
4. **A subwoofer at 50 Hz**: λ ≈ 7 m, far larger than the box, so omni; and our ears 18 cm
   apart see almost no time or level difference, so we can't find it.
5. **A concert line array** several metres tall: a vertical fan narrow in elevation, wide in
   azimuth (the pancake picture), aimed down at the crowd by delay ("J" shape and delay).
6. **A cardioid sub pair** behind a stage: quiet stage, loud crowd, by one delay.
7. **A bird-recording dish** 50 cm across: focuses above about 1 kHz (λ ≈ 34 cm), nearly
   useless for an owl at 300 Hz (λ ≈ 1.1 m).
8. **A hearing aid**: two mics about 1 cm apart, directional mode = a differential pair;
   the noise cost and the bass roll-off are exactly picture 11.
9. **A phased-array radar / 5G / Starlink dish**: flat panels that steer by delay; the same
   sum at radio wavelengths.
10. **A bat and a dolphin's melon**: high frequencies make small heads directional.
11. **An owl's face**: a dish of feathers; asymmetric ears give elevation.
12. **The headphones**: two earcups 18 cm apart (an array whose axis runs ear to ear, so its
    beam is the disk through front, back, up and down; see section 11).

## 7. Connections to other mathematics and the physical world

- **Fourier transform**: far-field pattern = transform of the aperture; beamwidth × width
  ≈ λ is the time-bandwidth uncertainty in space. Windowing = shading the array.
- **Geometric series and roots of unity**: the array factor and its nulls.
- **Sampling and aliasing**: element spacing samples the aperture; grating lobes are
  aliases; d < λ/2 is the Nyquist rule in space.
- **Numerical differentiation**: differential mics are finite differences; noise blows up
  as the step shrinks.
- **Linear algebra**: optimal beamformer as a Rayleigh quotient / generalised eigenproblem;
  superdirectivity as ill-conditioning.
- **Optics**: single-slit diffraction, Rayleigh's resolution limit, why telescopes are big;
  diffraction gratings are grating lobes on purpose.
- **Radio**: Yagi antennas (endfire), dish antennas, phased-array radar, MIMO beamforming.
- **Animals**: bats, dolphins, owls, a fox's ears, a cupped hand.
- **Old technology**: ear trumpets and the WWI acoustic mirrors on the English coast
  (concrete dishes to hear aircraft) (check dates and sizes before using).
- **Quantum mechanics** (for the curious, one line at most): position-momentum
  uncertainty is the same Fourier pair.

## 8. Things that can be heard

1. **Walk round one speaker** with a chirp: low notes keep their level, high notes fade as
   the mic walks behind. (Binaural or simple level change.)
2. **Walk across a two-speaker field** with a steady tone: loud, quiet, loud as you cross
   the lanes. The viewer hears the dark lanes of picture 1.
3. **Swing the beam past the listener** while the delay dial turns: a swell as the beam
   passes, then a fall; side lobes heard as smaller swells.
4. **The ghost**: with spacing too wide, the beam swells twice as it sweeps, once for the
   real lobe, once for the ghost.
5. **Delay-and-sum receive**: a room of two talkers; summing 8 mics with no delay, then
   with the delays for talker A: A comes forward, B sinks. Then the same delays for B.
6. **The cardioid null**: two mics, delay-and-subtract; a talker walks round behind and
   disappears.
7. **The superdirective hiss**: the cardioid at 200 Hz with the gain needed to make it
   usable; the hiss comes up. Then wider spacing and the hiss falls.
8. **Front versus behind, eyes closed**: a snap in front and behind recorded binaurally;
   the viewer tries to tell them apart; then with a small head turn, they can.
9. **Bass everywhere**: the same music heard from in front of and behind a speaker; the
   bass is unchanged, the cymbals vanish.
10. **The dish**: a wren and an owl through a 50 cm dish: the wren leaps forward, the owl
    barely changes.

## 9. Transitions

1. **Phasor chain → polar plot**: the chain's tip-to-tail length is traced as the radius
   of the polar curve while the listener walks (picture 2 → 3).
2. **Polar plot → balloon**: the 2D curve spins around its axis into the 3D pattern
   (picture 3 → 5), or around a line axis into the pancake (picture 7).
3. **Speakers → microphones**: the film runs backwards; arrows flip from outgoing to
   incoming; the speaker row becomes a mic row in place (picture 9).
4. **Line array → two ears**: the eight sources fade to two; a head grows around them;
   the pancake becomes the cone of confusion (picture 7 → 8).
5. **Dish → row of delays**: the parabola unbends into a straight line, path lengths
   becoming delay bars (picture 12).
6. **Ripple tank → aperture transform**: the source row is pulled down to the bottom edge
   and its brightness profile drawn; the field's far edge becomes the pattern above
   (picture 1 → 14).
7. **Two mics → many mics**: the cardioid pair of picture 10 gains elements one at a time,
   the hypercardioid's coefficients appearing; the hiss meter climbs with each order.

## 10. Endings

1. **Back to the corner.** Return to the opening skeptic: sound goes around corners and
   beams, and both are the same fact: an opening much smaller than λ spreads, a source
   much bigger than λ beams. The door is narrow for the bass, wide for the whistle.
2. **The ledger reassembled.** The column of results (ψ = kd sin θ; AF; λ/L; τ = d sin θ₀/c;
   D = peak/average; D ≤ N at λ/2; cardioid by subtraction; noise ∝ 1/kd) slides to centre
   and reads as one story: sum, size, steer, budget, ceiling, cost.
3. **The quiz answered.** The five false statements from the opening come back one at a
   time and each flips to its true version in a picture already seen.
4. **Your own head.** Pull back from the arrays to a listener's head in a café: two ears,
   a baffle, a brain resolving 10 µs; then turn the head and the cone of confusion swings
   away. "You already carry a two-element array; everything here is how to make it
   better."
5. **A null, not a beam.** End on the quiet spot: pointing silence at a noise is often
   easier than pointing a beam at a voice, because nulls are sharp where beams are broad.
   (A cardioid's null is a single direction; its main lobe is half the world.)
6. **The playful close.** The game from the opening: the delay dial in the viewer's hands,
   the friend walking around, the beam following them, side lobes sparkling.

## 11. For the headphones

1. **The obvious earcup-to-earcup array points the wrong way.** Two mics, one on each
   earcup, form a line along the ear-to-ear axis; its broadside beam is the disk through
   front, back, up and down (picture 7/8). It can separate left from right but never front
   from back. Front-back selection needs mics spaced front to back, on each earcup.
2. **Front-back on an earcup is a few centimetres: that is differential territory.** With
   about 2-4 cm spacing, speech (300 Hz-4 kHz) has kd well below 1 over most of the band,
   so the earcup pair works as a delay-and-subtract cardioid or hypercardioid (D up to 4,
   6 dB), and pays the noise cost below roughly 500 Hz (about −9 dB at 500 Hz with 2 cm,
   worse below). Choose quiet MEMS mics, and give up some directivity in the bass.
3. **Use both cups.** Four mics (two per earcup) span about 18 cm left-right and a few cm
   front-back: at λ/2 = 9 cm, i.e. about 1.9 kHz, the ear-to-ear spacing is half a
   wavelength and Γ is near identity, so that pair gives honest delay-and-sum gain above
   ~2 kHz, while each cup's differential pair carries the low band.
4. **The head is part of the array.** It shades high frequencies (large ILD), so the
   steering vectors are not free-field delays; measure them (HRTFs, or an in-situ
   calibration with a speaker walked around the head) and use them in the Rayleigh-quotient
   beamformer (MVDR / superdirective with a measured Γ).
5. **Keep the cues.** A mono beamformer output in both ears destroys where the voice seems
   to be; binaural beamformers keep the target's ITD/ILD (e.g. mix the beam into each ear
   with that ear's own HRTF).
6. **Steer by head pose or gaze.** Since steering is just delay, an IMU (head direction) or
   a tap could pick the direction; the target "across the table" is roughly broadside to
   the face, which is endfire for each earcup pair.
7. **Budget the expectation.** Realistic directional hearing aids gain a few dB of SNR in
   a diffuse café (check the typical figure before claiming it); the D ≤ N ceiling and the
   noise cost of superdirectivity say why more needs either a bigger aperture (a headband
   or glasses-arm array several centimetres to decimetres long) or adaptive nulling of
   specific noisy sources rather than a fixed beam.
