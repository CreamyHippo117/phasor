# Round 1: Archivist

Lens: how directivity was first pictured, and the older constructions that were forgotten.
These are a quarry of pictures and ideas, not a history lesson. Anything historical I am
not sure of is marked **(unverified)**. Numbers use c = 343 m/s.

---

## 1. Opening questions

1. You hear someone talking round a corner but cannot see them. Light and sound both are
   waves; why does one turn the corner and the other not? (Wavelength against the size of the
   doorway: speech at 200 Hz is 1.7 m long, light is half a micron.)
2. On the marsh at Dungeness there is a curved concrete wall about 60 m long, built to hear
   aeroplanes before you could see them **(length ~200 ft, built c. 1930: unverified)**. Why
   does it have to be so enormous, when a shaving mirror focuses light perfectly well?
3. Old photographs show soldiers sitting under giant twin horns, a stethoscope tube in each
   ear ("war tubas"). Why are the horns set metres apart? What were they making bigger?
4. Close your eyes: you know a sound is on your left. Your ears are only ~18 cm apart. How
   much later does the far ear hear it, and how can a brain use a gap that small?
5. Sometimes you cannot tell if a sound is in front of you or behind. Why exactly those two,
   and never left from right?
6. A Victorian ear trumpet and a ship's speaking trumpet are the same shape. Is a hearing
   horn just a megaphone played backwards?
7. Two loudspeakers play the same steady tone. Walk across the room: loud, quiet, loud. Where
   are the quiet places, and what shape do they make on the floor?
8. Why does a tweeter sound dull when you stand off to the side, while the woofer next to it
   sounds the same everywhere?
9. In 1905 Braun pointed a radio beam with three fixed masts and no moving parts
   **(three masts in a triangle: unverified detail)**. How do you steer something that does
   not move?
10. Huygens said every point of a wave is a new little source radiating in all directions.
    If every piece radiates everywhere, where does a beam come from?
11. A theorem from 1946 says a cluster of N tiny microphones, as close together as you like,
    can be N² times more directional than one. Why is your phone not a perfect spy mic?
12. Old radio direction-finders and sound locators hunted for the *silence*, not the
    loudest point. Why would a null tell you a direction better than a peak?
13. A fly the size of a grain of rice (Ormia) locates a cricket's chirp with ears half a
    millimetre apart **(unverified numbers)**. How is that possible, if size is what makes
    a beam?

---

## 2. Destinations

1. **(Obvious)** Big compared with the wavelength means a beam; small means everywhere. The
   beam is about λ/L radians wide, and the viewer can compute it: speech from a mouth spreads
   everywhere, an 8 kHz hiss from a 30 cm speaker does not.
2. Direction is phase bookkeeping. The far-field loudness in a direction is the length of a
   chain of arrows, one per piece of the source; the beam is where the chain stays straight
   and the nulls are where it closes into a polygon. Huygens, Young, Fresnel, Rayleigh, Braun
   and a modern beamformer are all drawing the same chain.
3. Steering is only delay. Add a delay that grows along the array and the straight-chain
   direction turns; nothing moves. (Braun's masts, Mason's submarine compensator, a phased
   radar, a hearing aid.)
4. Transmit and receive are the same pattern (reciprocity): the megaphone reversed is the ear
   trumpet; a speaker array's beam is a microphone array's listening beam. So everything
   about beaming sound out is a recipe for hearing one direction.
5. Directivity is a budget: peak over average on the sphere. Squeeze the pattern in one place
   and it must come out somewhere else or drop overall; the whole sky is 41 253 square
   degrees and D ≈ 41 253 / (beam width × beam height in degrees).
6. The size limit is soft, and the price is noise: you can force a tiny array to beam
   (Uzkov), by crowding all of Schelkunoff's zeros into the small arc of directions that are
   real, but the signal shrinks like (kd)ⁿ while microphone hiss does not. Superdirectivity is
   real and almost always too expensive.
7. Your head is a two-element array with a baffle in the middle: Rayleigh's duplex theory is
   Young's two slits at low frequency (time difference) and Rayleigh's piston shadow at high
   frequency (level difference). The handover sits near ka ≈ 1, about 600-800 Hz, and the
   viewer can compute it.
8. The cone of confusion is Young's interference fringe, spun around the line through the
   ears: every hyperbola of equal path difference becomes a cone in 3D, and two ears alone
   cannot tell points on one cone apart.
9. Nulls are sharp, peaks are blunt (the pattern is flat at its top and V-shaped at a zero),
   so locating and rejecting by nulls, and comparing two channels (sum and difference), is
   more precise than pointing a beam. The war tubas, radio loop finders, radar monopulse and
   your brain all compare two.

---

## 3. Central pictures

Each: how it fills the frame / how it moves / what it proves.

### P1. Huygens' wavefront through openings of growing width
- Frame: a plane wave enters from the left as glowing parallel lines; a black wall across the
  middle has one opening. On the far side each point of the opening sprouts a faint circular
  wavelet; their envelope is the outgoing front, drawn bright.
- Moves: the opening widens slowly from λ/4 to 10λ. Small: the front is a half-circle (sound
  everywhere). Wide: the front stays flat in the middle and only frays at the edges, and a
  beam walks out.
- Proves: the same rule (every point re-radiates everywhere) makes both the everywhere-wave
  and the beam; only the width in wavelengths decides. Beam spread ≈ λ/width can be read off
  as the angle of the fraying edges.

### P2. Fresnel's vibration curve: the chain of arrows
- Frame: left two thirds, the source (a line of glowing points) and a far observer direction
  as a ray rotating around it. Right third, on the same black: a head-to-tail chain of small
  arrows, one per point, each turned by the extra path to the observer.
- Moves: the observer ray sweeps from straight ahead to the side. The chain starts straight
  (all arrows aligned: loud), curls into an arc, closes into a full circle (silence, the first
  null), opens again into a smaller loop (first sidelobe), closes again.
- Proves: loudness in a direction is the length from the chain's tail to its head; a null is
  exactly a closed chain, which happens when the edge-to-edge path difference is one whole
  wavelength: sin θ = λ/L. (Cornu's spiral is the near-field cousin, **Cornu 1874:
  unverified date**.)

### P3. Young's two sources and the hyperbolas
- Frame: two point sources on the left-center, ripple rings filling the whole frame,
  coloured by phase on a soft wheel; the quiet lines show as dark fans.
- Moves: the spacing d grows from λ/2 to 4λ and the dark fans multiply; then the whole
  picture rotates in 3D around the line through the two sources, so each dark hyperbola
  sweeps out a dark cone (hyperboloid, a cone far away).
- Proves: points of equal path difference lie on hyperbolas, far away on straight lines at
  sin θ = mλ/d; in 3D on cones. Put a head between the two "sources" (now two ears) and those
  cones are the cones of confusion.

### P4. Rayleigh's piston in a wall, swept in frequency
- Frame: a disc set flush in an infinite black wall, seen at an angle; in front of it a
  glowing 3D polar balloon of loudness.
- Moves: frequency rises (ka from 0.3 to 15). The balloon starts as a hemisphere, swells
  forward into a fat lobe, narrows to a needle with rings of small side lobes appearing one
  by one around it.
- Proves: one piston becomes a beam purely by growing in wavelengths; first null where
  sin θ = 0.61 λ/a = 1.22 λ/D, the same 1.22 as a telescope's resolving limit (the Airy
  pattern). Every loudspeaker "beams" above ka ≈ 1, which is why tweeters exist.

### P5. Schelkunoff's circle
- Frame: the unit circle in the complex plane, large and centered. On it, N−1 glowing dots
  (the zeros of the array polynomial). A bright arc marks the part of the circle that real
  directions can reach (the visible arc, from −kd to +kd). A small point travels along that
  arc; beside the circle, the polar pattern draws itself.
- Moves: the travelling point sweeps the arc as the direction θ sweeps the half-plane; the
  pattern value at each moment is drawn as the product of the lengths of the thin lines from
  the point to every zero. Then: (a) spacing shrinks and the arc shrinks; (b) a phase step
  rotates the arc (steering); (c) zeros are moved by hand.
- Proves: an array of N elements is a polynomial in z = e^(iψ); its pattern is a product of
  distances to its zeros; a null in a direction is a zero sitting on the arc; steering is
  rotating the arc; and if the arc is tiny, putting zeros inside it makes the pattern
  sharp but makes all the distances tiny, so the whole response collapses (superdirectivity's
  cost, seen with a ruler).

### P6. Dolph and Chebyshev: mowing the sidelobes level
- Frame: the pattern drawn flat (amplitude against ψ) across the frame, main lobe in the
  centre, sidelobes on both sides, uneven (uniform array: the first one at −13 dB).
- Moves: the element weights (bars along the bottom) taper; the sidelobes sink and level
  until all have the same height, like a lawn after mowing, while the main lobe widens a
  little. A slider trades sidelobe height against main-lobe width.
- Proves: for a given width there is a best pattern, the one whose sidelobes are all equal
  (equiripple), because T_n(x) = cos(n arccos x) is the polynomial that stays smallest on
  [−1, 1] and grows fastest outside it. The cost of quiet sidelobes is a fatter beam.

### P7. The sound mirror
- Frame: the long curved concrete wall seen from above at night, sea to one side; a plane
  wave rolls in from over the sea.
- Moves: the wave reflects and converges toward the focus, but instead of a point it makes
  a smudge about λ·(focal length)/(width) across; then the frequency is dropped from 1 kHz to
  100 Hz and the smudge swells until the focus is almost the whole forecourt. A microphone
  slides along the focal line and its loudness traces the bearing of the aircraft
  **(microphones on the forecourt: unverified)**.
- Proves: a mirror only focuses as well as its size in wavelengths allows (same λ/L);
  that is why acoustic mirrors had to be tens of metres and why they lost to radar, whose
  wavelengths were metres and then centimetres.

### P8. The war tuba: enlarging the head
- Frame: a head from above, two ears, a far source; beside it the same plan view with two
  horns on a beam a few metres wide, tubes running to the same two ears.
- Moves: the source moves across the horizon; a time-difference meter beside each shows the
  ITD: at most 0.66 ms for the head, about 10 ms for horns 3.5 m apart
  **(spacing typical: unverified)**. The angle that gives the just-noticeable 10 µs shrinks.
- Proves: the brain's resolution is a fixed time difference; a wider baseline turns the same
  time into a smaller angle. Angle resolution ≈ c·Δt/(baseline). Plumbing that moves the ears
  apart is directivity without electronics.

### P9. Braun's masts: two sources, a quarter wavelength and a quarter period
- Frame: two glowing points a quarter-wavelength apart on the left, the ripple field
  filling the frame, polar pattern overlaid.
- Moves: the rear source is delayed by a quarter period; forward the waves meet in step and
  add, backward the extra quarter-wavelength of path plus the quarter-period delay makes half
  a cycle and they cancel. The pattern morphs from figure-eight-ish to a cardioid; then the
  two masts shrink into two microphone ports on an earcup.
- Proves: one-way direction from two fixed points by delay alone; the same construction
  is the endfire cardioid of a two-microphone hearing aid. Reciprocity carries it from mast
  to mic.

### P10. Mason's compensator: delay-and-sum by hand
- Frame: a ship's hull in cross-section with a row of glowing receivers; a submarine's sound
  arriving as a slanted front; above, a set of delay lines (drawn as coiled tubes of
  different length) feeding one output.
- Moves: a dial turns; each delay line lengthens in proportion to its position; when the
  delays exactly undo the slant, all the arrivals line up at the output and it rings loud;
  the dial reading is the bearing **(the WWI "MV tube" and its rotary compensator: unverified
  details)**.
- Proves: delay-and-sum steering is a dial; a beam points where the delays undo the
  arrival's slant. Second claim: the operator listened binaurally, using his own two ears as
  the null detector, which is a design hint.

### P11. The balloon of fixed volume
- Frame: a soft glowing sphere (the omnidirectional source's radiation, total power fixed),
  center frame, with the 41 253 square degrees of the sky shown as a faint latitude-longitude
  mesh.
- Moves: the balloon is squeezed into a lobe; it must keep the same "average" (total power),
  so the tip lengthens as the waist narrows. A counter reads D = peak/average.
- Proves: D = 4π I_max / ∫ I dΩ; a beam of Ω_A steradians has D ≈ 4π/Ω_A; a 10°×10° beam
  gives D ≈ 412 (26 dB).

### P12. Pattern multiplication: the Mills Cross
- Frame: two long thin arrays crossing at right angles, seen from above; their fan beams
  drawn as two perpendicular glowing sheets in the sky.
- Moves: each fan alone; then their product: only the patch of sky where both fans meet
  stays bright, a pencil beam **(Mills Cross, Australia, 1954: unverified date)**.
- Proves: an array of arrays has the product of patterns; two thin arrays give you most of a
  filled square's beam. Hint for headphones: earcup pair × across-head pair.

### P13. Reciprocity: run the film backwards
- Frame: a speaking trumpet, its glowing beam of waves leaving the wide mouth.
- Moves: time reverses: the waves run inward, converge into the mouthpiece; the same object
  is now an ear trumpet; the pattern drawn around it does not change.
- Proves: the transmit pattern equals the receive pattern (Helmholtz and Rayleigh
  reciprocity). Morland's 1670s speaking trumpet and the ear trumpet are one device
  **(Morland's date: unverified)**.

### P14. Peak versus null: the loop finder
- Frame: a figure-eight pattern around a pivot (a loop aerial or a ribbon mic), a source on
  the horizon.
- Moves: the loop rotates by small angles near its peak, then near its null; a meter shows
  the response. Near the peak, 5° of turn changes it by 0.4 %; near the null, by 9 %.
- Proves: cos θ is flat at its maximum and steep at its zero, so nulls locate directions
  more precisely; radio direction-finding, the "balanced" war tuba and radar monopulse all
  work on a zero crossing. (Bellini–Tosi goniometer, c. 1907: **unverified date**.)

### P15. The fly's coupled ears
- Frame: a tiny insect's two eardrums joined by a seesaw-like bar, magnified to fill the
  frame; a sound arriving from the side.
- Moves: the slight lag between the two ends of the bar is amplified as the bar rocks: input
  time difference of a microsecond or two becomes tens of microseconds of difference in the
  response **(Miles, Robert & Hoy 1995; the amplification figures: unverified)**.
- Proves: a tiny aperture can still sense direction if the two sensors are coupled to measure
  the difference (a gradient) rather than the sum; it is the first-order differential array
  in mechanics, and its weakness (noise) is the same.

---

## 4. Ways of seeing each insight

**Size in wavelengths decides the beam**
- Huygens (P1): wavelets add flat across a wide opening and curve over a narrow one.
- Arrows (P2): the chain closes when the edge-to-edge path difference is one λ.
- Fourier: the far-field pattern is the Fourier transform of the aperture; a wide box
  transforms into a narrow sinc. (The viewer has the FT; one line, no belabouring.)
- Uncertainty: aperture width × beam width ≈ λ, the same as duration × bandwidth ≈ 1.
- Scale model: a 1:10 model at 10× frequency has the same pattern (the WWI and radar people
  tested with scale models **(unverified)**).

**Steering is delay**
- Tilted pipes: delays undo the slanted arrival (P10).
- Rotating the visible arc on Schelkunoff's circle (P5).
- Shifting a Fourier transform: a linear phase ramp across the aperture shifts the pattern
  in sin θ (the shift theorem, which they know).
- Reciprocity: the same delays steer the outgoing beam.

**Directivity is a budget**
- Balloon of fixed volume (P11).
- Kraus' square degrees: D ≈ 41 253 / (θ°·φ°).
- Parseval: the total of |pattern|² over directions is fixed by the weights' energy
  (for half-wavelength spacing D ≤ N exactly).
- Peak/average of a function on the sphere, like a crest factor in audio.

**Superdirectivity and its price**
- Schelkunoff's zeros crowded into a short arc (P5): the response collapses.
- Linear algebra: max D = dᴴ Γ⁻¹ d, with Γ the matrix of how alike the mics' signals are
  in diffuse noise (entries sinc(k·d_ij)); as spacing shrinks Γ's small eigenvalues go to zero
  and the optimal weights blow up along those eigenvectors. Maximum directivity is a
  Rayleigh quotient (named after the same Rayleigh).
- Derivative picture: a two-mic difference is a spatial derivative; a second-order array is
  a second derivative; each derivative multiplies the signal by kd (small) but not the noise.
- Antenna version: huge opposing currents, losses, tiny bandwidth (Chu's limit on small
  antennas **1948: unverified**).

**The head as an array**
- Young's two slits (P3), cones of confusion.
- Piston shadow (P4) on a sphere: level difference grows with ka.
- War tuba (P8): wider baseline, finer angle.
- Pinna as a tiny fixed filter that breaks the cone's symmetry (spectral notches that move
  with elevation) **(Batteau 1967 delays in the pinna: unverified)**.
- Wallach's head turn: rotating the head changes ITD in opposite ways for front and back
  sources and so resolves the cone **(Wallach 1940: unverified date)**.

---

## 5. The math

Equations, derivations, numbers to compute, results already known.

1. **Phase over a path.** A wave e^(i(kr − ωt)), k = 2π/λ; an extra path Δ costs phase kΔ.
   For two points d apart and a far direction θ from broadside, Δ = d sin θ.
2. **Array factor as a geometric series.** N equal elements, ψ = kd sin θ:
   AF = Σ_{n=0}^{N−1} e^(inψ) = (e^(iNψ) − 1)/(e^(iψ) − 1); |AF| = |sin(Nψ/2)/sin(ψ/2)|.
   Callback: the geometric series and the N-th roots of unity: zeros at ψ = 2πm/N, the roots
   of zᴺ − 1 except z = 1. First null: sin θ = λ/(Nd) = λ/L.
3. **Steering.** Weights e^(−inψ₀) shift ψ → ψ − ψ₀; the beam points where kd sin θ = ψ₀;
   delay per element τ = d sin θ₀ / c. Callback: Fourier shift theorem.
4. **Grating lobes = spatial aliasing.** If d > λ/2 (broadside steered to endfire) or d ≥ λ
   (broadside), ψ runs past 2π and the main lobe reappears elsewhere: Nyquist in space.
   For 8 kHz, λ = 4.3 cm, so d < 2.1 cm. Callback: sampling and aliasing.
5. **Piston.** Pattern 2J₁(x)/x, x = ka sin θ; first null x = 3.83, sin θ = 1.22 λ/D. Same
   1.22 as the Rayleigh criterion for a telescope.
6. **Directivity factor.** D = 4π I_max / ∫ I dΩ. Worked: omni D = 1; dipole cos²θ: ∫ = 4π/3,
   D = 3; cardioid ((1 + cos θ)/2)²: ∫ = 2π·(1/4)·(8/3) = 4π/3, D = 3 (4.8 dB);
   hypercardioid (1 + 3 cos θ)/4: D = 4 (6.0 dB). Second order max: 9 (9.5 dB). Order n max:
   (n + 1)². N elements broadside at λ/2: D = N. Long line broadside D ≈ 2L/λ, ordinary
   endfire ≈ 4L/λ, Hansen–Woodyard endfire ≈ 1.8 times more **(the 1.8 / 7.2 L/λ figure:
   check)**. Sky = 4π sr = 41 253 square degrees.
7. **Schelkunoff.** AF(z) = Σ wₙ zⁿ = w_{N−1} ∏ (z − zₘ), z = e^(iψ); |AF| = product of
   distances from z to the zeros; visible arc |ψ| ≤ kd. **(Schelkunoff, Bell System Technical
   Journal, 1943: confident but check.)**
8. **Chebyshev.** cos(nφ) is a polynomial in cos φ (from Euler and de Moivre: their own
   course): T₂ = 2x² − 1, T₃ = 4x³ − 3x. Dolph's map x = x₀ cos(ψ/2) puts all sidelobes at
   1/T_{N−1}(x₀). **(Dolph, Proc. IRE 1946: check.)**
9. **Uzkov's limit.** N isotropic elements in endfire, spacing → 0: D → N².
   **(Uzkov 1946, Doklady: check exact citation.)**
10. **Two-mic differential (Braun's masts as mics).** Rear mic delayed by d/c and
    subtracted: response 1 − e^(−ikd(1 + cos θ)); |·| = 2|sin(kd(1 + cos θ)/2)| ≈ kd(1 + cos θ)
    for small kd: a cardioid whose level falls 6 dB per octave toward the bass.
    Worked: d = 1 cm, 200 Hz: on-axis output −23 dB of one mic, white-noise gain −26 dB;
    at 2 kHz −3 dB and −6 dB. The viewer can do it: kd = 2π·200·0.01/343 = 0.037.
11. **ITD (Woodworth's sphere).** ITD = (a/c)(θ + sin θ), a ≈ 8.75 cm: max 0.66 ms at 90°.
    Phase ambiguity begins when ITD > half a period: f ≈ 1/(2·0.66 ms) ≈ 760 Hz for sources at
    the side. Head shadow ka = 1 at f = c/(2πa) ≈ 620 Hz. Together: the duplex crossover.
    **(Woodworth 1938; Rayleigh "On our perception of sound direction", Phil. Mag. 1907:
    check.)** Just-noticeable ITD ≈ 10 µs, about 1° in front **(Mills 1958: unverified)**.
12. **Young's fringes.** Bright where d sin θ = mλ; fringe spacing on a screen λz/d.
13. **Fresnel zones and the far field.** Zone radii rₙ = √(nλz); the far field starts when
    the whole source sits inside about one zone: z > 2L²/λ (Rayleigh distance). Worked:
    L = 18 cm at 4 kHz: 0.76 m. A talker at 1 m is just at the edge.
14. **Acoustic mirror.** Focal spot ≈ λ f/D; 9 m dish at 200 Hz (λ = 1.7 m): beam ~11°;
    at 2 kHz ~1°.
15. **Radio telescope check.** Arecibo 305 m at 21 cm: λ/D = 6.9·10⁻⁴ rad ≈ 2.4 arcmin.
16. **Superdirective optimum.** maximize |wᴴd|² / (wᴴΓw): w = Γ⁻¹d, D_max = dᴴΓ⁻¹d;
    white-noise gain |wᴴd|²/(wᴴw); diagonal loading Γ + μI trades D for noise. Callback:
    generalized eigenvectors, Rayleigh quotient.

---

## 6. Cases to test it on

1. Speech fundamental 200 Hz (λ 1.7 m) against a mouth 5 cm: omni. Sibilant 8 kHz (λ 4.3 cm):
   the mouth starts to beam (why "s" sounds vanish behind a speaker).
2. Woofer 25 cm and tweeter 2.5 cm at 1, 4, 16 kHz: ka for each; where each starts to beam.
3. The head at 200 Hz, 700 Hz, 3 kHz, 8 kHz: ITD only, the crossover, ILD only.
4. Denge 60 m wall at 100 Hz and 500 Hz **(engine tone frequencies: unverified)**; a 9 m dish
   at the same.
5. War tuba horns 3.5 m apart vs the head: angle for a 10 µs ITD.
6. Braun's masts: two elements λ/4 apart, 90° delay: cardioid forward.
7. Two earcup mics 2 cm apart, endfire: cardioid at 2 kHz (fine) vs 200 Hz (−23 dB signal).
8. Eight mics across a headband 18 cm, broadside: D at 1 kHz (≈ 1, no beam) and at 4 kHz
   (≈ 4, 6 dB).
9. Uniform 8-element array vs Dolph–Chebyshev −30 dB: width and sidelobes.
10. Spacing too wide: 4 cm spacing at 8 kHz grows a grating lobe.
11. Arecibo; a bat's mouth (~1 cm at 50 kHz, λ 7 mm); a whale's 20 Hz call (λ 75 m in water at
    1500 m/s) **(numbers rough)**.
12. Ormia's ears 0.5 mm apart at 5 kHz: kd ≈ 0.05; the gradient trick.
13. The seet alarm call of small birds, a thin whistle near 7-8 kHz said to be hard for hawks
    to locate **(Marler 1955 claim: unverified, and contested)**; a smoke alarm's chirp.

---

## 7. Connections

**Mathematics**
- Geometric series and roots of unity (array zeros, the DFT matrix: the array factor *is* a
  DFT row).
- Fourier transform: aperture → far field (Fraunhofer); windows in DSP are amplitude tapers;
  spectral leakage is sidelobes; the Dolph–Chebyshev window is a DSP window.
- Sampling: grating lobes are aliasing.
- Polynomials and their zeros (Schelkunoff); Chebyshev minimax.
- Linear algebra: the Rayleigh quotient and generalized eigenvectors for maximum D;
  ill-conditioning as the cost of superdirectivity.
- Uncertainty: aperture × beam ≈ λ, like Δt·Δf.
- Derivatives: differential mics are finite differences in space; a Taylor series of the
  field gives the orders (pressure, gradient, second gradient).

**Physical world**
- Telescopes and the Airy disk; lighthouse lenses (whose beam is set by the lamp's size, not
  by diffraction: a case where geometry wins).
- Radar (Chain Home curtains; monopulse sum and difference **(unverified details)**), phased
  arrays, 5G and Wi-Fi beamforming.
- Radio astronomy: Jansky's rotating array on wheels at 20.5 MHz, 1932 **(unverified
  details)**; Michelson's stellar interferometer 1920 (Young's slits made of two mirrors);
  aperture synthesis.
- WWI sound ranging of guns by time differences (Bragg and Tucker) **(unverified)**:
  hyperbolas of equal time difference intersecting.
- Microphones: ribbon figure-eight (a pressure-gradient sensor), cardioids from mixing
  pressure and gradient; Blumlein's 1931 stereo patent and his "shuffler" that converted
  level differences into time differences **(unverified details)**.
- Binaural: Ader's théâtrophone, Paris 1881, two telephone earpieces per listener
  **(unverified)**; dummy heads.
- Animals: barn owl's asymmetric ears for elevation; bats; dolphins' melon; Ormia.
- Concert life: brass bells point their beams; a horn player faces away from the hall.

---

## 8. Things that can be heard

1. Two speakers, one tone, walk across (camera moving through P3): loud and quiet bands.
2. ITD in headphones: the same click delayed by 0, 0.2, 0.4, 0.6 ms in one ear moves from
   centre to the side.
3. Exaggerated ITD (the war tuba): 5 ms of delay; the image does not move further, it splits,
   then becomes an echo.
4. Phase ambiguity: a pure 1.5 kHz tone with a varying ITD sounds unsteady or wrong-sided;
   a 300 Hz tone moves cleanly.
5. A tweeter sweep heard on axis and 60° off: the top end fades.
6. Delay-and-sum on a crowd: four voices around a listener; the beam sweeps; each comes
   forward in turn (cocktail party).
7. A two-mic cardioid rotated: voice from front, then from behind (silence), with the bass
   thinning as spacing shrinks.
8. Superdirectivity's hiss: as the virtual array gets smaller and its directivity is held
   fixed, the hiss rises until it swamps the voice.
9. Front/back confusion: a sound rendered on the cone of confusion, then a head turn
   (Wallach) that resolves it.
10. A foghorn (low, everywhere) against a whistle (high, beamed).

---

## 9. Transitions

1. Huygens' wavelets (P1) shrink into separate dots: the opening becomes an array, and the
   chain of arrows (P2) is the sum of those dots.
2. The arrow chain's closure (P2) wraps onto the unit circle (P5): each arrow's turn is a
   step of e^(iψ), and the closures are the zeros.
3. Young's fringe fans (P3) spin about the line of the two sources into cones, a head grows
   between them, and the sources become ears.
4. The speaking trumpet's beam (P13) runs backwards into the ear trumpet; the trumpet
   shrinks into a microphone; the microphone multiplies into an array.
5. War tuba horns (P8) slide inward along their beam until they sit at the ears; then two
   ports appear on each earcup.
6. Braun's masts (P9) shrink from radio to sound, metres to centimetres, keeping the same
   pattern.
7. The balloon (P11) squeezed past its limit grows a spike and a fur of noise.
8. Denge's concrete (P7) turns into a steel dish, then a radio dish, then a flat array of
   dots: the aperture replaced by delays.

---

## 10. Endings

1. The ledger read as one sum: Huygens' wavelets, Young's two slits, Rayleigh's piston,
   Braun's masts, Schelkunoff's zeros, Uzkov's limit, all one line Σ wₙ e^(inψ) with different
   weights.
2. Dawn over the Dungeness mirrors, silent and huge; then the earcup: the same job in 2 cm,
   done by delays and arithmetic instead of concrete.
3. Schelkunoff's circle with the zeros crowding into the tiny arc and the hiss rising:
   "how much is possible" answered as "any amount, if you can afford the noise".
4. The viewer's own head: close your eyes, turn your head slightly; you are running Rayleigh's
   duplex theory and Wallach's trick at once.
5. Uzkov's promise against Ormia's solution: the theorem says size does not limit you; the
   fly shows how nature pays the price.
6. Reciprocity as the last turn: the beam we spent the video sending out is a way of
   listening in.

---

## 11. For the headphones

1. **Baseline wins.** The widest baseline on a head is ear to ear (~18 cm); arrays across the
   head beam at mid and high frequencies; earcup-only pairs (~2 cm) must be differential
   (endfire) and pay in noise at low frequency. Pattern multiplication (P12): earcup
   endfire pair × across-head pair.
2. **Use the listener as the comparator** (Mason's binaural compensator, the war tuba): keep
   two output channels with natural ITD and ILD rather than a mono beam, so the brain still
   localizes and does its own unmasking.
3. **Steer nulls, not only peaks.** Placing a null on an interferer is sharper and cheaper
   than a narrow main beam (adaptive first-order differential arrays in hearing aids; **Elko
   and Pong 1995: unverified**).
4. **Limit superdirectivity by frequency.** Constrain the white-noise gain (diagonal loading
   Γ + μI); accept nearly omni below about 300-500 Hz with 18 cm and below ~1-2 kHz with 2 cm.
   Numbers: 1 cm, 200 Hz, cardioid: −23 dB signal, −26 dB white-noise gain.
5. **Spacing under λ/2 at the top frequency**: < 2.1 cm for 8 kHz, or grating lobes.
6. **The head is not free field.** Steering vectors should come from the head (a rigid-sphere
   model at least, measured HRTFs better); the head's shadow adds ILD you can exploit above
   ~1 kHz.
7. **Match microphones**: differential arrays need tight phase and gain matching between
   capsules; a small mismatch fills in the nulls.
8. **Head tracking** (Wallach): keep the beam pointed at a fixed place in the room while the
   head turns; also resolves front/back.
9. **Monopulse Σ/Δ**: a sum and a difference channel give a direction estimate from the
   difference's zero crossing; useful to auto-aim the beam at the talker in front.
10. **Tiny coupled sensors** (Ormia-inspired MEMS directional mics exist as research
    prototypes **(unverified commercial status)**): a gradient sensor in one package.
11. **Latency**: open or leaky earcups mix the direct sound with the processed one; keep the
    delay small (a few ms) to avoid comb filtering **(threshold: unverified)**.
