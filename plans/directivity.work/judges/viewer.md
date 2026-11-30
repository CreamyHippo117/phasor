# Simulated viewer: what each path uses before (or without) introducing it

I know only: introductory ODEs (e^(rt), characteristic equations, integrating factor,
oscillators, complex exponentials, Euler), introductory linear algebra (vectors, dot
products, matrices, eigenvectors, change of basis) and signals/Fourier (sinusoids, the
Fourier transform, spectra, basic convolution).

How I counted. **Known (fair callbacks):** Euler and the cosine identity; the geometric
series; d/dt ↔ iω; the moving average as a convolution and its response; the shift theorem
as a Fourier property; x′ = Ax solved mode by mode; Gram–Schmidt on ordinary vectors (just
about); "a polynomial is fixed by its roots". **Not known, and not callbacks however a path
labels them:** anything probabilistic (random walk √N, variance, correlation, covariance,
"independent noises add in power"); the sampling theorem, aliasing, 2BT; Parseval (probably
not in my course); the complex (Hermitian) dot product wᴴx; the Rayleigh quotient, and
Cauchy–Schwarz in Cᴺ; Γ^(−½) and generalised eigenproblems; inner products of *functions*;
Legendre, Bessel, spherical harmonics; "whitening"; white-noise gain (why hiss = ‖w‖² or
1/eigenvalue); near field as "stored" energy; reverberation time and critical distance;
winding numbers. Every path bridges the wave basics (λ, c, phase delay, far field, dB,
1/r), so I list a wave idea only where a path skips it.

"Room" means: does the path have a free slot, a bridge it already lists, or a picture that
could carry the missing idea in under a minute, without breaking its thread?

---

## A1. Woofer vs tweeter → no silence below λ; beam ≈ λ/L — **9**

- Used but not introduced: the piston's 1.22λ/D (a Bessel zero, "stated"); the pair's
  fringe angles 9.9°, 31.0°, 59.0° need sin θ = mλ/d, which the bead picture shows but the
  equation list does not write.
- Room: plenty. Everything else (waves, Euler, the chain, the circumscribed circle beside
  the geometric series, λ/L as one turn of curl) is built in order from things I have.
- Fall-off: the last step, where the arc becomes a piston and 1.22 appears with no reason;
  harmless, since the spine does not rest on it.

## A2. A friend turns away → a direction is a filter; steer with time — **7**

- Used but not introduced: the grating lobe ("the ringing band at 4.0 kHz is the grating lobe
  heard as a pitch") with no earlier picture of a second beam; the constant 0.443 in
  f_corner (a half-power point of the sinc, never shown); pink noise; "the budget 1/N" before
  any D or average over directions exists.
- Room: yes. One look at the ψ-strip's next lobe would introduce the grating lobe, and pink
  noise is one phrase. The moving average and the shift theorem are genuinely mine.
- Fall-off: the 4 kHz ring, called a grating lobe when I have never seen one.

## A3. Phone speaker vs earbud's two holes → N² by subtraction, billed in hiss — **5**

- Used but not introduced: why independent hiss does not cancel (independent noises add in
  power, probability); "the noise's own eigen-beam" (a noise matrix Γ never appears in this
  path); Gram–Schmidt with an *average over the sphere* as the inner product (a function
  inner product); the Legendre heights behind gold bars 1, 3, 5, 7, and why the best D is
  their sum; white-noise gain (WNG −45 dB); "D ≤ N only when the noise cloud is round" with no
  cloud ever drawn.
- Room: little. The first half (difference = derivative = cos θ, heart, box, D = 3, 4, 3) is
  clean and fills the path; the second-order and four-mic steps would each need their own
  bridge (Γ, function inner products, why D_max = Σ heights²).
- Fall-off: the four gold bars stacking into a 4 × 4 square; I see the square but not why
  the best D is that sum.

## A4. The megaphone → a beam is borrowed; listening rejects 1/D — **8** (narrative)

- Used but not introduced: independent noises adding as +10 log N (heard, but the reason is
  probability); the critical distance and its √D (direct falls as 1/r², reverberant stays
  flat: never said); the room numbers (50 m³, 0.57 m) need a reverberation formula.
- Room: yes. The √D step is one line ("direct sound falls with distance, the room's does
  not"), and the darts already make the random-phase idea visible, so the +9 dB is earned by
  ear and picture.
- Fall-off: the critical-distance bubble growing by √D.

## A5. Concert sticks and backward sub → flatness beams, curvature covers — **7** (narrative)

- Used but not introduced: D ("its D barely changes") is never defined in this path; why a
  bent line gives the same coverage at every pitch (stationary phase, named and left out);
  hiss in the last line; |Y| = 2|sin((ωT + kd cos θ)/2)| arrives without the two-arrow
  difference that would build it.
- Room: some. As a narrative it promises results, not derivations, and I can follow every
  picture; defining D as peak over average needs one sentence and the balloon is not here.
- Fall-off: the curvature dial; I see coverage hold but have no reason why.

## A6. A snap behind you → the head is an array; the headphone is a second head — **6**

- Used but not introduced: "whitened" voice (whitening a spectrum); the ring's "omni
  channel" and "orders" switching on every 624 Hz (circular/spherical modes, Bessel zeros
  named, not derived); why the open ring goes deaf at 1.46 kHz. The ka = 1 shadow onset is a
  rule of thumb shown, which is fine.
- Room: the first two-thirds (ITD clock, half-period ambiguity, the 1.22 ratio, the cone, the
  head turn, cross-correlation from convolution) is all mine and well bridged. The ending
  has no room left for modes on a ring; "Fourier on the circle" would be a bridge I could
  take, but it is not listed.
- Fall-off: "a new order switches on every 624 Hz": I do not know what an order or a channel
  of a ring is.

## A7. A cupped hand → 2L/λ cheap beams; the learner never finds the rest — **3**

- Used but not introduced: the sampling theorem and 2BT (labelled a callback; not mine);
  the Rayleigh quotient and Cauchy–Schwarz in Cᴺ (labelled callbacks); "eigenvalue = (λ/2d)
  × light inside the window" (needs Parseval and the quotient); hiss = 1/eigenvalue (WNG);
  superdirectivity; diagonal loading μ. Bridged: the complex dot product, Γ as sinc, trace,
  gradient descent.
- Room: none. Four heavy ideas are treated as mine, and the path is already the densest of
  the A family.
- Fall-off: "D becomes a Rayleigh quotient, Cauchy–Schwarz gives D ≤ N"; from there on I
  watch gauges without knowing what they measure.

## B1. Two arrows that add to nothing → D = N exactly, a gift of 3-D — **9**

- Used but not introduced: roots of unity (labelled a callback; not on my list, but the
  opening puzzle effectively builds them from Euler, so I get there); the flatland figure
  12.16 is stated, not computed; independent noises heard as +9 dB (probability, but heard).
- Room: plenty, and it uses it: geometric series, the circumscribed circle, waves with every
  bridge, the hat box and darts, and ⟨e^{imψ}⟩ = sin(mkd)/(mkd) as an integral I can do.
- Fall-off: the flatland return; I accept 12.16 on trust.

## B2. Where do I stand? → the learner stops on the cheap beams — **3**

- Used but not introduced: the Rayleigh quotient (labelled "the course's"); Cauchy–Schwarz in
  Cᴺ; max D = a₀ᴴΓ⁻¹a₀ through x = Γ^(−½)y (a matrix square root); where ρ = sin kd/kd comes
  from (the cloud shows it, nothing derives it); covariance of a sample cloud; WNG; diagonal
  loading.
- Room: little. It does bridge the complex dot product, Γ as a cloud's shape and gradient
  descent, but stacks three course-level results I do not have inside ten equations.
- Fall-off: equation 6, max D = a₀ᴴΓ⁻¹a₀ by change of basis with Γ^(−½).

## B3. The slit on an endless curve → 2L/λ words; the rest is hiss — **4**

- Used but not introduced: aliasing and the wagon wheel, the sampling theorem, 2B·T samples
  (all labelled callbacks; not mine); Parseval; the Rayleigh quotient with max = λ_max; the
  conjugate in wᴴΓw (the complex dot product is not bridged here); hiss ∝ 1/λᵢ; ITD.
- Room: some for wᴴΓw (it is introduced well, as power sent into real directions), none for
  the sampling theorem and the Rayleigh quotient, which the path leans on as if known.
- Fall-off: equation 5, "count 2L/λ, beside 2B·T samples": the side-by-side callback calls
  on a result I never learned.

## B4. Eight numbers for two angles → a beam is where the curve comes home — **5** (narrative)

- Used but not introduced: concentration of measure (shown, not explained, which is fine for
  a narrative); D = 1/⟨cos²⟩, i.e. why the average over the *sky's* curve equals the average
  over random vectors at λ/2; the hiss factor 1/(1 − |ρ|²) (why hiss = ‖w‖²); mean WNG = N − K;
  "every 3-D drawing of Cᴺ is a shadow" (said once). Bridged: the complex dot product and its
  cosine.
- Room: the showcases take the room; the key step from random points in Cᴺ to D = N is
  asserted.
- Fall-off: D = 1/⟨cos²⟩ = 8.000; I see beads in a belt but not why that is directivity.

## B5. Pascal's signed rows → N² by odd numbers, 6 dB/octave per order — **5**

- Used but not introduced: Gram–Schmidt with the sphere's average as inner product (function
  inner product); Legendre heights √(2n + 1) and why D_max = Σ(2n + 1) (the sum-of-squares
  of orthonormal patterns at the target, a Cauchy–Schwarz in function space); WNG; variance
  and correlation (bridged in a phrase); finite differences beyond f′ ≈ Δf/h (fine).
- Room: the first-order half is excellent and fully mine (difference, dot product, box, D by
  calculus, α = ¼). The second half needs two real bridges and does not budget them.
- Fall-off: equation 8, D_max = Σ(2n + 1) = N², read off heights I never derived.

## B6. Roots of unity in prism colour → outline, not count; flat sheets beat N — **6** (narrative)

- Used but not introduced: dΩ = du dv / cos θ (a Jacobian, shown as crescents); D → (π/2)N for
  a sheet (stated); whirls born only in opposite pairs (winding number, shown not explained);
  the open sphere going deaf near 1.96 kHz (spherical Bessel zeros, named); superdirectivity's
  price, "left to a sentence".
- Room: as a narrative it stays mostly on pictures I can read (product of distances to the
  roots is lovely and mine). The squashed-rim step could carry its reason in a sentence; the
  head ending cannot.
- Fall-off: the sheet's D = 94.1; I believe the crescents but cannot get π/2 from them.

## B7. The moving average on the floor → a direction is a filter; steer with time — **7**

- Used but not introduced: the two-mic box ("against this the two-mic box rejects without
  colouring", equation 7) appears with no build of a delayed-difference pair anywhere in
  the path; the Hann window (from a spectra course I may not have had); 0.443; the latency
  comb is fine.
- Room: yes, mostly. The core (taps on the floor, f·sin θ, click fan, plateau at 1/N, shift
  theorem, prism) is entirely mine. The box needs about a minute it does not have; better cut
  it or move it to a path that builds it.
- Fall-off: equation 7, τ(θ) = T + d cos θ/c, for a pair I was never shown.

## C1. The café row → D dims the room; stand √D farther — **8**

- Used but not introduced: the random walk √N (labelled "their probability sense"; I have
  none, though P28 shows it); the critical distance and the room numbers (50 m³, 0.5 s,
  0.57 m) need a reverberation idea and a reason for √D; "diffuse room" as noise equally from
  everywhere (half-said).
- Room: yes. The random walk is shown, not assumed, and √D needs one line about direct
  sound falling while the room's does not. Everything else is built in order.
- Fall-off: r_c ∝ √D with its room figures.

## C2. The beam run backwards → a superdirective mic is a speaker that cannot speak — **5**

- Used but not introduced: G(x, y) = G(y, x) (a Green's function; proof left out, said so,
  but the symbol is new); the conjugate in wᴴΓw; why two pulsating spheres radiate
  2P₀(1 ± sinc kd); near field as energy that "stays home" (reactive field); WNG ∝ 1/λᵢ,
  the link from a speaker's far power to a mic's hiss. Bridged: sinc as a sphere average,
  eigenvectors of a symmetric matrix, trace.
- Room: little; the climax rests on exactly the unbridged link.
- Fall-off: "P_far = wᴴΓw = diffuse power heard per unit hiss", the sentence the whole
  destination stands on.

## C3. Rewind: the second head → the same picture, read — **5** (narrative)

- Used but not introduced: Young's fringe (listed as a bridge, fine); spherical harmonics
  ("lanterns"), Bessel functions (named), the ring's phase cosine (Jacobi–Anger); "usable
  orders ≈ ka", D ≲ (ka + 1)² and tiles 1, 4, 9, 16, 25; the ring's channels.
- Room: the ears half is mine and well bridged; the ring half is three new ideas in a row
  with the narrative's permission to skip derivations, so I would watch, not understand.
- Fall-off: "usable orders ≈ ka, so D ≲ (ka + 1)²".

## C4. Who is talking? → find, beam, null: one dot product — **6**

- Used but not introduced: hiss as ‖w‖² (independent mic hiss; not bridged), so 1/(1 − |ρ|²)
  and mean WNG = N − K are prices I cannot read; whitened speech; learning "from 2N
  snapshots" (covariance estimation); deflation. Bridged: the complex dot product with its
  reason, a(θ) in Cᴺ, the cosine, Gram–Schmidt (vectors, mine).
- Room: yes for hiss = ‖w‖² (one picture of N independent hisses adding), less for the
  snapshot count, which could be dropped.
- Fall-off: "its price in hiss, 1/(1 − |ρ|²)": I never learned why a longer w hisses more.

## C5. Only clicks → a voice has a film; box below 2 kHz, bowtie above — **8**

- Used but not introduced: D itself (it appears as "the budget D ≈ N" from the plateau,
  with "average over all directions" only in a phrase); why the box's tiny area means hiss
  (no hiss model); 0.443.
- Room: yes. It stays in time, which is my home ground (impulses, convolution, moving
  average, d/dt ↔ iω, Parseval as energy = sum of squares is the one stretch). Defining D as
  peak over average needs one sentence.
- Fall-off: "the budget D ≈ N appears", which I take on trust because D was never defined.

## C6. Why your phone is not a spy mic → 1 + 3 + 5 + 7 and its bills — **3**

- Used but not introduced: the Rayleigh quotient xᴴAx/xᴴBx (labelled a callback); orthogonal
  polynomials on [−1, 1] (callback; not mine); Γ's eigenvalues (2/3)(kd)², (kd)⁴/67.5 by
  Taylor of a sinc matrix; D_max = Σ|qᵢ(u₀)|² and hiss Σ|qᵢ|²/λᵢ; variance, correlation, a
  scatter plot (bridged in a phrase); WNG; one bit per 6.02 dB.
- Room: none; the path stays at one scale and must climb all of it in one stretch.
- Fall-off: "these patterns are the eigenvectors of the room's noise matrix, each (kd)²
  quieter", the first sentence that needs Γ, which arrives later as D = |wᴴa₀|²/(wᴴΓw).

## C7. The room's skeleton → silence lives at points and at infinity — **6** (narrative)

- Used but not introduced: D = N at λ/2 (key result from the balloon, no reason in this path);
  the finite-distance depth λ/(4R); winding ("the colour goes round once", one sentence, ok);
  the density π/λ² of silent points in a diffuse field (a random-field result, stated);
  12 dB versus 6 dB per doubling at the null cones.
- Room: the domain-coloured field introduces waves, phase and going complex better than any
  other path; it has room for D = N's reason but chooses to state it.
- Fall-off: "about π per square wavelength": a number I cannot check from anything shown.

---

## Summary

Followable end to end: A1 and B1 (9), then A4, C1, C5 (8). The derivation paths that
reach superdirectivity through Γ (A7, B2, B3, C6, and the second halves of A3, B5, C2)
treat the Rayleigh quotient, Cauchy–Schwarz in Cᴺ, function inner products, the sampling
theorem and white-noise gain as callbacks; they are not on my list, and none of those paths
has a free stretch to build them. The common missing bridge across nine paths is a single
one: **why hiss is ‖w‖²** (independent noise adds in power). Any path that keeps
superdirectivity should build that first, with a picture of N independent hisses.

SCORES: A1=9, A2=7, A3=5, A4=8, A5=7, A6=6, A7=3, B1=9, B2=3, B3=4, B4=5, B5=5, B6=6, B7=7, C1=8, C2=5, C3=5, C4=6, C5=8, C6=3, C7=6
