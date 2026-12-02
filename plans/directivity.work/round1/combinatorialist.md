# Round 1: Combinatorialist and number theorist

Lens: what is the space of all states, and where do the integers hide in directivity?
Short answer found while working: **everywhere a whole number of half-wavelengths fits.**
Nulls are roots of unity; grating lobes are integer path differences; the power pattern is
the histogram of pairwise differences; the best directivities are integers (N, 3, 4, (n+1)²);
the counting of "beams" is an integer (≈ 2L/λ).

Numbers marked (checked) were computed in a scratch script (NumPy) during this round.

---

## 1. Opening questions

1. **You have four microphones and a ruler with seven marks. Where do you put them to hear
   the most?** (A puzzle the viewer can try before the video answers it: {0,1,4,6}.)
2. Four arrows of the same length, each turned a little more than the last. When do they add
   to nothing? (Answer: when the turns go once, twice, three times exactly around: a square,
   a doubled line, a square the other way. Nulls are roots of unity.)
3. Why do eight mics spaced one wavelength apart hear a voice from straight ahead *and*
   from 30° off, perfectly, as if it were the same voice? (Grating lobes: a whole number of
   wavelengths of path difference is invisible.)
4. If you could only *count*, what could you know about sound directions? (Count pairs of
   mics by their distance; that histogram is the whole beam pattern, up to phase.)
5. Two different arrays, different positions, different numbers of gaps. Can they hear
   every direction with exactly the same loudness? (Yes: homometric sets,
   {0,1,4,10,12,17} and {0,1,8,11,13,17}. Checked: same difference multiset.)
6. How much louder can a beam be than average? Guess for 4 mics. (D = 4 at half-wavelength
   spacing; exactly N, not about N.)
7. Why does a cardioid microphone have directivity exactly 3, and the best possible
   two-mic pattern exactly 4, and the best three-mic endfire pattern exactly 9? Why squares?
8. You clap once in front of a row of mics. Each mic hears the clap at a different time.
   What rhythm does the row play, and how does the rhythm change as you walk around it?
9. What if you put microphones at the prime numbers? (The beam pattern grows lobes at
   every fraction a/q, with heights μ(q)/φ(q): the circle method, heard.)
10. Your phase shifters only have 8 settings. Can three mics ever cancel a sound exactly?
    (No: a vanishing sum of 8th roots of unity always has an even number of terms.)
11. Can a surface reflect sound *equally* in every allowed direction, with no favorite?
    (Yes: Schroeder's quadratic-residue diffuser; every grating order has |Gauss sum|² = p.)
12. Your ears are about 18 cm apart. Above what pitch can't the brain trust the timing
    between them, and why is that an integer question? (When a whole period fits inside the
    largest interaural delay, ~0.66 ms, i.e. about 1.5 kHz.)
13. A long line of N mics can make about how many separate beams that don't overlap? Is it
    the number of mics, or something about the length?
14. Is there a free lunch: can a tiny array be as directive as a big one? (Yes in counting,
    no in noise: the eigenvalue staircase drops off a cliff at index ≈ 2L/λ.)
15. Why does the staircase at Chichen Itza chirp back at you when you clap? (An array of
    reflectors at integer spacing; the echo comb has its teeth at integer multiples.)

## 2. Destinations

1. **(Obvious)** A row of sources or mics adds phasors from each element; the beam is where
   they line up, the nulls where they close a polygon; the beam's width is about λ/L and it
   can be steered by adding delays.
2. **Nulls are roots of unity.** An N-element array's nulls are the directions where the
   N phasors are the N-th roots of unity (or the m-th powers of them); every null is a
   regular polygon or star polygon {N/m} closing up. The array is a polynomial
   A(z) = Σ aₙ zⁿ, z = e^{iψ}; nulls are its roots on the unit circle.
3. **An array is its difference set.** The power pattern |A(ψ)|² is the Fourier series whose
   coefficients count pairs of mics at each separation: |A|² = Σ_δ R(δ) e^{iδψ}. Uniform
   array: R(δ) = N − |δ|, a triangle, so the pattern is the Fejér kernel
   sin²(Nψ/2)/sin²(ψ/2). Consequence: sparse arrays (Golomb rulers, minimum-redundancy
   arrays) see the same separations with fewer mics.
4. **Directivity counts.** At half-wavelength spacing, D = N exactly: Archimedes (sphere
   area is uniform in height) turns the average over the sphere into an average over one
   period of ψ, Parseval turns that into Σ|aₙ|², Cauchy–Schwarz caps the peak at N·Σ|aₙ|².
   For an n-th-order differential mic, D ≤ 1 + 3 + 5 + … + (2n+1) = (n+1)². For a long line,
   D ≈ 2L/λ = the number of half-wavelengths that fit.
5. **Grating lobes are aliasing of integers.** An array only knows the path difference
   modulo λ (phase mod 2π). Spacing d < λ/2 means no integer except 0 fits in the visible
   window. Two sparse arrays with coprime spacings know it mod M and mod N; the Chinese
   remainder theorem gives it mod MN (coprime arrays, a vernier).
6. **Superdirectivity is borrowing from tiny eigenvalues.** The noise-correlation matrix of
   closely spaced mics has about 2L/λ + 1 big eigenvalues and the rest fall off a cliff; a
   directivity past that count is bought by dividing by the tiny ones: noise gain grows
   like ω^{-2n} for n-th order ((1 − z)ⁿ, Pascal's triangle with signs).
7. **Directivity has an opposite that is just as hard to make:** perfect diffusion. Gauss
   sums make a surface whose every reflection order has the same strength.
8. (Feeling) The beam of an array and the rhythm of a clap across it are the same object:
   a beamformer is a drummer who un-staggers a rhythm into one hit.

## 3. Central pictures

Each: frame / motion / what it proves.

### P1. The phasor chain that closes into polygons and stars
- **Fills the frame:** the complex plane, full screen. N unit arrows (one per mic, colored
  along a spectrum by element index) laid tip to tail, starting at the origin. A small
  polar plot inset is *not* used; instead the chain's end-to-end length is the only number.
- **Moves:** the turn angle ψ between consecutive arrows rises smoothly from 0 (as the
  listening direction swings off broadside). At ψ = 0 the chain is a straight bright line of
  length N. It curls into an arc, then closes into a regular N-gon (first null), opens into
  "a polygon and a half" (first sidelobe), closes again as the star polygon {N/2} (N=5:
  pentagram), and so on through {N/m}. At ψ = 2π it is a straight line again (grating lobe).
- **Proves:** nulls are exactly where Nψ is a whole number of turns (chain closes);
  sidelobes are where it closes *least*; ψ = 2π is the same as ψ = 0, so whole-turn path
  differences are invisible. Also: the chain always lies on a circle of radius
  1/(2 sin(ψ/2)) (each arrow is a chord subtending ψ), so the end-to-end length is the chord
  2R sin(Nψ/2) = sin(Nψ/2)/sin(ψ/2): the array factor derived from geometry, no algebra.
  For gcd(m, N) > 1 the chain traces a smaller polygon several times (N=4, m=2: a segment
  walked forward and back twice).

### P2. The pair matrix (difference triangle)
- **Fills:** an N×N grid, rows and columns = mics. Cell (m,n) is lit when both mics exist;
  its color is the separation m − n. Equal separations lie on the same diagonal.
- **Moves:** the diagonals slide off the grid one by one and stack as bars in a histogram
  below (lengths N, N−1, …, 1 on each side: a triangle). The histogram then "plays" into its
  Fourier series: the triangle becomes sin²(Nψ/2)/sin²(ψ/2) drawn above it. Then mics are
  removed (sparse array): rows and columns go dark, the grid gets holes, the histogram gets
  gaps or not.
- **Proves:** the power pattern depends only on how many pairs sit at each separation (the
  co-array). The matrix is Toeplitz (constant along diagonals), which a viewer from linear
  algebra recognizes. With {0,1,4,6} every diagonal 1..6 has exactly one cell: same reach as
  a full 7-mic row with 4 mics.

### P3. The ruler puzzle (Golomb ruler)
- **Fills:** a single horizontal ruler with 7 marks (0..6) across the full width, four
  glowing mic tokens above it. Below, arcs connecting every pair of tokens, each arc
  labeled by its length.
- **Moves:** tokens hop between marks (the viewer is invited to try); arcs redraw; any
  repeated length flashes red, any missing length 1..6 shows a gap in a row of six slots.
  It settles on {0,1,4,6}: six arcs, lengths 1,2,3,4,5,6, each once. Then 5 mics on 10 marks:
  no perfect answer exists, the best is {0,1,4,7,9} with one length (3) doubled (checked:
  four such arrangements cover 1..9). The arcs fade into a 13-point co-array (−6..6).
- **Proves:** four mics can measure every separation a seven-mic row measures; perfect
  rulers stop at four marks (theorem: none with more than 4); beyond that, redundancy is
  forced. Counting is the limit.

### P4. The window on the lattice (grating lobes as integers)
- **Fills:** the number line of u = sin θ (direction measured as a number), full width.
  The array's pattern is drawn as an infinite comb of identical lobes at u = m·λ/d,
  m ∈ ℤ, each lobe labeled with its integer m. A bright window of width 2 ([−1, 1]) is the
  set of real directions; everything outside is dimmed.
- **Moves:** three knobs, each its own beat. Steering slides the whole comb sideways;
  raising frequency (or spacing) squeezes the comb, and lobe m = ±1 walks into the window.
  The ledger shows the condition: the neighbor lobe stays out while λ/d > 1 + |u₀|; at
  full steer, d < λ/2.
- **Proves:** grating lobes are the integers m ≠ 0 entering view; the d < λ/2 rule is "no
  other integer fits in a window of width 2 when the comb is steered to the edge".
  Archimedes' hat-box fact (sphere area is uniform in u) can be shown on this same line: the
  window is also a fair sample of the sphere.

### P5. The fan of integers over frequency
- **Fills:** a 2D field: horizontal = direction u, vertical = frequency (log), brightness =
  |AF|² of a fixed sparse array (say 4 mics at 2λ₀ spacing). Full color heat map.
- **Moves:** the frequency axis is drawn upward like a curtain rising. The main beam is a
  straight vertical stripe at u₀; the grating lobes are curves u = u₀ + m·c/(f d) that fan
  in from the edges as frequency rises, one per integer m. Then the brightness is averaged
  over a band (speech): the fan blurs to a haze while the m = 0 stripe stays sharp.
- **Proves:** only the m = 0 lobe is the same at all frequencies; a broadband sound
  smears grating lobes and keeps the true beam. (For headphones: sparse wide spacing is
  less bad for speech than for a pure tone.)

### P6. Two combs and the Chinese remainder theorem (coprime arrays, vernier)
- **Fills:** two rows of lobes stacked, top from an array of M mics at spacing N·λ/2, bottom
  from N mics at spacing M·λ/2 (M = 3, N = 4). Each row has grating lobes everywhere.
- **Moves:** the source direction moves; both combs slide with it. A third row below
  shows their product (or minimum): all lobes vanish except where both combs agree, which is
  only the true direction. Then the 6 mic positions {0,3,4,6,8,9} drop onto a line with
  their difference arcs: lags 0..6, 8, 9 appear (7 missing).
- **Proves:** each array alone knows direction only modulo its spacing; two coprime ones
  know it modulo the product (CRT). The same reason a vernier caliper reads finer than its
  marks.

### P7. The prime array (the circle method as a beam)
- **Fills:** the full frame is the beam pattern of mics at every prime up to some X,
  drawn as |A(ψ)|/π(X) over ψ ∈ [0, 2π), prism glow, spectrum along the curve. Fractions a/q
  marked on the axis like a Farey sequence.
- **Moves:** primes are added one at a time (the mic row grows along the bottom); the
  noise in the pattern settles and lobes rise at ψ/2π = 1/2, 1/3, 2/3, 1/5, 1/6 … with
  heights approaching |μ(q)/φ(q)|: 1, 1/2, 1/4, 1/2, 1/6 … The lobe at 1/4 never rises
  (μ(4) = 0). (Checked to 20,000: values −0.999, −0.499, 0.00, −0.254, 0.499, −0.166,
  0.00 for q = 2,3,4,5,6,7,8.)
- **Proves:** where an array's positions have arithmetic structure, the beam pattern shows
  it as lobes at the rationals; the primes have just enough structure (all odd, never a
  multiple of 3 past 3, …) to make the q = 2, 3, 5, 6 lobes and not the q = 4 one.
  Ties to the person's reference look (prism_primes).

### P8. Integers hiding in the best directivity: odd numbers make a square
- **Fills:** a sphere (direction of sound) on the left half, a growing square of unit
  tiles on the right half, built from L-shapes of 1, 3, 5, … tiles.
- **Moves:** order 0: omni, D = 1 (one tile). Order 1: a second mic, pattern a + b cos θ;
  the tile square gains an L of 3 → D ≤ 4, and the sphere pattern morphs omni → cardioid
  (D = 3) → hypercardioid (D = 4, a = 1/4). Order 2: L of 5 → 9. The sphere's pattern
  sharpens each time.
- **Proves:** D_max for n-th order = Σ(2l+1) = (n+1)² (each odd number is the number of
  independent ways a pattern of degree l can vary over the sphere, and Cauchy–Schwarz adds
  them). The 1/3 behind the "3" is the average of cos²θ over the sphere, i.e. ∫u² du/2 on
  [−1,1], Archimedes again. Uzkov's N² for N close-spaced endfire mics is the same square.

### P9. The eigenvalue staircase and its cliff
- **Fills:** a bar chart on a log scale, full width: the sorted eigenvalues of the diffuse-
  noise coherence matrix C_mn = sinc(k d (m−n)) for N mics on a line of length L.
- **Moves:** frequency (or L) is turned up; the bars rise as a flat plateau of about
  2L/λ + 1 near-unit eigenvalues, then a cliff, the remaining bars dropping by orders of
  magnitude each. A marker at index 2L/λ tracks the cliff edge. A slider "ask for more
  directivity" walks the beamformer's weight vector past the cliff; a noise-gain meter
  (in dB) shoots up.
- **Proves:** there are about 2L/λ cheap independent directions (the same count as D ≈
  2L/λ and as the number of non-overlapping beams); superdirectivity uses the tiny
  eigenvalues and divides by them, so mic self-noise is amplified. The number of free
  "beams" is an integer count, Slepian's 2WT in space.

### P10. Pascal's triangle with signs: differential mics
- **Fills:** Pascal's triangle with alternating signs (1; 1 −1; 1 −2 1; 1 −3 3 −1),
  each row standing above a matching row of closely spaced mic dots, each dot glowing with
  its weight.
- **Moves:** a pressure wave sweeps across a row; the mics' weighted sum is shown as a
  needle; rows going down show patterns cos θ, cos²θ, cos³θ (after delays: cardioid,
  second-order cardioid …) and the on-axis output at low frequency shrinking like (kd)ⁿ.
- **Proves:** an n-th order differential mic is (1 − z)ⁿ: an n-fold root at z = 1; the
  same root that makes the pattern sharp makes the low-frequency response vanish like ωⁿ,
  so the gain that restores it multiplies noise by ω^{−n}.

### P11. Binary expansion of the beam (the product of pairs)
- **Fills:** 8 mics in a row; above them, a three-level tree: pairs at spacing 1, pairs of
  pairs at spacing 2, pairs of those at spacing 4 (an FFT butterfly shape).
- **Moves:** each level's two-element pattern (a cos) is drawn; the three patterns multiply
  into the 8-mic pattern. Then the tree keeps growing downward (16, 32, … mics squeezed into
  a fixed length) and the pattern converges to the piston/line pattern sin x / x.
- **Proves:** 1 + z + … + z⁷ = (1+z)(1+z²)(1+z⁴) (every integer 0..7 is a unique sum of
  distinct powers of 2), so the uniform array is a cascade of pairs; sin(8x)/(8 sin x) =
  cos x cos 2x cos 4x (checked), and in the limit sin x / x = Π cos(x/2^k) (Euler; checked),
  i.e. a continuous source's pattern is an infinite product of two-mic patterns.
  Base 3 works too: (1+z+z²)(1+z³+z⁶).

### P12. The cyclotomic factor tree
- **Fills:** the polynomial 1 + z + … + z^{11} (12 mics) at the top; its factors as branches:
  (1+z)(1+z²)(1−z+z²)(1+z+z²)(1−z²+z⁴); each factor is a little integer-weighted array with
  its own pattern and its own nulls on the unit circle.
- **Moves:** the 12 roots of unity (minus 1) are shown on the unit circle; each factor
  claims its roots (colored by order: 2nd, 4th, 6th, 3rd, 12th); the patterns multiply.
- **Proves:** pattern multiplication is polynomial factoring over the integers; the nulls of
  each sub-array are roots of unity of a given order.

### P13. The rhythm of a clap across the row
- **Fills:** a row of mics at the bottom, a timeline (time → right) above each mic; a clap
  source moves on a big semicircle around them.
- **Moves:** each clap paints ticks on the timelines; at broadside all ticks line up
  (one hit); swinging toward endfire spreads them into a rhythm whose intervals are the mic
  positions scaled by sin θ. With Golomb positions {0,1,4,6} the rhythm has all different
  gaps. Delay-and-sum slides the timelines to re-align one chosen direction.
- **Proves:** direction = tempo of a fixed rhythm; a beamformer is a set of delays that
  turns one tempo into a single hit and leaves others as a smeared rhythm (quieter).

### P14. Curlicues: aligned, random, quadratic
- **Fills:** three phasor walks side by side or overlaid, each N = 101 unit arrows tip to
  tail: aligned (a straight line of length 101), random phases (a random walk ending about
  √101 ≈ 10 from start), quadratic phases e^{2πi n²/101} (a spiraling curlicue ending
  exactly √101 = 10.05 away; checked).
- **Moves:** arrows laid down one by one in sync; final distances drawn as circles of radius
  N and √N.
- **Proves:** coherent signal sums to N, uncorrelated noise to about √N, so N mics improve
  SNR by N in power (6 dB for 4 mics); quadratic phase (a near-field source, or a
  wrongly focused array) is the deterministic √N (Gauss sum).

### P15. The quadratic-residue diffuser (directivity's opposite)
- **Fills:** a wall cross-section with p = 7 wells of depths ∝ n² mod 7 (0,1,4,2,2,4,1),
  repeated; above it, the reflected far-field pattern as discrete beams (grating orders).
- **Moves:** a plane wave hits; each well delays by its depth; the reflected orders appear
  as equally bright spokes. Swap to a flat wall: one bright specular spoke. Swap to random
  depths: uneven spokes.
- **Proves:** |Σₙ e^{2πi(n² + mn)/p}| = √p for every order m (complete the square), so every
  allowed direction gets the same energy (checked: |FFT|² = 7,7,7,7,7,7,7). The same sums
  that make a beam can make "no beam" on purpose.

### P16. Torus of phases and the line that winds on it
- **Fills:** for 2 or 3 mics, the torus (or cube with opposite faces glued) of their phases;
  the direction sweep is a straight line through it with slope given by mic positions.
- **Moves:** integer positions → the line closes (periodic, so grating lobes recur);
  golden-ratio positions → the line never closes and fills the torus densely, coming near
  "all aligned" only rarely.
- **Proves:** commensurate positions = exact grating lobes; incommensurate positions break
  periodicity (why acoustic cameras use sunflower/Fermat-spiral layouts with the golden
  angle).

### P17. Sunflower array
- **Fills:** a disk of mics at the golden-angle spiral (rₙ ∝ √n, θₙ = n·137.5°), beside a
  square grid with the same count; below each, its 2D beam pattern as a heat map.
- **Moves:** frequency rises; the grid's pattern sprouts four bright copies (2D grating
  lobes at integer reciprocal lattice points); the sunflower's stays a single spot in a
  low, even haze.
- **Proves:** periodic (integer) placement makes grating lobes; the "most irrational"
  placement spreads that energy into a floor instead.

### P18. Vanishing sums with quantized phase
- **Fills:** the 8th roots of unity as 8 glowing pegs on a circle, k equal arrows that must
  each point at a peg.
- **Moves:** the viewer tries k = 3: every arrangement (shown fast, all 120 multisets) leaves
  a gap; k = 2 (opposite pegs) and k = 4 close. Switch to 12 pegs: k = 5 closes
  (e.g. pegs 0, 1, 4, 7, 8; checked).
- **Proves:** exact nulls with N-step phase shifters need k ∈ ℕp₁ + ℕp₂ + … for the primes
  p dividing N (Lam–Leung); with 8 steps only even counts can cancel.

## 4. Ways of seeing each insight

- **Null = closed polygon (geometry) = root of the array polynomial (algebra) = a sum of
  roots of unity (number theory) = silence (sound).** Four views of one fact.
- **The beam pattern as Fourier series of a histogram.** The viewer has Fourier; the new
  thing is that the "signal" is a count of pairs. Fejér kernel = uniform array's power
  pattern: a result they may have met (Fejér's summation) shown to be a microphone row.
- **Directivity as a count.** D = N (mics), D = 2L/λ (half-wavelengths that fit), D = (n+1)²
  (independent pattern shapes up to order n), number of non-overlapping beams = number of
  big eigenvalues. Directivity is "how many independent looks you get".
- **Grating lobes as mod arithmetic.** An array measures path difference mod λ, like a clock
  measures time mod 12; ambiguity is the integer you lost; two clocks with coprime periods
  recover it (CRT).
- **Steering as relabeling.** Adding a delay per mic shifts ψ: it slides the comb (P4); in
  the polynomial, z → e^{−iα}z rotates all roots together around the circle.
- **Sparse arrays as compressed rulers.** You need each distance once, not each position.
- **Space of all weight vectors.** D(a) = |a·v|² / (a*Ca) is a ratio of quadratic forms; at
  λ/2 spacing C = I and the best a is v (the steering vector itself; Cauchy–Schwarz);
  below λ/2 C is a sinc Toeplitz matrix and the best a is huge and alternating.
- **A beamformer as a drummer** (P13): delays turn one direction's rhythm into a single hit.
- **The mic pair as the atom.** Every pattern is a product of pair patterns (P11) or a sum
  over pairs (P2). The pair (two ears, two mics on an earcup) is the smallest array and
  already shows null, lobe, grating lobe and cone of confusion.

## 5. The math

- **Array factor by geometry (line by line, each step with the chain picture P1):**
  each arrow is a chord of angle ψ → all arrows lie on a circle of radius R = 1/(2 sin(ψ/2))
  → N arrows subtend Nψ → end-to-end chord 2R sin(Nψ/2) → |A| = |sin(Nψ/2) / sin(ψ/2)|.
  Callback beside it: the geometric series 1 + z + … + z^{N−1} = (z^N − 1)/(z − 1), from the
  ODE course's e^{iθ} arithmetic. ψ = k d sin θ − α, k = 2π/λ.
- **Nulls:** Nψ = 2πm, m = 1..N−1 (not a multiple of N). Worked: N = 4, d = λ/2 at 1 kHz
  (17 cm spacing): first null at sin θ = 1/2, θ = 30°.
- **Main lobe width:** first null at sin θ = λ/(Nd) = λ/L → "beam ≈ λ/L".
- **First sidelobe:** at ψ ≈ 3π/N, |A|/N ≈ 2/(3π) → −13.5 dB in the large-N limit (checked
  −13.25 dB for N = 64; worth stating "about −13 dB" for any big uniform array).
- **Power pattern as pair counts:** |A(ψ)|² = Σ_m Σ_n a_m a_n* e^{i(m−n)ψ} = Σ_δ R(δ) e^{iδψ},
  R(δ) = Σ_n a_{n+δ} a_n*. Uniform: R(δ) = N − |δ| → Fejér kernel.
- **D = N at half-wavelength spacing (four lines):**
  (1) D = peak / average over the sphere; (2) for a line array along the axis, sphere area is
  uniform in u = cos θ (Archimedes' hat box), and ψ = πu at d = λ/2 sweeps exactly one
  period; (3) Parseval: average of |A|² over one period = Σ|aₙ|²; (4) Cauchy–Schwarz:
  peak |Σ aₙ e^{inψ}|² ≤ N Σ|aₙ|², equality for uniform weights → D = N.
  Checked numerically: D = 4.000 (N=4) and 8.000 (N=8) at d = λ/2, and again at d = λ and
  3λ/2 (any whole number of half-wavelengths: sinc(kdδ) = 0 for every integer δ ≠ 0).
  Between them it is not N (d = 0.75λ: 5.58 for N=4; d = λ/4 broadside: 2.16).
  Endfire: D = N exactly at d = λ/4 (checked: 4.0), since the steered correlation becomes
  sin(2kdδ)/(2kdδ).
- **General D for a line:** D = |Σaₙ|² / Σ_{m,n} a_m a_n* sinc(k d (m−n)) (broadside); a
  sum over differences again: depends only on R(δ).
- **First-order mic:** f(θ) = a + b cos θ; average of cos²θ over the sphere = 1/3;
  D = (a+b)² / (a² + b²/3). Omni 1, dipole 3, cardioid (a = b) 3, hypercardioid (a = 1/4,
  b = 3/4) 4 = 1 + 3 (Cauchy–Schwarz with weights 1 and 3). n-th order: (n+1)²: 9 (9.5 dB)
  for second order, 16 for third.
- **Differential pair:** output ∝ 1 − e^{−iω(τ + (d/c) cos θ)} ≈ iω(τ + (d/c) cos θ) for small
  kd; τ = d/c gives the cardioid 1 + cos θ. Worked (checked): d = 2 cm, cardioid on-axis vs
  one omni: −16.7 dB at 200 Hz, −8.8 dB at 500 Hz, −2.9 dB at 1 kHz.
- **Golomb and MRA:** {0,1,4,6} differences 1..6 each once; best 5-mic: {0,1,4,7,9} (and
  {0,1,2,6,9}, mirrors), covering 1..9 with one repeat; 6 mics reach 13; 7 mics reach 17
  (checked by search).
- **Coprime array M=3, N=4:** positions {0,3,4,6,8,9}, lags 0..6, 8, 9 (checked).
- **Grating lobe condition:** d (sin θ − sin θ₀) = mλ; no grating lobe for any steer if
  d < λ/2; for steer θ₀, d < λ/(1 + |sin θ₀|).
- **Gauss sum:** |Σ_{n=0}^{p−1} e^{2πi n²/p}| = √p for odd prime p (checked 5, 7, 11, 13, 101).
  Diffuser order m: complete the square n² + mn → same magnitude √p.
- **Prime exponential sums:** (1/π(X)) Σ_{p≤X} e^{2πi a p/q} → μ(q)/φ(q) (checked).
- **Polynomial factoring:** 1+…+z⁵ = (1+z)(1+z+z²)(1−z+z²); 1+…+z⁷ = (1+z)(1+z²)(1+z⁴)
  (checked).
- **Numbers for the viewer to compute:** c = 343 m/s; λ = 34 cm at 1 kHz, 8.6 cm at 4 kHz,
  4.3 cm at 8 kHz. One audio sample at 48 kHz = 7.1 mm of travel; a 2 cm pair spans 2.8
  samples, so whole-sample delays steer to only 5 directions (sin θ = n·7.1/20,
  n = −2..2). Fraunhofer (far field) distance 2L²/λ for a 20 cm array at 4 kHz: 0.93 m.
- **Array gain against uncorrelated noise:** signal sums to N, noise to √N in amplitude →
  power SNR gain N: 4 mics → 6 dB, 8 → 9 dB.

## 6. Cases to test it on

1. N = 2 (two ears, two mics): ψ sweeps; one null where the two arrows point opposite;
   grating repeats when d > λ/2: the ears at ~1.5 kHz.
2. N = 4, d = λ/2: first null at 30°, D = 4, chain closes into a square, then a doubled
   segment (m = 2), then a square the other way (m = 3).
3. N = 5: nulls are the pentagon and the pentagram {5/2}, a star.
4. N = 6 vs N = 7: composite vs prime: for N = 6 the m = 2, 3, 4 nulls trace a triangle twice,
   a segment three times, a triangle twice; for prime N = 7 every null is a full star {7/m}.
   The composite array factors into smaller arrays; the prime one doesn't
   (1 + … + z⁶ is irreducible).
5. Same 4 mics at {0,1,2,3} (filled) vs {0,1,4,6} (Golomb): narrower main lobe, higher
   sidelobes; same separations covered once each.
6. Homometric pair {0,1,4,10,12,17} vs {0,1,8,11,13,17}: identical |AF|² in every direction,
   different phase patterns (a surprise: you can't tell them apart by loudness alone).
7. d = λ (spacing one wavelength): grating lobes at ±90° broadside steering; D still exactly N.
8. Prime-position array; square grid vs sunflower in 2D.
9. Binomial array (1,2,1), (1,3,3,1): no sidelobes at all; all nulls piled at z = −1; wider
   beam. Versus Pascal with signs (1,−2,1): differential, superdirective.
10. 8-step vs 12-step phase shifters (Lam–Leung case).
11. The head: two ears ≈ 18 cm apart, max ITD ≈ 0.66 ms → one whole period fits at ≈ 1.5 kHz.

## 7. Connections

**Mathematics**
- Roots of unity, cyclotomic polynomials, star polygons {N/m}.
- Fejér kernel; Parseval; Cauchy–Schwarz; Toeplitz matrices; Rayleigh quotients.
- Golomb rulers, Sidon sets, difference sets (Singer's {0,1,3} mod 7, the Fano plane),
  minimum-redundancy arrays, the turnpike problem and homometric sets.
- Chinese remainder theorem, vernier scales.
- Gauss sums, quadratic residues, Schroeder's "Number Theory in Science and Communication".
- Exponential sums over primes, Möbius and Euler φ, the Hardy–Littlewood circle method.
- Equidistribution, the golden angle, Kronecker's theorem on the torus.
- Viète/Euler product sin x / x = Π cos(x/2^k); radix-2 FFT butterflies.
- Slepian–Landau–Pollak: about 2WT degrees of freedom (here 2L/λ).
- Sum of odd numbers = square; dimensions of spherical harmonics 2l + 1.
- Lam–Leung theorem on vanishing sums of roots of unity.

**Physical world**
- Diffraction gratings: grating orders are grating lobes; resolving power = (order) × (lines),
  an integer product.
- X-ray crystallography: Bragg peaks at integer Miller indices (3D grating lobes); the
  Patterson map is the crystal's difference set (co-array); the phase problem is the
  homometric problem.
- Radio interferometry and aperture synthesis (VLA, Ryle): each baseline is one difference;
  Earth rotation fills the co-array.
- Acoustic cameras with sunflower/spiral mic layouts.
- Quadratic-residue diffusers in studios and concert halls.
- Fresnel zone plates: rings at radii √n (n-th half-wavelength path step); acoustic lenses.
- Picket fences and the Chichen Itza staircase chirp (echo combs at integer spacing).
- Hearing aids: two mics ~1 cm apart on one device, first-order differential.
- Human hearing: duplex theory (timing below ~1.5 kHz, level above), cone of confusion
  (a line array is symmetric about its axis).
- Digital phase shifters with 2^b steps; sample-quantized delays.

## 8. Things that can be heard

1. **Nulls as silence:** a tone through 4 sources while a listener walks around them; at the
   square/star moments the tone vanishes (the chain closes in P1 as it goes quiet).
2. **The rhythm of a clap** across a row of mics (P13): at broadside one hit; off-axis the
   Golomb rhythm x x . . x . x; delay-and-sum collapses it to one hit again.
3. **Grating lobes as a second "front":** with wide spacing, a voice from 30° comes through the
   beamformer as clearly as the target; widen the band and the impostor gets muffled while
   the target stays clear (P5).
4. **Comb pitch:** noise through a row of equally spaced sources, heard off-axis, has a pitch
   at c/(d sin θ) and its harmonics (the integers m), rising toward broadside; the
   staircase-chirp echo.
5. **Differential mic noise:** a cardioid, then second-order: the target sound thins out at
   low frequencies; the EQ that restores it brings up a hiss (noise × ω^{−n}).
6. **Coherent vs random:** 1, 4, 16 mics summed, each with its own hiss: voice amplitude
   grows ×N, hiss ×√N, so the voice stands out 3 dB more per doubling of mics (6 dB at 4,
   12 dB at 16).
7. **The diffuser:** a clap reflected from a flat wall (one bright slap) vs a QRD (a soft even
   spray).
8. **Primes:** a rhythm of clicks at prime times; its tone-sweep response with dips at 1/4
   (no lobe) and swells at 1/2, 1/3. (Speculative as listening material; mark as an
   experiment.)

## 9. Transitions

1. P1's straight chain at ψ = 0 *is* the main beam; as ψ grows, the chain becomes the polar
   pattern: unroll the chain's length over ψ into the array factor curve (one animation
   becomes the next).
2. P13's rhythm timelines rotate 90° and become the mic row of P3's ruler; the gaps of the
   rhythm are the arcs.
3. P3's arcs fold down into the histogram of P2; the histogram's Fourier series grows into
   the power pattern, which stretches onto the number line of P4.
4. P4's comb, plotted for every frequency, rises into the fan of P5; two fans of different
   spacing overlay into P6.
5. P1's closing polygon on the unit circle turns into the roots of the array polynomial
   (P12): the chain's vertices become the roots.
6. P11's tree of pairs, made infinitely fine, smooths into the continuous piston pattern;
   squeezing the piston below λ/2 leads to P9's staircase (no more cheap beams).
7. P8's square of tiles: its side becomes the number of mics in Uzkov's N².
8. P14's curlicue becomes the diffuser's wells (P15): the quadratic phases are the well depths.

## 10. Endings

1. **The ledger of integers:** N (D at λ/2), 2L/λ (D of a line, number of beams), 3 and 4
   (cardioid, hypercardioid), (n+1)² (n-th order), m (grating lobe index), N-th roots of unity
   (nulls), {0,1,4,6} (four mics, six distances). The video ends on this column.
2. The puzzle returns: "four mics, seven marks" now answered, and the viewer sees why five
   can't be perfect.
3. Back to the chain: the chain for the headphone array the person could build, closing into
   the null that removes the noise behind them.
4. The opposite ending: the diffuser — after learning to make sound pick a direction, the
   same sums make a wall that refuses to.
5. The prime array as a coda: a beautiful pattern that shows the method can *see* arithmetic
   (in the prism look).
6. The cliff: the staircase with 2L/λ bright bars; "there are only so many directions a
   small thing can tell apart; past that, you pay in noise."

## 11. For the headphones

- **Spacing rule in integers:** no grating lobes needs d < λ/2 for the highest frequency you
  steer: 2 cm pairs are clean to ≈ 8.6 kHz; across-the-head pairs (~18 cm) alias above
  ≈ 1 kHz (λ/2 = 17 cm at 1 kHz). Use ear-to-ear pairs only at low frequencies and
  per-earcup pairs above; broadband speech smears the aliases (P5).
- **First order per earcup:** two omni mics front/back on each cup, ~1–2 cm apart, give at
  best D = 4 (6 dB, hypercardioid) and cost low end: −8.8 dB at 500 Hz, −16.7 dB at 200 Hz for
  2 cm (cardioid, on-axis); the EQ to fix it raises mic self-noise by the same amount.
  Second order (three mics) caps at 9 (9.5 dB) with (kd)² cost: probably too noisy below
  ~1 kHz on an earcup.
- **Sparse layouts:** if mics go along a headband line, choose separations like a Golomb
  ruler so every pair adds a new distance (e.g. ratios 0:1:4:6 in units of ≈1.5–2 cm); fewer
  mics, no redundant baselines. (Caveat: the co-array benefit is for direction finding by
  correlation; a plain delay-and-sum listening beam from a sparse row has higher sidelobes.)
- **Delay quantization:** at 48 kHz one sample = 7.1 mm; a 2 cm pair needs fractional-delay
  filters or upsampling, or it can steer to only 5 directions.
- **Cone of confusion:** a line of mics (including your two ears) cannot tell front from back
  around its axis; break the symmetry with a second axis (front/back mics on each cup) or with
  the head as a baffle.
- **Array gain:** 4 mics give up to 6 dB SNR against uncorrelated (wind, self-) noise
  regardless of pattern; against diffuse room noise the gain is the directivity, which the
  pair-counting above bounds.
- **Near field:** a 20 cm array at 4 kHz has its far field beyond ≈ 0.93 m; a talker at a
  table is near that line, so a focused (quadratic-phase) beamformer may help.
