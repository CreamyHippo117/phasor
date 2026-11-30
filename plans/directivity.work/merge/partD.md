# Merge, part D: cinematographer, musician, phasor expert, 2swap student

Lens tags: **[cin]** cinematographer, **[mus]** musician, **[phx]** phasor expert,
**[2sw]** 2swap student. Where two or more lenses had the same idea, the best wording is kept
and every lens is tagged; details only one lens gave are folded in with that lens's tag in
the line. "For the headphones" branches are left out (collected elsewhere). Flags kept as
written: **(checked)** = computed with NumPy by [phx] or checked by [2sw]; **[check]** /
**[doubt]** = [mus]'s flags; [sound] = [mus] says it works by ear.

Standing conventions offered by the lenses (apply to every picture below):
- Colour language [cin]: pressure field as a heat map of light (positive warm amber→white,
  negative cool teal→violet, zero black; brightness falls with distance like the sound);
  phase as the full hue wheel (an arrow's colour is its angle, for the whole video);
  frequency as a spectrum red (low) → violet (high), so stacked polar curves make a prism
  fan; intensity on the sphere as one gold hue; each element a small white bead; the chosen
  direction one white-gold ray. Alternative for the two-source field [2sw]: a complex field,
  hue = phase, brightness = amplitude.
- Listening rule [mus]: anechoic simulation, listener moved on a circle at fixed radius,
  always facing the source (no 1/r change, no Doppler: only direction changes); render to one
  ear or mono when the point is a comb filter (binaural decoloration softens it); tell the
  viewer to use headphones (laptop/phone speakers have no bass below ~200 Hz).
- Units [phx]: `ac.Directivity` takes metres and Hz; `ac.PhasedArray.spacing` is in
  wavelengths; wave fields are 2D slices with 1/√r spreading (a line source end-on): say so
  once, or keep to far-field patterns where it does not matter.
- [mus]'s lens in one line: **at every angle, a source is a filter**: what you hear from θ is
  the source's shape projected on the line of sight, read as time (on axis one click; off
  axis a smear = low-pass, or a click train = a pitch).

---

## 1. Opening questions

1. **Walk around a loudspeaker playing music: behind it the cymbals vanish, the bass stays.
   Why does the same box throw treble forward and bass everywhere?** [cin][mus] Variant: why
   does the bass come through the wall and the cymbals don't? [2sw]
2. **Turn your back while talking and people lose your consonants but not your vowels; a
   voice is duller from behind the head, a bass drum sounds the same from every side of the
   stage. Why?** (Speech above ~2 kHz is beamed by mouth and head.) [mus][phx]
3. **Two speakers, one tone, a dark room: "put your finger where it's quietest."** Most point
   at the middle or far away; the answer is a fan of silent lines. Variant: walk across in a
   straight line, predict how many quiet spots you cross. [2sw][cin] Extension: play noise
   instead and the silence becomes a whoosh, like a jet flanger: what is the whoosh? [mus]
   (sound if rendered to one ear)
4. **Eight speakers in a row, same tone: where is it loudest, where silent?** The viewer
   predicts before the `ac.Interference` field lights up. [phx]
5. **A lighthouse with no motor.** A lighthouse turns its beam with a motor; can a row of
   sixteen speakers bolted to a wall throw a beam and swing it, only by waiting a little
   before each one plays? (Viewer guesses how.) [cin][phx][2sw]
6. **The stadium wave**: people stand a moment after their neighbour and the wave travels
   sideways; could a row of speakers do that and send sound diagonally? [2sw]
7. **Where did the sound go? (the free-energy puzzle).** Eight speakers in a row: predict
   "straight ahead, eight times louder". Half right: 8× the pressure (64× the intensity) in
   front, but only in a sliver; averaged over all directions only 8× one speaker's
   intensity. Is the array creating energy? If one speaker gets louder in front, where was it
   borrowed from? And if the arrows add to nothing in some direction, where did that sound
   go? [2sw][phx][cin]
8. **Why cup your hands to shout, and why does it work better for "hey!" than a hum? And why
   cup a hand behind your ear to listen?** Same trick both directions: a hint of reciprocity
   before it is named. [cin][2sw]
9. **A mic that listens in one direction and a speaker that shouts in one direction: same
   pattern? Predict yes or no.** [phx]
10. **In a crowded room of a hundred voices you want one. With as many mics on your head as
    you like, how quiet could the other ninety-nine get?** [cin]
11. **How long would a row of microphones need to be to pick one voice out of a party?** (At
    300 Hz metres; at 3 kHz a forearm.) [mus]
12. **How small can a directional thing be?** Guess a size for 1 kHz [cin]; how narrow can a
    beam be if the array must fit on your head [phx]; is there a law "to beam at 200 Hz you
    need a metre of hardware"? (Yes for ordinary arrays; a loophole with a price.) [2sw]
13. **Two microphones 1 cm apart, far smaller than any wave you care about (a hearing aid):
    can they hear only what is in front? It feels impossible ("they hear the same thing!").
    And what does it cost?** [cin][mus][phx][2sw]
14. **Is there a limit to how sharp a beam can be from a thing of a given size? Could a tiny
    array be as directional as a stadium array if we were clever? And if you cheat, who sends
    the bill?** [cin][phx]
15. **Why does a bat shout at 50 kHz (mouth a few mm, λ = 6.9 mm: guess what that buys), and
    why does an owl have a dish for a face?** [cin][2sw]
16. **A megaphone is a cone. Why that shape and not a tube?** [cin]
17. **Why does a trumpet sound brighter when the bell points at you, and why do horn players
    face their bells backwards?** [mus]
18. **Your head is in the way of every sound you hear. Nuisance or gift?** [cin]
19. **Shut your eyes, someone snaps their fingers: how do you know where? Two mics 17.5-18 cm
    apart with a head between: what is the brain measuring?** [phx][2sw]
20. **How do you know whether a voice is in front or behind?** Two ears alone cannot tell
    (the cone of confusion every two-element array has); head and pinna break the tie. [mus]
21. **Twirl a tuning fork beside your ear: why does it go almost silent four times a turn?**
    (Two tines pushing opposite ways: a quadrupole, nulls on the diagonals.) Try it now, or
    with a ringing wine glass. [mus] [sound]
22. **Clap at the foot of a big stone staircase and it chirps back like a bird. Where does a
    pitch come from, when you made a click?** (Steps = an array of reflectors; echo = click
    train; spacing = pitch.) [mus] [sound] [check: chirp range depends on step size and where
    you stand; roughly a few hundred Hz to ~1 kHz for ~30 cm steps]
23. **Play a chirp from a long line of speakers and stand off to the side: what do you
    hear?** (A sweep that drops out, returns, drops out: the beam is a filter.) [cin]
24. **Stand to the side of a row of speakers and send one click through all of them: you hear
    a note. Which note, and why?** [mus] [sound]
25. **Concert crews stack subwoofers in pairs with one facing backwards. Why would pointing a
    speaker backwards make the stage behind it quieter?** (Cardioid sub array = delay and
    subtract.) [mus] [sound]
26. **A soundbar sends English to one seat and French to the next: why does the bass of both
    languages reach both seats?** [mus] [sound]
27. **Two speakers play 440 and 441 Hz: every listener in a row hears the beat, but not at the
    same moment. What is moving?** (The interference pattern sweeps across the room once a
    second.) [mus] [sound]
28. **Is "directional" a property of the sound or of the thing making it?** (Same speaker, two
    notes, two patterns.) [mus]
29. **Why do the nulls of a beam land at exactly those angles, and why are there N − 1 of
    them?** [phx]
30. **A supersonic jet leaves a cone of sound. Is a sonic boom a beam?** (The Mach cone is a
    line array steered by its own motion.) [phx]
31. **You can hear around a corner but not see around it. Why?** Same wave physics,
    wavelengths 34 cm and 0.5 µm. [2sw]

## 2. Destinations

1. *(obvious)* **Big sources beam, small ones don't: size measured in wavelengths is
   everything.** Beam ≈ λ/L radians wide; the same object is a point at 100 Hz and a
   searchlight at 10 kHz. [cin][mus][phx][2sw] The viewer can predict, for any speaker, where
   it starts to beam: ka ≈ 1, f ≈ c/(2πa), ~550 Hz for a 10 cm radius woofer. [mus]
2. **A pattern is a sum of arrows.** In each direction every piece of the source sends an
   arrow turned by its path delay; loud = the arrows line up, silent = they close into a
   polygon. [cin][phx]
3. **Steering is a tilt of delays; there is nothing to rotate.** sin θ₀ = cτ/d. [cin][phx]
   Steering is lining up the clicks: true delays steer every note the same way (a mirror);
   fixed phase shifts steer each note differently (a prism, a sound rainbow). [mus]
4. **The array only sees one number, ψ = 2π(d/λ) sin θ.** Walking (θ) and changing pitch (λ)
   slide along the same curve, so you can hear the whole beam pattern standing still by
   sweeping pitch; "grating lobe" and "repetition pitch" are the same thing. [mus]
5. **Directivity is a filter that depends on direction.** At θ the impulse response is the
   source's shape projected on the line of sight, read as time; the beam pattern and the
   off-axis frequency response are the same function, the Fourier transform of the aperture.
   [mus]
6. **The far pattern is the Fourier transform of the source** (in u = sin θ), so all their
   Fourier knowledge is beam physics: beam width × aperture ≈ λ is duration × bandwidth
   (uncertainty); taper ↔ low sidelobes (windows); spaced elements ↔ copies of the beam
   (grating lobes = aliasing); linear phase ↔ shift (steering is the shift theorem).
   [cin][2sw]
7. **The array factor is a polynomial on the unit circle.** Each direction is z = e^(iψ); the
   nulls are its roots, the N-th roots of unity except 1; spacing decides how much circle you
   see (λ/2: once; more: twice, grating lobes = aliasing in space); steering rotates a window
   on the circle. One picture holds nulls, beam, grating lobes and steering. [cin][phx][2sw]
8. **Directivity is concentration, not creation: a beam is a loan, not a gift.** Total power
   on the sphere is fixed; the beam pours it into a smaller patch. D = peak/average =
   4π I_max/∫ I dΩ. For N speakers λ/2 apart D = N exactly ("each speaker buys one unit");
   long broadside line D ≈ 2L/λ, endfire 4L/λ (checked: N = 8 at λ/2, D = 8.0; N = 8 at λ/4,
   endfire 8, broadside 4.16). [cin][2sw][phx]
9. **D is exactly how much quieter the babble gets.** In a room of sound from everywhere, D in
   dB is the wanted voice's gain over the noise [cin][mus]; a listener with directivity D can
   stand √D times farther from a talker before the room drowns them (critical distance);
   cardioid 4.8 dB, hypercardioid 6 dB: numbers you can hear. [mus]
10. **There is a ceiling, and a trapdoor in it (small can be directional, at a price).**
    About N for N elements at λ/2; up to N² if squeezed together subtracting huge signals:
    superdirectivity. Two mics 1 cm apart can make a cardioid (D = 3) or hypercardioid (D = 4,
    the most for two), but signal shrinks like (kd)^(N−1) [2sw], falls 6 dB/octave toward the
    bass, and the gain that restores it lifts the mics' own hiss: superdirectivity is heard as
    hiss [mus][phx]; a 1 dB mismatch opens the cardioid's back door in the bass [mus]. The cost
    grows as frequency falls; physics doesn't forbid tiny beams, it bills for them.
    [cin][mus][phx][2sw]
11. **Speaking and listening are the same pattern (reciprocity).** Run every arrow backwards
    and a transmit beam is a listening beam; a mic array is a speaker array in reverse, so
    every picture also says where headphones would hear; a headband is a sound telescope.
    [cin][phx][2sw]
12. **You are already an array.** Two ears ~18 cm apart plus a head that shadows treble: bass
    wraps, treble beams; at most 0.66 ms time difference (checked, Woodworth a = 8.75 cm), level
    difference growing once ka > 1 (~620 Hz, checked) [phx]; its blind spot (front/back
    confusion) is the blind spot of every two-element array; a directional headphone is a
    second, steerable head. [mus][phx][2sw]
13. *(feeling)* **The world of sound is sorted by size in wavelengths.** A head is a 600 Hz
    object; a tweeter a 4 kHz object; a 1 m line a 3 kHz searchlight; a 2 cm mic pair a point
    that has learned to subtract. [cin]
14. *(feeling)* **The whole zoo is one landscape.** Every array pattern lives on one map indexed
    by size/λ and steering; the viewer has walked it and knows where the cliffs (grating
    lobes) are. [2sw]

## 3. Central pictures

Each: **fills frame / moves / proves**.

1. **The pebble.** [cin]
   *Fills:* one white bead at centre, warm/cool rings expanding to the frame edges, dimming
   with distance; a thin probe circle at fixed radius glowing the same all round.
   *Moves:* rings breathe outward forever; the probe circle slowly grows, dimmer as it grows.
   *Proves:* a small source sends equally everywhere; pressure falls as 1/distance (probe
   brightness vs radius read as a number).

2. **The fan of dark rivers / the interference carpet (two sources, spacing grows).**
   [cin][2sw]
   *Fills:* two beads; the field fills the frame with bright spokes and black rivers
   ([cin]: pressure heat map; [2sw]: complex field, hue = phase streaming outward, dark rays
   colourless; sources two white dots near bottom centre).
   *Moves:* spacing d grows (λ/4→4λ [cin], 0→4λ [2sw]); dark rays are born at the edges
   (endfire) and swing inward one by one, each with a soft click [cin].
   *Proves:* silence where the paths differ by half a wavelength; the number of rivers on one
   side ≈ 2d/λ (viewer counts and checks); below d = λ/2 no dark ray at all (small sources
   don't beam) [2sw].

3. **The lit field with the polar curve rising out of it.** [phx]
   *Fills:* `ac.Interference` (or `ac.PhasedArray`, count = 8, spacing = 0.5) full 16×9 frame,
   midnight black, `look="prism"`; eight beacons pulsing on the left edge or centre.
   *Moves:* `time=expr("t")` runs the waves; `blend` → 1 freezes ripples to time-averaged
   intensity, only spokes and lobes remain; an `ac.Directivity` with the same N and spacing is
   revealed over it, lobes on the bright spokes, nulls on the dark ones.
   *Proves:* the polar pattern is not a separate drawing; it is what the field does far away;
   nulls are places where waves cancel in space.

4. **The spear condenses.** [cin]
   *Fills:* a line of beads at λ/2 growing one at a time, N = 2→32; the field's fan of rivers
   crowds into one bright spear with fainter feathers (side lobes).
   *Moves:* beads appear, the field re-settles after each; camera pulls back to keep the line
   in frame.
   *Proves:* the beam narrows as 1/N, i.e. λ/L; side lobes stay (~−13 dB), they don't vanish
   with size.

5. **The phasor chain / necklace (the engine of the whole video).** [cin][mus][phx][2sw]
   *Fills:* N arrows tip to tail, one per element at a chosen far direction, filling the
   frame's upper band [cin] or the right two thirds of a complex plane [phx]; coloured by
   phase [cin] or by element index along the spectrum [phx]; the field dimmed to ~30 % on the
   left with a probe ray [phx], or a glowing probe walking a big circle far from the array
   [cin]; a faint polar plot traced by the chain's endpoint length [2sw][phx: `Tracer`].
   *Moves:* the direction θ sweeps; each arrow turns ψ = kd sin θ more than the last; the
   straight chain curls into an arc, closes into a regular N-gon (the probe goes black, a
   null), overshoots and opens into a small sidelobe, curls into two turns; at ψ = 2π it is
   straight again (grating lobe) [mus]. The tone heard follows the chain's length [mus]. The
   chain is a polygon inscribed in a circle of radius 1/(2 sin(ψ/2)) [phx].
   *Proves:* |sum of arrows| is the pattern; main lobe = all arrows agree; null = a closed
   polygon, first at Nψ = 2π, i.e. kL sin θ = 2π, sin θ = λ/(Nd) = λ/L ("the beam width is
   the moment the necklace closes"); a side lobe is "wrapped once and a bit" [2sw].

6. **The polynomial on the unit circle (Schelkunoff; the whole array at once).**
   [cin][phx][2sw]
   *Fills:* one large unit circle (the viewer's own Euler circle); N − 1 zeros at the roots of
   unity glowing black on a phase-coloured ring [cin], or `cx.DomainColoring(function=
   "(z**8 - 1)/(z - 1)")` in prism domain colouring filling the frame, zeros glowing, rings
   each time |f| doubles [phx]; a bright arc = the visible region ψ ∈ [−kd, kd] with a
   bead/walker on it.
   *Moves:* θ sweeps −90°→+90° and the walker moves along the arc; |AF| drawn as a radial
   height above the ring, a crown (the polar curve slid onto the circle) [cin], or as the
   product of the bead's distances to the zeros, thin lines to each zero and a bar for the
   product [2sw]. Then spacing grows: arc length 2kd; at d = λ/2 exactly one turn; beyond, the
   walker passes z = 1 twice and a second full-height lobe rises (grating lobe). Then
   steering: the arc slides/rotates round the ring [cin][2sw], or `a` in
   `((a*z)**8 - 1)/(a*z - 1)` animated round the circle slides the zeros while the arc stays
   [phx].
   *Proves:* nulls are roots of z^N = 1; beam peak = bead at z = 1; spacing is how much circle
   you visit; grating lobes appear exactly when the walk revisits z = 1, d > λ/(1 + |sin θ₀|);
   steering is a rotation, nothing else changes.
   *Surprise [phx]:* the brightness off the circle shows the polynomial where no real
   direction lives; with superdirective weights (zeros crowded into the visible arc) the plane
   off the arc blazes, a picture of the energy stored near the array.

7. **One aperture, frequency swept (the breathing flower / the 40-second searchlight hold /
   the piston sweep).** [cin][phx][2sw]
   - *Flower [cin]:* one line array or piston as a polar curve, full frame; frequency
     100 Hz→10 kHz; the curve starts a circle, flattens, pinches into a lobe, sprouts petals;
     each frequency leaves its curve in its spectrum colour, so the end frame is a nested
     prism fan (red circle outside, violet needle inside). Proves: omni when L ≪ λ, searchlight
     when L ≫ λ; transition at L ≈ λ, marked by the first null appearing at 90°.
   - *Searchlight hold [2sw]:* N = 8 fixed at centre, the whole frame is the intensity field;
     only frequency rises, slowly, over 40 seconds: a fat glow narrows to a needle, then at
     d = λ new beams bloom at the sides and swing in. Proves: width ∝ λ/L (watch it halve as
     pitch doubles); grating lobes at d = λ broadside; same hardware, different shapes.
   - *Piston sweep [phx]:* `ac.Directivity(kind="piston", radius=0.1)` large, unit-gain ring
     faint; behind, `ac.Interference` with 32-64 sources packed across 20 cm (a piston drawn
     as points); `sweep("piston.frequency")` 100 Hz→10 kHz on a log easing, ka = 0.18 → 18,
     field wavelength shortening in step, a `Counter` for ka and λ in cm. Proves: what
     matters is ka (or L/λ); first null sin θ = 3.83/ka (checked: 10 cm radius at 5 kHz,
     ka = 9.16, null at 24.7°).

8. **The beam map: angle × frequency as one heat map.** [phx]
   *Fills:* full frame; horizontal angle −90..90, vertical log frequency 100 Hz..10 kHz,
   brightness |AF|² in dB in the prism wheel: the main lobe a funnel narrowing upward, side
   lobes as fringes, grating lobes entering from the sides as twin funnels above the frequency
   where d = λ/2.
   *Moves:* a horizontal playhead rises; at each height the row lifts out and curls into the
   polar curve at the side.
   *Proves:* every polar plot at once; funnel width ~λ/L is the 1/f law; grating lobes enter
   at c/(2d) (18 cm earcups: 953 Hz, checked).

9. **The atlas of all arrays.** [2sw]
   *Fills:* the frame tiled with small glowing polar plots, each its own hue; columns d/λ
   (0.1→2), rows steering θ₀ (0°→90°); a second atlas with columns d/λ, rows N.
   *Moves:* slow camera drift, a wandering cursor; the frontier d/λ = 1/(1 + sin θ₀) is drawn
   across the tiles, every tile beyond it has a second beam; in the N-by-d atlas, diagonals of
   constant Nd/λ light up together.
   *Proves:* the grating-lobe frontier is a single curve; the main lobe depends on L/λ only
   (sameness seen, not stated); beams fatten toward endfire (1/cos θ₀).

10. **The lighthouse with no motor (the delay staircase).** [cin][phx][2sw]
    *Fills:* the line array along the bottom [cin][2sw] (or vertical on the left third
    [phx]), the beam rising into the field; above each bead a small clock/phase hand (a
    `filt.PhasorField` with `layout="line"` [phx]); Huygens wavelets from each, their common
    envelope a glowing wavefront line [2sw].
    *Moves:* the staircase of delays tilts (τ grows by τ per element); the hands fan out in a
    ramp; the wavefronts tilt; the beam swings left and right like a lighthouse while the
    beads never move; hold at 30° [cin]. A `Counter` from `semantics.beamwidth_deg` grows as
    1/cos(steer) toward endfire [phx].
    *Proves:* a linear ramp of delays τ points the beam at sin θ₀ = cτ/d; the wavefront is the
    straight line through the delayed ripples; at cτ = d it runs along the line (endfire)
    [2sw]; steering widens the beam because the array looks shorter from the side [phx].

11. **The lift (Huygens).** [cin]
    *Fills:* camera low and close on one bead, its ripples filling the frame.
    *Moves:* lifts slowly; neighbours appear, ripples overlap; higher, 64 ripples merge into
    one flat wavefront marching away inside a beam.
    *Proves:* the beam is nothing but the sum of small round ripples; the flat front is their
    envelope.

12. **Near to far: the pattern is born at a distance.** [cin][phx]
    *Fills:* a long array (1 m line of 32 sources at 3.4 kHz, L = 10λ [phx]); near the array
    the beam is a tube as wide as the array, full of ripples and hot spots (Fresnel).
    *Moves:* [cin] a tracking shot riding alongside a wavefront: the tube slowly turns into a
    cone, a ghost of the polar pattern forms on the front, a distance counter reaches L²/λ as
    the pattern locks; [phx] a 50× log zoom-out (`morph("camera.height")`), the cross-hatched
    chaos resolves into clean straight spokes from one point, `ac.Directivity` fades in where
    spokes straighten, a faint circle at the Fraunhofer distance 2L²/λ.
    *Proves:* "direction" only means something far away; far field starts ~L²/λ to 2L²/λ
    (1 m array at 3.4 kHz: ~10-20 m, the back of a hall).

13. **The globe of light / the balloon of fixed volume (energy conserved).** [cin][phx][2sw]
    *Fills:* a sphere around the source, intensity painted gold on its surface [cin]; or the
    3D pattern as a glowing surface (radius = intensity), `geo.ParametricSurface`
    (`color_by="radius"`), inside a faint glass sphere at the pattern's average [phx][2sw].
    *Moves:* the source grows in wavelengths (N = 1, 2, 4, 8 [phx]; 1→16 [2sw]): the glow
    drains from the sides into one hot spot, brighter and smaller; the balloon squeezes into a
    disc/spike while the ghost average sphere does not move; a total-power counter (or a fixed
    amount of glowing liquid the balloon holds [2sw]) never changes; camera orbits once.
    *Proves:* a beam concentrates, it doesn't create; D = 4π I_max/∫ I dΩ ≈ 4π/(beam solid
    angle) = spike length / ghost radius; D = N appears in exact steps (Counter 1, 2, 4, 8);
    D is over the whole sphere, not the plane drawn so far [phx].

14. **The flood (peak over average).** [cin]
    *Fills:* the globe unrolled into a map (longitude across, latitude up), intensity as a
    landscape of light-hills.
    *Moves:* water of the same colour pours in and levels at the average; a vertical ruler from
    water to the highest peak is D; then the source changes (dipole → cardioid → line) and the
    landscape reshapes while the water re-settles.
    *Proves:* D is peak over average; cardioid and dipole both 3, hypercardioid 4.

15. **The balloons: 3D shapes of patterns (broadside disc vs endfire pencil).** [cin]
    *Fills:* glowing 3D surfaces at centre: omni sphere, dipole figure-eight donut, cardioid
    apple, then a long line array: broadside a flat disc (pancake around the line), endfire a
    pencil.
    *Moves:* camera orbits; steering slides the disc into a cone and folds it into a pencil.
    *Proves:* broadside focuses in one angle only (D ≈ 2L/λ), endfire in two (D ≈ 4L/λ); a
    "beam" in 2D and 3D are different things.

16. **Time running backwards (reciprocity).** [cin]
    *Fills:* the transmitting beam picture (10), then the film runs backwards: wavefronts come
    in from far away and converge on the array; coloured voices around the rim send waves and
    only those inside the old beam arrive with arrows lined up.
    *Moves:* reversal, then the listening beam sweeps across a ring of voices, each lighting
    as it is chosen.
    *Proves:* the sending pattern is the listening pattern; a mic array is a beam pointed into
    the ear.

17. **The two-mic cardioid builder.** [cin][mus][2sw]
    *Fills:* two beads/mic dots 1 cm apart, very magnified, centre frame; a plane wave (long
    coloured stripes [2sw]) arriving from a direction that turns; their two traces (front and
    delayed back) and their difference [cin][2sw], or two phasors and their difference arrow
    at the side [mus]; a polar curve being traced.
    *Moves:* the wave direction sweeps 360°; the difference's size is plotted as a ray in the
    wave's direction, drawing the heart one degree at a time; from behind the traces coincide
    after the internal delay and the difference flatlines. Then [mus] frequency sweeps down:
    the whole heart shrinks (6 dB/octave) but keeps its shape; restore it with gain and a hiss
    floor rises in the bass.
    *Proves:* delay by d/c and subtract gives (1 + cos θ), a perfect rear null, from a pair
    far smaller than a wavelength; the pattern is frequency-independent; output scales like
    kd, so it costs sensitivity, paid in noise.

18. **The first-order family slider / a null you place.** [phx][2sw]
    *Fills:* a big polar pattern A + B cos θ, its 3D surface of revolution faint behind, a
    curve of D against B beside it [2sw]; or `ac.Interference(sources=((-0.05,0),(0.05,0)),
    amplitudes=(1,-1), phases=(0, delay))` full frame (transmit pair; reciprocity makes it
    the receive pattern) with `ac.Directivity(kind="cardioid")` overlaid and a two-arrow
    subtracted phasor pair at the right [phx].
    *Moves:* B slides 0 (omni) → ½ (cardioid) → supercardioid → ¾ (hypercardioid) → 1
    (figure-8) [2sw]; or the internal delay morphs 0 (figure-8, dark line across) → d/c
    (cardioid, the back null swings shut) → beyond (hypercardioid) [phx]; the rear lobe grows,
    the front narrows, D in a `Counter` climbs 3, 3, 3.73, 4 and falls back to 3 (checked).
    *Proves:* a null is something you place by choosing a delay; D = (A + B)²/(A² + B²/3);
    a first-order mic reaches D = 4 at most, whatever its size; the surprise is that the
    maximum is not at the "obvious" cardioid.

19. **The cost of cheating (superdirectivity): noise snowfall.** [cin][phx]
    *Fills:* the two-bead pair again [cin], or the phasor chain (5) with two elements very
    close (kd = 0.09) and weights +1, −1 [phx].
    *Moves:* frequency falls (or spacing shrinks): the two traces/arrows nearly cancel for
    every direction, the difference shrinks to a thread; a gain knob/slider restores it to unit
    length on axis, and the mics' own uncorrelated noise (a snowfall of glowing sparkle [cin];
    a fuzz cloud round each arrow tip, `cloud.PointCloud` with `twinkle` [phx]) is rescaled
    with it, swells and buries the thread.
    *Proves:* the difference of two close mics falls 6 dB/octave toward the bass; on-axis
    difference 2 sin(kd); the gain that undoes it boosts the uncorrelated mic noise by that
    plus 3 dB (1 cm: 500 Hz −14.8 dB, 250 Hz −20.8 dB, checked [phx]; 100 Hz ≈ 29 dB [cin]).

20. **The shattering pattern (superdirective weights).** [2sw]
    *Fills:* top half the element weights as tall bars; bottom half the narrow pattern.
    *Moves:* the array squeezes smaller while the pattern is held fixed; the weights grow
    enormous and alternate in sign (+1, −3, +3, −1 scaled by hundreds); then a 0.1 % random
    tremor on each weight shatters the pattern.
    *Proves:* a small array gets a narrow pattern only by subtracting huge nearly-equal
    signals; the leftover is tiny, so self-noise and mismatch dominate.

21. **The head in the wave (head shadow).** [cin][mus][2sw]
    *Fills:* top-down, a head (dark ellipse [cin], sphere [mus], circle [2sw]) with two bead
    ears in a plane wave from the side, field drawn as a glowing (complex [2sw]) field.
    *Moves:* frequency rises (~100-200 Hz → 6-8 kHz): at low frequency the waves wrap round
    like water round a post; past ka ≈ 1 a dark shadow forms on the far side and the far ear
    dims; two ear meters (ILD climbing ~0 → 15-20 dB) and a time-gap marker between arriving
    crests (ITD) [cin][mus].
    *Proves:* the head is a directional baffle only above ~600 Hz (radius 8.75 cm, ka = 1 near
    620 Hz); below, timing is the only cue (up to ~0.65-0.66 ms); the same law as the speaker
    in the circle walk and the searchlight hold.

22. **ITD on a clock.** [phx]
    *Fills:* a glass circle (the head) with two beacons at the ears; `ac.Interference` with one
    source far off frame (x = −40) so a near-plane wave sweeps across; two small phasor hands
    at the ears.
    *Moves:* the far source moves round the head (tween `sources`); the hands drift apart by
    ω·ITD; a `Counter` shows ITD in µs, max ~656 µs.
    *Proves:* a direction is a time difference; the brain is doing two-element beamforming.
    (Lacks scattering: no shadow.)

23. **The two-ear cone (cone of confusion).** [mus]
    *Fills:* a head from above, ear axis horizontal; a glowing cone of directions round that
    axis; sources front-left and back-left at the same angle from the axis.
    *Moves:* both give the identical pair of arrival times; then a pinna/head filter switches
    on and their spectra part.
    *Proves:* a line of two elements is symmetric about its axis and can't tell front from
    back; breaking it needs a baffle or an element off the line.

24. **Aperture and its shadow (aperture/pattern side by side).** [cin][2sw]
    *Fills:* a bright slit (aperture) along the bottom with the far pattern above [cin]; or two
    equal panels, left source strength along the line ("w(x)"), right pattern vs u = sin θ
    ("|W(u)|"), labels only [2sw].
    *Moves:* width turns (wider aperture, narrower pattern); then taper: uniform → triangle →
    Hann → Gaussian → two narrow slits [2sw]; side lobes melt, main lobe fattens. Then a third
    panel slides in from the viewer's Fourier course, a pulse and its spectrum, and the pairs
    look identical [2sw].
    *Proves:* the far pattern is the Fourier transform of the aperture; narrow in one is wide
    in the other (constant uncertainty product); taper trades sidelobes for width exactly as
    windowing a spectrum.

25. **The piston and the telescope, side by side.** [2sw]
    *Fills:* left, a vibrating disc's pattern on a far screen (bright disc with rings); right,
    a star through a telescope (Airy disk); labels only "speaker", "telescope".
    *Moves:* both apertures grow together; both patterns shrink identically.
    *Proves:* one law (first dark ring at sin θ = 1.22 λ/D) governs both: sameness seen.

26. **The grating-lobe lattice (2D arrays).** [2sw]
    *Fills:* the frame a lattice of glowing dots (reciprocal lattice, spacing 2π/d) with a
    bright disk of radius k (visible directions); every dot inside the disk is a beam.
    *Moves:* steering slides the disk; frequency grows it; a second dot creeps in (a grating
    lobe); the lattice morphs square → hexagonal and the disk can grow further first.
    *Proves:* grating lobes are lattice points in the visible disk; hexagonal arrays tolerate
    wider spacing (~13 % fewer elements for the same scan range).

27. **The directivity ladder: everything on one plot.** [2sw]
    *Fills:* log-log D against L/λ, the line D ≈ 2L/λ glowing; icons on it: a mouth at
    300 Hz, a tweeter, a 1 m column at 1 kHz, a bat at 50 kHz, a dolphin's melon, a headband
    array at 1 kHz, a radio telescope.
    *Moves:* a common frequency knob slides each icon along the line.
    *Proves:* one rule organises every directional thing; the headband sits bottom left, where
    only the superdirective loophole helps.

28. **The cocktail ring / party.** [cin][mus]
    *Fills:* top-down room, listener's head at centre with a headband of mic dots, coloured
    voices on a ring (eight [cin], three [mus]); the listening beam a soft translucent cone,
    its width shown at two frequencies (fat red at 300 Hz, slim violet at 3 kHz) [mus];
    per-talker level meters [mus].
    *Moves:* the beam steers by gaze from talker to talker; the one it touches brightens, the
    others dim by D dB.
    *Proves:* delay-and-sum steering works; DI is the SNR gain in noise from every direction
    (6 dB DI: the wanted voice twice as loud relative to the room) [cin]; the rejected talkers'
    lows leak because at 300 Hz the beam is nearly as wide as the room [mus].

29. **The circle walk.** [mus]
    *Fills:* top-down, a speaker as a glowing disc, the listener a dot on a 2 m circle; three
    polar patterns in band colours (bass red ~circle, mid gold egg, treble violet narrow lobe
    with petals); a spectrum at the listener along the bottom edge.
    *Moves:* the listener walks once round; each band's bar rises and falls where its curve
    crosses the radius; the spectrum tilts darker behind.
    *Proves:* off-axis loss grows with frequency; bass barely dents; fixed radius, so only
    direction changed.

30. **The click fan.** [mus]
    *Fills:* a row of N glowing elements on the left third; the right two thirds a time axis;
    the spectrum of the arrivals drawn live beside it.
    *Moves:* one click leaves all elements; for the listener's (turnable) angle θ the arrivals
    stack as N spikes: at θ = 0 one tall spike; as θ turns they fan into a train spaced
    Δt = d sin θ/c; for a continuous source they merge into a flat-topped smear of width
    L sin θ/c.
    *Proves:* the off-axis response is the aperture read as time; the smear is a low-pass with
    first zero at f = c/(L sin θ), i.e. null at sin θ = λ/L; the train's spacing is a pitch
    c/(d sin θ), i.e. the grating lobe.

31. **The ψ-strip.** [mus]
    *Fills:* one long glowing curve |sin(Nψ/2)/(N sin(ψ/2))| across the full width; two dials
    above, "angle" and "pitch".
    *Moves:* turn angle: a cursor slides along the curve; reset, turn pitch: the same cursor
    slides along the same curve; a tone's loudness follows the cursor.
    *Proves:* walking and changing pitch are the same move; the pattern is periodic in ψ (main
    lobe returns every 2π: grating lobes); only ψ ∈ [−kd, kd] is visible.

32. **The sound prism.** [mus]
    *Fills:* a row of 16 speakers along the bottom; a fan of beams upward, each coloured by its
    frequency (prism look, low red one side, violet the other).
    *Moves:* white noise in with a fixed phase step per element; the rainbow fans out; a
    listener walking across the top hears a whistle sliding in pitch; switch to true time
    delays: the rainbow folds into one white beam.
    *Proves:* phase steering squints (sin θ depends on λ), delay steering doesn't; a sound
    rainbow is a diffraction grating, a CD's rainbow.

33. **The chord beams.** [mus]
    *Fills:* a 1 m line array at the bottom; three nested beams for C3, C5, C7 (wide → narrowest,
    each with sidelobes); a small keyboard at the listener, keys glowing by loudness.
    *Moves:* the listener walks across: C7 drops out first, flickers back in its sidelobes, C5
    next, C3 barely changes; the chord rearranges itself.
    *Proves:* width ∝ λ/L (octave up = half the width); sidelobe nulls sit at different angles
    for different notes.

34. **The comb walk.** [mus]
    *Fills:* two sources a metre apart, interference fringes (hyperbolas) for many frequencies
    superposed, each fringe family its own colour; under the walking listener, a spectrum with
    notches.
    *Moves:* as the listener walks, notches slide up and down and the noise flanges.
    *Proves:* notches where the path difference is an odd number of half wavelengths;
    two-source interference in space is a comb filter in frequency.

35. **The staircase.** [mus]
    *Fills:* a stepped pyramid side view in the right two thirds, a clapper on the left; a
    spectrogram strip at the bottom.
    *Moves:* the clap's wavefront climbs; each step echoes; the echoes return as a click train
    whose spacing grows (higher steps farther and more slanted); the spectrogram draws a
    falling chirp.
    *Proves:* a periodic structure turns a click into a pitch, c/(2 × step spacing along the
    line of sight); this is the grating lobe heard.

36. **The pitch sweep at a seat.** [mus]
    *Fills:* listener fixed 30° off a row of 8 speakers 5 cm apart; a spectrogram fills the
    frame.
    *Moves:* a 100 Hz→20 kHz chirp: level rises and falls in lobes, a full-height flash at
    13.7 kHz (grating lobe), and again periodically.
    *Proves:* at a fixed angle the array factor is periodic in frequency with period
    c/(d sin θ).

37. **The critical-distance bubble.** [mus]
    *Fills:* top-down room with a faint swirl of reverberant sound from all directions; one
    talker, one listener; a bubble round the talker inside which direct sound beats the room.
    *Moves:* swap the listener's ear omni → cardioid → hypercardioid; the bubble swells by √3,
    then √4 = 2; the voice clears.
    *Proves:* D (peak over average) is how much of the all-directions room sound is rejected;
    r_c ∝ √D.

38. **The Leslie.** [mus]
    *Fills:* a rotating horn from above, its beam a lighthouse sweep; the waveform at a fixed
    listener split into bands.
    *Moves:* the horn spins at 6 rev/s: the treble band pulses deeply, bass barely; then the
    horn's mouth moves off the rotation axis and a Doppler pitch wobble joins the tremolo.
    *Proves:* a rotating beam is heard as tremolo whose depth grows with frequency; directivity
    made into an instrument.

39. **The moving fringes.** [mus]
    *Fills:* two speakers and a row of ten listeners, the fringe pattern between.
    *Moves:* 440 and 441 Hz: the fringes rotate once a second; the listeners pulse in sequence
    like a stadium wave.
    *Proves:* beats are an interference pattern moving past you; walking through a still
    pattern at speed v makes the same pulse, the Doppler difference of the two sources.

40. **The supersonic jet is a steered array.** [phx]
    *Fills:* `ac.Doppler(speed=1.6)` full frame, Mach cone lines glowing, rings fading with
    age; ghost beacons left behind along the path at equal spacing.
    *Moves:* `time=expr("t")`; the left-behind beacons are revealed as an array with delay per
    element d/v; a `PhasedArray` ray at cos θ = c/v lies along the cone's normal; speed morphs
    down toward Mach 1 and the angle closes; below Mach 1 no real angle exists (the beam is in
    the invisible region).
    *Proves:* delay per element τ gives a beam where cτ = d cos θ; when τ is too short no
    direction satisfies it (the invisible region of picture 6).

## 4. Ways of seeing each insight

- **Pattern = sum of arrows**: the phasor chain [cin][mus][phx][2sw]; the field averaged
  [phx]; the polynomial on the circle [phx]; a dot product of steering vector and weights
  (`linalg.Matrix` row of weights beside a column of e^(inψ)) [phx][2sw]; a listener walking
  round the array hears the tone swell and vanish [phx].
- **Beam width ∝ λ/L**: count dark rivers in the field [cin]; the chain closing at
  kL sin θ = 2π [cin][mus][phx][2sw]; the bead reaching the first zero 2π/N round
  [2sw][cin: zeros crowding as N grows]; Fourier pair, wide box/narrow sinc [cin][mus][phx][2sw];
  the breathing flower / piston sweep [cin][phx]; the beam-map funnel [phx]; as sound, bass
  stays and treble dims [mus]; as time, a longer smear is a lower low-pass [mus]; geometric:
  at L sin θ = λ the source splits into halves that cancel pairwise [2sw]; optical:
  single-slit dark fringe = null of a line speaker [2sw].
- **Nulls**: a closed polygon [cin][mus]; a root of the polynomial [cin]; a dark river [cin];
  silence at the probe / on a pure tone [cin][mus]; a notch in a noise spectrum, and a whoosh
  when the notch moves [mus].
- **Steering**: the clock/delay staircase tilting [cin][phx][2sw]; the arc sliding round the
  unit circle (or zeros rotating) [cin][phx][2sw]; a tilted wavefront through delayed
  ripples [cin]; a pinball picture: pulses fired in sequence along the line, their envelope a
  slanted line [cin]; tilting the click fan so clicks line up at θ₀ [mus]; eight staggered
  clicks arriving together only in one direction [phx]; sliding the ψ-strip by ψ₀ [mus]; a
  pre-twist on each arrow (linear phase ramp) [2sw]; the shift theorem [phx][2sw]; turning a
  head [mus]; the jet [phx].
- **Grating lobes**: the arc wrapping the circle twice [phx][2sw]; a beam in the wrong place /
  extra bright side rays in the carpet [mus][2sw]; a pitch heard off axis from a click
  (repetition pitch) [mus]; aliasing in space, d > λ/2 (`fourier.Aliasing`, the wagon wheel
  turning backwards = the beam on the wrong side) [mus][phx][2sw]; a diffraction order /
  CD's coloured orders [mus][2sw]; the staircase chirp [mus]; twin funnels in the beam map
  above c/2d [phx]; lattice points in the visible disk [2sw].
- **Directivity factor**: water level on the landscape [cin]; hot spot brightening with total
  power fixed / balloon of fixed volume and ghost sphere [cin][phx][2sw]; beam solid angle
  vs 4π [cin]; a voice in a ring of noise getting louder by DI / babble suppression heard
  [cin][mus]; dB 10 log D [mus]; critical-distance bubble radius √D [mus]; pouring a fixed
  amount of light into lobes, polar curve area constant while N grows (flagged as 2D only)
  [phx]; a ledger of numbers: omni 1, dipole 3, cardioid 3, hypercardioid 4, 8 at λ/2 = 8
  [phx]; Parseval: at d = λ/2 the visible region is one period, ∫|AF|² = N while peak = N²,
  so D = N [2sw]; counting: N independent looks, the beam one of N orthogonal (DFT) beams
  tiling the sky [2sw].
- **Reciprocity**: film reversed (`time=expr("-t")`, rings converge on the array, the same
  spokes now say where it listens) [cin][phx][2sw]; the same arrows summed at the array instead
  of at the probe [cin]; swapping speaker and mic icons (or relabelling the same `Directivity`
  curve) with nothing else changing [cin][phx][2sw]; delay the mics instead of the speakers
  [2sw]; dot product w·p(θ) = the same sum as the far field [2sw]; playing the same sound out
  of and into the array sounds identical [mus].
- **Superdirectivity / differential mics**: two huge arrows nearly cancelling, a sliver left
  [cin][phx]; weights as towering bars of alternating sign [cin][2sw]; noise snowfall /
  fuzz / hiss rising in the sound bed as d shrinks [cin][mus][phx]; N² as a ceiling line
  above N [cin]; a polar curve that keeps its shape while shrinking, and the gain knob that
  restores it [mus]; the plane off the visible arc blazing [phx]; time traces, delay and
  subtract [2sw]; Taylor: p(x + d) − p(x) ≈ d ∂p/∂x, a mic pair measures a derivative; the
  derivative of a plane wave carries cos θ, the pressure carries 1, so a + b cos θ is any
  blend; each derivative multiplies by kd [2sw]; spherical harmonics: order n has (n+1)²
  degrees of freedom, max D = (n+1)² [2sw].
- **Endfire vs broadside**: disc vs pencil [cin]; the visible arc at each end of the unit
  circle [cin]; the wave sliding along the line, picking up each mic at exactly its moment
  [cin].
- **The head**: a sphere baffle (ILD); a two-element array (ITD, the cone); a filter bank
  (the pinna's elevation notch) [mus].

## 5. The math

1. **Waves and numbers.** c = 343 m/s, λ = c/f: 100 Hz → 3.43 m, 1 kHz → 34.3 cm, 10 kHz →
   3.43 cm; k = 2π/λ. [cin][2sw]
2. **Phase delay over a path.** A wave e^(i(kr − ωt)); extra path Δ turns the phase by kΔ;
   neighbours d apart toward θ: Δ = d sin θ, delay d sin θ/c, ψ = kd sin θ (on screen as a
   projection, with the chain). [cin][mus][phx][2sw] Callback: e^(rt) with imaginary r from the
   ODE course [2sw]. Worked: d = 0.5 m, θ = 30°: Δt = 0.73 ms. [mus]
3. **The sum is a geometric series.** AF(ψ) = (1/N) Σ_{n=0}^{N−1} e^(inψ) =
   (1/N)(e^(iNψ) − 1)/(e^(iψ) − 1) = e^(i(N−1)ψ/2) sin(Nψ/2)/(N sin(ψ/2)).
   [cin][mus][phx][2sw] Each line paired with the chain: endpoints, and the circumscribing
   circle of radius 1/(2 sin(ψ/2)) [phx]. Callbacks: geometric series; Euler,
   e^(iθ) − e^(−iθ) = 2i sin θ [mus]; roots of unity summing to zero [2sw].
4. **First null and beam width.** Nψ = 2π → sin θ = λ/(Nd) = λ/L; nulls at Nψ = 2πm,
   m = 1..N−1 [phx]. Worked: 1 m line at 3.43 kHz (λ = 10 cm): 5.7° [cin]; L = 1 m at 1 kHz,
   λ/L = 0.343: 20° each side [2sw]; 8 elements at λ/2: 14.5° [phx]. Half-power width
   ≈ 0.886 λ/L rad [cin][phx] (checked: 12.8° for N = 8, d = λ/2 [phx]). First sidelobe
   ≈ −13.3 dB [cin]; −12.8 dB at N = 8, tending to −13.26 dB (checked) [phx].
5. **Click train and its pitch.** N clicks spaced Δt: spectrum peaks at multiples of 1/Δt;
   worked 1/0.73 ms ≈ 1.37 kHz. That is the grating lobe: at f = c/(d sin θ), ψ = 2π, every
   element back in phase. Callback: a sampled signal's spectrum repeats every 1/T. [mus]
6. **Continuous source: box to sinc.** A uniform line of length L seen at θ is a box of
   duration L sin θ/c; its transform is a sinc with first zero at f = c/(L sin θ) (they know
   box ↔ sinc) [mus]; as N → ∞ with Nd = L: sinc(kL sin θ/2) [2sw][phx].
7. **Piston.** 2J₁(ka sin θ)/(ka sin θ); first null at ka sin θ = 3.83, i.e. sin θ = 1.22 λ/D
   (diameter D; same as the telescope) [cin][mus][phx][2sw]; beaming begins about ka = 1,
   f = c/(2πa). J₁ named only, "the circle's version of sinc", theory left out [mus][phx].
   Worked: tweeter a = 1.25 cm: ka = 1 at 4.4 kHz; woofer a = 12.5 cm: 440 Hz [cin];
   a = 10 cm: ≈ 550 Hz; a = 10 cm at 4 kHz: k = 73 rad/m, ka = 7.3, first null 31° [mus];
   a = 10 cm at 100 Hz, 1 kHz, 5 kHz: ka = 0.18, 1.83, 9.16; null at 24.7° at 5 kHz
   (checked) [phx].
8. **Steering.** Weights e^(−inψ₀) (phase −nkd sin θ₀) or delays τ_n = n d sin θ₀/c:
   ψ → kd(sin θ − sin θ₀); the pattern is the same curve in ψ − ψ₀. [cin][mus][phx][2sw]
   Callback: shift theorem, a delay is a phase ramp in frequency [phx][2sw]. Worked: d = 4 cm,
   θ₀ = 30°: τ ≈ 58 µs [cin]. Phase-only steering (fixed ψ₀) points at sin θ₀ = ψ₀λ/(2πd):
   moves with λ (the prism) [mus]. Beam widens ~1/cos θ₀ when steered [phx][2sw].
9. **Polynomial and grating lobes.** AF(z) = Σ zⁿ = (z^N − 1)/(z − 1), z = e^(iψ); zeros = N-th
   roots of unity except 1 [cin][phx][2sw]; visible region |ψ| ≤ kd, arc length 2kd; d = λ/2
   makes kd = π, one full turn [cin][phx]. Extra peaks where ψ − ψ₀ = 2πm; none in view iff
   d < λ/(1 + |sin θ₀|); broadside d < λ; scan everywhere d < λ/2 [cin][mus][2sw]. Worked:
   speech to 8 kHz, λ = 4.3 cm, d < 2.1 cm [mus].
10. **Spreading and dB.** Pressure ∝ 1/r, intensity ∝ 1/r² (the same sound spread over a
    sphere); −6 dB per doubling of distance; 20 log₁₀ for pressure; every 20 dB is ten times
    the pressure. [cin][mus][phx]
11. **Directivity factor.** D = 4π I_max/∫ I dΩ; DI = 10 log₁₀ D. [cin][mus][phx][2sw]
    Omni 1 (0 dB); dipole cos θ: 3 (4.8 dB); cardioid (1 + cos θ)/2: 3 (4.8 dB);
    supercardioid 3.73; hypercardioid 0.25 + 0.75 cos θ: 4 (6.0 dB), the first-order maximum
    [cin][mus][phx][2sw]. First order A + B cos θ with A + B = 1: D = 1/(A² + B²/3) [2sw].
    The viewer can do the dipole integral: ∫ cos²θ dΩ = 4π/3 [cin].
12. **Line limits.** N elements at λ/2 broadside: D = N exactly (N = 8: D = 8, 9 dB)
    [cin][phx][2sw], via Parseval [2sw]. Continuous line L ≫ λ: broadside D ≈ 2L/λ, endfire
    D ≈ 4L/λ [cin][mus][phx][2sw]; Hansen-Woodyard about 1.8× more endfire [2sw]. Checked: N = 8
    at λ/4: endfire 8, broadside 4.16 [phx]. Worked: 1 m column at 3.4 kHz D ≈ 20 (13 dB); at
    343 Hz D ≈ 2 (3 dB) [mus]. Order-n differential (n+1 close mics): D ≤ (n+1)²; N closely
    spaced endfire → N² as d → 0 (Uzkov); 2 mics: 4 = the hypercardioid [cin][mus][phx][2sw].
13. **Differential pair (two-mic cardioid).** y = p_front(t) − p_back(t − d/c); for a plane
    wave from θ: 1 − e^(−ikd(1 + cos θ)) ≈ ikd(1 + cos θ) for kd ≪ 1; exactly
    |y| = 2|sin(kd(1 + cos θ)/2)| [cin]. General internal delay T:
    p₁ − p₂e^(−iωT) = e^(…)·2i sin(ω(T + d cos θ/c)/2), small kd ∝ ω(d cos θ/c + T); cardioid
    when T = d/c; the ω factor is the 6 dB/octave roll-off that makes the noise cost [phx].
    Pattern frequency-independent, level ∝ kd, on axis ≈ 2kd [cin][mus][2sw]. Worked:
    d = 1 cm, 100 Hz: kd ≈ 0.018, 2kd ≈ 0.037, ≈ −29 dB vs one mic [cin]; d = 1 cm, 500 Hz:
    kd = 0.092, 2kd = 0.18 (−15 dB) [mus]; on-axis 2 sin(kd), 1 cm: 500 Hz −14.8 dB, 250 Hz
    −20.8 dB (checked) [phx]; d = 1.5 cm, 1 kHz: 2kd ≈ 0.55 (−5 dB); 200 Hz: 0.11 (−19 dB) [2sw].
14. **Noise cost: white noise gain.** WNG = |wᴴv(θ₀)|²/(wᴴw) [cin][phx][2sw]; delay-and-sum
    gives N; superdirective weights ≪ 1 (self-noise amplified by 1/WNG) [cin][2sw]. Mic
    self-noise is uncorrelated, adds in power (×2 for two mics) while signal shrinks to 2kd;
    restored by EQ the noise rises by ≈ 1/(2(kd)²) in power. Worked: d = 1 cm at 500 Hz
    ≈ +18 dB of hiss vs one mic; at 100 Hz ≈ +32 dB [mus] [check both]. Linear algebra: a
    Rayleigh quotient; maximum directivity is a generalised eigenvector [phx][2sw]. Signal
    of N close mics shrinks like (kd)^(N−1) [2sw].
15. **Mismatch.** Back mic gain g instead of 1: a source from behind leaves |1 − g| instead of
    0. Worked: 1 dB mismatch, |1 − g| = 0.12, against a front output of 0.18 at 500 Hz:
    front/back only 3.5 dB; at 2 kHz, 16 dB. [mus]
16. **Critical distance.** Direct ∝ D/r², reverberant ≈ constant: equal at r_c ∝ √D. Worked:
    r_c = 1 m omni → 2 m hypercardioid. [mus] [check: diffuse-field formula
    r_c ≈ 0.057 √(D V/T₆₀) for the numbers chosen]
17. **Far field.** Begins around L²/λ to 2L²/λ (Fraunhofer) [cin][phx]. 1 m array at 3.4 kHz:
    10-20 m; headband 18 cm at 2 kHz: ~0.2-0.4 m (a voice across the table is already far)
    [cin].
18. **The head.** Radius ≈ 8.75 cm; ka = 1 near 620 Hz (f = c/(2πa)); Woodworth ITD
    = (a/c)(θ + sin θ), at 90°: 0.0875/343 × (π/2 + 1) ≈ 0.66 ms (checked); ILD small below
    ~600 Hz, up to ~20 dB at high frequency. [cin][mus][phx][2sw]
19. **Pattern multiplication.** Total pattern = element pattern × array factor (an array of
    cardioids; a head-mounted pair times the head's own shadow). [cin]
20. **Fourier.** Far pattern(u) = ∫ a(x) e^(−ikux) dx, u = sin θ; width × aperture ≈ λ.
    Callbacks: duration × bandwidth, windowing a spectrum. [cin][2sw]
21. **Beamforming as linear algebra.** y = wᴴx; steering vector v(θ) = (e^(inkd sin θ))ₙ;
    pattern |wᴴv(θ)|²; the DFT matrix is N orthogonal steering vectors, N beams tiling the
    sky (change of basis callback) [2sw][phx]; MVDR is a solved linear system / constrained
    least squares; reciprocity is a symmetric matrix (transpose) [cin][phx].
22. **Fringe spacing and beats.** Two sources d apart, tone λ: fringes at sin θ = mλ/d. Two
    tones Δf apart: the pattern turns at the beat rate Δf. Walking at v across fringes of
    spacing s gives v/s pulses per second, equal to the difference of the two Doppler
    shifts. [mus]
23. **The jet as an array.** Delay per element d/v; beam where cτ = d cos θ, i.e.
    cos θ = c/v (Mach angle); no real angle below Mach 1. [phx]

## 6. Cases to test it on

1. **Tweeter vs woofer** (walk around the speaker): 1.25 cm vs 10-12.5 cm; where each starts
   to beam; why crossovers sit near 2-3 kHz [cin][mus]. Loudspeaker cone (10 cm radius) at
   100 Hz, 1 kHz, 5 kHz: ka = 0.18, 1.83, 9.16 [phx]; cone D = 20 cm at 200 Hz (omni) and
   5 kHz (ka ≈ 9) [2sw].
2. **Cupped hands, megaphone, trumpet bell**: aperture grows, beam narrows, but only for high
   notes (the bell beams the brass's bright harmonics) [cin]; trumpet bell ≈ 6 cm radius
   [check]: bright on axis, mellow off axis; horn bells point backwards on purpose [mus];
   the ear trumpet (a horn as a big aperture) [phx].
3. **The human mouth and head** (a ≈ 9 cm): beams above ~2 kHz, consonants directional [mus];
   mouth ~2.5 cm aperture at 300 Hz and 6 kHz: why "s" sounds die behind the head [phx];
   the viewer's own head at 300 Hz and 4 kHz [2sw]; your own ears (ITD, ILD, cone of
   confusion) [mus].
4. **Concert line array**, curved into a J: steering by bending instead of delays [cin];
   a 1 m line array or soundbar: C3 vs C5 vs C7 [mus].
5. **Two speakers in a living room**: the fan of rivers; the stereo sweet spot [cin]; two
   speakers at d = λ/2, λ, 2λ (zero, two, four nulls per half circle) [2sw]; λ/2 apart
   (figure-eight, null along the axis), λ apart (grating lobes along the axis), λ/4 with
   90° phase (endfire cardioid-like), all one `ac.Interference` with `sources` tweened [phx].
6. **N = 2, 4, 8, 16 at λ/2**: the chain polygons are a segment, square, octagon… [phx]
7. **An 8-speaker column at 300 Hz, 1 kHz, 3 kHz, 6 kHz** (fat, beam, needle, grating lobes);
   steered to 30°, 60°, 90° (beam fattens, endfire). [2sw]
8. **A hearing aid's 1 cm front/back pair**: cardioid, its hiss at low frequency [cin]; two
   mics 1 cm apart on an earcup: cardioid, hypercardioid, mismatch [mus]; two mics 1.5 cm
   apart: cardioid at 1 kHz, still cardioid but quiet at 200 Hz, wrong at 10 kHz (kd ≈ 2.7,
   pattern breaks up) [2sw].
9. **Headband arrays.** 8 mics across 18 cm at 300 Hz, 1 kHz, 4 kHz: no beam, some beam, a real
   beam (λ/L ≈ 6.4 at 300 Hz and 1.9 at 1 kHz: no null at all; 0.48 at 4 kHz: first null at
   ~29°) [cin]. 8 mics at d = 5 cm: grating lobe at 6.9 kHz at endfire, 13.7 kHz at 30°;
   beam width at 1 kHz λ/L = 0.34/0.35 ≈ 1 rad ≈ 57°, almost no beam [mus]. A headband of 8
   over 30 cm vs two earcups 18 cm apart vs a 2 cm pair in one earcup [phx]. 6 mics round a
   30 cm arc at 2 kHz [2sw].
10. **A ring array** (`PhasedArray(layout="ring")`): steers 360° with no front/back mirror; the
    headband case. [phx]
11. **Bats, dolphins, owls, whales.** Bats at 50 kHz (λ = 6.9 mm, mouth a few mm: ka > 1),
    dolphins (the melon as a lens; a click at 100 kHz), owls (facial disc as a dish, ears
    offset vertically for elevation), a whale call at 20 Hz (λ = 75 m in water at 1500 m/s).
    [cin][2sw]
12. **Radar phased arrays, Starlink dishes, ultrasound probes, the VLA and radio
    interferometers** (an array the size of a continent, grating lobes and all) [cin]; a
    radio telescope; lighthouse vs candle [phx].
13. **Endfire spacing**: λ/2 (equal front and back lobes; the walker hits z = 1 at both ends)
    vs λ/4 with the right delay (one-sided). [cin]
14. **A sparse array at 2λ**: ghost beams (grating lobes) made visible and audible [cin]. A
    stadium-sized array, d = 0.5 m: grating lobe pitch heard at 1.37 kHz at 30° [mus].
15. **Random sparse array** (16 elements scattered over 1 m): narrow beam, no grating lobes,
    a raised sidelobe floor (combinatorics/probabilist hook). [phx][2sw]
16. **Tapered (Hann) vs uniform weights**: sidelobes −13 dB → about −31 dB; beam about half
    again wider [cin] / about 1.6× wider [2sw].
17. **The tuning fork** (quadrupole, four nulls). [mus]
18. **A staircase pyramid** (step ~26 cm tread and riser) [mus] [check reported chirp
    frequencies].
19. **A cardioid subwoofer pair**: two subs about a quarter wavelength apart at ~60 Hz
    (≈ 1.4 m), rear one delayed and inverted: the stage behind goes quiet in the bass. [mus]
    [check spacing used in practice]
20. **Supersonic jet (Mach 1.6)**: a steered line array in `ac.Doppler`. [phx]

## 7. Connections

To mathematics:
- **Fourier**: aperture ↔ pattern is a transform pair; beam width × aperture ≈ λ is the
  uncertainty principle; tapering is windowing (spectral leakage); the array factor is a DFT
  of the weights; box ↔ sinc and comb ↔ comb pairs; Parseval. [cin][mus][phx][2sw]
- **Dirichlet kernel**: the same sin(Nψ/2)/sin(ψ/2) that makes Fourier partial sums ring
  (Gibbs, `fourier.PartialSum`). [cin][phx]
- **Geometric series and roots of unity**: the array factor's closed form; a null is N arrows
  summing to zero. [cin][mus][2sw]
- **Polynomials with zeros on the unit circle (Schelkunoff)**: placing zeros places nulls,
  so a null can be dropped exactly on an interfering talker. [cin][2sw]
- **Sampling and aliasing**: elements sample an aperture; grating lobes are aliasing;
  d < λ/2 is Nyquist in space. [mus][phx][2sw]
- **FIR filters**: an array with weights is an FIR filter in ψ (taps in space); same design
  tools; `filt.PoleZero(kind="custom", zeros=...)` shows the same roots; the moving-average
  filter's frequency response is the beam pattern vs ψ. [mus][phx][2sw]
- **Linear algebra**: beamformer = dot product wᴴx; steering vectors are directions in Cᴺ;
  MVDR a solved linear system / constrained least squares; superdirective weights a
  generalised eigenvector (Rayleigh quotient; max directivity the top eigenvalue);
  reciprocity a symmetric matrix; DFT beams as a change of basis. [cin][phx][2sw]
- **Taylor series** (differential mics measure derivatives); **spherical harmonics and
  Legendre polynomials** (order-n patterns). [2sw]
- **Quantum uncertainty**: position × momentum spread, same mathematics. [cin]
- **Energy conservation**: directivity moves power, cannot make it. [cin]
- **Inside the viewer's courses**: e^(iωt) from ODEs; dot products and change of basis;
  spectra (pattern as the aperture's spectrum). [2sw]

To the world:
- **Optics**: single-slit and grating diffraction; CD rainbows are the sound prism's equation
  (d sin θ = mλ); the Airy disc is the piston's 2J₁(x)/x, telescope resolution 1.22 λ/D, why
  big telescopes see sharp. [cin][mus][phx][2sw]
- **Antennas, radar, radio**: the same equations in metres and light-speed delays; phased
  arrays, 5G and Wi-Fi beamforming, Starlink terminals; Yagi antennas (endfire,
  superdirective-ish); radio telescopes. [cin][mus][phx][2sw]
- **Sonar, medical ultrasound.** [phx][2sw]
- **Biology**: ears, pinna, owl faces (asymmetric ears), bat noseleaves and beams, dolphin
  melons, whale clicks; the head as a baffle. [cin][phx][2sw]
- **Concert line arrays and cardioid subwoofer arrays.** [mus][2sw]
- **Hearing aids** with two-mic directional modes (a few mm to ~1 cm apart); "hearing
  glasses" with mics along the temple (endfire); smart-speaker mic rings; noise-cancelling
  earbuds' voice pickup. [mus][phx][2sw]
- **Chichen Itza staircase chirp and the picket-fence echo.** [mus]
- **Leslie speaker** (rotating directional horn): directivity as an instrument. [mus]
- **Orchestra seating**: horns aim backwards at the wall, violins radiate up, the conductor
  stands where the patterns are kind. [mus]
- **Supersonic flight**: the Mach cone. [phx]

## 8. Things to hear

1. **The circle walk around a speaker**: music, then pink noise: highs fall away behind, bass
   constant [cin][mus][2sw] [sound]. Variant: music on axis then 90° off: the off-axis copy
   loses its top end, a low-pass whose cutoff is where size meets wavelength [2sw]. Pink noise
   from 60° off an 8-element beam: lows through, highs gone, muffled; a
   `fourier.Spectrogram(wav=...)` of the output shows the beam map's row [phx].
2. **Walking around an array on a tone**: swells and dies across beam and nulls; gain following
   the polar curve (`s.cue("tone", gain=..., pan=...)` on markers, or a NumPy-synthesised WAV
   cued once) [phx][2sw] (binaural render [2sw]).
3. **Crossing the two-speaker room**: the tone dips at each dark river; the viewer counts dips
   by ear, then sees the rivers [cin]; pure-tone version loud-silent-loud is unmistakable [mus].
4. **The comb whoosh**: two noise sources (a metre apart) and a walking listener: a flanger /
   jet swoosh as nulls sweep frequencies [cin][mus][2sw]; off-axis listening is a filter, the
   polar plot at each frequency its response [cin]. [doubt: render to one ear; with both ears
   the effect softens]
5. **A chirp from the line array, 20° off axis**: vanishes and returns at each null frequency
   [cin]; the pitch sweep at a seat (30° off a row): lobes, then a full-strength flash at the
   grating-lobe frequency [mus] [sound].
6. **The click that becomes a note**: one click from a row of 8-16 speakers at 0°, 15°, 30°,
   60°: a click, then a buzz whose pitch falls as the angle grows (repetition pitch). [mus]
   [sound for N ≥ ~6 and pitch 200 Hz-4 kHz, i.e. d of tens of cm; with d = 5 cm the pitch is
   above 7 kHz and sounds like a tick: use a big array]
7. **Steering by ear with clicks**: eight staggered clicks (built-in `tick` cues offset by τ)
   fuse into one sharp click only when the delays match the direction. [phx]
8. **The searchlight swept**: a voice through a steered virtual array; the listener stays put
   and hears the beam sweep over them (loud, quiet, loud) [2sw]; swept seat to seat, the voice
   swells and the treble arrives first and leaves first; then two beams with two languages,
   the far language's bass leaking into each seat [mus] [sound].
9. **The chord whose notes drop out** at different angles (sustained C3-C5-C7 from a 1 m
   array, listener walking). [mus] [sound: pure tones make nulls very clear]
10. **The sound prism**: white noise through a phase-stepped row; walking across turns it into
    a whistle sliding in pitch; switch to true delays and the whistle collapses back to noise
    everywhere except one beam. [mus] [sound with N ≥ ~12; fewer elements give broad bands
    that sound like a moving filter]
11. **Grating lobe as a ghost**: a second voice from a direction you were not looking at comes
    through at full strength [cin]; a high tone sounds from the front and, as frequency rises,
    suddenly also from the side [2sw].
12. **The cocktail party / ring**: voices babbling (eight [cin], three [mus][2sw]; the owner's
    own voice takes or synthetic vowels, delay-and-sum computed in the scene script and cued
    as a file [phx]); through an omni mic, then the beam steered to each: one voice comes
    forward, the rest sink [cin][mus][phx][2sw]. Honest result: target clearer, others not gone
    but thinner and bass-heavy [mus] [doubt if presented as "the others vanish": with 6-8 mics
    over 15-20 cm the suppression is only a few dB below ~1.5 kHz]. Then the superdirective
    beam: clearer, but hiss rises [2sw].
13. **One null on one interferer** (two mics, delay-and-subtract aimed at it): the interferer
    disappears, the target stays. [mus] [doubt: dramatic anechoic, much weaker with any room
    reflections; say so]
14. **The cardioid turning / a voice circling the pair**: in front stays, behind fades to
    nothing [cin][mus][2sw]; same timbre, only quieter, contrasted with the speaker walk where
    the back is duller [mus] [sound for an ideal cardioid; real ones colour a little off axis];
    bass-thin overall until equalised (6 dB/octave) [2sw].
15. **The bill for a tiny cardioid / superdirectivity**: the beam sharpens and hiss rises until
    it buries the voice [cin][phx][2sw]; raw output (thin, no bass), then EQ'd (full again)
    with hiss rising as frequency falls, then with a 1 dB mismatch the bass from behind
    returns [mus] [sound; self-noise realistic, e.g. typical MEMS ~30 dBA, check]; hiss
    stepped up in the bed as spacing shrinks [phx].
16. **The critical-distance switch**: one talker at 2 m in a reverberant room through omni,
    cardioid, hypercardioid: the room recedes. [mus] [sound; reverb rendered as an isotropic
    diffuse tail so the D-to-reverb relation holds]
17. **ITD and ILD on headphones**: a click moved by delay only (0 → 0.66 ms, or 0.1 ms jumps)
    travels across the head; then the same click with only a level difference
    [cin][phx][2sw] (needs a script-written stereo WAV; `pan` is level only [phx]).
18. **The head as a baffle**: a source circling the listener, low-passed (< 500 Hz) then
    high-passed (> 3 kHz), binaural with a spherical-head model: the low band keeps a timing
    cue but no level change; the high band jumps ear to ear. [mus] [doubt: generic head
    models localise poorly front/back and in elevation; fine for left/right]
19. **Tuning fork twirl** (recorded or simulated quadrupole): four silences per turn. [mus]
    [sound]
20. **The staircase chirp**, simulated, step count shown. [mus] [sound]
21. **Beats as a moving pattern**: 440 and 441 Hz from two speakers at two seats: the pulses
    are out of step. [mus] [sound; two seats one after the other, or one per ear with a
    picture showing which]
22. **The Leslie**: a rotating horn about its own centre (pure tremolo, deeper in treble), then
    off-centre (tremolo plus Doppler wobble). [mus] [sound]
23. **A sonic-boom crack** as the Doppler source crosses Mach 1 (`whoosh` then `pop`). [phx]

## 9. Transitions

1. **Pebble → fan → spear**: beads are added to the same field; the picture never cuts. [cin]
2. **Field → polar curve**: the field `blend`s to intensity, the polar curve rises out of it,
   the field fades and the curve stays [phx]; or a ring far from the sources is marked and its
   brightness unrolls into the polar pattern ("what that ring sees") [2sw].
3. **Field / polar plot → phasor chain**: the probe on the rim drops its arrows into the band
   above, the chain grows as the field fades back a step [cin]; or pick a direction on the
   polar plot, zoom into it, and its length opens into the chain that adds up to it [2sw].
4. **Chain → unit circle**: each arrow's turn ψ becomes a point e^(iψ); the closing polygon's
   corners become the roots of unity; the necklace dissolves into the circle [2sw]; the
   chain's probe angle is locked to the circle's probe point (same complex number), camera
   slides across [phx]. **Polar curve → unit circle**: the curve's angle axis wraps onto the
   complex circle like a crown [cin].
5. **Unit circle → atlas**: the circle shrinks into one tile; the camera pulls back to the grid
   of every array. [2sw]
6. **Iris close**: the polygon closing at a null is shot as a camera iris; the null's black
   becomes the next scene's black. [cin]
7. **Click fan → its spectrum → ψ-strip**: the spectrum becomes the pattern. **ψ-strip → slide
   by ψ₀ → click fan tilts → steering.** [mus]
8. **Steering with phases → rainbow → delays → white beam → reverse the arrows → a mic array
   listening.** [mus]
9. **Run backwards (reciprocity)**: the transmitting beam / delay staircase reverses into a
   listening beam without leaving the stage; speaker icons turn into mic icons; nothing else
   changes. [cin][2sw]
10. **Lift off the plane**: the 2D field tilts back, the camera rises, the plane becomes the
    globe's equator (2D → 3D) [cin]; the u-pattern lifts off the page and spins into the 3D
    balloon [2sw]. Reverse: the balloon flattens onto the plane (orbit → top-down) and
    becomes the 2D polar curve [phx].
11. **Globe → map**: the sphere unpeels into the flood landscape. [cin]
12. **Descent into one element**: zoom into one bead and find it is itself a small pair of mics
    (pattern multiplication). [cin]
13. **Circle walk → zoom into the speaker's cone → it becomes a row of points → the click
    fan.** [mus]
14. **Tuning fork (four nulls) → two sources out of phase → in phase → N in a row**: the fork
    is the smallest array. [mus]
15. **Piston pencil → zoom out**: the shrinking pencil is followed out into the near-to-far
    zoom. [phx]
16. **Beam swings to endfire → the array becomes the jet's path.** [phx]
17. **Beam-map row lifts and curls into a polar curve.** [phx]
18. **Mic array at a party → shrink to a headband → beam swells to the room's size → two mics
    1 cm apart → the cardioid builder.** [mus]
19. **Cardioid heart → its bubble in a reverberant room (D) → the listener's own head as the
    bubble's first owner.** [mus]
20. **Staircase (click → chirp) → flip time: a chirp into the array → the pitch sweep at a
    seat**: same object heard forward and back. [mus]
21. **Shrink to the head / array to head**: the cocktail ring's listener is the line of beads
    curled round a head [cin]; two mics slide to the sides of a circle that grows into a head
    [2sw]; the ring array's beacons slide onto a headband circle [phx].
22. **Frequency as colour drift**: when frequency turns, the whole field shifts hue along the
    spectrum, so a cut between frequencies is never needed. [cin]

## 10. Endings

1. **The ledger reassembled**: ψ = kd sin θ → AF = sin(Nψ/2)/(N sin(ψ/2)) → width λ/L →
   sin θ₀ = cτ/d → D = peak/average = N → N² / (n+1)² with its bill, each lit as named, each
   with its picture as a thumbnail glow, over the globe of light [cin] / the final carpet
   [2sw]. [cin][phx][2sw]; with ka = 1 beside the circle walk [mus].
2. **The headband in the crowd, steered by gaze**: a head with a ring of mics; the beam (and
   the field behind it) turns as the head turns; one voice steps forward in the sound
   [cin][mus][phx][2sw]; last line: your hearing is measured in wavelengths [cin]; the three
   formulas (delay, beam width, D) printed beside the meters [mus]; ending on how small it can
   be: the ladder plot with the headband in the superdirective corner [2sw].
3. **Back to the opening question with new ears.** The pebble alone again, now an array of
   N = 1 with D = 1, and the viewer knows what it would take to give it a direction [cin];
   the circle walk: predict the curves for a speaker never seen, then hear it [mus]; the
   "where is it silent?" finger: predict every dark ray for d = 3λ, a case not shown before
   [2sw]; the voice behind the head: the mouth a small piston, the head a baffle, why "s"
   sounds die first [phx]; the staircase chirp, its pitch computed before it plays [mus]; the
   tuning fork's four lobes, "every sound you hear has a shape in direction" [mus].
4. **Scale-out lift**: headband → stadium line array → the VLA → a sky of radio antennas; the
   same sum of arrows, the same λ/L at every scale. [cin]
5. **The flower closes**: the breathing flower runs backwards, petals folding into the red
   circle: below a certain note nothing has a direction. [cin]
6. **The full beam map last**: every frequency, every angle, one funnel; the camera pulls out
   until it is a small glowing cone. [phx]
7. **The atlas, lit**: pull back to the whole atlas, every tile breathing as the frequency knob
   turns; the viewer knows every region. [2sw]
8. **The hold that turns into the listener**: the searchlight hold returns, the arrows reverse,
   it is now listening, and the beam points at the viewer. [2sw]
9. **You are the array**: pull back from the headband to the head, ears as two elements, the
   pinna's notch as a filter; end on a sound placed behind the viewer. [mus]
10. **Listen to your room**: invite the viewer to walk around their own speaker. [mus]
11. **The prism**: noise through the row, the spectrum fanned across the frame, every colour a
    note; one last switch to delays folds it into a single white beam. [mus]

## 11. What phasor has / lacks [phx] (in full)

### Has (exact names and params)

- `ac.Directivity(kind="array"|"piston"|"cardioid", elements, spacing (m), radius (m),
  frequency (Hz), steer (deg from +x), pos, size)`: glowing polar curve of normalised
  pressure magnitude, unit-gain guide ring, brightness by sqrt(gain) so side lobes are
  fainter; `steer`, `frequency`, `elements`, `spacing` all tween (`sweep`, `morph`).
  Semantics: kind, steer, peak_gain, elements/spacing/frequency. Math in
  `ac_math.array_directivity`, `piston_directivity` (2 J1(x)/x, back half zero),
  `cardioid_directivity`.
- `ac.Interference(sources, frequency, speed, time, phases (deg), amplitudes (signed),
  onsets, mode="field"|"intensity", blend, pos, size, gain, hue_cycles, isolines, fade,
  ambient, contrast)`: per-pixel field of up to 64 point sources (`wave_field` kernel),
  prism heat map, beacons pulsing with their own phase; `sources` tween (slide fringes),
  `onsets` switch sources on one by one with rings, `blend` freezes the waves to intensity.
- `ac.PhasedArray(count<=64, spacing (wavelengths), steer, center, layout="line"|"ring",
  axis, ray, amplitudes, onsets, ...)`: same field with steering phases and a beam ray;
  semantics `beam_direction_deg`, `phases_deg`, `beamwidth_deg`.
- `ac.Doppler(speed (Mach), frequency, time, pos, size)`: rings, Mach cone, hue by heard
  frequency; semantics `frequency_ahead/behind`, cone half-angle.
- `cx.DomainColoring(function, a, radius, lines, ambient)` in the prism look: the array
  polynomial on the z plane, zeros glowing; animate `a` to rotate/steer.
- `filt.PoleZero(kind="custom", zeros, probe)`, `filt.FrequencyResponse(plot, scale="db",
  reveal)`, `filt.transfer_plane`: the array as an FIR filter, probe round the circle.
- `filt.PhasorField(poles, residues, tick, layout="line"|"spiral"|"grid", order, scale,
  decay, rings)`: rotating hands, hue by angle, exact blur; usable as per-element phase
  clocks.
- `fourier.Aliasing(frequencies, fs, wheel, spectrum)`: spatial aliasing analogue;
  `fourier.Spectrum`, `fourier.PartialSum` (Dirichlet / Gibbs), `fourier.Spectrogram(wav=,
  playhead=)` for beamformer output; `fourier.Winding` (centroid = DFT/N: the
  "sum of arrows, divided by N" idea in another costume).
- `linalg.Arrow(start, end)` (features `tip`), `linalg.Matrix` (live entries) for weights
  and steering vectors.
- `geo.ParametricSurface(fx, fy, fz, u_range, v_range, color_by="radius")` and orbit camera
  for 3D balloons; `geo.ParametricCurve` for any polar formula (fx = r(t) cos t).
- `Equation`, `Counter(value=expr(...))`, `Tracer`, `Value`, verbs `sweep` (with readout),
  `morph`, `transform`, `write`, `focus_pull`, `dim_others`; camera `height` morphs by
  factors (log zoom).
- Sound: `s.bed(path, start, end, gain, fade)`, `s.cue(at, "tone"|"tick"|"chime"|"whoosh"|
  "pop"|"swell"|file, gain, pan, midi, dur, voice)`; any WAV the script writes with
  `soundfile`; `Engine.sound_report()`; owner's own voice takes.
- `cloud.PointCloud(source="points", points, twinkle)` for noise fuzz; `Image(path,
  preset="luminous")` as a last resort for a precomputed picture.
- Scene-local types and composites (ADR 0005: `Params` + `draw`, or `build(state)`), so
  anything below can be built inside the scene's folder first.

### Lacks (and the closest substitute)

1. **`ac.PhasorChain`**: arrows tip to tail for a direction theta, with the resultant, the
   inscribing circle, hue by element, tracking a `theta` param; semantics = |AF|. Substitute:
   scene-local composite of `linalg.Arrow`s.
2. **Weights on `ac.Directivity`**: per-element amplitudes and phases (tapers, differential
   pairs, superdirective sets), arbitrary element positions, an element pattern multiplied
   in; plus `scale="db"` with a floor and dB rings. Today it is uniform weights, linear
   magnitude, three fixed kinds. Substitute: `geo.ParametricCurve` with a formula.
3. **First-order family**: `kind="first_order"` with `a` (omni share) to morph figure-8 ->
   hypercardioid -> supercardioid -> cardioid -> omni, reporting D.
4. **Directivity factor in semantics**: D and DI (dB), half-power beamwidth, sidelobe
   level, null angles, for every kind (2D curve but 3D D, stated).
5. **Beam map heat map** (angle x frequency): no generic grid heat map object (only the
   `heat_shade` kernel with `grid=`). Substitute: scene-local `ctx.field` type.
6. **3D balloon object** (`ac.Balloon`) with the average-intensity sphere drawn inside, and
   the 2D polar slice it came from.
7. **Plane wave / far source receive field**: an incident plane wave arriving at an array,
   and the array's summed output as a trace (receive mode). Substitute: a source far off
   frame in `ac.Interference`.
8. **Wideband / pulse fields**: a click (not a tone) from each element with delays, showing
   delay-and-sum in time; `onsets` only switch continuous tones on.
9. **Scattering by a head** (a rigid sphere or circle): the shadow and creeping wave behind
   it, ILD rising with frequency; no object (FDTD `PressureSlice` is a room only).
10. **Binaural rendering / HRTF** in the sound bed: `pan` is level only; ITD needs a
    script-written stereo WAV.
11. **Mic self-noise model**: white noise gain / noise amplification readout for a weight
    set.
12. **Visible-region arc** on the unit circle as a first-class object (draw the arc |psi| <=
    kd, the probe, wrap count) to pair with `cx.DomainColoring`.
13. **Units bridge**: `PhasedArray.spacing` in wavelengths vs `Directivity.spacing` in
    metres; a shared convention (or `spacing_wavelengths` on Directivity) would stop scenes
    converting by hand.

Merger's notes on gaps the other lenses' pictures would also hit (not [phx]'s list, added
for the planner): the click fan, staircase, pitch sweep and comb walk [mus] all need lacks
#8 (pulse fields) or a scene-written WAV plus `fourier.Spectrogram`; the head-in-the-wave
pictures [cin][mus][2sw] need lacks #9; the atlas [2sw] needs many small `ac.Directivity`
tiles (possible today, uniform weights only); the shattering pattern and the family slider
need lacks #2/#3; the flood landscape [cin] and the grating-lobe lattice [2sw] have no
object (scene-local `ctx.field`).

Merger's consistency note: the earcup "953 Hz" [phx] is c/(2d) for d = 18 cm, the onset of a
grating lobe for steering to endfire (d = λ/2); broadside, the first grating lobe needs d = λ,
i.e. ~1.9 kHz [2sw]. Both are right for their condition; say which one on screen.

## 12. The six strongest ideas in this group

1. **The phasor chain / necklace closing into a polygon** [cin][mus][phx][2sw]: all four lenses
   found it independently; it is the one picture that makes "pattern = sum of arrows", the
   null, and λ/L visible in the same frame, and it is built from the viewer's own e^(iθ).
2. **The polynomial on the unit circle with the visible arc** [cin][phx][2sw]: one stage holds
   nulls, beam, grating lobes and steering; spacing = how much circle you walk is a genuine
   "aha", and phasor's prism domain colouring already draws it.
3. **"The array only sees ψ": walking = changing pitch (ψ-strip, click fan, pitch sweep)**
   [mus]: turns every polar plot into something heard standing still, and links grating lobes
   to repetition pitch; a fresh, ear-first route to the Fourier view the viewer already owns.
4. **The balloon of fixed volume / globe of light with D = N in exact steps** [cin][phx][2sw]:
   makes "a beam is a loan, not a gift" and D = peak/average undeniable, and answers the
   free-energy opening question directly.
5. **The two-mic cardioid builder plus its noise snowfall / shattering weights**
   [cin][mus][phx][2sw]: the small-but-directional puzzle, its solution and its bill in two
   linked pictures; this is the person's headphone problem on screen.
6. **The sound prism (phase steering squints, delays fold the rainbow white)** [mus]: a
   playful, beautiful, audible picture in the prism look that teaches a real design rule
   (true delays, not phase shifts) and connects to the CD rainbow.
