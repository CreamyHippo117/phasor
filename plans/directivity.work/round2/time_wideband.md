# Round two: time, pulses and wideband (sub-lens of the musician)

Lens: look at directivity in the time domain and across a band, not at one frequency. The
map has the seeds (P75 tapes, P76 click fan, P45 beam map, P80 sound prism, D12, M11, M40,
K7, K16, H7, H8, H15, H16). It does not have: the angle × time image, the broadband pattern
(what a click's "beam" is), the fill-time rule for when phase steering is enough, beams that
don't change width with frequency, finding a direction from time (cross-correlation, the
Jeffress delay line, precedence), moving and tracking beams, fractional delays, the
frequency-bin bridge to real devices, and the off-axis click of a piston (which derives the
"round sinc" M29 only states). Everything below is new to the map.

Conventions as in the map (c = 343 m/s, u = sin θ from broadside, the 1 kHz **demo array**
N = 8, d = 17.15 cm; the **headband** N = 8, d = 2.14 cm). "(checked)" = recomputed with
NumPy for this file (scripts in the scratchpad; the numbers are repeated here). Listening
demos I doubt are marked **(doubt)**. **[HP]** = useful for the headphones.

**One fact under everything (checked).** For any line array with weights that do not change
with frequency, element n hears a plane wave from direction u with delay x_n·u/c, so

H(u, f) = Σ w_n e^{−i2π f x_n u / c},  which depends on f and u only through the product f·u.

This holds for any positions, regular or not. It is D9 ("angle and frequency are one
variable") made exact for every array, and most of this lens unfolds from it.

---

## 1. Opening questions (TW-Q)

- TW-Q1 A click contains every pitch, and every pitch has its own beam width. So what is the
  beam of a click? Predict: the widest beam, the narrowest beam, or the average? (Answer:
  a narrow pin standing on a flat plateau at exactly 1/N of the power, with no nulls and no
  sidelobes; TW-P3.)
- TW-Q2 Where do the silences go when the music is a drum hit? Every polar plot so far had
  perfect nulls. Walk round the array while it plays a snare: is there anywhere it vanishes?
  (No. The nulls belong to one frequency; a click fills them in.)
- TW-Q3 A voice reaches your headband beam from the side. Is it quieter or duller? (Duller:
  a delay-and-sum beam rejects a side talker's consonants and lets their vowels through. At
  90° the headband passes everything below ~890 Hz, checked; TW-C1.) [HP]
- TW-Q4 You aim a row of speakers at a friend 30° off with phase knobs set at 1 kHz. Do they
  hear all of your voice? (No: 500 Hz goes to 90°, 2 kHz to 14.5°, 4 kHz to 7.2°, checked.
  The friend hears a band; the rest of your voice lands elsewhere.)
- TW-Q5 How long does a sound take to cross your headphones (about half a millisecond, end
  to end), and why does that one number decide whether a beamformer can use phase knobs or
  needs real delays? (The fill-time rule, TW-M3.) [HP]
- TW-Q6 Can a beam be the same width for a bass note and a cymbal? Loudspeaker makers sell
  "constant directivity"; what would the array have to do as the pitch rises? (Shrink; TW-P7.)
- TW-Q7 Two mics hear a pure whistle. Lining up their recordings, you find a match every
  millisecond: which one is the real delay? Now snap your fingers: how many matches?
  (One. Wideband sound has no ghosts; TW-P9.) [HP]
- TW-Q8 Your brain has no phase knobs and no microphones on a stick, only two ears and
  nerve fibres of different lengths. How could it steer? (A ladder of delay lines and
  coincidences: Jeffress' model; TW-P10.)
- TW-Q9 Spin a single microphone in a circle on a turntable while a whistle plays. Can it
  tell where the whistle is? (Yes, from the pitch wobble: TW-P12.)
- TW-Q10 Swing a listening beam fast from left to right: does the voice in it change pitch?
  (A delay that changes in time is a Doppler shift; slowly, never audible; fast, yes;
  TW-M8.)
- TW-Q11 A speaker beams its treble forward. Does the room behind you sound darker than the
  speaker in front of you? (Yes: the reverberant field gets the sound power, ∝ 1/D(f);
  TW-C11.)
- TW-Q12 Stack the click you hear at every angle, one row per angle, into one picture. What
  shape do you get? (A fan of straight lines through one point; for a continuous source a
  bowtie; TW-P1.)
- TW-Q13 A bat's call sweeps down an octave in a few milliseconds. Is its searchlight the
  same at the start and the end of one call? (No: it about doubles in width, approx.; TW-C8.)
- TW-Q14 A coin-shaped loudspeaker clicks. A listener off to the side hears the click
  arrive over a short time. What is the shape of that arrival in time? (A half ellipse, the
  coin's chord lengths; its spectrum is the round sinc; TW-P5.)

## 2. Destinations (TW-D)

- TW-D1 **A direction is a filter, and a tone sees only one slice of it.** At angle u the
  array's response to a click is the aperture laid out in time (TW-P1); its spectrum is the
  beam map row (TW-P2). Because H depends only on f·u, beam width ∝ 1/f for every fixed
  array: contours of the beam map are hyperbolas f·u = const. Nulls and sidelobes are
  single-frequency things; for a click the pattern is a pin on a plateau at exactly 1/N
  (energy of N clicks of height 1/N), the budget of P62 drawn directly.
- TW-D2 **Steering wide sound needs time, not phase.** A phase shift is a delay that is right
  at one frequency. It is enough only while the array's fill time L sin θ₀/c is short
  against 1/B (the band's reciprocal). For speech on a headband steered sideways (fill
  0.44–0.5 ms, B several kHz) it is not: real delays, and fractional-sample delays, are
  needed. In the beam map, true delay is a vertical ridge; phase steering a hyperbola (the
  prism). [HP]
- TW-D3 **A beam that does not colour must shrink as the pitch rises.** Frequency-invariant
  (constant-beamwidth) beams need an aperture ∝ λ: scale the weights with f, or nest
  octave sub-arrays (13 mics over 1.37 m for 500 Hz – 8 kHz at d = 2.14 cm, checked).
  Small differential pairs are frequency-invariant for free: after equalisation their
  click response is a box whose length is the pattern (TW-P6). The headphone answer:
  differential below ~2 kHz, delay-and-sum with a shrinking aperture above. [HP]
- TW-D4 **Direction is found in time, then listened to in frequency.** A wideband delay
  estimate (the cross-correlation spike, GCC-PHAT) has no grating ghosts where a tone's
  phase does; the barn owl's brainstem and a steerable headphone both find the talker by
  coincidences, then beam. The ear trusts the first wavefront (precedence), and so can a
  device. [HP]
- TW-D5 (Feel) Off-axis sound is not quieter, it is duller; a beam is a timbre before it is
  a loudness. A tone has a pattern; a voice has a film.

## 3. Central pictures (TW-P)

Each: **fills / moves / proves**.

- TW-P1 ★ **The angle × time image (the fan of lines; the bowtie).** Full frame, angle
  (u = sin θ) across, time up, midnight black. Each row is the click the array delivers at
  that angle. For the demo array: N glowing straight lines through one point (u = 0, t = 0),
  line n with slope x_n/c, hue by element as in P14 (the same colour code the whole video).
  For a continuous line: a filled bowtie, brightness 1/|u| (the same energy spread thinner).
  / Rows light one at a time from broadside outward, each with its click sounded; then the
  aperture grows (the bowtie opens), N grows (lines fill into the bowtie), a Hann taper
  (each row becomes a Hann bump: the taper read as time). Steering by true delay rotates
  the whole bundle about a new pivot (u₀, 0). Run backwards (transmit): the same image, so
  reciprocity holds clip for clip. / The off-axis response is the aperture seen in time
  with a zoom ∝ sin θ; broadside every element agrees at one instant; this one image holds
  every polar plot at every frequency (TW-P2).
- TW-P2 ★ **Bowtie to hyperbolas.** TW-P1 on the left; each row Fourier-transforms (the
  viewer's own course) into the right panel, the angle × frequency beam map (P45), drawn
  first on linear f, then on log f and log u. / Rows sweep across, the right panel fills; on
  log-log axes every contour becomes a straight 45° line; a "hold" draws the hyperbola
  f·u = c/L through the first null. Steering: true delay keeps the ridge vertical at u₀;
  phase steering bends it into the hyperbola u = f₀u₀/f (the sound prism's rainbow, P80,
  as a curve). / Beam width ∝ 1/f for any fixed weights and any positions; the map is one
  function of f·u; squint is a hyperbola.
- TW-P3 ★ **The pin on the plateau (a bandwidth slider).** One polar plot in dB (or on the
  u-strip), demo array; a "band" slider below a spectrum strip. / Start at a pure 1 kHz
  tone: the familiar lobes and perfect nulls (max sidelobe −12.8 dB). Widen the band
  900–1100 Hz: nulls lift to about −24 dB; 500–2000: the floor sits between −20 and −11;
  100 Hz – 8 kHz: everything off-axis lies within −10.4 to −8.4 dB of the peak; 20 Hz –
  20 kHz: −9.5 to −8.6 dB, a flat plateau at 1/N = −9.0 dB, and the main lobe narrows to a
  pin set by the highest frequencies (3.2° full width at half power against 12.8° at 1 kHz)
  (all checked). A ghost-ready sparse band (3.5–4.5 kHz) shows its grating lobe at −3.3 dB
  near 29°; widen the band and the ghost melts into the plateau. / For a click the off-axis
  energy is exactly 1/N wherever the N clicks do not overlap in time (d·u/c > 1/B; 14.5°
  for 8 kHz here): nulls, sidelobes and grating lobes are how one frequency arranges a
  budget the click shows plainly.
- TW-P4 **The click that phase knobs cannot re-stack (squint in time).** Eight traces (P75's
  mixing desk) for the headband steered to the side; top half true delays, bottom half
  phase shifts set at 2 kHz. / A band-limited click (100 Hz – 8 kHz) arrives from the target
  direction: with true delays the eight copies slide into one spike; with phase shifts each
  copy turns into a click plus a slowly decaying tail (a constant phase shift mixes in the
  Hilbert transform, sin φ/(πt)), and the sum is a smeared thud: peak 0.28 of the true one,
  energy −6.2 dB (checked). Beside it, the target's own spectrum through phase steering: a
  band 1.1–2.9 kHz survives, 100 Hz is −25 dB (checked). / A phase shift is a delay that is
  right at one frequency; for wide sounds only true delay steers. [HP]
- TW-P5 **The coin's shadow (a piston's off-axis click).** A disc loudspeaker seen in 3-D, a
  plane wavefront sweeping across it at angle θ from the axis; the swept chord glows. Below,
  the click arriving at a far listener, built as the chord length at each instant. / θ
  grows from 0: the click (a spike on axis) stretches into a half ellipse of duration
  2a sin θ/c (10 cm radius: 0.29 ms at 30°, 0.58 ms at 90°, checked); its spectrum draws
  itself beside it, 2J₁(x)/x with x = ka sin θ (checked numerically to 10⁻⁸). / The "round
  sinc" of the piston (M29, stated in the map) is the spectrum of a half ellipse: the
  disc's chord lengths are its off-axis click. The line array's box (P76) and the piston's
  half ellipse are the same idea in two shapes (a projection of the aperture: X22's Radon
  transform, one line).
- TW-P6 ★ **The cardioid is a box (two dots, in time).** Two mic dots 1 cm apart, a click
  arriving from a direction that turns; below, the front trace, the rear trace delayed by T
  and subtracted (a spike up, a spike down), then the integrator that equalises the pair
  (its 6 dB/octave lift, M19) turns the up-down pair into a glowing rectangle. / As the
  direction turns, the rectangle's length is τ(θ) = T + d cos θ/c; its area draws the polar
  plot as it goes: full at the front, half at 90°, zero behind (cardioid, cT = d: checked
  against the exact |1 − e^{−iωτ}|/ω to 0.02% at 200 Hz). The box is at most 58 µs long
  (2d/c), far shorter than any audible period, so every pitch sees the same pattern; its
  first spectral zero is 17.2 kHz (14.3 kHz for 12 mm, matching P97's comb). / A
  differential pair is frequency-invariant because its whole response fits inside one
  tiny box; the loudness price (P90, P97) is that the box's area is tiny. [HP]
- TW-P7 **Constant beamwidth: the shrinking aperture and the nested staircase.** Left, the
  weights as a surface over (position x, frequency f): a bright wedge narrowing as f rises
  (aperture ∝ 1/f). Right, the beam map (TW-P2). / Switch from fixed weights to the wedge:
  the map's hyperbolas straighten into vertical stripes; the angle × time image collapses
  from a bowtie to one vertical bar of brightness B(u) at t = 0 (every direction gets a
  click, only quieter). Then the wedge is replaced by its practical staircase: octave
  sub-arrays with spacing d, 2d, 4d, 8d, 16d sharing mics (13 mics over 1.37 m for five
  octaves with 5 per sub-array at d = 2.14 cm; 24 mics over 2.4 m with 8 per sub-array,
  checked); within each octave the width breathes 2× unless crossfaded. A 30° beam needs
  L = 2.3 m at 250 Hz, 58 cm at 1 kHz, 15 cm at 4 kHz (checked): on a 17 cm head the
  stripes start only near 2–4 kHz. / Frequency invariance is scale invariance: the
  aperture must be a fixed number of wavelengths. [HP]
- TW-P8 **Duller, not quieter (a voice split by direction).** Three spectrograms of the same
  sentence stacked: the target at 0°; a talker at 60° through a delay-and-sum headband;
  the same talker through a frequency-invariant beam. / The side talker's spectrogram
  loses its upper half (corner ~1.0 kHz at 60°, checked) while the low harmonics and first
  formants stay bright; the invariant beam dims every band equally. Then the talker walks
  from 0° to 90°: the dark curtain descends from the top, corner falling 1.79 kHz (30°) →
  1.03 kHz (60°) → 0.89 kHz (90°) (checked). / Delay-and-sum rejects by colouring:
  what survives from the side is mumbles; intelligibility (carried at 1–4 kHz) gains more
  than a single DI number says. [HP]
- TW-P9 ★ **Picket fence into spike (finding the talker in time).** Two traces (two ears or
  two earcups, 18 cm); below them the cross-correlation curve drawn by sliding one trace
  over the other (product summed, P75's tapes again); a delay axis ±0.52 ms shaded (the
  only real delays). / A pure tone: a picket fence of equal peaks every period, two inside
  the shaded window at 2 kHz: ambiguous (the ears' aliasing, K7). Widen the band to speech
  (300–4000 Hz) and whiten it (divide by |spectrum|, GCC-PHAT): the fence collapses to one
  spike, neighbours at 0.06 (checked); its half-width 72 µs is ~8° at broadside for an
  18 cm baseline (checked). The spike's position lights a cone round the ear axis (P112).
  / Bandwidth removes grating ambiguity; a delay estimate is how a device knows where to
  aim before it listens. [HP]
- TW-P10 **The Jeffress ladder.** Two ears as two inputs running in opposite directions
  along a ladder of delay lines; at each rung a coincidence cell (multiply, then average);
  rungs coloured like the DFT fan (P69). / A click moves round the head: the lit rung slides
  along the ladder; a tone lights a rung and its alias rungs (the fence again); speech lights
  one. / The model is delay-and-sum steered to every direction at once, a bank of fixed
  beams built from nerve lengths (barn owl nucleus laminaris, Carr & Konishi 1990; in
  mammals contested, say so).
- TW-P11 **The head's angle × time image (HRIRs).** TW-P1 for a real head: rows are the
  left ear's impulse response at each azimuth (a measured HRIR set, e.g. CIPIC/KEMAR, or
  the sphere model of `headphones.md`); right ear mirrored beside it. / Rows build up: a
  bright ridge of first arrival curving as (a/c)(θ + sin θ) (0 → 656 µs), dimming and
  smearing on the shadowed side; behind it faint pinna echoes within ~0.3 ms whose spacing
  shifts with elevation (approx., check). Front and back rows at the same ITD have the same
  ridge time and differ only in the echoes. / The head is a direction-dependent filter, and
  every cue (ITD, ILD, pinna notch) is a feature of this one picture. [HP] (needs data or
  a head-scattering solver; phasor lacks 9.)
- TW-P12 **The spinning microphone (pseudo-Doppler).** A mic on a turntable (or a ring of
  mics switched in turn, as radio direction finders do), a whistle far away, the received
  pitch as a wobbling trace. / Rotation 10 rev/s on a 10 cm radius at 1 kHz: pitch swings
  ±18.3 Hz (±31 cents, checked); move the whistle: the wobble's phase moves with it, one
  degree per degree. / Motion turns direction into a modulation; one moving sensor knows
  what two still ones know.
- TW-P13 **The lagging null (an adaptive beam learning).** Top view (P106), a vacuum cleaner
  circling behind, the null's needle and a learning-rate dial; below, the output level in
  time. / Slow learning: the null trails the cleaner like a dog on a long lead, the noise
  breathing back each time it moves; fast: it sticks but jitters and gnaws at the voice;
  then a hard reflection of the target arrives 3 ms late from the side: the adaptive beam
  treats the echo as an interferer and cancels part of the target itself. / Adaptive beams
  live in time: tracking speed against noise (step size), and coherent echoes of the
  target are its blind spot (signal cancellation). [HP]
- TW-P14 **Two compressions.** Split frame: a long chirp and its matched filter compressing
  to a spike of width 1/B; a long plane wavefront and the array compressing it to a beam of
  width λ/L. / Lengthen the chirp's sweep and the array together: both spikes narrow.
  / Pulse compression and beamforming are the same matched filter, one in time, one in
  space (time-bandwidth TB ↔ L/λ); a bat does both.

## 4. Ways of seeing (TW-W)

- TW-W1 **A direction is a short film**: at each angle the array plays the aperture back in
  time, sped up or slowed by sin θ (TW-P1); the polar plot is one frame of its spectrum.
- TW-W2 **The beam map is a function of one product, f·sin θ**: hyperbolic contours;
  straight 45° lines on log-log axes; any vertical feature (a ridge that does not move with
  f) needs weights that change with f.
- TW-W3 **D as energy in time**: N non-overlapping clicks of height 1/N carry 1/N of the
  energy; no cross terms because the copies never meet. A third route to "the average is
  fixed" (after the hat box and Parseval), where the cross terms vanish because the
  copies are apart in time, not because they average out over the sphere.
- TW-W4 **A differential mic is a box whose length is the pattern** (TW-P6); order n is n
  boxes convolved (TW-K3).
- TW-W5 **Steering is choosing a pivot**: true delays rotate the fan of lines about one
  point; phase shifts leave no common pivot (each line gets a tail).
- TW-W6 **Frequency invariance is constant-Q**: a beamformer whose aperture is a fixed number
  of wavelengths is a constant-Q filter bank in space, like the cochlea and like wavelets;
  nested octave arrays are the spatial wavelet tree.
- TW-W7 **A delay estimate is an autocorrelation**: ambiguity in direction = sidelobes of the
  source's autocorrelation; bandwidth = a narrow autocorrelation; a tone's is a fence.
- TW-W8 **Fill time against bandwidth**: the array is narrowband exactly when the wave
  crosses it faster than the signal can change (L sin θ₀/c ≪ 1/B).

## 5. The math (TW-M)

- TW-M1 **The off-axis impulse response.** h_u(t) = Σ w_n δ(t − x_n u/c); continuous uniform
  line: h_u(t) = (c/(L|u|))·rect(ct/(Lu)), whose FT is sinc(π f L u/c) (the map's M8 sinc
  with f·u in place of u/λ). Off-axis −3 dB corner f_c ≈ 0.443 c/(L sin θ). Worked
  (checked, exact discrete): headband 1.79 kHz at 30°, 1.03 kHz at 60°, 0.89 kHz at 90°;
  demo array 223 Hz at 30°, 111 Hz at 90°. A Hann taper makes each row a Hann bump: the
  off-axis frequency response's ripples drop from −13.3 to −31.5 dB (checked), i.e.
  sidelobes in angle are ripples in the off-axis tone colour.
- TW-M2 **The broadband pattern.** P_B(u) = (1/B)∫_band |H(u, f)|² df = 1/N + (2/N²) Σ_{m<n}
  ⟨cos(2π f (x_m − x_n)u/c)⟩_band → 1/N once B·d·u/c ≫ 1 (cross terms average out over
  frequency instead of over the sphere). Worked (checked): demo array, 100 Hz – 8 kHz:
  off-axis (u > 0.3) within −10.4 to −8.4 dB, 1/N = −9.0 dB; main-lobe full width 3.2°
  (12.8° at 1 kHz); broadband D = 7.07 (the bass is near omni). Resolution of an envelope
  (no carrier): Δu ≈ c/(B·L) (demo array, B = 8 kHz: 0.036).
- TW-M3 **Phase versus delay for a real signal.** A constant phase shift φ on a real signal
  is H(f) = e^{−iφ sgn f}, impulse response cos φ·δ(t) + sin φ/(πt) (a mix with the Hilbert
  transform; the viewer has e^{iθ} and the FT, nothing more is needed). Squint
  sin θ(f) = (f₀/f) sin θ₀ (checked: f₀ = 1 kHz, θ₀ = 30° → 500 Hz 90°, 2 kHz 14.5°, 4 kHz
  7.2°, 8 kHz 3.6°). Target response under phase steering H(f) = Σ e^{−i2π nτ(f − f₀)}, a
  Dirichlet in f centred on f₀ with first zeros at f₀ ± 1/(Nτ). Fill time T_fill = L sin
  θ₀/c, and phase steering is fine when B·T_fill ≪ 1. Worked (checked): headband endfire
  T_fill 0.44 ms (0.50 ms for 17.2 cm): phase set at 2 kHz passes 1.1–2.9 kHz of the
  target, −25 dB at 100 Hz; at 30°, 0.21–3.8 kHz. Demo array at 30°: 1.75 ms. A 1 m
  mm-wave panel at 45°: 2.36 ns, so B ≪ 424 MHz (5G bands of a few hundred MHz squint
  visibly).
- TW-M4 **The cardioid box.** (1 − e^{−iωτ})/(iω) = ∫₀^τ e^{−iωt} dt: the equalised
  delayed difference is the FT of a rectangle of length τ(θ) = T + d cos θ/c; at low f its
  gain is τ(θ) (checked to 0.02% at 200 Hz). First zero at 1/τ_max = c/(2d) on axis (1 cm
  17.2 kHz, 12 mm 14.3 kHz, 2 cm 8.6 kHz). Order 2: (1 − e^{−iωτ₁})(1 − e^{−iωτ₂})/(iω)² is
  a trapezoid (box ∗ box) of area τ₁τ₂ ∝ (cT₁/d + cos θ)(cT₂/d + cos θ); cardioid² gives
  1, 1/4, 0 at 0°, 90°, 180° (checked).
- TW-M5 **The piston's off-axis click.** Arrival times over a disc of radius a at angle θ
  have density ∝ chord length: h(t) ∝ √(1 − (ct/(a sin θ))²); ∫√(1 − s²) e^{−ixs} ds ∝
  2J₁(x)/x, x = ka sin θ (checked numerically: x = 1, 3.83, 5). Introduce J₁ as "the name
  of this spectrum", never as a series.
- TW-M6 **Constant beamwidth by scaling.** w(x, f) = (f/f₀)·a(x f/f₀) ⇒ H(u, f) =
  ∫a(x′) e^{−i2π f₀ x′ u/c} dx′ = A(f₀u/c), independent of f (substitute x′ = x f/f₀, one
  line). Valid down to f_min = f₀·L₀/L_max. Worked: 30° half-power beam, L = 0.886c/(fW):
  2.32 m at 250 Hz, 1.16 m at 500 Hz, 58 cm at 1 kHz, 29 cm at 2 kHz, 15 cm at 4 kHz, 7 cm
  at 8 kHz (checked).
- TW-M7 **Cross-correlation and GCC-PHAT.** R(τ) = ∫ S(f) e^{i2πf(τ − τ₀)} df; a tone gives
  cos 2πf(τ − τ₀) (peaks every 1/f); a band gives a carrier under an envelope of width
  ~1/B; PHAT divides by |S| so every frequency votes equally. Worked (checked): flat
  300–4000 Hz, nearest rival peak 0.06; 950–1050 Hz, rival 0.98 (useless); main-peak
  half-width 72 µs ↔ Δ sin θ 0.14 (~8°) for an 18 cm baseline.
- TW-M8 **Moving delays are Doppler.** A delay τ(t) gives instantaneous frequency
  f·(1 − dτ/dt). Worked (checked): head turn compensation, 0.5 ms over 0.25 s → 0.2%,
  3.5 cents (inaudible); a 2 m line swept end to end (11.7 ms) in 50 ms → 23%, ~360 cents
  (a glide); a talker walking at 1.4 m/s: 7 cents. Pseudo-Doppler: Δf = f R Ω/c (10 cm,
  10 rev/s, 1 kHz: ±18.3 Hz, ±31 cents). Jumps in delay instead of glides are clicks
  ("zipper"), hence crossfades.
- TW-M9 **Fractional delays.** The ideal delay of D samples is h[n] = sinc(n − D) (a delay
  between samples is a filter). Linear interpolation for half a sample is |H| = cos(πf/fs):
  at 48 kHz −0.3 / −1.25 / −6.0 dB at 4 / 8 / 16 kHz (checked). Headband per-element
  delay: 3.0 samples at endfire, 1.5 at 30° (checked). [HP]
- TW-M10 **The frequency-bin bridge.** A short-time FT turns one wideband problem into many
  narrowband ones; in bin k the weights are e^{−i2πf_k τ_n}, which is a true delay
  because the phase grows with f_k. Every single-frequency picture in the video is "one
  bin"; real devices run all bins at once (frames ≫ fill time: 8 ms ≫ 0.5 ms). One
  sentence, a picture of the beam map sliced into rows. [HP]

## 6. Cases (TW-C)

- TW-C1 Headband delay-and-sum facing forward, talkers at 30°, 60°, 90°: off-axis corners
  1.79, 1.03, 0.89 kHz; what remains of each side talker is below ~1–2 kHz (checked). [HP]
- TW-C2 Demo array at 30°: 1.75 ms smear, corner 223 Hz: a voice from 30° keeps only its
  fundamental region.
- TW-C3 The same click through uniform, Hann and random-spaced arrays: rows a box, a bump,
  an irregular comb; all three have the 1/N plateau for an ideal click (any distinct
  positions give distinct delays when u ≠ 0); they differ only inside a finite band.
- TW-C4 Phase steering on the demo array (f₀ = 1 kHz, 30°): 500 Hz at 90°, 2 kHz at 14.5°,
  4 kHz 7.2°, 8 kHz 3.6° (checked); headband steered sideways with phases: only ~1.1–2.9 kHz
  of the target survives (checked). [HP]
- TW-C5 Phased arrays at other scales: a 1 m mm-wave panel at 45° (fill 2.36 ns); a
  medical ultrasound probe (c = 1540 m/s) whose receive delays change during each echo
  (dynamic focusing: deeper echoes arrive later and need flatter delay curves); radio
  interferometers' "bandwidth smearing" (the plateau seen by astronomers) and delay
  tracking as the Earth turns (a moving source tracked by moving delays).
- TW-C6 Frequency-invariant devices: constant-directivity horns (1970s; check names and
  dates), nested conference-room arrays, first-order Ambisonic mics (patterns fixed with
  frequency, EQ'd), and the cardioid capsule itself (TW-P6). [HP]
- TW-C7 The 18 cm cross-head pair with a tone vs speech: tone ITD ambiguous above ~950 Hz
  (map M13), speech cross-correlation single-peaked (TW-M7). Envelope delays at high
  carriers are used by listeners too (transposed-tone experiments; Bernstein & Trahiotis,
  check). [HP]
- TW-C8 A bat's FM call: mouth radius ~4 mm (approx., unverified), 80 → 40 kHz: the
  half-power half-angle widens from ~16° to ~33° within one call (piston model, checked
  for a = 4 mm).
- TW-C9 A talker walking across a fixed headband beam: high frequencies are in the beam
  briefly, bass for a long time; the voice brightens at the crossing and darkens either
  side (TW-P8 played in time). Doppler at walking speed is negligible (7 cents).
- TW-C10 Coherent echo vs independent noise for an adaptive beam (TW-P13): a vacuum cleaner
  is nulled; the target's own wall reflection 3 ms later is partly cancelled with the
  target (MVDR signal cancellation); diagonal loading (M25) and short adaptation windows
  limit it. [HP]
- TW-C11 Room colour: the demo array's D rises 1.29, 2.2, 4.16, 8 at 125 / 250 / 500 /
  1000 Hz (DI 1.1 → 9.0 dB, checked); as a loudspeaker it fills the room with darker sound
  than it sends forward; as a mic its reverberant pickup is bass-heavy ("dry treble, wet
  bass"). [HP]
- TW-C12 Precedence in a room: the first wavefront fixes direction and later copies within
  a few ms (clicks) to tens of ms (speech) fuse into it (Wallach 1949, Haas; check ranges);
  a headphone can estimate direction on onsets, where the direct sound is alone. [HP]

## 7. Connections (TW-X)

- TW-X1 Seismology: the slant stack (τ-p transform), moveout, and the vespagram (beam power
  vs slowness and time): the angle × time image of a received wavefield; array seismology
  (NORSAR) as delay-and-sum on Earth's scale.
- TW-X2 Radio astronomy: bandwidth smearing, delay tracking and fringe stopping (steering
  delays that move with the sky), VLBI correlators as giant GCC engines.
- TW-X3 Radar and 5G: instantaneous bandwidth, true-time-delay units, beam squint; and
  squint used on purpose (frequency-scanned arrays, leaky-wave antennas): the sound prism
  as a feature.
- TW-X4 Constant-Q, wavelets and the cochlea: octave-nested arrays as a spatial wavelet
  tree; a frequency-invariant beam as a constant-Q filter bank.
- TW-X5 Neuroscience: the Jeffress model (1948), the barn owl's nucleus laminaris (Carr &
  Konishi 1990), the mammalian debate (slope coding); the precedence effect.
- TW-X6 Signal processing: GCC-PHAT (Knapp & Carter 1976), TDOA localisation, matched
  filtering and pulse compression (chirp radar, bat echolocation); fractional-delay filters
  and the Farrow structure (Laakso et al. 1996); filter-and-sum and STFT beamforming.
- TW-X7 Optics: the time-domain view of diffraction (a femtosecond pulse through a slit
  arrives smeared off-axis; "spatio-temporal coupling"); a grating's spectral angular
  dispersion is beam squint (CD rainbows, already in X23, here as the hyperbola).
- TW-X8 Radio direction finding by pseudo-Doppler (commutated antenna rings) and the Leslie
  (P88) as a rotating source rather than a rotating sensor.
- TW-X9 Ultrasound imaging's dynamic focusing and synthetic aperture sonar/radar: an array
  built in time by moving one element.
- TW-X10 Loudspeaker design: power response, directivity index curves and "constant
  directivity" horns; the room's sound as the speaker's power response.

## 8. Things to hear (TW-H)

- TW-H1 **Tone against click on the same walk.** A 1 kHz tone round the demo array: swells
  and clean silences. Then a click train on the same walk: on-axis a crisp click,
  off-axis a quieter buzz/rattle of steady loudness (within ~2 dB of −9 dB, checked) and
  no silences. The surprise is the missing nulls. (Off-axis smear must exceed a few ms to
  sound like a rattle rather than a duller click: demo array at 30° is 1.75 ms, borderline;
  use 16 elements or wider spacing, **doubt** until rendered.)
- TW-H2 **Duller, not quieter.** A side talker through a delay-and-sum beam, then through a
  frequency-invariant beam with the same broadband attenuation: muffled vs same voice,
  quieter. Use a large virtual array to make the contrast clean, then say what a headband
  can do (invariance only above ~2–4 kHz). (Equal-loudness matching is needed or it is
  unfair; **doubt** on how strong the effect is with real speech.) [HP]
- TW-H3 **Phase vs delay on a click from the target**: crisp click vs a thud with a soft
  tail (energy −6.2 dB, checked). (**doubt**: for N = 8 the tail may read only as "duller";
  try speech too: phase-steered speech from the side should sound band-passed, 1.1–2.9 kHz,
  which is surely audible.) [HP]
- TW-H4 **Steering Doppler**: a beam swept fast across a talker (50 ms on a 2 m line) gives
  an audible glide; the same sweep over 1 s does not; a jump in delays clicks, a crossfade
  does not.
- TW-H5 **Envelope ITD**: a 4 kHz pure tone with an ITD stays centred; the same carrier
  amplitude-modulated at 125 Hz with the same envelope ITD moves to the side.
  (Psychoacoustics with individual variation; **doubt** for some listeners.)
- TW-H6 **The spinning mic**: a whistle through a virtual rotating mic: a vibrato whose
  phase moves as the whistle moves (31 cents at the numbers above: clearly audible).
- TW-H7 **The lagging null**: the vacuum cleaner breathing back each time it moves, with
  slow vs fast adaptation. [HP]
- TW-H8 **Dry treble, wet bass**: a talker in a reverberant room through a delay-and-sum
  array: the room's tail turns boomy. (**doubt**: needs a simulated room; the effect is
  real but may be subtle at DI differences of a few dB.) [HP]
- TW-H9 **The bat call slowed 20×**, with its searchlight drawn widening during the sweep.

## 9. Transitions (TW-T)

- TW-T1 P76's click fan for one angle → the angle swept, rows stacked → the angle × time
  bowtie (TW-P1) → each row Fourier-transformed → the beam map (TW-P2, P45) → one row lifts
  into the polar plot.
- TW-T2 A tone's polar plot (P40) with its nulls → the band slider widens → nulls fill into
  the plateau (TW-P3) → the plateau height is the ghost sphere of P62, which rises out of it.
- TW-T3 Bowtie → aperture shrinks with f → a single vertical bar (TW-P7) → zoom into two
  close dots: the bar is the cardioid's box (TW-P6).
- TW-T4 P75's sliding tapes → slide one tape over another and sum the products → the
  cross-correlation curve (TW-P9) → run the slide for every delay at once: the Jeffress
  ladder (TW-P10) → the ladder bends round a head.
- TW-T5 Phase-steered fan with tails (TW-P4) → true delays: every line pivots on one point
  → the prism's hyperbola straightens into a vertical ridge (TW-P2) → P80 folds white.
- TW-T6 The HRIR image's first-arrival ridge (TW-P11) lifts off as a curve and becomes the
  Woodworth path (P111); the pinna echoes behind it become P116's folds.
- TW-T7 The coin's shadow (TW-P5) seen edge-on is a line, and its half ellipse becomes the
  line's box (P76): two apertures, one idea.

## 10. Endings (TW-E)

- TW-E1 **The bowtie and the bar.** The ideal directional headphone's angle × time image is
  one bright bar (every direction a click, only the front loud); the real one is drawn
  frequency band by band: a box (differential) below ~2 kHz, a shrinking bowtie above,
  ghosts held off by the 2.14 cm spacing. The design in one picture. [HP]
- TW-E2 **Find, then listen**: a café; the cross-correlation spike finds the talker, the
  beam turns with true delays, the voice clears, side talkers dull. The headphone loop end
  to end, in time. [HP]
- TW-E3 **The click from Q36, run backwards**: the off-axis rattle replayed in reverse from
  the array becomes N clicks that meet at the listener as one: a beam is a meeting in time.
- TW-E4 **A tone has a pattern; a voice has a film**: the last frame stacks a sentence's
  spectrogram at every angle round the array, and the ledger's λ/L is seen as the
  slope of the dark curtain.
- TW-E5 **Two ladders**: the owl's Jeffress ladder beside the headband's bank of beams,
  both lit at the same rung by the same voice.

## 11. Crossings (TW-K)

- TW-K1 **TW-P2's hyperbolas on Mus P46 (ψ-strip) and P80 (sound prism).** Because H depends
  on f·u only, the ψ-strip is the beam map read along one hyperbola; phase steering puts
  the ridge on u = f₀u₀/f, which *is* the prism's rainbow drawn as a curve, while true
  delay stands it up vertically. *Proves* D9 for any line array (regular or not) and the
  squint law sin θ ∝ 1/f with no algebra beyond "only the product matters".
- TW-K2 **TW-P3's plateau on Cin/Phy P62 (balloon and ghost) and Prob P28 (two walks).** The
  click's off-axis energy is 1/N at every angle where copies do not overlap: the ghost
  sphere drawn directly, with no interference at all; a tone rearranges the same paint into
  lobes and nulls (P64), and widening the band averages the arrangements back to flat.
  *Proves* the budget (D4) a third way, with cross terms killed by separation in time
  instead of averaging over the sphere (P63) or randomness (P28).
- TW-K3 **TW-P6's box on Comb P96 (Pascal with signs) and Ana/Comb K5 (n-fold root).** n
  equalised differences are n boxes convolved (a B-spline), whose area is the product of
  the box lengths (T_i + d cos θ/c): the cosⁿ family and every first- and second-order
  pattern read as an area; the boxes' tininess is the (kd)ⁿ bass loss. *Proves* why
  differential patterns do not change with frequency and why their price is per order.
  [HP]
- TW-K4 **TW-P9's PHAT on LA P101 (whitening).** PHAT divides each frequency by its own
  strength before correlating, as Γ^{−½} squashes the noise cloud before matching: both
  make the matched filter fair. *Proves* GCC-PHAT is whitening in frequency, the same move
  as superdirective design in space. [HP]
- TW-K5 **TW-P5's coin shadow on P41 (piston sweep) and M29.** The half ellipse's length
  2a sin θ/c sets where the spectrum's first zero lands: 2J₁(x)/x = 0 at x = 3.83, i.e.
  sin θ = 1.22 λ/D. *Proves* the piston's Airy number from a shadow, where the map only
  states it.

## Notes for the weavers

- Strongest here: TW-P1 + TW-P2 (one picture holding every polar plot, and the reason beam
  width ∝ 1/f for every array), TW-P3 (the missing nulls: a genuine surprise the viewer
  can predict wrong), TW-P6 (the cardioid is a box: the cleanest time-domain picture in
  the set, and the headphone's main tool), TW-P9 (how a headphone knows where to aim).
- Concept order: TW-P1 needs "a click is an impulse" (thing first, then the name) and the
  FT the viewer has; it fits right after P75/P76. TW-P3 needs D (P62) for its payoff.
  TW-P4 needs the Hilbert tail only as a picture; say "a fixed phase shift smears a click"
  and leave the formula off screen unless asked.
- Phasor: the angle × time image and the beam map are `ctx.field` scene-local types (map
  appendix, lacks 5 and 8); TW-P6 is traces plus `geo.ParametricCurve`; TW-P11 needs HRIR
  data or a head-scattering solver (lacks 9); TW-P5 needs a 3-D disc with a swept chord.
  All need script-written WAVs for sound (lacks 8).
