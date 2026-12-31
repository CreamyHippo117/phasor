# Round 1: the hearing / headphone engineer

Lens: how does a listener, or a microphone array, hear in a beam? What does it cost, how
small can it be, and what does the head already do for free?

Numbers below use c = 343 m/s, so λ = 1.14 m at 300 Hz, 34.3 cm at 1 kHz, 8.6 cm at
4 kHz; k = 2πf/c = 18.3 rad/m at 1 kHz. Head radius a ≈ 8.75–9 cm (diameter ~18 cm).
Values computed for this file are marked (computed); values from the literature that I
could not re-derive here are marked (approx., check).

---

## 1. Opening questions

1. At a loud party you follow one voice and ignore twenty. A phone's microphone cannot.
   What does your head do that one microphone can't, and could a pair of microphones do it?
2. Two tiny microphones, 1 cm apart, each hears equally from every direction. Can the pair
   tell front from back? (Yes: subtract, with a delay. The viewer predicts "no".)
3. Add the two signals: nothing happens. Subtract them: a direction appears. Why does
   minus do what plus cannot?
4. Why does every hearing aid have two little holes on top, about a centimetre apart?
5. A loudspeaker array throws a beam. Wire the same array to record: does it listen in the
   same beam? (Reciprocity.)
6. How big must a microphone array be to hear in a 10° beam at 1 kHz? (About two metres:
   λ/L ≈ 0.17 rad needs L ≈ 2 m.) And yet hearing aids claim a few dB from 1 cm. Which is
   true?
7. Can you aim a microphone without moving it?
8. Can you make a beam narrower than the array's size allows? If so, who pays, and in what
   currency? (Hiss.)
9. You turn your head toward a voice to hear it better. How many decibels does that turn
   buy, and from what?
10. Sound takes 0.66 ms to go round your head (computed, Woodworth). You notice a shift of
    about 10 µs, a path difference of 3.4 mm. How?
11. Can you point a deaf spot at a vacuum cleaner and keep the voice?
12. Where does the noise go when a beamformer "rejects" it? (Nowhere: it cancels in the
    sum; the energy is still in the room.)
13. A fly (Ormia ochracea) has ears half a millimetre apart and finds a cricket to within
    about 2°. How, if 0.5 mm is a 1.5 µs delay? (approx., check)
14. Why do earbud stems have two mics pointing at your mouth?
15. Your headphones block the world. Could they let back in only the part you look at?

---

## 2. Destinations (obvious first, then past it)

1. **Obvious:** a set of microphones, delayed and added, hears louder from one direction
   than others; the beam's width is about λ/L, so big arrays and high pitches beam, small
   arrays and low pitches don't.
2. **Reciprocity:** a sending pattern and a listening pattern are the same pattern. Every
   picture of a loudspeaker beam is also a picture of an ear.
3. **Subtraction makes direction:** two omni mics much closer than λ make a cardioid by
   delayed subtraction. The pair measures a derivative (the pressure gradient), and a
   derivative along an axis is a dot product with that axis: that is where cos θ comes from.
4. **There is a best mix, and a ceiling:** of all first-order patterns α + (1−α) cos θ the
   hypercardioid (α = 1/4) is the most directive, D = 4 (6.0 dB). N mics squeezed together
   can reach at most N²; a body of radius a at wavenumber k can reach about (ka + 1)².
   Directivity is bounded by size in wavelengths.
5. **The bill for small and directive is noise:** a differential pair's signal falls
   6 dB per octave toward the bass; its own hiss does not. Superdirectivity is an
   ill-conditioned matrix: the weights that maximise D are Γ⁻¹d, and Γ (the diffuse-noise
   coherence matrix) is nearly singular when the mics are close. Max directivity and
   noise robustness are two ends of one dial (diagonal loading).
6. **The best beam is an eigenvector:** maximising directivity is a generalized Rayleigh
   quotient, the same problem as principal axes in linear algebra.
7. **The head is already an array:** two ears 18 cm apart, a rigid sphere between them,
   two pinnae. ITD at low frequency, ILD at high frequency, spectral cues for up/down; the
   brain is a beamformer whose cues the device must not destroy.
8. **Nulls are cheaper than beams:** with N mics you can place N−1 exact nulls; steering a
   null onto one loud interferer can buy 20 dB+ against it where the beam only buys 6 dB
   against everything. Adaptive beamformers (MVDR) find it by minimising output power.
9. **Directivity is distance:** in a room, a directivity factor D lets you stand √D times
   farther away for the same direct-to-reverberant balance. A hypercardioid doubles the
   distance at which a voice is clear.
10. **Feel:** the viewer leaves knowing that "listening toward" is a sum of rotating arrows,
    and that their own head does it.

---

## 3. Central pictures

Each: how it fills the frame / how it moves / what it proves.

**P1. Two dots, two arrows, one difference.**
Frame: left two thirds, a plane wave (bright wavefronts, glowing) sweeping across two
small dots 1 cm apart; above each dot its phasor (the pressure it hears) turning. Right
third: an empty polar plot. Moves: the wave's arrival angle θ turns slowly round the full
circle; at each angle the difference phasor (dot A minus a delayed dot B) is drawn tip to
tail, and its length is plotted at angle θ, tracing a cardioid point by point. Proves:
two direction-blind sensors make a direction-sensitive pair; the rear null is exact
(arrows coincide and cancel) at every frequency; the front is not loud (the difference is
small: 2 sin(kd) ≈ 0.36 at 1 kHz for d = 1 cm, (computed)).

**P2. Plus versus minus.**
Frame: the same two dots, two polar plots side by side growing at the same time. Moves:
left plot is the sum, right is the difference; the wave turns once. The sum stays a
nearly perfect circle (two mics 1 cm apart add up to one louder omni), the difference
grows a figure-8. Proves: when d ≪ λ, adding gives nothing directional; all the
direction is in the difference. Prediction beat: "which one will point?"

**P3. The gradient mic is a dot product.**
Frame: the pressure field of a plane wave drawn as a glowing height surface (a frozen
ripple in 3D, tilted); a short rod (the mic pair) lies on it. Moves: the rod rotates in
place; the height difference between its ends is shown as a vertical bar, and the bar
traces cos θ on a ring around the rod. Then the wave's direction arrow and the rod's axis
arrow are drawn from one origin, and the projection of one onto the other is the same bar.
Proves: p(x + d) − p(x) ≈ d ∇p·u, and ∇p of a plane wave points along its travel, so the
pair hears cos θ: the figure-8 is literally a dot product.

**P4. The mix dial (omni → cardioid → hyper → figure-8).**
Frame: a large 3D balloon (the pattern as a surface of revolution) at the centre, glowing,
with a sphere of faint noise dots around it (diffuse noise arriving from everywhere); a
single slider α along the bottom; a number D at the edge. Moves: α runs from 1 to 0; the
balloon morphs from sphere to apple (cardioid) to the hypercardioid's small back lobe to
the figure-8's two equal lobes; dots inside the balloon light up (noise let in), and D
climbs 1 → 3 → 3.73 → 4 → back to 3. Proves: there is a single best first-order mix,
D_max = 4 at α = 1/4, and it has a back lobe (the best beam is not the one with no rear).

**P5. The noise cliff.**
Frame: a frequency axis 100 Hz – 8 kHz (log) filling the width; two curves: the
differential pair's response to a front voice (falling 6 dB per octave toward the bass)
and its self-noise (flat, a low fog). Moves: an equaliser lifts the voice curve flat; the
fog lifts with it and becomes a cliff on the left: +10 dB at 1 kHz, +16 dB at 500 Hz, +22
dB at 250 Hz for a cardioid at d = 12 mm (computed, relative to one omni). Then d is
dragged wider: the cliff drops, but the high-frequency end breaks into a comb (first
notch at kd = π: 14 kHz for 12 mm, 8.6 kHz for 2 cm). Proves: small spacing costs noise at
low frequency, wide spacing costs pattern at high frequency; spacing is a trade, not a
free choice.

**P6. Sliding tapes (delay-and-sum).**
Frame: N horizontal waveform strips (one per mic, N = 8) stacked, filling the frame, like
tape on a mixing desk; at the bottom, their sum. Moves: the strips slide by τ_n = n d
cos θ₀ / c; the voice's wiggles line up into a tall column and the sum grows N times; a
second source's wiggles stay staggered and the sum stays √N-ish (random walk of arrows).
Proves: coherent adds as N, incoherent as √N, so the array gains N in power SNR against
uncorrelated noise (10 log₁₀ N: 9 dB for 8 mics).

**P7. The mirror in time (reciprocity).**
Frame: a line array at the bottom of a wide field; a beam of wavefronts leaves it upward
at an angle, glowing. Moves: time stops and runs backwards: the wavefronts converge back
onto the array, and the same beam shape is now drawn as a listening lobe; a far source
moved around the arc reads out the same pattern on a meter. Proves: the receive pattern
equals the transmit pattern (Green's function symmetric, G(x, y) = G(y, x)).

**P8. The head in a plane wave.**
Frame: a top view, a big rigid circle (the head) in the middle of a plane-wave field,
colour = pressure amplitude; two small ears marked. Moves: frequency sweeps 200 Hz →
8 kHz. At 200 Hz the wave wraps round as if the head were not there; by 2 kHz a shadow
forms behind; by 6 kHz the shadow is deep and a bright spot (the Poisson / Arago-like
spot of a sphere) sits on the far side. A strip at the bottom plots ILD at the two ears
vs frequency: near 0 dB low, up to ~15–20 dB high (approx., check). Proves: the head is a
directional baffle whose directivity grows with ka; level cues are free above ~1.5 kHz,
absent below.

**P9. The Woodworth path (ITD).**
Frame: the same head, now a clean outline; a wavefront arriving from the side. Moves: the
wavefront reaches the near ear; a bright bead then travels the extra path: straight a sin θ
plus around the curve aθ, arriving at the far ear; a clock shows 0.66 ms at θ = 90°. Then
θ shrinks to 1° and the clock reads about 10 µs. Proves: ITD = (a/c)(θ + sin θ), and the
brain's resolution corresponds to a few millimetres of path.

**P10. The cone of confusion.**
Frame: 3D, the head with the interaural axis as a glowing rod; a translucent cone around
the axis. Moves: a source slides around the cone's rim (front, up, back, down) and the ITD
clock does not change; then the head turns 10° and the source on the cone splits into
"front" (ITD shrinks) or "back" (grows). Proves: two sensors on an axis cannot tell
directions on a cone apart; any broadside pair has the same blind cone; turning the head
(or a third sensor) breaks it.

**P11. The null sweeper.**
Frame: top view of a listener; a voice in front; a vacuum cleaner (a noisy red dot)
wandering around the back half; a polar pattern drawn around the listener (back-to-back
cardioids combined: C_F − β C_B). Moves: β adapts every few frames (a little level meter
pulled down by the adaptation); the null swings to follow the cleaner from 180° to 90°,
cos θ_null = (β − 1)/(β + 1). The cleaner goes quiet each time the null lands on it.
Proves: one extra mic buys one steerable null; minimising output power with the front
held fixed finds it on its own (MVDR in its smallest form).

**P12. The eigen-beam ellipse.**
Frame: a 2D plane of weight vectors (w₁, w₂) for a two-mic pair; the diffuse-noise
covariance Γ drawn as an ellipse (unit-noise level set), the steering vector d as an arrow.
Moves: spacing d shrinks from λ/2 to 1 cm; the ellipse flattens into a thin needle (its
eigenvalues for 12 mm at 1 kHz are 1.992 and 0.008 (computed)); the best weights w = Γ⁻¹d
swing to the needle's thin direction and grow long; a second ellipse (white sensor noise,
a circle, w·w) shows that long weights mean loud hiss. Proves: max directivity =
dᴴΓ⁻¹d is a generalized eigenproblem, and closeness makes Γ nearly singular, which is
exactly why superdirectivity is fragile.

**P13. The (ka + 1)² staircase.**
Frame: a glowing sphere the size of a head in the centre, spherical-harmonic patterns of
order 0, 1, 2, 3 floating around it like lanterns; below, a frequency axis with a staircase
D(f). Moves: frequency rises; each lantern lights up (becomes usable without huge noise)
when ka passes its order n; D steps 1 → 4 → 9 → 16 → 25. Numbers: a = 9 cm gives ka =
0.82 at 500 Hz, 1.65 at 1 kHz, 3.3 at 2 kHz, 6.6 at 4 kHz (computed), so roughly order 1,
1–2, 3, 6. Proves: how directive you can be is set by size in wavelengths, the same
counting as "how many modes fit"; low frequencies are hard for a head-sized device
whatever you do.

**P14. The grating lobe across the head.**
Frame: two mics, one on each earcup, 18 cm apart, drawn as a broadside pair (looking
forward); a polar plot. Moves: frequency sweeps 300 → 4000 Hz; at about 950 Hz (d = λ/2)
the pattern's side nulls reach endfire, and above it extra lobes sprout and multiply. A
talker at 60° flickers in and out as frequency changes. Proves: spacing above λ/2
aliases; the cross-head pair is a low-frequency tool only.

**P15. The critical-distance bubble.**
Frame: a room plan from above, softly reverberant (many faint mirror sources), a listener
and a talker. A bubble around the talker marks where direct sound equals reverberation.
Moves: start omni, r_c = 0.57 m for a 50 m³ room with T60 = 0.5 s (computed); switch to
hypercardioid and the bubble stretches to 1.14 m (√4 = 2×). Proves: DI is "how much
farther away you can stand"; directivity matters indoors because reverberation is
diffuse noise.

**P16. Party flashlight.**
Frame: overhead view of a crowded room as glowing dots (talkers), the listener's head in
the middle; the beam as a soft cone of light; an SNR number. Moves: the head turns; the
cone sweeps; the number rises when the target is inside. Then the cone narrows as more
mics switch on, then breaks into speckle (hiss) when narrowed past the noise bound.
Proves: a beam turns a cocktail party into a quieter one by about the DI in dB, and
narrowing has a floor.

**P17. Ormia's seesaw.**
Frame: a magnified fly with two eardrums joined by a tiny lever (a seesaw on a spring).
Moves: a wave arrives 1.5 µs earlier at one drum; the coupled oscillator's two modes
(rocking and bouncing) respond, and the rocking mode turns the tiny delay into a large
amplitude difference. Proves: coupling two sensors (two coupled oscillators, normal modes
from their ODE course) can amplify a tiny phase difference, a mechanical differential
microphone. (approx., check numbers)

**P18. Wavefront and pinna.**
Frame: a single ear, enlarged; a click arriving from above, then from front. Moves: the
click reflects off folds of the pinna and arrives at the canal as two or three closely
spaced copies; a spectrum beside it shows a notch moving with elevation (6–10 kHz,
approx., check). Proves: one ear alone is directional at high frequency, by
comb-filtering itself; elevation is coded in a notch.

---

## 4. Ways of seeing each insight

- **Delayed subtraction** as: (a) a phasor difference; (b) a spatial derivative;
  (c) a dot product with the axis; (d) a comb filter in frequency (1 − e^(−iωτ')); (e) a
  first-order high-pass ∝ iω (a time derivative), undone by an integrator.
- **Delay-and-sum** as: (a) sliding tapes; (b) a sum of rotating arrows from each mic;
  (c) a spatial DFT: mics sample the wave at positions x_n, the array asks "how much of
  spatial frequency k cos θ₀ is here?"; (d) a projection onto the steering vector d(θ₀);
  (e) a matched filter in space.
- **Beam width ≈ λ/L** as: (a) the first null where the arrows close into a polygon;
  (b) an uncertainty principle: aperture × angular width ≈ λ, like duration × bandwidth ≈ 1;
  (c) diffraction through a slit, read in reverse.
- **Directivity D** as: (a) peak over average; (b) gain against diffuse noise; (c) how many
  times farther you can stand (√D); (d) "how many independent directions the device can
  tell apart" (number of spherical modes, (n + 1)²).
- **Superdirectivity** as: (a) inverting a nearly singular matrix; (b) subtracting nearly
  equal large numbers; (c) higher derivatives (second order = difference of differences,
  12 dB/oct bass loss); (d) a beam built from evanescent, non-radiating parts that cost
  energy without carrying sound.
- **Reciprocity** as: (a) time reversal; (b) a symmetric transfer matrix; (c) the same
  phasor sum read in two directions.
- **Head as array** as: (a) a rigid sphere baffle; (b) two mics with a frequency-dependent
  delay and gain between them; (c) an HRTF = the head's own filter per direction.
- **Adaptive nulling** as: (a) minimising energy with one constraint (Lagrange);
  (b) projecting the noise direction out (orthogonal complement); (c) a ball rolling
  downhill in β.

---

## 5. The math

**M1. Phase delay over a path.** A plane wave from direction θ reaches a mic at x a time
τ = x cos θ / c later; as a phasor, e^(−ik x cos θ), k = 2π/λ = ω/c. Number: 1 cm is 29 µs,
a phase of 0.18 rad at 1 kHz.

**M2. Two-element difference.** y = p₁ − p₂ e^(−iωτ) with p₂ = p₁ e^(−ikd cos θ):
|y| = |1 − e^(−i(ωτ + kd cos θ))| = 2|sin((ωτ + kd cos θ)/2)| ≈ ωτ + kd cos θ for small
arguments. With τ = d/c: ∝ 1 + cos θ (cardioid). Generally ∝ α + (1 − α) cos θ with
α = cτ/(cτ + d).

**M3. Directivity of a first-order pattern.** D = 1/(α² + (1 − α)²/3), averaging over the
sphere (∫cos²θ dΩ /4π = 1/3, ∫cos θ = 0). Omni 1; cardioid (α = ½) 3, 4.8 dB;
supercardioid (α ≈ 0.366) 3.73, 5.7 dB; hypercardioid (α = ¼) 4, 6.0 dB; figure-8 3,
4.8 dB. Viewer derives the max by setting dD/dα = 0: α = 1/4. (A calculus maximum the
viewer can do.)

**M4. The bass cost.** Front response of the cardioid pair: 2 sin(kd) ≈ 2kd. Equalise to
unit gain; uncorrelated self-noise power from two mics is 2/(2 sin kd)². d = 12 mm
(computed): +22 dB at 250 Hz, +16 dB at 500 Hz, +10 dB at 1 kHz, +4 dB at 2 kHz, about 0
at 4 kHz. Hypercardioid about 3.5 dB worse at each. This is the white-noise gain (WNG)
going negative.

**M5. Delay-and-sum array factor.** AF(θ) = (1/N) Σₙ e^(in ψ), ψ = kd(cos θ − cos θ₀);
geometric sum gives sin(Nψ/2)/(N sin(ψ/2)). Broadside beamwidth ≈ 0.89 λ/L, D ≈ 2L/λ;
endfire D ≈ 4L/λ (long arrays). Number: L = 18 cm broadside at 1 kHz, λ/L = 1.9, so no
null in real space at all: no beam.

**M6. Coherent vs incoherent sums.** N equal arrows aligned: length N, power N². N random
arrows: power N on average. SNR gain = N (10 log N dB). Callback: variance of a sum of
independent variables adds.

**M7. Optimal weights.** D(w) = |wᴴd|² / (wᴴΓw), Γᵢⱼ = sinc(k dᵢⱼ) = sin(k dᵢⱼ)/(k dᵢⱼ)
(diffuse-noise coherence). Maximum: w ∝ Γ⁻¹d, D_max = dᴴΓ⁻¹d. Callback: Rayleigh
quotient, max of xᵀAx/xᵀx is the top eigenvalue. Number: 2 mics, 12 mm, 1 kHz:
Γ₁₂ = 0.992 (computed); eigenvalues 1.992, 0.008; condition number ≈ 250.

**M8. White-noise gain and the trade.** WNG = |wᴴd|²/(wᴴw). Diagonal loading: maximise
|wᴴd|²/(wᴴ(Γ + εI)w); ε = 0 gives max D, ε → ∞ gives delay-and-sum (max WNG). Callback:
ridge regression / Tikhonov, "add εI to a matrix you can't trust".

**M9. Endfire superdirectivity bound.** N closely spaced omnis on a line, endfire: D_max →
N² as spacing → 0. 2 mics: 4 (the hypercardioid). 3: 9 (9.5 dB). 4: 16 (12 dB). Each extra
order costs another 6 dB/oct of bass.

**M10. Size bound.** Fields inside a sphere of radius a can carry spherical modes up to
order n ≈ ka with reasonable noise; directivity with modes up to n is at most (n + 1)²; so
D ≲ (ka + 1)² (cf. Harrington's antenna bound (ka)² + 2ka). Head (a = 9 cm), computed:
500 Hz 3.3 (5.2 dB); 1 kHz 7.0 (8.5 dB); 2 kHz 18.5 (12.7 dB); 4 kHz 58 (17.6 dB). Earcup
(a ≈ 4 cm): 1 kHz 3.0 (4.8 dB); 4 kHz 15.5 (11.9 dB). Treat as a rough ceiling, not a
theorem stated to the decimal.

**M11. ITD.** Woodworth: ITD = (a/c)(θ + sin θ); a = 8.75 cm, θ = 90°: 0.66 ms (computed).
Small-angle: ITD ≈ 2aθ/c, so 1° ≈ 9 µs.

**M12. Adaptive null.** y = C_F − β C_B, C_F = (1 + cos θ)/2, C_B = (1 − cos θ)/2; null
where cos θ = (β − 1)/(β + 1): β = 0 → 180°, β = 1 → 90°. Minimise E|y|² over β:
β = Re E[C_F C_B*]/E|C_B|² (a one-variable least-squares fit). MVDR in general:
w = R⁻¹d/(dᴴR⁻¹d), minimise wᴴRw subject to wᴴd = 1 (Lagrange, one line).

**M13. Critical distance.** r_c ≈ 0.057 √(D V / T60) (Sabine). 50 m³, 0.5 s: 0.57 m omni,
1.14 m hypercardioid (computed).

**M14. Reciprocity.** G(x, y) = G(y, x); in matrix form the source-to-mic transfer matrix
H and the mic-as-source matrix are transposes; the pattern of weights w sending equals the
pattern of conj(w) listening.

**M15. Spatial aliasing.** No grating lobes if d ≤ λ/2 (steering anywhere); 18 cm pair:
fine below 953 Hz (computed).

---

## 6. Cases to test it on

1. Hearing aid: two mics ~10–12 mm apart, first-order adaptive differential; DI on the
   head a few dB, typically 3–5 dB (approx., check); "bass omni" below a few hundred Hz to
   avoid the noise cliff.
2. Earbud stem: two mics endfire toward the mouth for calls; near-field mouth gives a
   proximity boost the far noise does not get.
3. Two earcups, 18 cm apart: broadside forward look, spatial aliasing above ~950 Hz,
   head shadow in between; binaural beamformers that link both sides (hearing aids do
   this wirelessly, approx., check product claims).
4. Hearing glasses: 4 mics along each temple, ~7–8 cm, endfire forward; DI reported around
   7–10 dB in the upper speech band (approx., check).
5. Spherical array (Eigenmike-style, 32 mics on a 8.4 cm sphere, order 4): exactly a
   head-sized rigid sphere, so its numbers are the head's numbers.
6. The human head itself: ITD 0.66 ms, ILD up to ~20 dB at high frequencies at 90°
   (approx., check), minimum audible angle about 1° in front.
7. Ormia ochracea: 0.5 mm ear spacing, mechanically coupled (approx., check).
8. Barn owl: asymmetric ear openings, vertical ILD for elevation (approx., check).
9. Studio mics: cardioid, super-, hyper-, figure-8 ribbon (a true gradient mic; proximity
   effect = bass boost from the near field's 1/r curvature).
10. Frequencies: 300 Hz (λ = 1.14 m, the head is tiny), 1 kHz (λ = 34 cm, about two heads),
    4 kHz (λ = 8.6 cm, half a head), 8 kHz (4.3 cm, pinna scale).
11. Rooms: living room 50 m³ / 0.5 s; restaurant 300 m³ / 0.8 s (r_c ≈ 1.1 m omni,
    computed: 0.057 √(300/0.8) = 1.10).
12. A single interferer behind (vacuum cleaner, TV) vs diffuse babble: nulls win the
    first, D wins the second.

---

## 7. Connections

- **Linear algebra:** steering vectors, projections, Rayleigh quotient, generalized
  eigenvectors, condition number, diagonal loading = ridge regression, symmetric Green's
  matrix (reciprocity), null space (N mics, N − 1 nulls: rank).
- **ODEs:** delayed difference ≈ derivative; the EQ that undoes it is an integrator, a
  first-order low-pass, e^(−t/τ) impulse response (their integrating factor); Ormia's
  coupled oscillators and normal modes; proximity effect as a 1/(ikr) term.
- **Fourier:** array as spatial sampling and spatial DFT; aliasing (grating lobes) exactly
  like time-domain aliasing; beam-width/aperture as time-bandwidth.
- **Probability:** coherent vs random-walk sums; diffuse noise as "random from every
  direction"; its coherence sinc(kd) as an average over the sphere.
- **Antennas and radio:** phased arrays, Yagi (endfire), Harrington/Chu limits,
  superdirective antennas abandoned for the same noise and loss reason.
- **Optics:** diffraction limit, Rayleigh criterion, telescope aperture; synthetic aperture.
- **Biology:** two ears, pinnae, owls, Ormia, bats; the brain's binaural unmasking (BMLD,
  up to ~15 dB for a tone in noise with inverted phase at one ear, approx., check).
- **Engineering:** hearing aids, ANC headphones (feed-forward mics already outside each
  cup), conference speakerphones, smart speakers (6–8 mic circular arrays), sonar, seismic.

---

## 8. Things that can be heard (headphones on)

1. One voice plus a babble of twenty, through an omni, then a cardioid, then a
   hypercardioid, then a 4-mic superdirective beam; the voice clears step by step, then
   hiss arrives on the last.
2. The noise cliff heard: the same differential pair equalised flat, in a quiet room; a
   low rumbling hiss, and wind turned into a roar (wind noise is uncorrelated between
   mics, so the differential pair boosts it).
3. The null landing: a vacuum cleaner circling behind; it drops out each time the null
   finds it.
4. ITD alone: a click to both ears, then delayed 0.6 ms in one ear: it jumps to the side;
   then steps of 10 µs walking it across the head.
5. ILD alone vs ITD alone, low vs high tone: the low tone moves with ITD, the high tone
   with ILD (duplex theory).
6. The cross-head pair's aliasing: a talker at 60° heard through the 18 cm broadside pair
   with a rising chirp: it fades in and out as lobes pass it.
7. Front/back confusion: the same source on the cone of confusion, front then back,
   indistinguishable without pinna cues; then with head turn, obvious.
8. Plus vs minus: the sum of two close mics (just louder), the difference (thin, bass-
   light, directional), the difference equalised (full again, hissier).
9. Binaural beamformer that collapses to mono (voice clear but "inside the head") vs one
   that keeps the cues (voice clear and in front).

---

## 9. Transitions

1. P1's cardioid becomes P4's balloon: the 2D polar trace spins about its axis into the
   3D pattern.
2. P2's two dots multiply into P6's eight tapes: more mics, now spread out instead of
   squeezed.
3. P7's time-reversed beam lands on a head: the array shrinks and curls into two ears
   (P8).
4. P8's head grows mics around its band and becomes P13's lantern sphere.
5. P12's flattening ellipse becomes P5's noise cliff: the thin direction of the ellipse
   is the low-frequency end of the curve.
6. P11's null sweeper zooms out into P15's room: from one interferer to diffuse
   reverberation.
7. A loudspeaker beam (the brief's sending picture) is reversed into listening (P7),
   handing the whole video's sending results to the ear.
8. P9's bead running round the head becomes the delay τ in P1: the head's ITD is just a
   very wide, very baffled two-mic pair.

---

## 10. Endings

1. The ledger reassembled into one sentence: direction is a sum of arrows; size in
   wavelengths sets the beam; squeezing below that is paid in hiss; the head already does
   half of it.
2. A listener at a party; their head's own pattern drawn faintly, then the headphone
   beam added on top; turning the head swings both; the target voice comes forward.
3. The (ka + 1)² staircase with the head drawn on it and the speech band shaded: "this is
   what fits on your head", the honest answer to "how directional can headphones be?"
4. Back to the opening question: two mics 1 cm apart can tell front from back; the
   viewer now says why, and what it costs.
5. Ormia's seesaw as coda: nature's smallest directional ear is a differential pair
   built from two coupled oscillators.
6. Silence then one sound: the voice alone, the room gone, as the beam closes on it.

---

## 11. For the headphones (notes for the person, not for the video)

Everything below is engineering advice for building directional-hearing headphones.
Numbers marked (computed) were computed for this file; (approx.) should be checked
against measurement or literature before relying on them.

**What directivity to expect, ceilings first.**
- The physical ceiling for anything that fits on a head (a ≈ 9 cm) is about (ka + 1)²
  (computed): 500 Hz 5 dB, 1 kHz 8.5 dB, 2 kHz 12.7 dB, 4 kHz 17.6 dB. Practical systems
  get well below this because of noise and mismatch. Speech intelligibility weight sits
  mostly at 1–4 kHz, which is lucky: that is where size helps.
- Per earcup alone (a ≈ 4 cm): 1 kHz 4.8 dB, 4 kHz 11.9 dB ceiling (computed).
- First-order pair (2 mics): at most 6.0 dB DI in free field (hypercardioid); on a head
  expect less, a few dB (approx.). Each dB of SNR is worth roughly 10% intelligibility near
  threshold in babble (approx.), so 4–6 dB matters a lot.

**Geometry options.**
1. *Endfire pair on each earcup* (front and rear of the outer shell, 10–20 mm apart,
   axis pointing forward). Cheapest and well understood (it is a hearing aid). d = 12 mm:
   clean pattern to ~6–8 kHz, but noise amplification +16 dB at 500 Hz, +10 dB at 1 kHz
   (cardioid, computed). d = 20 mm: +12 dB at 500 Hz, +6 dB at 1 kHz, first comb notch at
   8.6 kHz (computed). 15–20 mm is a sensible middle on an earcup.
2. *Cross-head pair (left cup + right cup, 18 cm)*: broadside forward. Useful only below
   ~950 Hz (λ/2 = 18 cm), where it gives D ≈ 1.25 at 500 Hz, ≈ 2 at 1 kHz in free field
   (computed); on the head, shadow changes this a lot. Above ~1 kHz it aliases; let the
   per-cup endfire pairs take over. A crossover design (cross-head low, per-cup high) is a
   natural plan.
3. *Four mics (two per cup), binaural MVDR*: the usual research design. Needs a link
   between cups (wired through the headband is easy for headphones, unlike hearing aids).
   Preserve spatial cues: either output a binaural (two-channel) beamformer that keeps
   the target's interaural transfer function, or mix a little of the unprocessed signal.
   A mono output makes the voice sound inside the head and breaks localization.
4. *Headband ring or arc* (6–8 mics over the top or along the band): a rigid-body array,
   approaching the spherical-harmonic picture; spacing ~5–7 cm aliases above ~2.5–3.4 kHz
   (computed for λ/2). More mics, more calibration.
5. *Forward endfire line* (glasses temples or a short boom, 4 mics over 6–8 cm): the
   most directive forward option in the speech band, DI around 7–10 dB claimed for hearing
   glasses (approx.). Needs the array to point where you look (it does, on the head).

**Steering.**
- Fixed forward look is simplest and matches "turn to listen". For "a chosen direction":
  steer by UI, by head tracking (IMU in the band, keep the beam world-fixed while the head
  moves), or by gaze (research on eye-steered hearing aids exists, approx.).
- Steering a beam away from the array's natural axis loses directivity on a small array;
  an endfire pair cannot be steered to the side, only its null can move. Rotationally
  steerable patterns need at least 3 mics not in a line (2D) or 4 (3D).

**Adaptive part.**
- An adaptive null (back-to-back cardioids, one β per band; or GSC / MVDR with a blocking
  matrix) handles one or a few loud interferers behind and to the side. Constrain the
  null to the rear half so it can never cancel the target in front.
- MVDR in a reverberant room can cancel the target through its own reflections (target
  signal leaking into the "noise" estimate); use voice activity detection to freeze
  adaptation while the target talks, or constrain with relative transfer functions
  measured on the head.

**Pitfalls.**
- *Mic mismatch.* At 500 Hz with d = 12 mm the wanted phase difference is only kd = 0.11
  rad = 6.3° (computed). A 2° phase mismatch between capsules is a third of the signal; a
  0.5 dB gain mismatch is ~6%; nulls fill in and the pattern drifts toward omni. Use
  matched MEMS pairs, calibrate per unit (factory, or online in diffuse noise where the
  two mics should match), and recheck over temperature.
- *Self-noise.* MEMS mics with ~65–70 dB SNR have ~25–29 dB(A) SPL equivalent noise
  (approx.); add the +10 to +20 dB noise gain of a differential pair below 1 kHz and the
  hiss is audible in a quiet room. Do bass in omni (or cross-head) below ~300–500 Hz,
  like hearing aids; choose the quietest mics you can; regularise (diagonal loading) so
  WNG stays above about −10 dB (approx. rule of thumb).
- *Wind.* Wind turbulence is uncorrelated between mics, so differential processing
  amplifies it hugely. Detect wind (low coherence at low frequency) and fall back to omni;
  use acoustic mesh/foam.
- *Latency.* Through-headphone hearing needs low delay: hearing aids keep to ~5–10 ms
  (approx.); with closed cups leakage is small so a few ms is tolerable, but lip-sync and
  own-voice feel degrade past ~10 ms. STFT beamformers add a frame of delay; use short
  frames, low-delay filterbanks, or time-domain FIR.
- *Own voice.* Your mouth is near-field and in front-below; a forward beam will boost
  your own voice. Consider a null or a separate own-voice path.
- *Passive isolation.* The beam only helps if the world doesn't leak in around it.
  Closed cups give maybe 15–30 dB passive attenuation at mid/high frequency, little in
  the bass (approx.); ANC can fill the bass. Leakage sets the floor of what the beam can
  improve.
- *Cue preservation.* Keep ITD/ILD of the target (binaural output), or the brain's own
  ~several dB of spatial release from masking (approx.) is thrown away, partly
  undoing the beam's gain.
- *Head and cup diffraction.* Free-field formulas are wrong on a head. Measure the
  steering vectors on the actual headphones on a head (or a dummy head), per frequency
  band, and design weights from those measured vectors (and a measured or modelled
  diffuse-noise coherence on the head), not from free-field geometry.
- *Spatial aliasing.* Any pair spaced over λ/2 needs to be faded out above c/(2d).

**A first prototype plan.**
1. Four matched MEMS mics, two per cup front/rear ~15–20 mm apart, all to one multichannel
   USB interface; process on a laptop first.
2. Measure steering vectors for the four mics on a dummy head (or yourself, sweeps from a
   speaker at 15° steps).
3. Implement per-band: fixed MVDR (superdirective with diagonal loading) from the
   measured vectors; then add an adaptive rear null; output binaural.
4. Score with a talker in front and babble around (record from 8 loudspeakers or play
   recorded diffuse babble), report SNR improvement per octave band, 250 Hz–8 kHz, and
   listen.
5. Only then move to an embedded DSP and a real-time budget.
