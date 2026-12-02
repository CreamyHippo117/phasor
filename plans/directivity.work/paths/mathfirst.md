# Paths, family B: opening from a mathematical picture or puzzle

Seven paths that open on a picture or puzzle the viewer can play with before any physics
(arrows adding to zero, a game, a slit on a periodic curve, a curve in Cᴺ, Pascal's signed
rows, roots of unity, a moving average laid on the floor), and that lean on the viewer's own
courses as written callbacks. Map ids as in `map.md`. Weaves are cited by file and rank in
`weaves.md`: **sen-n** (across senses), **fld-n** (across fields), **scl-n** (across scales),
**crs-n** (across courses). [HP] = touches the headphone thread.

Corrections kept throughout: the second-order eigen-beam is P₂ = (3cos²θ − 1)/2 with nulls
at 54.7°, not cos²θ (EG); D ≤ N is a Cauchy–Schwarz bound only where Γ = I; D = N exactly
needs uniform u (a 3-D world) and 2d/λ a whole number (TP-M4, TP-M5); flat grids exceed N
(SG-D1); two-source "rivers" are only almost silent at walking distance (TP note on P2);
sphere-model ILD is at most about 11–13 dB (SG); the ears' "grating lobe" is not heard as a
pitch (sen, doubts on K7); the null near a close interferer is limited to about 1/(2kr).

---

## B1. Two arrows that add to nothing

**A:** two unit arrows on the complex plane that sum to zero. **B:** a beam is borrowed, and
its budget is exactly N at half a wavelength, a fact that holds because the sky is a sphere.
The video opens on a puzzle with no physics: turn the second arrow until the sum vanishes;
then three, four, eight arrows, each turned ψ more than the last; when do they close? The
viewer finds the roots of unity, the closed octagon, the folded square and the star {8/3}
(P16), and the geometric series from their course writes the chord as sin(Nψ/2)/sin(ψ/2),
which the circumscribed circle shows with no algebra (P15). Only then do the arrows get a
body: a speaker is their oscillator, the air copies it r/c later, one wavelength of extra
path is one turn, so a far listener at angle θ receives exactly this chain with ψ = kd sin θ.
The opening pair comes back as two speakers 1 m apart at 1 kHz, with its fan of dark rivers
(9.9°, 31.0°, 59.0°, "almost silent, darker the farther you go"), and as speakers are added
at the same spacing the pair is seen to decide the crowd's beams: off its bright fringes the
chain is trapped on a circle of radius 1/(2 sin ψ/2); on them it escapes and grows as N (scl-1,
P17). The chain then spins at ω and its shadow on the real axis is the pressure at the ear:
a closed polygon spins as a point, silent at every instant in the far field (sen-1, P20).
The skeptic asks where eight speakers in step find 64 times the power ahead; darts thrown on
Archimedes' hat box sweep ψ evenly through exactly one turn at λ/2, every cross term averages
to zero, and the running mean of |S|² settles at 8.000, so D = N (fld-1, K2). Three returns
test the rule: at λ/4 the mean settles at 15.4 (D = 4.16); at d = λ it is 8.000 again although
ghost beams now stand in the sky (whole turns, not "no ghosts"); and in a flat world the same
row would score D = 12.16, because only on a 2-sphere is a random direction's cosine uniform
(TP-M5, TP-Q9).

- **Mode:** derivation.
- **Spine.** (1) Loudness in a direction is the length of a chain of arrows; a silence is a
  closed polygon, a root of unity. (2) Big sources beam because only on the beam can the chain
  escape its circle. (3) A beam is borrowed: averaged over the sky the power is exactly N when
  the spacing turns every pair of arrows through whole turns, which needs a 3-D sky.
- **Central picture:** P14 (with P15's circle and P17's escaping/trapped pair); P63's hat box
  is the second stage, joined through K2.
- **Weaves and what each return adds.**
  - scl-1 (the pair decides where the crowd can beam). Return of the opening pair as the
    chain's first two arrows: the viewer's own prediction of the rivers already held every
    direction's verdict. Return at λ/2: four of the five escaping fringes leave the window, so
    the viewer can count beams for any spacing before the array is drawn.
  - sen-1 (the tone is the chain, spinning). Gains why a complex number is what reaches the
    ear and that a null is silent at every instant. Return with random phases (independent
    noises, per the doubt): 8 sources in step +18 dB, independent +9 dB, so off the beam is
    √N, not silence, and D = N is heard as 9 dB.
  - fld-1 (darts turn the chain into a random walk). Returns at λ/4 (why λ/2 is special) and
    at λ (an outcome the viewer predicts wrong). The flatland case is this path's own return:
    the same darts on a circle instead of a sphere, the mean no longer N.
- **Bridges** (ODEs, linear algebra, Fourier are known; waves are not): a wave from the
  oscillator (λ = c/f, c = 343 m/s, k = 2π/λ), phase delay ("one wavelength of path is one
  turn"), superposition, far field as parallel rays (2L²/λ, said "about"), Euler and
  cos ωt = (e^{iωt} + e^{−iωt})/2 before going complex, intensity ∝ |p|², 1/r and dB in one
  phrase each, solid angle and the hat box in about ten seconds.
- **Equations on screen, in order.**
  1. 1 + z + … + z^{N−1} = (z^N − 1)/(z − 1), with z = e^{iψ} (callback: the geometric series)
  2. zero ⇔ z^N = 1, z ≠ 1 ⇒ ψ = 2πm/N (callback: roots of unity)
  3. p = A cos ω(t − r/c); cos ωt = (e^{iωt} + e^{−iωt})/2
  4. ψ = kd sin θ ⇒ first silence sin θ = λ/L (demo array 8 × 17.15 cm: 14.5°)
  5. |S| = sin(Nψ/2)/sin(ψ/2) ≤ 1/sin(ψ/2) off the beam
  6. D = 4π I_max / ∮ I dΩ, with ∮ dΩ = 2π ∫ du
  7. |S|² = N + Σ_{n≠m} e^{i(n−m)ψ}, and ⟨e^{imψ}⟩ = sin(mkd)/(mkd) = 0 at kd = π
  8. D = N²/N = N (and 4.16 at λ/4, 8 at λ, 12.16 in flatland as worked numbers)
- **Headphone thread:** not touched (a closing line could note the 18 cm ear pair is λ/2 at
  953 Hz, but nothing depends on it).

---

## B2. The game: where do I stand to hear the most?

**A:** a game, four speakers in a row and "drag the listener to where it is loudest". **B:** an
adaptive headphone finds the cheap beams on its own in milliseconds and never the expensive
ones, because hiss cost and slowness are the same eigenvalue. The game is played from above:
the viewer drags a listener round four speakers λ/2 apart while a meter scores |S|², and finds
the beam ahead (16) and the dark places between. Then the game turns inside out: the listener
is pinned, the speakers become microphones (the film run backwards, P82), and the player moves
four complex knobs instead of feet, scored by what comes from the talker over what comes from
everywhere. Writing that score as |wᴴa₀|²/(wᴴΓw) needs two bridges: the complex dot product,
with its reason, and Γ, which first appears as the shape of the room's noise in a two-mic
sample cloud, a thin diagonal ellipse when the mics are close and a round blob at λ/2,
ρ = sin kd/kd (fld-6, P98). The course's Rayleigh quotient and Cauchy–Schwarz then settle the
game: at λ/2 Γ = I, so D ≤ N = 4 and delay-and-sum wins; closer, the cloud is a cigar, the
best score is a₀ᴴΓ⁻¹a₀, and leaning on the thin axes lifts it toward N² = 16 at endfire (two
endfire mics: 1.0 → 4.0, P101; crs-3). The weight plane tilts into a glowing bowl (P100,
EG-P8), and "where do I stand" becomes "where does the ball come to rest". Letting it roll
downhill is ẇ = −η(Γw − a₀), the viewer's x′ = Ax, solved mode by mode, each eigen-beam
settling as e^{−ηλt} (crs-1). For four close endfire mics at kd = 0.3 the eigenvalues 3.85,
0.145, 7.2 × 10⁻⁴, 8.4 × 10⁻⁷ become clocks of 1 ms, 27 ms, 5 s and 76 minutes, while D climbs
0.93 → 3.85 → 8.86 → 15.9 and the white-noise gain falls +5.5 → −1.4 → −19.5 → −45.2 dB: the
directions learned last are the ones that cost most hiss (scl-2). A hiss dial tilts the floor
and the ball stops short at the diagonally loaded answer, and stopping the clock early does the
same with μ = 1/(ηt); on the headband at 1 kHz the last of eight modes would take thousands of
years (EG-P8).

- **Mode:** derivation.
- **Spine.** (1) Listening toward a direction is a dot product of weights with that
  direction's arrows, scored against the room's noise: a Rayleigh quotient. (2) When the
  room's noise is round (Γ = I, at λ/2) the best you can do is N; closer, leaning on its thin
  axes buys up to N², paid in hiss. (3) Learning the weights is x′ = Ax on the noise bowl, so
  the expensive directions are also the slow ones; an adaptive device stops on the cheap beams.
- **Central picture:** the noise bowl, EG-P8 / CS-P4 (grown from P100's weight plane with its
  constraint line), with the polar pattern the ball makes beside it.
- **Weaves and what each return adds.**
  - fld-6 (the cloud of samples). Used to build Γ's meaning; its return "the cloud's
    covariance is σ²Γ" gives the gain that the bowl's matrix is literally the room's noise as
    recorded.
  - crs-3 (D is a Rayleigh quotient). The balloon-with-fixed-volume becomes a matrix the
    viewer can bend, and "can we beat N?" gets a yes with a recipe.
  - crs-1 / fld-2 / scl-2 (one object, three weavers: the learner is x′ = Ax). Returns used:
    the eigen-cliff comes back as the bowl's curvatures (the cliff is a clock as well as a
    price); "fast-forward" forces the slow modes in and the café drowns in hiss (the beam never
    learned is the one you could not afford; EG-H3); the hiss dial (loading is what an honest
    learner finds by itself). Not quoted: CS-P4's 2 320 (a constrained ratio, not Γ's 1 329).
- **Bridges:** waves (λ, phase delay, far field, superposition), intensity and dB, reciprocity
  as one picture (P82), the complex dot product aᴴb = Σ conj(aₙ)bₙ with "conjugate so a vector
  dotted with itself is its length squared", diffuse noise ("sound from everywhere at once"),
  correlation ρ as "how much two signals move together", mic self-hiss as independent per mic
  (white-noise gain), gradient descent from the ODE course ("roll downhill": dw/dt = −∇J).
- **Equations on screen, in order.**
  1. score |S|² = |Σ e^{inψ}|² (the game; 16 on the beam)
  2. aᴴb = Σ conj(aₙ) bₙ; S = wᴴa(θ)
  3. Γ_nm = sin(k d_nm)/(k d_nm) (the room's noise shape)
  4. D(w) = |wᴴa₀|² / (wᴴΓw)
  5. |wᴴa₀|² ≤ ‖w‖² ‖a₀‖² ⇒ D ≤ N when Γ = I (callback: Cauchy–Schwarz)
  6. max D = a₀ᴴΓ⁻¹a₀ at w ∝ Γ⁻¹a₀ (callback: change of basis x = Γ^{−½}y, max xᴴAx/xᴴx)
  7. WNG = |wᴴa₀|² / (wᴴw)
  8. ẇ = −η(Γw − a₀), written under x′ = Ax ⇒ x(t) = Σ cᵢ e^{λᵢt} vᵢ
  9. cᵢ(t) = cᵢ*(1 − e^{−ηλᵢt}); hiss ∝ 1/λᵢ
  10. 1 − e^{−ηλt} ≈ λ/(λ + μ), μ = 1/(ηt), beside (Γ + μI)⁻¹a₀
- **Headphone thread:** yes, it ends on the learning headband (EG-H3, EG-E3: "it found the
  cheap beams on its own").

---

## B3. The slit on an endless curve

**A:** a picture from the viewer's Fourier course, the endless row of identical lobes of
|Σ e^{inψ}| along ψ, with a slit cut in the dark: only this much of it is real. **B:** an
aperture has a vocabulary of about 2L/λ directions; anything beyond it is light parked in
directions that do not exist, paid for in hiss, and an 18 cm headband at 1 kHz has one word.
The video opens on the periodic curve (the transform of N ones, which the viewer owns) and
asks which slit of it the world lets us hear. Waves arrive to answer: a direction θ sets
ψ = kd sin θ, so real directions fill only |ψ| ≤ kd, and a semicircle of directions projects
onto the slit with its ticks crowding at the edges (P37). Steering is the shift theorem
written beside the viewer's own: a phase ramp slides the row through the slit, the beam
fattens as 1/cos θ₀ because the ticks crowd (12.8° → about 25.6° at 60°), and wider spacing
squeezes the row until the next lobe walks in: grating lobes are aliasing, with a wagon wheel
in the corner (crs-7, crs-6). The other half of the sampling theorem then counts: an aperture L
long makes the pattern band-limited, coins λ/L wide tile the slit, and 2L/λ of them fit,
exactly N at λ/2 (P68). "What about weights whose light falls outside the slit?" brings in
the Rayleigh quotient: power sent into real directions over power across a whole period
(Parseval) is a ratio the course maximises with eigenvectors, and each eigenvalue is (λ/2d)
times the share of that beam's light inside the slit (EG-P1, fld-3). For 32 mics over 4λ the
gauge reads 100 % for modes 0–5, then 94, 70, 30, 6 and 0.7 %, and the eigenvalue bars fall
off a cliff exactly where 2L/λ = 8 beams stop fitting. Holding mode 7 and lowering the pitch
drains its gauge: frequency alone turns cheap weights superdirective. The headband closes it
(2L/λ = 1, 2, 4, 8 at 1, 2, 4, 8 kHz, EG-C2), and the two ears are the smallest case, a
two-sample array whose slit wraps at 953 Hz for an 18 cm straight baseline, with timing
growing ambiguous from about 760 Hz, where the round-the-head ITD passes half a period (R3).

- **Mode:** derivation.
- **Spine.** (1) Real directions are a window onto a periodic pattern: steering slides it,
  wide spacing lets copies in. (2) The window holds about 2L/λ beams side by side: that is
  what size buys cheaply. (3) Superdirectivity is light parked outside the window; the share
  inside is the eigenvalue, and the hiss is one over it.
- **Central picture:** P37's strip with EG-P1's concentration gauge (the strip, not P34's
  circle; fld-3's overlap note).
- **Weaves and what each return adds.**
  - crs-7 (steering is the shift theorem). Return of the window under steering: the viewer
    sees why steering costs width and invites ghosts sooner (60° needs d < 0.536λ).
  - crs-6 (sampling both ways). The window returns as a ruler: "about λ/L wide" becomes
    "about 2L/λ beams fit", a count the viewer can do. The ears return as a two-sample array,
    their switch to level cues predicted by a Nyquist rule (condition stated on screen).
  - fld-3 (the window counts the eigen-beams). Returns: mode 7 with the pitch lowered
    (one headband is superdirective at 250 Hz and plain near 8 kHz); d raised to λ/2, where
    every beam is 100 % inside and every eigenvalue is 1 ("nothing can fall outside" is Γ = I).
  - scl-4 (one headband, every microphone), only for the closing question "how many beams
    can it hold at this pitch?" (EG-P5 tubes: 7.87 of 8 in one tube at 250 Hz, all eight at 1
    at 8.0 kHz), not "how wide is its beam".
- **Bridges:** waves (λ, phase delay, far field), the window of real directions as a
  projection of the semicircle, aliasing as the wagon wheel (callback), Parseval (callback),
  the Rayleigh quotient (callback), wᴴΓw introduced as "power sent into real directions" before
  it is named as a matrix, hiss as independent per mic, one line on the head (two ears, a delay
  between them) and on ITD, dB.
- **Equations on screen, in order.**
  1. A(ψ) = Σ wₙ e^{inψ}, period 2π (callback: the transform of N ones)
  2. ψ = kd sin θ, real directions |ψ| ≤ kd
  3. wₙ e^{−inβ} ⇒ A(ψ − β), beside x[n] e^{iω₀n} ↔ X(ω − ω₀)
  4. no ghost while d < λ/(1 + |sin θ₀|), beside f_s ≥ 2 f_max
  5. beam width 2π/N in ψ; count 2kd/(2π/N) = 2Nd/λ = 2L/λ, beside 2B·T samples
  6. ‖w‖² = (1/2π) ∫_{−π}^{π} |A|² dψ (Parseval); wᴴΓw = (1/2kd) ∫_{−kd}^{kd} |A|² dψ
  7. wᴴΓw / wᴴw = (λ/2d) × (share inside), beside max xᴴAx/xᴴx = λ_max
  8. hiss ∝ 1/λᵢ
  9. ears: f ≈ 1/(2·ITD_max) ≈ 760 Hz; λ/2 = 18 cm at 953 Hz
- **Headphone thread:** yes (headband vocabulary; EG-P14's ±30° sector holds 1, 2, 4 talkers
  at 2, 4, 8 kHz is an optional closing number).

---

## B4. The sky is a curve in eight dimensions

**A:** a question, "where a sound comes from is two numbers, yet eight microphones write it
down as eight complex numbers: where does the extra room go?" (HD-Q1). **B:** in many
dimensions almost everything is perpendicular to what you want; a beam is the one stretch
where the curve of the sky comes home, and every silence you add spends one dimension.
Eight phase clocks under a passing wavefront leave their dials and become the coordinates of
one glowing point; as the source walks round, the point draws a curve, shown as its shadow in
three dimensions with the spectrum along it, turning slowly in the dark (HD-T1, HD-P6): a
showcase hold. The pattern is then read as geometry: the loudness toward θ is the cosine
between the target's point and θ's point, so the beam is the same point, a silence a
perpendicular one, a sidelobe the curve swinging back, a ghost beam the curve passing through
the target again, and at λ/2 the curve closes into a loop (HD-D1). The self-similarity map
grows in prism glow as the spacing widens (HD-P1): the diagonal band narrows and, past λ/2,
ghost bands slide in from the corners, a second showcase. A dimension dial follows: random
points on a sphere spread evenly in height in 3-D (Archimedes, the one dimension where nothing
concentrates) but crowd onto the target's equator as the dimension climbs, mean cos² = 1/N;
the array's own directions drop in as beads, most in the belt, so D = 1/⟨cos²⟩ = 8.000 at λ/2
(HD-P2, HD-K3). Yet a curve is not a cloud: a random vector lands in the half-power cap 0.8 %
of the time, while the array's curve spends 11 % of the sky there, because it has to pass
through home continuously. Silencing a vacuum cleaner is then one step of Gram–Schmidt: a
fixed arrow along the voice plus an adaptive arrow living in the plane perpendicular to it,
which can never touch the voice; as the cleaner walks toward the talker the arrow grows, and
the hiss with it, 0, 0.7, 4.7, 8.7 dB at 30°, 10°, 5°, 3° (HD-P4, crs-8, sen-8). Each null
takes a slot, and with K random interferers the mean white-noise gain is N − K (HD-P5). The
ears close it: a pair's whole knowledge of direction is one point on a sphere, front and back
land on the same point even with a head between, and a turn of the head peels them apart
(HD-P10, scl-7), which is what a headband's extra coordinates give for free.

- **Mode:** narrative (two showcase segments; key results on screen, derivations spoken or
  left out with a sentence saying so).
- **Spine.** (1) A direction is a point on a curve in Cᴺ, and a pattern is the cosine between
  two points. (2) In many dimensions almost every direction is nearly perpendicular to the
  target, so D = 1/⟨cos²⟩, which is N at λ/2; the beam is where the curve must come home.
  (3) A null is a projection, and each one costs one dimension of averaging.
- **Central picture:** the array manifold, HD-P6 (its 3-D shadow) with HD-P1 (its Gram map)
  and HD-P2 (the equator of the target) as its two other faces.
- **Weaves and what each return adds.**
  - crs-8 (the cosine between two directions prices every null). Return of the polar plot as a
    price list (what silencing a talker there would cost); return with roles swapped, the beam
    sweeping and the talker fixed, |aᴴb| = |bᴴa|: the search map is the pattern mirrored,
    which is how a device finds where to point (CS-D2).
  - fld-8 (the canceller that cannot touch the voice). Return: a hard reflection of the voice
    from the side lies partly in a₀⊥, so the canceller removes part of the voice through its
    own echo (TW-P13), an unpredicted failure that says "learn only while the talker is
    silent" (CS-P9).
  - sen-8 (the null's price, heard as the arrow grows). Heard: the cleaner fades, the voice
    never moves, then hiss swells as the cleaner nears the talker. Anechoic and far, and said
    so (null depth near a close cleaner is limited to about 1/(2kr)).
  - scl-7 (the turning head un-glues front from back). Return of HD-P10's sphere with the head
    moving: 30° front and 150° back both read 261 µs; a 10° turn sends them to 176 and 342 µs.
- **Bridges:** waves in brief (λ, phase delay, far field), complex numbers as coordinates, the
  complex dot product with its reason and the cosine |aᴴb|/(‖a‖‖b‖) as their own Cauchy–Schwarz,
  "every 3-D drawing of Cᴺ is a shadow" said once, the hat box in ten seconds, dB and hiss in a
  phrase each, one line on the head and ITD.
- **Key results on screen, in order.**
  1. a(θ) = (e^{ikx₁ sin θ}, …, e^{ikx_N sin θ}) (the point; the curve)
  2. |AF(θ)| = |a₀ᴴa(θ)| / (‖a₀‖ ‖a(θ)‖) (callback: the cosine of the angle)
  3. ⟨cos²⟩ = 1/N for random directions in Cᴺ; D = 1/⟨cos²⟩ (8.000 at λ/2, 4.16 at λ/4, 2.20
     at λ/8)
  4. w = a₀ − (bᴴa₀ / bᴴb) b (callback: one Gram–Schmidt step); hiss × 1/(1 − |ρ|²)
  5. mean WNG = N − K (8, 7, 5.9, 5.0, …)
- **Headphone thread:** yes: the vacuum-cleaner null, the eight slots allocated (HD-E2), and
  front/back from a head turn (an IMU) instead of more mics.

---

## B5. Pascal's triangle with signs

**A:** Pascal's rows with alternating signs, 1 −1; 1 −2 1; 1 −3 3 −1, which the viewer met
as finite differences, and the puzzle "write these on microphones a centimetre apart: what do
they hear?" **B:** N tiny microphones can reach N² by taking derivatives of the air (odd
numbers make a square), and every derivative is paid in hiss, 6 dB per octave toward the bass.
The first row is a difference, p(x + d) − p(x) ≈ d ∂p/∂x, and a derivative along an axis is a
dot product with it, so two blind dots hear cos θ, a figure-8, while their sum stays round
(P92, P91). A delay on the rear dot is the next move, and a click shows why it works: the
front spike minus the delayed rear spike, integrated, is a box of length T + d cos θ/c whose
area draws the heart; at most 58 µs long, it is the same box for every audible pitch, so the
shape is free (crs-5, fld-5, TW-P6). To score shapes the video introduces D, peak over average
over the sphere, with the hat box turning the sphere's average into an average over u = cos θ
on [−1, 1]: ⟨u²⟩ = ⅓ gives the figure-8 and the cardioid D = 3, and dD/dα = 0 finds the
hypercardioid's 4 = 1 + 3 (P93). The second row brings the twist: (1, −2, 1) alone hears
cos²θ (D = 5, since ⟨u⁴⟩ = 1/5), but Gram–Schmidt on 1, u, u², with the sphere's average as
the inner product, subtracts a third of omni, moves the silences from 90° to the magic angle
54.7° and gives the true second-order beam P₂ (crs-4, EG-P4). Each orthonormal pattern n stands
√(2n + 1) high at the tip, so the best D is 1 + 3 + 5 + … = N², the gold bars stacking L by L
into a square (EG-P7: 0.93, 2.93, 5.01, 7.02 for four mics at kd = 0.3, D = 15.9). The bill is
the same Taylor step read the other way: each extra difference shrinks the signal by kd while
each mic's own hiss stays, which the two-mic sample cloud makes visible (voice and room fold
onto the diagonal together, the hiss disc stays round; fld-6) and the ear hears (1 cm
cardioid, hiss after EQ +11.8, +17.8, +23.8 dB at 1 kHz, 500 Hz, 250 Hz; sen-3). Climbing the
square costs white-noise gain +5.5, −1.4, −19.5, −45.2 dB, and at broadside the odd columns
vanish (1, 1, 2.25, 2.25, …), which is why a small headband should listen along its length.

- **Mode:** derivation.
- **Spine.** (1) Subtracting close microphones takes derivatives of the air, and a derivative
  along an axis is a dot product: two blind dots hear direction. (2) Orthonormal patterns
  (Gram–Schmidt, the Legendre P₂ not cos²) stack into N² at endfire: odd numbers make a square.
  (3) Each derivative costs a factor kd in signal and nothing in hiss: 6 dB per octave per order
  toward the bass.
- **Central picture:** P96's signed Pascal rows over close mic dots, growing into EG-P7's gold
  and grey bars (P94's square); P90's heart and TW-P6's box are the first-order stop on the way.
- **Weaves and what each return adds.**
  - crs-5 / fld-5 (the cardioid is a box). Returns: the noise cliff as the integrator's own
    gain 1/ω (the 6 dB/octave is the integrator the viewer just watched); the box's first
    spectral zero as the comb at the top of the cliff (17.2 kHz for 1 cm, 8.6 kHz for 2 cm:
    the spacing trade in one number); a second box convolving in, whose area is the product
    (cT₁/d + cos θ)(cT₂/d + cos θ), the convolution course showing why each order multiplies
    both the pattern and the price (and the spikes carry Pascal's 1, −2, 1).
  - crs-4 (Gram–Schmidt builds the square). Returns: the grey bills (each layer priced); the
    zeroed odd columns at broadside (endfire beats broadside on a small array).
  - fld-6 (the cloud of samples). The voice beats the room by a fixed 3 at every pitch (2.997
    at 1 cm, 1 kHz) while the hiss blob does not shrink: directivity and its bill as one
    projection. Return [HP]: widen to the earcups' 18 cm and at 1.4 kHz the difference collects
    more room than the sum (1.22 against 0.78), an outcome nobody predicts.
  - sen-3 (two dots, one heart, and the hiss it costs). Heard; its return, a talker 0.5 m behind
    coming back at about −12 dB in the bass, says the notch is perfect only for far talkers.
- **Bridges:** waves (plane wave, λ, phase delay, kd), "a click is an impulse" (thing first),
  the integrator as the inverse of iω (callback d/dt ↔ iω), D with solid angle and the hat box,
  dB, mic hiss independent per capsule, correlation ρ as "how much two signals move together",
  ρ = sin kd/kd shown as one cross term averaged over the sky (½∫e^{ikdu}du).
- **Equations on screen, in order.**
  1. (1, −1), (1, −2, 1) beside f(x + h) − f(x) ≈ h f′(x) and f(x + h) − 2f(x) + f(x − h) ≈ h² f″(x)
  2. p(x + d) − p(x) ≈ d ∂p/∂x ∝ kd cos θ (a dot product with the axis)
  3. Y = 1 − e^{−iω(T + d cos θ/c)} ≈ iω (T + d cos θ/c)
  4. ∫₀^τ e^{−iωt} dt = (1 − e^{−iωτ})/(iω) (the box)
  5. D = 2|f(u₀)|² / ∫_{−1}^{1} |f(u)|² du
  6. D(α) = 1/(α² + (1 − α)²/3); dD/dα = 0 ⇒ α = ¼, D = 4
  7. u² − ⟨u², 1⟩/⟨1, 1⟩ · 1 = u² − ⅓ ∝ P₂(u); nulls at 54.7°
  8. D_max = Σ (2n + 1) = N²
  9. Var(X − Y) = 2σ²(1 − ρ), ρ = sin kd/kd ≈ 1 − (kd)²/6
  10. signal ∝ (kd)ⁿ, hiss flat ⇒ +6n dB per octave toward the bass
- **Headphone thread:** yes (hearing-aid and earbud pairs, the earcup pair, endfire along the
  band, "differential below about 2 kHz").

---

## B6. Roots of unity, then whirlpools, then the squashed sky

**A:** z⁸ = 1 drawn in the prism domain colouring of (z⁸ − 1)/(z − 1): seven dark points with
the whole colour wheel whirling round each, and the claim that each is a direction where eight
speakers fall silent. **B:** a beam is bought by the outline an array shows the sky: a line
squeezes the sky once, a sheet twice (so 64 mics laid flat beat 64, D ≈ 94), and only a ball,
best a solid one like a head, can point anywhere. The circle is the stage (P34): real
directions light only an arc of length 2kd, a walker on it reads loudness as the product of
its distances to the seven roots, raising the pitch lengthens the arc until it laps z = 1 (a
ghost beam), and lowering it shrinks the arc to a sliver no root can reach, so a small source
is omni, unless the roots are crowded into the sliver, when the circle off the arc blazes
(P35: superdirectivity named and shown, its price left to a sentence). Then the line becomes a
sheet and the circle a disc: an 8 × 8 grid's pattern on the (u, v) disc in the same colouring,
its lattice of copies glowing outside, its silences straight dark lines (SG-P2); a 5 % jitter
breaks each crossing into a pinwheel whose colours turn once, and these whirls come and go only
in opposite pairs and can be nudged but not erased (TP-D1, SG-D9). This is the showcase
segment, and it has a use: a null on a line lives by balance and fills in with mismatch, while
a null from mics off one line is a whirl that slides and survives (TP-D4, TP-P9). The budget
follows in the darts' picture: on a line the hat box makes every direction count evenly and
D = N exactly (fld-1); lower the hemisphere onto the sheet's disc and the equal-area tiles
crowd into crescents at the rim, a broadside beam sits where the squash is 1, and D comes out
94.1 for 64 mics, 81.0 steered to 30°, 40.7 at 60° (SG-P1, SG-D1). Pour the same 64 into a
4 × 4 × 4 cube and D drops to 27.8 (SG-P3): outline, not count. The last globes compare
footprints, a band for a line, a spot for a sheet, a spot anywhere for a ball (SG-P13), and
the ball turns solid: an open head-sized sphere of mics goes deaf to plain loudness near
1.96 kHz, a rigid one never does (SG-P8, scl-6).

- **Mode:** narrative (the most beautiful of the seven: prism domain colouring with a physical
  meaning, as in `prism_primes`; key results on screen).
- **Spine.** (1) An array is a polynomial and its silences are the roots; frequency decides
  how much of the circle is real. (2) On a sheet, silences become whirls that come in pairs and
  survive errors. (3) Directivity grows with the outline the array shows the target: a flat
  sheet beats one per element because the sky seen from above is squashed at the rim.
- **Central picture:** P34's unit circle in domain colouring, opening into SG-P2's prism disc
  (the circle, not P37's strip; fld-3's overlap note).
- **Weaves and what each return adds.**
  - fld-1 (the darts). Its own optional return, "a flat 8 × 8 sheet under the same darts: the
    mean settles below 64 and D = 94 > N", which fld-1 reserves for a path that has 2-D arrays:
    this one. Gain: "more than one unit of D per element", explained by the squashed rim.
  - scl-6 (the shadow and the channels are one scattering). Return of the head with mics on
    it: the shadow the viewer met as an obstacle is what keeps every channel alive; 624 Hz
    returns as the step at which each new order switches on (SG-D7).
  - From fld's "considered and left out": the circle's blaze rounded to 8-bit weights
    (D 15.8 → 2.7) as one quoted case beside P35, not a weave.
- **Bridges:** waves (λ, phase delay, far field), roots of unity from Euler, "a polynomial is
  fixed by its roots" (callback: factoring a characteristic polynomial from the ODE course),
  domain colouring said once (hue = phase, brightness = size), the sky seen from far above as
  the (u, v) disc, solid angle and the hat box, D, dB. Spherical Bessel zeros named, not
  derived (say so). No z-transform or argument principle (crs left those out as beyond the
  courses).
- **Key results on screen, in order.**
  1. 1 + z + … + z⁷ = (z⁸ − 1)/(z − 1) = Π_{k=1}^{7} (z − e^{2πik/8})
  2. |AF| = Π |z − z_k|, z = e^{iψ}, visible arc |ψ| ≤ kd
  3. on a line: D = N (8.000); dΩ = du dv / cos θ on the disc
  4. sheet: D → (π/2) N (94.1 for 8 × 8; 81.0 at 30°, 40.7 at 60°); cube 27.8
- **Headphone thread:** lightly: put nulling mics off one line; a ring of 8 round the head beats
  a row on the forehead at 1 kHz in free-field delay-and-sum (D 4.0 against 1.3 broadside,
  2.2 endfire; SG-Q2) but cannot tell up from down; the head is a gift to a head-worn array.

---

## B7. The moving average laid on the floor

**A:** the moving average from the viewer's signals course, eight equal taps whose frequency
response is a row of lobes and notches, and the puzzle "lay this time axis down on the floor:
where does the stopband go?" (Q58: into the sky). **B:** a direction is a filter: off-axis
sound comes out duller, not quieter; a click has no silences; steering wide sound needs time,
not phase; and the headphone is itself one more two-tap filter inside the ear. The axis tilts
into a floor and the taps become microphones (P44), and once waves are introduced the one fact
under everything appears: element n hears the wave xₙ sin θ/c late, so the response depends on
pitch and angle only through f·sin θ (TW). The ψ-strip gets two dials, angle and pitch, and the
same cursor slides whichever is turned (P46, crs-2): a closed polygon is a direction of silence
and a notch at once. The click fan makes it literal: off the axis the array plays its own
aperture back as eight clicks spread over L sin θ/c, the taps of the filter (TW-P1), so a
talker turned away loses consonants first; on the demo array the corner falls to 223 Hz at 30°,
and the band where every element agrees again rings at 4.0 kHz, falling to 2.0 kHz as the
listener walks to 90° (sen-2). Widen the band from a tone to a click and the nulls fill into a
flat plateau at 1/N, −9.0 dB for eight: copies that do not overlap cannot cancel, and the
budget is drawn with no integral (sen-7, TW-P3). Steering is the shift theorem, and its time
twin x(t − τ) ↔ e^{−iωτ}X(ω) says a true delay is a phase that grows with frequency; a fixed
phase step therefore fans white noise into a rainbow (set for 30° at 1 kHz: 500 Hz to 90°,
2 kHz to 14.5°, 4 kHz to 7.2°), and true delays fold it white (crs-7, sen-4, P80). Against
this the two-mic box rejects without colouring, which gives the headphone its split:
differential below about 2 kHz, delay-and-sum above (fld-5's return, TW-D3). The last return
goes inside the ear: the passive leak and the processed sound τ later are the opening's two
taps, so 1 ms of latency puts notches at 0.5, 1.5, 2.5 kHz, and a leak 20 dB down leaves
1.7 dB of ripple (scl-8, sen-2's return).

- **Mode:** derivation.
- **Spine.** (1) An array is a filter with its taps on the floor: angle and pitch are one
  variable. (2) So off-axis sound is duller, not quieter, and a click has no nulls; its budget
  shows as a plateau at 1/N. (3) A delay is a phase proportional to frequency: steer wide sound
  with time.
- **Central picture:** P46's ψ-strip opening into TW-P1's angle × time image (the fan of
  clicks), with TW-P2's beam map as the place the prism's hyperbola is drawn.
- **Weaves and what each return adds.**
  - crs-2 (one chain, two dials). Return with the pitch dial: the viewer can predict what a
    turned-away voice sounds like, with a corner they can compute. Return of a Hann taper as a
    Hann-shaped burst: sidelobes become ripples in off-axis tone colour, lowered from −13.3 to
    −31.5 dB, so the window from their spectra course has a job here.
  - sen-2 (the pattern is a timbre). Returns: the headband's side talker (corner 1.79 kHz at
    30°, 1.03 at 60°, 0.89 at 90°: vowels without consonants, so it helps intelligibility more
    than its DI says); the ghost pushed out of speech (2.14 cm spacing rings at 16.0 kHz at 90°);
    the latency comb (below). Rendered to one ear or mono.
  - sen-7 (the click that cannot be silenced). Its surprise is the missing silence, not a pitch
    (sen-2 owns the pitch); for an audibly spread click use 16 elements at 0.5 m (clicks 1.46 ms
    apart at 90°), and claim "never silent", not "equally loud".
  - crs-7 / sen-4 (shift theorem; the sound prism). Return of the target itself on the headband
    steered sideways with phases set at 2 kHz: only 1.1–2.9 kHz survives, 100 Hz is −25 dB, a
    telephone voice: squint strips the very talker it aims at, so the device needs true,
    fractional delays. Prism doubt honoured: Q ≈ Nφ/2π, so use a large phase step or say "a
    sliding colour".
  - fld-5 (return: box beside smear) and scl-8 (the opening heard again inside the ear).
- **Bridges:** waves from the oscillator (c, λ, phase delay), far field, superposition, "a click
  is an impulse" (thing first, then name), dB, Euler. The moving average, its response and the
  shift theorem are callbacks, stated once and not belaboured.
- **Equations on screen, in order.**
  1. h[n] = (1/N) Σ δ[n − m] ⇒ H(ω) = (1/N) Σ e^{−iωmτ} (callback: the moving average)
  2. τ = d sin θ/c ⇒ AF(θ) = (1/N) Σ e^{−inkd sin θ}, with ωτ and kd sin θ boxed as the same ψ
  3. H(u, f) = Σ wₙ e^{−i2πf xₙ u/c}: a function of f·u only
  4. off-axis corner ≈ 0.443 c/(L sin θ); ring at f = c/(d sin θ)
  5. a click off the axis: N clicks of 1/N, energy N·(1/N)² = 1/N
  6. wₙ e^{−inβ} ⇒ AF(ψ − β); x(t − τ) ↔ e^{−iωτ} X(ω); phase-steered sin θ(f) = (f₀/f) sin θ₀
  7. box length τ(θ) = T + d cos θ/c ≤ 2d/c = 58 µs
  8. leak + beam: 1 + g e^{−iωτ}, notches at odd multiples of 1/(2τ)
- **Headphone thread:** yes (dull side talkers, true fractional delays, the
  differential/delay-and-sum split, the latency budget).

---

## The seven side by side

| Path | Opens on | Ends on | Central picture | Mode | [HP] |
| --- | --- | --- | --- | --- | --- |
| B1 | two arrows summing to zero | D = N exactly, a gift of 3-D | P14 chain + P63 hat box | derivation | no |
| B2 | game: where do I stand? | the learner stops on the cheap beams | EG-P8 noise bowl | derivation | yes |
| B3 | a slit on the periodic curve | 2L/λ words; the rest is hiss | P37 strip + EG-P1 gauge | derivation | yes |
| B4 | eight numbers for two angles | a beam is where the curve comes home; nulls cost dimensions | HD-P6/P1/P2 manifold | narrative | yes |
| B5 | Pascal's signed rows | N² by odd numbers, 6 dB/oct per order | P96 → EG-P7 bars | derivation | yes |
| B6 | roots of unity in prism colour | outline, not count; flat sheets beat N | P34 → SG-P2 prism disc | narrative | light |
| B7 | the moving average on the floor | a direction is a filter; steer with time | P46 strip → TW-P1 fan | derivation | yes |
