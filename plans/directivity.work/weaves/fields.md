# Weaves across fields (one lens's object doing another lens's job)

Weaver: across fields. Read: `brief.md`, `kit/TASTE.md`, the scene-plan house rules and step 2
"Weave", and `map.md` (counts, sections 11 to 14, every ★ item in place, every round-two
section's destinations, central pictures and crossings). Map ids are cited as they appear there.
Numbers marked (checked) were recomputed for this file with NumPy (c = 343 m/s); the others are
quoted from the lens that computed them.

**The test used.** The second idea must happen inside the first idea's object, as a consequence
of it, so that removing either weakens the other. A pair of ideas that only sit next to each
other is a staple, and staples are listed at the end with the reason they were left out.

**Spine sentences these could serve** (candidates from the map's destinations, not a chosen spine):

- S1 Big sources beam because their arrows can line up; small ones can't (D1, D2, D3).
- S2 A beam is borrowed, not made: on average over the sky, D = N (D4, D17).
- S3 An aperture has about one cheap beam per half wavelength (2L/λ); past that, physics bills
  you in hiss (D13, D22, EG-D7).
- S4 Listening is sending run backwards (D8).
- S5 Two tiny mics hear direction by subtraction and pay for it in the bass (D21, D22).
- S6 [HP] A headphone finds where to aim by timing, listens with a beam and cancels with nulls
  (CS-D1, CS-D2, TW-D4, D27).

**How they connect.** Weave 1 is the root. Its average over pairs of arrows *is* the matrix Γ,
and weaves 2, 3, 4 and 5 all read Γ. A path that uses any of those gets Γ from weave 1 with no
new definition. Weaves 5 and 6 both put a price on the two-mic pair. They answer different
questions (5: why the room is rejected and the hiss is not; 6: why the shape does not change
with pitch), so a path would normally take one of them, or take 6 and use 5's two-ear swap as a
return.

---

## 1. The darts that turn the chain into a random walk

- **The object.** The phasor chain (P14) with its direction ray driven by darts thrown
  uniformly on the sphere and read through Archimedes' hat box (P63). This is K2 made into a
  scene.
- **Idea 1** (P14, P15, P17; Dyn, Ana). On the beam the chain is straight and has length N.
  Off the beam it is trapped on a small circle.
- **Idea 2** (P28, D4, D17; Prob, Phy, LA). Off the beam the chain's length is about √N. On
  average over the sky the power is exactly N, so D = N²/N = N at λ/2. The average alignment
  of each pair of arrows over the sky is the matrix entry Γ_nm = sin(k d_nm)/(k d_nm).
- **Why the second follows from the first.** |chord|² = Σ_n Σ_m e^{i(n−m)ψ} = N + the cross
  terms. Each cross term is the dot product of two arrows, which turn against each other at the
  rate (n − m)ψ. Darts that land uniformly on the sphere land uniformly in u (hat box), so ψ
  is uniform on [−kd, kd]. At λ/2 that range is exactly one turn: every pair of arrows turns
  through whole turns, its alignment averages to zero, and the mean squared chord is N. The
  chain is deterministic, yet averaged over real directions it behaves like a random walk in
  its second moment. The probabilist's √N therefore comes from the dynamicist's orbit with no
  randomness in the source. Without the chain, √N is only a statistic. Without the darts, the
  trapped circle is a fact about one direction and says nothing about the budget.
- **What the viewer sees and hears.** The chain of 8 fills the frame in element hues, with a
  white chord. In a corner is the hat box, and one dart lands on it per beat. Each dart swings
  the chain into its shape. The squared chord drops into a running mean in the ledger, which
  wobbles and then settles at 8.000 (checked). A faint circle of radius √8 = 2.83 fades in
  around the chain's foot. Two arrows (0 and 3) get a small alignment dial, and its running
  mean goes to 0. On the beam the chord is 8 long (64 in power), against an average of 8: D = 8.
  Heard: each dart is a soft tick whose loudness is the chord, so the rare loud tick is the
  beam. The equations build line by line beside the picture:
  |S|² = N + Σ_{n≠m} e^{i(n−m)ψ}, then ⟨e^{imψ}⟩ = sin(mkd)/(mkd) = 0 at kd = π, then D = N²/N.
- **Serves** S2, and S1 by contrast (escaping against trapped, now on average).
- **Returns.**
  - Same darts at d = λ/4. The darts sweep ψ over only half a turn, neighbours stay aligned
    on average (0.64), and the mean settles at 15.4 instead of 8, so D = 4.16 (checked).
    *Gain:* why λ/2 is special. It is the spacing at which the sky turns every pair of arrows
    through whole turns, so closer arrays cannot reach D = N with equal weights.
  - Same darts at d = λ, with grating lobes in the sky. The mean comes back to exactly 8.000
    and D = 8 (checked; TP-P7). *Gain:* an outcome the viewer will likely predict wrong (ghosts
    cost no directivity here). The rule is "whole turns", not "no ghosts".
  - The table of pair alignments, coloured, *is* Γ: the identity at λ/2, a blurred band
    closer in. *Gain:* the noise matrix of weaves 2 to 5 arrives as something the viewer has
    already measured with darts, not as a definition. Use this return only if the path goes on
    to Γ.
  - Optional, a flat 8 × 8 sheet under the same darts: the mean settles *below* 64 and
    D = 94 > N (SG-D1, checked there). *Gain:* the unpredictable "more than one unit of D per
    element", explained because the sky seen from above is squashed at the rim (the
    orthographic disc). It needs SG-P1's disc, so keep it only in a path that has 2-D arrays.
- **Bridges.** Solid angle; the hat box (bands of equal height have equal area); "average over
  the sky". Phasor lacks `ac.PhasorChain` (a composite of arrows).

## 2. The learner's clock is the hiss bill (the slow valley)

- **The object.** The output-power bowl wᴴRw over weight space, with a ball (the weights)
  rolling down it (EG-P8, CS-P4).
- **Idea 1** (CS-D3, EG-D5, EG-M4; builder, LA, the viewer's ODE course). An adaptive
  beamformer is gradient flow, ẇ = −η(Γw − a₀). In eigen-coordinates each mode solves its own
  first-order ODE: c_i(t) = c_i*(1 − e^{−ηλ_i t}).
- **Idea 2** (P102, P104, D22; LA, Phy, Hear). Superdirective modes have tiny eigenvalues, and
  using one multiplies hiss by about 1/λ_i.
- **Why the second follows from the first.** The bowl's curvature along an eigen-direction is
  λ_i. Curvature sets the mode's time constant, 1/(ηλ_i), and the weight needed to buy that
  mode's gain, which scales as 1/λ_i (w = Γ⁻¹a₀). So the flat floor of the valley is slow and
  expensive at once, for one reason. Mic hiss adds σ²I, which tilts every floor up by σ². The
  ball then stops at the diagonally loaded answer, and stopping early is loading with
  μ = 1/(ηt). The physicist's "too expensive" becomes "never learned". Without the ODE, the
  bill is an algebra fact. Without the bill, the slowness is a numerical nuisance.
- **What the viewer sees and hears.** A long, thin glowing bowl, with a steep wall (the cheap
  modes) and a nearly flat floor (the cliff modes). The ball drops at once and then crawls.
  Beside it, a small polar plot snaps into a broad front-facing beam and then freezes. A
  logarithmic clock races. For the headband at 1 kHz the eigenvalue ratios are
  1 : 3.9 : 74 : 4.5 × 10³ : 6.0 × 10⁵ : 1.6 × 10⁸ : 8.2 × 10¹⁰ : 1.1 × 10¹⁴ (checked). If
  mode 1 settles in 1 ms, mode 4 takes 4.5 s, mode 6 about 43 hours and mode 8 about 3 000
  years. The equations build with the ball: ẇ = −η(Γw − a₀), then c_i' = −ηλ_i(c_i − c_i*),
  then the solution. Heard (EG-H3): a café through the learning headband thins within tens of
  milliseconds, and then nothing more happens.
- **Serves** S3, and S6 (a headband that learns).
- **Returns.**
  - "Fast-forward": force the slow modes in. The café drowns in hiss. *Gain:* the beam the
    learner never reaches is exactly the one the viewer could not afford. The clock and the
    bill are one number, now heard.
  - A hiss dial (mic hiss at −30, then −20 dB). The floor tilts, the ball stops short, and the
    polar plot settles on the loaded optimum. *Gain:* diagonal loading, which otherwise looks
    like an engineer's fudge, is what an honest learner finds on its own (CS-D3, EG-E3).
- **Bridges.** Gradient descent from the ODE course ("roll downhill": dw/dt = −∇J); Γ (from
  weave 1). Note: CS-P4's ratio of 2 320 for three 1 cm mics is the curvature ratio of the
  bowl restricted to the constraint line. The plain Γ eigenvalue ratio is 1 329 (checked).
  Say which one is meant if either is used.

## 3. The window counts the eigen-beams (the concentration gauge)

- **The object.** P37's long periodic ψ axis with the lit window of real directions
  |ψ| ≤ kd (EG-P1).
- **Idea 1** (P37, D10, P35; Geo, Ana, Phy). The pattern is periodic in ψ. Only the window is
  real, and superdirectivity puts its light outside the window.
- **Idea 2** (P102, D13, EG-D2, EG-M1; LA, Comb, Dual). There is an eigenvalue cliff at about
  2L/λ. Each eigenvalue equals (λ/2d) × the fraction of that eigen-beam's light that falls
  inside the window.
- **Why the second follows from the first.** Γ is the average over real directions. So wᴴΓw
  is the light inside the window, while ‖w‖² is the light over a whole period (Parseval).
  Their ratio, the Rayleigh quotient, is therefore the fraction inside, scaled by λ/2d. Count
  beams: a beam is 2π/N wide in ψ and the window is 2kd wide, so 2kd/(2π/N) = 2Nd/λ = 2L/λ of
  them fit side by side. The cliff is where beams stop fitting into the window. Without the
  window, the cliff is a bar chart with no reason. Without the eigenvalues, the window is a
  drawing with no count.
- **What the viewer sees and hears.** One eigen-beam's |pattern|² glows along the axis in its
  mode hue, and a gauge at the side reads "light inside". The array is 32 mics over 4λ. Modes
  0 to 5 keep 100 % inside, mode 6 keeps 94 %, mode 7 70 %, mode 8 30 % and mode 10 0.7 %; the
  light of the later modes towers in the dark outside the window (checked: 1.00 … 0.993, 0.94,
  0.70, 0.30, 0.06, 0.007). The eigenvalue bars in the corner light in step (4.00 six times,
  3.76, 2.81, 1.19, 0.24, …). Then eight beams of width 2π/N are laid tile by tile into the
  window: eight fit, and 2L/λ = 8. Heard: one soft tone per mode at a level set by its
  eigenvalue. The last tones fall below the hiss bed.
- **Serves** S3.
- **Returns.**
  - Hold mode 7 and lower the pitch. The window narrows and the gauge drains. *Gain:*
    frequency alone moves the same weights from cheap to superdirective, so one headband is
    superdirective at 250 Hz and ideal near 8 kHz (K6). That is a new question asked of the
    same strip.
  - Only after weave 1: raise d to λ/2. The window becomes a whole period, every beam is 100 %
    inside, and every eigenvalue is 1. *Gain:* "the cloud is round" (Γ = I) is seen as
    "nothing can fall outside", which joins weave 1's exact D = N to the cliff without a new
    object.
- **Overlap.** P35 and P34's circle carry the same fact with the axis wrapped. Use the strip
  *or* the circle, not both (see "left out", first item).

## 4. The cliff mode stays home (an inefficient speaker is a noisy microphone)

- **The object.** A row of 8 transducers driven, and then listening, in one eigen-pattern
  (EG-P9 with P82).
- **Idea 1** (EG-P9, W14 Chu; Phy, Arch, Dual). Driven in a cliff mode, the row's sound
  sloshes in a near-field halo and the far ring stays dark. The far power per unit drive is the
  eigenvalue: 3.93 for mode 0, 0.086 for mode 3, 4.6 × 10⁻⁵ for mode 5 (EG, checked there).
- **Idea 2** (P104, P97, K14; LA, Hear). A mic array weighted in that same mode collects the
  room's diffuse sound weakly but its own hiss in full. Its noise cost is 1/eigenvalue.
- **Why the second follows from the first.** Reciprocity: the power a weight set sends to the
  far field for unit drive is the diffuse power it collects for unit hiss. Both are wᴴΓw with
  ‖w‖ = 1. Run the film backwards (EG-T7): the halo collapses into the mics, and they hear only
  their hiss. Without reciprocity, the microphone's bill is an algebra fact. Without the
  speaker, "where did the signal go?" has no answer. The sound the mic cannot hear is the sound
  the speaker could not send.
- **What the viewer sees and hears.** A ripple-tank field around the row (`ac.Interference`)
  with two meters, one on a near ring and one on a far ring. The modes step 0 → 5 at equal
  drive. The near/far ratio climbs 1.03, 1.12, 1.29, 1.83, 3.74, 13.4. At mode 5 the halo boils
  and the far ring is black. Heard (EG-H5): walking away from the row, mode 0 fades gently,
  while mode 5 is there up close and gone one step later. Then time runs backwards: the
  wavefronts converge, the speakers become mics, and the output is grey hiss with no voice.
  The smallest case is two transducers in antiphase. Their share is 1 − sinc(kd) = 0.0056 at
  1 cm and 1 kHz (−22.5 dB, checked), both as power sent and as room picked up per unit hiss.
- **Serves** S4 and S3.
- **Returns.**
  - The film run backwards, if the path showed P82 earlier with a beam. *Gain:* reciprocity
    now carries a cost, not only a shape. A superdirective microphone's bill is a speaker that
    cannot speak.
  - [HP] Drive the headphone's own speakers in a cliff mode: loud at the ear, dark across the
    room (EG-Q3, EG-X4, personal sound zones). *Gain:* an outcome the viewer cannot predict.
    The same small eigenvalue that ruins a microphone is a privacy feature when the listener
    is close.
- **Check before narrating.** K14's "2P₀(kd)²/3" for the antiphase pair does not match. With
  strengths ±1 the pair radiates 2P₀(1 − sinc kd) ≈ P₀(kd)²/3 (checked). Reconcile the
  convention or quote the eigenvalue form.

## 5. The cardioid is a box (shape free, loudness billed, orders convolve)

- **The object.** A click through a delayed, subtracted and integrated two-mic pair, drawn in
  time (TW-P6, TW-K3).
- **Idea 1** (TW-P6, P76; Mus, TW). In time, the equalised pair turns a click into a box of
  length τ(θ) = T + d cos θ/c, at most 2d/c = 58 µs for 1 cm (checked).
- **Idea 2** (P90, M19, P96, K5; Hear, Comb, Ana). Two tiny mics make a cardioid at any size
  (D21). The price falls on the bass, as (kd)ⁿ for order n. Order n is (1 − z)ⁿ (Pascal's
  rows with signs), giving cosⁿ-type patterns.
- **Why the second follows from the first.** The pattern is the box's area: proportional to
  T + d cos θ/c, which is 1 + cos θ when cT = d. The box is far shorter than any audible
  period (its first spectral zero is at 17.15 kHz, checked), so every pitch sees the same area
  and the shape does not change with frequency. But a box can only be made from a difference
  by an integrator (a lift of 1/ω), and that lift raises the hiss just as much. The box's
  tininess is both why the shape is free and why the loudness is billed. For order n, n boxes
  convolve. The area of a convolution is the product of the areas, so
  (T₁ + d cos θ/c)(T₂ + d cos θ/c) gives the second-order patterns, and each extra box
  multiplies in one more factor of tininess, kd.
- **What the viewer sees and hears.** Two dots 1 cm apart, with a click arriving from a
  direction that turns. Below them: the front trace, then the rear trace delayed by T and
  flipped, then their sum (one spike up, one spike down). The integrator sweeps the pair into a
  glowing rectangle, and its area becomes the radius of a polar curve that draws a heart as
  the direction turns. A T slider: T = 0 gives the figure-8 (a signed box, with negative area
  behind), cT = d/3 the hypercardioid, cT = d the cardioid. Heard: a voice walking round the
  pair keeps its timbre everywhere and only grows quieter behind. Then the EQ'd output at
  200 Hz has a hiss bed under it (cardioid 1 cm: −8.8 dB at 1 kHz, −22.7 dB at 200 Hz before
  EQ; map R2 convention).
- **Serves** S5, and S6 [HP].
- **Returns.**
  - Second order: a second box convolves in, and the rectangle becomes a triangle. The spikes
    before integration carry Pascal's signs (1, −2, 1). *Gain:* the viewer sees, through the
    convolution they know, why each order multiplies both the pattern (another cos factor) and
    the price (another kd).
  - Only if the path showed delay-and-sum's click smear (P76, TW-P8): set the box beside the
    smear at the same angles. The box stays a box and only its length changes, while the smear
    is a low-pass. *Gain:* why a differential pair rejects without colouring and a big array
    rejects by colouring. That is the headphone rule "differential below ~2 kHz, delay-and-sum
    above" (TW-D3) [HP].
- **Bridges.** An impulse (thing first, then name); the integrator as the inverse of a
  difference (the ODE course has it).

## 6. The cloud of samples (subtraction keeps the voice and drops the room, not the hiss)

- **The object.** The scatter of the two mics' simultaneous samples (X, Y) (K8, D26).
- **Idea 1** (D26, K8; Prob). Var(X − Y) = 2σ²(1 − ρ), and for diffuse sound ρ = sinc(kd).
  Close mics' room noise lies in a thin ellipse along the diagonal, while independent hiss is
  a round blob.
- **Idea 2** (P90, P97; Hear, Phy). Subtraction makes a directional pair at any size, and its
  price is a hiss cliff toward the bass.
- **Why the second follows from the first.** X − Y projects each sample onto the anti-diagonal
  (1, −1). A voice from endfire is a thin line whose width along that axis is 2 sin(kd/2) ≈ kd.
  The room's ellipse has squared width 2(1 − sinc kd) ≈ (kd)²/3 along the same axis. Both
  shrink together, so the voice beats the room by a fixed factor of 3 at every pitch (the
  figure-8's endfire D = 3; checked 2.997 at 1 cm and 1 kHz). That is the directivity. The hiss
  blob does not shrink, so voice over hiss falls as (kd)²: that is the cliff. Directivity and
  its bill are one projection of one cloud.
- **What the viewer sees and hears.** One dot per sample, in three hues: voice (a line), room
  (an ellipse) and hiss (a disc). The anti-diagonal lights up, and the dots project onto it as
  a histogram. A frequency dial falls from 2 kHz to 200 Hz: voice and room fold onto the
  diagonal together while the hiss disc stays, so in the histogram the voice and room humps
  sink under the hiss hump. Heard: the EQ'd difference is clean at 2 kHz and drowning at
  200 Hz.
- **Serves** S5 [HP].
- **Returns.**
  - [HP] The two-ear swap (EG-P16): widen the pair to the earcups' 18 cm and sweep the pitch.
    At 953 Hz the room's cloud is round (ρ = 0). At 1.4 kHz it tilts the other way (ρ = −0.22),
    and now the difference collects *more* of the room than the sum (1.22 against 0.78; both
    checked). *Gain:* an outcome the viewer cannot predict. Because of the sinc's negative
    lobe, subtracting can be worse than adding, so the spacing in wavelengths decides whether
    the sum or the difference rejects the room.
  - Only if the path shows P100's noise ellipse in weight space: the cloud's covariance is σ²Γ,
    the same matrix. *Gain:* the matrix of the linear-algebra pictures is literally the shape
    of the room's noise as recorded. That is another field's view of what Γ means.
- **Bridges.** A scatter plot, variance, and ρ as "how much two signals move together".
  ρ = sinc(kd) comes from weave 1's pair alignment (one pair, two mics); without weave 1 it
  needs its own ten-second derivation.

## 7. The ears' picket fence (the grating lobe as a timing ambiguity, cured by bandwidth)

- **The object.** The cross-correlation of the two ear (or earcup) signals over the band of
  real delays (TW-P9).
- **Idea 1** (K7, P46, D9; Mus, Dyn). A grating lobe is a repetition pitch. A tone's
  correlation repeats in delay with period 1/f.
- **Idea 2** (D31, R3; Hear, Phy; with CS-D2 and TW-D4, builder). Interaural timing becomes
  ambiguous above a frequency set by the head (≈ 760 Hz for 0.66 ms, Woodworth; ≈ 953 Hz for a
  straight 18 cm baseline; checked). Speech is still located, and a device finds its talker by
  a wideband delay estimate before it beams.
- **Why the second follows from the first.** The fence's teeth sit at τ_true + m/f. The shaded
  window of real delays holds a second tooth once 1/f < 2τ_max: that is the ears' "Nyquist",
  the timing half of duplex theory. Teeth with m ≠ 0 move as f changes and the true tooth does
  not. Summed over a band, after whitening so that each frequency gets an equal vote, they leave
  one spike. The failure and its cure are both read off the one fence.
- **What the viewer sees and hears.** Two traces, one sliding over the other; their summed
  product draws the correlation curve over a delay axis whose real window (±0.52 ms for 18 cm)
  is shaded. At 500 Hz one tooth stands in the window; at 2 kHz two or three do, depending on
  the source. Then a chord: each tone draws its own fence in its own hue (a spectrum along the
  curves, the prism look). Stacked and summed, only the true tooth adds up. Whitened speech
  gives one spike with neighbours at 0.06, half-width 72 µs ≈ 8° at broadside (TW, checked
  there), and the spike lights a cone round the ear axis (P112). Heard, binaural: a 500 Hz tone
  lateralised by ITD alone sits clearly to one side; a 1.5 kHz tone wanders; a click is sharp.
  (Phasor lacks binaural rendering, item 10: script-written stereo WAV.)
- **Serves** S6 [HP], and D31 if the path has the head.
- **Returns.**
  - Only if P101's whitening was shown: PHAT divides each frequency by its own strength, as
    Γ^{−½} squashes the noise cloud (TW-K4). *Gain:* the move that made the optimal beam fair
    in space makes the delay estimate fair in frequency; another field's view that turns a
    trick into a principle.
  - Alternative, not in addition: TW-P3's polar plot, where a ghost lobe melts into the plateau
    as the band widens, is this fence in the array's own picture. A path takes one of the two.
- **State the condition** with every crossover number (R3).

## 8. The canceller that cannot touch the voice (Gram–Schmidt inside a hearing aid)

- **The object.** Weight space Cᴺ drawn as a 3-D cartoon, the voice's vector a₀, the plane a₀⊥
  shaded, and w = a fixed arrow along a₀ + an adaptive arrow lying in the plane (HD-P4). In the
  smallest case, C², the plane is the line (1, −1) (HD-P12).
- **Idea 1** (P106, D27; Hear). The null sweeper C_F − βC_B: minimising output power swings a
  null onto the vacuum cleaner.
- **Idea 2** (HD-D4, HD-P4, HD-K2; LA). A null costs 1/(1 − |ρ|²) in hiss, where ρ is the
  delay-and-sum pattern's value at the interferer, and each null uses up one dimension.
- **Why the second follows from the first.** The back-facing cardioid C_B has its null on the
  front, so it lies in a₀⊥: whatever β does, the voice is untouched. The constraint holds by
  construction. To cancel the cleaner, the adaptive arrow must cancel the cleaner's component
  inside a₀⊥. When the cleaner leans toward the voice that component shrinks as √(1 − |ρ|²),
  and the arrow must grow by its inverse, lifting the hiss. So the cost is read off the pattern
  the viewer already has: free on a null, 3 dB on the half-power edge, unbounded inside the
  beam.
- **What the viewer sees and hears.** The cartoon (said once to be a shadow of Cᴺ), with the
  polar plot below and a voice meter and a cleaner meter. The adaptive arrow slides in the
  plane until the cleaner meter reads zero, and the voice meter never moves. Then the cleaner
  walks toward the voice, and a hiss meter reads 0 dB at 30° (on a null), 0.7 dB at 10°,
  4.7 dB at 5° and 8.7 dB at 3° (N = 8 at λ/2; checked). The cartoon then collapses to two
  mics: the plane becomes the line (1, −1), and the hearing aid's β is the arrow sliding along
  it. Heard: the cleaner vanishes behind the voice; as it nears the talker, hiss swells.
- **Serves** S6 [HP].
- **Returns.**
  - More interferers, each taking a dimension: the mean WNG reads 8, 7, 5.9, 5.0, … (HD-P5,
    checked there). *Gain:* a new question answered on the same stage. A headband of 8 can
    cancel a few loud neighbours and still average the café, not seven.
  - A hard reflection of the voice arrives from the side (TW-P13). It lies partly in a₀⊥ and is
    correlated with the voice, so the adaptive arrow uses it to cancel the voice in the fixed
    branch. *Gain:* an unpredicted failure built into the same construction. A canceller's blind
    spot is the target's own echo, which is why it must learn only while the target is silent
    (CS-P9) [HP].

---

## Considered and left out

- **Schelkunoff circle's blaze × the builder's bits** (P35 × CS-P7, CS-K5). Rounding the
  superdirective weights to 8 bits throws the crowded roots off the circle (D 15.8 → 2.7). This
  is vivid, but its second idea is 1/WNG again, which weaves 2 to 4 already make. It is a case
  worth quoting inside weave 3 or 2, not a weave of its own.
- **Reciprocity iterated = power iteration** (EG-P13, EG-K3). Reciprocity supplies one step;
  the convergence comes from iterating, which is outside the object. It also locks onto the
  loudest talker, not the chosen one. A near miss; a good standalone curiosity [HP].
- **Möbius band = an even symmetric FIR filter is deaf at Nyquist** (TP-P3 × TP-K4). The FIR
  half restates D11 (the array is an FIR filter); the surprise lives in the topology alone.
  Keep TP-P3 as a picture (the earcup pair's forced endfire null at 953 Hz).
- **Latency comb × the opening's two sources** (CS-P12, CS-K4 × P2, P10). The second idea is
  the first moved inside the ear: a return, not a weave. As a return it earns its place in an
  ending. *Gain:* the headphone's own lateness is the opening's fan of dark rivers, heard as a
  comb.
- **The self-similarity map × a song's self-similarity matrix** (HD-P1). An analogy (a chorus
  as a grating lobe), side by side.
- **Speckle × the search map's threshold** (CS-K2). The ln M rule is a separate statistic
  placed next to the map.
- **The hat box makes ITD fair over the sky** (SG-D10). True, but the viewer builds nothing on
  it.

## Checks run for this file (NumPy, c = 343 m/s)

- N = 8, uniform u: mean |AF|² = 8.000 at λ/2 and λ (D 8.000); 15.37 at λ/4 (D 4.163); 5.54 at
  0.75λ (D 11.5).
- 32 mics over 4λ (d = λ/8): eigenvalues 4.00 ×6, 3.76, 2.81, 1.19, 0.243, 0.029; in-window
  fractions …, 0.993, 0.940, 0.702, 0.296, 0.061, 0.007; 8 above half the plateau = 2L/λ.
- Headband (8 mics, 2.14 cm) at 1 kHz: eigenvalues 6.29, 1.63, 0.0848, 1.38e-3, 1.04e-5,
  4.0e-8, 7.7e-11, 5.7e-14; ratios to the top as quoted in weave 2. Three mics, 1 cm, 1 kHz:
  ratio of the two small Γ eigenvalues 1 329.
- Two mics: 1 cm at 1 kHz ρ = 0.9944, 1 − ρ = −22.5 dB, endfire voice/diffuse 2.997;
  18 cm: ρ = 0 at 952.8 Hz, −0.2156 at 1.4 kHz (sum 0.784, difference 1.216).
- Antiphase pair, unit strengths: 2(1 − sinc kd) = 0.01117 ≈ (kd)²/3 at 1 cm, 1 kHz.
- Box: 2d/c = 58.3 µs for 1 cm; first zero 17.15 kHz. ITD ambiguity onset 952.8 Hz (18 cm
  straight), 757.6 Hz (0.66 ms).
- Null cost, N = 8 at λ/2: ρ = 0, 0.380, 0.814, 0.931 at 30°, 10°, 5°, 3° → 0, 0.68, 4.72,
  8.72 dB.
