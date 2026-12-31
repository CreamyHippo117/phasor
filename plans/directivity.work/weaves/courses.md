# Weaves: across the viewer's own courses

Pairing: an object from directivity that is secretly an object the viewer already owns from
introductory ODEs, linear algebra, or signals/Fourier, so that seeing one is seeing the other.
A weave here is one object doing both jobs; the second job has to follow from the first inside
that object. Map ids are as in `map.md`. Numbers are the map's checked values unless marked
(check). **[HP]** = useful for the directional headphones.

Spine sentences the weaves can serve (taken from the map's destinations, so that paths can pick):

- **S1** Big sources beam: across the source the arrows curl a full turn (D1, D2).
- **S2** A beam is borrowed, not made: D = peak over average, and the count of half
  wavelengths across the source is what you get cheaply (D4, D13).
- **S3** Size buys direction cheaply; cleverness buys it in hiss (D22, D24).
- **S4** An array is a filter you already own, with its taps laid out in space (D9, D11).
- **S5** Two close mics hear direction by subtraction (D21). [HP]

Ranked strongest first. Weaves 3, 4 and 1 share one matrix (Γ), and 2, 6 and 7 share one sum
(the chain in ψ). Each group is best built in one order, with the shared object introduced
once (see "How they chain" at the end).

---

## 1. The learner is x′ = Ax (the cliff is slowness as well as noise)

**The one object.** The weight vector w of an adaptive headband, as a ball rolling on the
output-power bowl wᴴΓw (EG-P8, CS-P4).

**Idea 1 (LA, the bill).** Γ's eigenvalues fall off a cliff at about 2L/λ, and a weight
leaning on eigen-beam i pays 1/λᵢ in hiss (P102, D24, EG-D3).
**Idea 2 (ODEs).** Letting the array learn by going downhill is the linear system
ẇ = −η(Γw − a₀), which the viewer solves by eigenvectors: each eigen-beam relaxes on its own as
e^{−ηλᵢt} (EG-D5, EG-M4, CS-D3, CS-M3).

**Why 2 follows from 1.** The matrix of the ODE *is* Γ, so its eigenvectors are the
eigen-beams and its rates are the same λᵢ that set the hiss bill. A mode that is expensive
in hiss is, for the same number, slow to learn. Nothing new is assumed; the learner inherits
the cliff. Two results then come for free: stopping the learner at time t keeps a mode by
1 − e^{−ηλt} ≈ λ/(λ + 1/(ηt)), which is diagonal loading with μ = 1/(ηt) (D24, EG-W6); and
mic hiss tilts the flat valley floor so the learner stops at the loaded answer by itself
(CS-M3: three mics 1 cm apart at 1 kHz, curvature ratio 2320; with −30 dB hiss 85, with
−20 dB 9.7). Without the bill, the slowness is a numerical curiosity. Without the slowness,
the bill is a warning label. Together they say the adaptive device finds the cheap beams and
can never reach the expensive ones.

**What the viewer sees.** The glowing bowl, long and thin along the cliff direction, the ball
at rest at the top; beside it the polar pattern the ball's position makes and a log clock. The
ball drops down the steep wall at once (a broad front-facing beam appears), then crawls along
the valley while the clock races: headband at 1 kHz, if mode 1 settles in 1 ms then mode 4
needs 4.5 s, mode 6 about 43 hours, mode 8 thousands of years (eigenvalue ratios 1 : 3.9 : 74
: 4.5 × 10³ : 6 × 10⁵ : 1.6 × 10⁸ : 8 × 10¹⁰ : 10¹⁴, EG-P8). Heard (EG-H3): a café thins within
tens of milliseconds, then nothing more happens.
**Callback written beside it.** `x′ = Ax  ⇒  x(t) = Σ cᵢ e^{λᵢt} vᵢ` from the ODE course, and
under it the beamformer's `w(t) = w* + Σ cᵢ e^{−ηλᵢt} vᵢ`, each term coloured with its
eigen-beam's hue. The integrating factor, once per mode, for the two-mic case (CS-M3:
β(t) = β* + (β₀ − β*)e^{−μE|C_B|²t}).

**Spine.** S3 (cleverness costs hiss *and* time); also the ending for a headphone path
(EG-E3: "it found the cheap beams on its own"). [HP]

**Returns.**
- The eigen-cliff bars (P102) come back as the bowl's curvatures. Gain: the viewer learns that
  the cliff is a clock as well as a price, which they could not have predicted from the bars.
- The diagonal-loading knob μ (P105) comes back as the stopwatch. Gain: the one design knob
  turns out to be what any learner does when it stops early, so the viewer sees why real
  devices land on the loaded answer without being told to.

**Introduce first.** Γ and its eigen-beams (weave 3), the hiss bill 1/λᵢ, gradient descent
("go downhill": one sentence). The ODE solution is pure callback.

---

## 2. One chain, two dials: off the beam, the array is a moving average

**The one object.** The chain of N arrows, Σ e^{−inψ} with ψ = 2πf d sin θ/c (P14, P46).

**Idea 1 (directivity).** Turn the *angle* dial: the chain curls, closes into a polygon at
sin θ = λ/L, and its chord draws the polar pattern (P14, P19, M6).
**Idea 2 (signals).** Turn the *pitch* dial at a fixed angle: the same chain is the frequency
response of the N-tap moving average with tap spacing τ = d sin θ/c (M11, D11, P44, P76).

**Why 2 follows from 1.** ψ depends on f and sin θ only through their product (TW-D1), so the
chain cannot tell which dial turned. The closed polygon that is a silent direction is, read
the other way, a notch of a filter the viewer has met. Everything about the moving average
then becomes a fact about directivity: the off-axis click is N clicks spaced τ (the taps), its
spectrum is the chain's chord (the frequency response), and so sound from off the beam comes
out duller, not just quieter. That is the answer to "why does a voice turned away go dull"
(Q1). Worked: headband, source at 90°: τ = 62.5 µs, first notch 2 kHz (M11); off-axis −3 dB
corner 0.443c/(L sin θ): headband 1.79 kHz at 30°, demo array 223 Hz at 30° (TW-M1). And
because only f·sin θ matters, every fixed array's beam narrows as 1/f (TW-P2's hyperbolas).

**What the viewer sees.** The P14 chain owns the stage with the polar plot drawing from its
chord. The dial under it is relabelled from "angle" to "pitch" with the angle frozen at 30°;
the chain curls exactly as before, and the trace it leaves is now a frequency response with its
notches. Then the time face: the click fan (P76, TW-P1), eight clicks at that angle spread over
L sin θ/c, the taps of the filter, in the element hues of the chain.
**Callback written beside it.** `H(ω) = (1/N) Σₙ e^{−iωnτ}` (the moving average's frequency
response, the DTFT of N ones) under `AF(θ) = (1/N) Σₙ e^{−inkd sin θ}`, with `ωτ` and
`kd sin θ` both boxed as the same ψ.

**Spine.** S4; also S1 (the chain is what explains beaming in the first place).

**Returns.**
- The chain returns with the pitch dial. Gain: the viewer can now predict what a turned-away
  voice sounds like (dull, with a corner at a computable frequency), which the angle dial
  alone never told them.
- A Hann taper on the arrows (P22) returns in the click fan as a Hann-shaped burst. Gain:
  sidelobes in angle turn out to be ripples in the off-axis tone colour, and the taper lowers
  them from −13.3 to −31.5 dB (TW-M1), so the window the viewer met for spectra has a job here.

**Introduce first.** ψ and phase delay (M1, M3); "a click is an impulse", thing first. The
moving average is callback; say "filter" before using it.

---

## 3. The ghost sphere is a quadratic form: D is a Rayleigh quotient

**The one object.** The average loudness over the sphere, the ghost sphere inside the
balloon of fixed volume (P62), which is wᴴΓw (M23, P101).

**Idea 1 (directivity).** D = peak / average; a beam borrows, it does not make (D4, P62).
**Idea 2 (LA).** Peak / average = |wᴴa₀|² / wᴴΓw is a Rayleigh quotient; Cauchy–Schwarz bounds
it, and the bound is reached by matching w to a₀ in the basis where Γ is round (D17, P101).

**Why 2 follows from 1.** The average over directions of |Σ wₙ e^{ikxₙu}|² expands into cross
terms whose sphere averages are sin(k|xₘ − xₙ|)/(k|xₘ − xₙ|); collecting them *is* the matrix
Γ. So the balloon's fixed volume is a quadratic form, and "how big can the finger get for the
volume" is the course's "maximise xᴴAx over xᴴBx". The consequences the viewer could not have
guessed from the balloon alone: at λ/2 every sinc vanishes, Γ = I, Cauchy–Schwarz gives
D ≤ N with equality only for delay-and-sum; closer than λ/2 Γ is a cigar, and the best D
is a₀ᴴΓ⁻¹a₀, reached by leaning on its thin axes (two endfire mics: D 1.0 → 4.0, P101). That
is the door to superdirectivity, opened by a change of basis (Γ^{−½}) the viewer already owns.

**What the viewer sees.** The balloon (P62) with its glass ghost sphere; the ghost's volume
unfolds into an N × N grid of sinc tiles (P102's heat map); the steering vectors as a point
cloud with its inertia ellipsoid (P101), the target a bright arrow. Spacing closes: ball →
cigar. Whitening inflates it to a sphere, the best w is the matched arrow, mapped back it
swings onto the thin axes.
**Callback written beside it.** `|⟨w, a⟩|² ≤ ‖w‖² ‖a‖²` (equality iff w ∥ a), then
`max xᴴAx / xᴴx = λ_max`, then the change of basis `x = Γ^{−½} y`.

**Spine.** S2 (D ≤ N, and exactly N at λ/2); opens S3.

**Returns.**
- The balloon returns as a matrix. Gain: the "fixed volume" becomes something the viewer can
  compute and bend, and the new question "can we beat N?" gets a yes with a recipe.
- Parseval returns as the λ/2 case (P63, M16, TP-M4): the hat box makes u uniform, so ψ = πu
  sweeps exactly one period and the average is Σ|wₙ|². Gain: the viewer can predict, wrongly
  at first, that grating lobes at d = λ must cost; they do not, D = N again at λ and 3λ/2
  (whole periods), and not at 0.75λ (N = 4: 5.58). Use this return only if the path builds
  the hat box; otherwise Cauchy–Schwarz alone carries the point.

**Introduce first.** Complex dot product wᴴa with its reason (HD bridges 1–2); the sinc as the
sphere average of one cross term (P63 or M22); D (M15).

---

## 4. Gram–Schmidt builds the square: N² = 1 + 3 + 5 + …

**The one object.** The eigen-beams of a tiny array (three or four mics much closer than λ),
which are Legendre polynomials in u = cos θ (EG-D1, EG-W4, EG-P7).

**Idea 1 (directivity).** N close mics at endfire reach D = N² (Uzkov, M19; hypercardioid
1 + 3 = 4, M18; odd numbers make a square, P94).
**Idea 2 (LA).** Gram–Schmidt on 1, u, u², … with the inner product "average over the
sphere" gives orthonormal patterns √(2n + 1)Pₙ(u) (EG-W4, EG-X3).

**Why 2 follows from 1, and back.** A tiny array can only make patterns that are polynomials
in u of degree N − 1, and the hat box makes "average over the sphere" equal to "average over u
uniform on [−1, 1]" (P63). That is exactly the inner product of the Gram–Schmidt exercise, so
the eigen-beams are the Legendre polynomials. In an orthonormal basis, the best |pattern(u₀)|²
for unit average is the sum of the basis patterns' squared heights at u₀ (Cauchy–Schwarz in
coordinates, weave 3). The heights at endfire are √(2n + 1), so D_max = 1 + 3 + 5 + … = N²
(computed 4.00, 9.00, 16.0, 25.0, 36.0, EG-M3). At broadside the odd polynomials are zero,
so only the even ones help: 1, 1, 2.25, 2.25, 3.52 for N = 1 … 6. This is why endfire beats
broadside on a small array, read off the polynomials. And the Gram–Schmidt step itself is a
visible correction: u² minus its projection on 1 is u² − ⅓, which moves the quadrupole's
silence from 90° to the magic angle 54.74° and makes it blind to the diffuse field's omni part
(EG-P4, EG-M5). The bare stencil cos²θ would not.

**What the viewer sees.** Gain bars and bill bars (EG-P7): one column per eigen-beam, its
little pattern on top. Four mics at endfire, kd = 0.3: gold bars rise 0.93, 2.93, 5.01, 7.02
and stack as L-shapes into a 4 × 4 square (D 15.9). Before the bars, the Gram–Schmidt step is
drawn on the pattern itself: cos²θ (a peanut) has ⅓ of an omni sphere poured out of it; its
nulls slide from 90° to 54.7° and a dim inverted girdle appears at the equator.
**Callback written beside it.** `v₂ = u² − ⟨u², 1⟩/⟨1, 1⟩ · 1 = u² − ⅓` (Gram–Schmidt from the
LA course), then `1 + 3 + 5 + 7 = 4²`.

**Spine.** S3 (cleverness reaches N², the square); S2 (D counts).

**Returns.**
- The grey bills return beside the gold: eigenvalue n is the n-th difference's power,
  ∝ (kd)^{2n} (three mics: 3, (2/3)(kd)², (kd)⁴/67.5, M24), which is the derivative's
  d/dt ↔ iω applied n times. Gain: the viewer sees each new layer of the square priced in
  6 dB per octave per order (grey 0.24, 20, 6900, 8.3 × 10⁶; WNG +5.5 → −1.4 → −19.5 →
  −45.2 dB), so "how much of the square can I afford" becomes a number. [HP]
- Broadside's zeroed odd columns. Gain: the viewer learns why a headband should listen along
  its length (endfire) for the same mic count, which they had no way to predict.

**Introduce first.** Weave 3 (Γ, Cauchy–Schwarz); the hat box (u uniform); "polynomial in u"
for a tiny array (Taylor of e^{ikxu}, one line, an ODE-course move).

---

## 5. The cardioid is a box (the integrator that undoes the subtraction)

**The one object.** The equalised two-mic click response: front minus delayed rear, then an
integrator, which leaves a rectangle of length τ(θ) = T + d cos θ/c (TW-P6, TW-M4). [HP]

**Idea 1 (directivity).** Delay-and-subtract on two dots 1 cm apart makes a cardioid at any
size (P90, M19, D21).
**Idea 2 (signals and ODEs).** (1 − e^{−iωτ})/(iω) = ∫₀^τ e^{−iωt} dt: dividing by iω is
integration, and what remains is the Fourier transform of a box of length τ.

**Why 2 follows from 1.** The difference of two clicks τ apart is a spike up and a spike down;
the integrator the pair needs anyway (its output rises with ω, M19) turns that pair into a
box. The pattern is then the box's area, which at audio pitches is just its length τ(θ):
full at the front, half at 90°, zero behind (checked against the exact form to 0.02 % at
200 Hz). Three things follow that the cardioid alone does not say. The box is at most 2d/c
= 58 µs long, far shorter than any audible period, so every pitch sees the same pattern (why
differential mics do not change with frequency). The box's first spectral zero, 1/τ_max =
c/2d, is the comb that breaks the top of the noise cliff (17.2 kHz for 1 cm, 14.3 kHz for
12 mm; P97). Second order is two boxes convolved, a trapezoid whose area is the product
(cT₁/d + cos θ)(cT₂/d + cos θ) (TW-K3), so cardioid² reads 1, ¼, 0 at 0°, 90°, 180°.

**What the viewer sees.** Two dots magnified, a click arriving from a direction that turns;
the front trace, the rear trace delayed and subtracted (spike up, spike down), then the
integrator fills between them into a glowing rectangle whose length breathes with the
direction while its area draws the heart beside it.
**Callback written beside it.** `∫₀^τ e^{−iωt} dt = (1 − e^{−iωτ}) / (iω)` and, for order 2,
`box ∗ box = trapezoid`.

**Spine.** S5, and S3 for the price.

**Returns.**
- The noise cliff (P97) returns as the integrator's own gain. Gain: the 6 dB-per-octave hiss
  lift is no longer a fact to remember; it is 1/ω, the integrator the viewer just watched
  (1 cm cardioid: −14.8 dB at 500 Hz, hiss +17.8 dB after EQ for two mics, R2).
- The comb at the top of the cliff returns as the box's first zero. Gain: the viewer can now
  predict where a wider pair breaks (2 cm: 8.6 kHz), which is the spacing trade for the
  headband in one number. [HP]

**Introduce first.** Two dots and a plane wave (P90); "a click is an impulse"; the integrator
as the inverse of iω (ODE callback: d/dt ↔ iω).

---

## 6. The sampling theorem, both ways: spacing makes ghosts, length counts directions

**The one object.** The pair (aperture, pattern): weights along the line and their transform
along u, the window |u| ≤ 1 lit (P36, P37, D10).

**Idea 1 (signals: sampling makes copies).** Mics every d sample the aperture, so the pattern
repeats in u with period λ/d; a copy enters the window when d ≥ λ/(1 + |sin θ₀|), and any
steering is safe only at d ≤ λ/2: grating lobes are aliasing (M13, D7, P37).
**Idea 2 (signals: a band-limited thing is fixed by its samples).** The aperture is L long, so
the pattern is band-limited in u, and the sampling theorem says it is fixed by samples λ/L
apart (Woodward, EG-W2). The window is 2 wide, so the array has 2L/λ independent directions,
which is broadside D ≈ 2L/λ (M17) and exactly the number of Γ's eigenvalues above half the
plateau (EG-M2, checked six cases).

**Why 2 follows from 1.** It is the same theorem with the roles of aperture and pattern
swapped, and the swap is forced by the transform pair the viewer already drew. The payoff is
where the two counts meet: N mics at λ/2 means N = 2Nd/λ = 2L/λ, so the mic count equals the
pattern's sample count, and that is why D = N there. Closer than λ/2 there are more mics than
the pattern has samples; the surplus N − 2L/λ mics can buy only modes outside the window,
which is superdirectivity. Headband (8 mics, L = 17.2 cm): 2L/λ = 1, 2, 4, 8 at 1, 2, 4, 8 kHz,
and the eigen-count matches (EG-C2): at 1 kHz seven of the eight mics are surplus. [HP]

**What the viewer sees.** P37's long u-axis with its endless row of lobes and the lit window.
First spacing grows: the row squeezes until lobe m = ±1 walks into the window (a wagon wheel
spins backwards in a corner). Then length grows: the lobes thin, and coins of width λ/L tile
the window (P68), counted. Last, the coins' count and the mic count are written side by side
as the pitch sweeps; they agree at the λ/2 pitch and part below it.
**Callback written beside it.** `f_s ≥ 2 f_max` beside `d ≤ λ/2`; then
`2B × T = 2BT samples` beside `2 × L/λ = 2L/λ directions`.

**Spine.** S2 (the count of half wavelengths); S3 (the surplus mics are the expensive ones).

**Returns.**
- The window (P37) returns as a ruler for counting. Gain: "about λ/L wide" becomes "about
  2L/λ beams fit", so D stops being a formula and becomes a count the viewer can do.
- The ears (D31, K7) return as a two-sample array: their ~18 cm spacing is λ/2 near 950 Hz,
  and timing goes ambiguous from about 760 Hz (where ITD reaches half a period, R3: say which
  condition). Gain: the head's switch to level cues is predicted from the course's Nyquist
  rule, a result the viewer could not have reached from hearing science alone. [HP]

**Introduce first.** The window of real directions (P37), the aperture's transform (D10, not
belaboured), "aliasing" as the wagon wheel.

---

## 7. Steering is the shift theorem, and a delay is a phase that grows with frequency

**The one object.** The phase ramp on the weights, wₙ = e^{−inβ}, the delay staircase (P78,
M10).

**Idea 1 (directivity).** The staircase steers the beam without moving anything (P78, D6).
**Idea 2 (signals).** The shift theorem: multiplying by e^{−inβ} slides the transform,
AF(ψ − β); and its time twin, x(t − τ) ↔ e^{−iωτ}X(ω): a true delay is a phase *proportional
to frequency*.

**Why 2 follows from 1.** Because the ramp is a shift in ψ (in u, not in θ), two consequences
follow from the first half of the theorem: the beam widens as 1/cos θ₀ (demo array: 12.8° to
about 25.6° at 60°) since the window's ticks crowd at its edges, and a grating lobe walks in
sooner from one side (60° needs d < 0.536λ). From the second half: a phase step set at one
frequency is a delay only at that frequency. For any other pitch it points elsewhere,
sin θ(f) = (f₀/f) sin θ₀ (set at 1 kHz for 30°: 2 kHz 14.5°, 4 kHz 7.2°, 500 Hz 90°; TW-M3).
White noise through phase steering fans into a rainbow; true delays fold it white (P80, K16).
For speech on a headband the fill time L sin θ₀/c (0.44 ms at endfire) times a several-kHz band
is not small, so it must steer with delays (TW-D2). [HP]

**What the viewer sees.** P37's row sliding through the window as the staircase tilts, the
beam on the polar plot swinging and fattening. Then the sound prism (P80): sixteen speakers,
white noise in, a fan of beams coloured by frequency under phase steering; switch to true
delays and the fan folds into one white beam. In the beam map (TW-P2) the same move stands a
hyperbola upright.
**Callback written beside it.** `x[n] e^{iω₀n} ↔ X(ω − ω₀)` beside `wₙ = e^{−inβ} ⇒
AF(ψ − β)`, then `x(t − τ) ↔ e^{−iωτ} X(ω)` with the ω in the exponent lit.

**Spine.** S4 (steering is a filter fact); feeds a headphone path's "steer by delays". [HP]

**Returns.**
- The window returns under steering. Gain: the viewer sees why steering costs width and
  invites ghosts sooner, which the staircase alone does not show.
- The rainbow returns as white light. Gain: the viewer learns a design rule they could not
  have predicted from narrowband pictures: steer wideband sound with time, not phase.

**Introduce first.** Phase delay (M1), the window (P37). The shift theorem is callback, stated
once without belabouring.

---

## 8. The cosine between two directions prices every null

**The one object.** The steering vectors a(θ) as a curve in Cᴺ, and the cosine of the angle
between the target's vector and any other (D16, HD-D1).

**Idea 1 (LA, the pattern).** Delay-and-sum's pattern is |cos ∠(a₀, a(θ))|: beam where the
vectors coincide, null where they are perpendicular (D16, HD-D1).
**Idea 2 (LA, Gram–Schmidt).** Placing a null on an interferer b while keeping the voice is a
projection: w ∝ a₀ minus its component along b, a fixed beam plus an adaptive part that lives
only in a₀⊥ (P107, HD-D4, HD-P4, the generalised sidelobe canceller).

**Why 2 follows from 1.** The projection removes the part of a₀ along b, and what it removes is
cos² of the angle between them, which is the pattern value at the interferer that idea 1 has
already drawn. So the null's cost in hiss is 1/(1 − |ρ|²), ρ read off the polar plot: free on
an existing null, exactly 3 dB on the half-power edge, unbounded inside the beam (N = 8, λ/2:
10° −0.7 dB, 5° −4.7 dB, 3° −8.7 dB; HD-M3). The viewer can price any null by looking at a
picture they already own. For two mics a₀⊥ is the line (1, −1), the difference pair, so the
hearing aid's one adaptive knob C_F − βC_B is this same construction in C² (HD-K2, P106). [HP]

**What the viewer sees.** Cᴺ cartooned as R³ (said once to be a shadow): the voice's vector
bright, the cleaner's vector b, the plane a₀⊥ shaded; w as a fixed arrow along a₀ plus an
adaptive arrow sliding in the plane until w ⊥ b. The polar plot below grows a null on the
cleaner; the voice meter never moves. Then the cleaner walks toward the voice, the adaptive
arrow grows, and the hiss meter climbs exactly as the polar plot's height at the cleaner rises.
**Callback written beside it.** `cos ∠(a, b) = |aᴴb| / (‖a‖ ‖b‖)` and the Gram–Schmidt step
`w = a₀ − (bᴴa₀ / bᴴb) b`, with `‖w‖² = ‖a₀‖² sin² ∠(a₀, b)`.

**Spine.** S3 (nulls are cheap outside the beam, D27); a headphone path's "silence the vacuum
cleaner". [HP]

**Returns.**
- The polar plot returns as a price list. Gain: every point of a curve the viewer already
  knows now answers "what would it cost to silence a talker there".
- The same cosine returns with the roles swapped, the beam sweeping and the talker fixed: the
  search map is the pattern mirrored, because |aᴴb| = |bᴴa| (CS-D2, CS-M2). Gain: the viewer
  learns how a device finds where to point, and that it can tell apart about as many talkers
  as beams fit, from a symmetry of the dot product they already know. [HP]

**Introduce first.** The complex dot product and its cosine (HD bridges 1–3); the polar plot
(P19).

---

## Real but smaller

- **Two mics are two coupled oscillators' normal modes.** The 2 × 2 matrix [[1, s], [s, 1]],
  s = sin kd/kd, has eigenvectors (1, 1) and (1, −1) for every s, as two equal coupled masses
  do; its eigenvalues 1 ± s are the diffuse noise each mode collects (EG-P16) and, by
  reciprocity, the power two speakers radiate in and out of step, P = 2P₀(1 ± s) (M28, P70,
  K14). Consequence: the difference mode is quiet to the room because it barely radiates
  (close antiphase 2P₀(kd)²/3), and the two modes swap at λ/2 (18 cm ears: 953 Hz). Say that
  the coupling here is shared sound, not a spring: the matrix has the same symmetry, the
  physics differs. Serves S5. [HP]
- **The headband ring is time-invariant in angle.** Rotating a ring of mics leaves its noise
  matrix unchanged, so its eigen-beams are the e^{imφ} pinwheels, for the same reason e^{iωt}
  is an eigenfunction of every time-invariant filter (EG-P10, HD-P3, SG-K2, X10). Consequence:
  each ±m pair can be turned to any azimuth at no cost, and the cheap count is about 2kR + 1
  (16 mics, R = 9 cm: at 500 Hz m = 0 and ±1 stand; at 1 kHz up to ±2). Needs one bridge
  ("rotation commutes with the matrix"). [HP]

## Left out (staples or not true enough)

- Beam width ≈ λ/L as the Fourier scaling rule (D10): a connection, used inside weaves 2 and 6;
  on its own it restates "big sources beam".
- Pattern multiplication = the convolution theorem (P48): the earcup cardioid × cross-head pair
  could kill the rear mirror of a front ghost, but no number in the map checks it (check before
  use).
- GCC-PHAT as whitening (TW-K4): two different objects with a similar move, an analogy.
- Schelkunoff's polynomial as a characteristic polynomial (TP-M1): the root-counting is real,
  but the z-transform and argument principle are beyond the viewer's courses.
- Chu's Q ≳ 1/(ka)³ as an oscillator's stored energy (W14, X24): needs the reactive part of the
  mutual impedance, which no lens computed.
- e^{ikx} in space as e^{rt} in time (M3): a bridge, not a weave.

## How they chain

- **Γ group: 3 → 4 → 1.** Weave 3 builds Γ and the Rayleigh quotient; weave 4 spends it on the
  square and prices each layer; weave 1 puts the same eigenvalues on a clock. Show the eigen
  bars once (in 4); weave 1 brings them back only as curvatures of the bowl.
- **Chain group: 2 → 7 → 6.** Weave 2 gives the pitch dial; weave 7 slides the pattern through
  the window; weave 6 counts what fits in it and ties into weave 3's D = N at λ/2 (the meeting
  of the two counts is the same fact as Γ = I, TP-K3), so a path that has both groups can
  cross there once instead of proving λ/2 twice.
- **Headphone thread:** 5 (the pair), 8 (the null), 7 (steer by delays), 1 (it learns).
