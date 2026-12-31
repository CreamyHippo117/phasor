# Merge, part B: linear algebraist, geometer, combinatorialist, probabilist

Lens tags: [LA] linear algebraist, [Geo] geometer, [Comb] combinatorialist / number theorist,
[Prob] probabilist. Several tags = several lenses had the idea; the wording kept is the best
one, with any extra detail from the others folded in.

Flags kept from the sources: "(checked)" = computed in NumPy by that lens; "(check)" = still
to verify. The "for the headphones" branches are left out on purpose (collected elsewhere);
cases and sounds that touch the head stay where the lenses put them.

What each lens kept asking:
- [LA] Which transformation is this, and what are its special directions? A direction is a
  vector a(θ) in C^N, a beamformer is a vector w, what it hears is wᴴa(θ); everything else is
  geometry of these vectors and one matrix, the diffuse-noise correlation Γ.
- [Geo] What shape or space is this? Directivity is a function on the sphere of directions;
  path difference is a projection; a far-field pattern is the aperture's Fourier transform
  read off a sphere of radius k = 2π/λ.
- [Comb] What is the space of all states, and where do the integers hide? Everywhere a whole
  number of half-wavelengths fits: nulls are roots of unity, grating lobes are integer path
  differences, the power pattern is a histogram of pair differences, the best directivities
  are integers (N, 3, 4, (n+1)²).
- [Prob] What does a random one look like? Off the beam the N phasors wander like a random
  walk of length about √N; on the beam they make a line of length N. Directivity is the
  extreme over the typical.

---

## 1. Opening questions

**Sums of arrows, loud and quiet**
1. Sixteen people in a row shout "hey!" at the same instant. How much louder than one: 16×,
   4×, 256×? (It depends where you stand; that is the video.) [Prob]
2. Add up a hundred arrows of length 1, each pointing a random way. How long is the sum?
   (About 10, not 100 and not 0.) [Prob]
3. A choir of 100 is not 100 times as loud as one singer in amplitude. How loud is it, and
   what would make it 100 times? [Prob]
4. Four arrows of the same length, each turned a little more than the last. When do they add
   to nothing? (When the turns go once, twice, three times exactly around: a square, a doubled
   line, a square the other way. Nulls are roots of unity.) [Comb]
5. If the phasors off the beam of a regular array are not random at all (each turns by the
   same angle), why does treating them as random give the right answer? [Prob]
6. You record the same faint click 100 times in noise and average. The click gets clearer.
   Is that a beam? [Prob]
7. You clap once in front of a row of mics. Each hears the clap at a different time. What
   rhythm does the row play, and how does it change as you walk around it? [Comb]

**What an array knows about direction**
8. Two microphones, one sound; it reaches the second a little late. That lateness is all the
   information there is about direction. How much can two numbers know? [LA]
9. Write "from the left" as a list of N complex numbers. What does "from the right" look
   like? Are the two lists perpendicular? [LA]
10. A beamformer is a dot product. What does a dot product have to do with listening? [LA]
11. If every direction is a vector, all directions together make a curve. Which way does it
    point, and how much room is left over that no direction uses? [LA]
12. If you could only *count*, what could you know about directions? (Count pairs of mics by
    their distance; that histogram is the whole beam pattern, up to phase.) [Comb]
13. A sound reaches your left ear 0.3 ms before your right. Where can it be? (Not a direction:
    a whole cone. Time alone cannot tell front from back.) [Geo]
14. Your ears are about 18 cm apart. Above what pitch can't the brain trust the timing between
    them, and why is that an integer question? (When a whole period fits inside the largest
    interaural delay, ~0.66 ms: about 1.5 kHz.) [Comb]
15. Your two ears are a two-element array with a head in the middle. Is the head a nuisance or
    a free extra set of weights? [LA]
16. Where is a sphere's shadow loudest? (Behind a rigid ball, exactly opposite the source,
    there is a bright spot: the far ear is not in full shadow.) [Geo]
17. Can any arrangement of mics with no delays, only volume knobs, tell a sound in front from
    the same sound behind? (No: its pattern is the same at every pair of opposite points; it
    lives on the projective plane.) [Geo]

**Size, shape and beams**
18. Two loudspeakers play the same tone. Walk a circle around them: where is it loud, where
    silent, and what shape are the silent places? (Hyperbolas, straightening into rays far
    away: cones in 3D.) [Geo]
19. Why does a megaphone make speech go one way, while a phone's tiny speaker sprays it
    everywhere? Is it the cone's shape or its size? [Geo]
20. Why is a laser beam narrow but a flashlight's wide, and why does a radio telescope need to
    be kilometres across? Same reason a phone cannot beam bass. [Geo]
21. If you painted a loudspeaker's loudness onto a globe around it, what would the map look
    like, and how much of the globe would be bright? [Geo]
22. Pick a direction at random on the sky around a loudspeaker array. What is the chance you
    are standing in its beam? [Prob]
23. Does a line of speakers beam into a disc, a fan, a cone or a pencil? (A solid of
    revolution: a disc broadside, a cone when steered, a pencil only at endfire.) [Geo]
24. Is a big source always directional? Rain on a wide roof is big: does it beam? [Prob]
25. A beam sends more sound one way. Where does the sound come from? Does it steal from the
    other directions, and from which? [Prob]
26. How loud is "nowhere in particular"? Average an array's sound over every direction: what
    do you get, and does steering change it? [Prob]
27. Why does a laser spot on a wall sparkle, and why does a tone in a room swell and fade as
    you walk through it? Is that the same thing as a sidelobe? [Prob]
28. Scatter thirty microphones at random over a table. Can they still listen in a beam? Is the
    beam worse, or only different? [Prob]
29. A long line of N mics can make about how many separate, non-overlapping beams? Is it the
    number of mics, or something about the length? [Comb]
30. Is there a set of beams that don't overlap at all, so every sound is heard by exactly one
    of them? (Orthogonal beams: the DFT basis.) [LA]

**Steering and ghosts**
31. Can you steer a beam without moving anything? (Delays tilt a wavefront the way a
    supersonic plane tilts its shock cone.) [Geo]
32. Ghost beams: make an array bigger at fixed spacing, or raise the pitch, and a ghost beam
    appears where you never asked; eight mics one wavelength apart hear a voice from straight
    ahead and from 30° off identically. Where does the ghost come from? (A whole number of
    wavelengths of path difference is invisible.) [Geo, Comb]
33. Your phase shifters only have 8 settings. Can three mics ever cancel a sound exactly? (No:
    a vanishing sum of 8th roots of unity always has an even number of terms.) [Comb]
34. What if you put microphones at the prime numbers? (Lobes at every fraction a/q, heights
    μ(q)/φ(q): the circle method, heard.) [Comb]

**How much directivity**
35. How much louder can a beam be than average? Guess for 4 mics. (D = 4 at half-wavelength
    spacing: exactly N, not about N.) [Comb]
36. Why does a cardioid have directivity exactly 3, the best two-mic pattern exactly 4, and
    the best three-mic endfire pattern exactly 9? Why squares? [Comb]
37. A mic that "hears only what is in front": how small a patch of the sky can it really be
    limited to? Could a perfect one hear only a 1° circle? [Geo]
38. You have a 20 cm headband. How narrow a cone can it listen to at 1 kHz, and does it help to
    point the mics along the band or across it? [Geo]
39. With 4 microphones, how many directions can you silence completely while still hearing
    the one you want? (Predict: 3. Each null is one linear condition.) [LA]
40. Half-wavelength spacing is the textbook rule. What is special about it? (At d = λ/2 the
    noise from everywhere is "round": the correlation matrix is the identity.) [LA]
41. The free lunch: squeeze the mics closer and the best possible directivity goes *up*, toward
    N² (endfire). Can a tiny array be as directive as a big one? Why doesn't every hearing aid
    do it, and where does the bill arrive? (Yes in counting, no in noise: the eigenvalue
    staircase drops off a cliff at index ≈ 2L/λ.) [LA, Comb]
42. Two microphones one centimetre apart can cancel a room's noise. Why do they also hiss?
    [Prob]
43. Directivity is a ratio of two quadratic forms. Where has the viewer seen "maximize a ratio
    of quadratic forms" before? (Rayleigh quotient, eigenvalues.) [LA]
44. What does the room's noise look like as a shape in C^N, and can we squash it into a ball?
    [LA]
45. The café: babble from every side. Two mics 2 cm apart hear almost the same thing; how
    similar, exactly (sin(kd)/(kd))? What fraction of the babble comes from the direction you
    face, and how much of the rest can a pair ignore? [LA, Prob]

**Puzzles and curiosities**
46. You have four microphones and a ruler with seven marks. Where do you put them to hear the
    most? (A puzzle to try before the answer: {0,1,4,6}.) [Comb]
47. Two different arrays, different positions, different gaps. Can they hear every direction
    with exactly the same loudness? (Yes: homometric sets {0,1,4,10,12,17} and
    {0,1,8,11,13,17}; checked, same difference multiset.) [Comb]
48. Can a surface reflect sound *equally* in every allowed direction, with no favourite? (Yes:
    Schroeder's quadratic-residue diffuser; every order has |Gauss sum|² = p.) [Comb]
49. Why does the staircase at Chichen Itza chirp back when you clap? (Reflectors at integer
    spacing; the echo comb has teeth at integer multiples.) [Comb]
50. The random walk was first solved for sound, 25 years before anyone called it a random walk.
    What sound problem was it? (Rayleigh 1880; Pearson's letter 1905.) [Prob]

---

## 2. Destinations (what the viewer can explain at the end)

1. **(Obvious, all four lenses)** An array adds one phasor per element; the beam is where they
   line up, the nulls where they close into a polygon; the first null is where the path
   difference across the source is one whole wavelength, so the beam is about λ/L wide;
   steering is changing the phases (delays) you add with; the piston comes out of the same
   sum. Off the beam the phasors wander and end about √N away, so the beam stands out by √N in
   amplitude, N in power. [LA, Geo, Comb, Prob]
2. **The pattern is a shadow.** The beam pattern is |wᴴa(θ)|: the length of the shadow of one
   fixed vector w on a moving vector a(θ). Steering rotates w; a null is a direction where
   a(θ) is perpendicular to w. [LA]
3. **Directivity is peak over average, and the average is a fixed budget.** D = 4π I_max /
   ∫I dΩ. The average is fixed by Σ|wₙ|² (Parseval); steering and shaping only move power
   between directions, never make any. A beam is a redistribution. [Prob, Comb]
4. **Directivity is a ratio of areas on a sphere:** D = 4π/Ω, Ω the solid angle of the
   flat-top beam carrying the same power. D = 4 (best two mics) is a cone of half-angle 60°;
   D = 3 (cardioid) is 70.5°. [Geo]
5. **Directivity is a Rayleigh quotient.** D(w) = |wᴴa₀|² / (wᴴΓw): how much of the target you
   catch over how much of the whole sphere you catch. Γ is the average of a(Ω)a(Ω)ᴴ over all
   directions, the inertia of the cloud of steering vectors; its entries are the diffuse-noise
   correlations sin(kd)/(kd). [LA, Geo, Comb, Prob]
6. **D = N exactly at λ/2, three ways.** (a) The cloud is round: Γ = I because sinc(πm) = 0,
   the best beamformer is the matched filter w = a₀ (delay-and-sum) and D ≤ N is
   Cauchy–Schwarz [LA]. (b) Archimedes' hat box turns the sphere average into an average over
   one period of ψ, Parseval turns it into Σ|aₙ|², Cauchy–Schwarz caps the peak [Comb, Geo].
   (c) Averaged over directions the cross terms are sin(kd)/(kd), zero at d = λ/2, so a regular
   array behaves exactly as if its phases were random: "the dice are the direction" [Prob].
7. **A line's directivity is a 1D integral.** By Archimedes' hat box the sphere of directions
   around a line flattens onto [−1, 1] with no distortion of area; D ≈ 2L/λ broadside (area
   under sinc²) = the number of half-wavelengths that fit; endfire puts half the main lobe off
   the segment's end, so D ≈ 4L/λ: twice as much for free (D = N at λ/4 endfire spacing).
   [Geo, Comb, Prob]
8. **Directivity counts.** D = N (mics at λ/2), D = 2L/λ (half-wavelengths that fit),
   D = (n+1)² = 1 + 3 + 5 + … (independent pattern shapes up to order n), number of
   non-overlapping beams = number of big eigenvalues ≈ 2L/λ. Directivity is "how many
   independent looks you get". [Comb, Prob]
9. **Beam width is set by size; directivity by the number of independent elements.** A sparse
   random array over 500 wavelengths has a hairline beam but D only about N: what the beam did
   not take goes into a fog of sidelobes at about 1/N of the peak. [Prob]
10. **Size alone does not beam; size with order beams.** A big surface with random phases
    (rain, a crowd, a breaking-up cone) is a random walk in every direction: no beam. [Prob]
11. **Closer spacing flattens the cloud** into a pancake; the best w = Γ⁻¹a₀ (a generalized
    eigenvector) leans on the thin directions; endfire D → N² (Uzkov): 2 mics 4 (6 dB), 3 mics
    9, 4 mics 16. [LA, Geo, Comb, Prob]
12. **The thin directions are the multipoles.** For close mics Γ's eigenvectors are (1,1,1),
    (−1,0,1), (1,−2,1): sum, difference, second difference = monopole, dipole, quadrupole = the
    differential microphones; eigenvalues fall as 1, (kd)², (kd)⁴. A cardioid lives in the
    first two. An n-th order differential mic is (1 − z)ⁿ (Pascal with signs). [LA, Comb]
13. **Superdirectivity's bill**, seen four ways:
    - 1/eigenvalue: mic self-noise is a round cloud (identity), not the pancake; weights aimed
      at a thin direction must be huge (|w| ~ 1/(kd)ⁿ) and the round noise is amplified by
      |w|². 4 mics, kd = 0.5: D = 15.7 but WNG = −32 dB. One knob trades D for WNG: Γ + μI. [LA]
    - Spectrum hidden outside the visible window: the array builds its pattern out of parts
      that do not radiate, so it must drive them hard; in weight space w tilts away from a and
      the noise gain is cos² of that angle. [Geo]
    - Borrowing past the cliff: close mics have about 2L/λ + 1 big eigenvalues, the rest fall
      off a cliff; directivity past that count divides by the tiny ones; noise grows like
      ω^{−2n} for n-th order. [Comb]
    - Cancelling what is correlated: close mics hear diffuse noise almost identically
      (ρ = sin(kd)/(kd) ≈ 1), so subtracting removes it, but each mic's own hiss is
      uncorrelated (ρ = 0) and subtraction doubles it: Var(X − Y) = 2σ²(1 − ρ) is the whole
      trade, and the target from ahead is nearly correlated with itself too. [Prob]
14. **The far-field pattern is the array's Fourier transform seen through a window** (the
    visible region, |k| = 2π/λ). Frequency scales the window, steering slides it, spacing sets
    the period of the copies outside it; a grating lobe is a copy sliding into view. [Geo, LA,
    Comb]
15. **Grating lobes are aliasing of integers.** An array knows path difference only mod λ;
    d < λ/2 means no integer except 0 fits in the window. Two sparse arrays with coprime
    spacings know it mod M and mod N; the Chinese remainder theorem gives mod MN (coprime
    arrays, a vernier). [Comb]
16. **Nulls are roots of unity.** The array is a polynomial A(z) = Σaₙzⁿ, z = e^{iψ}; nulls are
    its roots on the unit circle; every null of a uniform array is a regular polygon or star
    polygon {N/m} closing up. [Comb, LA]
17. **An array is its difference set.** |A(ψ)|² = Σ_δ R(δ)e^{iδψ}, R counting pairs at each
    separation. Uniform array: R(δ) = N − |δ| (a triangle) → the Fejér kernel. Sparse arrays
    (Golomb rulers, minimum-redundancy arrays) see the same separations with fewer mics. [Comb]
18. **Orthogonal beams = change of basis.** At λ/2 the steering vectors at ψ = 2πm/N are the
    DFT columns; N beams at once is multiplying by the DFT matrix, a rotation of C^N, nothing
    lost (Butler matrix). Random directions in high dimension are nearly orthogonal anyway
    (|cos|² ≈ 1/N): an N-element array has about N independent directions. [LA, Prob]
19. **N mics can place N − 1 nulls**, each costing one dimension. [LA]
20. **Reciprocity is a transpose.** G = Gᵀ, so an array's speaker pattern is its microphone
    pattern. [LA]
21. **Without a delay you cannot tell front from back:** real weights give |f(û)| = |f(−û)|.
    A cardioid needs time. [Geo]
22. **One pair measures one cone.** Each extra pair is another axis, another cone; directions
    are where cones cross on the sphere. Localization is triangulation on a sphere. [Geo]
23. **Steering widens the beam by 1/cos θ₀:** the line, seen from the steered direction, looks
    shorter (projected aperture L cos θ₀). [Geo]
24. **Diffuse noise rejection is directivity.** In a perfectly diffuse café the directivity
    index is the SNR gain; sin(kd)/(kd) is also the correlation of diffuse noise between two
    mics. [Prob, LA]
25. **Beamforming is signal averaging in space:** signal adds as N, noise as √N, the rule met
    in averaging repeated measurements. [Prob, Comb]
26. **Order against chance.** A regular sparse array makes ghosts (full copies of the beam);
    random positions trade ghosts for an even fog; designed "randomness" (Gauss sums,
    golden-angle spirals, quadratic-residue diffusers) gets √N in every direction exactly,
    without luck. Directivity has an opposite just as hard to make: perfect diffusion. [Prob,
    Comb]
27. (Feeling) A beam is an improbable coincidence made certain: in one direction N strangers
    agree; everywhere else they behave like strangers. [Prob]
28. (Feeling) The beam and the rhythm of a clap across the array are the same object: a
    beamformer is a drummer who un-staggers a rhythm into one hit. [Comb]

---

## 3. Central pictures

Each: **Fills** the frame / **Moves** / **Proves**.

### A. Phasor sums

**A1. The phasor stack (C^N made visible).** [LA]
- Fills: N small complex planes in a row along the bottom (one per mic), one arrow on each unit
  circle; above them a wide arc of directions with a wavefront arriving. Each mic's arrow in its
  own hue (hue = element index, kept for the whole video).
- Moves: the arrival angle θ sweeps; arrow n turns by n·kd·cos θ. Broadside: all point the same
  way. Endfire: a perfect staircase of phases.
- Proves: a direction *is* a list of N phases, linear in the element index; that list a(θ) ∈ C^N
  is the only thing the array ever knows.

**A2. The chain that closes into polygons and stars.** [Comb, LA, Geo]
- Fills: the complex plane, full screen; N unit arrows laid tip to tail from the origin, colored
  by element index (the clocks of A1 lifted off). The chain's end-to-end length is the only
  number (no inset polar plot). Optional upper half: the line array and û. [Geo]
- Moves: the turn ψ between neighbours rises from 0. ψ = 0: a straight bright line of length N
  (the beam). It curls into an arc on a circle of radius 1/(2 sin(ψ/2)), closes into a regular
  N-gon (first null), opens to "a polygon and a half" where the chord is the circle's diameter
  (first sidelobe), closes again as the star {N/2} (N = 5: pentagram), and so on through
  {N/m}; at ψ = 2π it is straight again (grating lobe). For gcd(m, N) > 1 it traces a smaller
  polygon several times (N = 4, m = 2: a segment walked forward and back). Second track: the
  weights w turn each arrow back before it is laid down (steering). [LA]
- Proves: |AF| = sin(Nψ/2)/sin(ψ/2) is a ratio of two chords of one circle (the array factor
  from geometry, no algebra); nulls are where Nψ is a whole number of turns; sidelobes where the
  chain closes least (first ≈ 2/(3π), −13 dB); whole-turn path differences are invisible;
  steering is pre-rotating the arrows.

**A3. Ordered curl versus random wander.** [Prob]
- Fills: a single chain.
- Moves: for a regular array off the beam each arrow turns the same ψ, so the chain curls onto
  a circle and closes at the nulls; then element positions are jittered and the same chain
  unwinds into a random walk.
- Proves: the regular array's off-beam sum is bounded (no √N growth in a fixed sidelobe
  direction), its leftover power goes into a few near sidelobes and exact nulls; a random
  array spreads it evenly; averaged over directions both have power N.

**A4. The two walks (one chain, one dial).** [Prob]
- Fills: a chain of N = 16 arrows from left of centre; a direction needle on the array itself
  (not a second panel).
- Moves: on the beam the chain is a straight line across the frame; as the needle turns off
  the beam it crumples into a wandering walk ending near the start, inside a faint circle of
  radius √N = 4.
- Proves: on the beam |S| = N; off the beam |S| ≈ √N.

**A5. The ladder of N.** [Prob]
- Fills: the same chain at N = 4, 16, 64, 256, the camera pulling back each time.
- Moves: the straight chain grows ×4 per step, the crumpled walk's typical end distance ×2;
  the ledger writes N, √N and their ratio squared.
- Proves: the power ratio is N, so directivity grows with the number of elements.

**A6. A thousand walks, one cloud.** [Prob]
- Fills: endpoints of many random walks (N = 16) piling into a glowing Gaussian blob at the
  origin; the beam's endpoint alone far right at 16.
- Moves: walks draw fast, each leaving its tip; then the radii squared fall into a histogram
  that becomes an exponential curve with mean 16.
- Proves: average off-beam power is N; it is spread exponentially (speckle statistics); the
  beam is not in that distribution.

**A7. Curlicues: aligned, random, quadratic.** [Comb, Prob]
- Fills: three walks of N = 101 (or p prime) unit arrows: aligned (a line of length 101),
  random (ends ≈ √101 ≈ 10 away), quadratic phases e^{2πi n²/p} (a spiralling curlicue ending
  *exactly* √101 = 10.05 away; checked).
- Moves: arrows laid down one by one in sync; final distances drawn as circles of radius N and
  √N; the random walk drawn faint beside the curlicue.
- Proves: coherent sums to N, uncorrelated to about √N, so N mics improve SNR by N in power
  (6 dB for 4); a quadratic phase (near-field source, mis-focused array) hits the random
  walk's typical length exactly (Gauss sum), in every diffraction direction.

**A8. The rhythm of a clap across the row.** [Comb]
- Fills: a row of mics at the bottom, a timeline above each; a clap source on a big semicircle.
- Moves: each clap paints ticks; broadside: all line up (one hit); toward endfire they spread
  into a rhythm whose gaps are the mic positions scaled by sin θ (Golomb positions {0,1,4,6}:
  all gaps different). Delay-and-sum slides the timelines to re-align one chosen direction.
- Proves: direction = tempo of a fixed rhythm; a beamformer turns one tempo into a single hit
  and leaves others smeared (quieter).

**A9. Half-and-half cancellation (the first null).** [Geo]
- Fills: a long aperture L with a right triangle on it, hypotenuse L, short side λ (end-to-end
  path difference).
- Moves: the aperture splits into two halves; each point of the first half pairs with the point
  L/2 further on, joined by a thin arc, half a wavelength apart, cancelling.
- Proves: the first null is at sin θ = λ/L; beam width ~ λ/L from one triangle.

### B. Path, wavefront and steering

**B1. Path difference as a shadow.** [Geo]
- Fills: a line of sources along x; a unit arrow û for the listening direction swinging round.
- Moves: from each source a dashed perpendicular drops onto û's line; the feet are d sin θ apart
  and glow as a ruler of delays; plane wavefronts sweep across.
- Proves: path difference = x·û, a dot product; each source's extra path is its shadow on the
  direction line; at θ = 0 all shadows coincide (all in phase, loud).

**B2. Wavefront sag (near versus far).** [Geo]
- Fills: a spherical wavefront from a nearby source reaching an aperture of length L; the sag
  s ≈ L²/(8r) drawn as a gap.
- Moves: the source recedes; the arc flattens until the gap is a small fraction of λ.
- Proves: "far field" is geometric, r ≳ 2L²/λ; L = 20 cm at 2 kHz: 0.47 m; your own mouth is in
  the near field of a headband array.

**B3. Huygens envelope → Mach cone.** [Geo]
- Fills: elements along a line each emitting a circular wavelet, each a little later than its
  neighbour.
- Moves: the wavelets' envelope is a tilted straight front; more delay per metre tilts it more,
  reaching endfire at 1/c per metre; morph to a single source moving along the line at v,
  leaving the same envelope, the Mach cone, sin μ = c/v.
- Proves: steering by delays is a moving virtual source; sin θ₀ = c·(delay per metre); a delay
  "slower than sound" has no real angle (outside the visible region): a subsonic plane has no
  shock cone.

### C. The sphere of directions

**C1. The direction globe.** [Geo]
- Fills: a large translucent sphere, the source at its centre, loudness painted as glow.
- Moves: the source grows from a dot to a long vertical line; the glow collects into a bright
  equatorial band that tightens to a thin ring as L/λ grows.
- Proves: directivity is a function on the sphere; a line beams into a solid of revolution;
  the band's width falls as λ/L.

**C2. Archimedes' hat box (sphere → segment → phase wheel).** [Geo, Prob, Comb]
- Fills: the direction globe inside a cylinder touching it at the equator, axis along the array.
- Moves: equal-height slices light one at a time, each sphere band matching its cylinder band
  in area; the cylinder unrolls and squashes to a segment −1..1, the painted intensity becoming
  a graph over u = cos θ [Geo]. Then the segment is wound onto the phase wheel as ψ = kd·u; at
  d = λ/2 it wraps exactly once; a single cross-term arrow e^{iψ} spins evenly round the wheel
  and its average shrinks to zero [Prob]. The same segment is also the window of D1 [Comb].
- Proves: solid angle between two cones = 2π·Δu, ∫I dΩ = 2π∫I(u)du, a line array's directivity
  is a 1D integral; the averaged cross term is sin(kd)/(kd), zero at λ/2, so D = N exactly.

**C3. The equivalent cap.** [Geo]
- Fills: the globe painted with a real pattern (cardioid, hypercardioid, a long line).
- Moves: the glow "pours" into a uniformly lit cap round the peak, as bright as the peak; the
  cap shrinks until the total light matches; its half-angle α is read off, cos α = 1 − 2/D.
- Proves: D = 4π/Ω; cardioid ≡ 70.5° cap, hypercardioid ≡ 60°, a 1 m line at 1 kHz (D ≈ 5.8)
  ≡ about 49°.

**C4. Darts on the sphere.** [Prob]
- Fills: a sphere of directions round a line array, its pattern as a glowing surface.
- Moves: darts land at random directions; at each, that direction's phasor chain flashes; a
  running-average bar rises and settles at N while the beam's height is N².
- Proves: D = peak/average is a Monte Carlo average you can watch converge; the average does
  not depend on steering.

**C5. The beam as a target.** [Prob]
- Fills: the sphere with the beam patch lit, area about 4π/D.
- Moves: darts thrown at random; a counter of hits settles near 1/D.
- Proves: D counts how many beam-sized patches fit on the sphere: the number of independent
  "looks".

**C6. Cones of confusion.** [Geo]
- Fills: two mics (two ears) on an axis; the family of hyperbolas of constant arrival-time
  difference in the plane.
- Moves: zoom out, they straighten into asymptote pairs; spin round the axis: cones; a source
  slides along one cone (front, over the top, behind) while the Δt readout does not change.
- Proves: one pair measures only cos θ to its axis, Δt = (d/c) cos θ; front/back and up/down
  are invisible to it.

**C7. Triangulation on the sphere.** [Geo]
- Fills: the direction globe.
- Moves: pair A's Δt draws a circle of latitude round axis A; pair B a second circle, crossing at
  two points; pair C (non-coplanar) picks one; mics on a headband/earcups, three axes through the
  head.
- Proves: direction needs three non-coplanar baselines (or a pinna, or a head turn); each pair is
  one coordinate on the sphere.

**C8. The projective fold.** [Geo]
- Fills: a symmetric array with real weights; its globe pattern.
- Moves: each point joined by a chord through the centre to its antipode, both ends glowing
  alike; the globe folds onto a hemisphere; then a delay between two mics breaks the symmetry
  and the pattern becomes a cardioid.
- Proves: f(−û) = conj f(û) for real weights; a delay is the only way to tell opposite
  directions apart.

**C9. Pattern shapes as spherical harmonics.** [Geo]
- Fills: 3D amplitude patterns built from a constant plus multiples of cos θ: omni (sphere),
  dipole (two kissing spheres), cardioid (a limaçon of revolution), hypercardioid (big lobe,
  small back lobe); then second order.
- Moves: order rises, the shapes sharpen.
- Proves: first-order patterns are affine in û (a + b·n̂·û); N-th order patterns are degree-N
  polynomials in cos θ; the best D grows as (N+1)².

**C10. Odd numbers make a square.** [Comb]
- Fills: a sphere (pattern) on the left, a growing square of unit tiles on the right built from
  L-shapes of 1, 3, 5, … tiles.
- Moves: order 0: omni, D = 1 (one tile); order 1: an L of 3 → D ≤ 4, the pattern morphs omni →
  cardioid (3) → hypercardioid (4, a = 1/4); order 2: L of 5 → 9.
- Proves: D_max for n-th order = Σ(2l+1) = (n+1)²; each odd number is the count of independent
  ways a degree-l pattern varies over the sphere, Cauchy–Schwarz adds them; the 1/3 behind
  "3" is the average of cos²θ (Archimedes again); Uzkov's N² is the same square.

**C11. The cardioid as a sum of two eigen-patterns.** [LA]
- Fills: one large polar plot, omni and figure-eight faint, their sum bright; a D(α) curve
  beneath.
- Moves: a slider mixes α·omni + (1−α)·dipole: omni → subcardioid → cardioid (α = ½, D = 3) →
  hypercardioid (α = ¼, D = 4) → figure-eight (D = 3).
- Proves: first-order patterns are a 1-parameter family in a 2D eigen-space; the best
  (hypercardioid, D = 4 = N²) is a Rayleigh-quotient maximum, the tallest point of D(α).

### D. Windows, k-space and integers

**D1. The visible window over the comb of lobes.** [Geo, Comb, LA]
- Fills: the number line of u = sin θ, full width; the array factor as an infinite periodic comb
  of identical lobes at u = m·λ/d, each labelled by its integer m; a bright window [−1, 1] (the
  real directions), everything outside dimmed. Variant [LA]: ψ wrapped into a circle, the
  window an arc of half-width kd.
- Moves: three knobs, each its own beat. Steering slides the comb sideways under the fixed
  window; raising frequency (or spacing) squeezes the comb (equivalently widens the window)
  and lobe m = ±1 walks in: a grating lobe. In the circle variant, at kd = π the arc covers the
  whole circle; past π it laps and the peak is entered twice.
- Proves: steering is a translation in k-space; grating lobes are the integers m ≠ 0 entering
  view; no grating lobe iff d < λ/(1 + |sin θ₀|); λ/2 keeps copies out for any steer;
  aliasing in space is aliasing in time (sampling). Ear-to-ear 17.5 cm: 980 Hz.

**D2. The Ewald sphere of an array (3D k-space).** [Geo]
- Fills: the array's FT as glowing 3D fog in k-space: flat sheets for a line (depends only on
  k_z), a stack of copies for a discrete line (reciprocal lattice of sheets), rods for a planar
  array; a thin sphere of radius 2π/λ at the origin; where it cuts the fog is the pattern,
  lifted onto the direction globe.
- Moves: frequency inflates the sphere: inside the central blob (omni), cutting sheets in rings
  (sidelobe cones), reaching the next lattice copy (grating lobe); steering shifts the
  sphere's centre.
- Proves: the far field is the FT on a sphere; a line makes rings (planes cut a sphere in
  circles); a planar array cannot tell front from back (rods cut the sphere twice
  symmetrically); same geometry as X-ray diffraction (Ewald, Bragg).

**D3. The fan of integers over frequency.** [Comb]
- Fills: a heat map: horizontal = direction u, vertical = log frequency, brightness = |AF|² of a
  fixed sparse array (4 mics at 2λ₀).
- Moves: the frequency axis rises like a curtain; the main beam is a straight vertical stripe at
  u₀; grating lobes are curves u = u₀ + m·c/(fd) fanning in from the edges, one per integer m;
  then brightness is averaged over a speech band: the fan blurs to haze, the m = 0 stripe stays
  sharp.
- Proves: only the m = 0 lobe is the same at all frequencies; broadband sound smears grating
  lobes and keeps the true beam.

**D4. Two combs and the Chinese remainder theorem.** [Comb]
- Fills: two rows of lobes: M = 3 mics at spacing N·λ/2 on top, N = 4 mics at M·λ/2 below, each
  full of grating lobes.
- Moves: the source moves, both combs slide; a third row shows their product: all lobes vanish
  except where both agree, the true direction; then positions {0,3,4,6,8,9} drop onto a line
  with difference arcs: lags 0..6, 8, 9 (7 missing).
- Proves: each array knows direction modulo its spacing; two coprime ones know it modulo the
  product (CRT), as a vernier reads finer than its marks.

**D5. The shadow on a curve (torus).** [LA]
- Fills: a 3D view (N = 3 as a real slice, or N = 2 as two phases on a torus); a(θ) for every
  direction is a bright curve on it; w one fixed glowing arrow.
- Moves: a(θ) slides along the curve; its projection onto w is a bar that traces the polar
  pattern beside it; w rotates (steering), the pattern swings.
- Proves: the pattern is the shadow of one vector on a curve of others; steering moves the
  vector, not the array; the pattern's shape is the curve's geometry.

**D6. Torus of phases and the line that winds on it.** [Comb]
- Fills: for 2 or 3 mics, the torus (cube with glued faces) of their phases; the direction
  sweep is a straight line with slope set by the mic positions.
- Moves: integer positions: the line closes (periodic, grating lobes recur); golden-ratio
  positions: it never closes and fills the torus, rarely near "all aligned".
- Proves: commensurate positions = exact grating lobes; incommensurate ones break periodicity
  (why acoustic cameras use sunflower/Fermat-spiral layouts).

**D7. Sunflower array.** [Comb]
- Fills: a disk of mics on the golden-angle spiral (rₙ ∝ √n, θₙ = n·137.5°) beside a square grid
  of the same count; each with its 2D beam pattern as a heat map.
- Moves: frequency rises; the grid sprouts four bright copies (2D grating lobes at reciprocal
  lattice points); the sunflower stays one spot in a low even haze.
- Proves: periodic placement makes grating lobes; the "most irrational" placement spreads that
  energy into a floor.

**D8. Ghosts into fog.** [Prob]
- Fills: the polar pattern (dB) of a sparse regular line, spacing 5λ.
- Moves: grating lobes stand at full height; positions jitter more and more; the ghosts sink
  and smear into an even grainy floor at −10 log₁₀N dB with a few taller grains; the main beam
  stays; a "total power" bar never changes.
- Proves: randomness trades a few full-height ghosts for a uniform fog at 1/N; power is
  conserved; the beam's width came from the aperture.

**D9. The prime array (the circle method as a beam).** [Comb]
- Fills: the beam pattern of mics at every prime up to X, |A(ψ)|/π(X) over ψ ∈ [0, 2π), prism
  glow; fractions a/q marked like a Farey sequence.
- Moves: primes added one at a time; the noise settles and lobes rise at ψ/2π = 1/2, 1/3, 2/3,
  1/5, 1/6, … with heights → |μ(q)/φ(q)| (1, 1/2, 1/4, 1/2, 1/6 …); the lobe at 1/4 never rises
  (μ(4) = 0). (Checked to 20,000: −0.999, −0.499, 0.00, −0.254, 0.499, −0.166, 0.00 for
  q = 2..8.)
- Proves: arithmetic structure in positions shows as lobes at the rationals; the primes have
  just enough structure to make q = 2, 3, 5, 6 and not q = 4. Ties to prism_primes' look.

### E. Counting pairs and factoring arrays

**E1. The pair matrix (difference triangle).** [Comb]
- Fills: an N×N grid, rows and columns = mics; cell (m,n) colored by separation m − n; equal
  separations on one diagonal.
- Moves: diagonals slide off one by one and stack as a histogram (N, N−1, …, 1: a triangle);
  the histogram "plays" into its Fourier series sin²(Nψ/2)/sin²(ψ/2) above it; then mics are
  removed: rows and columns go dark, the histogram gets gaps or not.
- Proves: the power pattern depends only on how many pairs sit at each separation (the
  co-array); the matrix is Toeplitz; with {0,1,4,6} every diagonal 1..6 has exactly one cell.

**E2. The ruler puzzle (Golomb ruler).** [Comb]
- Fills: one ruler with 7 marks (0..6), four glowing mic tokens; arcs between every pair,
  labelled by length.
- Moves: tokens hop (the viewer tries); repeated lengths flash red, missing ones show gaps in a
  row of six slots; it settles on {0,1,4,6} (lengths 1..6 each once). Then 5 mics on 10 marks:
  no perfect answer; best {0,1,4,7,9} with 3 doubled (checked: four such arrangements cover
  1..9). The arcs fade into a 13-point co-array (−6..6).
- Proves: four mics measure every separation a seven-mic row does; perfect rulers stop at four
  marks; beyond that, redundancy is forced.

**E3. Binary expansion of the beam (product of pairs).** [Comb]
- Fills: 8 mics; above them a three-level tree: pairs at spacing 1, pairs of pairs at 2, at 4
  (an FFT butterfly).
- Moves: each level's two-element pattern (a cos) is drawn; they multiply into the 8-mic
  pattern; the tree keeps growing (16, 32, … in a fixed length) and the pattern converges to
  sin x / x.
- Proves: 1 + z + … + z⁷ = (1+z)(1+z²)(1+z⁴); sin(8x)/(8 sin x) = cos x cos 2x cos 4x (checked);
  sin x / x = Π cos(x/2^k) (Euler; checked): a continuous source's pattern is an infinite
  product of two-mic patterns. Base 3 works too: (1+z+z²)(1+z³+z⁶).

**E4. The cyclotomic factor tree.** [Comb]
- Fills: 1 + z + … + z¹¹ (12 mics) at the top; its factors as branches:
  (1+z)(1+z²)(1−z+z²)(1+z+z²)(1−z²+z⁴), each a little integer-weighted array with its own
  pattern and nulls.
- Moves: the 12th roots of unity (minus 1) on the unit circle; each factor claims its roots
  (colored by order 2, 4, 6, 3, 12); the patterns multiply.
- Proves: pattern multiplication is polynomial factoring over the integers; each sub-array's
  nulls are roots of unity of a given order.

**E5. Vanishing sums with quantized phase.** [Comb]
- Fills: the 8th roots of unity as 8 pegs on a circle; k equal arrows that must each point at a
  peg.
- Moves: k = 3: all 120 multisets shown fast, each leaves a gap; k = 2 and k = 4 close; switch to
  12 pegs: k = 5 closes (pegs 0, 1, 4, 7, 8; checked).
- Proves: exact nulls with N-step phase shifters need k ∈ ℕp₁ + ℕp₂ + … over the primes dividing
  N (Lam–Leung); with 8 steps only even counts cancel.

**E6. Pascal's triangle with signs: differential mics.** [Comb]
- Fills: Pascal's triangle with alternating signs (1; 1 −1; 1 −2 1; 1 −3 3 −1), each row above
  a row of closely spaced mic dots glowing with its weight.
- Moves: a pressure wave sweeps a row; the weighted sum is a needle; rows show cos θ, cos²θ,
  cos³θ (with delays: cardioid, second-order cardioid …) and the low-frequency on-axis output
  shrinking like (kd)ⁿ.
- Proves: an n-th order differential mic is (1 − z)ⁿ, an n-fold root at z = 1; the same root
  that sharpens the pattern kills the low end like ωⁿ, so restoring it multiplies noise by ω^{−n}.

### F. The noise cloud and the bill

**F1. The cloud of directions and its ellipsoid (Γ as inertia).** [LA]
- Fills: a cloud of points, one steering vector per direction on the sphere (projected to 3 real
  axes chosen by Γ's eigenvectors), with its inertia ellipsoid; full frame, slowly rotating.
- Moves: spacing shrinks; the cloud collapses from a round ball (d = λ/2, Γ = I) to a cigar
  along (1,1,…,1) with thin wings along the dipole and quadrupole axes.
- Proves: Γ = average of aaᴴ over the sphere = the shape of noise from everywhere; entries
  sinc(k dᵢⱼ) (2 cm at 1 kHz: kd = 0.37, sinc = 0.98, nearly identical signals).

**F2. Whitening: squash the pancake into a ball.** [LA]
- Fills: F1's ellipsoid with the target a₀ as a bright arrow and the current w as a second;
  numerator and denominator as two bars at the side.
- Moves: apply Γ^{−1/2}: the ellipsoid inflates into a sphere, a₀ stretches along the thin axes;
  in the round space the best w is a₀ (matched filter); map back and w swings toward the thin
  directions. D read off: 2 mics endfire 1.0 → 4.0 as kd → 0.
- Proves: w = Γ⁻¹a₀ is a generalized eigenvector; D_max = a₀ᴴΓ⁻¹a₀; "delay-and-sum is optimal"
  is exactly "the cloud is already round".

**F3. Weight-space ellipsoid.** [Geo]
- Fills: weight space for 2 (then 3) mics; the constraint wᴴa = 1 as a line (plane); two
  families of level sets: spheres ‖w‖ (self-noise) and ellipsoids wᴴΓw (diffuse noise).
- Moves: delay-and-sum = where a sphere first touches the constraint; maximum directivity =
  where an ellipsoid first touches; shrink the spacing: the ellipsoid becomes a needle along
  (1,1), the touching point runs far away, the weights become huge with alternating signs. At
  d = λ/2 the ellipsoid is a sphere and the two answers coincide (D = N).
- Proves: D_max = aᴴΓ⁻¹a; superdirective weights blow up as spacing shrinks;
  WNG = ‖a‖² cos²∠(w, a).

**F4. The eigen-patterns (multipoles fall out).** [LA]
- Fills: three polar patterns side by side, each above its eigenvector as N bars: (1,1,1) omni,
  (−1,0,1) figure-eight, (1,−2,1) four-leaf (cos²-like); eigenvalue bars in log scale beside.
- Moves: kd decreases; eigenvalue bars fall at slopes 0, 2, 4 on a log-log ruler; the
  eigenvector bars freeze into the difference stencils.
- Proves: differential mics are not a trick, they are the eigenvectors of the noise; order of
  difference = order of multipole = power of kd; a dipole mic measures the pressure gradient
  (finite differences ≈ derivatives).

**F5. The eigenvalue staircase and its cliff.** [Comb]
- Fills: a log-scale bar chart, full width: the sorted eigenvalues of C_mn = sinc(kd(m−n)) for N
  mics on a line of length L.
- Moves: frequency (or L) turned up: a flat plateau of about 2L/λ + 1 near-unit bars, then a
  cliff, the rest dropping by orders of magnitude; a marker at index 2L/λ tracks the edge; a
  slider "ask for more directivity" walks the weights past the cliff while a noise-gain meter
  (dB) shoots up.
- Proves: there are about 2L/λ cheap independent directions (the same count as D ≈ 2L/λ and as
  the number of non-overlapping beams; Slepian's 2WT in space); superdirectivity divides by the
  tiny eigenvalues.

**F6. The bill: weights blowing up.** [LA]
- Fills: the weight vector as N bars (to scale) beside the polar pattern; a white-hiss noise
  floor as a rising grey sea below.
- Moves: kd shrinks for N = 4 endfire: the pattern stays beautiful (D 14.7 → 15.7 → 16) but |w|
  grows 5 → 40 → ~5000, alternating in sign; the grey sea (self-noise × |w|²) rises over the
  signal; WNG −14, −32, −74 dB.
- Proves: superdirectivity costs 1/eigenvalue in noise power.

**F7. The D-versus-WNG frontier (Γ + μI).** [LA]
- Fills: one curve, WNG on x, D on y; a bead on it; the matching pattern and weight bars inset.
- Moves: μ from 0 (superdirective, top-left) to ∞ (delay-and-sum, bottom-right); the bead
  slides, the pattern relaxes, the weights shrink.
- Proves: no free lunch, but a smooth menu; adding μI is "pretend the noise is a bit rounder".

**F8. The ellipse and the subtraction.** [Prob]
- Fills: the scatter plot of two mic signals (X, Y).
- Moves: diffuse noise makes a long thin ellipse along the diagonal; "subtract" projects every
  point onto the anti-diagonal and the ellipse collapses to a short segment; then self-noise is
  added, a round blob that projects at full width and now dominates.
- Proves: Var(X − Y) = 2σ²(1 − ρ): close mics cancel correlated diffuse noise and double
  uncorrelated hiss.

**F9. The diffuse sky.** [Prob]
- Fills: a listener (two mic dots) at the centre of a dark sphere of tiny twinkling incoherent
  sources, plane waves arriving from all.
- Moves: the two mic signals scroll as traces; their samples land as a scatter plot, a thin
  diagonal ellipse when the mics are close, rounding into a circle as they move apart to λ/2.
- Proves: diffuse noise is correlated between close points, and the correlation is
  sin(kd)/(kd).

**F10. The sinc of spacing (three names for one curve).** [Prob]
- Fills: one curve, sin(kd)/(kd) against d, two dots sliding apart below it.
- Moves: at d = 0 it is 1 (two elements are one); zeros at λ/2, λ, 3λ/2; the curve takes three
  labels in turn, each with its picture morphing in: average of the cross term over
  directions; correlation of diffuse noise between two mics; the push one source feels from
  the other's sound (mutual radiation resistance).
- Proves: those three are the same number.

**F11. The dimming sky.** [Prob]
- Fills: the diffuse sky of F9.
- Moves: the beam switches on; every source dims by the pattern's power in its direction except
  a patch ahead; a total-brightness meter falls to 1/D.
- Proves: the directivity index is the fraction of diffuse noise rejected, the SNR gain against
  a perfectly diffuse crowd.

### G. Beams in C^N

**G1. Orthogonal beams: the DFT fan.** [LA, Prob]
- Fills: N = 8 beams as a fan of polar lobes, each in its own hue; below, the 8×8 DFT matrix as
  small phasors. Variant [Prob]: arrows in a projected picture of C^N, the beam's steering
  vector and the others'.
- Moves: one sound sweeps round; exactly one lobe lights at its peak while every other is at a
  null; the matrix multiplies a snapshot and the 8 outputs light. [Prob variant: as N grows,
  other directions' vectors swing nearly perpendicular to the beam's, |cos|² ≈ 1/N; at λ/2, N
  special ones are exactly perpendicular.]
- Proves: at λ/2 the beams ψ_m = 2πm/N are orthogonal; listening in all of them is a unitary
  change of basis (nothing lost); an N-element array has about N independent directions, so
  D ≈ N; random high-dimensional vectors are nearly orthogonal.

**G2. Nulls as an orthogonal complement.** [LA]
- Fills: C^N cartooned as R³ (N = 3): two unwanted steering vectors as dim arrows, the plane
  they span as a glowing sheet; the target as a bright arrow.
- Moves: w is forced perpendicular to the sheet (one line left); on it pick unit gain on the
  target; the polar pattern beside shows two exact zeros.
- Proves: N mics can place N − 1 nulls, one dimension each: silence two talkers with three mics.

### H. Order, randomness and the budget

**H1. Rain on a roof.** [Prob]
- Fills: a wide disc of 200 sources, its far-field pattern as a polar curve.
- Moves: random phases: grainy, roughly round, no beam; a "temperature" knob turned to zero
  orders the phases and the beam grows out of the grain.
- Proves: big without order has no beam; ordering the phases converts size into directivity.

**H2. Speckle field.** [Prob]
- Fills: the intensity map in front of a random array or rough wall: bright and dark grains of
  size about λ/(source width).
- Moves: a listener dot walks across, its loudness meter flutters; the grains rearrange when
  the source jitters.
- Proves: off the beam, intensity is random with exponential statistics, correlation length =
  beam width.

**H3. The budget in bins / the quadratic-residue diffuser.** [Prob, Comb]
- Fills: p direction bins (diffraction orders of a periodic surface) as columns with a fixed
  amount of glowing sand [Prob]; or a wall cross-section with p = 7 wells of depths ∝ n² mod 7
  (0,1,4,2,2,4,1), repeated, and the reflected orders as spokes above it [Comb].
- Moves: a flat mirror puts all p² of the sand in one column (one bright specular spoke);
  random heights pile it in an irregular, exponential-looking skyline (uneven spokes); the
  quadratic-residue pattern (phases 2πn²/p) spreads it perfectly flat, p per column (equally
  bright spokes).
- Proves: the total is fixed (Parseval); |Σₙ e^{2πi(n²+mn)/p}| = √p for every order m
  (complete the square; checked |FFT|² = 7,7,7,7,7,7,7); a beam and a diffuser are two ends of
  one budget; the sums that make a beam can make "no beam" on purpose.

---

## 4. Ways of seeing each insight

**A direction**
- A list of N phases on N clocks; a point on an N-torus; a sampled complex exponential e^{inψ}
  (one "spatial frequency"); a column of a Vandermonde matrix. [LA]
- The tempo of a fixed rhythm across the row. [Comb]

**Path difference**
- Projection onto û (shadow); the dot product x·û; the time between a plane wavefront touching
  one element and the next; the wavefront's tilt against the array in wavelengths. [Geo]

**The beam pattern**
- A dot product / shadow; a walk of arrows. [LA, Geo, Comb, Prob]
- A polynomial in z = e^{iψ} on the unit circle whose roots are the nulls (Schelkunoff).
  [LA, Comb]
- The Fourier transform of the aperture weights (uniform → sinc beam; tapered → lower
  sidelobes, wider beam). [LA, Geo]
- The Fourier series of a histogram of pair separations; the uniform array's power pattern is
  the Fejér kernel. [Comb]
- A product of two-mic patterns, or a sum over pairs: the mic pair as the atom (already shows
  null, lobe, grating lobe and cone of confusion). [Comb]

**A null**
- Closed polygon (geometry) = root of the array polynomial (algebra) = sum of roots of unity
  (number theory) = silence (sound). [Comb, Geo]
- A direction where a(θ) is perpendicular to w; one linear condition. [LA]

**Beam width λ/L**
- A triangle with hypotenuse L and short side λ; the chain closing into a full circle;
  uncertainty (narrow in space ↔ wide in angle, the FT width relation they know: narrow pulse
  ↔ wide spectrum); half-and-half pairing; the width of the central FT blob against the
  k-sphere's radius. [Geo]

**Directivity**
- Peak over average on a globe. [Geo, Prob, Comb, LA]
- The equivalent flat-top cap; the fraction of the sky "you hear", 1/D; the probability that a
  random direction is in the beam. [Geo, Prob]
- A 1D average over Archimedes' segment (lines). [Geo, Comb, Prob]
- A Rayleigh quotient |wᴴa|²/(wᴴΓw): how well w lines up with the signal against the noise's
  ellipsoid; "how round is the cloud along w"; a weighted Cauchy–Schwarz. [LA, Geo, Comb]
- Signal-to-diffuse-noise gain. [LA, Prob]
- A count: N, 2L/λ, (n+1)², number of independent looks / beam patches on the sphere. [Comb,
  Prob]
- Monte Carlo darts; a budget redistributed (Parseval); how unequally power is spread (a beam
  is a low-entropy distribution, a diffuser maximum-entropy). [Prob]

**√N against N** [Prob, Comb]
- A random walk; variance adding (cross terms have mean zero, only the N diagonal terms
  survive); signal averaging (signal coherent, noise incoherent); a choir (incoherent power
  +10 log N dB, coherent +20 log N dB).

**Why half-wavelength spacing is special / D ≤ N**
- Cauchy–Schwarz |wᴴa₀|² ≤ ‖w‖²‖a₀‖² = N‖w‖²; N independent noises averaging down while the
  signal adds coherently; the cloud is a ball and every direction catches the same share. [LA]
- The zero of sin(kd)/(kd); the hat box making ψ sweep exactly one turn; elements that do not
  push on each other (zero mutual radiation resistance), so each radiates as if alone and total
  power is N; the DFT's orthogonal columns. [Prob, LA]
- Archimedes + Parseval + Cauchy–Schwarz in four lines. [Comb]

**Superdirectivity**
- A generalized eigenvector; whitening; multipole expansion; finite differences of high order
  (a 3rd difference of nearly equal numbers loses three digits); ill-conditioning (cond(Γ) ~
  1/(kd)^{2(N−1)}); a polynomial forced to cram all its roots into a tiny arc. [LA]
- Spectrum outside the visible window (evanescent, does not radiate); a needle ellipsoid in
  weight space. [Geo]
- The tiny difference of two big nearly equal numbers (two close mics subtracted). [Geo, LA]
- Borrowing from eigenvalues past the cliff. [Comb]
- Subtracting correlated variables; inverting a nearly singular Γ (close mics: Γ near
  all-ones); amplifying the array's own randomness (mismatch, hiss) by 1/WNG; a bet on
  correlation that loses when the correlation is broken. [Prob]

**Steering**
- Rotate w; phase-shift each clock; a time delay per element (true-time delay works at every
  frequency, phase alone does not); a shift in ψ (Fourier shift theorem). [LA]
- Slide the FT under the window. [Geo, Comb]
- Move the k-sphere's centre; a virtual source moving along the line (Mach); rotate the array
  in your mind, the shadowed length L cos θ₀ widens the beam. [Geo]
- Relabeling: z → e^{−iα}z rotates all roots together round the circle. [Comb]

**Grating lobes**
- A periodic copy sliding into the window; the k-sphere touching the next lattice sheet.
  [Geo, Comb, LA]
- Two directions with the same shadow mod λ (d sin θ and d sin θ − λ indistinguishable):
  spatial aliasing, the wagon wheel in space; aliasing in space is aliasing in time. [Geo, LA]
- Mod arithmetic: an array measures path difference mod λ as a clock measures time mod 12;
  ambiguity is the lost integer; two coprime clocks recover it (CRT). [Comb]
- Where all path differences are whole wavelengths at once, impossible without a common period
  (number theory of periods). [Prob]

**Front/back ambiguity**
- The cone of confusion; antipodal symmetry of real-weight patterns (projective plane); a
  planar array's FT rods cutting the sphere twice. [Geo]
- A line array is symmetric about its axis. [Comb]

**Reciprocity**
- G = Gᵀ; swap source and receiver, same number; the transpose of the beamformer is the
  transmitter. [LA]

**Diffuse noise rejection** [Prob]
- Dimming a sky of random sources; the average over directions read as an expectation over
  where noise comes from (the same sphere twice); coherence matrix Γ with entries
  sin(kd_mn)/(kd_mn), output noise wᴴΓw.

**Random versus regular arrays** [Prob, Comb]
- Ghosts against fog; extreme values (the tallest of M exponential grains ≈ ln M × mean);
  commensurate vs incommensurate positions on the phase torus.

**Size versus order** [Prob]
- A temperature knob on phases; speckle versus beam; a coherent laser versus a light bulb of the
  same size.

**Other images** [Comb]
- Sparse arrays as compressed rulers: you need each distance once, not each position.
- A beamformer as a drummer: delays turn one direction's rhythm into a single hit.

---

## 5. The math

### 5.1 What must be introduced (from what the viewer has)
- Wavelength, c = 343 m/s, k = 2π/λ, phase delay over a path k·Δr. [LA, Geo]
  λ = 34.3 cm at 1 kHz, 17.2 cm at 2 kHz, 10 cm at 3.43 kHz, 8.6 cm at 4 kHz, 4.3 cm at 8 kHz;
  k = 18.3 rad/m at 1 kHz. [Geo, Comb]
- Plane wave p(x, t) = e^{i(ωt − k·x)}, |k| = 2π/λ: callback to e^{iωt} from ODEs, now with space
  in the exponent; e^{ikx} is the guess in space as e^{rt} was in time. [Geo, LA]
- Far field: wavefronts look flat, extra path to mic n is n·d·cos θ; far-field distance
  2L²/λ. [LA, Geo, Comb]
- Complex amplitude of a tone at one frequency (Euler, cos ωt = (e^{iωt} + e^{−iωt})/2). [LA]
- Hermitian dot product uᴴv (conjugate the first so |v|² is real): one line beyond the real dot
  product they know. [LA]
- Expectation of a product = correlation (average over many random tones). [LA]

### 5.2 Equations and derivations (each to pair with a picture)

**Steering vector and output**
1. a(θ) = (1, e^{−iψ}, …, e^{−i(N−1)ψ}), ψ = kd cos θ (θ from the axis; kd sin θ from
   broadside: fix one convention). Path difference of element n toward û: xₙ·û, phase kxₙ·û.
   (A1, B1) [LA, Geo]
2. y = wᴴx; for a plane wave from θ, y = s·wᴴa(θ). (A2) [LA]

**Array factor**
3. AF(ψ) = Σₙ e^{inψ} = (z^N − 1)/(z − 1) = e^{i(N−1)ψ/2} sin(Nψ/2)/sin(ψ/2) (geometric-series
   callback). [LA, Geo, Comb]
4. Geometric derivation, line by line with A2: each arrow is a chord of angle ψ → all lie on a
   circle of radius R = 1/(2 sin(ψ/2)) → N arrows subtend Nψ → end-to-end chord 2R sin(Nψ/2) →
   |A| = |sin(Nψ/2)/sin(ψ/2)|. At Nψ = 2π the phasors are the N-th roots of unity and sum to 0.
   [Geo, Comb]
5. Nulls: Nψ = 2πm, m not a multiple of N. Worked: N = 8, d = λ/2 broadside: sin θ = 2/N →
   14.5° [LA]; N = 4, d = λ/2 at 1 kHz (17 cm): first null sin θ = 1/2, 30° [Comb].
6. Main-lobe width: first null at sin θ = λ/(Nd) = λ/L. [Geo, Comb]
7. First sidelobe: chain of ~1.5 turns, chord = diameter → |A|/N ≈ 2/(3π) ≈ 0.21 → about
   −13 dB (−13.5 dB large-N limit; −13.25 dB checked at N = 64; Geo quotes −13.3 dB). [Geo, Comb]
8. Continuous line: AF = L·sinc(πLu/λ), u = sin θ, first null u = λ/L. Worked: L = 1 m at 1 kHz →
   sin θ = 0.343, θ ≈ 20°; L = 20 cm at 1 kHz → λ/L = 1.7 > 1: no null, nearly omni. [Geo]
9. Piston (disk radius a): each strip weighted by its chord 2√(a² − x²) (the disk's projection
   onto the direction line); first null at ka sin θ = 3.83, sin θ = 0.61λ/a: the Airy disk
   number. [Geo]

**Random sums**
10. S = Σ e^{iφₙ}; |S|² = SS̄ = N + Σ_{m≠n} e^{i(φₘ−φₙ)}; on the beam every term is 1, |S|² = N²;
    random phases: cross terms average to 0, E|S|² = N; ratio N. Picture: the N×N grid of terms,
    diagonal lit, off-diagonal arrows spinning and averaging out. [Prob]
11. Worked: N = 100: beam 100, walk ≈ 10; power 10,000 vs 100: 20 dB. Mean |S| = √(πN)/2 ≈
    0.886√N (check); P(|S|² > xN) = e^{−x}; a direction 10× the average (10 dB above the fog)
    has probability e^{−10} ≈ 4.5 × 10⁻⁵. [Prob]
12. Array gain against uncorrelated noise: signal N, noise √N in amplitude → power SNR gain N;
    4 mics 6 dB, 8 mics 9 dB. [Comb, Prob]

**Pairs**
13. |A(ψ)|² = Σₘ Σₙ aₘaₙ* e^{i(m−n)ψ} = Σ_δ R(δ)e^{iδψ}, R(δ) = Σₙ a_{n+δ}aₙ*; uniform R(δ) =
    N − |δ| → Fejér kernel sin²(Nψ/2)/sin²(ψ/2). (E1) [Comb]

**The sphere average**
14. Archimedes: area of a zone between heights u₁, u₂ on the unit sphere = 2π(u₂ − u₁), so
    ∫I dΩ = 2π∫_{−1}^{1} I(u)du for axisymmetric patterns; also why a random direction has
    uniform cos θ. (C2) [Geo, Comb, Prob]
15. Diffuse coherence: (1/2)∫_{−1}^{1} e^{ikdu}du = sin(kd)/(kd) (an integral of an exponential,
    done in ODEs); zero at d = λ/2, λ, … Worked: 2 cm, 1 kHz: kd = 2π·1000·0.02/343 = 0.37,
    sinc = 0.98. 2D diffuse field (horizontal only): J₀(kd), first zero at d ≈ 0.38λ (check).
    [LA, Geo, Prob]

**Directivity**
16. D = 4π I_max / ∫I dΩ; axisymmetric: D = 2 I_max / ∫_{−1}^{1} I(u)du. [Geo]
17. D(w) = |wᴴa₀|²/(wᴴΓw), E[xxᴴ] = σ²Γ, Γᵢⱼ = sin(kdᵢⱼ)/(kdᵢⱼ). [LA, Geo, Comb, Prob]
    For uniform steered weights on point sources: D = N²/ΣₘΣₙ sinc(kd_mn) (broadside) [Prob];
    general line: D = |Σaₙ|²/Σ_{m,n} aₘaₙ* sinc(kd(m−n)), depends only on R(δ) [Comb].
18. D = N at λ/2:
    - [LA] Γ = I ⇒ D ≤ N by Cauchy–Schwarz, equality at w = a₀.
    - [Comb] four lines: (1) D = peak/average over the sphere; (2) area uniform in u and ψ = πu
      sweeps exactly one period at d = λ/2; (3) Parseval: average of |A|² over a period =
      Σ|aₙ|²; (4) Cauchy–Schwarz: peak ≤ NΣ|aₙ|², equality for uniform weights.
    - [Prob] cross terms average to sinc(kd) = 0.
    - Checked [Comb]: D = 4.000 (N = 4), 8.000 (N = 8); also exactly N at d = λ, 3λ/2 (any whole
      number of half-wavelengths). Not N in between: d = 0.75λ: 5.58 (N = 4); d = λ/4 broadside:
      2.16. d → 0: D → 1 [Prob]. Planar grids are not exactly N (diagonal spacings are not sinc
      zeros) (check) [Prob].
19. Endfire at λ/4: steering phase −kd per element; averaged cross term cos(kdp)sin(kdp)/(kdp) =
    sin(2kdp)/(2kdp), zero at kd = π/2: D = N in half the length, D ≈ 4L/λ vs 2L/λ broadside.
    (Checked 4.0 [Comb]; (check) [Prob].) [Geo, Comb, Prob]
20. Broadside long line: ∫sinc² ≈ λ/L → D ≈ 2L/λ; L = 1 m at 1 kHz: 5.8. Bridge N = L/(λ/2):
    "D = N at λ/2" and "D ≈ 2L/λ" are the same statement. [Geo, LA]
21. First-order patterns f(θ) = a + b cos θ: average of cos²θ over the sphere = 1/3, so
    D = (a+b)²/(a² + b²/3). Omni 1; dipole cos²θ: ∫u²du = 2/3 → 3 (4.8 dB); cardioid ((1+u)/2)²:
    ∫ = 2/3 → 3 (4.8 dB); hypercardioid ((1+3u)/4)²: ∫ = 1/2 → 4 (6.0 dB) = 1 + 3 (Cauchy–Schwarz
    with weights 1 and 3), the first-order (two-mic) maximum. n-th order: (n+1)²: 9 (9.5 dB),
    16. [Geo, Comb, Prob, LA]
22. Equivalent cap: Ω = 2π(1 − cos α) = 4π/D → cos α = 1 − 2/D. D = 2: hemisphere; 3: 70.5°; 4:
    60°; 10: 36.9°; 100: 11.5°. Supercardioid about 62°. [Geo]

**Windows and grating lobes**
23. AF periodic in u with period λ/d; visible u ∈ [−1, 1]; steering shifts by u₀ = sin θ₀;
    grating lobes at d(sin θ − sin θ₀) = mλ; none iff d < λ/(1 + |sin θ₀|); any steer: d < λ/2.
    [Geo, Comb, LA]
    Worked: d = 5 cm broadside: grating lobes enter at c/d = 6.86 kHz; to endfire need
    f < c/(2d) = 3.43 kHz [Geo]. Ear-to-ear 17.5 cm: λ/2 at 343/(2·0.175) = 980 Hz [LA]; 18 cm:
    ≈ 950 Hz, spacing = λ at ≈ 1.9 kHz (check) [Prob].
24. Steering by delay: τ = d sin θ₀/c; the line "moves" at v = d/τ; Mach sin μ = c/v. Steered
    beam width ≈ λ/(L cos θ₀). [Geo]
25. Delay quantization: one sample at 48 kHz = 7.1 mm of travel; a 2 cm pair spans 2.8 samples,
    so whole-sample delays steer to only 5 directions (sin θ = n·7.1/20, n = −2..2). [Comb]

**Optimal and superdirective weights**
26. w* = Γ⁻¹a₀ (normalized: Γ⁻¹a/(aᴴΓ⁻¹a)), D_max = a₀ᴴΓ⁻¹a₀; generalized eigenproblem
    Γw = λa₀a₀ᴴw; generalized Cauchy–Schwarz. [LA, Geo, Prob]
27. Small kd, N = 3: eigenvalues of Γ ≈ 3, (2/3)(kd)², (kd)⁴/67.5; eigenvectors (1,1,1),
    (−1,0,1), (1,−2,1) (checked at kd = 0.05). Condition number ~ 1/(kd)^{2(N−1)}. [LA]
28. Endfire limit D_max → N² (Uzkov): checked N = 2 → 3.997 at kd = 0.1; N = 3 → 8.99; N = 4 →
    15.99. Broadside at small spacing gains far less (N = 3 or 4 at kd = 0.1: 2.25). [LA]
29. White noise gain WNG = |wᴴa₀|²/(wᴴw) = ‖a‖²cos²∠(w, a) ≤ N; delay-and-sum WNG = N. [LA, Geo]
    Superdirective: N = 2, kd = 0.5 → −6.7 dB; N = 4, kd = 0.5 → −32 dB (D = 15.7); kd = 1.0 →
    −14 dB; N = 3, kd = 0.1 → −46 dB (D_max 9); N = 4 sequence |w| 5 → 40 → ~5000, WNG −14, −32,
    −74 dB. [LA]
30. Robust: w_μ = (Γ + μI)⁻¹a₀; D and WNG both monotone in μ; diagonal loading = Tikhonov =
    "assume a little self-noise". [LA, Geo, Prob]
31. Var(X − Y) = 2σ²(1 − ρ); diffuse ρ = sin(kd)/(kd) ≈ 1 − (kd)²/6; self-noise ρ = 0. [Prob]
32. Differential pair: w = (1, −e^{−ikd}) (delay d/c, subtract); output ∝ 1 −
    e^{−iω(τ + (d/c)cos θ)} ≈ iω(τ + (d/c)cos θ); τ = d/c gives the cardioid kd(1 + cos θ);
    n-th order (1 − z)ⁿ. [LA, Comb]
    Worked on-axis level vs one omni (6 dB/octave throughout):
    - 1.5 cm cardioid: 250 Hz −17 dB, 1 kHz −5 dB, 4 kHz +5 dB [LA].
    - 2 cm cardioid: 200 Hz −16.7, 500 Hz −8.8, 1 kHz −2.9 dB (checked) [Comb].
    - 2 cm dipole at 500 Hz: kd = 0.18, equalized output loses 20 log₁₀(0.18/√2) ≈ −18 dB of
      signal-to-self-noise [Geo].
    - 1 cm at 500 Hz: k ≈ 9.16 m⁻¹, kd ≈ 0.092, on-axis |1 − e^{−2ikd}| ≈ 2kd ≈ 0.18; equalizing
      raises hiss by ≈ 1/(2(kd)²) ≈ 60× in power, ≈ 18 dB (check) [Prob].
    (The three ≈ −18 dB figures at 500 Hz for 1–2 cm should be reconciled in step 9.)

**Beams, nulls, interferers**
33. DFT beams: a(ψ_m)ᴴa(ψ_l) = Nδ_ml for ψ_m = 2πm/N. [LA, Prob]
34. Nulls: w ⊥ a(θ₁), …, a(θ_{N−1}), wᴴa₀ = 1: N equations, N unknowns. [LA]
35. One loud interferer: R = Γ + σ²bbᴴ; MVDR w ∝ R⁻¹a₀ nulls b automatically (rank-one update,
    Sherman–Morrison). [LA]

**Random and designed arrays**
36. Random sparse array, L ≫ Nλ/2: beam width ≈ λ/L; mean sidelobe power 1/N (−10 log₁₀N dB);
    M ≈ 2L/λ independent sidelobe cells, tallest ≈ ln M × average (Gumbel). N = 100, L = 500λ:
    fog −20 dB, peak sidelobe near −11.6 dB (check), D still ≈ 100. [Prob]
37. Budget (Parseval): Σₘ|Sₘ|² = pΣₙ|xₙ|² = p²; mirror: one bin p²; QR diffuser: each bin p.
    [Prob, Comb]
38. Gauss sum |Σ_{n=0}^{p−1} e^{2πin²/p}| = √p for odd prime p (checked 5, 7, 11, 13, 101 [Comb];
    check sign conventions [Prob]); order m: complete the square n² + mn, same magnitude.
39. Prime exponential sums: (1/π(X))Σ_{p≤X} e^{2πiap/q} → μ(q)/φ(q) (checked). [Comb]
40. Factoring: 1+…+z⁵ = (1+z)(1+z+z²)(1−z+z²); 1+…+z⁷ = (1+z)(1+z²)(1+z⁴) (checked); Euler
    sin x/x = Π cos(x/2^k). [Comb]
41. Golomb / MRA: {0,1,4,6} differences 1..6 once each; best 5-mic {0,1,4,7,9} and {0,1,2,6,9}
    (and mirrors), 1..9 with one repeat; 6 mics reach 13; 7 mics reach 17 (checked by search).
    Coprime M = 3, N = 4: {0,3,4,6,8,9}, lags 0..6, 8, 9 (checked). [Comb]
42. Lam–Leung: vanishing sums of N-th roots of unity have k ∈ ℕp₁ + ℕp₂ + …; 8 pegs: k = 3
    impossible; 12 pegs: k = 5 (0, 1, 4, 7, 8) (checked). [Comb]

**Ears, head, near field**
43. Cone of confusion: Δt = (d/c)cos θ; free-field ears 18 cm: max 0.52 ms; Woodworth head-sphere
    (a/c)(θ + sin θ), a = 8.75 cm: up to 0.66 ms [Geo]; one whole period fits at ≈ 1.5 kHz
    [Comb]. Near-field hyperbola |PA| − |PB| = cΔt, asymptotes at cos θ = cΔt/d. [Geo]
44. Antipodal symmetry: f(û) = Σwₙe^{ikxₙ·û}; real wₙ ⇒ f(−û) = conj f(û) ⇒ |f(−û)| = |f(û)|. [Geo]
45. Far field 2L²/λ, sag L²/(8r): L = 20 cm at 2 kHz: 0.47 m [Geo]; at 4 kHz: 0.93 m [Comb].
46. Head as a rigid sphere: shadowing begins near ka = 1, f = c/(2πa) ≈ 620 Hz for a = 8.75 cm.
    [Geo]
47. Uncertainty: aperture × beamwidth ≳ λ; superdirectivity cheats it only by spending energy
    in invisible space (outside the window). [LA, Geo]

### 5.3 Results they already know, written beside the new ones
- Geometric series (array factor). [LA, Geo, Comb]
- Roots of unity summing to zero (a null); DFT / roots of unity from the Fourier course. [Geo,
  Comb, LA]
- Cauchy–Schwarz (D ≤ N). [LA, Comb]
- Rayleigh quotient / largest eigenvalue of a symmetric matrix; ellipsoids from linear algebra
  (D_max). [LA, Geo]
- Change of basis by a unitary matrix (DFT beams). [LA]
- Toeplitz matrices (pair matrix, Γ). [Comb]
- FT of a box is a sinc (aperture → beam); narrow pulse ↔ wide spectrum (beam width). [LA, Geo]
- Parseval (D = N, the budget). [Comb, Prob]
- Fejér kernel (uniform array's power pattern). [Comb]
- Finite differences approximate derivatives (dipole = gradient). [LA]
- Ill-conditioned linear systems: small eigenvalues amplify errors ↔ superdirective noise. [LA]
- Sampling and aliasing ↔ grating lobes. [LA]
- e^{rt} guess in ODEs ↔ e^{ikx} in space; ∫e^{iωt} over a full period = 0 (cross terms vanish).
  [LA, Geo, Prob]
- Signal averaging (SNR × N after N repeats); variance of a sum of independent variables. [Prob]

---

## 6. Cases to test it on

**The pair (smallest array where everything happens)**
1. Two elements at d = λ/2, λ, 2λ, 0.1λ: count the lobes on the globe. [Geo]
2. Two mics broadside vs endfire, kd from π down to 0.1: D 2 → 1 broadside, 2 → 4 endfire. [LA]
3. Two ears / two mics: one null where the arrows point opposite; grating repeats when d > λ/2;
   the ears at ~1.5 kHz. [Comb]
4. First-order patterns: omni (1), figure-8 (3), cardioid (3), hypercardioid (4); their hiss at
   1, 2, 5 cm from 250 Hz to 4 kHz [Prob]. As caps: 70.5°, about 62° (supercardioid), 60°,
   70.5°; the figure-8 and the cardioid tie at D = 3 with different shapes [Geo].

**Small arrays**
5. Three mics: the first quadrupole (D_max 9; WNG −46 dB at kd = 0.1): the next eigenvalue and
   its steeper price. [LA]
6. N = 4, d = λ/2: first null at 30°, D = 4; chain closes into a square, a doubled segment
   (m = 2), a square the other way (m = 3). [Comb]
7. N = 5: nulls are the pentagon and the pentagram {5/2}. [Comb]
8. N = 6 vs N = 7: composite vs prime; for 6 the m = 2, 3, 4 nulls trace a triangle twice, a
   segment three times, a triangle twice; for prime 7 every null is a full star {7/m}; the
   composite array factors into smaller arrays, 1 + … + z⁶ is irreducible. [Comb]
9. Binomial array (1,2,1), (1,3,3,1): no sidelobes, all nulls piled at z = −1, wider beam; vs
   Pascal with signs (1,−2,1): differential, superdirective. [Comb]

**Lines at and away from λ/2**
10. Ladder N = 2, 4, 16, 100, 256 at λ/2: D = N each time. [Prob]
11. Eight mics at λ/2: clean beams, Γ = I, D = 8 (9 dB), the DFT fan. [LA]
12. Line of 8 at λ/2 steered 0°, 30°, 60°, 90°: the band becomes a cone that tightens into a
    pencil; the beam widens as cos θ₀ falls until endfire, where it narrows again (half the
    lobe) [Geo]. Average power stays N while the beam reshapes; D changes little (check how
    much at endfire with λ/2 spacing: a grating lobe appears at the back) [Prob].
13. Eight mics at λ (kd = 2π): grating lobes, the visible window laps twice [LA]; grating lobes
    at ±90° under broadside steering, D still exactly N [Comb]; the same line at 2× frequency:
    grating lobes, at 0.5×: the band fattens [Geo].
14. Spacing sweep at fixed N: d → 0 (D → 1, no beam); λ/2 (D = N); 5λ regular (grating lobes,
    D ≈ N); 5λ random (fog, D ≈ N). [Prob]
15. Endfire at λ/4: D = N in half the length. [Prob, Comb, Geo]
16. Same array across frequency: one physical array is superdirective at 250 Hz, ideal around
    λ/2, aliased at 4 kHz; Γ(kd) deforms with frequency [LA]. Headband array 20 cm across vs
    earcup pair 2 cm front-to-back at 300 Hz, 1 kHz, 4 kHz, and what each costs in noise [Geo].

**Nulls, interferers, robustness**
17. Two talkers + one target, three mics: null-steer both voices (G2). [LA]
18. A coherent interferer vs diffuse noise: MVDR nulls it automatically. [LA]
19. A crowd with one talker ahead: SNR before and after, D = 3 vs 4 vs 16. [Prob]
20. Mismatch: mics with 0.5 dB gain error; the superdirective pattern collapses toward omni
    while delay-and-sum barely moves (robustness = small |w|). [LA]

**The head**
21. Two ears on a sphere head: a voice in front vs exactly behind (same ITD); a voice at ear
    level vs one above on the same cone. [Geo]
22. The head as array: two ears 17.5 cm apart with a sphere between; steering vectors are no
    longer pure phases (level differences grow with frequency); same algebra, a measured
    a(θ, f). [LA]
23. Ears ≈ 18 cm, max ITD ≈ 0.66 ms → a whole period fits at ≈ 1.5 kHz [Comb]; λ/2 = 18 cm at
    ≈ 950 Hz: below it the pair is "small" and needs superdirective weights; above ≈ 1.9 kHz
    (spacing λ) grating-lobe ambiguity (check) [Prob].

**Sources, planes, rings**
24. A loudspeaker disk of radius 5 cm at 500 Hz, 3 kHz, 10 kHz: ka = 0.46, 2.7, 9.2: omni,
    mildly beaming, a narrow beam with rings [Geo]; a cone breaking up at high frequency:
    partly random phases, the beam fills with fog [Prob].
25. A square planar array: FT rods cut the sphere; front/back mirror; a rigid back (baffle)
    removes the mirror. [Geo]
26. A circular ring of mics (smart speakers): its FT is a Bessel ring; steerable in azimuth with
    no change of shape. [Geo]
27. Square grid vs sunflower in 2D. [Comb]
28. Radio interferometer (two dishes): fringes on the sky are exactly the cones of confusion of a
    two-mic pair, at 10⁶ times the scale. [Geo]

**Arithmetic arrays**
29. Same 4 mics at {0,1,2,3} (filled) vs {0,1,4,6} (Golomb): narrower main lobe, higher
    sidelobes, every separation once. [Comb]
30. Homometric pair {0,1,4,10,12,17} vs {0,1,8,11,13,17}: identical |AF|² in every direction,
    different phase patterns. [Comb]
31. Prime-position array. [Comb]
32. 8-step vs 12-step phase shifters (Lam–Leung). [Comb]

**Random and diffuse**
33. Random-phase big surface (rain): no beam. [Prob]
34. QR diffuser, p = 7 and 17: flat in all orders, the opposite of a beam. [Prob, Comb]
35. 2D diffuse field (sound only in a horizontal plane): coherence J₀(kd), first zero near 0.38λ
    (check); a connection, not a detour. [Prob]

---

## 7. Connections

### Mathematics
- Rayleigh quotients, generalized eigenproblems, whitening (Mahalanobis distance; matched
  filter in colored noise). [LA, Geo, Comb]
- Cauchy–Schwarz; Parseval; Toeplitz matrices; Fejér kernel. [LA, Comb, Prob]
- Vandermonde matrices and polynomial interpolation; roots on the unit circle as nulls;
  roots of unity, cyclotomic polynomials, star polygons {N/m}. [LA, Comb, Geo]
- Fourier duality aperture ↔ pattern; uncertainty principle (narrow in x ↔ wide in k; aperture ×
  beamwidth ≳ λ). [LA, Geo]
- Prolate spheroidal sequences (Slepian–Landau–Pollak): the best-concentrated beams are
  eigenvectors of a sinc matrix (check how far the analogy goes before saying it [LA]); about
  2WT degrees of freedom, here 2L/λ [Comb]. [LA, Comb]
- Condition number, ill-posed inverse problems; diagonal loading = Tikhonov regularization
  (ridge regression). [LA]
- PCA / Karhunen–Loève: Γ's eigenvectors are the principal components of diffuse noise. [LA]
- Spherical harmonics / multipoles (ambisonics as the continuous version of the multipole
  eigenvectors; the dipole lobe is a p-orbital, |Y₁₀|² ∝ cos²θ; dimensions 2l + 1; sum of odd
  numbers = square). [LA, Geo, Comb]
- MUSIC / subspace methods: direction finding as "which a(θ) is perpendicular to the noise
  subspace". [LA]
- Archimedes' hat-box theorem (uniform projection of the sphere onto an axis; uniform cos θ of a
  random direction). [Geo, Comb, Prob]
- Ewald sphere and reciprocal lattice: grating lobes = Bragg peaks. [Geo]
- Projective plane: real-weight patterns live on RP². [Geo]
- Conics: hyperbolas of constant distance difference (foci = mics), asymptotic cones; the
  limaçon and cardioid as plane curves (a cardioid is the envelope of circles through a fixed
  point centred on a circle). [Geo]
- Golomb rulers, Sidon sets, difference sets (Singer's {0,1,3} mod 7, the Fano plane),
  minimum-redundancy arrays, the turnpike problem and homometric sets. [Comb]
- Chinese remainder theorem, vernier scales. [Comb]
- Gauss sums, quadratic residues (Schroeder's "Number Theory in Science and Communication").
  [Comb, Prob]
- Exponential sums over primes, Möbius and Euler φ, the Hardy–Littlewood circle method. [Comb]
- Equidistribution, the golden angle, Kronecker's theorem on the torus; Weyl. [Comb, Prob]
- Viète/Euler product sin x/x = Π cos(x/2^k); radix-2 FFT butterflies. [Comb]
- Lam–Leung theorem on vanishing sums of roots of unity. [Comb]
- Random walks and the central limit theorem; Rayleigh distribution and exponential intensity;
  extreme values (Gumbel). [Prob]
- Near-orthogonality of random vectors in high dimension (Johnson–Lindenstrauss); the DFT
  matrix's orthogonal columns. [Prob, LA]
- Bessel J₀ for the 2D diffuse case; Bessel ring of a circular array. [Prob, Geo]
- Compressed sensing's random measurements. [Prob]

### History [Prob]
- Rayleigh 1880, "On the resultant of a large number of vibrations of the same pitch and of
  arbitrary phase"; Pearson's 1905 letter "The problem of the random walk" in Nature and
  Rayleigh's reply that he had solved it for sound (check wording); Einstein's Brownian motion
  the same year.

### Physical world
- Hearing aids: two mics ~1 cm apart per device, first-order differential, D ≈ 4 max; a few dB
  in practice in real cafés (check). [LA, Comb, Prob]
- Phased-array radar, sonar and 5G beams (DFT/Butler beams); random and thinned radar arrays;
  digital phase shifters with 2^b steps; sample-quantized delays. [LA, Geo, Comb, Prob]
- Telescopes, radio interferometers and aperture synthesis (VLA, SKA, Ryle; Earth rotation
  sweeping baselines through k-space; each baseline is one difference, filling the co-array);
  sparse irregular layouts. [LA, Geo, Comb, Prob]
- Optics: diffraction gratings (orders = grating lobes; resolving power = order × lines), the
  Airy disk, the single slit = a line source; Fresnel zone plates (rings at √n), acoustic
  lenses. [Geo, Comb]
- X-ray crystallography: Bragg peaks at integer Miller indices (3D grating lobes); the
  Patterson map is the crystal's co-array; the phase problem is the homometric problem.
  [Comb, Geo]
- Loudspeaker line arrays at concerts (big L → narrow vertical beam). [LA]
- Ultrasound imaging: delay-and-sum at every pixel; laser and ultrasound speckle. [LA, Prob]
- Sonic booms, Mach cones and boat wakes (steering as a moving virtual source). [Geo]
- Animal hearing: owls' asymmetric ears (tilted confusion cones read elevation); bats' noseleaf
  and ears as apertures; the human pinna breaking the cone. [LA, Geo]
- Human hearing: duplex theory (timing below ~1.5 kHz, level above); cone of confusion. [Comb,
  Geo]
- GPS and LORAN: positions from time differences = hyperbolas/hyperboloids. [Geo]
- The acoustic bright spot behind a rigid sphere (Poisson/Arago spot). [Geo]
- Reciprocity: a megaphone is also an ear trumpet. [LA]
- Acoustic cameras with sunflower / Fermat-spiral mic layouts. [Comb, Prob]
- Quadratic-residue (Schroeder) diffusers in studios and concert halls. [Comb, Prob]
- Picket fences and the Chichen Itza staircase chirp (echo combs at integer spacing). [Comb]
- Rayleigh fading in mobile phones: multipath is a random phasor sum; two antennas λ/2 apart
  fade independently (antenna diversity). [Prob]
- Statistical room acoustics: above the Schroeder frequency room pressure is Rayleigh
  distributed; diffuse-field sinc coherence measured by Cook et al. 1955 (check). [Prob]
- Everyday: a choir; crowd noise; one voice lost in a stadium but a chant heard; spaced-pair
  stereo recording sounds wide because spaced omnis hear diffuse reverberation uncorrelated.
  [Prob]
- Signals course: stacking or averaging repeated measurements; noise adds in power, signals in
  amplitude. [Prob]

---

## 8. Things to hear

1. **Steering by ear:** a ring of talkers or instruments around the listener; a steered beam
   sweeps round and each comes forward in turn while the others recede (real binaural
   rendering). [LA, Geo]
2. **Placing a null:** two talkers on; a null is placed; one vanishes mid-word. [LA]
3. **Walking through the nulls:** a tone through 4 sources while a listener walks round them, the
   tone vanishing at the square/star moments as the chain closes [Comb]; two speakers, a
   simulated walk across the room passing the hyperbolic silent lines, the rhythm of nulls
   faster nearer the speakers' axis [Geo].
4. **The grating-lobe ghost:** at high frequency a voice from 30° is heard in the beam aimed at
   −40° [LA] or comes through as clearly as the target [Comb]; a frequency sweep through a
   5 cm array aimed forward with a talker at the side: rejected, then at ~6.9 kHz the "ghost"
   leaks back in [Geo]; widen the band and the impostor is muffled while the target stays clear
   [Comb].
5. **The hiss bill:** the same voice through delay-and-sum and through superdirective weights:
   the café drops but a steady hiss rises; turn μ and hear the trade [LA]. A close pair (1–2 cm)
   equalized flat: thin quiet bass, then hiss rising as frequency falls, 6 dB per octave,
   dominating below a few hundred hertz [LA, Geo, Prob]; first order, then second order:
   noise × ω^{−n} [Comb].
6. **The café test:** babble all round plus one talker ahead: omni, cardioid (≈ 4.8 dB less
   babble in a perfectly diffuse field), hypercardioid (6 dB), a 16-element beam (12 dB); the
   talker stays put while the room quietens. [Geo, Prob]
7. **Eigen-listening:** a café recording through each eigen-beamformer of a close 3-mic array:
   monopole full and loud, dipole thin, quadrupole quiet and bass-less; you hear the eigenvalues
   fall (EQ'd to hear the shape, then without EQ to hear the level). [LA]
8. **The DFT fan as eight channels:** each beam output as a channel, panned around the listener:
   the array "decodes" the room into directions. [LA]
9. **The cone of confusion:** a binaural source with only an ITD (no head filtering) moved from
   front to back along its cone: the sound does not change at all; add a pinna filter (HRTF) and
   front and back differ. [Geo]
10. **A Mach-like sweep:** delays scanned from broadside to endfire make a source "fly" from in
    front to the side. [Geo]
11. **The rhythm of a clap** across a row of mics: one hit at broadside; off-axis the Golomb
    rhythm x x . . x . x; delay-and-sum collapses it to one hit again. [Comb]
12. **Comb pitch:** noise through a row of equally spaced sources, heard off-axis, has a pitch at
    c/(d sin θ) and its harmonics (the integers m), rising toward broadside; the staircase-chirp
    echo. [Comb]
13. **N against √N:** 1, 4, 16, 64 voices summed with random phase (+6 dB per ×4), then made
    coherent and heard on the beam (+12 dB per ×4) [Prob]; 1, 4, 16 mics each with its own hiss:
    voice ×N, hiss ×√N, 3 dB more per doubling (6 dB at 4, 12 dB at 16) [Comb].
14. **Signal averaging:** a faint click in noise averaged over 1, 4, 16, 64 repeats, emerging by
    6 dB per step. [Prob]
15. **Walking through speckle:** a steady tone from 16 speakers with scrambled phases, heard by a
    listener moving sideways: loudness swells and drops irregularly; on the beam steady and loud.
    [Prob]
16. **Off-beam colour:** pink noise from a sparse random array: a clean flat "shh" on the beam,
    rough and phasey off it (each frequency takes its own random walk). [Prob]
17. **Coherence as width:** two mics in a diffuse field fed to headphones, sliding apart from 0
    to a few wavelengths: the sound moves from the middle of the head (correlated) to around it
    (decorrelated). The ear hears sin(kd)/(kd) as width. [Prob]
18. **The darts:** each random direction sounds as a short tone at that direction's loudness:
    mostly quiet ticks of random loudness, one loud ping when a dart hits the beam. [Prob]
19. **The diffuser:** a clap off a flat wall (one bright slap) vs a QRD (a soft even spray). [Comb]
20. **Primes:** a rhythm of clicks at prime times; its tone-sweep response with a dip at 1/4 (no
    lobe) and swells at 1/2, 1/3 (speculative; mark as an experiment). [Comb]

---

## 9. Transitions (no hard cuts)

**Phasors to patterns**
1. The N clock faces of A1 lift off and lay head to tail: A2. [LA]
2. The straight chain at ψ = 0 *is* the main beam; the chain's length traced as θ sweeps unrolls
   into the polar pattern / array-factor curve. [LA, Comb]
3. The polar pattern folds into the shadow-on-a-curve picture (D5). [LA]
4. The straight chain crumples into a random walk as the needle turns; its tip leaves a dot, and
   the dots of many walks build the cloud (A6). [Prob]
5. The cloud's radii fall into a histogram that flattens into an exponential, whose mean line
   becomes the sidelobe floor on a polar pattern. [Prob]
6. The closing polygon's vertices are roots of unity on a circle, and that circle becomes (a) the
   visible circle |k| = 2π/λ of k-space [Geo]; the same circle as the DFT's roots of unity
   (G1) [LA]; (b) the roots of the array polynomial and its cyclotomic tree (E4) [Comb].
7. A random walk's phases are replaced by n² phases and the walk tightens into a curlicue (A7);
   the curlicue's quadratic phases become the diffuser's well depths (H3). [Prob, Comb]

**Sphere, segment, window**
8. The globe's equatorial band slides into Archimedes' cylinder, unrolls to [−1, 1], and the
   segment becomes the window over the 1D FT (D1) [Geo]; or the segment winds onto the phase
   wheel and the wheel's spinning arrow becomes a point on the sinc-of-spacing curve (F10)
   [Prob].
9. The 1D window spun about its axis becomes the 3D k-sphere (D2), whose cut reads as rings on
   the direction globe (C1). [Geo]
10. The sphere the darts land on becomes the diffuse sky round the listener: the same sphere,
    first "directions to average over", then "directions noise comes from". [Prob]
11. D1's comb plotted for every frequency rises into the fan of D3; two fans of different spacing
    overlay into D4. [Comb]

**Wavefronts and cones**
12. A wavefront's sag flattening as the source recedes → the flat front sweeping across the array
    (the far field starts) → path difference as shadow (B1). [Geo]
13. Huygens wavelets tilting a front → a Mach cone round a moving dot → the cone, seen round the
    array axis, is the cone of constant path difference (C6). [Geo]
14. One pair's cones of confusion → a second pair's → circles crossing on the globe → mics on a
    headband (ending). [Geo]

**Counting**
15. A8's rhythm timelines rotate 90° and become E2's ruler; the gaps of the rhythm are the arcs.
    [Comb]
16. E2's arcs fold down into E1's histogram; its Fourier series grows into the power pattern,
    which stretches onto D1's number line. [Comb]
17. E3's tree of pairs, made infinitely fine, smooths into the continuous piston pattern;
    squeezing the piston below λ/2 leads to F5's staircase (no more cheap beams). [Comb]
18. C10's square of tiles: its side becomes the number of mics in Uzkov's N². [Comb]

**Noise cloud and bill**
19. D5's torus curve is sampled at every direction on the sphere; the samples become F1's cloud.
    [LA]
20. F1's cloud is squashed into a ball (F2); the axes of the squashing become F4's bar stencils.
    [LA]
21. F4's dipole and monopole patterns slide together into C11's single polar plot. [LA]
22. C11's hypercardioid tightens as N grows; its weight bars grow (F6); the noise sea rises. [LA]
23. F6's bead-on-a-knob becomes the frontier curve F7. [LA]
24. The weight-space needle (F3): its long axis is Γ's tiny-eigenvalue eigenvector; back in
    k-space it is the spectrum outside the visible sphere (D2): one cost seen from two spaces.
    [Geo]
25. Back at λ/2, F1's ball is cut by N orthogonal axes, each lighting up as a lobe of the DFT fan
    (G1). [LA]
26. F8's scatter ellipse is projected onto the anti-diagonal; the leftover blob is the hiss; the
    hiss grows into the "price" curve versus frequency. [Prob]

**Order and chance**
27. Grating-lobe ghosts melt into fog as positions jitter (D8); the fog grains become speckle
    grains in the field map (H2). [Prob]
28. A random-phase disc cools (phases ordered) and the grain gathers into a beam (H1). [Prob]

---

## 10. Endings

1. **The ledger reassembled**, in one of three readings:
   - [LA] a(θ) → wᴴa → D = |wᴴa₀|²/(wᴴΓw) → Γ = I ⇒ D ≤ N → Γ⁻¹a₀ → N² and its bill 1/λ_min.
     "Directivity is how well one vector can lean on the thin directions of the world's noise."
   - [Prob] N against √N → D = peak/average → D = N at λ/2 → directivity index = diffuse noise
     rejected → Var(X − Y) = 2σ²(1 − ρ), the price.
   - [Comb] the ledger of integers: N (D at λ/2), 2L/λ (D of a line, number of beams), 3 and 4
     (cardioid, hypercardioid), (n+1)² (n-th order), m (grating-lobe index), N-th roots of
     unity (nulls), {0,1,4,6} (four mics, six distances).
2. **The round ball returns:** the café's noise cloud whitened into a sphere, the target arrow
   glowing: "every beamformer is a matched filter, once you look at the noise the right way".
   [LA]
3. **The headband**, three versions: the array drawn on a head as frequency sweeps, the cloud
   morphing from pancake (low f, superdirective, hissy) through ball (≈ 1 kHz) to aliased (high
   f), the weights changing, the voice from the front staying [LA]; mic pairs lighting one after
   another, each drawing its circle on a globe round the head, the circles converging on one
   bright point, the chosen voice coming forward in the sound [Geo]; the chain for the headphone
   array closing into the null that removes the noise behind [Comb].
4. **Reciprocity close:** the same beam run backward, the listening array becoming a speaker
   array throwing sound to the same spot. Transpose. [LA]
5. **The staircase / the cliff:** eigenvalues 1, (kd)², (kd)⁴, … on a log axis, each step a new
   mic order and one more 6 dB/octave of hiss: "each new direction you lean on is one more
   derivative of the air" [LA]; the staircase with 2L/λ bright bars: "there are only so many
   directions a small thing can tell apart; past that, you pay in noise" [Comb].
6. **Nested caps:** the direction globe in the centre, the ledger right: caps for omni (whole
   sky), cardioid (70.5°), hypercardioid (60°), a 1 m line at 1 kHz (49°), with cos α = 1 − 2/D.
   [Geo]
7. **The k-sphere showcase:** the sphere inflating slowly through the FT fog as frequency
   sweeps up, rings appearing, the first grating lobe arriving, silently, music forward. [Geo]
8. **Back to the opening two speakers:** the hyperbolic silences, now named (cones of constant
   path difference); the viewer predicts where a third speaker's lines would go. [Geo]
9. **The projective fold reversed:** a delay is added and the globe "unfolds" into a cardioid,
   front and back finally different: "to tell ahead from behind, you need time." [Geo]
10. **The puzzle returns:** "four mics, seven marks", now answered, and why five can't be
    perfect. [Comb]
11. **The opposite / the budget:** after making sound pick a direction, the same sums make a wall
    that refuses to [Comb]; the curlicue and the beam side by side, two ways to spend one budget,
    all in one direction or evenly in all [Prob].
12. **The prime array coda:** a beautiful pattern showing the method can *see* arithmetic, in the
    prism look. [Comb]
13. **The sixteen shouters again:** in the beam 16× the amplitude (256 in power); in a typical
    direction about 4× (16 in power), the same as sixteen people not coordinating. Only the beam
    is special. [Prob]
14. **The dimming sky:** the listener's beam switches on and the whole sky of noise fades except
    one patch; a counter reads 1/D left. [Prob]
15. **"In one direction, N strangers agree":** the chain straightens one last time, every other
    direction's walk staying crumpled round it. [Prob]
16. **Rayleigh 1880:** the random walk was invented to answer a question about sound, and the
    video has just answered it again. [Prob]

---

## The 6 strongest ideas from this group

1. **The chain that closes into polygons and stars (A2, with A4's random walk)** [LA, Geo, Comb,
   Prob]: all four lenses arrived at it independently; one moving picture derives the array
   factor with no algebra (ratio of two chords), shows nulls as roots of unity, sidelobes,
   grating lobes and steering, and crumpling it into a random walk gives N against √N.
2. **D = N exactly at λ/2 through Archimedes' hat box (C2, F10)** [Geo, Comb, Prob, LA]: the
   sphere unrolls to a segment, the segment wraps once round the phase wheel, the cross term
   averages to sin(kd)/(kd) = 0. It turns the definition of directivity into a 1D integral the
   viewer did in ODEs, and the same sinc is also the diffuse-noise correlation.
3. **The noise cloud and whitening (F1, F2, F3)** [LA, Geo]: directivity as a Rayleigh quotient
   in exactly the linear algebra the viewer just learned. λ/2 is "the cloud is round" (Γ = I,
   delay-and-sum optimal by Cauchy–Schwarz), and closer spacing flattens it, so w = Γ⁻¹a₀
   leans on the thin directions. This is the design recipe the headphones need.
4. **Differential mics are the eigenvectors of the noise (F4, E6, C10, C11)** [LA, Comb, Geo]:
   (1,1,1), (−1,0,1), (1,−2,1) fall out as monopole, dipole and quadrupole, with eigenvalues
   1, (kd)², (kd)⁴. The cardioid and hypercardioid are a slider in that eigen-space, and the
   best directivities 1, 4, 9 are odd numbers stacking into squares. One surprising line ties
   a cardioid to linear algebra and to integers.
5. **The bill: Var(X − Y) = 2σ²(1 − ρ) and weights blowing up (F8, F6, F7, F5)** [Prob, LA,
   Comb]: the two-mic scatter-ellipse collapse makes superdirectivity's cost obvious in one
   picture. It scales up to |w| ~ 1/eigenvalue, the eigenvalue cliff at 2L/λ, and the μ knob
   that is the practical trade-off for a small headset.
6. **The visible window over the comb of lobes / the Ewald sphere (D1, D2)** [Geo, Comb, LA]:
   one window explains steering (slide), grating lobes (integers entering), the λ/2 rule,
   spatial aliasing as sampling, and superdirectivity as spectrum hidden outside the window.
   The 3D Ewald version is also a showcase picture.
