# Round two: Eigen-pictures (sub-lens of the linear algebraist)

Lens question: the eigenvectors of Γ (the diffuse-field sinc matrix) and of nearby operators,
drawn as *beams*: what does each one look like, sound like, cost; how does the set of them
change with size, frequency, shape and dimension; what is the opposite, the other scale, the
film run backwards. Only additions to `map.md`. Ids `EG-`. Map ids cited as in `map.md`.

Every number here was computed with NumPy/SciPy (scripts in the session scratchpad; c = 343 m/s,
Γ_mn = sin(k|x_m − x_n|)/(k|x_m − x_n|), 3-D diffuse field, free field unless a head is named).
**[HP]** = useful for the directional-hearing headphones.

## Corrections and sharpenings for the map (found while checking)

- **The quadrupole eigen-beam is P₂(cos θ), not cos²θ** (affects P103, D23, H25). For three
  close mics the third eigenvector is (1, −2, 1)/√6 to four decimals, but it carries a hidden
  admixture of 0.045(kd)²·(1, 1, 1). That admixture is invisible in the weight bars and decides
  the pattern: the eigen-beam is (3cos²θ − 1)/2, with nulls at **54.74°** (checked 54.737°)
  and a girdle at 90° of −½ (half height, inverted phase). The bare stencil (1, −2, 1) gives
  cos²θ, which is not orthogonal to the monopole over the sphere. Draw the eigen-beam, not the
  stencil.
- **"About 2L/λ + 1 modes"** made exact: the number of eigenvalues above half the plateau is
  **exactly 2L/λ with L = Nd** in every case tried (N = 8 to 64, d = λ/16 to λ/4). Above 1 % of
  the plateau there are 2 to 3 more; the "+1" belongs to small arrays, where the monopole is
  always there. The plateau height is λ/(2d), and the trace is always N.
- **What the eigenvalue is**: λᵢ·(2d/λ) = **the fraction of the eigen-beam's pattern energy
  that falls inside the window of real directions** (checked to 4 digits for 11 modes). A
  cliff mode keeps its light in the invisible region (P35, P37).

---

## 1. Opening questions (EG-Q)

- EG-Q1 Eight microphones in a row: how many *different* things can they hear? Eight? (At 1 kHz on a 17 cm headband, one cheaply, two at a pinch; at 8 kHz, eight.) [HP]
- EG-Q2 Wiggle a row of eight speakers in every pattern you like. How many patterns actually reach the back of the room, and where do the others go?
- EG-Q3 Is there a way to drive eight speakers so they are loud at arm's length and silent across the room? (Yes: the last eigen-beams. Personal sound zones use it.)
- EG-Q4 A microphone array may pick any weights at all. Which pattern would it pick first, and which would it never pick?
- EG-Q5 Turn the pitch up slowly under a fixed headband: at what moments does it gain a new way of listening? Can you hear the moment? [HP]
- EG-Q6 Everyone draws the quadrupole as a four-leaf clover. Where are its silences really? (54.7°, the "magic angle" of NMR.)
- EG-Q7 Let a beamformer learn from the noise around it. What does it learn in the first millisecond, and what will it still not know in a thousand years? [HP]
- EG-Q8 Listen, then play back what you heard, reversed in time; listen again; repeat. Where does the beam end up pointing, if nobody told it where the talker is?
- EG-Q9 Build a soap bubble of microphones the size of a head. At what pitch does it go deaf to plain loudness? (1.9 kHz, unless the bubble is solid, like a head.) [HP]
- EG-Q10 Two ears, two numbers: the sum and the difference. Which one hears more of the room's noise? Does the answer change with pitch? (It swaps at 953 Hz.) [HP]
- EG-Q11 How many talkers in front of you (±30°) can a headband tell apart without paying in hiss? (1 at 2 kHz, 2 at 4 kHz, 4 at 8 kHz.) [HP]
- EG-Q12 A wave hits a string, a drum, a room: each has modes. Does the *sky* have modes?

## 2. Destinations (EG-D)

- EG-D1 **The eigen-beams are the standing waves of the sky.** Ordered by eigenvalue, eigen-beam n has exactly n nulls inside the window of real directions (checked for n = 0 to 10), like the n-th mode of a string. For a tiny array they are the Legendre polynomials Pₙ(cos θ), i.e. the multipoles drawn correctly (zonal spherical harmonics); for a long one they are Slepian's prolate spheroidal beams; one family morphs into the other as spacing grows.
- EG-D2 **Each eigenvalue is a fraction of light inside the window**, times λ/(2d). The plateau modes put all their light into real directions and radiate; the cliff modes put it into directions that do not exist and only slosh air near the array. The cliff at 2L/λ is where the light moves out of the window.
- EG-D3 **D is a sum over eigen-beams; so is the bill.** With qᵢ the eigen-beam normalised to unit average power, D_max = Σ|qᵢ(u₀)|² (each beam's height in the look direction, squared) and the hiss is Σ|qᵢ(u₀)|²/λᵢ. Uzkov's N² at endfire is 1 + 3 + 5 + … because the Legendre beam n stands 2n + 1 high (squared) at its tip; broadside only gets the even ones (1, 1, 2.25, 2.25, 3.52 for N = 1 to 6, matching M19's 2.25). **Superdirectivity, defined: using an eigen-beam past the cliff.** [HP]
- EG-D4 **The eigenvalue budget is fixed at N** (the trace: each mic hears unit noise). Frequency only redistributes it: at low pitch the monopole holds almost all of it, the modes climb out one by one as the pitch rises, all stand level at 1 at the λ/2 pitch (Γ = I), and the level returns at every multiple of it (d = λ, 3λ/2, …).
- EG-D5 **A learning beamformer is the viewer's ODE x' = −(Γx − a), and its eigenvectors are the eigen-beams.** Each mode converges as e^{−λᵢt}: the cheap beams arrive at once, the cliff beams never. Stopping early is the same soft cut as diagonal loading (D24). [HP]
- EG-D6 **Symmetry chooses the eigen-beams.** Line: even/odd prolates; ring (a headband): circular harmonics e^{imφ} in ±m pairs; sphere (a head): spherical harmonics in groups of 1, 3, 5, 7. The count is 2L/λ, ≈ 2kR + 1, ≈ (ka + 1)² respectively. [HP]
- EG-D7 (Feel) An aperture has a vocabulary: about one word per half wavelength of size. Everything it says beyond that is whispered at huge cost.

## 3. Central pictures (EG-P)

Each: **fills / moves / proves**.

- EG-P1 ★ **The concentration gauge.** *Fills*: the long periodic ψ (or u) axis of P37 across the frame, the window |u| ≤ 1 lit, one eigen-beam's |pattern|² glowing along the whole axis in its mode hue; a vertical gauge at the side reading "light inside the window"; the eigenvalue bar chart of P102 small in a corner with the current mode lit. *Moves*: step through the modes of a 32-element, 4λ line: the first eight keep all their glow in the window (gauge 100 %, 100 %, …), mode 6 starts to spill (94 %), mode 7 is 70 % in, mode 8 is 30 % in, mode 10 is 0.7 % in: its glow towers outside the window in the dark. Then hold one mode and lower the pitch: the window narrows and the gauge drains. *Proves*: eigenvalue = (λ/2d) × fraction of light in real directions; the cliff (P102) is the window's edge (P37); a cliff mode is a superdirective beam (P35) whose light is stored, not sent.
- EG-P2 ★ **The standing waves of the sky (mode gallery).** *Fills*: a column of six polar plots (or six u-strips) for the first eigen-beams of a long line, a vibrating string at the left doing its n-th mode beside each. *Moves*: the modes enter one by one, a null counter ticks 0, 1, 2, 3 …; the string and the beam share each null's position colour. *Proves*: eigen-beams are ordered by the number of silences inside real space, as modes of a string are by their nodes; the radiating ones run out at about 2L/λ.
- EG-P3 ★ **Lanterns become prolates (the spacing morph).** *Fills*: five eigen-beams of a five-mic line as 3-D balloons around the line's axis, eigenvalue bars below on a log scale. *Moves*: spacing grows from λ/50 to λ/2: at first the balloons are P₀ … P₄ (sphere, dipole, magic-angle quadrupole, …) with bars spaced (kd)² apart; they flatten and redistribute into prolate beams as bars climb; at λ/2 all bars meet at 1 and the shapes go loose (any basis is an eigenbasis; they snap to the DFT beams of P69). *Proves*: the multipoles (P103) and the prolates are one family at two sizes; the λ/2 roundness (P101) is degeneracy.
- EG-P4 **The magic-angle quadrupole.** *Fills*: the second-order eigen-beam in 3-D: two bright lobes along the axis, a dimmer girdle round the equator in opposite hue, two dark null cones at 54.7°; noise dots on a sphere around it carry the pattern's sign. *Moves*: integrate visibly: positive paint from the lobes and negative from the girdle pour into a meter that stays at zero. *Proves*: the eigen-beam is orthogonal to the monopole over the sphere (∫P₂ = 0), which is exactly why it rejects the omni part of diffuse noise; the stencil cos²θ would not.
- EG-P5 **The eigenvalue budget in glass tubes.** *Fills*: N glass tubes in a row (one per eigen-beam, each labelled by its tiny pattern), luminous liquid, a frequency dial. *Moves*: headband (N = 8, 2.14 cm), 250 Hz: tube 0 holds 7.87 of 8, the rest near empty; the dial turns: liquid pours into tube 1 (1.63 at 1 kHz), tube 2 (0.95 at 2 kHz), tubes 3 and 4 (1.48, 0.51 at 4 kHz); at 8.0 kHz all eight stand at 1; past it they slosh (1.34 … 0.67 at 12 kHz) and level again at 16.0 kHz. *Proves*: trace Γ = N; the staircase is a redistribution, not a gain; λ/2 is the level state. (Crossing with P62 and P65, the fixed-volume balloon and the flood.)
- EG-P6 **The eigenvalue braid.** *Fills*: log-log plot, frequency across, eight eigenvalue curves of the headband, a falling dashed line λ/(2d) (the plateau) and a vertical playhead that reads P102's bars. *Moves*: the playhead sweeps up in pitch; each curve rises with slope 2n until it meets the falling plateau, then rides it down; all eight knot at 1 at 8.01 kHz, unravel, knot again at 16.0 kHz. *Proves*: mode n comes online roughly when 2L/λ passes n; low notes have one mode, which is why bass is omni and why superdirectivity is the only route there.
- EG-P7 ★ **Gain bars and bill bars.** *Fills*: one column per eigen-beam (its little pattern on top), two bars each: gold "what it adds to D in the look direction" (|qᵢ(u₀)|²) and grey "what it adds to hiss" (|qᵢ(u₀)|²/λᵢ, log scale); running totals D and WNG at the side; a μ slider. *Moves*: four close mics at endfire (kd = 0.3): gold bars rise 0.93, 2.93, 5.01, 7.02 (≈ 1, 3, 5, 7) and stack into a 4 × 4 square (D 15.9); grey bars rise 0.24, 20, 6900, 8.3 × 10⁶. Switching modes on one at a time: D 0.93 → 3.85 → 8.86 → 15.9 while WNG +5.5 → −1.4 → −19.5 → −45.2 dB. The μ slider dims each column by λᵢ/(λᵢ + μ), cliff columns first. Then broadside: every odd column's gold bar is zero (an odd beam is silent at 90°). *Proves*: D_max = Σ heights², bill = Σ heights²/eigenvalue; N² = odd numbers summed (P94) mode by mode; diagonal loading is a soft truncation of the eigen-sum; endfire beats broadside because odd beams help it. [HP]
- EG-P8 ★ **The bowl and the slow valley (the learning beamformer).** *Fills*: a 2-D slice of weight space as a glowing bowl (the output-power surface), long and thin along the cliff direction; a ball (the weights); beside it the polar pattern the ball's position makes, and a clock with a log scale. *Moves*: gradient flow from rest: the ball drops down the steep wall at once (the pattern becomes a broad front-facing beam), then crawls along the flat valley; the clock races. Headband at 1 kHz, eigenvalue ratios 1 : 3.9 : 74 : 4.5 × 10³ : 6 × 10⁵ : 1.6 × 10⁸ : 8 × 10¹⁰ : 10¹⁴; if mode 1 settles in 1 ms, mode 4 needs 4.5 s, mode 6 about 43 hours, mode 8 about 3 500 years. *Proves*: the adaptive beamformer is a linear ODE that decouples in the eigen-beam basis (the viewer's x' = Ax course); the cliff is slowness as well as noise; stopping early regularises. [HP]
- EG-P9 **Radiation modes: sound that stays home.** *Fills*: a row of 8 speakers (1 λ long) in the field of P2/P3's ripple tank, driven in one eigen-pattern at a time with equal drive power; a power meter on a far ring; brightness on a near ring. *Moves*: mode 0: a broad wave leaves to the edges, far meter 3.93; mode 3: 0.086; mode 5: the near field boils in a tight halo round the speakers and the far ring is dark (4.6 × 10⁻⁵); the near/far brightness ratio climbs 1.03, 1.12, 1.29, 1.83, 3.74, 13.4 across modes 0 to 5 (at 0.6 λ). *Proves*: the far-field power for unit drive *is* the eigenvalue (checked); the beams a mic array cannot hear are the patterns a speaker array cannot send (reciprocity, P82, K14); cliff modes are reactive near field. [HP: a headphone-mounted speaker array could use this for leakage control]
- EG-P10 **The ring's pinwheels.** *Fills*: a ring of 16 mics round a head-sized circle (R = 9 cm, 3.5 cm apart) seen from above; the eigen-beams are circular harmonics, drawn as the ring coloured by phase e^{imφ} in the prism wheel (a pinwheel with m turns) and the pattern around it; eigenvalue bars in ±m pairs. *Moves*: pitch rises: at 500 Hz (kR = 0.82) only m = 0 (12.7) and ±1 (1.58) stand; at 1 kHz m = 0 (6.3), ±1 (4.1), ±2 (0.66); at 2 kHz up to ±3 (1.14); at 4 kHz up to ±6. Each pair climbs over the cliff together. *Proves*: symmetry picks the eigen-beams (a circulant matrix's eigenvectors are the Fourier modes, X10); degenerate pairs are a beam that can be turned to any azimuth for free; a headband ring has about 2kR + 1 cheap orders (≈ 4–5 at 1 kHz). Phase hue is meaningful here, so the full wheel is allowed. [HP]
- EG-P11 **The sphere's staircase with odd steps, and the hole a head fills.** *Fills*: a head-sized sphere of mics; eigenvalue bars grouped in runs of 1, 3, 5, 7 equal bars, each group under its spherical-harmonic lantern (P95). *Moves*: 1 kHz (64 mics, a = 9 cm): 23.4; 11.0 × 3; 1.41 × 5; 0.086 × 7 (= 64·jₗ(ka)², checked). Pitch rises toward 1.9 kHz: the monopole bar sinks to zero and falls below the others (0.14 at 2 kHz against 5.2 and 6.0): an open bubble of mics goes deaf to plain loudness at ka = π. Then the sphere turns solid (a head): the bar stops sinking (rigid-sphere mode strength |b₀| = 0.30 at ka = π). *Proves*: the (ka + 1)² of M30 is an eigen-count; degeneracy 2l + 1 is where the odd numbers (P94) come from; mics on a head beat mics on an open frame. [HP]
- EG-P12 **Szegő's sharpening: the cliff is the window, sorted.** *Fills*: sorted eigenvalue staircases for N = 8, 16, 32, … 512 at d = λ/8, each squeezed to the same width and stacked, brightest the longest. *Moves*: each doubling, the staircase hardens toward a perfect step at one quarter of the width (2d/λ), the soft shoulder grows only from 4 to 8 modes over a 64-fold growth in N. The step then lifts off and lies down on P37's u-axis as the lit window. *Proves*: the eigenvalue histogram is the window's indicator function (Toeplitz symbol); "about 2L/λ" becomes exact for long arrays; the transition is thin (∝ log N).
- EG-P13 **The echo that finds a talker (power iteration, run backwards).** *Fills*: top view, headband array, three talkers of different loudness and a diffuse haze; the beam drawn as a soft cone; an iteration counter. *Moves*: start from random weights; each step the array listens, then "replies" with what it heard (reciprocity: P82), and listens again; the cone swings 36° → 35° → 29° → 2° → 0.4° onto the loudest talker at 4 kHz in four steps (R eigenvalues 8.49, 3.89: ratio 0.46). *Proves*: the principal eigenvector of the room's covariance is the fixed point of listen-and-reply; convergence speed is the eigenvalue ratio. Real counterpart: time-reversal focusing (DORT). [HP: unsupervised "lock on to the loudest voice"]
- EG-P14 **How many talkers fit in front (sector Slepians).** *Fills*: the frontal ±30° sector shaded on a half-plane round the headband; the sector-concentrated eigen-beams drawn inside it; a gauge per beam "share of its light in the sector". *Moves*: pitch 2, 4, 8 kHz: beams with more than half their light in the sector: 1, 2, 4 (share 0.79; 0.98, 0.75; 1.00, 1.00, 0.97, 0.74). *Proves*: the number of separable directions in a sector is size × sector width (in u) / λ = 1.0, 2.0, 4.0; asking for more is superdirectivity. [HP]
- EG-P15 **The mode that is its own pattern.** *Fills*: an eigenvector's weight bars along the array on the left, its eigen-beam across the window on the right. *Moves*: the right panel rotates and rescales onto the left: they coincide (correlation 1.000 for the first five modes of a 64-mic line of length 2λ). *Proves*: prolate beams are their own finite Fourier transforms: aperture and window are interchangeable (D10 in its most symmetric form). Note: on a saturated plateau (long arrays) the top modes are degenerate and any mix is an eigenvector; the picture needs a moderate length.
- EG-P16 **The two-ear swap.** *Fills*: the cross-head pair (18 cm), two bars (sum eigen-beam, difference eigen-beam), their patterns, a pitch dial. *Moves*: 500 Hz: sum 1.60, difference 0.40; 953 Hz: tied at 1; 1.4 kHz: difference 1.22 beats sum 0.78; tie again at 1.9 kHz. *Proves*: for two mics the eigen-beams are always sum and difference (symmetry), but which one collects more diffuse noise flips at λ/2, where the sinc crosses zero. [HP]

## 4. Ways of seeing (EG-W)

- EG-W1 **An eigenvalue** is: the share of a beam's light in real directions (×λ/2d); the power it radiates as a speaker for unit drive; the diffuse noise it collects as a mic; its learning rate in an adaptive filter; one value of the window's indicator function, sorted.
- EG-W2 **The eigen-count 2L/λ** is: half-wavelengths across the source; Nyquist samples of the pattern across the window (a pattern of an aperture L is "band-limited" in u and fixed by one sample per λ/L: Woodward's sampling); independent beams (P68); Slepian's 2WT with W ↔ 1/λ, T ↔ L.
- EG-W3 **Superdirectivity** is: using a beam past the cliff; light parked outside the window; a mode that would take millennia to learn; a speaker mode that stays home.
- EG-W4 **The multipoles** are: Gram–Schmidt applied to 1, u, u², … on [−1, 1] (the viewer's linear algebra course gives Legendre polynomials directly); the eigen-beams of a tiny array; the tip of the prolate family.
- EG-W5 **Steering is free inside a degenerate group**: a ring's ±m pair, a sphere's 2l + 1 group, the λ/2 line's whole basis; rotating within the group costs nothing.
- EG-W6 **Diagonal loading** is: λ/(λ + μ) filter factors on the eigen-sum; stopping a learner early (1 − e^{−λt}); pretending the noise is rounder (P105); truncating at the cliff, softly.

## 5. The math (EG-M)

- EG-M1 **Γ as an average over the window.** wᴴΓw = ½∫_{−1}^{1}|A(u)|²du (power to real directions) while wᴴw = (1/2π)∫_{−π}^{π}|A(ψ)|²dψ (Parseval, all ψ). So the Rayleigh quotient wᴴΓw/wᴴw = (π/kd) × fraction of |A|² inside |ψ| ≤ kd. Plateau λ/(2d); N = 16, d = λ/8: plateau 4.00, bars 4.00, 3.99, 3.85, 2.91, 1.08, 0.16, 0.011 (fractions 1, .998, .962, .726, .271, .040, .003). Cliff pairs mirror around one half: .723 + .274, .702 + .296, .940 + .061 (approx.).
- EG-M2 **Counting.** trace Γ = N; eigenvalues above half the plateau = 2Nd/λ = 2L/λ (checked six cases); between 1 % and 99 %: 4, 4, 4, 6, 6, 6, 8 for N = 8 … 512 (Landau–Widom: ∝ log N).
- EG-M3 **D and the bill as eigen-sums.** qᵢ(u) = vᵢᴴa(u)/√λᵢ (unit average power). D_max(u₀) = Σ|qᵢ(u₀)|², WNG⁻¹ ∝ Σ|qᵢ(u₀)|²/λᵢ, loaded: weights λᵢ/(λᵢ + μ). Tiny array: qₙ → √(2n+1) Pₙ(u) ⇒ endfire Σ(2n + 1) = N² (computed 4.00, 9.00, 16.0, 25.0, 36.0 at kd = 0.05); broadside Σ(2n + 1)Pₙ(0)² = 1, 1, 2.25, 2.25, 3.52, 3.52 (N = 1 … 6). Long line, 32 mics over 4λ: broadside plateau modes alone give 7.85 (2L/λ = 8; delay-and-sum 8.20); endfire plateau modes give only 5.25, the two edge modes (70 % and 30 % in) lift it to 15.2 and 30.8: endfire lives on the window's edge, where the half-in modes are.
- EG-M4 **Learning as an ODE.** ẇ = −η(Γw − a₀) ⇒ cᵢ(t) = cᵢ*(1 − e^{−ηλᵢt}): one exponential per eigen-beam, the integrating factor once per mode. Filter factor 1 − e^{−ηλt} ≈ λ/(λ + 1/(ηt)): early stopping ≈ loading with μ = 1/(ηt).
- EG-M5 **The quadrupole correction.** Third eigenvector ≈ (1, −2, 1)/√6 + 0.045(kd)²(1, 1, 1); pattern ∝ u² − ⅓ ∝ P₂(u); nulls u = ±1/√3 (54.74°, 125.26°); eigenvalues 3, (2/3)(kd)², (kd)⁴/67.5 (M24, rechecked).
- EG-M6 **Ring and sphere.** Ring: Γ circulant ⇒ eigenvectors e^{imφₙ}, eigenvalues = DFT of the first row; falls off for |m| > kR. Sphere of radius a: sin(k|x−y|)/(k|x−y|) = Σ(2l + 1)jₗ(ka)²Pₗ(cos γ) ⇒ eigenvalue M·jₗ(ka)², multiplicity 2l + 1, ≈ (ka)^{2l} at low ka; j₀ = 0 at ka = π (a = 9 cm: 1.91 kHz); rigid sphere: never zero. (Spherical Bessel functions are named, not derived; "say what is left out".)
- EG-M7 **Sector concentration.** Maximise (share of |A|² in a sector)/(total, white-noise norm): eigenvalues of a sinc-like matrix restricted to the sector; count ≈ LΔu/λ (headband ±30°: 1, 2, 4 at 2, 4, 8 kHz).
- EG-M8 **Power iteration.** w ← Rw/‖Rw‖ converges to the top eigenvector at rate (λ₂/λ₁)ᵏ (0.46 per step in EG-P13).

## 6. Cases (EG-C)

- EG-C1 Three mics, kd = 0.02: monopole, dipole, P₂ quadrupole with its 54.7° cones; eigenvalues 3, 2.7 × 10⁻⁴, 2.4 × 10⁻⁹. [HP]
- EG-C2 Headband 8 mics, 2.14 cm, across 250 Hz → 20 kHz: counts 0, 0, 1, 2, 4, 8 above half-plateau at 0.25, 0.5, 1, 2, 4, 8 kHz; level at 8.01 and 16.0 kHz. [HP]
- EG-C3 The cross-head pair (18 cm): sum/difference swap at 953 Hz and 1.9 kHz. [HP]
- EG-C4 A ring headband (16 mics, R = 9 cm, free field): cheap orders |m| ≤ 1 at 500 Hz, ≤ 2 at 1 kHz, ≤ 3 at 2 kHz, ≤ 6 at 4 kHz. [HP]
- EG-C5 Open sphere vs rigid sphere (a head) at 1.9 kHz: the monopole's zero and its cure (why spherical mic arrays are built rigid). [HP]
- EG-C6 A long line, 32 mics over 4λ: the clean prolate gallery and the edge modes that make endfire.
- EG-C7 Four close endfire mics, kd = 0.3: the 1, 3, 5, 7 gold bars and their bills (EG-P7).
- EG-C8 Three talkers and diffuse haze, 4 kHz: power iteration converging in four steps.
- EG-C9 The smallest eigen-beam of each array as a speaker: the quietest way to be on.

## 7. Connections (EG-X)

- EG-X1 Slepian, Landau and Pollak (Bell Labs, 1961 onward): prolate spheroidal wave functions; the "lucky accident" that they also solve a Sturm–Liouville ODE (the string connection of EG-P2 is literal); Landau–Widom's log N transition; Kaiser windows approximate the top prolate (the best window *is* the top eigen-beam's weights).
- EG-X2 Szegő's theorem: eigenvalues of long Toeplitz matrices follow the symbol; here the symbol is the window.
- EG-X3 Legendre polynomials by Gram–Schmidt; zonal spherical harmonics; NMR's magic angle 54.7° (where P₂ vanishes; magic-angle spinning cancels dipolar coupling); the l = 2 orbital shape.
- EG-X4 Vibroacoustics: radiation modes of a vibrating panel (only a few radiate; active structural acoustic control cancels just those); personal sound zones (acoustic contrast control: a generalised eigenvector of bright-zone over dark-zone energy, the same Rayleigh quotient as D). [HP: leakage control from headphone speakers]
- EG-X5 Adaptive filters: LMS convergence and eigenvalue spread (Widrow); early stopping = Tikhonov; PCA/Karhunen–Loève of the room's covariance.
- EG-X6 Time-reversal mirrors and DORT (Prada and Fink): eigenvectors of the round-trip operator focus on individual scatterers; iterated time reversal is power iteration.
- EG-X7 MIMO and optics: spatial degrees of freedom of an antenna aperture (≈ 2L/λ per dimension); the number of resolvable spots of a lens; Woodward's pattern sampling (1940s radar).
- EG-X8 Spherical microphone arrays (rigid sphere, Bessel zeros of open ones) and Ambisonics orders: the head is a rigid sphere. [HP]

## 8. Things to hear (EG-H)

- EG-H1 **Each eigen-beam is a high-pass filter.** Pink-noise diffuse field through eigen-beam n of the headband (per frequency band): mode 0 full and bassy, mode 1 thinner, mode 3 only sizzle; the corner where each comes alive is where it crosses the cliff (≈ 1, 2, 4 kHz for modes 1, 2–3, 4). Then add mic hiss: below each corner the mode is hiss alone. [HP]
- EG-H2 **Climbing the staircase**: a café through the sum of the first 1, 2, 3, … eigen-beams aimed at a talker (equalised): each added plateau mode sharpens the talker; each cliff mode adds a layer of hiss (WNG +5.5, −1.4, −19.5, −45 dB for EG-C7). [HP]
- EG-H3 **The learning beamformer**: an adaptive headband switched on in a café: in tens of milliseconds the room thins (the cheap modes), then nothing more happens; a forced "fast-forward" of the slow modes brings a roar of hiss. [HP]
- EG-H4 **The 54.7° silence**: a voice walking round a three-mic quadrupole eigen-beam: loud on the axis, silent near 55° and 125°, half as loud (−6 dB) and phase-inverted at the side.
- EG-H5 **Sound that stays home**: walking away from a speaker row in mode 0 vs mode 5: mode 0 fades as 1/r; mode 5 is present up close and gone a step later.
- EG-H6 **Listen-and-reply**: three talkers; each iteration of power iteration rendered as a short clip: the loudest voice steps forward, the others recede, in four steps.
- EG-H7 **The open-bubble notch**: pink noise through the monopole of an open 9 cm mic sphere (a notch near 1.9 kHz) vs a rigid one (none). [HP]

## 9. Transitions (EG-T)

- EG-T1 P102's eigenvalue bars stretch into a step that lies down on P37's u-axis as the lit window (EG-P12), so the cliff becomes the window's edge without a cut.
- EG-T2 An eigenvector's weight bars rotate 90° and rescale into its own eigen-beam (EG-P15): the aperture becomes the window.
- EG-T3 The P103 eigen-patterns open the spacing dial and morph into the prolate gallery (EG-P3); the gallery's string swaps in from the right.
- EG-T4 The bowl's ball (EG-P8) leaves a trail; the trail's pattern-snapshots fan out into EG-P7's columns (each mode arriving in order).
- EG-T5 The line of mics curls into a ring round a head (EG-P10), the ring gathers rows into a sphere (EG-P11), the sphere turns solid and becomes P110's head.
- EG-T6 The glass tubes (EG-P5) tip over and pour into P65's flood landscape: the same fixed budget, in mode space then in direction space.
- EG-T7 A transmit field in a cliff mode (EG-P9) runs backwards (P82): the halo collapses into the mics, which now hear only their hiss.

## 10. Endings (EG-E)

- EG-E1 **"Eight microphones, a few words"**: the headband's eight eigen-beams in a row, lit by the pitch: one at 1 kHz, two at 2, four at 4, eight at 8; the rest dark, each with its bill written under it. "You can buy the dark ones, in hiss." [HP]
- EG-E2 **The square rebuilt**: gold bars 1, 3, 5, 7 stack into Uzkov's 4 × 4; the grey bills stack beside them off the top of the frame. Size buys the plateau; cleverness buys the cliff. [HP]
- EG-E3 **The learner that stops where physics charges**: the adaptive headband settles in a second and stays on the plateau forever; "it has found the cheap beams on its own". [HP]
- EG-E4 **Run backwards**: an array that only listens and replies, again and again, finds the voice by itself: the eigenvector as an echo that keeps itself.
- EG-E5 **Another scale**: the same staircase for a pupil, a dish, a radio telescope, a headband: "an aperture can say about one thing per half wavelength of its size".
- EG-E6 **The modes of the sky**: the string, the drum and the sky side by side, each with its modes; the sky's are the beams.

## 11. Crossings (EG-K)

- EG-K1 **P37's window on P102's cliff** → EG-P1/EG-P12: each eigenvalue is the share of light inside the window; the cliff is the window's edge sorted. One picture replaces two; the noise cost (P102) and the invisible region (P35, P37) become the same fact.
- EG-K2 **P94's odd numbers on P103's eigen-patterns** → EG-P7: each Legendre eigen-beam adds exactly 2n + 1 at endfire, so the square N² is built mode by mode, and broadside's 2.25 for three mics (M19) is explained by odd beams being silent at 90°.
- EG-K3 **P82's reciprocity, iterated** → EG-P13: one listen-and-reply is reciprocity; many are power iteration; the fixed point is the top eigenvector of the room. The film run backwards, repeatedly, finds the talker.
- EG-K4 **P97's noise cliff on the viewer's ODE course** → EG-P8: the same eigenvalues are noise multipliers and inverse time constants; a cliff mode is both hissy and impossibly slow to learn.
- EG-K5 **P62's balloon of fixed volume on Γ's trace** → EG-P5: two fixed budgets, one in directions (Parseval) and one in eigen-beams (trace = N); at λ/2 both are "level".
- EG-K6 **P110's head on P95's lanterns** → EG-P11: the rigid head fills the open sphere's zero; the head is a good place for mics because it is solid.

## Introductions this lens needs (for the teacher)

Each eigen-picture stands on Γ and the Rayleigh quotient (introduced elsewhere in the map: P101, M23). Extra ground, smallest form: "the sum of the eigenvalues is the trace" (one line, on their list); Legendre polynomials as Gram–Schmidt on 1, u, u² over [−1, 1] (a ten-second bridge from their own course); "the window" of real directions (P37) before EG-P1; spherical harmonics and spherical Bessel functions only if EG-P11 is used, named and shown, not derived (say so). The gradient-flow ODE (EG-P8) is pure callback.

## Wanted in phasor (for the phasor expert)

An eigen-beam object (array geometry → Γ, eigenvectors, patterns, eigenvalues and window
fraction as semantics); bar-chart columns with tiny patterns on top; ring/sphere arrays in a
3-D diffuse field; rigid-sphere scattering (shared with map lack 9).
