# Round 1: musician (craft lens: what can be heard?)

The lens in one line: **at every angle, a source is a filter.** What you hear from direction
θ is the source's own shape seen along that direction and read as time. On the axis every
part of the source arrives together (one click, flat spectrum); off the axis the arrivals
spread out (a smear is a low-pass; a train of separate clicks is a pitch). Beams, nulls,
sidelobes, grating lobes and steering are all things the ear can hear before the eye sees
them. Every listening demo below is marked **[sound]** (works physically and perceptually,
as far as I can check), **[doubt]** (works physically, perception or rendering is risky,
with the reason) or **[check]** (a number to verify before use).

Rendering rule for every demo (applies throughout): anechoic simulation, listener moved
**on a circle around the source at fixed radius**, always facing it, unless said otherwise.
On a circle the distance never changes, so there is no 1/r change and no Doppler shift
(the radial speed is zero); the only thing that changes is direction. Render to one ear or
mono where the point is a comb filter (two ears hearing two different combs partly cancel
the colouring: binaural decoloration). Tell the viewer to use headphones: laptop and phone
speakers have no bass below about 200 Hz, which kills every "bass stays" contrast.

---

## 1. Opening questions (14)

1. **Twirl a tuning fork beside your ear. Why does it go almost silent four times every
   turn?** (A fork is two tines pushing air in opposite directions: a quadrupole, loud along
   two axes, nearly silent on the diagonals between them.) [sound] Something the viewer can
   try right now with any fork, or a ringing wine glass.
2. **Walk around a loudspeaker while it plays music. Behind it the music is dull, yet the
   bass is just as loud. Why does the speaker throw its treble forward and its bass
   everywhere?** [sound]
3. **Turn your back while talking and people lose your consonants but not your vowels. Why?**
   (Speech above about 2 kHz is beamed forward by the mouth and head; vowels' energy is
   lower and spreads.) [sound]
4. **Clap at the foot of a big stone staircase and it chirps back, like a bird. Where does a
   pitch come from, when you made a click?** (The steps are an array of reflectors; the
   echo is a click train; its spacing is a pitch.) [sound] [check: the chirp's frequency range
   depends on step size and where you stand; roughly a few hundred Hz to about 1 kHz for
   ~30 cm steps.]
5. **Two speakers, one tone. Walk across the room: loud, silent, loud. Play noise instead and
   the silence turns into a whoosh, like a jet flanger. What is the whoosh?** [sound if
   rendered to one ear; see the rendering rule]
6. **Concert sound crews stack subwoofers in pairs with one facing backwards. Why would
   pointing a speaker backwards make the stage behind it quieter?** (Cardioid sub array: the
   same "delay and subtract" as a cardioid microphone.) [sound]
7. **Can two microphones one centimetre apart hear only what is in front of them? And what
   does that cost?** [sound]
8. **A soundbar sends English to one seat and French to the next. Why does the bass of both
   languages reach both seats?** [sound]
9. **How long would a row of microphones need to be to pick one voice out of a party?** (At
   300 Hz, metres; at 3 kHz, a forearm.) [sound]
10. **Why does a trumpet sound brighter when the bell points at you, and why do horn players
    face their bells backwards?** [sound]
11. **Your ears are 18 cm apart. How do you know whether a voice is in front of you or behind
    you?** (Two ears alone cannot tell: the same cone of confusion every two-element array
    has. The head and the pinna break the tie.) [sound]
12. **Stand to the side of a row of speakers and send one click through all of them. You hear
    a note, not a click. Which note, and why?** [sound]
13. **Two speakers play 440 and 441 Hz. Every listener in a row hears the beat, but not at the
    same moment. What is moving?** (The interference pattern itself sweeps across the room
    once per second.) [sound]
14. **Is "directional" a property of the sound or of the thing making it?** (Same speaker,
    two notes, two different patterns.)

## 2. Destinations (7)

1. *(obvious)* A source beams when it is large compared with the wavelength: the beam is
   about λ/L radians wide, so the same speaker is a searchlight for treble and a lamp for
   bass. The viewer can predict, for any speaker, the frequency above which it starts to beam
   (ka ≈ 1, f ≈ c/(2πa); about 550 Hz for a 10 cm radius woofer).
2. **Directivity is a filter that depends on direction.** At angle θ the source's impulse
   response is its own shape projected onto the line of sight, read as time: a single click
   on axis, a smear (low-pass) for a continuous source, a click train (comb, pitch) for a row
   of separate elements. The beam pattern and the frequency response off axis are the same
   function: the Fourier transform of the aperture, which the viewer already knows.
3. **The array only sees one number, ψ = 2π (d/λ) sin θ.** Walking (changing θ) and changing
   the pitch (changing λ) slide along the same curve. So you can hear the whole beam pattern
   standing still, by sweeping the pitch; and "grating lobe" and "repetition pitch" are the
   same thing.
4. **Steering is lining up the clicks.** Delay each element so the clicks arrive together at
   the chosen angle: true delays steer every note the same way (a mirror); fixed phase shifts
   steer each note a different way (a prism, a sound rainbow).
5. **D, peak over average, is exactly how much quieter the babble gets.** In a room full of
   sound from every direction, a listener with directivity D hears the noise D times weaker
   relative to the voice in the beam, and can stand √D times farther from a talker before the
   room drowns them (critical distance). Cardioid 4.8 dB, hypercardioid 6 dB: numbers you
   can hear.
6. **Small and directional is possible but noisy.** Two close mics can make a cardioid at any
   frequency, but its output falls 6 dB per octave toward the bass, and the gain that restores
   it also lifts the mics' own hiss: superdirectivity is heard as hiss. A 1 dB mismatch
   between the mics opens the cardioid's back door at low frequencies.
7. **You are already an array.** Two ears 18 cm apart plus a head that shadows treble: the same
   physics (bass wraps, treble beams) is how you locate sound, and its blind spot (front/back
   confusion) is the blind spot of every two-element array. A directional headphone is a
   second, steerable head.

## 3. Central pictures (16)

Each: how it fills the frame, how it moves, what it proves.

1. **The circle walk.** Frame: top-down plane, the speaker a small glowing disc at centre, the
   listener a dot on a circle of radius 2 m around it; overlaid, three polar patterns drawn as
   glowing closed curves in the colours of three bands (bass red, nearly a circle; mid gold,
   an egg; treble violet, a narrow lobe with sidelobe petals). Along the bottom edge, a
   spectrum at the listener's position. Motion: the listener walks once round; where each
   curve crosses the listener's radius the band's bar rises and falls; the spectrum tilts
   darker as the walk goes behind. Proves: off-axis loss grows with frequency, the bass curve
   barely dents, and (because the radius is fixed) nothing but direction changed.
2. **The click fan.** Frame: a row of N glowing element dots on the left third; the right two
   thirds are a time axis. Motion: one click leaves all elements; for the listener's angle θ
   (a ray from the row, turnable) the arrivals stack on the time axis as N spikes. At θ = 0
   they coincide in one tall spike; as θ turns, they fan apart into a train with spacing
   Δt = d sin θ / c; for a continuous source the spikes merge into a flat-topped smear of width
   L sin θ / c. Beside it, the spectrum of that train (its Fourier transform) is drawn live.
   Proves: the off-axis response is the aperture read as time; the smear is a low-pass whose
   first zero is at f = c/(L sin θ), i.e. the null angle is sin θ = λ/L; the train's spacing
   is a pitch at c/(d sin θ), i.e. the grating lobe.
3. **The ψ-strip.** Frame: one long horizontal glowing curve, the array factor
   |sin(Nψ/2)/(N sin(ψ/2))|, across the full width; above it two dials, "angle" and "pitch".
   Motion: turn the angle dial, a reading cursor slides along the curve; reset, turn the pitch
   dial, the same cursor slides along the same curve; a tone plays whose loudness follows the
   cursor. Proves: walking and changing pitch are the same move; the pattern is periodic in ψ
   (main lobe returns every 2π: grating lobes), and only the window ψ ∈ [−kd, kd] is "visible".
4. **The sound prism.** Frame: a row of 16 speakers along the bottom; a fan of beams spreads
   upward, each beam coloured by its frequency along the spectrum (prism look: low red at one
   side, violet at the other). Motion: white noise goes in with a fixed phase step between
   elements; the rainbow fans out; a listener walks across the top and their sound is a
   whistle whose pitch slides with their position. Then switch the fixed phase steps to true
   time delays: the rainbow folds into one white beam. Proves: phase steering squints (sin θ
   depends on λ), time-delay steering does not; a sound rainbow is a diffraction grating, the
   same as a CD's rainbow.
5. **The chord beams.** Frame: a 1 m line array at the bottom; three nested beams in three
   colours for C3, C5, C7 (wide, narrower, narrowest, each with its own sidelobes); a small
   keyboard at the listener with the three keys glowing by their loudness. Motion: listener
   walks across; C7 drops out first, flickers back in its sidelobes, C5 next, C3 barely
   changes; the chord rearranges itself. Proves: width ∝ λ/L, octave up = half the width;
   sidelobe nulls sit at different angles for different notes.
6. **The comb walk.** Frame: two sources a metre apart, the full field around them drawn as
   interference fringes (hyperbolas), many frequencies superposed so each fringe family has
   its colour; the listener crosses in front. Under the listener, the spectrum with notches.
   Motion: as the listener walks, the notches slide up and down the spectrum and the noise
   flanges. Proves: notches where the path difference is an odd number of half wavelengths;
   two-source interference in space is a comb filter in frequency.
7. **The staircase.** Frame: a stepped pyramid side view filling the right two thirds, a
   clapper on the left. Motion: the clap's wavefront climbs the steps; each step returns an
   echo; the echoes reach the clapper as a click train whose spacing grows (higher steps are
   farther and more slanted); a spectrogram strip at the bottom draws a falling chirp. Proves:
   a periodic structure turns a click into a pitch, c/(2·step spacing seen along the line of
   sight); this is the grating lobe heard.
8. **The cocktail party.** Frame: top-down room, three talkers as coloured glows around a head
   with a headband of 6 mic dots; the array's beam a translucent lobe from the head, its width
   shown at two frequencies (a fat red lobe for 300 Hz, a slim violet one for 3 kHz). Motion:
   the beam turns from talker to talker; three level meters (one per talker) show which is
   heard. Proves: delay-and-sum steering works; low frequencies of the "rejected" talkers leak
   because the beam at 300 Hz is nearly as wide as the room.
9. **The cardioid builder.** Frame: two mic dots 1 cm apart at centre; a plane wave sweeps in
   from angle θ; two phasors (front mic, delayed back mic) at the side, their difference
   arrow; a polar curve being traced. Motion: θ turns once round; the difference arrow's
   length draws 1 + cos θ, a heart; then frequency sweeps down and the whole heart shrinks
   (6 dB per octave) but keeps its shape; restore the size with gain and a hiss floor rises in
   the bass. Proves: delay-and-subtract gives a frequency-independent pattern; its cost is
   sensitivity, paid in noise.
10. **The critical-distance bubble.** Frame: top-down room filled with a faint swirl of
    reverberant sound coming from all directions; one talker, one listener; around the
    talker a bubble inside which the direct sound beats the room. Motion: swap the
    listener's ear from omni to cardioid to hypercardioid; the bubble swells by √3 then √4 =
    2; the talker's voice clears. Proves: D is peak over average, so it is how much of the
    all-directions room sound is rejected; r_c ∝ √D.
11. **The head shadow.** Frame: a sphere (head) at centre, a plane wave arriving from the
    left; the pressure field around it drawn as a glowing field. Motion: frequency rises from
    200 Hz to 6 kHz: at low frequency the wave wraps round, both sides equal; at high frequency
    a shadow forms on the right; an ILD meter climbs from ~0 to 15-20 dB. Proves: the head is a
    baffle whose directivity is set by ka (radius 8.75 cm, ka = 1 near 620 Hz), the same law
    as the speaker in picture 1.
12. **The Leslie.** Frame: a rotating horn seen from above, its beam a lighthouse sweep;
    beside it the waveform at a fixed listener, split into bands. Motion: the horn spins at
    6 rev/s; treble band pulses deeply, bass band barely; then the horn's mouth is moved off
    the axis of rotation and a pitch wobble (Doppler) joins the tremolo. Proves: a rotating
    beam is heard as tremolo whose depth grows with frequency; the classic organ effect is
    directivity made into music.
13. **The moving fringes.** Frame: two speakers and a row of ten listeners; between them the
    fringe pattern. Motion: tones 440 and 441 Hz; the fringes rotate once per second;
    listeners pulse in sequence like a stadium wave. Proves: beats are an interference pattern
    moving past you; and walking through a still pattern at speed v makes the same pulse, the
    Doppler difference between the two sources.
14. **The phasor necklace.** Frame: at the listener's position, N arrows tip-to-tail, one per
    element, filling the frame; Motion: as θ turns, each arrow rotates by ψ more than the last;
    the chain curls from a straight line (all in phase, loud) to a closed polygon (silence, a
    null) to a curl that partly opens (sidelobe) and, at ψ = 2π, straight again (grating
    lobe). The tone heard follows the chain's length. Proves: nulls are closed polygons; the
    first null is at Nψ = 2π.
15. **The pitch sweep at a seat.** Frame: listener fixed at 30° off a row of 8 speakers 5 cm
    apart; a spectrogram fills the frame. Motion: a chirp from 100 Hz to 20 kHz plays; the
    spectrogram shows the level rising and falling in lobes, then a full-height flash at
    13.7 kHz (grating lobe), and again periodically. Proves: at a fixed angle the array factor
    is a periodic function of frequency with period c/(d sin θ).
16. **The two-ear cone.** Frame: a head from above, the ear axis horizontal; a cone of
    directions around that axis glowing; sources on the cone (front-left and back-left at the
    same angle from the axis). Motion: both sources produce the identical pair of arrival
    times; then a pinna/head filter is switched on and their spectra part. Proves: a line of
    two elements is symmetric about its own axis and cannot tell front from back; breaking the
    symmetry needs a baffle or an element off the line.

## 4. Ways of seeing each insight (8)

1. **Beam width ∝ λ/L** as sound (bass stays, treble dims), as phasors (the chain curls
   faster across a longer row), as time (a longer smear is a lower low-pass), as a Fourier
   pair (a wider box has a narrower sinc).
2. **Nulls** as silence on a pure tone, as a closed polygon of phasors, as a notch in a noise
   spectrum, as a whoosh when the notch moves.
3. **Grating lobes** as a beam in the wrong place, as a pitch heard off axis from a click, as
   aliasing in space (spatial sampling with d > λ/2), as a diffraction order, as the staircase
   chirp.
4. **Steering** as tilting the click fan so the clicks line up at θ₀ (the delays undo the path
   differences), as sliding the ψ-strip by ψ₀, as turning a head.
5. **Reciprocity** as playing the same sound out of the array and into it: the beam you send
   and the beam you hear through it sound identical.
6. **Directivity factor D** as a number (peak over average), as dB (10 log D), as a bubble
   radius (√D), as babble suppression heard.
7. **Superdirectivity** as a polar curve that keeps its shape while shrinking, as the gain
   knob that restores it, as hiss.
8. **The head** as a sphere baffle (ILD), as a two-element array (ITD, the cone), as a filter
   bank (the pinna's elevation notch).

## 5. The math (12)

1. **Path difference to phase.** Two points d apart, listener far at angle θ: extra path
   d sin θ, extra delay d sin θ / c, extra phase ψ = k d sin θ with k = 2π/λ. Worked: d = 0.5 m,
   θ = 30°, c = 343 m/s: Δt = 0.73 ms.
2. **The click train and its pitch.** N clicks spaced Δt have a spectrum with peaks at
   multiples of 1/Δt. Worked: 1/0.73 ms ≈ 1.37 kHz. This is the grating lobe: at f = c/(d sin θ),
   ψ = 2π, every element is back in phase. Callback: a sampled signal's spectrum repeats every
   1/T.
3. **The array factor from a geometric series.** Σ_{n=0}^{N−1} e^{inψ} = (1 − e^{iNψ})/(1 − e^{iψ}),
   magnitude |sin(Nψ/2)/sin(ψ/2)|. Callback: the geometric series and Euler's formula
   (e^{iθ} − e^{−iθ} = 2i sin θ). First null Nψ = 2π → sin θ = λ/(N d) = λ/L.
4. **The continuous source: box to sinc.** A uniform line of length L seen at angle θ is a box
   of duration L sin θ / c; its Fourier transform is sinc, first zero at f = c/(L sin θ).
   Callback: they already know box ↔ sinc from their signals course. Same result as 3 with
   N → ∞.
5. **The piston.** Disc radius a: pattern 2J₁(ka sin θ)/(ka sin θ), first null at ka sin θ = 3.83.
   Worked: a = 10 cm at 4 kHz, k = 73 rad/m, ka = 7.3, first null at 31°. Beaming begins
   near ka = 1: f = c/(2πa) ≈ 550 Hz for a = 10 cm; a 1.25 cm tweeter: ≈ 4.4 kHz. (J₁ only
   named, shown as "the circle's version of sinc"; derivation left out.)
6. **Steering delays.** τ_n = n d sin θ₀ / c lines up the clicks at θ₀; the pattern becomes the
   same curve in ψ − ψ₀. Phase-only steering (fixed ψ₀) points at sin θ₀ = ψ₀ λ/(2π d): moves
   with λ (the prism). Grating-lobe-free steering to any angle needs d < λ/2. Worked: speech
   up to 8 kHz, λ = 4.3 cm, d < 2.1 cm.
7. **Cardioid.** Front mic minus back mic delayed by d/c: for a plane wave from θ,
   y = 1 − e^{−ikd(1 + cos θ)} ≈ ikd(1 + cos θ) for kd ≪ 1. Pattern (1 + cos θ)/2, independent of
   frequency; level ∝ kd, i.e. +6 dB per octave. Worked: d = 1 cm, 500 Hz: kd = 0.092, on-axis
   output 2kd = 0.18 (−15 dB) of one mic.
8. **Directivity factor.** D = 4π I_max / ∫ I dΩ. Cardioid D = 3 (4.8 dB), hypercardioid D = 4
   (6.0 dB), the most any two closely spaced mics can do; N closely spaced endfire: up to N²
   ("order n gives (n+1)²"). Broadside N elements at λ/2: D = N. Broadside line, L ≫ λ: D ≈ 2L/λ.
   Worked: 1 m column at 3.4 kHz: D ≈ 20 (13 dB); at 343 Hz: D ≈ 2 (3 dB).
9. **Critical distance.** Direct sound ∝ D/r², reverberant ≈ constant; equal at r_c ∝ √D.
   Worked: r_c = 1 m with an omni ear becomes 2 m with a hypercardioid. [check: the diffuse
   field formula r_c ≈ 0.057 √(D V / T₆₀) for the numbers chosen]
10. **Noise cost.** Mic self-noise is uncorrelated, so it adds in power (×2 for two mics) while
    the signal is shrunk to 2kd; restored by EQ, the noise rises by about 1/(2(kd)²) in power.
    Worked: d = 1 cm at 500 Hz ≈ +18 dB of hiss compared with one mic; at 100 Hz ≈ +32 dB.
    [check both]
11. **Mismatch.** Back mic gain g instead of 1: a source from behind leaves |1 − g| instead of 0.
    Worked: 1 dB mismatch, |1 − g| = 0.12, against a front output of 0.18 at 500 Hz: front/back
    only 3.5 dB; at 2 kHz, 16 dB.
12. **The head.** ITD ≈ (a/c)(θ + sin θ) (Woodworth), a = 8.75 cm: up to about 0.65 ms at 90°;
    ILD small below ~600 Hz (ka < 1), up to ~20 dB at high frequency. dB in one phrase: every
    20 dB is ten times the pressure; 1/r: the same sound spread over a sphere.
13. **Fringe spacing and beats.** Two sources d apart, tone λ: fringes at sin θ = mλ/d. Two tones
    Δf apart: the pattern turns with beat rate Δf. Walking at v across fringes of spacing s
    gives v/s pulses per second, equal to the difference of the two Doppler shifts.

## 6. Cases to test it on (10)

1. A 10 cm woofer and a 1.25 cm tweeter: where each starts to beam, why crossovers sit near
   2-3 kHz.
2. The human mouth and head (a ≈ 9 cm): beams above ~2 kHz, so consonants are directional.
3. A trumpet bell (≈ 6 cm radius) [check]: bright on axis, mellow off axis; horn players' bells
   point backwards on purpose.
4. A 1 m line array (soundbar or column): C3 vs C5 vs C7.
5. A stadium-sized array, d = 0.5 m: grating lobe pitch heard at 1.37 kHz at 30°.
6. A headband of mics, d = 5 cm, 8 elements: grating lobe at 6.9 kHz at endfire, 13.7 kHz at 30°;
   beam width at 1 kHz is λ/L = 0.34/0.35 ≈ 1 rad, about 57°: almost no beam.
7. Two mics 1 cm apart on an earcup: cardioid, hypercardioid, mismatch.
8. The tuning fork (quadrupole, four nulls).
9. A staircase pyramid (step ~ 26 cm tread and riser) [check reported chirp frequencies].
10. Your own head and ears (ITD, ILD, cone of confusion).
11. A cardioid subwoofer pair (two subs about a quarter wavelength apart at ~60 Hz, ≈ 1.4 m,
    rear one delayed and inverted): the stage behind goes quiet in the bass. [check spacing
    used in practice]

## 7. Connections (12)

To mathematics:
1. Box ↔ sinc and the comb ↔ comb Fourier pairs they already know: pattern = Fourier transform
   of aperture.
2. Sampling and aliasing: elements are samples of an aperture in space; grating lobes are
   aliasing; d < λ/2 is Nyquist in space.
3. FIR filters: an array with weights is an FIR filter in ψ; delay-and-sum is a filter whose
   taps sit in space. Window the weights (taper) to lower sidelobes, as with a windowed FFT.
4. Roots of unity: a null is N arrows summing to zero, i.e. the N-th roots of unity.
5. Geometric series: the array factor's closed form.

To the physical world:
6. Diffraction grating, CD rainbows: the sound prism is the same equation (d sin θ = mλ).
7. The Chichen Itza staircase chirp and the picket-fence echo.
8. Leslie speaker (rotating directional horn): directivity as an instrument.
9. Concert line arrays and cardioid subwoofer arrays.
10. Hearing aids with directional mics (two mics on one device, a few mm to ~1 cm apart);
    "hearing glasses" with mics along the temple (endfire).
11. Radar and radio telescopes: the same sums, light-speed delays.
12. Orchestra seating: horns aim backwards at the wall; violins radiate up; the conductor stands
    where the patterns are kind.

## 8. Things that can be heard (16)

1. **The circle walk** around a speaker, music then pink noise: dull behind, bass constant.
   [sound]
2. **Tuning fork twirl** (recorded or simulated quadrupole): four silences per turn. [sound]
3. **The chord whose notes drop out** at different angles (sustained C3-C5-C7 from a 1 m
   array, listener walking). [sound: pure tones make nulls very clear]
4. **The comb whoosh**: two sources of noise, listener walking: flanger. [doubt: render to one
   ear; with both ears the effect softens; also a pure-tone version, loud-silent-loud, is
   unmistakable]
5. **The click that becomes a note**: one click from a row of 8-16 speakers, heard at 0°, 15°,
   30°, 60°: a click, then a buzz whose pitch falls as the angle grows (repetition pitch).
   [sound for N ≥ ~6 and pitch in 200 Hz-4 kHz, i.e. d of tens of cm; with d = 5 cm the pitch is
   above 7 kHz and sounds like a tick, not a note: use a big array for this one]
6. **The staircase chirp**, simulated, with the step count shown. [sound]
7. **The sound prism**: white noise through a phase-stepped row; walking across turns the noise
   into a whistle sliding in pitch; switch to true delays and the whistle collapses back to
   noise everywhere except in one beam. [sound with N ≥ ~12; fewer elements give broad bands
   that sound like a moving filter rather than a whistle]
8. **The pitch sweep at a seat**: a chirp heard from 30° off a row: level rises and falls in
   lobes, then a full-strength flash at the grating-lobe frequency. [sound]
9. **Steering across a row of listeners**: a voice beam swept from seat to seat; at each seat the
   voice swells and the treble arrives first and leaves first. Then two beams carrying two
   languages: the far language's bass leaks into each seat. [sound]
10. **The cocktail party through a headband array**: three talkers; the delay-and-sum output
    steered to each. Honest result: the target clearer, the others not gone but thinner,
    bass-heavy. [sound; doubt if presented as "the others vanish": with 6-8 mics over 15-20 cm
    the suppression at speech frequencies is only a few dB below ~1.5 kHz]
11. **One null on one interferer** (two mics, delay-and-subtract aimed at the interferer): the
    interferer disappears, the target stays. [doubt: dramatic in anechoic simulation, much
    weaker with any room reflections; say so]
12. **A cardioid from the front, side and behind**: the same voice, same timbre, quieter, nearly
    gone behind. Contrast with the speaker walk: the speaker's back is duller, the cardioid's
    back is only quieter. [sound for an ideal cardioid; real ones colour a little off axis]
13. **The cost of a tiny cardioid**: the raw output (thin, no bass), then EQ'd (full again) with
    hiss rising as the frequency falls; then with a 1 dB mismatch, the bass behind comes back.
    [sound; self-noise level must be set realistic, e.g. a typical MEMS mic ~ 30 dBA, check]
14. **The critical-distance switch**: one talker at 2 m in a reverberant room, heard through an
    omni, a cardioid, a hypercardioid: the room recedes. [sound; reverb rendered with an
    isotropic diffuse tail so the D-to-reverb relation holds]
15. **Beats as a moving pattern**: 440 and 441 Hz from two speakers, heard at two seats: the
    pulses at the two seats are out of step. [sound; present as two seats one after the other,
    or one per ear with a caption-free picture showing which]
16. **The head as a baffle**: a source circling the listener, low-passed (below 500 Hz) then
    high-passed (above 3 kHz), binaural with a spherical-head model: the low band keeps a
    timing cue but no level change; the high band jumps from ear to ear. [doubt: generic
    head models localize poorly front/back and in elevation; fine for left/right]
17. **The Leslie**: a rotating directional horn, about its own centre (pure tremolo, deeper in the
    treble), then off-centre (tremolo plus Doppler wobble). [sound]

## 9. Transitions (8)

1. Tuning fork (four nulls) → two point sources out of phase → two in phase → N in a row: the
   fork is the smallest array.
2. Circle walk (one speaker) → zoom into the speaker's cone → it becomes a row of points → the
   click fan.
3. Click fan → its click train's spectrum → the ψ-strip: the spectrum becomes the pattern.
4. ψ-strip → slide the cursor by ψ₀ → the click fan tilts → steering.
5. Steering with phases → the rainbow (sound prism) → replace phases with delays → the white
   beam → reverse the arrows (reciprocity) → a mic array listening.
6. Mic array at a party → shrink it to fit a headband → beam swells to the size of the room →
   two mics 1 cm apart → the cardioid builder.
7. The cardioid's heart → its bubble in a reverberant room (D) → the listener's own head as the
   bubble's first owner.
8. Staircase (click becomes a chirp) → flip time: a chirp into the array → the pitch sweep at a
   seat; same object heard forward and back.

## 10. Endings (7)

1. **Back to the circle walk with new ears**: the viewer predicts the bass/mid/treble curves for
   a speaker they have never seen, then hears it. Ledger beside: λ/L, ka = 1, D.
2. **The party, steered by the viewer's gaze**: the headband beam follows a turning head from
   talker to talker; the same three formulas (delay, beam width, D) printed beside the meters.
3. **The staircase again**: the opening chirp, now with its pitch computed on screen before it
   plays, and it lands.
4. **The tuning fork again**: now the viewer sees its four lobes as a pattern and knows why the
   silences are on the diagonals; final line: every sound you hear has a shape in direction.
5. **You are the array**: pull back from the headband to the head itself, the ears as two
   elements, the pinna's notch as a filter; the video ends on a sound placed behind the viewer.
6. **Listen to your room**: the viewer is invited to walk around their own speaker.
7. **The prism**: noise through the row, the full spectrum fanned across the frame, every
   colour a note; one last switch to delays folds it into a single white beam.

## 11. For the headphones

1. **Use true delays, not phase shifts**, so the beam does not squint with pitch (the sound
   prism is the failure mode).
2. **Spacing**: d < λ_min/2 for no grating lobes when steering anywhere; for speech to 8 kHz,
   d ≈ 2 cm. Wider spacing is fine for a fixed forward (endfire or broadside) beam up to
   c/(d(1 + |sin θ₀|)).
3. **Beam width is set by size**: a 20 cm headband line gives λ/L ≈ 1 rad at 1.7 kHz and almost
   nothing below; below ~1.5 kHz only differential (superdirective) processing helps, and it
   costs hiss (≈ +18 dB at 500 Hz for 1 cm spacing) and needs matched mics (1 dB mismatch
   ruins it in the bass). Calibrate gain and phase per mic pair, or choose wider spacing.
4. **An endfire pair per earcup** (front-back, along the gaze) gives a cardioid or
   hypercardioid at every frequency; ear-to-ear broadside alone cannot tell front from back
   (the cone of confusion of a two-element array).
5. **Report directivity as D in a diffuse field**: it is the babble rejection; 6 dB of D doubles
   the critical distance.
6. **Latency**: if any outside sound leaks through the earcup, the processed copy arrives later
   and the two make exactly the comb filter of the comb walk; 5 ms latency puts notches every
   200 Hz. Closed cups, or under ~1 ms. [check the leakage level at which this matters]
7. **Keep the direction**: a beamformer outputs mono; re-spatialise it (or beamform per ear,
   preserving ITD/ILD) so the chosen voice still sounds where it is.
8. **Wind and handling noise** are uncorrelated between mics like self-noise, so a
   superdirective design amplifies them the same way.
9. **Steer with head tracking**: keep the beam fixed in the room while the head turns, using
   delays recomputed from an IMU.
10. **Test with the demos above**: the circle walk with a pink-noise source and the
    critical-distance switch are good bench tests for a prototype.
