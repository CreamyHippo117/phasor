# Merge, part A: physicist, analyst, textbook writer, hearing engineer

Lens tags: **[Phy]** physicist, **[Ana]** analyst, **[Txt]** textbook writer, **[Hear]**
hearing engineer. When several lenses had the same idea, it appears once with the best wording
and all their tags. "For the headphones" branches are left out (collected elsewhere);
headphone-relevant points that appeared in other branches are kept where they were.

Shared ruler (c = 343 m/s, 20 °C) [Phy, Ana, Txt, Hear]:

| f | λ | note |
|---|---|---|
| 100 Hz | 3.43 m | a room; a woofer is tiny here |
| 250 Hz | 1.37 m | |
| 300 Hz | 1.14 m | the head is tiny [Hear] |
| 343 Hz | 1 m | |
| 500 Hz | 68.6 cm | |
| 1 kHz | 34.3 cm | reference tone; period 1 ms; λ/2 = 17.15 cm ≈ head width; k = 18.3 rad/m |
| 2 kHz | 17.15 cm | λ ≈ head diameter |
| 4 kHz | 8.6 cm | half a head |
| 8 kHz | 4.29 cm | λ/2 = 2.14 cm; pinna scale |
| 10 kHz | 3.4 cm | |
| 20 kHz | 1.7 cm | |

Head radius a ≈ 8.75 cm (8.75–9 cm; diameter ~18 cm).

Two recurring arrays [Txt]:
- **1 kHz demo array**: N = 8 point sources, d = λ/2 = 17.15 cm, L = Nd = 1.37 m.
- **Headband array**: N = 8 mics, d = 2.14 cm, L = Nd = 17.2 cm (15 cm centre to centre);
  λ/2-spaced at 8 kHz, tiny at speech frequencies.

Bridges the viewer needs before use (they lack wave physics) [Ana, Phy, Txt]: a wave and its
wavelength; phase delay over a path, Δφ = k·Δpath, k = 2π/λ ("one wavelength of extra path is
one turn"); superposition of pressures; far field as "rays from every point of the source are
parallel", extra path x·sin θ; intensity ∝ |p|²; 1/r; dB; solid angle.

---

## 1. Opening questions

**Everyday beams**
1. A friend turns away, or you stand behind a loudspeaker: you still hear them, but dull. Why
   does the treble leave and the bass stay? (Predict which frequencies reach you behind it.)
   [Phy, Txt]
2. Nobody cares which way a subwoofer points, but a tweeter must aim at your ears. A 25 cm
   woofer and a 2.5 cm tweeter play the same 3 kHz tone: walk around them; which goes quiet
   when you step to the side? (Predict before the reveal.) [Phy, Ana]
3. A lighthouse throws a beam; a foghorn fills the sea. Same job, warning ships. Why is one
   narrow and the other everywhere? [Phy]
4. You can hear someone around a corner but not see them. Light and sound are both waves:
   what is different? (Later: λ/L, with λ 500 nm against 1 m.) [Txt]
5. Cup your hand behind your ear. It helps. By how much, and why mostly for high sounds? [Phy]
6. A megaphone makes you louder in front. Does it amplify? (It has no battery.) [Phy]
7. Why are concert speaker stacks tall thin sticks, and why do they hang curved? [Txt]
8. Every point of a loudspeaker cone sends exactly the same sound at the same moment. So why
   should the sum care which direction you stand in? [Ana]

**Interference and width**
9. Two speakers play the same steady tone (1 kHz, 1 m apart). Is the room twice as loud
   everywhere? Four times? Somewhere silent? Why are there spots where it vanishes, and why do
   they move when the pitch changes? (Predict where the quiet lines are.) [Phy, Txt]
10. Eight (or 16) speakers in a row, λ/2 apart, play the same note. Where is it loudest, and
    how wide is the loud part: 1/16 of a circle? 1/4? (For 16: about 6° to the half-power
    points, about 7° to the first silence.) [Ana, Txt]
11. Make the source twice as long: the beam is half as wide. Make it a hundred wavelengths
    long: does sound become a ray of light? [Ana]
12. Same array, one octave up: does the beam get narrower, wider, or grow extra beams?
    (Narrower, and past λ/2 spacing, extra beams.) [Txt]
13. You met sin(x)/x as the spectrum of a box. Why does it reappear as the shape of a
    loudspeaker's beam? Your Fourier course had "short in time, wide in frequency"; is there
    "small in size, wide in angle"? [Ana]
14. A polynomial has roots. An array has directions of silence. Are they the same thing? [Ana]
15. How far away must you stand before "the pattern" stops changing as you back away? 1 m?
    50 m? (A 2 m concert line array at 2 kHz: about 47 m.) [Ana]

**Energy**
16. Can a loudspeaker be louder in one direction without using more power? If a beam is 8×
    more intense straight ahead, where did the extra come from? [Phy, Txt]
17. Where does the sound go at a direction of perfect silence? Energy is not lost; what took
    it? [Ana] And where does the noise go when a beamformer "rejects" it? (Nowhere: it cancels
    in the sum; the energy is still in the room.) [Hear]

**Steering**
18. Can a row of speakers or microphones turn its head without moving, only by changing
    *when* each one plays or is read? [Phy, Txt, Hear]
19. A radar dish turns to look; the new radars are flat and still. What replaced turning?
    [Phy]

**Listening and small arrays**
20. Is a microphone's pattern the same as the pattern of the same shape used as a speaker?
    Wire a loudspeaker array to record: does it listen in the same beam? [Phy, Hear]
21. A parabolic mic at a football match hears the quarterback. A phone has two mics 1 cm
    apart. Why can't it do the same at 200 Hz? How big must something be to listen in a beam?
    [Phy] How big for a 10° beam at 1 kHz? (About 2 m: λ/L ≈ 0.17 rad.) Yet hearing aids claim
    a few dB from 1 cm. Which is true? [Hear] Could two mics 1 cm apart hear a 5° beam? [Txt]
22. What is the narrowest beam 20 cm of headband can buy at 1 kHz? (Most guess "fairly
    narrow"; the answer is "almost none".) [Phy]
23. Two tiny omni mics 1 cm apart: can the pair tell front from back? (Viewer predicts "no";
    yes: subtract, with a delay.) Is there any way to make a 1 cm pair hear only the front?
    [Hear, Ana]
24. Add the two signals: nothing happens. Subtract them: a direction appears. Why does minus
    do what plus cannot, and why does the difference hiss? [Hear, Ana]
25. A cardioid microphone has no moving parts that point. How does one capsule with two
    openings ignore what is behind it? [Txt]
26. Why does every hearing aid have two little holes on top, about a centimetre apart? Why do
    earbud stems have two mics pointing at your mouth? [Hear]
27. Put two microphones closer and closer: can they get ever more directional? What stops
    you? Can you make a beam narrower than the size allows; if so, who pays, and in what
    currency (hiss)? [Phy, Hear]
28. Is there a largest possible directivity for an array of a given size, a "speed limit"?
    Can it be broken? (Mathematically no limit; physically yes. Why both?) [Ana, Txt]
29. Can you point a deaf spot at a vacuum cleaner and keep the voice? [Hear]
30. Your headphones block the world. Could they let back in only the part you look at? [Hear]

**The head**
31. Two ears, no dish: how do you know a sound came from your left, and why can't you always
    tell front from back? [Phy, Txt]
32. At a loud party you follow one voice and ignore twenty; a phone's mic cannot. What does
    your head do that one microphone can't, and could a pair of microphones do it? [Hear]
33. Your head is 18 cm wide. At what frequency is it big enough to cast a sound shadow?
    (ka = 1 for a = 8.75 cm: about 620 Hz.) [Ana]
34. You turn your head toward a voice to hear it better. How many decibels does the turn buy,
    and from what? [Hear]
35. Sound takes 0.66 ms to go round your head; you notice a shift of about 10 µs, a path
    difference of 3.4 mm. How? [Hear]
36. A fly (Ormia ochracea) has ears 0.5 mm apart and finds a cricket to about 2°. How, if
    0.5 mm is a 1.5 µs delay? (approx., check) [Hear]

---

## 2. Destinations

Obvious first, then past it.

1. **Big sources beam, small ones don't, and only size/wavelength matters.** The beam is
   about λ/L radians wide; first silence at sin θ = λ/L, where the path difference across the
   whole source reaches one wavelength and the phasor sum cancels. Tweeter/woofer and
   lighthouse/foghorn answer themselves. [Phy, Ana, Txt, Hear]
2. **A beam is borrowed, not made.** Interference moves energy between directions; it
   creates none. D = peak / average over the sphere; D = 10 is ten times louder there because
   it is quieter almost everywhere else; the area under the pattern on the sphere is the
   budget. Directivity is redistribution, not amplification. [Phy, Txt]
3. **Steering is just delay, i.e. the shift theorem.** A tilted wave reaches the elements at
   staggered times; undo the stagger and they add. A linear phase ramp shifts the pattern in
   sin θ, not in θ, so a steered beam is wider (twice as wide at 60°). Delay-and-sum, phased
   arrays, flat radars: one move. [Phy, Txt, Ana]
4. **Spacing beyond λ/2 lets extra beams in: aliasing, Nyquist in space.** [Txt, Ana]
5. **Listening is the same picture run backwards (reciprocity).** A transmit pattern is a
   receive pattern; every picture of a loudspeaker beam is a picture of an ear; a mic array
   listens in exactly the beam it would shout in. So D also says how much a listening beam
   turns down a room full of babble. The receive beam is a dot product of weights with the
   incoming phase vector, so linear algebra already owns beamforming. [Phy, Hear, Txt, Ana]
6. **Angle and frequency are one variable.** ψ = kd sin θ = 2π f d sin θ / c: a fixed array
   off-axis is a comb filter (an FIR moving average), and beams narrow as pitch rises. The
   dulling of the turned-away friend is the same fact heard instead of seen. [Phy, Txt]
7. **The pattern is the Fourier transform of the source, seen through a window** (|u| ≤ 1 in
   u = sin θ; spatial frequencies |u| ≤ 1/λ). A small source has a wide transform and the
   window sees only its flat top: that is why small is omnidirectional. Narrow aperture ↔ wide
   pattern is the uncertainty principle they met as "short pulse, wide spectrum" (beamwidth ×
   aperture ≈ λ like time × bandwidth ≈ 1). The discrete array is a DTFT of its weights.
   [Phy, Ana, Txt]
8. **Directivity counts beams.** The visible window has width 2 in sin θ; a beam has width
   λ/L; about 2L/λ beams fit, so D ≈ 2L/λ for a line, 4πA/λ² for a flat aperture; for N
   elements λ/2 apart exactly N. "You cannot point more finely than you are big, counted in
   half-wavelengths": the uncertainty principle of sound. [Ana, Txt]
9. **An array is a polynomial in z = e^{iψ}.** Its silences are its roots on the unit circle;
   loudness is the product of distances to the roots; frequency sets how much of the circle
   real directions see (the visible arc, length 2kd); steering rotates it; every pattern
   design is root placement. [Ana]
10. **Sidelobes are spectral leakage; a taper is a window.** Every trade from windowed FFTs
    (Hann: lower leakage, wider peak) is the same trade for beams. [Ana, Txt]
11. **Subtraction makes direction; small arrays can cheat, at a price.** Two omni mics much
    closer than λ make a cardioid by delayed subtraction, at any size. The pair measures a
    derivative (pressure gradient), and a derivative along an axis is a dot product with that
    axis: that is where cos θ comes from. Order n reaches D = (n+1)², but the wanted signal
    shrinks like (kd)ⁿ while mic noise does not: about 6 dB of hiss per octave per order
    toward the bass. "Size buys direction cheaply; cleverness buys it expensively."
    [Hear, Phy, Ana, Txt]
12. **Superdirectivity is real but lives outside the window.** The beam is built from
    spatial frequencies that never radiate: energy stored next to the array (evanescent),
    enormous alternating weights, hiss and sensitivity to tiny errors; like a very high-Q
    oscillator. Two mics 1.2 cm apart at 500 Hz pay about 16 dB of hiss for a 6 dB beam.
    [Phy, Ana, Hear]
13. **Directivity is a ratio of quadratic forms, so its ceiling is an eigenvalue problem.**
    D(w) = |wᴴa|²/(wᴴRw). At λ/2 spacing R = I and Cauchy–Schwarz gives D ≤ N, reached by
    delay-and-sum. Closer, the ceiling aᴴR⁻¹a rises toward N², living in eigen-directions of
    R below a cliff at about 2L/λ eigenvalues, so it costs noise ∝ 1/(tiny eigenvalue). The
    best beam is an eigenvector (principal axes). Max directivity and noise robustness are two
    ends of one dial (diagonal loading). Delay-and-sum is the Cauchy–Schwarz optimum against
    hiss, the superdirective beam the optimum against the room; they agree only at exactly
    λ/2. [Txt, Hear, Ana]
14. **There is a best mix and a ceiling.** Of all first-order patterns α + (1−α)cos θ the
    hypercardioid (α = ¼) is most directive, D = 4 (6.0 dB), and it has a back lobe. N mics
    squeezed together reach at most N²; a body of radius a reaches about (ka + 1)². Directivity
    is bounded by size in wavelengths. [Hear, Ana, Txt]
15. **Nulls are cheaper than beams.** N mics place N − 1 exact nulls; a null steered onto one
    loud interferer can buy 20 dB+ against it where the beam buys 6 dB against everything.
    Adaptive beamformers (MVDR) find it by minimising output power. [Hear]
16. **Directivity is distance.** In a room, D lets you stand √D times farther for the same
    direct-to-reverberant balance; a hypercardioid doubles the distance at which a voice is
    clear. Reverberation is diffuse noise. [Hear]
17. **Your head is an array with a baffle.** Two ears ~17.5 cm apart (≈ 22 cm around the
    head): time differences up to 0.66 ms, ambiguous above about 760 Hz (the ears' Nyquist), so
    above that the brain switches to the shadow, which only works once ka > 1 (≈ 620 Hz):
    Rayleigh's duplex theory (1907) from two numbers. A two-element line is symmetric about
    its axis, so it cannot tell front from back: the cone of confusion is that symmetry. The
    brain is a beamformer whose cues a device must not destroy. [Phy, Txt, Hear]
18. **Far field is a Taylor expansion kept to first order.** Near the source the second-order
    term draws a Cornu spiral instead of an arc. [Ana]
19. **A budget the viewer can compute**: given aperture, frequency and mic count, what D is
    possible and what it costs in noise. [Phy]
20. **(Feel)** The sinc is not a formula but a picture: equal arrows bending into an arc,
    loudness = chord over arc; silence = a chain closed into a circle. [Ana]
21. **(Feel)** One sentence explains a woofer, a telescope, a radar, a hearing aid and a
    concert stick: width ≈ λ/size, and you can only cheat it by paying in noise. [Txt]
22. **(Feel)** "Listening toward" is a sum of rotating arrows, and your own head does it.
    [Hear]

---

## 3. Central pictures

Each: **fills frame / moves / proves.**

### Interference and the beam appearing

**C1. Ripple tank / a room of quiet lines.** [Phy, Txt]
- Fills: top-down water or room plan, whole frame; phase as prism hue, glow for amplitude (or
  intensity heat map); two speakers 1 m apart at 1 kHz.
- Moves: one source, rings march out; a second appears, dark rays (hyperbolas) open; spacing
  d slides apart and the rays multiply; frequency rises and they multiply the same way; a
  listener dot walks across and a loudness meter dips at each dark line.
- Proves: superposition alone makes loud and silent directions; silence where paths differ by
  λ/2 (nulls at 9.9°, 31.0°, 59.0° for d = 1 m, 1 kHz); only d/λ matters (sliding d and
  sliding f give the same film).

**C2. The field becoming a beam (showcase).** [Txt]
- Fills: full-frame wave field (intensity, or pressure with phase colour) of the 1 kHz demo
  array on a line at bottom centre.
- Moves: sources switch on one by one; rings interfere; camera pulls slowly out, ten array
  lengths, a hundred: ripples blur into a few straight rays, then a single cone of light with
  faint side cones; a ring of probe dots at large r shows the same profile at every radius
  once past 2L²/λ (8.4 m for a 1.2 m array at 1 kHz).
- Proves: the beam is nothing but superposition; past the far-field distance the pattern
  depends on direction only, which licenses everything after.

**C3. Huygens' wall.** [Phy]
- Fills: a long flat source across the bottom, every point emitting a faint ring; their
  envelope a bright flat front climbing the frame, fraying and curling at the ends.
- Moves: source shrinks from 10λ to λ/4; the flat front turns into a circle.
- Proves: a big source makes a flat front, a flat front goes straight, the edges leak by
  about λ/L; a small source has nothing flat to keep, so it radiates everywhere.

**C4. The staircase of path differences.** [Txt]
- Fills: array at left, horizontal; parallel rays leave at angle θ to a far point off right;
  a dashed wavefront perpendicular.
- Moves: at each element a small right triangle lights, short leg xₙ sin θ; legs stack into a
  staircase; each step becomes a phase step kd sin θ (a little turning arrow); θ changes and
  the staircase steepens.
- Proves: rₙ ≈ r₀ − xₙ sin θ; phase is linear in n; ψ = kd sin θ is the one number that
  controls everything.

**C5. Doorway: sound vs light.** [Txt]
- Fills: a 1 m doorway from above, wave arriving from below.
- Moves: two waves at once in different colours: sound at 343 Hz (λ = 1 m) floods the room
  beyond; light (500 nm, zoomed inset of the same formula) leaves a beam 0.5 µrad wide.
- Proves: one formula, θ ≈ λ/L, gives both everyday facts.

### The phasor sum

**C6. The curling chain (phasor sum for one direction; Dirichlet circle).** [Phy, Ana, Txt]
- Fills: complex plane owns the frame; N equal arrows head to tail (each a spectral hue,
  element 0 red ... 7 violet, the same hue the element wears everywhere [Txt]); the resultant
  (first tail to last head) the one bright white stroke; the source line and direction ray a
  small glyph in a corner.
- Moves: θ sweeps from 0; each arrow turns ψ = kd sin θ more than its neighbour; the chain
  curls from a straight line (length N) into an arc of a faint circle, closes into a regular
  polygon (null, first at L sin θ = λ), opens (sidelobe: at Nψ ≈ 3π it wraps 1.5 times and the
  resultant is a diameter), closes again at two turns. Then N grows 4 → 16 → 200: the polygon
  becomes a smooth arc.
- Proves: (a) silence when the total phase spread across the source is one turn, sin θ = λ/L;
  (b) equal chords turning equally lie on a circle of radius ρ = 1/(2 sin(ψ/2)), so the
  resultant = 2ρ sin(Nψ/2) = sin(Nψ/2)/sin(ψ/2), the array factor with no algebra; (c) nulls
  are closed regular polygons = sums of roots of unity; (d) in the limit chord/arc =
  sin(Φ/2)/(Φ/2), Φ = kL sin θ: the sinc by geometry; (e) sidelobes are the chain going round
  more than once, so they must be smaller: about a diameter, 1/sin(3π/2N) ≈ 2N/3π of the peak
  (≈ 0.21, −13.5 dB; exact N = 8: 0.229, −12.8 dB).

**C7. Polygon inscribed in its circle.** [Ana, Txt]
- Fills: the closed and nearly closed polygons of C6 with their circumscribed circle; the
  half-angle triangles at the centre lit.
- Moves: ψ slides; the circle's radius (1/(2N sin(ψ/2)) normalised) breathes; chord =
  2R sin(Nψ/2).
- Proves: |AF| = sin(Nψ/2)/(N sin(ψ/2)) by two right triangles; the same expression as the
  geometric series (zᴺ − 1)/(z − 1).

**C8. The chain draws the pattern.** [Txt, Phy]
- Fills: a polar plot centred on stage; C6's chain small at its centre.
- Moves: θ sweeps −90° → +90°; the resultant's length is carried out along the ray at θ and
  leaves a glowing trace (main lobe, nulls, sidelobes); N changes 2, 4, 8, 16 and the trace
  redraws, main lobe thinning.
- Proves: the polar pattern is nothing but |resultant| vs angle; doubling N halves the width
  (first null sin θ = λ/(Nd)).

**C9. The unit circle of z (Schelkunoff).** [Ana]
- Fills: complex plane; the unit circle glows; the N − 1 roots of the array polynomial as dark
  beads; a bright visible arc (the z real directions reach); beside it, same colours, the
  polar pattern.
- Moves: z = e^{iψ} runs along the visible arc as θ goes −90° → 90°; segments from z to each
  root multiply into |AF|, traced live on the polar plot. (i) Raise frequency: the arc
  lengthens (2kd) until it wraps and passes roots again (grating lobes). (ii) Lower it: the
  arc shrinks to a sliver near z = 1, far from every root: flat, omni. (iii) Steer: the arc
  rotates. (iv) Drag a root: a silence moves to a chosen direction.
- Proves: nulls are roots; loudness is a product of distances; frequency and steering only
  move a window; at low frequency no ordinary weighting makes a beam, because the window
  never reaches the roots.

**C10. The invisible region holds the superdirective beam.** [Ana]
- Fills: C9's circle with a very short visible arc (small kd); |AF| as a radial height all
  round the circle.
- Moves: crowd all the roots into the tiny visible arc to force a narrow beam there; the
  height on the invisible part shoots up by orders of magnitude.
- Proves: a superdirective beam is the visible sliver of a huge function; the huge part is
  reactive (stored, not radiated), and it is what tolerances and hiss see.

### The transform view and the window

**C11. The Fourier window (aperture below, transform above).** [Ana]
- Fills: lower third, the source amplitude a(x) (a box); upper two thirds its transform A(u)
  on a long u axis, mostly dim; the window |u| ≤ 1/λ lit; only what is inside is mapped (via
  u = sin θ/λ) onto a polar plot riding on top.
- Moves: (i) shrink the box: transform widens, window sees only the flat top: omni. (ii) Grow
  it: transform narrows, many lobes enter: beam. (iii) Raise frequency with the box fixed:
  the window widens instead; same result (only L/λ matters). (iv) Linear phase ramp on the
  box: transform slides; beam moves and widens near the window edge.
- Proves: pattern = transform through a window of width 2/λ; beamwidth ∝ λ/L; steering =
  shift theorem; steered beams fatten by 1/cos θ.

**C12. The periodic pattern and the window of real directions (u- or ψ-space).**
[Phy, Txt, Ana]
- Fills: a long horizontal axis (u, or ψ); |AF| drawn far past the real directions as an
  endless periodic row of main lobes (period λ/d in u, 2π in ψ) with sidelobes between; a
  bright slot marks −1 ≤ u ≤ 1 (ψ ∈ [−kd, kd]), the rest dimmed. Above the axis a semicircle of
  real directions projects down onto u, ticks crowding near the edges [Txt].
- Moves: (a) steering slides the row sideways under the slot; (b) widening d past λ/2 (or
  raising f) shrinks the period / widens the slot until a copy of the main lobe walks in (a
  grating lobe), sooner from one side when steered; with N dots (sampled aperture) the copies
  line up like a comb [Ana]; (c) superdirective weights: a modest beam inside the window, two
  towering lobes outside [Phy].
- Proves: steering is a shift; grating lobes are aliasing (d ≤ λ/2 is Nyquist in space; d < λ
  broadside only); a beam steered to 60° is twice as wide in θ (1/cos 60°); superdirectivity
  puts most of its effort into directions that do not exist (evanescent, stored near-field
  energy). Headphone number: d = 2 cm aliases above 8.6 kHz [Ana].

**C13. Taper slider (window design).** [Ana, Txt]
- Fills: aperture weights as bars at bottom; pattern in dB on a wide linear-u plot above;
  polynomial roots on the unit circle in a corner. (Alt [Txt]: C6 with unequal arrow lengths:
  the chain curls less evenly.)
- Moves: uniform → triangular → Hann → Dolph–Chebyshev; sidelobes drop from −13.3 dB (Hann to
  about −31 dB), main lobe fattens (doubles for Hann); roots slide along the circle (Chebyshev:
  spaced so every sidelobe ties).
- Proves: lower sidelobes cost a wider beam; edge smoothness sets sidelobe decay (box 1/u,
  triangle 1/u², Hann 1/u³): the windowed-FFT trade.

**C14. The L/λ dial / one array, a frequency sweep.** [Phy, Txt]
- Fills: the polar pattern alone, full frame, glowing; one dial (L/λ, log 0.1 → 20) [Phy], or
  the 1 kHz demo array with a frequency readout [Txt].
- Moves: [Phy] the circle squeezes into a lobe, side lobes bud off one at a time each time L
  passes another λ, the main lobe thins as 1/L; a 20 cm woofer at 100 Hz (L/λ ≈ 0.06), a 3 cm
  tweeter at 10 kHz (≈ 0.9) and the same woofer at 10 kHz (≈ 6) sit on the same dial. [Txt]
  f glides 125 Hz → 4 kHz: near circle; 500 Hz fat lobe; 1 kHz 14.5° first null; 2 kHz (d = λ)
  grating lobes at ±90°; 4 kHz (d = 2λ) a fan of five equal beams.
- Proves: beam width ≈ λ/L; side-lobe count ≈ L/λ; spacing must shrink with frequency; a fixed
  array is good over about one octave unless designed otherwise.

**C15. The piston (continuous 2-D limit).** [Phy, Txt]
- Fills: a vibrating disc (a loudspeaker cone) from the side; its pattern 2J₁(x)/x as a 3D
  balloon, next to the line's sinc.
- Moves: frequency sweeps up; the balloon goes from sphere to forward finger once ka passes
  ~3.8 (first null).
- Proves: the array sum becomes an integral as N → ∞ with L fixed; "the round sinc"; your own
  loudspeaker beams above f = 3.83c/(2πa) (≈ 2.1 kHz for a 10 cm radius cone).

### Energy and counting

**C16. The balloon and its ghost sphere.** [Phy]
- Fills: 3D, the radiation pattern as a glowing balloon (radius = intensity in that
  direction) and a translucent sphere of radius = average intensity (same total power); a
  power gauge.
- Moves: as the array grows, the balloon pushes out a long finger while its body deflates;
  the ghost sphere and the gauge never change.
- Proves: conservation: the finger is paid for by the body; D = finger length / ghost radius.

**C17. Archimedes' hat box (sphere → strip).** [Phy, Txt]
- Fills: a unit sphere of directions, pattern painted as brightness, in a snug cylinder.
- Moves: horizontal bands of equal height light; each band's area equals the cylinder band
  (2π dh: curvature and slope cancel); the paint projects sideways onto the cylinder, which
  unrolls into a strip u = cos(angle to the array axis) ∈ [−1, 1], all bands the same width.
- Proves: averaging over the sphere = averaging over u uniformly (∮ dΩ = 2π ∫ du); turns D into
  a 1-D integral, and at λ/2 spacing into exactly one period of ψ, where Parseval gives
  ⟨|S|²⟩ = N.

**C18. The paint budget.** [Txt]
- Fills: the strip of C17 (u horizontal, intensity vertical), a fixed area of glowing paint
  under the curve.
- Moves: N goes 1 → 2 → 4 → 8; peak rises as N², width shrinks as 1/N, area stays at N; the
  peak-to-average ratio reads 1, 2, 4, 8.
- Proves: D = N at λ/2 spacing; a beam borrows from every other direction; redistribution,
  not amplification.

**C19. Beam counting (coins on the window).** [Ana]
- Fills: the segment [−1, 1] of u = sin θ drawn large, tiled with adjacent beams of width λ/L
  like coins; for a flat aperture, a hemisphere tiled with spots of solid angle ≈ λ²/A.
- Moves: L grows; coins shrink, more fit; a counter shows 2L/λ; for N elements at λ/2 the
  counter reads exactly N and the beams are the N orthogonal (DFT) directions.
- Proves: D ≈ 2L/λ (line), 4πA/λ² (aperture); directivity is the number of independent
  directions the source can tell apart = number of half-wavelength samples across it
  (Nyquist in space).

**C20. The fan of DFT beams.** [Txt]
- Fills: polar plane; N = 8 beams at once in eight hues, like a hand of cards.
- Moves: they appear one at a time; each new peak lands on every other beam's null; the 8 × 8
  DFT matrix assembles beside them, one column per beam.
- Proves: the λ/2 array's beam directions u_m = 2m/N are orthogonal (DFT columns); an FFT forms
  all N beams at once (Butler matrix); element space ↔ beam space is a change of basis.

**C21. Two monopoles talking to each other (power vs spacing).** [Phy, Txt]
- Fills: two pulsating spheres; a gauge of total radiated power.
- Moves: push them together: in step, power climbs to 4× one source as they touch (2×
  expected); out of step it collapses toward zero; P/P₀ = 2(1 ± sin kd/kd) draws itself;
  at d = λ/2, exactly 2×.
- Proves: sources at λ/2 do not feel each other (the cross term integrates to zero), which is
  why D = N there; closer, they push on each other's pressure; close antiphase pairs (the
  superdirective trick, and a bare woofer's front and back) barely radiate: you must drive
  them hard for little sound, the transmit-side face of the noise cost.

### Steering in time

**C22. Delay-and-sum on traces (sliding tapes).** [Phy, Txt, Hear]
- Fills: a row of 8 mics as dots at left with a tilted plane wavefront (a clap, a click, or a
  voice) sweeping across; 8 stacked waveform strips at right like tape on a mixing desk; the
  sum at the bottom.
- Moves: the event hits each mic later: a slanted line of spikes; small sliders delay each
  trace (τₙ = n d sin θ₀/c), the stagger lines up, the sum grows N-fold (one spike of height
  8); a sound from another direction stays staggered (a staircase of 8 small spikes over Nτ)
  and its sum stays small (√N-ish, a random walk of arrows) [Hear]; its spectrum appears to
  the right: a Dirichlet kernel in frequency, passing bass, killing treble [Txt].
- Proves: steering without moving; a time delay per element is the whole beamformer;
  coherent adds as N, incoherent as √N, so N in power SNR (9 dB for 8 mics); at a fixed
  off-axis angle the array is an FIR moving-average filter with tap spacing τ = d sin θ/c,
  which is why off-axis sound is dull and why true delays steer every frequency while phase
  shifts steer one.

**C23. The frequency twin.** [Phy, Txt]
- Fills: the same 8-mic array at a fixed off-axis angle; the summed output's spectrum drawn
  live, side by side with the polar plot at fixed f.
- Moves: notches appear at regular frequencies; the angle tilts and the notches slide.
- Proves: one function sin(Nψ/2)/sin(ψ/2) of ψ = 2πfd sin θ/c, read one way a beam, read the
  other a comb filter.

**C24. The spotlight of hearing / party flashlight.** [Phy, Hear]
- Fills: overhead room, eight (or a crowd of) talkers as glowing dots each with its own
  colour, the listener in the middle; the beam a soft cone of light; an SNR number.
- Moves: the beam sweeps by delays only (the array never turns), or the head turns; each
  talker brightens as the beam passes; the cone narrows as more mics switch on, then breaks
  into speckle (hiss) when narrowed past the noise bound [Hear].
- Proves: a receive beam is a selector; D says how much the others are turned down (about the
  DI in dB); narrowing has a floor.

**C25. The mirror in time (reciprocity).** [Hear, Phy]
- Fills: a line array at the bottom of a wide field; a beam of wavefronts leaving upward at an
  angle, glowing.
- Moves: time stops and runs backwards: wavefronts converge on the array; the same shape is
  drawn as a listening lobe; a far source moved round the arc reads out the same pattern on a
  meter.
- Proves: receive pattern = transmit pattern (Green's function symmetric, G(x, y) = G(y, x)).

**C26. Near field to far field.** [Ana, Txt, Phy]
- Fills: the phasor chain of a long source as seen by an on-axis listener, big in the centre;
  an inset of the listener walking along the axis. (Alt [Phy]: a source close to a line array,
  curved wavefronts crossing the row, the arrival-time curve above the array, a parabola.)
- Moves: close in, the extra path x²/(2r) is quadratic, so the chain curls ever tighter at both
  ends: a Cornu (Euler) spiral, and the chord wobbles as r changes (near-field loudness
  ripples); as r passes ~L²/λ it unwinds into the simple arc; a marker at 2L²/λ (where the sag
  across the aperture falls below λ/8). [Phy] the source walks away and the parabola flattens
  to a straight tilted line.
- Proves: far field = first-order Taylor term of distance; "direction" exists only far away;
  near a big array you focus on a point, not a direction (a talker 1 m from a headband); a
  2 m line at 2 kHz is near field to 47 m, so a concert audience is in it (pressure falls like
  1/√r there, cylindrical, before 1/r).

### Small arrays and their price

**C27. Two dots, one heart (the differential pair).** [Phy, Ana, Txt, Hear]
- Fills: two mic dots ~1 cm apart at centre (left two thirds a glowing plane wave sweeping
  across them, a phasor above each dot [Hear]); a polar plot around or beside them; a slider
  for the internal delay T; a meter row: D and "sensitivity vs one mic" [Txt].
- Moves: the wave's arrival direction rotates round the full circle; the rear signal is
  delayed and subtracted; the difference phasor is drawn tip to tail and its length traced
  live: a cardioid. Slide T: T = 0 figure-8 (D = 3), cT = d/3 hypercardioid (D = 4), cT = d
  cardioid (D = 3, exact null behind), via supercardioid. Then frequency slides down (or d
  shrinks [Ana]): the heart keeps its shape but shrinks toward the centre (output ∝ kd),
  while a fixed grey disc / bar of mic hiss does not; sensitivity meter falls 6 dB/octave
  (−14.7 dB at 1 kHz, −34.7 dB at 100 Hz for 1 cm) [Txt].
- Proves: two direction-blind sensors make a direction-sensitive pair; the rear null is exact
  at every frequency (arrows coincide); subtraction takes a spatial derivative and a
  derivative knows direction (cos θ); shape is free of size, loudness is not (the front is not
  loud: 2 sin(kd) ≈ 0.36 at 1 kHz for 1 cm [Hear]); the price is a weak, bass-shy signal
  boosted along with its hiss.

**C28. Plus versus minus.** [Hear]
- Fills: the same two dots, two polar plots side by side growing together.
- Moves: left is the sum, right the difference; the wave turns once; the sum stays a near
  perfect circle (two mics 1 cm apart = one louder omni), the difference grows a figure-8.
  Prediction beat: "which one will point?"
- Proves: when d ≪ λ, adding gives nothing directional; all the direction is in the
  difference.

**C29. The gradient mic is a dot product.** [Hear, Ana]
- Fills: the pressure of a plane wave as a glowing height surface (a frozen tilted ripple in
  3D); a short rod (the mic pair) lying on it.
- Moves: the rod rotates in place; the height difference between its ends is a vertical bar
  tracing cos θ on a ring round the rod; then the wave's direction arrow and the rod's axis
  arrow are drawn from one origin and the projection of one on the other is the same bar.
- Proves: p(x + d) − p(x) ≈ d ∇p·u, and ∇p of a plane wave points along its travel, so the pair
  hears cos θ: the figure-8 is literally a dot product.

**C30. The mix dial balloon (omni → cardioid → hyper → figure-8).** [Hear]
- Fills: a large 3D glowing balloon (pattern as a surface of revolution) at centre, a sphere of
  faint noise dots around it (diffuse noise), one slider α, a number D at the edge.
- Moves: α runs 1 → 0; sphere → apple (cardioid) → hypercardioid's small back lobe → figure-8's
  two equal lobes; dots inside the balloon light (noise let in); D climbs 1 → 3 → 3.73 → 4 →
  back to 3.
- Proves: a single best first-order mix, D_max = 4 at α = ¼, and it has a back lobe (the best
  beam is not the one with no rear).

**C31. The noise cliff.** [Hear, Phy]
- Fills: a log frequency axis 100 Hz – 8 kHz across the width; two curves: the differential
  pair's response to a front voice (falling 6 dB/oct toward the bass) and its self-noise (a
  flat low fog).
- Moves: an equaliser lifts the voice curve flat; the fog lifts with it into a cliff on the
  left: +10 dB at 1 kHz, +16 dB at 500 Hz, +22 dB at 250 Hz for a cardioid at d = 12 mm
  (computed, vs one omni). Then d is dragged wider: the cliff drops, but the top end breaks
  into a comb (first notch at kd = π: 14 kHz for 12 mm, 8.6 kHz for 2 cm).
- Proves: small spacing costs noise at low frequency, wide spacing costs pattern at high
  frequency; spacing is a trade, not a free choice.

**C32. The diffuse-field sinc.** [Ana]
- Fills: two mic dots inside a sphere of noise arriving from everywhere; a plot of their
  correlation vs distance d.
- Moves: slide d apart; the correlation follows sin(kd)/(kd), hitting zero at d = λ/2.
- Proves: at λ/2 the mics hear independent room noise, so N of them average it down by N:
  D = N exactly and delay-and-sum is optimal; closer, the noise is shared, both the danger and
  the opportunity (superdirectivity exploits it).

**C33. The ellipse of noise (D as a Rayleigh quotient, N = 2).** [Ana, Hear]
- Fills: the plane of two weights (w₁, w₂); the steering vector as an arrow; the
  diffuse-noise quadratic form wᵀBw as nested ellipses (B_mn = sinc(k d_mn)); a circle wᵀw for
  white mic hiss.
- Moves: d shrinks from λ/2 to ~1 cm: the ellipse flattens into a needle (eigenvalues
  1 ± sinc(kd); 1.992 and 0.008 for 12 mm at 1 kHz); the optimal w (tangent point, B⁻¹a)
  swings onto the needle's thin axis and runs off to enormous length with opposite signs;
  the hiss circle through it balloons. Diagonal loading (B + μI) is a leash on the needle;
  sweeping μ traces the D-vs-hiss trade curve.
- Proves: max D = aᵀB⁻¹a is a generalised eigenproblem and grows as B's small eigenvalue → 0
  (2 mics endfire: D → 4 as d → 0); closeness makes B nearly singular, which is exactly why
  superdirectivity is fragile.

**C34. The R matrix and the eigenvalue cliff.** [Txt]
- Fills: left two thirds an N × N heat map of R_mn = sin(k d_mn)/(k d_mn); right third its
  sorted eigenvalues as bars growing out of the diagonal.
- Moves: spacing shrinks λ/2 → λ/16: R blurs from the identity (all bars 1) into a band; the
  bars split into a plateau of about 2L/λ tall ones and a cliff of tiny ones (N = 16, L = 2λ:
  4.00, 3.99, 3.85, 2.91, 1.08, 0.16, 0.011, 0.0005, ...); the superdirective weights R⁻¹a appear
  as a bar row of huge alternating values; the cliff bars invert into towers.
- Proves: a line of length L can form about 2L/λ independent beams (the plateau count, same as
  Slepian's 2WT); going past uses cliff directions, amplifying mic noise by ~1/eigenvalue.

**C35. The (ka + 1)² staircase (lanterns).** [Hear]
- Fills: a glowing head-sized sphere at centre, spherical-harmonic patterns of order 0–3
  floating round it like lanterns; below, a frequency axis with a staircase D(f).
- Moves: frequency rises; each lantern lights (becomes usable without huge noise) when ka
  passes its order n; D steps 1 → 4 → 9 → 16 → 25 (a = 9 cm: ka = 0.82 at 500 Hz, 1.65 at 1 kHz,
  3.3 at 2 kHz, 6.6 at 4 kHz, computed: roughly order 1, 1–2, 3, 6).
- Proves: how directive you can be is set by size in wavelengths, the same counting as "how
  many modes fit"; low frequencies are hard for a head-sized device whatever you do.

**C36. The null sweeper.** [Hear]
- Fills: top view of a listener; a voice in front; a vacuum cleaner (noisy red dot) wandering
  the back half; a polar pattern round the listener (back-to-back cardioids, C_F − βC_B).
- Moves: β adapts every few frames (a level meter pulled down by the adaptation); the null
  swings from 180° to 90° following the cleaner, cos θ_null = (β − 1)/(β + 1); the cleaner goes
  quiet each time the null lands.
- Proves: one extra mic buys one steerable null; minimising output power with the front held
  fixed finds it on its own (MVDR in its smallest form).

**C37. Critical-distance bubble.** [Hear]
- Fills: a room plan, softly reverberant (many faint mirror sources), a listener and a talker;
  a bubble round the talker where direct = reverberant.
- Moves: omni r_c = 0.57 m for 50 m³, T60 = 0.5 s (computed); switch to hypercardioid and the
  bubble stretches to 1.14 m (√4 = 2×).
- Proves: DI is "how much farther away you can stand"; directivity matters indoors because
  reverberation is diffuse noise.

### The head

**C38. The head in a plane wave.** [Phy, Ana, Txt, Hear]
- Fills: top view, a rigid circle (head, a = 8.75 cm) with two ear dots in a plane-wave field,
  colour = pressure amplitude (or a coloured rim [Ana]); a strip of ILD vs frequency at the
  bottom [Hear]; arrival times on a clock [Phy].
- Moves: frequency sweeps (ka 0.2 → 5; 200 Hz → 8 kHz): at 200–300 Hz the wave wraps round
  untouched; by 2–4 kHz a shadow forms behind, the far ear several dB quieter; by ~6 kHz the
  shadow is deep and a bright (Poisson/Arago-like) spot sits on the far side [Ana, Hear]; ILD
  near 0 dB low, up to ~15–20 dB high (approx., check).
- Proves: the same λ/size rule makes the head a directional baffle above ka ≈ 1 (~620 Hz; level
  cues useful above ~1.5 kHz); below, only timing carries direction (ITD up to 0.66 ms); the
  duplex split.

**C39. The Woodworth path (ITD).** [Hear, Txt]
- Fills: the same head as a clean outline; a wavefront from the side.
- Moves: the wavefront reaches the near ear; a bright bead travels the extra path, straight
  a sin θ plus around the curve aθ, to the far ear; a clock reads 0.66 ms at 90°; then θ
  shrinks to 1° and the clock reads about 10 µs.
- Proves: ITD = (a/c)(θ + sin θ); the brain's resolution is a few millimetres of path.

**C40. The cone of confusion.** [Hear, Phy]
- Fills: 3D head with the interaural axis as a glowing rod; a translucent cone round it.
- Moves: a source slides round the cone's rim (front, up, back, down) and the ITD clock does not
  change; the head turns 10° and the source splits into "front" (ITD shrinks) or "back"
  (grows).
- Proves: two sensors on an axis cannot tell directions on a cone apart (the axial symmetry of
  any line array); turning the head, or a third sensor, breaks it.

**C41. Grating lobes across the head.** [Hear]
- Fills: one mic on each earcup, 18 cm apart, a broadside pair looking forward; a polar plot.
- Moves: frequency sweeps 300 → 4000 Hz; at ~950 Hz (d = λ/2) the side nulls reach endfire,
  above it extra lobes sprout and multiply; a talker at 60° flickers in and out.
- Proves: spacing above λ/2 aliases; the cross-head pair is a low-frequency tool only.

**C42. Wavefront and pinna.** [Hear, Phy]
- Fills: a single enlarged ear; a click from above, then from the front.
- Moves: the click reflects off pinna folds and reaches the canal as two or three closely
  spaced copies; a spectrum beside it shows a notch moving with elevation (6–10 kHz, approx.,
  check).
- Proves: one ear alone is directional at high frequency by comb-filtering itself; elevation
  is coded in a notch.

**C43. Ormia's seesaw.** [Hear]
- Fills: a magnified fly; two eardrums joined by a tiny lever (a seesaw on a spring).
- Moves: a wave arrives 1.5 µs earlier at one drum; the coupled oscillator's two modes
  (rocking, bouncing) respond, and rocking turns the tiny delay into a large amplitude
  difference.
- Proves: coupling two sensors (two coupled oscillators, normal modes from their ODE course)
  amplifies a tiny phase difference: a mechanical differential microphone. (approx., check
  numbers)

---

## 4. Ways of seeing

**Why a big source beams (width ≈ λ/L)**
- Geometry / path difference: d sin θ across the source; when it reaches λ the far edges
  cancel the middle. [Phy]
- Phasor chain closes into a polygon when the phase spread is 2π (C6). [Phy, Ana, Txt, Hear]
- Fresnel pairing (ten seconds, no formulas): split the source in halves; at L sin θ = λ every
  point of one half has a partner in the other half λ/2 farther; pairs cancel. Gives the
  first null directly. [Ana, Txt]
- Wavefronts / Huygens: a long flat front can only stay flat; a short one curls into a sphere
  (C3). [Phy, Txt]
- Fourier: pattern = transform of the aperture; wide rect, narrow sinc (C11). [Phy, Ana, Txt]
- Uncertainty: Δx = L blurs Δθ ≈ λ/L; Δ(sin θ)·L/λ ≈ 1 like Δt·Δf ≈ 1. [Phy, Ana, Txt, Hear]
- Optics: single-slit diffraction (read in reverse [Hear]); a laser pointer's spot grows with
  distance, a wider beam spreads less. [Phy, Hear]
- Counting beams that fit in the window (C19). [Ana]
- Time domain: an off-axis click is smeared over L sin θ/c; a smear that long averages out any
  period shorter than it (C22). [Txt]
- Energy: D grows as 2L/λ and the paint is fixed, so the beam must narrow (C18). [Txt]

**The sinc** [Ana]
- Chord / arc (C6); Fourier transform of a box (C11); N → ∞ limit of the Dirichlet kernel
  (N sin(ψ/2) → Nψ/2); the integral ∫ e^{ikx sin θ} dx over the aperture, done once.

**Nulls** [Ana, Txt]
- Closed polygons (C6, C7); roots of unity of zᴺ − 1 (C9); pairwise cancellation (Fresnel);
  zeros of a box's transform at u = m/L.

**Energy is borrowed / D = N / D ≈ 2L/λ**
- Balloon and ghost sphere (C16). [Phy]
- Paint budget (C18). [Txt]
- Cross terms: |Σaₙ|² = Σ|aₙ|² + cross terms; averaged over the sphere they vanish at λ/2,
  like orthogonality of sines over a period. [Phy]
- Parseval after the hat box: ⟨|S|²⟩ = Σ|wₙ|² = N; power in the aperture = power over all u,
  only the part in the window radiates. [Txt, Ana]
- Cauchy–Schwarz: with R = I, D = |w·a|²/|w|² ≤ N; delay-and-sum is the matched filter.
  [Txt, Ana]
- Counting independent directions (C19, C34 plateau). [Ana, Txt]
- N orthogonal beams share the sphere evenly, 1/N each (C20). [Txt]
- Eigenvalues of the noise matrix (C33). [Ana]
- Mechanics: a lens redirects light, makes none; a megaphone matches impedance and narrows the
  angle, it doesn't amplify. [Phy]
- Bookkeeping: D × beam solid angle ≈ 4π; a beam over 1/10 of the sky is ten times louder.
  [Phy]

**What D means** [Hear]
- Peak over average; gain against diffuse noise; how many times farther you can stand (√D);
  how many independent directions the device can tell apart (spherical modes, (n+1)²).

**Steering**
- Delay lines on traces / sliding tapes (C22). [Phy, Txt, Hear]
- Shift theorem: weights × e^{−inβ} ↔ AF shifted by β; the curve slides through the window
  (C11, C12). [Phy, Ana, Txt]
- Rotating the visible arc on the unit circle (C9). [Ana]
- The chain pre-rotated by −nβ so it is straight at θ₀. [Txt]
- Delays make a virtual tilted array / tilted wavefront. [Phy, Txt]
- A marching band wheeling: the far end takes bigger steps; same as refraction, the front
  pivots because one side is slower. [Phy]
- Projection: sin θ is the shadow of a direction on the array axis, so equal steps in sin θ are
  big steps in θ near endfire: steered beams widen as 1/cos θ₀; grating lobes appear earlier
  when steered, d < λ/(1 + |sin θ₀|). [Txt, Ana]
- True time delay vs phase shift (beam squint with frequency). [Ana, Txt]

**Delay-and-sum** [Hear, Txt]
- Sliding tapes; a sum of rotating arrows; a spatial DFT ("how much of spatial frequency
  k cos θ₀ is here?"); a projection onto the steering vector; a matched filter in space; an FIR
  moving-average filter in time.

**Reciprocity**
- Time reversal: run the transmit film backwards (C25). [Phy, Hear]
- Helmholtz: swap source and receiver, the transfer function is the same. [Phy]
- Paths are the same length both ways; phase k·path is symmetric. [Txt]
- Symmetric Green's matrix G(a, b) = G(b, a). [Phy, Txt, Hear]
- The same weights make the same beam either way (wᴴa); the same phasor sum read in two
  directions. [Txt, Hear, Ana]
- Sonar uses one array both ways; its two-way pattern is the square. [Txt]

**Delayed subtraction (the differential mic)** [Hear, Ana, Txt]
- A phasor difference; a spatial derivative; a dot product with the axis (C29); a comb filter
  in frequency, 1 − e^{−iωτ'}; a first-order high-pass ∝ iω (a time derivative), undone by an
  integrator.

**Superdirectivity and its cost**
- Hidden lobes outside the window (C10, C12c); an oscillating ±±± aperture whose transform lives
  mostly outside. [Phy, Ana]
- Shrinking heart over a fixed noise disc (C27, C31). [Phy, Hear]
- Derivatives: an nth difference is an nth derivative, multiplying the spectrum by (iω)ⁿ, so
  signal falls as (kd)ⁿ while noise stays; D up to (n+1)²; second order = difference of
  differences, 12 dB/oct bass loss. [Ana, Txt, Hear]
- Multipoles: monopole, dipole, quadrupole; each order a spatial derivative, each derivative a
  factor of k. [Phy]
- Spherical harmonics: order-n reaches (n+1)², the number of harmonics up to order n. [Ana, Hear]
- Oscillator Q: a high-Q oscillator stores much energy per cycle and is narrowband; a
  superdirective array stores reactive energy in its near field and is narrowband and fragile.
  [Phy]
- Needle ellipse (C33); eigen-cliff (C34); inverting a nearly singular matrix. [Ana, Txt, Hear]
- Subtracting nearly equal large numbers: huge alternating weights; the wanted signal is the
  small difference; the mics' independent hiss is not cancelled. [Txt, Hear]
- Evanescent, non-radiating parts that cost energy without carrying sound. [Hear, Phy]
- Reciprocity: the same weights as a transmitter drive sources that nearly cancel and radiate
  almost nothing (C21): inefficient radiator ↔ noisy receiver. [Txt, Phy]
- Mismatch: a 1% gain error between two mics 1 cm apart at 250 Hz is about a fifth of the
  signal difference (kd = 0.046); at 100 Hz (kd = 0.018) more than half. (check against a full
  mismatch model) [Txt]

**The head**
- A two-element array with a sphere between (C38). [Phy, Hear]
- Two mics with a frequency-dependent delay and gain between them; an HRTF = the head's own
  filter per direction. [Hear]
- Cone of confusion = axial symmetry of a line (C40). [Phy, Hear, Txt]
- Pinna = a tiny reflector making direction-dependent notches above ~5 kHz: a comb filter
  again (C42). [Phy, Hear]

**Adaptive nulling** [Hear]
- Minimising energy with one constraint (Lagrange); projecting the noise direction out
  (orthogonal complement); a ball rolling downhill in β.

---

## 5. The math

In order of introduction. Every wave idea must be introduced (the viewer has oscillators and
complex exponentials, not waves). "Do not belabor the Fourier transform: the new content is
only that the variable is sin θ/λ and the transform pairs they know are patterns." [Txt]

**M1. A wave (bridge from the oscillator).** [Phy, Txt]
- p₀(t) = A cos ωt (callback: x'' = −ω²x and its solution) → sound moves at c, so the air at r
  does now what the cone did r/c ago: p(r, t) = A cos ω(t − r/c) → ωr/c = kr, k = ω/c = 2π/λ,
  λ = c/f.
- Picture changes [Txt]: a dot pumps with a turning phasor beside it; rings leave, a probe at r
  copies the cone late; freeze, ruler on the crest spacing (34.3 cm at 1 kHz = 343 m/s × 1 ms).
- Worked: 1 kHz → 1 ms, 34 cm; 10 kHz → 3.4 cm; 100 Hz → 3.4 m. A 17 cm path difference at
  1 kHz is 0.496 λ (half a wave, 180°); 8.5 cm is 89° late [Txt]. 1 cm is 29 µs, 0.18 rad at
  1 kHz [Hear].

**M2. 1/r, intensity, dB.** [Phy, Txt]
- Power spreads over 4πr², so I ∝ 1/r², p ∝ 1/r; I = p²_rms/(ρc); dB = 10 log₁₀ (intensity
  ratio) = 20 log₁₀ (pressure ratio); +6 dB twice the pressure, +3 dB twice the power; doubling
  r → −6 dB (a meter). Rings fade as they grow.

**M3. Going complex.** [Phy, Txt]
- cos x = (e^{ix} + e^{−ix})/2 (Euler callback), so p = Re[(A/r) e^{iωt} e^{−ikr}]. Reason: a
  delay becomes a multiplication by e^{−ikr}; every source of the same tone shares e^{iωt}, so
  drop it and keep the frozen arrow; adding delayed cosines is adding arrows.

**M4. Far field, with the reason for each drop.** [Phy, Ana, Txt]
- Law of cosines: rₙ² = r₀² + xₙ² − 2r₀xₙ sin θ → Taylor √(1+ε) ≈ 1 + ε/2 − ε²/8 →
  rₙ ≈ r₀ − xₙ sin θ + xₙ² cos²θ/(2r₀) (three coloured terms: distance, staircase step, small
  curl).
- Drop the curl when its phase k(L/2)²/(2r₀) < π/8 (sag below ~λ/8): r₀ > 2L²/λ (Fraunhofer).
- Keep 1/r₀ in amplitude but not in phase: xₙ changes the amplitude by the fraction xₙ/r₀
  (tiny) but the phase by kxₙ radians (large). All arrows the same length, only angles differ.
- Phase step between neighbours ψ = kd sin θ.
- Worked: 1.2 m array, 1 kHz: 8.4 m; headband 0.17 m at 4 kHz: 0.67 m; 0.15 m at 8 kHz: 1.05 m
  [Txt]. L = 20 cm at 4 kHz: 0.93 m [Phy]. 2 m line at 2 kHz: 47 m; 15 cm at 2 kHz: 26 cm [Ana].
  So a talker 1 m from a headband is far field at speech frequencies but at the edge / inside
  at ≥ 4–8 kHz [Phy, Ana, Txt] (the lenses differ in emphasis; both hold, by frequency).

**M5. Two sources.** [Phy, Ana, Txt]
- p ≈ (A/r)e^{−ikr₁}(1 + e^{−ikd sin θ}); |1 + e^{−iφ}|² = 2 + 2cos φ = 4cos²(φ/2), so
  |1 + e^{iψ}| = 2|cos(ψ/2)|; silence where d sin θ = (m + ½)λ.
- Worked: d = 1 m, 1 kHz: sin θ = 0.1715, 0.5145, 0.8575 → 9.9°, 31.0°, 59.0° [Txt]. d = λ/2:
  maximum broadside, only nulls at ±90° along the line (a peanut, cos((π/2) sin θ)); out of
  step, the opposite (endfire maximum) [Phy, Ana]. d = λ: also a full lobe at ±90° (first
  grating lobe) [Ana, Txt].
- Energy check: at d = λ/2 |1 + e^{−iφ}|² averages 2 over all directions but peaks at 4: the
  first sighting of the paint budget [Txt].

**M6. N sources: a geometric series.** [Phy, Ana, Txt, Hear]
- S(θ) = Σₙ wₙ e^{inψ}; with wₙ = 1, S = Σ zⁿ, z = e^{iψ} (arrows are powers of one unit
  complex number) = (1 − zᴺ)/(1 − z) (callback: geometric series).
- Half-angles: 1 − e^{iNψ} = −2i e^{iNψ/2} sin(Nψ/2) (chord = 2 sin(half the angle)) →
  S = e^{i(N−1)ψ/2} sin(Nψ/2)/sin(ψ/2); AF = S/N, |AF| = |sin(Nψ/2)|/(N|sin(ψ/2)|).
- Same with no algebra: equal chords on a circle of radius ρ = 1/(2 sin(ψ/2)); resultant =
  2ρ sin(Nψ/2) (C6, C7).
- Peak N at ψ = 0; nulls at ψ = 2πm/N where z is an N-th root of unity other than 1 (closed
  regular polygon; octagon vertices = 8th roots of unity).
- Worked, 1 kHz demo array (N = 8, d = λ/2, ψ = π sin θ) [Txt]: first null sin θ = ¼ → 14.5°;
  half-power width 12.8° (numerical); first sidelobe 0.229 (−12.8 dB); continuous limit 0.217
  (−13.3 dB); "diameter" estimate 1/(8 sin(3π/16)) = 0.225, viewer-checkable.
- Worked, N = 16 at λ/2: first null sin θ = 1/8 → 7.2° [Ana]; half-power ≈ 6° [Ana].

**M7. First null and beam width.** [Phy, Ana, Txt, Hear]
- Nψ/2 = π → kd sin θ = 2π/N → sin θ₁ = λ/(Nd) = λ/L; small: θ ≈ λ/L rad. Half-power width
  ≈ 0.886 λ/L rad ≈ 51°·λ/L (0.89 [Hear]).
- Worked: L = 20 cm: 1 kHz λ/L = 1.7 > 1, no null at all; 4 kHz λ/L = 0.43, null at 25°; 8 kHz
  12° [Phy]. L = 18 cm broadside at 1 kHz: λ/L = 1.9, no null in real space, no beam [Hear].
  10° beam at 1 kHz needs L ≈ 2 m [Hear]. Woofer (L ≈ 0.3 m) at 100 Hz: λ/L = 11, no beam; at
  4 kHz 0.29 → 17° (as a line) [Txt]. 2 m concert line: first null ≈ 59° at 200 Hz vs 5° at
  2 kHz, the bass still goes everywhere [Ana]. Doorway 1 m: sound at 343 Hz λ/L = 1, spreads into
  the room; light 500 nm: 5 × 10⁻⁷ rad; a 1 mm pinhole for light: 0.5 mrad [Txt].

**M8. Continuous line → sinc → Fourier transform of the aperture.** [Ana, Txt, Phy]
- N → ∞, d → 0, Nd = L: S/N → (1/L)∫_{−L/2}^{L/2} e^{ikx sin θ} dx = sin(πLu/λ)/(πLu/λ), u =
  sin θ (the arc's chord over arc length). First sidelobe 0.217 = −13.3 dB; Δ(sin θ)_½ ≈
  0.886 λ/L.
- With weights: AF(θ) = (1/L)∫ a(x) e^{ikx sin θ} dx = Fourier transform of a(x) at spatial
  frequency u = sin θ/λ; visible region |u| ≤ 1/λ. Callbacks: rect ↔ sinc; shift theorem;
  windows (rect → Hann: sidelobes to about −31 dB, main lobe doubles).
- Discrete: AF(ψ) = Σ wₙ e^{inψ} is the DTFT of the weights; sampled at ψ_m = 2πm/N it is the
  DFT (C20).
- Pattern multiplication: an array of identical elements = element pattern × array factor,
  because the aperture is one element convolved with a comb of points (convolution theorem)
  [Ana].
- Sidelobe decay and smoothness: a jump in a(x) → sidelobes ∝ 1/u; a kink → 1/u²; Hann → 1/u³
  (Riemann–Lebesgue with integration by parts; one line) [Ana].

**M9. The array polynomial (Schelkunoff).** [Ana]
- AF(z) = Σ aₙzⁿ, z = e^{iψ}; |AF| = |a_{N−1}| ∏|z − z_k|. Uniform: roots are the N-th roots of
  unity except 1. Visible arc ψ ∈ [−kd + β, kd + β] (length 2kd).
- Polynomial multiplication = convolution of weights: (1, 1) * (1, 1) = (1, 2, 1), the binomial
  array: |AF| = cos²(ψ/2), no sidelobes, a double root at z = −1; (1, 3, 3, 1) likewise.

**M10. Steering is the shift theorem.** [Phy, Ana, Txt, Hear]
- wₙ = e^{−inβ} → S(ψ) = Σ e^{in(ψ − β)} = S₀(ψ − β) (multiply by e^{iat} ↔ shift); peak where
  ψ = β, sin θ₀ = β/(kd); β = kd sin θ₀ = ωτ, τ = d sin θ₀/c: a phase ramp is a delay ramp at one
  frequency; ψ = kd(sin θ − sin θ₀) (endfire-convention form ψ = kd(cos θ − cos θ₀) [Hear]).
- True delays steer every frequency at once; phase shifts only one (beam squint): sweep f, the
  phase-steered beam wanders, the delay-steered one holds.
- Width in u unchanged, so Δθ ≈ Δu/cos θ₀ ≈ 0.886 λ/(L cos θ₀).
- Worked: demo array 12.8° at broadside → about 25.6° steered to 60° (valid while narrow);
  delays to steer it to 30°: τ = 0.1715 × 0.5/343 = 0.25 ms per element [Txt].

**M11. Delay-and-sum in time = an FIR filter.** [Txt, Phy, Ana]
- Off-axis click: mic n hears δ(t − nτ), τ = d sin θ/c; h(t) = Σ δ(t − nτ); H(ω) = Σ e^{−iωnτ}, the
  geometric series of M6 with ψ = ωτ; callback: the N-tap moving average, |H| =
  sin(Nωτ/2)/(N sin(ωτ/2)); low ω passes, high ω cut: off-axis sound is dull.
- Worked: headband array (d = 2.14 cm), source at 90°: τ = 62.5 µs; first notch where Nωτ = 2π
  → f = 1/(Nτ) = 2 kHz; a talker to the side comes through the broadside headband nearly
  unchanged below ~1 kHz [Txt].
- Continuous version at fixed angle: silences at f = mc/(L sin θ); L = 1 m at 30°: every
  686 Hz; discrete elements repeat it (a comb) [Ana].

**M12. Coherent vs incoherent sums.** [Hear, Phy]
- N aligned arrows: length N, power N²; N random arrows: power N on average; SNR gain N
  (10 log₁₀ N: 9 dB for 8 mics). Callback: variances of independent variables add.

**M13. Visible region and grating lobes = aliasing.** [Phy, Ana, Txt, Hear]
- AF is periodic (2π in ψ, λ/d in u; a DTFT is periodic; Poisson summation for a sampled
  aperture [Ana]); real directions u ∈ [−1, 1] ↔ ψ ∈ [−kd, kd]; a second main lobe enters when
  kd(1 + |u₀|) ≥ 2π; no grating lobe if d < λ/(1 + |sin θ₀|); any steering d ≤ λ/2 (Nyquist:
  sample twice per period); broadside only d < λ.
- Worked: steering to 60°: d < 0.536 λ; headband (2.14 cm) alias-free for every steering up to
  8.0 kHz, broadside to 16 kHz; demo array at 2 kHz (d = λ): lobes at ±90°; at 4 kHz (d = 2λ):
  u = ±½, ±1 → ±30°, ±90° [Txt]. 8 kHz → d < 2.1 cm [Phy]. d = 2 cm aliases above 8.6 kHz [Ana].
  18 cm pair: fine below 953 Hz [Hear].

**M14. The directivity factor and Archimedes.** [Phy, Ana, Txt]
- D = I_max/⟨I⟩ (peak over average). Bridge: directions are points on a unit sphere; solid
  angle is area on it; all directions = 4π (callback: sphere area 4πr²); D = 4π I_max/∮ I dΩ;
  DI = 10 log₁₀ D; omni D = 1.
- Hat box: the band between heights u and u + du has area 2π du, like the cylinder; so u is
  uniform on [−1, 1]: ∮ I dΩ = 2π∫₋₁¹ I du, ⟨I⟩ = ½∫ I(u) du.
- Beam solid angle Ω_A ≈ 4π/D: a D = 10 beam covers a tenth of the sky [Phy].

**M15. D = N at half-wave spacing.** [Phy, Ana, Txt]
- Route 1 (Parseval) [Txt]: d = λ/2 → ψ = πu runs over [−π, π] once: ⟨|S|²⟩ =
  (1/2π)∫|Σwₙe^{inψ}|² dψ = Σ|wₙ|² = N; D = N²/N = N.
- Route 2 (cross terms) [Phy]: ∮|Σe^{i(...)}|² dΩ = Σ_mn 4π sinc(kd(m − n)); at kd = π every cross
  term is sin(π(m − n)) = 0, so the integral is 4πN; D = N, *for any steering angle*;
  callbacks: orthogonality of sines, the DFT.
- Route 3 (Cauchy–Schwarz) [Ana, Txt]: R = I, D = |w·a|²/|w|² ≤ |a|² = N, equality at w = a.
- Worked: 8 → 9.0 dB; 16 → 12 dB.

**M16. Long lines and apertures.** [Phy, Ana, Txt, Hear]
- Continuous line: ⟨|P|²⟩ ≈ ½(λ/L) (sinc² has area λ/L in u) → D ≈ 2L/λ broadside (fan beam);
  check: L = Nλ/2 gives N [Txt, Phy]. Endfire D ≈ 4L/λ (pencil); Hansen–Woodyard ≈ 1.8× more
  [Phy] (≈ 7.2 L/λ [Ana]). Ordinary endfire first null θ = arccos(1 − λ/L): 60° for L = 2λ, 41°
  for 4λ [Txt].
- Flat aperture D ≈ 4πA/λ² (piston (ka)²); same formula as antenna gain and telescope
  collecting area [Phy, Ana].
- Worked: L = 20 cm broadside: 1 kHz 1.2 (nothing), 4 kHz 4.7 (6.7 dB), 8 kHz 9.3 (9.7 dB)
  [Phy]; same for the headband at 8 kHz: 2(0.1715)/0.0429 = 8 [Txt]. 2 m line at 2 kHz: D ≈ 23
  (13.7 dB) [Ana]. 20 cm dish at 4 kHz: D ≈ 54 (17 dB); a 50 cm parabolic mic beams only above
  ≈ 700 Hz [Phy]. 16 elements at λ/4: D ≈ 8 ("elements don't count, length counts") [Ana].

**M17. Simple patterns and the best first-order mic.** [Phy, Ana, Txt, Hear]
- Using ⟨u²⟩ = 1/3 (uniform u; ∫cos²θ dΩ/4π = 1/3, ∫cos θ = 0): figure-8 u: D = 3 (4.8 dB);
  cardioid (1 + u)/2: ¼ + 1/12 = 1/3 → D = 3 (4.8 dB); g = α + (1 − α)cos θ: ⟨g²⟩ = α² + (1 − α)²/3,
  D = 1/(α² + (1 − α)²/3).
- The viewer's calculus: dD/dα = 0 → 2α − 2(1 − α)/3 = 0 → α = ¼: hypercardioid ¼ + ¾u,
  ⟨⟩ = 1/16 + 3/16 = ¼ → D = 4 (6.0 dB), the best two mics can do. Supercardioid α ≈ 0.366:
  3.73 (5.7 dB) [Hear].
- Convention note: here u is the cosine from the axis (endfire); say so when switching from
  the broadside θ [Txt].

**M18. Two mics make a cardioid (differential = derivative).** [Phy, Ana, Txt, Hear]
- Plane wave from θ (from the axis): rear mic hears it later by d cos θ/c; delay the rear by T
  and subtract: Y(ω) = 1 − e^{−iω(T + d cos θ/c)}; |Y| = 2|sin((ωT + kd cos θ)/2)| [Hear].
- Small ω (callback e^x ≈ 1 + x): |Y| ≈ ω(T + d cos θ/c) = kd(cT/d + cos θ) → first-order
  pattern α + (1 − α)cos θ with α = cT/(cT + d).
- cT = 0: figure-8; cT = d/3: hypercardioid; cT = d: cardioid 1 + cos θ.
- Factor kd = ωd/c: output ∝ ω (callback: a difference ≈ a derivative; d/dt ↔ iω).
- Bridge case [Phy]: λ/4 apart with a quarter-period delay: |AF| = 2|cos(π(cos θ − 1)/4)|, a heart
  with an exact null behind: arrays → differential mics.
- Second order (difference of differences): (cT/d + cos θ)², D up to 9; order n: (n + 1)²; N mics
  endfire as d → 0: D → N² (Uzkov 1946): 2 → 4, 3 → 9 (9.5 dB), 4 → 16 (12 dB). Each order
  another 6 dB/oct of bass.
- Worked bare-difference sensitivity, d = 1 cm: 100 Hz −34.7 dB, 250 Hz −26.8 dB, 1 kHz
  −14.7 dB, 4 kHz −2.7 dB below one mic (before EQ; with EQ they become noise) [Txt]. Front
  response 2 sin(kd) ≈ 0.36 at 1 kHz, 1 cm [Hear].

**M19. The cost: white-noise gain.** [Phy, Ana, Txt, Hear]
- Each mic adds independent hiss: noise power out ∝ wᴴw; WNG = |wᴴa|²/(wᴴw) (signal gain over
  uncorrelated-noise gain) ≤ N (Cauchy–Schwarz again), reached by delay-and-sum.
- Cardioid pair: (2 sin kd)²/2 [Phy]; first-order pair ≈ 2(kd)² for small kd [Ana];
  equalised-to-unity self-noise power 2/(2 sin kd)² [Hear]. Falls 6 dB/oct toward the bass
  (12 dB/oct for second order).
- Worked (conventions differ slightly, cardioid vs hypercardioid; check before narrating):
  - d = 1 cm (cardioid): 2 kHz −6 dB; 200 Hz −26 dB [Phy].
  - d = 1.2 cm: kd ≈ 0.11 at 500 Hz, WNG ≈ 0.024 ≈ −16 dB; 100 Hz ≈ −30 dB [Ana].
  - d = 12 mm cardioid noise rise: +22 dB at 250 Hz, +16 at 500, +10 at 1 kHz, +4 at 2 kHz, ~0
    at 4 kHz; hypercardioid ~3.5 dB worse at each (computed) [Hear].
  - d = 1 cm endfire hypercardioid (D ≈ 4): WNG −15.3 dB at 1 kHz, −27.3 dB at 250 Hz
    (computed) [Txt].
- Against diffuse babble the beamformer's gain is D; against uncorrelated mic noise it is WNG;
  the whole design is the trade between them [Phy].

**M20. D is a ratio of quadratic forms (the linear algebra payoff).** [Txt, Ana, Hear, Phy]
- Steering vector a(u)ₙ = e^{ikxₙu}; output S = wᴴa (a dot product: the 8 arrows become a column
  vector).
- Numerator I_max = |wᴴa₀|² = wᴴ(a₀a₀ᴴ)w (rank-one outer product); denominator ⟨|wᴴa|²⟩ =
  wᴴ⟨aaᴴ⟩w = wᴴRw; R_mn = ½∫e^{ik d_mn u} du = sin(k d_mn)/(k d_mn) (the hat box again; diffuse
  coherence Γ/B).
- D(w) = wᴴa₀a₀ᴴw / wᴴRw (Rayleigh quotient callback). d = λ/2: R = I → Cauchy–Schwarz → D ≤ N at
  w = a₀ (delay-and-sum, matched filter). R ≠ I: max D = a₀ᴴR⁻¹a₀ at w ∝ R⁻¹a₀; change of basis
  R^{−½} whitens it back to Cauchy–Schwarz. As d → 0 endfire: max D → N² (Uzkov).
- The denominator is also the total power the array radiates as a transmitter (R_mn = how much
  source n's pressure pushes on source m) [Txt].
- Numbers: 2 mics, 12 mm, 1 kHz: Γ₁₂ = 0.992, eigenvalues 1.992 and 0.008, condition ≈ 250
  (computed) [Hear]; generally 1 ± sinc(kd) [Ana].
- Eigen form [Txt]: R = Σλᵢvᵢvᵢᴴ; w = R⁻¹a₀ = Σ(vᵢᴴa₀/λᵢ)vᵢ: the cliff directions get 1/λᵢ.
  Cliffs (computed): N = 16, L = 2λ: 4.00, 3.99, 3.85, 2.91, 1.08, 0.16, 0.011, 0.0005, ...;
  N = 8, L = λ/2: 6.28, 1.63, 0.085, 0.0014, then below 10⁻⁴; each step down costs a factor
  20–60.
- MVDR: minimise wᴴRw subject to wᴴa = 1 (Lagrange, one line): w = R⁻¹a/(aᴴR⁻¹a) [Phy, Hear].

**M21. Diagonal loading (the one knob).** [Ana, Txt, Hear]
- w ∝ (R + μI)⁻¹a (callback: ridge regression / Tikhonov, "add εI to a matrix you can't
  trust"); μ = 0 superdirective (max D), μ → ∞ delay-and-sum (max WNG); the curve (WNG(μ), D(μ))
  is the whole trade in one line.
- Worked headband (computed) [Txt]: delay-and-sum broadside D = 1.29 (1.1 dB) at 1 kHz, 2.20
  (3.4 dB) at 2 kHz, 4.16 (6.2 dB) at 4 kHz, 8 (9.0 dB) at 8 kHz; endfire 2.20 (3.4 dB) at 1 kHz,
  4.16 at 2 kHz, 8.0 at 4 kHz. Optimum: endfire at 1 kHz D = 63 (18.0 dB), near N² = 64, but
  WNG −108 dB (impossible); broadside 4.8 (6.8 dB). Constrained endfire at 1 kHz: DI 9.4 dB at
  WNG ≥ 0 dB, 11.3 dB at ≥ −10 dB, 12.4 dB at ≥ −20 dB; at 500 Hz: 6.9 / 9.4 / 10.4 dB.
  Broadside at 1 kHz with WNG ≥ 0 dB: 3.2 dB. Endfire wins on a small array.
- Worked endfire pair [Txt]: 2 mics, any small spacing: delay-and-sum D ≈ 1; optimum → 4.

**M22. Two-source power with coupling.** [Phy, Txt]
- P(d) = 2P₀(1 ± sin kd/kd); in step and touching 4P₀; out of step and close ≈ 2P₀(kd)²/3
  (w = (1, −1): 2 − 2 sinc(kd) ≈ (kd)²/3).
- Worked: a woofer's front and back 20 cm apart at 50 Hz: kd = 0.18 → the antiphase pair
  radiates 0.0028 of the in-phase pair (−25.5 dB): why a bare loudspeaker has no bass and lives
  in a box [Txt].

**M23. The piston.** [Phy, Ana, Txt]
- 2-D aperture P = ∫∫_disc e^{ikx sin θ} dA = 2J₁(ka sin θ)/(ka sin θ) (stated, not derived: "the
  round sinc"); first null ka sin θ = 3.83 (sin θ = 0.61 λ/a); large ka: D ≈ (ka)²; optics
  callback: Airy disc, 1.22 λ/D.
- Worked: beams once ka > 1: a = 10 cm above ~550 Hz, a = 1.25 cm tweeter above ~4.4 kHz [Ana];
  10 cm radius first null appears above ≈ 2.1 kHz [Phy]; 30 cm woofer (a = 15 cm): ka = 0.27 at
  100 Hz (omni), 2.75 at 1 kHz (gentle beam, no null), 11.0 at 4 kHz (null at 20.4°, D ≈ 120)
  [Txt]; woofer vs tweeter at 3 kHz: 25 cm cone ka ≈ 6.9 (null near 34°) vs 2.5 cm ka ≈ 0.69
  [Ana]; 10 cm radius at 200 Hz ka = 0.37 (sphere), at 8 kHz ka = 15 (pencil) [Phy]; mouth
  (~2 cm): 500 Hz ka ≈ 0.18, 8 kHz ka ≈ 2.9: why "s" disappears when someone turns [Phy].

**M24. The size bound.** [Hear, Phy]
- Fields inside a sphere of radius a carry modes up to n ≈ ka with reasonable noise; order n
  gives at most (n + 1)², so D ≲ (ka + 1)² (cf. Harrington (ka)² + 2ka). A rough ceiling, not a
  theorem to the decimal.
- Worked head (a = 9 cm, computed): 500 Hz 3.3 (5.2 dB); 1 kHz 7.0 (8.5 dB); 2 kHz 18.5
  (12.7 dB); 4 kHz 58 (17.6 dB). Earcup (a ≈ 4 cm): 1 kHz 3.0 (4.8 dB); 4 kHz 15.5 (11.9 dB).
- Chu's limit for small antennas: Q ≳ 1/(ka)³ (the high-Q face) [Phy].

**M25. Adaptive null.** [Hear]
- y = C_F − βC_B, C_F = (1 + cos θ)/2, C_B = (1 − cos θ)/2; null at cos θ = (β − 1)/(β + 1):
  β = 0 → 180°, β = 1 → 90°. Minimise E|y|²: β = Re E[C_F C_B*]/E|C_B|² (one-variable least
  squares).

**M26. Critical distance.** [Hear]
- r_c ≈ 0.057√(DV/T60) (Sabine). 50 m³, 0.5 s: 0.57 m omni, 1.14 m hypercardioid; restaurant
  300 m³, 0.8 s: 1.10 m omni (computed).

**M27. Reciprocity.** [Phy, Txt, Hear]
- G(x, y) = G(y, x) (stated, not derived); the source-to-mic transfer matrix and the
  mic-as-source matrix are transposes; weights w sending = conj(w) listening.

**M28. The head.** [Phy, Ana, Txt, Hear]
- Far ear's extra path a sin θ (straight) + aθ (around): ITD = (a/c)(θ + sin θ) (Woodworth);
  max (0.0875/343)(π/2 + 1) = 656 µs ≈ 0.66 ms; small angle ITD ≈ 2aθ/c, 1° ≈ 9 µs [Hear].
- Phase ambiguous once ITD > half a period: f > 1/(2 × 656 µs) ≈ 760 Hz (the ears' Nyquist;
  fully ambiguous near 1.5 kHz) — callback to grating lobes [Txt].
- Shadow needs ka > 1: f > c/(2πa) ≈ 620–624 Hz.
- Duplex split around 1–1.5 kHz (measured psychoacoustic values; check before narrating)
  [Txt].

**Callbacks at a glance** (where the viewer already owns it)
- ODEs: oscillator solution cos ωt now with a delay (M1); Euler (M3); Taylor / e^x ≈ 1 + x (M4,
  M18); difference ≈ derivative, d/dt ↔ iω, EQ = integrator, a first-order low-pass with e^{−t/τ}
  impulse response (their integrating factor) [Hear]; Q, stored energy and bandwidth
  (superdirectivity) [Phy]; coupled oscillators and normal modes (Ormia; mutual radiation
  impedance) [Hear, Phy]; proximity effect as a 1/(ikr) term [Hear]. [Phy, Ana, Txt, Hear]
- Linear algebra: dot product (S = wᴴa; gradient mic); Cauchy–Schwarz; Rayleigh quotient;
  generalised eigenproblem; change of basis (element ↔ beam space; R^{−½} whitening); condition
  number; ridge regression; null space / rank (N mics, N − 1 nulls); symmetric matrix
  (reciprocity); circulant matrix eigenvectors = Fourier modes (circular arrays) [Ana].
  [Phy, Ana, Txt, Hear]
- Fourier: geometric series; roots of unity; DTFT/DFT/FFT; shift theorem; Parseval; windows and
  leakage; Nyquist and aliasing; uncertainty; FIR moving average; convolution theorem (pattern
  multiplication); Poisson summation; Dirichlet kernel and Gibbs; Slepian's 2WT. [Phy, Ana, Txt,
  Hear]
- Calculus: dD/dα = 0 for the hypercardioid; Riemann–Lebesgue for sidelobe decay; Archimedes'
  hat box. [Ana, Txt]
- Probability: coherent vs random-walk sums; diffuse noise as random from every direction, its
  coherence sinc(kd) an average over the sphere. [Hear, Ana]

---

## 6. Cases

**Two sources** [Phy, Ana, Txt]
1. λ/2 apart in step: maximum broadside, nulls along the axis (a peanut). Out of step: the
   opposite (endfire maximum). λ apart: four lobes, the first grating-lobe pair. 2λ: three lobes
   (per side). [Phy, Ana, Txt]
2. λ/4 apart with a quarter-period delay: a heart with an exact null behind: the bridge from
   arrays to differential mics. [Phy, Ana]

**Arrays**
3. One point source (N = 1): the chain is one arrow, omni at every frequency. [Ana]
4. N = 2, 4, 8, 16 at fixed d = λ/2: width halves, D doubles. [Txt]
5. 16 speakers at λ/2: 7.2° first null, −13.3 dB sidelobe, D = 16. Same 16 at λ/4: the visible
   arc covers half the circle, half the roots invisible, D ≈ 8 ("elements don't count, length
   counts"). Same 16 at 1.5λ: grating lobes; D stays about N but energy is shared among copies.
   [Ana]
6. The 1 kHz demo array at 250 Hz, 1, 2, 4 kHz (C14). [Txt]
7. Steering to 0°, 30°, 60°, 90°: the beam fattens toward endfire; at endfire a cone round the
   axis; the broadside pattern is a disc, not a pencil (rotational symmetry); ordinary endfire
   first null arccos(1 − λ/L), D ≈ 4L/λ. [Phy, Txt]
8. A plane wave grazing at endfire vs 0°: the steered-beam fattening. [Ana]
9. Tapers: rect, triangle, Hann; binomial (1, 2, 1) and (1, 3, 3, 1): no sidelobes at all, wider
   beam. [Txt, Ana]
10. Random spacing (8 elements scattered over 1.37 m): no grating lobes even when sparse, but a
    raised sidelobe floor (tests the sum and the aliasing rule). [Txt]
11. ±1 alternating weights at tiny spacing: a beam that "should" exist, and the invisible-region
    spike it needs. [Ana]
12. The near field: the same 8-element array listened to at 1 m vs 20 m. [Txt]

**Loudspeakers and everyday sources**
13. Woofer vs tweeter: same 10 cm radius at 200 Hz (sphere) and 8 kHz (pencil) [Phy]; 25 cm vs
    2.5 cm at 3 kHz [Ana]; 30 cm woofer at 100 Hz, 1 kHz, 4 kHz [Txt]: same formula, opposite
    verdicts. [Phy, Ana, Txt]
14. A human mouth (~2 cm radius) for vowels and sibilants: why "s" disappears when someone
    turns. [Phy]
15. Concert line arrays: a tall stack beams vertically and is wide horizontally [Phy]; 2 m at
    200 Hz vs 2 kHz: first null 59° vs 5° [Ana]; they live in the near field [Ana].
16. The bare woofer (antiphase front/back pair) and why it needs a box. [Txt]
17. Cupping a hand: a ~10 cm dish, a few dB above ~1–2 kHz. Parabolic sports mic: no beam at
    200 Hz, a strong one at 4 kHz. [Phy]

**Microphones and hearing devices**
18. Headband line of 8 mics across ~17–20 cm at 500 Hz, 1, 4, 8 kHz: from nothing to a beam;
    spacing 2.86 cm (Phy's 20 cm version) is λ/2 at 6.0 kHz, so steered beams grow grating lobes
    above that, broadside ones only from 12 kHz [Phy]; broadside vs endfire numbers (M21) [Txt];
    four mics across 18 cm broadside: L/λ ≈ 0.5 at 1 kHz, D ≈ 1–2; at 4 kHz L/λ ≈ 2, D ≈ 4;
    endfire does better per cm [Ana]. [Phy, Ana, Txt]
19. Two omni mics 1–1.2 cm apart as a cardioid at 100 Hz, 1 kHz, 4 kHz (8 kHz): shape fixed, hiss
    price from −30 dB to near 0 dB; alias above ~14 kHz. [Txt, Ana]
20. Hearing aid: two mics ~10–12 mm apart, first-order adaptive differential; hypercardioid
    falling apart below ~300 Hz; DI on the head a few dB, typically 3–5 dB (approx., check);
    "bass omni" below a few hundred Hz. [Phy, Hear, Ana]
21. Earbud stem: two mics endfire toward the mouth; the near-field mouth gives a proximity boost
    far noise does not get. [Hear]
22. Two earcups 18 cm apart: broadside forward look, aliasing above ~950 Hz, head shadow in
    between; binaural beamformers linking both sides (approx., check product claims). [Hear]
23. Hearing glasses: 4 mics along each temple (~7–8 cm), endfire forward; DI ~7–10 dB in the upper
    speech band (approx., check). [Hear]
24. Spherical array (Eigenmike-style, 32 mics on an 8.4 cm sphere, order 4): a head-sized rigid
    sphere, so its numbers are the head's numbers. [Hear]
25. Studio mics: cardioid, super-, hyper-, figure-8 ribbon (a true gradient mic; proximity
    effect = bass boost from the near field's 1/r curvature). [Hear]
26. A single interferer behind (vacuum cleaner, TV) vs diffuse babble: nulls win the first, D
    wins the second. A cocktail party: talker at 0°, interferers at 40° and 70°: steer, null.
    [Hear, Txt]
27. Rooms: living room 50 m³ / 0.5 s; restaurant 300 m³ / 0.8 s (r_c ≈ 1.1 m omni). [Hear]

**Hearing and nature**
28. The human head: ITD 0.66 ms, ILD up to ~20 dB high at 90° (approx., check), minimum audible
    angle about 1° in front. [Hear, Txt]
29. Frequencies against the head: 300 Hz (head tiny), 1 kHz (about two heads), 4 kHz (half a
    head), 8 kHz (pinna scale). [Hear]
30. Bat at 50 kHz: λ = 6.9 mm, mouth ~5 mm: its call is a beam. Dolphin melon: a lens of fat. Owl
    facial disc: a dish. Barn owl's asymmetric ears: vertical ILD for elevation (approx.,
    check). Ormia: 0.5 mm, mechanically coupled (approx., check). [Phy, Hear]
31. Radio telescope arrays (VLA, VLBI): an aperture the size of the Earth. [Phy]

---

## 7. Connections

**Mathematics**
- Geometric series; roots of unity (nulls are N-th roots of unity). [Phy, Ana, Txt]
- Dirichlet kernel of Fourier partial sums: the same function; Gibbs overshoot ↔ the 9% /
  −13 dB edge behaviour of the box. [Ana]
- DTFT/DFT; the N delay-and-sum beams at λ/2 are DFT columns; a beam scan is an FFT across the
  mics (Butler matrix). [Phy, Ana, Txt]
- Shift theorem; Parseval; windows and leakage (Hann, Chebyshev) ↔ tapers and sidelobes.
  [Phy, Ana, Txt]
- Nyquist ↔ λ/2 spacing; aliasing ↔ grating lobes; Poisson summation ↔ sampled aperture,
  periodic pattern. [Ana, Txt, Hear]
- FIR moving-average filter: the array in space is the filter in time. [Txt]
- Uncertainty Δx·Δu ≥ const ↔ L·beamwidth ≥ λ; degrees of freedom 2L/λ = Slepian's 2WT.
  [Phy, Ana, Txt]
- Cauchy–Schwarz and the matched filter; Rayleigh quotient; generalised eigenproblem;
  ill-conditioning; Tikhonov / ridge (diagonal loading); MVDR as a constrained minimum.
  [Phy, Ana, Txt, Hear]
- Chebyshev polynomials (Dolph–Chebyshev arrays: equiripple, minimax). [Ana]
- Spherical harmonics: (n+1)² up to order n ↔ max directivity of order n; Ambisonics.
  [Phy, Ana, Txt]
- Bessel J₁ (piston, Airy), J₀ (ring array); circular arrays decompose into phase modes e^{inφ},
  the eigenvectors of a circulant matrix (rotational symmetry ⇒ Fourier modes). [Ana]
- Taylor expansion of √(r² − 2rx sin θ + x²): far field = first order. [Ana, Txt]
- Fresnel integrals and the Cornu spiral (near field). [Ana, Txt]
- Stationary phase / geometric optics: L/λ → ∞ turns beams into rays. [Ana]
- Archimedes' hat-box theorem. [Phy, Txt]
- Finite differences and derivatives. [Txt]
- Multipoles: monopole, dipole, quadrupole ↔ differential orders. [Phy]
- Probability: coherent vs random-walk sums; diffuse noise as an average over the sphere.
  [Hear]

**Physics and engineering**
- Optics: single slit (sinc), many slits / diffraction grating (grating lobes = its orders),
  Airy disc, telescope resolution 1.22 λ/D (Rayleigh criterion), Fraunhofer and Fresnel
  diffraction, Huygens, Babinet; why light goes straight and sound bends; why radio telescopes
  are kilometres wide; synthetic aperture. [Phy, Ana, Txt, Hear]
- Evanescent waves: total internal reflection; the near field of superdirective arrays. [Phy]
- Antennas and radio: gain = 4πA/λ², phased-array radar, 5G beamforming, Starlink flat dishes,
  Yagi (endfire), Harrington/Chu limits (Q ≳ 1/(ka)³), superdirective antennas abandoned for the
  same noise and loss reason. [Phy, Ana, Txt, Hear]
- Sonar, ultrasound imaging, seismic arrays. [Ana, Txt, Hear]
- Loudspeakers: woofers omni, tweeters beam (crossovers keep the tweeter small to stay omni where
  the woofer beams), concert line arrays (in the near field), the box (antiphase pair).
  [Ana, Txt]
- Megaphone, cupped hands, ear trumpet: making L bigger. [Ana, Phy]
- Mechanics: coupled oscillators pushing on each other (mutual radiation impedance); a marching
  band wheeling; a refracting wavefront. [Phy]
- Quantum: one photon through N slits gives the same sin(Nψ/2)/sin(ψ/2). [Phy]
- Microphones and devices: hearing aids (1 cm pairs, ~3–5 dB real-world SNR gain), cardioid
  studio mics, conference ceiling arrays, smart speakers (6–8 mic rings), ANC headphones
  (feed-forward mics already outside each cup), speakerphones. [Ana, Txt, Hear]

**Biology and hearing**
- Ears, pinnae, owl facial discs, bat calls, dolphin melons, Ormia's coupled eardrums.
  [Phy, Ana, Txt, Hear]
- ITD/ILD duplex theory (Rayleigh, 1907); cones of confusion; the pinna breaking them.
  [Phy, Txt, Hear]
- Binaural unmasking (BMLD, up to ~15 dB for a tone in noise with inverted phase at one ear,
  approx., check). [Hear]

---

## 8. Things to hear

1. **Walk around a source**: a voice, music or a sweep walking round a loudspeaker, or a talker
   turning: highs leave first; then the polar plot that explains it. Same sweep from the woofer
   vs the tweeter; a sweep heard standing 30° off a woofer-plus-tweeter. [Phy, Ana, Txt]
2. **Two speakers, one tone, a walk across** (binaural): loudness dips at the nulls (9.9°, 31°,
   59° for 1 m at 1 kHz); then a chirp, and the nulls sweep past. [Phy, Txt]
3. **The comb filter**: an array sum off-axis of noise or a voice, the "jet/flanger/phasey"
   sound; tilting the angle moves it; a slow sweep at a fixed off-axis angle dips into silences
   at f = mc/(L sin θ) (every 686 Hz for 1 m at 30°). [Phy, Ana]
4. **A steered beam passing over the listener**: a tone swelling and vanishing, a "whoosh" of
   loudness, faint sidelobes ticking by; pink noise swept past instead: dull off-axis, the bass
   survives. [Ana, Txt]
5. **The click smear**: an off-axis click through the array becomes 8 ticks so close they are a
   short buzz at 1/τ. [Txt]
6. **The Dirichlet buzz**: N equal harmonics in time make a pulse train whose waveform is the
   Dirichlet kernel; the beam is the same buzz in space; play it while the beam is on screen.
   [Ana]
7. **Spotlight / cocktail party**: a beam sweeping a ring of eight talkers, each voice coming
   forward in turn; three talkers through a single mic vs delay-and-sum headband vs endfire
   superdirective; one voice plus twenty babblers through omni → cardioid → hypercardioid →
   4-mic superdirective: the voice clears step by step, then hiss arrives on the last.
   [Phy, Txt, Hear]
8. **The noise cost**: a differential pair equalised flat in a quiet room: low rumbling hiss,
   rising as the beam is pushed more superdirective, as the pitch falls, or as d is turned
   down; wind turned into a roar (uncorrelated between mics). Superdirective too little
   regularised: the talker clean and a roar of hiss underneath. [Phy, Ana, Txt, Hear]
9. **Plus vs minus**: the sum of two close mics (just louder), the difference (thin, bass-light,
   directional), the difference equalised (full again, hissier); a voice walking round behind
   the pair disappears. [Hear, Txt]
10. **The null landing**: a vacuum cleaner circling behind drops out each time the null finds
    it. [Hear]
11. **Grating lobe**: a beam aimed at one talker that also lets in a second talker from one
    other direction, at high frequencies only; raise the frequency until a second beam swings
    onto the listener and a faded sound returns at full strength; a talker at 60° through the
    18 cm cross-head pair with a rising chirp fades in and out. [Phy, Ana, Txt, Hear]
12. **ITD**: a click or tone to both ears, then delayed 0.3, 0.6 ms (up to 0.66) in one ear: it
    jumps to the side; steps of 10 µs walk it across the head; at 2 kHz the same delays make it
    jump or blur (ambiguity). [Phy, Ana, Txt, Hear]
13. **Duplex**: a low hum and a high hiss from the side, heard through each ear in turn; ILD
    alone vs ITD alone with a low vs high tone (the low tone moves with ITD, the high with
    ILD). [Phy, Hear]
14. **Cone of confusion**: a sound circling the head; two sounds front and back with the same
    ITD and no pinna cue, indistinguishable; then with a head turn, obvious. [Phy, Hear]
15. **Near field**: a whisper close to an array vs the same far away; walking toward a long
    source, the on-axis loudness wobbles (the Cornu chord), then settles to a smooth 1/r.
    [Phy, Ana]
16. **Cue preservation**: a binaural beamformer that collapses to mono (voice clear but "inside
    the head") vs one that keeps the cues (clear and in front). [Hear]

---

## 9. Transitions

1. Two speakers (C1) → add six more → the field (C2): the rings multiply. [Txt]
2. The ripple tank / field zooms out until the rings are tiny; dark rays become spokes; a
   circle at the edge reads off brightness and becomes the polar plot; or the probe ring shrinks
   to a point per direction → the parallel rays of the staircase (C4). [Phy, Txt]
3. The staircase steps become arrows, handed head to tail into the chain (C6). [Txt]
4. The chain's tip-to-tail length leaves a trail that is the polar plot (C8). [Phy, Txt]
5. The chain straightens into the source line when θ returns to 0, and the line becomes the box
   a(x) of the Fourier window (C11). [Ana]
6. The polygon's vertices lift onto the unit circle: each arrow tip becomes a power zⁿ, the
   closed polygon becomes the roots of unity (C9). [Ana]
7. The visible arc on the circle unrolls into the window |u| ≤ 1/λ (both are "what real
   directions can see"). [Ana]
8. The polar plot spins about the array axis into a 3D balloon (a line array's pattern is a body
   of revolution; a cardioid trace spins into the mix-dial balloon) → painted on the sphere →
   hat-box bands unroll into the u-strip → paint budget. [Phy, Txt, Hear]
9. The strip widens past ±1 / is extended periodically → the window and the periodic row (C12).
   [Phy, Txt]
10. The periodic row sampled at the N null positions → the fan of DFT beams; the DFT matrix forms
    beside it. [Txt]
11. The beam coins roll back into the polar plot; zooming in on two elements turns it into the
    derivative mic. [Ana]
12. The fan's steering vectors stacked and averaged → the R heat map (C34). [Txt]
13. R with N = 2 → zoom into two dots → the cardioid (C27); the noise ellipse collapses as d
    shrinks and its needle direction is the (+1, −1) weight: the derivative mic again, seen as
    the needle. [Txt, Ana]
14. The flattening ellipse becomes the noise cliff: its thin direction is the low-frequency end
    of the curve. [Hear]
15. The row of sources shrinks to two dots and the dots slide together: arrays become
    differential pairs; P2's two dots multiply into eight tapes (more mics, spread out instead
    of squeezed). [Phy, Hear]
16. Time reverses: outgoing wavefronts run back into the array; transmit becomes receive; the
    whole video's sending results handed to the ear. [Phy, Hear]
17. A head circle grows round the two dots: the pair becomes the ears; the ITD becomes the delay
    τ that made the cardioid (the head's ITD is a very wide, very baffled two-mic pair); the
    Woodworth bead becomes the delay. [Phy, Ana, Txt, Hear]
18. The time-reversed beam lands on a head: the array shrinks and curls into two ears. [Hear]
19. Earcups appear on the head: the headphone sketch; the head grows mics round its band and
    becomes the lantern sphere (C35). [Txt, Hear]
20. The angle slider and the frequency slider swap places: the polar plot rotates 90° into the
    frequency response heard at a fixed angle (beam ↔ comb filter, u = f sin θ/c). [Phy, Ana]
21. The delay-and-sum time traces are the staircase of C4 turned 90°: hand off by rotation.
    [Txt]
22. The chain with the listener walking in from infinity twists into the Cornu spiral; walking
    out hands back the far field. [Ana]
23. The single source from the opening is replaced by the piston as N → ∞. [Phy]
24. The null sweeper zooms out into the critical-distance room: from one interferer to diffuse
    reverberation. [Hear]

---

## 10. Endings

1. **The ledger in one line**: beam ≈ λ/L, D ≈ 2L/λ, D = N at λ/2, D ≤ (n+1)² for order n at a
   noise cost of ~6n dB per octave (WNG ∝ (kd)^{2n}); width × D ≈ 2 (in u): "a beam is a Fourier
   pair with its source", with woofer, tweeter, telescope and head placed on it. "Size buys
   direction cheaply; cleverness buys it expensively." Or in words: direction is a sum of
   arrows; size in wavelengths sets the beam; squeezing below that is paid in hiss; the head
   already does half of it. [Phy, Ana, Txt, Hear]
2. **Back to the opening**: the friend turning away, now with the polar balloon round their
   mouth shrinking its finger as frequency falls (the dulling is the balloon) [Phy]; behind the
   speaker the viewer predicts the dullness and computes its corner frequency [Txt]; woofer and
   tweeter play again and the viewer predicts the side-step silence by computing ka [Ana]; two
   mics 1 cm apart can tell front from back, and the viewer says why and what it costs [Hear].
3. **The spotlight of hearing** landing on one talker in a crowd: the headphones as the video's
   machine; a listener at a party with their head's own pattern drawn faintly, the headphone
   beam on top, turning the head swings both, the target voice comes forward. [Phy, Hear]
4. **Reciprocity flip**: the speaker line from the opening becomes a line of microphones, all
   arrows reversed, the same beam now listening; nothing in the ledger changes; it lands on a
   headband. [Ana, Txt]
5. **The window of real directions**: everything outside it is what a beam costs. [Phy]
6. **"A beam is a debt that other directions pay"**: the balloon with its ghost sphere. [Phy]
7. **The unit circle**: a headphone array's few roots, its tiny visible arc at speech
   frequencies, and the one root placed exactly on the talker beside you. [Ana]
8. **The limit both ways**: L/λ → ∞ the beam becomes a ray and sound behaves like light; L/λ → 0
   everything is omni unless you take derivatives, and pay. The two ends of one sinc. [Ana]
9. **Scale**: zoom out from the ripple tank to radio telescopes on the Earth; or a light coda,
   the same chain of arrows from a telescope mirror: "your ear has a resolution limit for the
   same reason your telescope does". [Phy, Ana]
10. **The eigen-cliff**: the plateau is what size buys; the cliff is what noise buys; a hearing
    aid lives on the first step of the cliff. [Txt]
11. **The (ka + 1)² staircase** with the head drawn on it and the speech band shaded: "this is
    what fits on your head", the honest answer to "how directional can headphones be?" [Hear]
12. **The headphone sketch with its numbers**: the head with arrays on it, each array's polar
    pattern blooming as f rises. [Txt]
13. **The fan of DFT beams** all lit, each a hue, the listener sweeping a knob through them:
    hearing the room one direction at a time. [Txt]
14. **Ormia's seesaw** as coda: nature's smallest directional ear is a differential pair built
    from two coupled oscillators. [Hear]
15. **Silence, then one sound**: the voice alone, the room gone, as the beam closes on it.
    [Hear]

---

## Six strongest ideas from this group

1. **The curling phasor chain that draws the polar plot (C6–C8)** [Phy, Ana, Txt, Hear]: all
   four lenses converged on it independently; it derives the array factor, λ/L, nulls as closed
   polygons and the sinc as chord/arc by geometry the viewer can check, with no algebra needed.
2. **Hat box → paint budget → D = N by Parseval (C17, C18, M14–M15)** [Phy, Txt]: turns "a beam
   is borrowed, not made" into a line-by-line derivation from tools the viewer already owns
   (sphere area, Parseval), and the picture moves with every line.
3. **The periodic pattern seen through the window of real directions (C12, with C9/C11)**
   [Phy, Ana, Txt]: one picture explains steering (a shift), grating lobes (aliasing, Nyquist in
   space) and superdirectivity (energy in directions that do not exist).
4. **Two dots, one heart, and the noise cliff (C27, C31, M18–M19)** [Phy, Ana, Txt, Hear]:
   directivity without size by subtraction (a derivative, a dot product), priced exactly in
   hiss at 6 dB/octave; it is the headphone builder's main tool and carries real computed
   numbers.
5. **D as a Rayleigh quotient: the noise ellipse and the eigen-cliff, with diagonal loading as
   the one knob (C33, C34, M20–M21)** [Ana, Txt, Hear]: the linear-algebra payoff; explains why
   superdirectivity exists, why it is fragile, and how to trade it, with worked headband
   numbers (18 dB unconstrained at −108 dB WNG vs 9.4 dB at WNG ≥ 0).
6. **Delay-and-sum on traces = an FIR moving-average filter (C22, C23, M11)** [Phy, Txt, Hear]:
   the same geometric series heard in time answers the opening question (why a turned-away
   voice goes dull) and shows why true delays steer every frequency.
