# Round 2, lens: computer scientist / builder (a fresh outsider)

The question this lens keeps asking: **what computes this, and what does it cost to run?**
The map has the physics of the sum Σ wₙ e^{inψ} from every side, but no machine that
evaluates it: nothing about samples, a clock, a program, a latency budget, search, learning,
or bits. A directional headphone is that sum running on four sample streams in a couple of
milliseconds. This file adds only what the map lacks. Ids are prefixed `CS-`; map ids are
cited where an idea builds on one. **[HP]** = directly useful for the headphones.

Numbers were computed with NumPy (c = 343 m/s, fs = 48 kHz unless stated); the scripts are in
`round2/builder_checks/cs1.py … cs8.py` (one per topic, named in brackets). "(check)" marks
history or product facts not computed here.

Bridges this lens needs (introduce before use, cheap): **a sample** ("the computer measures
the pressure 48 000 times a second; one measurement is a sample", one phrase, the Signals
course has it); **a delay line** (a list you read from further back); **gradient descent**
(built from the ODE course: "roll downhill" is dw/dt = −∇J, a first-order linear ODE when J
is a quadratic bowl); **Euler's step** (one line: replace dt by a small finite step);
**argmax** (one phrase: "the direction where the output is loudest").

---

## 1. Opening questions (CS-Q)

- CS-Q1 **The one-line program.** Your laptop receives four streams of 48 000 numbers a second
  from four mics on two earcups. Write the program that outputs only the voice in front. How
  many lines? (One: y[n] = Σₘ Σₖ hₘ[k] xₘ[n − k]. The whole video is about choosing the h's.)
  [HP]
- CS-Q2 **Faster than sound crosses your head?** Sound takes 0.52 ms to cross 18 cm of head
  and 5.8 ms to come from a talker 2 m away. Your headphones must hear, decide and replay in
  about 2 ms. Predict: is that enough time to compute a beam? (Yes, easily: 4 mics × 64 taps is
  12.3 million multiply-adds a second; the limit is waiting, not computing; see CS-P1.) [HP]
- CS-Q3 ★ **Round to 2 or to 3?** A cardioid from a 2 cm pair needs the rear mic delayed by
  2.80 samples. Computers delay by whole samples. Round to 3, or to 2: which pattern do you get?
  (Neither is a cardioid: 3 gives no null at all (D 2.90, rear 29 dB down); 2 gives a null at
  135.6° and D 3.48, a better D than the cardioid's 3.) [cs1] [HP]
- CS-Q4 ★ **Find the talker by brute force.** Point the beam in every direction, one after
  another, and keep the loudest. What shape is the map of "loudness against where I pointed",
  and why is it the beam pattern itself, mirrored? (For one source |a(θ)ᴴa(θₛ)|² is symmetric
  in θ and θₛ, checked exactly for 8 mics at λ/2.) [cs5] [HP]
- CS-Q5 **Let it learn.** Give the headphones one rule: "make your output as quiet as possible,
  but never change the sound from the front." Start them as an omni. What do they become, and
  how fast? (A 2 cm pair with −20 dB mic hiss learns D = 3.83, the optimum is 3.85, in about
  twenty snapshots.) [cs4] [HP]
- CS-Q6 **Store the weights in 8 bits.** The superdirective 4-mic weights are numbers like
  36 + 56i and −33 − 58i. Round them to 8-bit integers: what happens to the beam? (D 15.8 → 2.7
  for 2 cm spacing; at 16 bits it holds at 15.8.) [cs3] [HP]
- CS-Q7 **Two earbuds, two clocks.** True-wireless earbuds each run their own 48 kHz clock,
  20 parts per million apart. After one minute, where does the beam made from both ears point?
  (Nowhere real: they have slipped 1.2 ms, more than the 0.52 ms any sound can take to cross the
  head.) [cs5] [HP]
- CS-Q8 **How long to learn a room?** Before the headphones can null the café, they must
  measure it. How many snapshots of four mics is enough? (About 2N: 5 snapshots cost 3 dB, 40
  cost 0.3 dB; at 750 snapshots a second per frequency band, a twentieth of a second.) [cs6] [HP]
- CS-Q9 **Direction, yes; distance?** An 18 cm headband can aim at a talker 1 m away. Can it
  tell whether they are 1 m or 20 m away? Predict. (No: at 8 kHz, a beam focused at 20 m still
  catches 96% of the power of one focused at 1 m. A 1.37 m array at 4 kHz can: its focus at 3 m
  is half-power from 2.1 to 5.3 m.) [cs5, cs8]
- CS-Q10 **Is there a beamformer in your brainstem?** Your two ears send spike trains along
  nerves of different lengths to rows of neurons that fire when two spikes arrive together. Is
  that a delay-and-sum array searching for the loudest direction? (Jeffress 1948; found in the
  barn owl; check details.)
- CS-Q11 **An array made of time.** Turn your head 30° while a sound plays: each ear moves
  4.5 cm. Did you just build a second array without adding a microphone? (Synthetic aperture;
  Wallach's head turn.) [cs6] [HP]
- CS-Q12 **Each bit is 6 dB.** A superdirective beam multiplies the mics' hiss by 1/WNG. How
  many bits of your 16-bit converter does a WNG of −46 dB eat? (7.6 bits: each 6.02 dB is one.)
  [cs3] [HP]
- CS-Q13 **Late is a filter.** The processed sound reaches your eardrum 1 ms after the sound
  that leaks round the cup. Is that just "a bit late", or does it change the timbre? (It is a
  two-element array in time: notches at 0.5, 1.5, 2.5 kHz.) [cs6] [HP]

---

## 2. Destinations (CS-D)

- CS-D1 ★ **A directional headphone is one line of code**, filter-and-sum
  y[n] = Σₘ Σₖ hₘ[k] xₘ[n − k], equivalently one dot product per frequency band,
  Y(f) = w(f)ᴴx(f). Every result in the video is a rule for choosing the h's (delays from the
  staircase, weights from Γ⁻¹a, loading from the hiss); its running cost is trivial (≈ 12 MMAC/s)
  and its real limit is latency (causality: wait for the last mic, L/c) and precision. [HP]
- CS-D2 ★ **Listening and finding are one computation run two ways.** Fix the beam and move the
  source: a beam pattern. Fix the source and move the beam: a search map. They are the same curve
  mirrored, so a source is found by an argmax, located only as finely as the beam is narrow, and
  a quiet talker under a loud one's sidelobe is found by nulling the loud one first (deflation).
  [HP]
- CS-D3 ★ **Learning is an ODE.** An adaptive beamformer is gradient flow on a quadratic bowl,
  dw/dt = −μP R w, so w(t) = w* + Σ cᵢ e^{−μλᵢt} vᵢ: the course's x' = Ax solved by
  eigenvectors. The noise matrix's thin directions (the multipoles that cost hiss, P103) are
  also the slow ones to learn (eigenvalue ratio 2320 for 3 mics 1 cm apart at 1 kHz); mic hiss
  both speeds them up and stops them at the diagonally loaded answer: loading is what the
  learner finds on its own. [HP]
- CS-D4 **Precision is the hidden budget, and it is one budget.** Hiss, wind, gain mismatch,
  weight rounding, converter bits and clock slip are all errors uncorrelated between mics, and
  each is multiplied by 1/WNG. A big delay-and-sum array shrugs them off (0.5 dB errors fill an
  8-mic null only to −34 dB); a superdirective one is a precision instrument (8-bit weights:
  D 15.8 → 2.7). A sample of time is 7.1 mm of position. [HP]
- CS-D5 **Small apertures know direction, not distance.** Range needs the wavefront's curvature
  across the array (sag L²/8r against λ); a head-sized device cannot measure it, a room-sized one
  can. [HP]

---

## 3. Central pictures (CS-P)

Each: **fills / moves / proves**.

- CS-P1 ★ **The whole machine (end to end)** [HP]. *Fills:* a top-down room on midnight black,
  a talker (warm hue) and three babblers; wavefront rings crossing the room to a head with four
  mic dots, two per earcup; from the dots, four sample streams drop as lollipop trains in each
  mic's hue, run through delay boxes (a short row of FIR tap bars), weight dials, one Σ node,
  and into the ear canal; along the bottom a latency ruler in ms: air 5.8 ms (2 m), block 0.67 ms
  (32 samples), fractional delay 0.08 ms, causality wait 0.06 ms (cup pair) or 0.52 ms
  (cross-head), converters (codec dependent, check). *Moves:* the viewer's "look" dial turns;
  delays and weights retune; the output trace changes from babble to the talker; the ruler stays
  under ~2–3 ms; the code line y[n] = Σₘ Σₖ hₘ[k] xₘ[n − k] writes itself beside the Σ node,
  each symbol lighting its box. *Proves:* the video's sum is a machine; 2 ms of processing is the
  same as standing 0.69 m farther away (343 m/s × 2 ms); computing is cheap, waiting is not.
- CS-P2 ★ **The clicking dial: a sampled array** [HP]. *Fills:* the 2 cm pair magnified, the
  axis between them ruled in sample ticks (20.8 µs = 7.1 mm each), a polar plot beside. *Moves:*
  the steering dial can only land on ticks: the beam jumps between five directions (44.4°, 69.1°,
  90°, 110.9°, 135.6°; endfire is unreachable); the cardioid's 2.80 samples is rounded to 3 (no
  null, D 2.90) and to 2 (null at 135.6°, D 3.48); then a fractional-delay filter (a windowed sinc
  whose taps slide under the stream) turns the dial smooth. *Proves:* a sampled array is a
  quantised array; a fractional delay is interpolation; linear interpolation keeps the cardioid's
  front/back above 47 dB up to 2 kHz but only 13 dB at 8 kHz, while a 4-tap Lagrange keeps 28 dB
  and an 8-tap windowed sinc 45 dB there. [cs1, cs2]
- CS-P3 ★ **The search map (steered response power)** [HP]. *Fills:* a polar plot centre stage,
  a talker dot on the rim; a second curve in a different hue, "output power against where I
  point". *Moves:* first the beam is fixed and the talker walks (the beam pattern); then the
  roles swap, the talker stays and the beam sweeps, and the same curve draws itself mirrored
  about the talker; a cursor climbs to the argmax; a second talker adds a second peak; a quiet
  third talker sits under the first one's sidelobe, invisible, until a null is placed on the
  loudest peak and the map is redrawn: the third peak surfaces (deflation). *Proves:* localization
  is beamforming backwards; search resolution = beamwidth, so a device can tell apart about D
  talkers; sidelobes are false peaks; deflation finds faint sources (radio astronomy's CLEAN).
- CS-P4 ★ **Rolling to the null: the learner as an ODE** [HP]. *Fills:* the weight plane of P100
  tilted back so the output power wᴴRw becomes a height: a glowing quadratic bowl, the constraint
  wᴴa = 1 a line across it; a small polar plot in a corner, a vacuum cleaner behind the listener.
  *Moves:* a bead starts at the delay-and-sum point and rolls downhill along the line; beside it
  its distance to the bottom is drawn against time and fits e^{−μλt}; the polar plot's null
  swings onto the cleaner as the bead settles. With three mics the bowl has two downhill
  directions, one steep (dipole) and one almost flat (quadrupole): the bead drops fast, then
  crawls (curvatures 0.088 and 3.8 × 10⁻⁵, ratio 2320); add −30 dB hiss and the flat floor tilts
  (ratio 85), −20 dB (ratio 9.7), and the bead stops short of the knife-edge optimum.
  *Proves:* adaptive beamforming is the linear ODE dw/dt = −μPRw from the viewer's course,
  solved by eigenvectors; time constants are 1/(μλᵢ); the costly directions are the slow ones;
  hiss is diagonal loading. [cs4]
- CS-P5 **The tower of bins (one beamformer per frequency)** [HP]. *Fills:* the four streams
  cut into short frames and transformed; 257 tiny polar plots stacked up a vertical frequency
  axis like the floors of a tower, fat red at the bottom, slim violet at the top, each floor
  with its own four weight dials and its own small 4 × 4 noise matrix Γ(f) beside it (all ones at
  the bottom, the identity near λ/2, aliased above). *Moves:* the tower turns slowly; a "frame
  length" dial: 64 samples (1.3 ms, floors 750 Hz apart, few and coarse) to 512 (10.7 ms, 94 Hz,
  fine); then the "constant width" switch picks which mics each floor uses, so the 8 kHz floor
  (central 4 mics, 2.14 cm) and the 4 kHz floor (every other mic, 4.28 cm) carry the identical
  pattern. *Proves:* a wideband beam is many narrow ones (the Fourier view the viewer already
  has); fine frequency resolution costs latency (uncertainty, Δt·Δf); true delay is a phase
  linear in the bin; a beam can be made the same at every pitch only by choosing mics per octave,
  and a headband runs out of room after about two octaves. [cs6]
- CS-P6 **The neuron** . *Fills:* a perceptron diagram: four inputs (mic dots), four complex
  weights as arrows, a Σ, a |·|² ; its "tuning curve" drawn by sweeping the input direction is
  the beam pattern. *Moves:* eight such neurons side by side become a layer whose weight matrix
  lights up as the DFT matrix (P69); their outputs feed an argmax (CS-P3); then the diagram
  morphs into Jeffress's picture: two axons entering a row of coincidence neurons from opposite
  ends, each neuron's position a delay, the row's brightest neuron the direction. *Proves:* a
  beamformer is a single linear neuron, a beam bank a layer, localization an argmax; the owl's
  brainstem built the same circuit (check details).
- CS-P7 **Bits fall off the weights** [HP]. *Fills:* the superdirective weight bars of P104 to
  scale (2 cm: |w| up to 67; 1 cm: 534), each with its binary digits as a column of lit cells;
  the pattern beside; and the unit circle of P34 with the three roots crowded inside the visible
  arc (±21° at 1 kHz, 2 cm). *Moves:* a bit-depth dial 24 → 16 → 12 → 8: at 16 bits nothing
  happens, at 8 bits the low bits go dark, the roots jump off the circle (|r| 1.09, 1.15, 0.78)
  and the pattern balloons (D 15.8 → 2.7); the same dial on a delay-and-sum weight set changes
  nothing visible. Then the converter: a 16-bit ruler whose bottom 7.6 bits sink under the hiss
  that a WNG of −46 dB lifts. *Proves:* error sensitivity is 1/WNG; superdirectivity is a
  precision instrument; clustered roots are fragile (root sensitivity); one bit per 6 dB.
  [cs3, cs8]
- CS-P8 **Two clocks drift apart** [HP]. *Fills:* two earbuds, each with its own sample grid
  ticking like a metronome, the cross-head beam drawn in front of the head as a cone. *Moves:* the
  grids slip one sample every 1.04 s (20 ppm); each slip swings the look direction 2.3°
  (about 1° every 0.46 s); after a minute the slip is 1.2 ms, beyond the 0.52 ms maximum, and the
  cone closes into nothing (cos θ > 1: the invisible region of P37); a wire through the headband
  joins the clocks and the cone holds. *Proves:* a time error is a position error (c·Δt = 7.1 mm
  per sample); cross-head beams need one clock; a cup pair on one converter chip is immune.
  [cs5]
- CS-P9 **Learning the room snapshot by snapshot** [HP]. *Fills:* a 4 × 4 heat map of the
  estimated noise matrix R̂, filling in like a long exposure; the MVDR pattern computed from it;
  an SINR-loss meter. *Moves:* snapshots arrive; the pattern wobbles then settles; the meter
  reads −4.0 dB at K = 4, −3.0 at 5, −1.8 at 8, −0.33 at 40 (Monte Carlo matches
  (K − N + 2)/(K + 1) to 0.1 dB). *Proves:* a data-driven beam needs about 2N snapshots; at 750
  snapshots a second per band, 40 take 53 ms; only if the room holds still and the target is
  silent while it learns (otherwise it learns to cancel the target). [cs6]
- CS-P10 **The commutator ring (an array made of motion)** [HP]. *Fills:* eight mics on a
  headband circle (r = 9 cm), a switch hopping round them, the selected mic's signal phase
  against the centre drawn as a moving dot on a phase dial. *Moves:* the hop makes a virtual mic
  that circles the head; its phase traces a sine of amplitude kr (0.82 rad at 500 Hz, 1.65 rad at
  1 kHz, 6.6 rad at 4 kHz, which wraps), and the sine's phase is the source's bearing; the source
  moves and the sine slides. Variant: one ear on a turning head; for a source at 30° front, a 10°
  turn drops the ITD from 261 to 176 µs; a source at 150° behind would rise. *Proves:* motion
  turns one sensor into an array (time traded for space); a head turn is a synthetic aperture
  (Wallach); pseudo-Doppler radio direction finders work this way; the 4 kHz wrap is aliasing
  again. [cs6]
- CS-P11 **Focus without range** [HP]. *Fills:* the forward axis in front of a head, with a
  focused beam (spherical delays) drawn as a bright spot on it; a power-against-range bar. *Moves:*
  the focus point walks out from 0.2 m to 20 m; for the 18 cm headband the bar hardly moves (0.96
  of peak at 20 m at 8 kHz, 0.999 at 1 kHz); swap in the 1.37 m demo array at 4 kHz focused at
  3 m and the bar becomes a hump from 2.1 to 5.3 m. *Proves:* distance needs the wavefront's sag
  across the aperture; the headband is a direction finder, not a range finder. [cs5, cs8]
- CS-P12 **The leak and the beam, a two-tap array in time** [HP]. *Fills:* the ear canal
  receiving two copies: the passive leak round the cup (now) and the processed beam (τ later),
  drawn as two arrows at each frequency on a small phasor dial, and the spectrum at the eardrum.
  *Moves:* a latency dial 0.5 → 5 ms; the second arrow turns 2πfτ, the comb's notches slide down
  (1 ms: 0.5, 1.5, 2.5 kHz; 5 ms: every 200 Hz from 100 Hz); a leak-level dial deepens or flattens
  the ripple (leak −10 dB: 5.7 dB ripple; −20 dB: 1.7 dB, from the headphone notes). *Proves:*
  latency is a comb filter, the first picture of the video (two sources, P2/P10) inside the
  ear; a short delay or a quiet leak, pick one. [cs6]

---

## 4. Ways of seeing (CS-W)

- CS-W1 **The beamformer as a program**: delays are buffer indices, weights are multiplies, the
  sum is a loop; a beam bank is a matrix-vector product; per band it is one dot product. [HP]
- CS-W2 **The beamformer as a neuron**: beam pattern = tuning curve (receptive field); a bank =
  a layer; localization = argmax; training = gradient descent; the DFT fan = a layer with
  orthogonal weights. (Analogy only: attention scores in a transformer are dot products of a
  query with keys, a beam pattern over keys.)
- CS-W3 **Delay as interpolation**: a fractional delay is resampling between samples; the ideal
  kernel is a shifted sinc; linear interpolation is a 2-tap low-pass (−0.76 dB at 8 kHz for
  0.8 of a sample), which is why it fails high. [cs2]
- CS-W4 **One error budget**: hiss, wind, gain mismatch, weight rounding, converter bits and
  clock jitter are each "independent noise per mic", and the beam multiplies every one by
  ‖w‖²/|wᴴa|² = 1/WNG. [cs3] [HP]
- CS-W5 **Localization as optimisation**: the search map is a non-convex landscape; sidelobes
  are local maxima, grating lobes are exact ties (no algorithm can break them), and the grid
  needs only about D look directions (one per beamwidth; finer is wasted work). [HP]
- CS-W6 **Adaptation as dynamics**: weights are a state, the noise matrix is the system matrix,
  the step size is Euler's step: discrete LMS is Euler's method on dw/dt = −μPRw, stable only
  for μ < 2/λ_max, the stability rule of explicit Euler from the ODE course. [cs4]
- CS-W7 **Newton = whitening = recursive least squares**: multiplying the gradient by R⁻¹
  makes every eigen-direction equally fast (all modes converge in ~2N steps); that R⁻¹ is the
  whitening of P101. The best beam and the fastest learner use the same matrix. [HP]
- CS-W8 **Time is position**: every clock or delay error δt is a microphone moved by c·δt
  (20.8 µs ↔ 7.1 mm); calibration and synchronisation are the same job as building the array
  accurately.

---

## 5. The math (CS-M)

- CS-M1 **Filter-and-sum**: y[n] = Σₘ Σₖ hₘ[k] xₘ[n − k]; per frequency Y = Σₘ Hₘ(f)Xₘ(f) =
  w(f)ᴴx(f) with wₘ = conj Hₘ(f); a delay τ is e^{−i2πfτ}; a fractional delay
  hₘ[k] = sinc(k − fsτ)·window. Worked: 2 cm endfire pair, τ = d/c = 2.80 samples; integer
  delays reach cos θ = 0.357m (m = −2…2): 135.6°, 110.9°, 90°, 69.1°, 44.4°; rounded cardioid
  α = cT/(cT + d): T = 2 → α 0.417, D 3.48, null 135.6°; T = 3 → α 0.517, D 2.90, no null.
  [cs1] [HP]
- CS-M2 **Steered response power and its symmetry**: P(θ) = w(θ)ᴴR w(θ); one source,
  R = aₛaₛᴴ, P(θ) = |a(θ)ᴴaₛ|² = |aₛᴴa(θ)|²: the search map equals the beam pattern steered at
  the source. GCC-PHAT for a pair: divide the cross-spectrum by its magnitude, keep only phase,
  invert: a sharper peak (speech-band noise, 18 cm pair, source at 40°: half-width 289 µs →
  151 µs; peak 338.5 µs, true 337.3 µs, angle 40.2°). Timing needed per degree at broadside:
  18 cm, 9.2 µs = 0.44 samples (the ear's ~10 µs!); 2 cm, 1.02 µs = 0.049 samples, so a cup
  pair must interpolate the correlation peak. [cs5, cs7] [HP]
- CS-M3 **LMS as an ODE**: minimise J(w) = wᴴRw subject to aᴴw = 1; projected gradient flow
  dw/dt = −μPRw, P = I − aaᴴ/‖a‖²; w(t) = w* + Σᵢ cᵢe^{−μλᵢt}vᵢ (eigenvalues of PRP on the
  constraint plane); LMS replaces R by one snapshot xxᴴ and dt by a step (Euler). Two-mic form
  (back-to-back cardioids, P106): dβ/dt = −μ(E|C_B|²β − E[C_F C_B*]) ⇒
  β(t) = β* + (β₀ − β*)e^{−μE|C_B|²t}, the integrating factor written beside it. Worked: 2 cm
  pair, 1 kHz, endfire, diffuse noise + −20 dB hiss: learned D 3.83 vs optimum 3.85 at WNG
  −8.5 dB, time constant ≈ 21 snapshots at μ = 0.5. 3 mics 1 cm: mode curvatures 0.088 and
  3.8 × 10⁻⁵ (ratio 2320); with −30 dB hiss ratio 85, −20 dB 9.7. [cs4] [HP]
- CS-M4 **Learning from K snapshots**: R̂ = (1/K)Σ xₖxₖᴴ; MVDR from R̂ loses on average
  (K − N + 2)/(K + 1) of the best SINR (Reed–Mallett–Brennan; target absent while learning).
  Worked N = 4 (Monte Carlo, 3000 trials): K = 4 −4.0, 5 −3.0, 8 −1.75, 16 −0.83, 40 −0.33 dB,
  all within 0.02 dB of the formula. [cs6] [HP]
- CS-M5 **Error sensitivity**: independent per-mic errors of power σ² add output power σ²‖w‖²
  against signal |wᴴa|², i.e. σ²/WNG; bits lost = −WNG(dB)/6.02 (−16 dB: 2.7 bits; −32: 5.3;
  −46: 7.6). Worked: 8 mics at λ/2, 0.5 dB rms gain errors: the first null fills to −34.0 dB
  (σ²/N predicts −33.8); 1 cm cardioid at 500 Hz with a 0.5 dB error: front/back 10.5 dB (rear
  residue 0.056 against front 0.183). 4-mic endfire optimum at 1 kHz, 2 cm (D 15.8, WNG −40 dB):
  12-bit weights D 15.7, 8-bit 2.7; at 1 cm (D 16.0, WNG −58 dB): 16-bit 15.9, 12-bit 9.7,
  8-bit 7.1. [cs3, cs8] [HP]
- CS-M6 **Clocks**: slip after time t is (Δf/f)·t; 20 ppm at 48 kHz slips one sample per 1.04 s;
  angle error of an 18 cm broadside pair per sample: arcsin(cΔt/d) = 2.3°; 1° after 0.46 s;
  1.2 ms after 60 s > d/c = 0.52 ms. [cs5] [HP]
- CS-M7 **Latency arithmetic**: causality forces a bulk delay of at least the aperture's travel
  time L/c (2 cm 0.058 ms, 15 cm 0.44 ms, 18 cm 0.52 ms) plus half the interpolator length
  (8 taps ≈ 0.08 ms) plus one block (32 samples 0.67 ms) plus converters (check); leak + late copy
  = 1 + g e^{−i2πfτ}, notches at (m + ½)/τ; frame length vs bin width fs/Nfft (64: 1.3 ms,
  750 Hz; 128 at 16 kHz: 8 ms, 125 Hz; 512 at 48 kHz: 10.7 ms, 94 Hz). [cs6] [HP]
- CS-M8 **Ring phase modulation**: a mic at angle φ on a ring of radius r sees phase
  kr cos(φ − θₛ); hopping round the ring traces a sine whose phase is θₛ; unambiguous only while
  kr < π (r = 9 cm: below ~1.9 kHz). [cs6]

---

## 6. Cases (CS-C)

- CS-C1 Sample rate as resolution: 48 kHz (7.1 mm, a 2 cm pair spans 2.8 samples, 5 integer
  directions) vs 192 kHz (1.8 mm, 11.2 samples). [cs1] [HP]
- CS-C2 A wired headband (one clock, cross-head beams possible) vs true-wireless earbuds (two
  clocks: per-ear pairs only, unless they re-synchronise continually). [cs5] [HP]
- CS-C3 Float DSP vs 8-bit microcontroller: delay-and-sum works on both; the superdirective
  4-mic beam needs ≥ 12–16-bit weights. [cs3] [HP]
- CS-C4 Search-and-listen devices: a smart-speaker ring (search the wake word's direction, then
  beam), a conference ceiling array tracking the talker, an acoustic camera (search over a 2-D
  grid = an image). [HP]
- CS-C5 Learning with and without the target talking: noise-only training reaches the RMB
  curve; training while the target talks, with a slightly wrong steering vector, teaches the
  beam to null the target (signal cancellation; magnitude check) — hence "freeze while the
  talker speaks". [HP]
- CS-C6 Big machines: 1000-microphone arrays (MIT LOUD, 1020 mics, check), radio telescopes
  that beamform in software (LOFAR, SKA, check): the same one line at petabit rates.
- CS-C7 Two frame lengths for a hearing device: 64 samples at 48 kHz (1.3 ms, coarse 750 Hz
  bands, fine for 4 mics) vs 512 (10.7 ms: fine bands, audible lateness). [cs6] [HP]
- CS-C8 Three talkers, four mics: one beam and three nulls, the full budget N − 1; a fifth
  talker cannot be nulled. [HP]

---

## 7. Connections (CS-X)

- CS-X1 Jeffress's delay-line coincidence model (1948) and the barn owl's nucleus laminaris
  (Carr and Konishi, 1990; check): the brain's steered response power.
- CS-X2 Neural beamformers: a network estimates which time-frequency bins are speech, those bins
  give R for speech and noise, and MVDR does the rest (mask-based beamforming, ~2016, check).
- CS-X3 Gradient descent on a quadratic = a linear ODE; LMS (Widrow–Hoff 1960) = stochastic
  Euler; RLS = Newton = whitening; explicit-Euler stability μ < 2/λ_max.
- CS-X4 CLEAN (Högbom 1974, radio astronomy, check) and matching pursuit: find the brightest
  peak, subtract its beam, repeat = deflation in the search map.
- CS-X5 Pseudo-Doppler and Watson-Watt radio direction finders; synthetic-aperture radar and
  sonar; Wallach's head turn (1940).
- CS-X6 Clock synchronisation (word clock in studios, PTP on networks, GPS time); fractional
  delay and the Farrow structure (polyphase interpolation).
- CS-X7 Floating vs fixed point, Wilkinson's polynomial (clustered roots are ill-conditioned),
  condition number as "bits lost".
- CS-X8 Tracking: a Kalman filter on the search map's peak for a walking talker; an IMU feeding
  the steering so the beam holds still in the room while the head turns. [HP]

---

## 8. Things to hear (CS-H)

- CS-H1 **The latency comb**: a voice through leak + processed copy at 0.5, 1, 2, 5 ms delay,
  leak at −10 dB: a hollow flange whose notches slide down as latency grows; then leak at −30 dB:
  almost gone. [HP]
- CS-H2 **The clicking dial**: a talker walking round a 2 cm pair whose look can only take five
  integer-delay settings: the voice jumps in and out; switch on fractional delay: it follows
  smoothly. [HP]
- CS-H3 **The learner converging**: a voice in front, a vacuum cleaner behind; the adaptive beam
  starts omni and the cleaner fades in about a tenth of a second (fast mode); with three mics, a
  low hum from the side fades much later (slow mode), time compressed and said so. [HP]
- CS-H4 **Bits falling off**: the voice through the 4-mic superdirective beam at 16 bits
  (babble low), then 12, then 8: the babble pours back in. [HP]
- CS-H5 **Two clocks**: a cross-head beam on a talker while the earbuds' clocks slip (a minute
  compressed into ten seconds): the talker drifts off and a neighbour drifts in. [HP]
- CS-H6 **The sonar sweep**: the search beam sweeps round a party; output power sonified as a
  soft tone whose loudness follows; it swells at each talker; after deflation a faint fourth
  talker's swell appears. [HP]
- CS-H7 **The ring**: a tone heard through a commutated 8-mic ring: a wobble whose phase shifts
  as the source walks round.

---

## 9. Transitions (CS-T)

- CS-T1 The chain of arrows (P14) becomes the program: each arrow is one multiply wₙxₙ, laying
  them tip to tail is the loop's +=, and the code line writes itself under the chain.
- CS-T2 Beam pattern → search map: the two dots swap roles (source stops, beam starts moving)
  and the curve redraws itself mirrored, without a cut.
- CS-T3 The weight-plane ellipse (P100) tilts back into a 3-D bowl (the quadratic form becomes
  height); a bead drops in; its track unrolls into the e^{−t} plot of the ODE course.
- CS-T4 The delay-and-sum tapes (P75) zoom into one tape until its sample lollipops show; the
  needed delay lands between two samples and the interpolation kernel slides in.
- CS-T5 The angle × frequency beam map (P45) is sliced into rows; each row lifts into a polar
  plot and the plots stack into the tower of bins.
- CS-T6 The towering weight bars of P104 zoom into one bar, which becomes a column of binary
  digits; the low digits go dark one by one.
- CS-T7 Zoom out from the cardioid builder (P90): the two dots become one earcup, the earcup a
  head, the head a room, and the machine of CS-P1 assembles around it.

---

## 10. Endings (CS-E)

- CS-E1 **The program**: the video collapses into about ten lines of pseudocode (frame → bins;
  search the map; pick the look; w = (Γ + μI)⁻¹a; learn R while the talker is silent; null the
  loudest; common gain to both ears; out in ≤ 2 ms); each line lights the picture it came from.
  "That is the whole headphone." [HP]
- CS-E2 **The cocktail party played as an algorithm**: a party seen from above; the device
  searches (peaks rise), the person looks (the beam lands), three nulls deflate the three
  loudest neighbours, the learner settles, one voice steps forward; a meter per step in dB;
  honest numbers (a few dB below ~1 kHz). [HP]
- CS-E3 **The brain did it first**: the machine of CS-P1 morphs into the owl's delay lines and
  coincidence neurons; "your brainstem runs the search map; the headphone is a second one you
  can program". 
- CS-E4 **The spec sheet**: the ledger rewritten as the builder's requirements: aperture and
  frequency → D; mic hiss → WNG floor; 0.5 dB matching; ≥ 16-bit weights for superdirective
  beams; one clock; ≤ 2–3 ms; ~2N snapshots to learn. The viewer could now write it. [HP]
- CS-E5 **Run backwards once more**: the learned listening weights, played out of the same
  positions as speakers, would throw a beam back at the talker (reciprocity, P82): finding,
  listening and speaking are one dot product read three ways.

---

## 11. Crossings (CS-K)

- CS-K1 **Builder's learning bowl on LA's eigen-cliff (P102, P103) and whitening (P101).** The
  bowl's curvatures are the noise matrix's eigenvalues: the plateau directions are learned at
  once, the cliff directions (the multipoles that cost hiss) crawl. Whiten the bowl with R^{−½}
  and it becomes round: every direction learns equally fast (Newton, RLS), and the bottom is the
  matched filter. *Proves:* the optimal beam and the optimal learner use the same matrix, and the
  noise bill and the learning time are one number, 1/λ_min. [HP]
- CS-K2 **Builder's search map on Prob's speckle (P12) and extremes (W20).** In a reverberant
  room the search map is speckle with true talkers on top; the tallest of M ≈ D false peaks is
  about ln M times the mean, which sets the threshold for "there is a talker here". *Proves:*
  detection needs peaks well above ln D × the floor; a small array (few cells) is fooled less
  often but resolves less. [HP]
- CS-K3 **Builder's clock slip on Geo's cone of confusion (P112) and the window (P37).** Each
  slipped sample turns the cross-head pair's cone by about 2.3°; once the slip passes d/c the
  cone needs cos θ > 1 and leaves the window of real directions. *Proves:* time error is steering
  error, and too much of it steers the beam into directions that do not exist. [HP]
- CS-K4 **Builder's latency comb on Dual's image source (P10).** The leak and the processed copy
  are a source and its image: a latency τ is a mirror c·τ/2 away (1 ms: 17 cm, about a head).
  *Proves:* the headphone's own lateness is the two-source comb of the video's opening, heard
  inside the ear. [HP]
- CS-K5 **Builder's rounded weights on Ana's Schelkunoff circle (P34, P35).** The superdirective
  roots crowd inside the visible arc (−12°, 3.8°, 17.2° within ±21° at 1 kHz, 2 cm); 8-bit
  rounding throws them off the circle (|r| 1.09, 1.15, 0.78) and the exact nulls vanish.
  *Proves:* superdirective fragility is root sensitivity of clustered roots (Wilkinson), the same
  fact as 1/WNG seen on the circle. [cs8] [HP]

---

## 12. For the headphones (builder's checklist, all computed above)

- Fractional delays: linear interpolation is enough below ~2 kHz; use a 4–8-tap interpolator
  for the cup pairs up to 8 kHz (front/back 28–45 dB at 8 kHz vs 13 dB linear).
- Integer-sample shortcut for a 2 cm pair at 48 kHz: T = 2 samples gives a supercardioid-like
  pattern (D 3.48, null 135.6°) with no interpolator at all.
- One clock for all four mics if the two cups are combined; true-wireless earbuds can only do
  per-ear pairs without continuous re-sync (1° error every ~0.5 s at 20 ppm).
- Weights for loaded superdirective beams at ≥ 16 bits (or float); 12 bits already costs at
  1 cm spacing.
- Bulk latency floor is tiny (0.06 ms per cup pair, 0.52 ms cross-head); keep frames ≤ 64
  samples at 48 kHz; budget 2–3 ms total.
- Learn the noise matrix from ~40 noise-only snapshots per band (≈ 50 ms), frozen while the
  target talks.
- The headband cannot range talkers; use direction only (IMU-held look, or argmax of the
  search map with a threshold above the speckle floor).
