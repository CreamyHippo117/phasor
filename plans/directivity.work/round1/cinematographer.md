# Round 1: Cinematographer (craft lens)

Question: what is the unforgettable shot, and how does each picture move, hold and become
the next? Midnight black, one picture owning the full frame, glowing strokes, hue that means
something. Written from imagination; no tool check.

Standing colour proposal (so the pictures below share one language):
- **Pressure field**: a heat map of light. Positive pressure warm (amber to white), negative
  cool (teal to violet), zero is black. Wavefronts are then bright crests on black; nulls are
  dark rivers. Brightness falls off with distance the way the sound does.
- **Phase** (where it is the subject: phasor arrows, the unit circle, steering delays): the
  full hue wheel. An arrow's colour is its angle, for the whole video.
- **Frequency** (where frequency is turning): a spectrum from deep red (low) to violet (high),
  so a stack of polar curves at many frequencies is a prism fan.
- **Intensity on the sphere / power**: a single hue (gold) whose brightness is intensity.
- Each element / microphone: a small white bead. The listener's or the beam's chosen
  direction: one highlight colour (a white-gold ray).

---

## 1. Opening questions

1. Stand in front of a loudspeaker, then walk around behind it. The bass stays, the cymbals
   vanish. Why does the same box send low notes everywhere and high notes only forward?
2. Why do people cup their hands around their mouth to shout, and why does it work better
   for "hey!" than for a hum?
3. Two speakers play the same note. You walk across the room in a straight line. Predict:
   where does it go quiet, and how many quiet spots will you cross?
4. A lighthouse throws a beam with a lens and turns it with a motor. Can a row of sixteen
   loudspeakers that never move throw a beam of sound, and swing it?
5. In a crowded room of a hundred voices, you want to hear one. If you could put as many
   microphones on your head as you like, how quiet could you make the other ninety-nine?
6. How big must a microphone be to hear only what is in front of it? (Guess a size for 1 kHz.)
7. Your hearing aid's two microphones are 1 cm apart, far smaller than any sound wave you
   care about. Yet it claims to "hear only forward". How can something that small have a
   direction?
8. Why does a bat shout at 50 kHz, and why does an owl have a dish for a face?
9. A megaphone is a cone. Why that shape and not a tube?
10. Is there a limit to how sharp a beam can be from a thing of a given size? And if you
    cheat it, who sends the bill?
11. Your head is in the way of every sound you hear. Is that a nuisance or a gift?
12. Play a chirp from a long line of speakers and stand off to the side: what will you hear?
    (Answer later: a sweep that drops out, comes back, drops out. The beam is a filter.)
13. If the arrows from all the sources add to nothing in some direction, where did that
    sound go?

## 2. Destinations

1. (Obvious) **Big sources beam, small ones don't**: what counts is size measured in
   wavelengths. Beam width is about λ/L.
2. **A beam is a sum of arrows.** In each direction, every piece of the source sends an arrow
   (a phasor) turned by its path delay; the beam is where they line up, a null is where they
   close into a loop.
3. **Steering is a tilt of delays.** Tilt the staircase of delays and the beam turns, with
   nothing moving. sin θ₀ = c·τ/d.
4. **Speaking and listening are the same pattern** (reciprocity): everything about beams is
   also about microphone arrays, so a headband is a sound telescope.
5. **Directivity is concentration, not creation.** The power on the sphere around the source
   is fixed; a beam only pours it into a smaller patch. D = peak / average, and in a room
   full of noise from everywhere, D in dB is exactly how much the wanted voice gains over the
   noise.
6. **The far pattern is the Fourier transform of the source.** Beam width × aperture ≈ λ is
   the same uncertainty as duration × bandwidth, which the viewer already has.
7. **The array factor is a polynomial on the unit circle.** Each direction is a point
   z = e^(iψ); the nulls are its roots, the Nth roots of unity; grating lobes are what happen
   when the walk goes around the circle more than once.
8. **There is a ceiling, and a trapdoor in it.** About N for N elements half a wavelength
   apart; up to N² if you squeeze them together and subtract huge signals: superdirectivity.
   The trapdoor costs noise, and the cost grows as frequency falls.
9. (Feeling) **The world of sound is sorted by size in wavelengths.** A head is a 600 Hz
   object; a tweeter is a 4 kHz object; a 1 m line is a 3 kHz searchlight; a 2 cm mic pair
   is a point that has learned to subtract.

## 3. Central pictures

Each: how it fills the frame / how it moves / what it proves.

1. **The pebble.** One white bead at centre, rings of warm and cool light expanding to the
   edges of the frame, dimming with distance. A thin probe circle sits at fixed radius and
   glows the same all the way round.
   *Moves:* rings breathe outward forever; the probe circle slowly grows, dimmer as it
   grows. *Proves:* a small source sends equally in every direction; pressure falls as
   1/distance (brightness on the probe vs radius, read as a number).

2. **The fan of dark rivers.** Two beads; the interference field fills the frame with bright
   spokes and black rivers radiating outward. A slider (or the beads drifting apart) pushes
   the spacing d from λ/4 to 4λ.
   *Moves:* rivers are born at the side (endfire) and sweep inward as d grows; each new river
   arrives with a soft click. *Proves:* a null sits where the path difference is half a
   wavelength; the number of rivers on one side is about 2d/λ (viewer counts them and checks).

3. **The spear condenses.** The line of beads grows one at a time, N = 2 → 32, at fixed
   spacing λ/2. The fan of rivers in the field crowds together until one bright spear leaves
   the line, with fainter feathers (side lobes) beside it.
   *Moves:* beads appear, the field re-settles after each; camera pulls back slowly to keep
   the whole line in frame as it lengthens. *Proves:* the beam narrows as 1/N, that is λ/L;
   the side lobes stay (about −13 dB), they don't vanish with size.

4. **The walk around the rim (phasor polygon).** The field picture from (3), and a glowing
   probe travelling around a large circle far from the array. At the probe, the N arrows
   (one per bead, each coloured by its phase) are drawn tip to tail and fill the frame's
   upper band as a chain.
   *Moves:* as the probe walks off the beam, the chain curls; at the first null it closes
   into a regular N-gon (and the probe goes black); past it the chain overshoots, unrolls
   into a small side lobe, curls again into two turns. *Proves:* the beam is the sum of arrows;
   a null is a closed polygon; the first null is where the total phase spread across the
   array is one full turn, kL sin θ = 2π, so sin θ = λ/L.

5. **The breathing flower (frequency turns).** A polar curve of one line array (or one piston)
   at centre, full frame. Frequency rises from 100 Hz to 10 kHz. The curve starts as a
   circle, flattens, pinches into a lobe, sprouts petals. Each frequency leaves its curve
   behind in its spectrum colour, so the end frame is a nested prism fan: red circle outside,
   violet needle inside.
   *Moves:* one number turns; the curve breathes, the trail accumulates. *Proves:* one object
   is omni when L ≪ λ and a searchlight when L ≫ λ; the transition is at L ≈ λ (marked by
   the moment the first null appears at 90°).

6. **The polynomial on the circle.** The polar plot from (5) is lifted and wrapped onto the
   unit circle of the complex plane (the viewer's own Euler circle). The N − 1 zeros sit on
   the circle as roots of unity, glowing black dots on a phase-coloured ring. A white walker
   moves along an arc of the circle as the observer direction θ sweeps −90° → +90°.
   |AF| is drawn as a radial height above the ring (a crown).
   *Moves:* spacing d turns: the visible arc lengthens (it is 2kd long); at d = λ/2 the arc is
   exactly one turn; beyond it, the walker passes z = 1 twice and a second full-height lobe
   rises: a grating lobe. Steering slides the arc around the ring. *Proves:* nulls are the
   roots of z^N = 1; grating lobes appear exactly when the walk revisits z = 1, i.e.
   d > λ/(1 + |sin θ₀|).

7. **The lighthouse with no motor.** The line array at the bottom of the frame, beam rising
   into the field. Above each bead floats a small clock (a phase arrow) showing its delay;
   together they make a staircase of delays.
   *Moves:* the staircase tilts; the clock hands turn in a ramp; the wavefronts in the field
   tilt with it and the beam swings left, right, like a lighthouse, while the beads never
   move. Hold at 30°. *Proves:* a linear ramp of delays τ per element points the beam at
   sin θ₀ = cτ/d; the wavefront is the straight line through the delayed ripples.

8. **The lift (Huygens).** Camera starts low, close on one bead, its own ripples filling the
   frame. It lifts slowly: neighbours appear, their ripples overlap; higher still, 64
   ripples merge into one flat wavefront marching away inside a beam.
   *Moves:* lift (detail to whole). *Proves:* the beam is nothing but the sum of the
   small round ripples; the flat front is their envelope.

9. **The passage through the wavefront: near to far.** Camera rides alongside a wavefront
   leaving a long array. Near the array the beam is a tube as wide as the array, full of
   ripples and hot spots (Fresnel); the camera keeps pace and the tube slowly turns into a
   cone; a ghost of the polar pattern forms on the front.
   *Moves:* tracking shot, then rest on the cone. A distance counter beside it reaches
   L²/λ as the pattern locks. *Proves:* "direction" only means something far away; the far
   field starts around L²/λ (1 m array at 3.4 kHz: about 10-20 m, the back of a hall).

10. **The globe of light (energy conserved).** A sphere around the source, intensity painted
    gold on its surface. Omni: an even glow. The source grows in wavelengths: the glow drains
    from the sides and gathers into one hot spot, brighter and brighter, smaller and smaller.
    A counter for total power (integral over the sphere) never changes.
    *Moves:* camera orbits the globe once, slowly. *Proves:* a beam concentrates, it doesn't
    create; D = 4π·I_max / ∫ I dΩ ≈ 4π / (solid angle of the beam).

11. **The flood (peak over average).** The sphere from (10) is unrolled into a map (longitude
    across, latitude up), intensity as a landscape of light-hills. Water of the same colour
    rises and levels at the average. A vertical ruler from water to the top of the highest
    peak is D.
    *Moves:* water pours in, settles; then the source changes (dipole → cardioid → line)
    and the landscape reshapes while the water level re-settles. *Proves:* directivity
    factor is peak divided by average; the cardioid and dipole both give 3, hypercardioid 4.

12. **The balloons (3D shapes of patterns).** Patterns as glowing 3D surfaces at centre:
    omni sphere, dipole figure-eight donut, cardioid apple, and then a long line array:
    broadside it is a flat **disc** (a pancake around the line), endfire it is a **pencil**.
    *Moves:* the camera orbits; the steering slides the disc into a cone and then folds it
    into a pencil. *Proves:* a broadside line focuses in only one angle (D ≈ 2L/λ), endfire
    focuses in two (D ≈ 4L/λ); "beam" in 2D and in 3D are different things.

13. **Time running backwards (reciprocity).** The transmitting beam picture (7), then the
    film runs backwards: wavefronts come in from far away and converge on the array; voices
    (coloured sources) around the rim send waves, and only those inside the old beam arrive
    with arrows lined up.
    *Moves:* reversal, then the listening beam sweeps across a ring of voices, each lighting
    as it is chosen. *Proves:* the pattern for sending is the pattern for listening; a mic
    array is a beam pointed into the ear.

14. **The two-bead cardioid.** Two beads 1 cm apart, a plane wave arriving from a direction
    that turns slowly around them. Their two traces (front and delayed back) are drawn and
    subtracted; the result's size is plotted as a ray from the centre in the wave's
    direction, tracing the cardioid curve one degree at a time.
    *Moves:* the wave direction sweeps 360°; the curve draws itself. Behind: the traces
    coincide, the difference flatlines. *Proves:* delay-by-d/c-and-subtract gives
    (1 + cos θ), with a perfect null behind, from a pair far smaller than a wavelength.

15. **The cost of cheating (superdirectivity).** The two-bead pair again; frequency falls.
    The two traces become nearly identical, the difference shrinks to a thread; to restore
    the output, the gain knob turns up, and a snowfall of glowing noise (each mic's own hiss,
    uncorrelated) rises with it until it buries the thread.
    *Moves:* one number turns (frequency down), the noise sparkle grows. *Proves:* the
    difference of two close mics falls 6 dB per octave toward the bass; the gain that undoes
    it amplifies the self-noise (at 100 Hz with 1 cm: about 29 dB).

16. **The head in the wave.** A head (an ellipse, dark, with two bead ears) sits in a plane
    wave coming from the right. Frequency rises: at low frequency the waves wrap around
    it like water around a post; at high frequency a dark shadow forms on the far side and
    the far ear dims.
    *Moves:* frequency sweeps; the shadow grows from nothing. Two small meters at the ears
    (ILD in dB) and a time-gap marker between the arriving crests (ITD). *Proves:* the head is
    a directional baffle only above about 600 Hz (where its size is about a wavelength /
    2π); below that, timing is the only cue (up to ~0.65 ms).

17. **Aperture and its shadow (Fourier).** A bright slit (the aperture, along the bottom)
    and, above it, the far-field pattern drawn as a curve. The slit widens; the pattern
    narrows. Then the slit is tapered (bright middle, dim edges): side lobes melt, main
    lobe fattens.
    *Moves:* one number turns (width), then a second (taper). *Proves:* the far pattern is the
    Fourier transform of the aperture; narrow in one is wide in the other; taper trades
    side lobes for width, exactly as windowing does for a spectrum.

18. **The cocktail ring.** A listener's head at centre, eight coloured voices on a ring. A
    listening beam (a soft cone of light) from a headband array sweeps; each voice it touches
    brightens and the others dim by D dB.
    *Moves:* the beam steers by gaze. *Proves:* the DI is the SNR gain in noise from every
    direction; with 6 dB of DI the wanted voice is twice as loud relative to the room.

## 4. Ways of seeing each insight

- **Beam width ∝ λ/L**: (a) count dark rivers in the field; (b) the phasor chain closing a
  loop at kL sin θ = 2π; (c) the Fourier slit/pattern pair; (d) the breathing flower with
  frequency; (e) unit-circle zeros crowding as N grows.
- **Steering**: (a) the clock staircase tilting; (b) the arc sliding around the unit circle;
  (c) a tilted wavefront drawn through delayed ripples; (d) a pinball picture: pulses fired
  in sequence along the line, their envelope a slanted line.
- **Nulls**: (a) closed polygon; (b) root of the polynomial; (c) a dark river in the field;
  (d) silence at the probe.
- **Directivity factor**: (a) water level on the landscape; (b) brightness of the hot spot
  with total power fixed; (c) beam solid angle vs 4π; (d) a voice in a ring of noise
  getting louder by DI.
- **Reciprocity**: (a) film reversed; (b) the same arrows summed, now at the array instead of
  at the probe; (c) swapping speaker and mic icons with the pattern unchanged.
- **Superdirectivity**: (a) two huge arrows nearly cancelling, the leftover a sliver; (b)
  weights as bars of alternating sign, towering; (c) noise snowfall; (d) N² as a ceiling line
  above N.
- **Endfire vs broadside**: (a) disc vs pencil; (b) the visible arc on the unit circle at
  each end; (c) the wave sliding along the line, picking up each mic at exactly its moment.

## 5. The math

1. Path difference and phase: Δ = d sin θ, phase ψ = kd sin θ, k = 2π/λ.
   Numbers: c = 343 m/s; λ = c/f; 1 kHz → 34 cm, 100 Hz → 3.4 m, 10 kHz → 3.4 cm.
2. Sum of arrows, geometric series (callback: a geometric series, and e^(iθ) from the ODE
   course): AF(ψ) = (1/N) Σ e^(inψ) = e^(i(N−1)ψ/2) · sin(Nψ/2) / (N sin(ψ/2)).
3. First null: Nψ/2 = π → sin θ = λ/(Nd) = λ/L. Worked: 1 m line at 3.43 kHz (λ = 10 cm):
   5.7°. Half-power beamwidth ≈ 0.886 λ/L rad. First side lobe ≈ −13.3 dB.
4. Steering: ψ = kd (sin θ − sin θ₀); delay per element τ = d sin θ₀ / c.
   Worked: d = 4 cm, θ₀ = 30°: τ ≈ 58 µs.
5. Polynomial: AF(z) = Σ zⁿ = (z^N − 1)/(z − 1), z = e^(iψ); zeros = Nth roots of unity
   except 1 (callback: roots of unity). Visible arc length 2kd; d = λ/2 → one full turn.
   No grating lobe while d < λ/(1 + |sin θ₀|).
6. Spreading: pressure ∝ 1/r, intensity ∝ 1/r²; 20 log₁₀ for pressure, −6 dB per doubling of
   distance.
7. Directivity factor: D = 4π I_max / ∫ I dΩ; DI = 10 log₁₀ D. Omni 1 (0 dB); dipole cos θ: 3
   (4.8 dB); cardioid (1 + cos θ)/2: 3 (4.8 dB); supercardioid 3.73; hypercardioid
   0.25 + 0.75 cos θ: 4 (6.0 dB), the first-order maximum. Viewer can do the dipole integral:
   ∫ cos²θ dΩ = 4π/3.
8. Line array limits: N elements at λ/2 broadside: D = N exactly. Continuous line L ≫ λ:
   broadside D ≈ 2L/λ, endfire D ≈ 4L/λ. Order-n differential: D ≤ (n + 1)²; N closely spaced
   endfire: D → N² (2 mics: 4 = the hypercardioid).
9. Two-mic cardioid: y = p_front(t) − p_back(t − d/c); exactly |y| = 2|sin(kd(1 + cos θ)/2)|,
   and for small kd, |y| ≈ kd(1 + cos θ). On axis about 2kd; falls 6 dB/octave toward the bass.
   Worked: d = 1 cm, 100 Hz: kd ≈ 0.018, on-axis output 2kd ≈ 0.037, about −29 dB relative to one mic.
10. White noise gain (the bill): WNG = |Σ wₙ|² / Σ |wₙ|² ; delay-and-sum gives N; a
    superdirective weight set gives ≪ 1 (self-noise amplified by 1/WNG).
11. Piston in a baffle: 2 J₁(ka sin θ)/(ka sin θ); beaming begins about ka = 1.
    Tweeter a = 1.25 cm: ka = 1 at 4.4 kHz. Woofer a = 12.5 cm: ka = 1 at 440 Hz.
12. Far field: begins around L²/λ to 2L²/λ. 1 m array at 3.4 kHz: 10-20 m. Headband 18 cm at
    2 kHz: about 0.2-0.4 m (a voice across the table is already far).
13. Head: radius ≈ 8.75 cm; ka = 1 at about 620 Hz; Woodworth ITD = (a/c)(θ + sin θ), max
    ≈ 0.66 ms at 90°. ILD up to ~20 dB at high frequency.
14. Pattern multiplication: total pattern = element pattern × array factor (an array of
    cardioids, or a head-mounted pair times the head's own shadow).
15. Fourier: far pattern(u) = ∫ a(x) e^(−ikux) dx with u = sin θ; width × aperture ≈ λ
    (callback: duration × bandwidth, and windowing a spectrum).

## 6. Cases to test it on

1. A tweeter versus a woofer (walk around the speaker).
2. Cupped hands, a megaphone, a trumpet bell (aperture grows, beam narrows; but only for
   high notes: the bell beams the brass's bright harmonics).
3. A concert line array, curved into a J: steering by bending instead of delays.
4. Two speakers in a living room (the fan of rivers; the "stereo sweet spot").
5. A hearing aid's 1 cm front/back pair (cardioid; its hiss at low frequency).
6. A headband of 8 mics across 18 cm at 300 Hz, 1 kHz, 4 kHz: no beam, some beam, a real
   beam (λ/L ≈ 6.4 at 300 Hz and 1.9 at 1 kHz: no null at all; 0.48 at 4 kHz: first null at about 29°).
7. Bats (echolocation at 50 kHz, mouth a few mm: ka > 1), dolphins (the melon as a lens),
   owls (facial disc as a dish, ears offset vertically for elevation).
8. Radar phased arrays, Starlink dishes, ultrasound probes, the VLA and radio
   interferometers (an array the size of a continent, grating lobes and all).
9. Endfire with spacing λ/2 (equal front and back lobes; the walker hits z = 1 at both ends)
   versus λ/4 with the right delay (one-sided).
10. A sparse array with spacing 2λ: the ghost beams (grating lobes) made visible and audible.
11. Shading the weights (Hann taper): side lobes drop from −13 dB to about −31 dB, beam
    widens by about half.

## 7. Connections to other mathematics and to the world

- **Fourier**: aperture ↔ pattern is a transform pair; beam width × aperture ≈ λ is the
  uncertainty principle; tapering is windowing; the array factor is a DFT of the weights.
- **Roots of unity / polynomials**: nulls are zeros on the unit circle (Schelkunoff); placing
  zeros places nulls, so a null can be dropped exactly onto an interfering talker.
- **Linear algebra**: a beamformer is a dot product wᴴx; steering vectors are directions in
  Cᴺ; the best beam in noise (MVDR) is a solved linear system; reciprocity is a symmetric
  matrix (transpose).
- **Geometric series** (the sum of arrows) and the **Dirichlet kernel** (the same
  sin(Nψ/2)/sin(ψ/2) that makes Fourier partial sums ring).
- **Diffraction in optics**: a slit, a telescope's Airy disc (the piston's J₁ is the same
  function, 1.22 λ/D), why big telescopes see sharp.
- **Quantum uncertainty**: position spread × momentum spread, same mathematics.
- **Antennas and radio**: the same equations in metres instead of centimetres; Yagi
  antennas are endfire superdirective-ish arrays.
- **Biology**: ears, pinna, owl faces, bat noseleaves, whale clicks; the head as a baffle.
- **Energy conservation**: directivity cannot make power, only move it.

## 8. Things that can be heard

1. Walking around a speaker playing music: the highs fall away behind, the bass stays.
2. Crossing the two-speaker room: the tone dips at each dark river (the viewer counts the
   dips by ear, then sees the rivers).
3. Pink noise heard off-axis of a line array, with the listener walking: the comb filter's
   "jet" swoosh; off-axis listening is a filter, the polar plot at each frequency is its
   response.
4. A chirp from the line array, listened to from 20° off-axis: it vanishes and returns at each
   null frequency.
5. The cocktail ring: eight voices babbling; as the listening beam steers, one voice comes
   forward and the rest sink. The same scene through an omni mic, then through the beam.
6. The cardioid turning: a voice in front stays, a voice behind fades to nothing as the pair
   turns.
7. Superdirectivity's bill: the beam gets sharper and the hiss rises until it buries the voice.
8. A grating lobe heard as a ghost: a second voice from a direction you were not looking at
   comes through at full strength.
9. Binaural: a click moved by 0.1 ms between ears jumps left-right in the headphones (ITD),
   and the same click with only a level difference.

## 9. Transitions

1. **Pebble → fan → spear**: beads are added to the same field; the picture never cuts.
2. **Field → phasor chain**: the probe on the rim drops its arrows into the band above, and the
   chain grows as the field fades back a step.
3. **Polar curve → unit circle**: the polar curve's angle axis is wrapped onto the complex
   circle (the curve slides onto the ring like a crown).
4. **Iris close**: the phasor polygon closing at a null is shot like a camera iris shutting,
   and the black of the null becomes the black of the next scene.
5. **Lift off the plane**: the 2D field tilts back, the camera rises, and the plane becomes the
   equator of the globe of light (2D pattern → 3D sphere).
6. **Globe → map**: the sphere unpeels into the flood landscape.
7. **Run backwards**: the transmitting beam reverses into a listening beam (reciprocity),
   without leaving the stage.
8. **Descent into one element**: zoom into one bead of an array and find it is itself a small
   pair of mics (pattern multiplication: the element has its own pattern).
9. **Shrink to the head**: the cocktail ring's listener is the line of beads curled around a
   head; the array becomes the headband.
10. **Frequency as colour drift**: when frequency turns, the whole field shifts hue along the
    spectrum, so a cut between frequencies is never needed.

## 10. Endings

1. **The ledger reassembled** over the globe of light: λ/L, sin θ₀ = cτ/d, D = peak/average,
   D ≤ N (and N² with its bill), each lit as the voice names it.
2. **Back to the pebble**: one bead alone again; the viewer now sees it as an array of N = 1,
   with D = 1, and knows exactly what it would take to give it a direction.
3. **The headband in the crowd**: the cocktail ring, the listener turns their head, and the
   beam turns with them; one voice comes forward. Last line: your hearing is measured in
   wavelengths.
4. **Scale-out lift**: from a headband to a stadium line array to the VLA in the desert
   to a sky of radio antennas: the same sum of arrows, the same λ/L, at every scale.
5. **The flower closes**: the breathing flower (frequency) runs backwards, petals folding
   back into the red circle: below a certain note, nothing has a direction.

## 11. For the headphones

1. **Gaze is endfire.** Two mics on each earcup, front and back (1-2 cm), make a forward
   cardioid/hypercardioid per ear (4.8-6 dB DI) that turns with the head. Cheap and
   effective above ~500 Hz; watch the 6 dB/octave bass loss and the hiss it brings.
2. **Across the head is broadside.** Left and right earcups give an 18 cm aperture: a real
   broadside beam only above about 2-3 kHz (λ/L < 1); below that it is nearly omni. So the
   design is frequency-split: endfire pairs in the low-mids, the wide span plus the head's own
   shadow in the highs.
3. **Spend the noise budget explicitly.** Use a white-noise-gain floor (e.g. WNG ≥ −10 dB)
   and let the beam widen toward the bass instead of letting superdirective gain explode.
   Mic mismatch of 0.5 dB or a few µs of delay error ruins a low-frequency null; calibrate.
4. **Keep the binaural cues.** Apply one shared beam gain to both ears (or a binaural
   beamformer that preserves ITD/ILD), so the chosen voice still sounds like it comes from
   where it is. Keep processing latency under about 5-10 ms, or the direct sound leaking
   through the cup and the processed sound comb-filter each other.
5. **DI is the number to quote.** In a diffuse babble, the SNR gain equals DI. 8 mics at
   λ/2 give at most 9 dB broadside; a target of 6-10 dB in the speech band (300 Hz-4 kHz)
   is realistic; claims far beyond that at low frequency are superdirectivity and will hiss.
6. **Measure it like the video draws it.** Rotate the head on a turntable in front of one
   speaker playing a sweep; the polar plot per frequency is the breathing flower. Compare
   to the flower predicted from the mic positions.
7. **Glasses arms are longer than earcups.** A 10 cm endfire line along each temple (as
   hearing glasses do) gives roughly D ≈ 4L/λ ≈ 4.7 at 4 kHz (the formula is for L ≫ λ, so only a guide) and more with superdirective weights,
   and it points where you look.
