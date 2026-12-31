# Round 1, phasor expert (craft): directivity

Lens: what phasor already draws beautifully that bears on directivity, how to use each piece
in a way the viewer would not expect, and what is missing. Quantity, no judging. Numbers
marked (checked) were computed here with NumPy (c = 343 m/s).

Conventions used below: `ac.Directivity` takes metres and Hz (c = 343 inside `ac_math`);
`ac.PhasedArray` takes `spacing` in wavelengths and `speed`/`frequency` in world units, so a
scene that shows both must convert (Directivity `spacing = s * 343 / frequency`). The wave
fields are 2D slices with 1/sqrt(r) spreading (a line source seen end-on); say so once or
keep to the far-field patterns where it does not matter.

---

## 1. Opening questions

1. Why does a voice sound duller from behind the speaker's head, but a bass drum sounds the
   same from every side of the stage?
2. A loudspeaker is a circle that moves back and forth. Why does it throw a beam at 5 kHz
   and not at 100 Hz? (Predict: which is wider, the 100 Hz beam or the 5 kHz one?)
3. Eight speakers in a row, all playing the same tone. Where is it loudest? Where is it
   silent? (Viewer predicts before the `ac.Interference` field lights up.)
4. Can you point a beam of sound without moving anything, only by waiting a little before
   each speaker plays?
5. If one speaker gets louder in front, where did that sound come from? (Energy: a beam
   borrows from other directions.)
6. How narrow can a beam be if the array must fit on your head?
7. Two cheap omni microphones, one centimetre apart: can they ignore the person behind you?
8. Your ears are two microphones 18 cm apart with a head in between. How do you know a sound
   came from the left?
9. A microphone that listens in one direction and a speaker that shouts in one direction:
   are those the same pattern? (Reciprocity; predict yes or no.)
10. Is there a limit? Could a tiny array be as directional as a stadium array, if we were
    clever enough?
11. Why do the nulls of a beam land in exactly those angles, and why are there N - 1 of them?
12. A supersonic jet leaves a cone of sound. Is a sonic boom a beam? (The Mach cone is a
    line array steered by its own motion.)

## 2. Destinations (what the viewer understands or feels at the end)

1. A pattern is a sum of arrows: every direction asks "how far behind is each element's
   wave?", turns each element's arrow by that, and adds them. Loud = the arrows line up;
   silent = they close into a polygon.
2. Size against wavelength is everything: a beam is about lambda/L radians wide; the same
   object is a point at 100 Hz and a searchlight at 10 kHz.
3. Steering is a delay per element: tilt the arrows' starting phases and the "line up"
   direction moves; there is nothing to rotate.
4. The nulls are the N-th roots of unity: the array's pattern is the polynomial
   1 + z + ... + z^(N-1) walked along an arc of the unit circle; spacing decides how much of
   the circle you see (half a wavelength: the whole circle once; more: twice, grating
   lobes = aliasing in space).
5. Directivity is peak over average, D = 4 pi I_max / integral I dOmega; for N elements half
   a wavelength apart it is exactly N (checked: 8.0 for N = 8), and about 2L/lambda for a
   broadside line, 4L/lambda endfire (checked: N = 8 at lambda/4, D = 8 endfire, 4.16
   broadside).
6. Superdirectivity is possible and expensive: small arrays can beat the size rule only by
   subtracting big nearly equal signals, which amplifies the microphones' own hiss; the
   viewer feels the cost as hiss rising in the sound bed.
7. Listening is the same sum run backwards: a mic array is a speaker array in reverse, so
   every picture of the video also tells you where your headphones would hear.
8. The head is already a directional array: two mics, a baffle, 0.66 ms of time difference
   at most (checked, Woodworth, a = 8.75 cm), and a level difference that grows with
   frequency once ka > 1 (about 620 Hz, checked).

## 3. Central pictures (frame, motion, what it proves)

**P1. The lit field of N sources, with the polar curve rising out of it.**
- Frame: `ac.Interference` (or `ac.PhasedArray`, `count=8`, `spacing=0.5`) fills the whole
  16 x 9 frame on midnight black, `look="prism"`: crests warm, troughs cool, dark spokes
  where the waves cancel, the eight sources as pulsing beacons on the left edge or centre.
- Motion: `time=expr("t")` runs the waves outward; then `blend` morphs to 1 (the
  time-averaged intensity), the ripples freeze and only the spokes and lobes remain; then an
  `ac.Directivity` with the same N and spacing is `reveal`ed centred on the array, its lobes
  lying exactly over the bright spokes, the dark spokes on its nulls.
- Proves: the polar pattern is not a separate drawing, it is what the field does far away;
  the nulls are places where waves cancel in space.

**P2. The phasor chain for one direction (the engine of the whole video).**
- Frame: a large complex plane in the right two thirds; N arrows tip to tail, each the
  contribution of one element, coloured by element index along the spectrum; the field from
  P1 dimmed to 30 % on the left with a single probe ray from the array.
- Motion: a probe angle theta sweeps (a `Value` "theta" tweened by `sweep`); each arrow
  turns by psi = k d sin(theta) more than the one before; the chain curls from a straight
  line (broadside, length N) into a closed polygon (a null) and back to a smaller loop (a
  sidelobe); a `Tracer` on the polar curve marks the current theta and the tip-to-origin
  length is drawn as the radius of the polar curve.
- Proves: |sum of arrows| is the pattern; the main lobe is "all arrows agree", a null is "the
  arrows close a regular N-gon", which happens first when N psi = 2 pi, so the beam is
  about lambda/(N d) wide.
- phasor: no shipped chain object; a scene-local composite (`build(state)`, ADR 0005) of
  `linalg.Arrow` parts reading `state["theta"]`; or `Line` through the partial sums. Listed
  under "lacks".

**P3. The unit circle and its roots of unity (the Schelkunoff picture), in prism domain
coloring.**
- Frame: `cx.DomainColoring(function="(z**8 - 1)/(z - 1)")` fills the frame with the
  prism look (`radius` > 0: the 7 zeros glow on the unit circle; `lines` rings each time
  |f| doubles); a bright arc of the unit circle drawn as a glowing `Line` marks the
  "visible region" psi in [-kd, kd].
- Motion: a probe point walks the arc as theta goes from -90 to 90 degrees; the arc's length
  grows as spacing grows (`morph` of a `Value` d): at d = lambda/2 it closes to the full
  circle; past that it wraps round a second time and the probe passes z = 1 twice (a
  grating lobe); steering: `function="((a*z)**8 - 1)/(a*z - 1)"` with `a` animated round the
  circle slides the zeros round while the arc stays put, so the bright z = 1 moves inside
  the arc to a new angle.
- Proves: the pattern is a polynomial on the circle; its nulls are roots of unity; spacing is
  how much circle you visit; steering is a rotation of the circle; grating lobes are aliasing.
- Surprise: the brightness away from the circle shows how large the polynomial is where no
  real direction lives; with superdirective weights (zeros crowded into the visible arc),
  the plane off the arc blazes, a picture of the energy stored near the array.

**P4. Size against wavelength: one aperture, frequency swept.**
- Frame: `ac.Directivity(kind="piston", radius=0.1)` large and centred, the unit-gain guide
  as a faint ring; behind it `ac.Interference` with 32-64 sources packed across a 20 cm
  segment (a piston drawn as many points), filling the frame.
- Motion: `sweep("piston.frequency", ...)` from 100 Hz to 10 kHz on a log easing; the polar
  curve shrinks from a circle (ka = 0.18) to a pencil beam with side lobes (ka = 18); the
  field's wavelength shortens behind it in step; a `Counter` shows ka and lambda in cm.
- Proves: what matters is ka (or L/lambda); first null at sin theta = 3.83/ka (checked:
  10 cm radius at 5 kHz, ka = 9.16, null at 24.7 degrees).

**P5. Steering: delays become a tilted wavefront.**
- Frame: `ac.PhasedArray(count=8, spacing=0.5, ray=True)` full frame, array vertical on the
  left third; above each beacon a small clock hand (a `filt.PhasorField` with
  `layout="line"` seated beside the beacons) shows each element's phase.
- Motion: `morph("array.steer", 40)`; the phase hands fan out evenly, the wavefronts tilt,
  the beam ray swings; then `semantics.beamwidth_deg` read into a `Counter` that grows as
  1/cos(steer) toward endfire.
- Proves: a linear phase ramp across the array is a tilted wavefront; steering widens the
  beam because the array looks shorter from the side (projection).

**P6. The beam map: angle against frequency as one heat map.**
- Frame: a full-frame heat map, horizontal axis angle -90..90, vertical axis log frequency
  100 Hz..10 kHz, brightness |AF|^2 in dB in the prism wheel; the main lobe a bright funnel
  narrowing upward, side lobes as fringes, grating lobes appearing above the frequency where
  d = lambda/2 like twin funnels entering from the sides.
- Motion: a horizontal playhead line rises with frequency; at each height the row lifts out
  and curls into the polar curve (`ac.Directivity` at that frequency) at the side.
- Proves: one picture shows every polar plot at once; the funnel's width ~ lambda/L is the
  1/f law; the frequency where grating lobes enter is c / (2 d) (for 18 cm earcups: 953 Hz,
  checked).
- phasor: no generic grid heat map object; `heat_shade` kernel takes `grid=`, so a
  scene-local type with `ctx.field` would do it (lacks).

**P7. Two omni mics become a cardioid (delay and subtract).**
- Frame: `ac.Interference(sources=((-0.05,0),(0.05,0)), amplitudes=(1,-1), phases=(0, delay))`
  full frame (shown as a transmit pair; reciprocity makes it the receive pattern), with an
  `ac.Directivity(kind="cardioid")` overlaid and a small phasor pair (two arrows, one
  subtracted) at the right.
- Motion: the internal delay (phase of source 2) morphs from 0 (figure-eight: two lobes,
  dark line across) to d/c (cardioid: the back null swings shut) to beyond (hypercardioid);
  the polar curve follows; D in a `Counter`: 3, 3, 3.73, 4 (figure-8, cardioid,
  supercardioid, hypercardioid; checked).
- Proves: a null is something you place, by choosing a delay; a first-order mic can reach
  D = 4 at most, whatever its size.

**P8. The supersonic jet is a steered array (`ac.Doppler`).**
- Frame: `ac.Doppler(speed=1.6)` full frame, the Mach cone's lines glowing, rings fading
  with age; over it, ghost beacons left behind along the path at equal spacing.
- Motion: `time=expr("t")`; the beacons that the jet "left behind" are revealed as an array
  whose delay per element is d / v; a `PhasedArray` ray at the angle cos(theta) = c/v lies
  along the cone's normal; speed morphs down toward Mach 1 and the angle closes; below
  Mach 1 no real angle exists (the beam would be in the invisible region).
- Proves: a delay per element of tau means a beam where c tau = d cos(theta); when the
  delay is too short, no direction can satisfy it (the invisible region, seen in P3).

**P9. Zoom out from near to far: the pattern is born at a distance.**
- Frame: `ac.Interference` of a 1 m line of 32 sources at 3.4 kHz (L = 10 lambda), the
  camera close to the array so the near field (busy, cross-hatched) fills the frame.
- Motion: `morph("camera.height", ..., ease log)` a 50x zoom out; the chaos resolves into
  clean straight spokes radiating from one point; the `ac.Directivity` fades in where the
  spokes become straight; a faint circle at the Fraunhofer distance 2 L^2 / lambda
  (here about 20 m) marks where the polar curve becomes true.
- Proves: "far field" has a distance, and it grows as L^2/lambda; the polar curve is a
  far-field statement.

**P10. The energy budget: a balloon in 3D.**
- Frame: orbit camera; `geo.ParametricSurface` of the 3D pattern (fx = r(u,v) sin u cos v,
  etc., `color_by="radius"`) for a line array: a doughnut (broadside) or a cigar
  (endfire), inside a faint sphere whose volume equals the pattern's average (`opacity`
  0.2, `surface: glass`).
- Motion: N grows 1, 2, 4, 8; the balloon squeezes into a disc, the average sphere shrinks
  and the peak grows; a `Counter` D = peak/average reads 1, 2, 4, 8.
- Proves: you cannot make sound; you can only move it between directions. D is peak over
  average over the whole sphere, not over the plane we drew so far.

**P11. The hiss price of superdirectivity.**
- Frame: P2's phasor chain, but with two elements very close (kd = 0.09) and weights +1, -1.
- Motion: the two arrows nearly cancel for every direction; the resultant is tiny; a gain
  slider rescales it to unit length on axis, and the microphones' own noise (a fuzz cloud
  round each arrow tip, `cloud.PointCloud` of `points` with `twinkle`) is rescaled with it
  and swells to fill the frame.
- Proves: on-axis difference is 2 sin(kd) (checked: 1 cm, 500 Hz: -14.8 dB; 250 Hz:
  -20.8 dB), so equalising it boosts the uncorrelated mic noise by that plus 3 dB.

**P12. The head as a baffle: ITD on a clock.**
- Frame: a circle (the head, glass) with two beacons at the ears; `ac.Interference` with one
  source far away (at x = -40, off frame) so a near-plane wave sweeps across; two small
  phasor hands at the ears.
- Motion: the far source moves round the head (tween `sources`); the two hands drift apart
  by omega * ITD; a `Counter` shows ITD in microseconds, max about 656 us.
- Proves: a direction is a time difference; the brain is doing two-element beamforming.
- phasor lacks scattering off the head (the shadow); see "lacks".

## 4. Ways of seeing each insight

- **"Pattern = sum of arrows"**: (a) the chain of P2; (b) the field of P1 averaged;
  (c) the polynomial on the circle of P3; (d) a dot product of a steering vector with the
  weights (`linalg.Matrix` of the weight row beside a column of e^(i n psi)); (e) a sound:
  a listener walking round the array hears the tone swell and vanish (cue `pan` and gain
  following the polar curve).
- **"Beam ~ lambda / L"**: (a) P4 frequency sweep; (b) P6 funnel; (c) P2: the first null
  is the first closed polygon, N psi = 2 pi; (d) Fourier: the far pattern is the transform
  of the aperture (`fourier.Spectrum` of a box aperture = a sinc; callback to their Fourier
  course, a wide box has a narrow transform).
- **"Steering is delay"**: (a) P5 phase hands; (b) P3 rotation of the circle; (c) a
  time-domain view: eight clicks (`s.cue` "tick" per element, staggered by tau) arriving
  together only in one direction; (d) P8 the jet.
- **"Grating lobes = aliasing"**: (a) P3 wrapping twice; (b) `fourier.Aliasing` with space
  samples (the elements) and the wave's spatial frequency, the wagon wheel turning
  backwards = the beam appearing on the wrong side; (c) P6 twin funnels entering above
  c / 2d.
- **"Directivity is peak over average"**: (a) P10 balloon and sphere; (b) pouring a fixed
  amount of light into lobes: the polar curve's area held constant while N grows
  (in 2D, for intuition, flagged as 2D); (c) a ledger of D numbers: omni 1, dipole 3,
  cardioid 3, hypercardioid 4, 8 at lambda/2 = 8.
- **"Superdirectivity costs noise"**: (a) P11; (b) P3's plane blazing off the arc;
  (c) heard: hiss in the sound bed rising as d shrinks.
- **"Reciprocity"**: (a) P1 run with `time` reversed (`expr("-t")`): the rings converge on
  the array, the same spokes now say where it listens; (b) the same `Directivity` curve
  relabelled from "speaker" to "mic" without changing a pixel.

## 5. The math

1. Phase delay over a path: a wave of wavenumber k = 2 pi / lambda arriving dr later is
   turned by k dr; for elements d apart toward angle theta, dr = d sin theta, so
   psi = k d sin theta (on screen with P2, the extra path drawn as a projection).
2. The sum: AF(theta) = sum_{n=0}^{N-1} e^(i n psi), a geometric series (callback: the
   integrating-factor course knew e^(rt); the series is the one they summed in Fourier).
3. Closed form: AF = (e^(i N psi) - 1)/(e^(i psi) - 1), magnitude
   |sin(N psi / 2) / sin(psi / 2)|; normalised by N. Each line paired with P2: the chain's
   endpoints and the circle it is inscribed in (the chain is a polygon inscribed in a circle
   of radius 1 / (2 sin(psi/2))).
4. Nulls: N psi = 2 pi m, m = 1..N-1; first null sin theta = lambda/(N d) (8 elements at
   lambda/2: 14.5 degrees). Half-power width about 0.886 lambda/(N d) rad (checked:
   12.8 degrees for N = 8, d = lambda/2, numeric). First sidelobe -12.8 dB at N = 8,
   tending to -13.26 dB (checked).
5. Steering: weights e^(-i n psi_0) shift psi -> psi - psi_0, beam at sin theta = sin theta_0;
   in time, delay tau_n = n d sin theta_0 / c (callback: the shift theorem, a delay is a
   phase ramp in frequency).
6. Polynomial view: AF(z) = 1 + z + ... + z^(N-1), z = e^(i psi); visible region |psi| <= kd;
   d = lambda/2 makes kd = pi, the whole circle.
7. Continuous limit: the piston / line source integral -> sinc (line), 2 J1(ka sin theta)/
   (ka sin theta) (piston); first null 3.83 / ka. Say the Bessel function is "the circle's
   version of sinc" and leave its theory out.
8. D = 4 pi I_max / integral I dOmega; worked: omni 1; dipole (cos theta) 3; cardioid
   (1 + cos theta)/2 3; hypercardioid 4; line of N at lambda/2: N.
9. Differential pair: p_1 - p_2 e^(-i omega T) = e^(...) * 2i sin(omega (T + d cos theta / c)/2);
   small kd: proportional to omega (d cos theta / c + T): a cardioid when T = d/c; the
   omega factor is the 6 dB per octave roll-off that makes the noise cost.
10. Superdirective endfire limit N^2 as d -> 0 (Uzkov), versus N for lambda/2; the white
    noise gain |w^H a|^2 / (w^H w) as the price (linear algebra: a Rayleigh quotient;
    maximum directivity is a generalised eigenvector).
11. Far field: Fraunhofer distance 2 L^2 / lambda; 1/r spreading: intensity on a sphere
    falls as 1/r^2, pressure as 1/r, 6 dB per doubling.
12. ITD (Woodworth): (a/c)(theta + sin theta); max 0.66 ms for a = 8.75 cm (checked).

## 6. Cases to test it on

- Two sources lambda/2 apart (broadside pair: figure-eight with a null along the axis),
  lambda apart (grating lobes along the axis), lambda/4 with 90-degree phase (endfire
  cardioid-like); all one `ac.Interference` with `sources` tweened apart.
- N = 2, 4, 8, 16 at lambda/2: the chain polygons are a line segment, square, octagon...
- A loudspeaker cone (10 cm radius) at 100 Hz, 1 kHz, 5 kHz: ka = 0.18, 1.83, 9.16.
- A human voice (mouth ~ 2.5 cm aperture) at 300 Hz and 6 kHz: why "s" sounds die behind
  the head.
- A headband of 8 mics over 30 cm vs two earcups 18 cm apart vs a 2 cm pair in one earcup.
- A ring array (`PhasedArray(layout="ring")`): the beam steers 360 degrees with no
  front/back mirror; the headband case.
- A random sparse array (16 elements scattered over 1 m): narrow beam, raised sidelobe
  floor (combinatorics/probabilist hook).
- Supersonic jet (Mach 1.6): steered line array in `ac.Doppler`.
- Lighthouse vs candle; a radio telescope; the ear trumpet (a horn as a big aperture).

## 7. Connections (mathematics and the world)

- Fourier: the far field is the Fourier transform of the aperture; uncertainty principle
  (narrow aperture, wide beam); the Dirichlet kernel of partial Fourier sums is the array
  factor (callback: Gibbs, `fourier.PartialSum`).
- Linear algebra: beamforming is a dot product w^H a(theta); MVDR as a constrained least
  squares; superdirective weights as a generalised eigenvector (Rayleigh quotient).
- FIR filters: an array is an FIR filter in space; `filt.PoleZero(kind="custom", zeros=...)`
  shows the same roots of unity; `filt.FrequencyResponse` of the moving-average filter is
  the beam pattern vs psi.
- Sampling and aliasing: spacing above lambda/2 = sampling below Nyquist (`fourier.Aliasing`).
- Optics: single-slit and grating diffraction; the Airy disk is the piston pattern
  (2 J1(x)/x), so telescope resolution 1.22 lambda/D is the same law.
- Antennas and radar: phased arrays, 5G beamforming; sonar; ultrasound imaging.
- Supersonic flight: Mach cone (P8).
- Animals: bats' and dolphins' beams; owls' asymmetric ears; the human pinna.
- Hearing aids with two mics per side (directional mode is a differential pair).

## 8. Things that can be heard

- A listener circling a speaker array: one tone through the mix whose gain follows the
  polar curve (a sequence of `s.cue("tone", gain=..., pan=...)` on markers, or a WAV the
  script synthesises with NumPy and cues once): loud lobes, silent nulls.
- Two talkers (the owner's own voice takes or synthetic vowels) from different directions:
  omni mix, then the beamformer's output (computed in the scene script with delay-and-sum,
  written with `soundfile`, cued as a file): one talker steps forward.
- Steering by ear: eight staggered clicks (built-in `tick` cues offset by tau) that fuse into
  one sharp click only when the delays match the direction.
- The cost of superdirectivity: the same beamformed talker with mic hiss added before the
  differential stage; hiss rises as the spacing shrinks (bed level stepped).
- Frequency dependence: pink noise from 60 degrees off axis through an 8-element beam:
  lows come through, highs vanish (it sounds muffled); a `fourier.Spectrogram(wav=...)` of
  the output shows the beam map's row.
- ITD: a click panned only by delay (0 to 0.66 ms between channels) moves across the head
  on headphones (written stereo WAV); then only by level; the viewer hears both cues.
- A sonic-boom-style "crack" when the Doppler source crosses Mach 1 (`whoosh` then `pop`).

## 9. Transitions (no hard cuts)

- P1 field `blend` -> intensity -> polar curve rises out of it -> field fades: the
  polar curve stays and becomes the object of the next stretch.
- P2 chain's probe angle locked to the P3 probe point: the chain's sum and the probe on the
  unit circle are the same complex number; the camera slides from the chain to the circle.
- P4 piston's polar curve shrinks to a pencil; the camera follows the pencil out into P9's
  zoom.
- P5 beam ray swings toward endfire until it lies along the array; the array becomes the
  jet's path in P8.
- P6's row lifts out and curls into a polar curve (the heat-map row becomes the curve).
- P10 balloon flattens onto the plane (camera from orbit to top-down) and becomes the 2D
  polar curve again.
- The ring array's beacons slide onto a headband circle (P12's head) for the ending.

## 10. Endings

- The ledger reassembled: psi = k d sin theta; AF = sin(N psi/2)/(N sin(psi/2)); beam
  ~ lambda/L; D = N; superdirective N^2 with the hiss price; each with its picture as a
  thumbnail-sized glow.
- The head with a ring of 8 beacons on a headband; the field of P1 behind it steering to
  where the viewer looks; the polar curve turning with the head; silence, then the
  beamformed talker steps forward in the sound.
- Back to the opening question: the voice behind the head; now the viewer sees the mouth as
  a small piston and the head as a baffle, and says why "s" sounds die first.
- The full beam map (P6) as the last picture: every frequency, every angle, one funnel;
  the camera pulls out until it is a small glowing cone.

## 11. For the headphones

- Earcups 18 cm apart as a broadside pair: grating lobes above 953 Hz (checked), so the pair
  alone cannot make one beam across speech; it is better as two endfire pairs (one per cup,
  front and back mic, 1-2 cm apart: a cardioid per side, D up to 4).
- A headband ring of 8 mics (`PhasedArray(layout="ring")`): steer by delays, no front/back
  ambiguity; check spacing against lambda/2 at the highest frequency you care about
  (2 cm for 8.6 kHz).
- Endfire beats broadside for the same length (D about 4L/lambda vs 2L/lambda): orient the
  array along the look direction if the band allows.
- Superdirective at low frequency costs SNR by about 2 sin(kd) (1 cm pair: -21 dB at 250 Hz,
  -15 dB at 500 Hz, -9 dB at 1 kHz; checked), so low-cut the beamformer or widen the spacing
  for lows (nested arrays: wide pairs for low bands, close pairs for high).
- Keep the head's own cues: render the beam output binaurally (or beam per ear and keep the
  ITD/ILD), or the wearer hears a mono beam with no sense of where it is.
- Prototype in phasor: the scene script's delay-and-sum on real recordings feeds a
  `fourier.Spectrogram(wav=)` and the sound bed; the same code can become the device's
  reference model.

## 12. What phasor has / lacks

### Has (exact names and params)

- `ac.Directivity(kind="array"|"piston"|"cardioid", elements, spacing (m), radius (m),
  frequency (Hz), steer (deg from +x), pos, size)`: glowing polar curve of normalised
  pressure magnitude, unit-gain guide ring, brightness by sqrt(gain) so side lobes are
  fainter; `steer`, `frequency`, `elements`, `spacing` all tween (`sweep`, `morph`).
  Semantics: kind, steer, peak_gain, elements/spacing/frequency. Math in
  `ac_math.array_directivity`, `piston_directivity` (2 J1(x)/x, back half zero),
  `cardioid_directivity`.
- `ac.Interference(sources, frequency, speed, time, phases (deg), amplitudes (signed),
  onsets, mode="field"|"intensity", blend, pos, size, gain, hue_cycles, isolines, fade,
  ambient, contrast)`: per-pixel field of up to 64 point sources (`wave_field` kernel),
  prism heat map, beacons pulsing with their own phase; `sources` tween (slide fringes),
  `onsets` switch sources on one by one with rings, `blend` freezes the waves to intensity.
- `ac.PhasedArray(count<=64, spacing (wavelengths), steer, center, layout="line"|"ring",
  axis, ray, amplitudes, onsets, ...)`: same field with steering phases and a beam ray;
  semantics `beam_direction_deg`, `phases_deg`, `beamwidth_deg`.
- `ac.Doppler(speed (Mach), frequency, time, pos, size)`: rings, Mach cone, hue by heard
  frequency; semantics `frequency_ahead/behind`, cone half-angle.
- `cx.DomainColoring(function, a, radius, lines, ambient)` in the prism look: the array
  polynomial on the z plane, zeros glowing; animate `a` to rotate/steer.
- `filt.PoleZero(kind="custom", zeros, probe)`, `filt.FrequencyResponse(plot, scale="db",
  reveal)`, `filt.transfer_plane`: the array as an FIR filter, probe round the circle.
- `filt.PhasorField(poles, residues, tick, layout="line"|"spiral"|"grid", order, scale,
  decay, rings)`: rotating hands, hue by angle, exact blur; usable as per-element phase
  clocks.
- `fourier.Aliasing(frequencies, fs, wheel, spectrum)`: spatial aliasing analogue;
  `fourier.Spectrum`, `fourier.PartialSum` (Dirichlet / Gibbs), `fourier.Spectrogram(wav=,
  playhead=)` for beamformer output; `fourier.Winding` (centroid = DFT/N: the
  "sum of arrows, divided by N" idea in another costume).
- `linalg.Arrow(start, end)` (features `tip`), `linalg.Matrix` (live entries) for weights
  and steering vectors.
- `geo.ParametricSurface(fx, fy, fz, u_range, v_range, color_by="radius")` and orbit camera
  for 3D balloons; `geo.ParametricCurve` for any polar formula (fx = r(t) cos t).
- `Equation`, `Counter(value=expr(...))`, `Tracer`, `Value`, verbs `sweep` (with readout),
  `morph`, `transform`, `write`, `focus_pull`, `dim_others`; camera `height` morphs by
  factors (log zoom).
- Sound: `s.bed(path, start, end, gain, fade)`, `s.cue(at, "tone"|"tick"|"chime"|"whoosh"|
  "pop"|"swell"|file, gain, pan, midi, dur, voice)`; any WAV the script writes with
  `soundfile`; `Engine.sound_report()`; owner's own voice takes.
- `cloud.PointCloud(source="points", points, twinkle)` for noise fuzz; `Image(path,
  preset="luminous")` as a last resort for a precomputed picture.
- Scene-local types and composites (ADR 0005: `Params` + `draw`, or `build(state)`), so
  anything below can be built inside the scene's folder first.

### Lacks (and the closest substitute)

1. **`ac.PhasorChain`**: arrows tip to tail for a direction theta, with the resultant, the
   inscribing circle, hue by element, tracking a `theta` param; semantics = |AF|. Substitute:
   scene-local composite of `linalg.Arrow`s.
2. **Weights on `ac.Directivity`**: per-element amplitudes and phases (tapers, differential
   pairs, superdirective sets), arbitrary element positions, an element pattern multiplied
   in; plus `scale="db"` with a floor and dB rings. Today it is uniform weights, linear
   magnitude, three fixed kinds. Substitute: `geo.ParametricCurve` with a formula.
3. **First-order family**: `kind="first_order"` with `a` (omni share) to morph figure-8 ->
   hypercardioid -> supercardioid -> cardioid -> omni, reporting D.
4. **Directivity factor in semantics**: D and DI (dB), half-power beamwidth, sidelobe
   level, null angles, for every kind (2D curve but 3D D, stated).
5. **Beam map heat map** (angle x frequency): no generic grid heat map object (only the
   `heat_shade` kernel with `grid=`). Substitute: scene-local `ctx.field` type.
6. **3D balloon object** (`ac.Balloon`) with the average-intensity sphere drawn inside, and
   the 2D polar slice it came from.
7. **Plane wave / far source receive field**: an incident plane wave arriving at an array,
   and the array's summed output as a trace (receive mode). Substitute: a source far off
   frame in `ac.Interference`.
8. **Wideband / pulse fields**: a click (not a tone) from each element with delays, showing
   delay-and-sum in time; `onsets` only switch continuous tones on.
9. **Scattering by a head** (a rigid sphere or circle): the shadow and creeping wave behind
   it, ILD rising with frequency; no object (FDTD `PressureSlice` is a room only).
10. **Binaural rendering / HRTF** in the sound bed: `pan` is level only; ITD needs a
    script-written stereo WAV.
11. **Mic self-noise model**: white noise gain / noise amplification readout for a weight
    set.
12. **Visible-region arc** on the unit circle as a first-class object (draw the arc |psi| <=
    kd, the probe, wrap count) to pair with `cx.DomainColoring`.
13. **Units bridge**: `PhasedArray.spacing` in wavelengths vs `Directivity.spacing` in
    metres; a shared convention (or `spacing_wavelengths` on Directivity) would stop scenes
    converting by hand.
