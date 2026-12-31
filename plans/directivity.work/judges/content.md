# Judge: Content (counts double)

Question asked of every path: what can the viewer explain, derive or compute at the end that
they could not at the start? Each list below holds only reasons, mechanisms and results the
viewer could reproduce. Bridges count. Results the path only states without a reason are marked
*(stated)*; they count for less than derived ones. The brief's core is: (a) why big sources beam
and small ones do not, (b) steering, (c) how much directivity is possible (D, its limit,
superdirectivity and its price), plus anything useful for directional-hearing headphones. A path
that teaches a lot but misses most of that core scores lower than one with the same depth that
covers it.

Spot checks I ran myself (numpy, this run): D for 8 elements at λ/2, λ/4, λ, λ/8 = 8.000, 4.16,
8.000, 2.20; the same row in flatland 12.16; 8 × 8 sheet at λ/2 = 94.1 broadside, 81.0 at 30°,
40.7 at 60°; 4 × 4 × 4 cube 27.8; random-vector half-power cap 0.79 % against the array's 11.1 %;
the Gram–Schmidt null price 0.68 dB at 10° and 4.72 dB at 5°; Woodworth ITD 656 µs, 261 → 176
and 342 µs; the 1.22 ratio is π/(π/2 + 1) independent of head size; 1 cm cardioid hiss +11.7 dB at
1 kHz; earcup sum/difference 0.78/1.22 at 1.4 kHz; latency ripple 1.74 dB; 3-mic eigenvalue
(kd)⁴/67.5. All agree with the paths.

One doubt to carry forward (C7, and anyone using TP-P11): "about π silent points per square
wavelength" is Berry's density for waves travelling *in the plane* (k²/4π). A plane cut through
a 3-D diffuse field (plane waves from all directions in space) has k²/6π ≈ (2/3)π/λ², about 18
per m² at 1 kHz, not 27. Check which field TP-P11 renders before the number is spoken.

---

## A1. Subwoofer vs tweeter → no silence below λ; beam ≈ λ/L

1. A wave is the oscillator copied outward: p = A cos ω(t − r/c), λ = c/f; one wavelength of
   extra path is one full turn of phase.
2. Why go complex: cos ωt = (e^{iωt} + e^{−iωt})/2; a sum of tones at one frequency is a chain of
   arrows that turns rigidly, so the chain's length is the loudness at every instant.
3. Two sources: |1 + e^{iψ}| = 2|cos(ψ/2)|, ψ = kd sin θ; dark directions where the path
   difference is an odd half wavelength (9.9°, 31.0°, 59.0° for 1 m at 1 kHz), only almost silent
   at walking distance.
4. The pair's bright fringes predict where a row at the same spacing beams (0°, ±20.1°, ±43.3°),
   so the viewer can count grating lobes from the spacing.
5. Geometric series ⇒ |S| = sin(Nψ/2)/sin(ψ/2); silence = the chain closing into a polygon
   (ψ = 2πm/N), shown on the circumscribed circle.
6. First silence where the edge-to-edge path is one wavelength: sin θ₁ = λ/L (14.5° for the demo
   array; half-power width 12.8°, first sidelobe about −13 dB).
7. A source shorter than λ has no real direction where the chain closes: no silence, so no aim.
   Only size in wavelengths (ka) matters.
8. The chain becomes an arc becomes a piston; first null sin θ = 1.22λ/D *(stated)*.
9. Bridges: far field as parallel rays, ~2L²/λ; intensity ∝ |p|², 1/r, dB.
10. Headband 17 cm at 1 kHz: λ/L ≈ 2, so it cannot beam by size alone.

Ten items, almost all derived, squarely on brief core (a). Nothing on D, steering, listening or
the price of directivity.
**Score 7.** Weakest point: it stops where the brief's second half (how much directivity, at
what cost, steering) begins.

## A2. A friend turns away → a direction is a filter; steer with time

1. Waves, phase delay, far field (bridges); the chain on an eight-element array,
   AF = (1/N) Σ e^{−inψ}.
2. ψ = 2πf d sin θ/c: angle and pitch enter only as f·sin θ, so at a fixed seat a direction is a
   filter.
3. Written beside the moving average H(ω) = (1/N) Σ e^{−iωnτ}: the off-axis array is a moving
   average, so a turned-away voice is low-passed; corner ≈ 0.443 c/(L sin θ) (223 Hz at 30°).
4. Grating lobe heard as a band: f_ring = c/(d sin θ) (4.0 kHz at 30°).
5. A click off axis is N clicks of 1/N; copies that do not overlap cannot cancel, so a click has
   no nulls and its off-axis energy is N·(1/N)² = 1/N (−9.0 dB): silence belongs to one frequency.
6. Steering is a delay τ = d sin θ₀/c; shift theorem x(t − τ) ↔ e^{−iωτ}X(ω); a phase knob is a
   delay right at one pitch, so phase steering squints, sin θ(f) = (f₀/f) sin θ₀ (500 Hz → 90°,
   4 kHz → 7.2°).
7. Headband: side talkers lose everything above 1.79 kHz at 30°, 0.89 kHz at 90°; phase
   steering set at 2 kHz keeps only 1.1–2.9 kHz of its own target, so fractional delays are needed.

Seven solid items, two of them (filter view, squint) genuinely new to most viewers and directly
useful to the headphone. The beam width λ/L is never derived as such, and D appears only as the
1/N plateau.
**Score 7.** Weakest point: no derivation of why big sources beam or of D; the core (a) and (c)
are reached only sideways.

## A3. Phone omni, two holes in an earbud → N² by subtraction, billed in hiss

1. Two close mics: the sum stays omni, the difference ≈ d ∂p/∂x, and a derivative along an axis
   is a dot product with it, hence cos θ.
2. Delay on the rear: Y = 1 − e^{−iω(T + d cos θ/c)}, |Y| ≈ kd(cT/d + cos θ); T slides figure-8 →
   hypercardioid → cardioid.
3. D as peak over average; the hat box gives ⟨cos²θ⟩ = ⅓; D = 1/(α² + (1 − α)²/3): 3, 4, 3.
4. A click through the pair, integrated, is a box of length T + d cos θ/c ≤ 2d/c = 58 µs; its area
   draws the heart; shorter than any audible period, so the shape is the same at every pitch.
5. The hiss is independent per mic and does not cancel; after EQ it grows as 1/(2(kd)²):
   +11.8, +17.8, +23.8 dB at 1 kHz, 500 Hz, 250 Hz (6 dB per octave).
6. Second order (1, −2, 1); Gram–Schmidt with the sphere's average as inner product gives
   u² − ⅓ = P₂, nulls at 54.7°, not 90°.
7. Four mics at endfire stack 1 + 3 + 5 + 7 = 16 = N² (D 15.9) while WNG falls to −45 dB.
8. D ≤ N holds only when the noise is "round"; close mics make it a cigar *(stated)*.
9. Returns: a near talker behind is notched only to about −12 dB in the bass; at broadside the odd
   orders vanish, so a small headband listens along its length.
10. Device rule: differential below about 2 kHz, delay-and-sum above.

Ten deep items, all derived and each worth having for the headphone. Covers (c) thoroughly and the
small-source side of (a); nothing on big arrays, λ/L or steering.
**Score 8.** Weakest point: the viewer never learns why a big source beams, half of the brief's
first question.

## A4. The megaphone → a beam is borrowed (narrative)

1. In step, N sources give N times the pressure, N² the intensity (+20 log N); independent ones
   add power (+10 log N): +18 dB against +9 dB for eight.
2. D = 4π I_max / ∮ I dΩ, peak over average; the hat box, ∮ dΩ = 2π ∫ du.
3. |S|² averaged over the sky is N when every pair turns through whole turns (λ/2, or 2d/λ whole),
   so D = N²/N = N; at λ/4 D = 4.16, at λ again 8 (ghosts cost nothing).
4. Reciprocity (shown): a listening beam hears diffuse noise at 1/D; critical distance grows as
   √D (0.57 → 1.14 m).
5. A megaphone redistributes rather than amplifies (horn loading set aside, said so).

Five items, honest and well chosen, but the beam itself (why the finger forms, how wide) is never
explained, and nothing on steering or cost.
**Score 5.** Weakest point: the budget is taught but not the beam it budgets.

## A5. Festival sticks → flatness beams, curvature covers (narrative)

1. Beam width ≈ λ/L *(stated with the edge-path picture)*; a tall line paints a thin, wide sheet.
2. Far field starts about 2L²/λ (47 m for 2 m at 2 kHz); inside it the beam is a tube.
3. A curved line gives the same coverage at every pitch; each direction gets about λ × the local
   radius of curvature *(stated; stationary phase left out)*.
4. Cardioid subs: delay T = d/c and |Y| = 2|sin((ωT + kd cos θ)/2)|; the big pair's heart lasts
   about an octave.
5. Shape depends only on cT/d, so the sub pair and the earcup pair are one object; the small one
   pays in hiss *(one sentence)*.

Five items, mostly stated. Pretty and practical for line arrays, little a viewer could derive.
**Score 4.** Weakest point: almost every result is asserted; the viewer leaves knowing facts about
concert rigs, not mechanisms.

## A6. A snap behind you → the head is an array; the headphone a second head

1. Waves bend round obstacles smaller than about λ/2π: shadow onset at ka = 1, 624 Hz.
2. ITD = (a/c)(θ + sin θ): 656 µs at 90°, ~10 µs per degree near the front.
3. Phase-clock ambiguity once half a period fits inside the largest delay: ≈ 760 Hz.
4. Ratio π/(π/2 + 1) = 1.22, independent of head size: duplex theory from two numbers.
5. Two receivers hear one cone; a 10° head turn splits front from back (261 → 176 vs 342 µs).
6. Cross-correlation R(τ) = Σ x_L x_R(t + τ): a tone gives a picket fence (teeth at τ₀ + m/f),
   whitened speech one spike; "find in time, listen in frequency".
7. On the head: an open 9 cm ring goes deaf at 1.46 kHz, a rigid head never does; a new order every
   624 Hz *(Bessel zeros named, not derived)*.

Seven items, well derived and the best path for the receiver side. But directivity of sources and
arrays (λ/L, D, steering, its limits) is almost absent: this is a video on binaural hearing.
**Score 6.** Weakest point: off the brief's core; a viewer could not compute a beam width or D.

## A7. A cupped hand → about 2L/λ cheap beams; the learner never finds the rest

1. Reciprocity (shown as a film run backwards); delay-and-sum τₙ = xₙ sin θ₀/c.
2. Scaling: the headband is the demo array three octaves down; D 8 → 1.29 at 1 kHz.
3. Real directions fill |ψ| ≤ kd; beams λ/L wide fit 2L/λ times, beside the sampling theorem.
4. D = |wᴴa₀|²/(wᴴΓw), Γ_mn = sinc(k d_mn) (the sky's average of pair alignments).
5. Cauchy–Schwarz: D ≤ N when Γ = I.
6. Eigen-beams: eigenvalue = (λ/2d) × the share of light inside the window; Σλᵢ = N; at 250 Hz
   7.87 of 8 sits in the omni mode.
7. Hiss ∝ 1/eigenvalue: superdirectivity is light outside the window.
8. Gradient descent ẇ = −η(Γw − a₀) is x′ = Ax; mode i settles as 1 − e^{−ηλᵢt}, so the costly
   modes are the slow ones; stopping early is diagonal loading, μ = 1/(ηt).

Eight deep items covering (c) with real rigour. The beam-width rule λ/L that the count rests on is
"half-known", not built; no chain, no polygon, no steering beyond tapes.
**Score 7.** Weakest point: the foundation (why a beam is λ/L wide) is assumed, so the counting
stands on air for this viewer.

## B1. Two arrows that add to nothing → D = N exactly, a gift of 3-D

1. Geometric series ⇒ |S| = sin(Nψ/2)/sin(ψ/2); zeros are roots of unity, ψ = 2πm/N (polygon,
   folded square, star {8/3}).
2. Bound off the beam: the chain is trapped on a circle of radius 1/(2 sin ψ/2) and |S| ≤ 1/sin(ψ/2),
   while on a bright fringe it grows as N: that is why big arrays beam.
3. Wave, phase delay, far field: a far listener receives exactly this chain with ψ = kd sin θ.
4. First silence sin θ = λ/L (14.5°); the pair's fringes predict the row's beams.
5. Euler and the cosine identity; a closed polygon spins as a point, silent at every instant.
6. Independent against in-step sources: +9 against +18 dB, off-beam √N.
7. D = 4π I_max/∮ I dΩ; ∮ dΩ = 2π ∫ du (Archimedes: u uniform).
8. |S|² = N + Σ_{n≠m} e^{i(n−m)ψ}; ⟨e^{imψ}⟩ = sin(mkd)/(mkd) = 0 at kd = π ⇒ D = N.
9. Predict-wrong cases: λ/4 gives 4.16 (less, with equal weights), λ gives 8 again despite ghosts
   (whole turns, not "no ghosts"), and flatland gives 12.16, because only on a 2-sphere is the
   cosine uniform.

Nine items, every one derived, and both of the consult's leads (the phasor sum and D) reached
completely. No steering, no listening, no superdirectivity cost.
**Score 8.** Weakest point: ends at D = N without saying how to beat it or what that costs, the
part the headphone builder most needs.

## B2. The game: where do I stand? → the learner stops on the cheap beams

1. Reciprocity (one picture); listening is S = wᴴa(θ), with the complex dot product and its reason.
2. Γ_nm = sinc(k d_nm) as the shape of the room's noise, seen in a two-mic sample cloud
   (thin ellipse close, round at λ/2).
3. D(w) = |wᴴa₀|²/(wᴴΓw); Cauchy–Schwarz ⇒ D ≤ N when Γ = I.
4. max D = a₀ᴴΓ⁻¹a₀ at w ∝ Γ⁻¹a₀ (whitening, change of basis); toward N² at endfire (two mics
   1 → 4).
5. WNG = |wᴴa₀|²/(wᴴw): the hiss price.
6. ẇ = −η(Γw − a₀) is x′ = Ax; mode clocks 1 ms, 27 ms, 5 s, 76 min against D 0.93 → 15.9 and
   WNG +5.5 → −45.2 dB.
7. Early stopping = diagonal loading, 1 − e^{−ηλt} ≈ λ/(λ + μ), (Γ + μI)⁻¹a₀.

Seven deep items: the optimal-beamformer story the headphone builder needs. But the beam is a
score found by dragging, never explained; no λ/L, no polygon, no steering by delay.
**Score 7.** Weakest point: the physical beam (why there is one, how wide) is skipped for the
matrix that optimises it.

## B3. The slit on an endless curve → 2L/λ words; the rest is hiss

1. A(ψ) = Σ wₙ e^{inψ} is periodic (the transform of N ones, a callback); ψ = kd sin θ, so real
   directions are the window |ψ| ≤ kd, with the semicircle projecting onto it (ticks crowd at
   the edges).
2. Steering is the shift theorem: wₙ e^{−inβ} ⇒ A(ψ − β); the beam fattens as 1/cos θ₀
   (12.8° → about 25.6° at 60°) because the ticks crowd.
3. Grating lobes are aliasing: no ghost while d < λ/(1 + |sin θ₀|) (60° needs d < 0.536λ).
4. Beam width 2π/N in ψ; 2kd/(2π/N) = 2L/λ beams fit, beside 2BT; exactly N at λ/2.
5. Parseval: ‖w‖² is the mean of |A|² over a period; wᴴΓw is the mean over the window.
6. Rayleigh quotient: eigenvalue = (λ/2d) × the share of a beam's light inside the window; the
   cliff falls where 2L/λ beams stop fitting (100 % … 94, 70, 30, 6, 0.7 %).
7. Superdirectivity is light parked outside the window; hiss ∝ 1/λᵢ; lowering the pitch alone
   turns cheap weights superdirective; at λ/2 Γ = I.
8. The headband holds 1, 2, 4, 8 beams at 1, 2, 4, 8 kHz; the ears are a two-sample array
   (ambiguity ≈ 760 Hz, wrap at 953 Hz for 18 cm).

Eight items, but each is a large one and they cover all three parts of the brief: beam width (from
the window), steering and its cost in width, grating lobes, the count of cheap beams, and why
superdirectivity costs. The single frame (window on a periodic curve) unifies them.
**Score 9.** Weakest point: D itself is never written as peak over average, so the viewer gets
"how many beams" and "what hiss" but not the directivity number the brief names.

## B4. The sky is a curve in eight dimensions (narrative)

1. A direction is a point a(θ) in Cᴺ; |AF| = |a₀ᴴa(θ)|/(‖a₀‖‖a(θ)‖), the cosine between two
   points (Cauchy–Schwarz normalised).
2. A ghost beam is the curve passing through the target again; at λ/2 the curve closes.
3. Random directions in Cᴺ have ⟨cos²⟩ = 1/N; D = 1/⟨cos²⟩ = 8.000 at λ/2 (4.16 at λ/4, 2.20 at λ/8).
4. A curve is not a cloud: a random vector is in the half-power cap 0.8 % of the time, the array's
   curve 11 %, because it must pass through home continuously.
5. A null is one Gram–Schmidt step, w = a₀ − (bᴴa₀/bᴴb) b; hiss × 1/(1 − |ρ|²): 0, 0.7, 4.7, 8.7 dB.
6. Each null spends a dimension: mean WNG = N − K.
7. |aᴴb| = |bᴴa|: the search map is the pattern mirrored.
8. A canceller removes part of the voice through its own echo: learn only while the talker is
   silent.
9. Two ears know one point; front and back coincide; a head turn separates them.

Nine items, most stated with their reason rather than derived line by line (as a narrative should).
It is the narrative path that teaches the most, and the only one that reaches D, nulls and their
price. It never explains beam width.
**Score 6.** Weakest point: why a beam is λ/L wide, the first question of the brief, is absent.

## B5. Pascal's triangle with signs → N² by odd numbers, 6 dB/octave per order

1. Signed Pascal rows are finite differences: f(x + h) − f(x) ≈ h f′, f(x + h) − 2f(x) + f(x − h) ≈ h² f″.
2. p(x + d) − p(x) ≈ d ∂p/∂x ∝ kd cos θ, a dot product with the axis: two blind dots hear direction.
3. Y ≈ iω(T + d cos θ/c); the integrator ∫₀^τ e^{−iωt} dt = (1 − e^{−iωτ})/(iω) is a box of length
   τ(θ) ≤ 58 µs whose area draws the pattern, the same at every audible pitch.
4. D = 2|f(u₀)|²/∫₋₁¹ |f(u)|² du (sphere average via the hat box); D(α) = 1/(α² + (1 − α)²/3),
   dD/dα = 0 ⇒ α = ¼, D = 4 (the hypercardioid derived, not quoted).
5. (1, −2, 1) alone hears cos²θ, D = 5 (⟨u⁴⟩ = 1/5); Gram–Schmidt gives u² − ⅓ ∝ P₂, nulls at 54.7°.
6. Orthonormal pattern n stands √(2n + 1) high at the tip ⇒ D_max = Σ(2n + 1) = N² (0.93, 2.93,
   5.01, 7.02 ⇒ 15.9).
7. Var(X − Y) = 2σ²(1 − ρ), ρ = sin kd/kd ≈ 1 − (kd)²/6: subtraction shrinks voice and room
   together (fixed ratio 3) while the hiss stays.
8. Signal ∝ (kd)ⁿ, hiss flat ⇒ +6n dB per octave toward the bass (+11.8, +17.8, +23.8 dB).
9. The box's first spectral zero is the comb at the top (17.2 kHz for 1 cm, 8.6 kHz for 2 cm): the
   spacing trade in one number; box ∗ box multiplies patterns and prices.
10. WNG +5.5 → −45.2 dB up the square; at broadside the odd columns vanish (1, 1, 2.25, 2.25), so
    small arrays listen at endfire.
11. Earcups 18 cm at 1.4 kHz: the difference collects more room than the sum (1.22 vs 0.78);
    a near talker behind is notched only to about −12 dB.

Eleven items, each derived and each a step the viewer could redo on paper; the most complete
treatment of brief part (c) and the most useful to the headphone builder. Like A3, it never builds
a large array's beam.
**Score 9.** Weakest point: "why big sources beam" and steering are missing, so it answers the
small-array half of directivity superbly and the big-array half not at all.

## B6. Roots of unity in prism colour → outline, not count (narrative)

1. 1 + z + … + z⁷ = (z⁸ − 1)/(z − 1) = Π (z − z_k): |AF| is the product of distances to the roots;
   silences are the roots.
2. Only the arc |ψ| ≤ kd is real: raising pitch laps z = 1 (ghost), lowering it shrinks the arc
   so no root is reached (small sources are omni); crowding roots into the arc is
   superdirectivity *(price stated)*.
3. On a sheet, silences are lines; under jitter they break into whirls of winding ±1 that come in
   pairs and survive errors, while a line array's null fills in.
4. Line: D = N; sheet: dΩ = du dv/cos θ, so the rim is squashed and D → (π/2)N (94.1 for 8 × 8;
   81.0 at 30°, 40.7 at 60°); a cube of the same 64 gives 27.8: outline, not count.
5. A rigid head-sized sphere of mics never goes deaf; an open one does near 1.96 kHz *(named)*.
6. A ring of 8 round the head beats a forehead row at 1 kHz (D 4.0 vs 1.3).

Six items; the polynomial view and the sheet's (π/2)N are genuine and unusual, and all the numbers
check. Most are stated rather than derived, and beam width is shown only as an arc length.
**Score 6.** Weakest point: the beautiful whirls carry the one result (robust nulls off a line) that
the viewer can least reproduce.

## B7. The moving average on the floor → a direction is a filter; steer with time

1. h[n] = (1/N) Σ δ[n − m] ⇒ H(ω); laid on the floor, τ = d sin θ/c ⇒ AF(θ), with ωτ and kd sin θ
   the same ψ: a closed polygon is a silent direction and a notch at once.
2. H(u, f) = Σ wₙ e^{−i2πf xₙ u/c} depends only on f·u.
3. Off-axis corner ≈ 0.443 c/(L sin θ) (223 Hz at 30°); ring at c/(d sin θ) (4.0 → 2.0 kHz).
4. A click off axis: N clicks of 1/N, energy 1/N, a plateau at −9.0 dB with no nulls: the
   budget with no integral.
5. Shift theorem: steering by a phase ramp; x(t − τ) ↔ e^{−iωτ}X(ω) says a delay is a phase
   proportional to frequency, so phase steering squints, sin θ(f) = (f₀/f) sin θ₀.
6. A Hann taper lowers sidelobes from −13.3 to −31.5 dB (a callback with a job).
7. The two-mic box (≤ 58 µs) rejects without colouring, giving the split: differential below
   ~2 kHz, delay-and-sum above.
8. Headband: corners 1.79, 1.03, 0.89 kHz; 2.14 cm spacing pushes the ring to 16 kHz; phase
   steering set at 2 kHz keeps only 1.1–2.9 kHz of the target.
9. Inside the ear: leak + processed sound, 1 + g e^{−iωτ}, notches at odd multiples of 1/(2τ)
   (0.5, 1.5, 2.5 kHz for 1 ms); a leak 20 dB down leaves 1.7 dB ripple.

Nine items, every one derived from the moving average the viewer owns; covers steering and
broadband behaviour better than any other path and ends on a latency budget the headphone builder
can use. Beam width λ/L and D are reached only through the corner formula and the 1/N plateau.
**Score 8.** Weakest point: "how much directivity is possible" gets one number (1/N) and no limit
or price beyond the box sentence.

## C1. The café row → a beam dims the room by D; stand √D farther

1. Wave, phase delay; Δ = d sin θ = x·û.
2. Delay-and-sum: the voice adds to N, babble to about √N (random walk), so +9 dB for eight.
3. Going complex earned; chain S = Σ e^{−inψ} = sin(Nψ/2)/sin(ψ/2) beside the geometric series;
   closed polygon at sin θ₁ = λ/L.
4. ⟨|S|²⟩ = N off the beam; darts on the hat box ⇒ D = N²/N = N; DI = 10 log D.
5. Reciprocity in use: a listening beam dims diffuse babble by D, so critical distance grows as √D
   (0.57 m → 1.14 m).
6. Off-axis talkers are dulled, not silenced (headband corner 1.79 kHz).
7. The headband is the demo array at 125 Hz: D 1.29 at 1 kHz; a 30° beam at 1 kHz needs 58 cm.

Seven items, all derived, covering (a) and the D half of (c) end to end, through listening. No
steering beyond delay-and-sum, no superdirectivity.
**Score 7.** Weakest point: it ends by showing the headband fails and offers no mechanism for doing
better, so the brief's "how much is possible" stops at N.

## C2. The beam run backwards → a superdirective mic is a speaker that cannot speak

1. Delay-and-sum by clicks; time reversal: the same delays as speakers converge on the talker.
2. Reciprocity G(x, y) = G(y, x) *(stated, proof left out, said so)*.
3. D = 4π I_max/∮ I dΩ; ½∫₋₁¹ e^{ikdu} du = sin kd/kd.
4. Two pulsating spheres: P = 2P₀(1 ± sin kd/kd); antiphase ≈ P₀(kd)²/3: a small dipole hardly
   radiates.
5. Γ_mn = sinc(k d_mn); wᴴΓw is both the far power a weighting sends and the diffuse power it hears.
6. Eigen-patterns of a row: mode 0 sends 3.93, mode 5 sends 4.6 × 10⁻⁵; the rest stays as near field.
7. WNG ∝ 1/λᵢ: a mic weighting that a speaker cannot radiate is one the mic hears only as hiss.
8. Two mics: eigenvectors (1, 1) and (1, −1) at every spacing; the earcups swap at 953 Hz.
9. Coda: the headphone's own speakers in a cliff mode are loud at the ear and dark across the room.

Nine items, and the only path that gives a *physical* reason why superdirectivity costs (the
pattern stays home as near field). No beam width, no λ/L, no steering.
**Score 7.** Weakest point: the viewer never sees why an ordinary beam is as wide as it is, so the
"cliff" has no baseline to fall from.

## C3. Rewind: the second head (narrative)

1. Two points hear a delay d sin θ/c; Young's fringe spun about the ear axis is a cone.
2. Front 30° and back 150° give the same ITD; a 10° turn gives 176 vs 342 µs.
3. Waves wrap round an obstacle until ka ≈ 1 (624 Hz), then a shadow forms.
4. ITD = (a/c)(θ + sin θ), 656 µs; timing wraps at ≈ 760 Hz; ratio 1.22 for any spherical head.
5. Speech is one correlation spike where a tone is a fence.
6. A ring on the head: phase kR cos(φ − θ_s); usable orders ≈ ka, so D ≲ (ka + 1)², tiles 1, 4, 9,
   16, 25 *(Bessel named, not derived)*; a rigid head keeps every channel alive.
7. The head alone gives left/right but no forward beam; ideal per-cup ceilings about 7–9 dB DI.

Seven items, a few stated; D ≲ (ka + 1)² is a real limit on directivity for a head-sized array and
is the one result the other head paths lack. Little on sources, beams or steering.
**Score 6.** Weakest point: the core of the brief (beams, D for arrays, steering) appears only in
the closing ledger.

## C4. Who is talking? Finding and listening are one dot product

1. A direction is a vector a(θ)ₙ = e^{ikxₙ sin θ}; listening is y = wᴴx, with the conjugate's reason.
2. The beam pattern is the cosine |aᴴb|/(‖a‖‖b‖) between two directions.
3. |a(θ)ᴴa_s| = |a_sᴴa(θ)|: the search map is the pattern mirrored, so resolution is the beamwidth;
   two talkers in one beam blur into one peak.
4. Deflation: a quiet talker under a loud one's sidelobe appears once the loud one is nulled.
5. A null is a projection: ‖w‖² = ‖a₀‖² sin²∠(a₀, b), hiss × 1/(1 − |ρ|²): free at 30°, 0.7 dB at 10°,
   4.7 at 5°, 8.7 at 3°.
6. Mean WNG = N − K: each null spends one microphone.
7. The target's own echo is cancelled with the interferer: learn only while the target is silent,
   from about 2N snapshots.
8. Cross-correlation: a tone is a fence, whitened speech a spike; find in time, listen in frequency.
9. Two mics: y = C_F − βC_B, the hearing aid's one knob.

Nine items, derived and the most directly useful as a device loop. The beam width is read off a
drawn pattern rather than built, and D is never defined.
**Score 7.** Weakest point: it takes the beam pattern as given, so "why a direction is louder" is
answered by algebra, not by a mechanism the viewer sees.

## C5. Only clicks → a voice has a film; box below 2 kHz, bowtie above

1. A clap is an impulse (thing first); arrival tₙ = xₙ sin θ/c; off axis the array plays its own
   shape back as a staircase of clicks (fan, bowtie); delaying each tape rotates the fan: steering.
2. Copies that do not overlap cannot cancel: off-axis energy N·(1/N)² = 1/N, so D ≈ N with no
   interference at all; a click has no silences.
3. H(θ, f) = (1/N) Σ e^{−i2πf xₙ sin θ/c} depends only on f·sin θ.
4. A tone is the case where copies overlap: silence where the smear L sin θ/c is one period,
   sin θ = λ/L; a beam exists only where the smear is shorter than a period.
5. Off-axis corner 0.443 c/(L sin θ): duller, not only quieter (headband 1.79, 1.03, 0.89 kHz).
6. Widening the band fills the nulls into a plateau at −9.0 dB = 1/N.
7. Two mics: delay, subtract, integrate, (1 − e^{−iωτ})/(iω) = ∫₀^τ e^{−iωt} dt, a box τ(θ) =
   T + d cos θ/c ≤ 58 µs, first zero 17.15 kHz: shape free at every pitch, loudness billed.
8. Box ∗ box: area τ₁τ₂, cardioid² 1, ¼, 0, Pascal's signs 1, −2, 1.
9. The split: differential below ~2 kHz, delay-and-sum above; true delays because the fill time
   (0.44 ms at endfire) is not short against speech; phase knobs keep only 1.1–2.9 kHz.

Nine items that touch all three parts of the brief (beam width from the smear, steering, D ≈ N,
the differential pair and its bill), each from one idea, time. The bill is said but not counted
(no hiss in dB), and D is approximate.
**Score 8.** Weakest point: the price of the box is a sentence, not a number, so superdirectivity's
cost is named but not computed.

## C6. Why your phone is not a spy mic → the square and its bills

1. Close mics: sum omni, difference figure-8; delay the rear and subtract for a heart at any size;
   the hinge opens only by kd.
2. Hiss after EQ: +11.8, +17.8, +23.8 dB at 1 kHz, 500 Hz, 250 Hz for 1 cm.
3. Var(X − Y) = 2σ²(1 − ρ), ρ = sin kd/kd: voice and room shrink together (ratio 3), hiss does not.
4. D = 3 cardioid, 4 hypercardioid (⟨u²⟩ = ⅓).
5. Gram–Schmidt on 1, u, u² ⇒ u² − ⅓, nulls at 54.7°.
6. The diffuse-noise matrix's eigenvectors are the multipoles: eigenvalues 3, (2/3)(kd)²,
   (kd)⁴/67.5 with (1, 1, 1), (−1, 0, 1), (1, −2, 1) + correction; each order (kd)² quieter.
7. D = |wᴴa₀|²/(wᴴΓw); D_max = Σ|qᵢ(u₀)|² = 1 + 3 + 5 + 7 = 16; hiss Σ|qᵢ|²/λᵢ.
8. WNG +5.5 → −45.2 dB; −45 dB eats 7.5 bits of a 16-bit converter (6.02 dB per bit).
9. At broadside the odd orders vanish: line the mics along the look.
10. A learner takes 1 ms, 27 ms, 5 s, 76 min for the four layers; hiss tilts the floor to the
    loaded answer.
11. Near talker behind: about −12 dB at 200 Hz; earcups' sum/difference swap (1.22 vs 0.78).

Eleven items, deep and well checked; the eigenvector view of the multipoles is a real gain over A3.
Like A3 and B5, nothing on big arrays or steering, and it crowds three costs (hiss, bits, time) into
one ending.
**Score 8.** Weakest point: the brief's first question (why big sources beam) is never asked.

## C7. The room's skeleton (narrative)

1. A source: P = (A/r) e^{−ikr}, hue = phase, 1/r.
2. Two sources: |1 + e^{iψ}| = 2|cos ψ/2|; at finite distance a river is only ≈ λ/(4R) deep
   because the two amplitudes differ (−23 … −52 dB at 3 … 100 λ).
3. Exact silence needs at least three sources; silent points are born in pairs of opposite winding.
4. A beam is the one direction where every arrow agrees; sin θ₁ = λ/L; the dark cones are
   silences only at infinity, falling 12 dB per doubling against 6.
5. The pair's fringes predict the row's beams.
6. D = N at λ/2 *(stated)*.
7. A diffuse field is speckle whose dark grains are exact zeros, about π per square wavelength
   (see the doubt at the top: 2-D vs 3-D field).
8. A near talker behind a null is never cancelled past about 1/(2kr); nulling mics belong off one
   line.

Eight items, several unusual and true, but the directivity core is thin: D is stated, steering and
the price of directivity are absent, and the climax (speckle density) is about rooms, not sources.
**Score 5.** Weakest point: its showcase teaches topology of silence, not directivity; the beam
itself gets one inset.

---

## Ranking on content

| Score | Paths |
| --- | --- |
| 9 | B3, B5 |
| 8 | A3, B1, B7, C5, C6 |
| 7 | A1, A2, A7, B2, C1, C2, C4 |
| 6 | A6, B4, B6, C3 |
| 5 | A4, C7 |
| 4 | A5 |

Top five on content that are still unlike one another: **B3** (the window: beam width, steering,
aliasing, the count of cheap beams, superdirectivity as light outside), **B5** (differential
microphones to N², priced in hiss), **B1** (the phasor chain and D = N, exactly), **B7** (a direction
is a filter, steer with time), **C5** (everything in clicks). B7 and C5 overlap (fan, plateau,
squint); if only one stays, C5 covers more of the brief and B7 is richer for the headphone. A3 and
C6 are near copies of B5's content and lose to it.

Narrative paths: **B4** teaches the most (D = 1/⟨cos²⟩, the cosine pattern, nulls as projections and
their price, N − K), ahead of B6 and C3; A5 teaches least.

No path covers the whole brief. Every top path misses one of (a) big-source beaming, (b) steering,
(c) the limit and its price: B5/A3/C6 miss (a) and (b), B1/C1 miss the price, A7/B2/C2/C4 assume the
beam. B3 and C5 come closest.

SCORES: A1=7, A2=7, A3=8, A4=5, A5=4, A6=6, A7=7, B1=8, B2=7, B3=9, B4=6, B5=9, B6=6, B7=8, C1=7, C2=7, C3=6, C4=7, C5=8, C6=8, C7=5
