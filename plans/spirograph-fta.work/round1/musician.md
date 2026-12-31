# Round 1: musician (craft lens: what can be heard?)

Every number below is recomputed in `round1/musician_checks.py` (plain NumPy, a few seconds).
Running example A is z^5 + 3z^2 + 1 (real coefficients, zero radii 0.575 ×2, 1.415 ×2,
1.509). Example B, "the bugle", is the complex polynomial with zeros at radii 0.5, 0.8, 1.15,
1.6, 2.2 (angles 0.3, 2.1, 4.0, 1.2, 5.3 rad); its loop count steps 0, 1, 2, 3, 4, 5 at
R = 0.3, 0.65, 1.0, 1.4, 1.9, 3 (coefficients in the script).

The one idea under everything here: **put the lap on a clock and the spirograph is a sound.**
If the pen goes round once every 1/110 s, the z^k arm turns at k × 110 Hz, so the arms are the
harmonics of a note. p(Re^{it}) = Σ a_k R^k e^{ikt} is additive synthesis with one-sided
(only counter-clockwise) harmonics 0..n, harmonic k at amplitude |a_k| R^k. Everything below
is a way to listen to that, and an honest note where listening fails.

---

## 1. Opening questions (12)

1. Can you *hear* how many solutions an equation has?
2. A spirograph draws a curve; what does that curve sound like if you play it into a speaker?
3. Old oscilloscopes draw pictures from music. What music draws a spirograph, and what does it
   tell you about polynomials?
4. Why does every 5th-degree polynomial "end" on the same note, the 5th harmonic, however
   ugly its coefficients?
5. Turn one knob and a sound goes from silence to a pure high note. On the way it has to
   click. Why must it click, and how many times?
6. A drummer keeps a loop of 2 against 5. Which beat does a dancer standing in the middle of
   the room follow? (The polyrhythm costume of the loop count.)
7. Two sounds with the same timbre: same harmonics, same loudness each. Can they have a
   different number of roots? (Yes; see the phase-deaf ear below.)
8. If a tone keeps rising and comes back to where it started every bar (a Shepard tone), how
   many octaves did it actually climb? The question the topologist asks of a closed curve.
9. x^2 + 1 has no real roots; where do its roots "sound"? (At R = 1 the curve is a circle of
   radius 1 centred at 1, drawn twice per lap, passing through the pin twice.)
10. Every linear ODE you solved by guessing e^(rt) had exactly n modes for an nth-order
    equation. Why always n? Who promised the characteristic equation would have n roots?
11. A guitar-pedal question: if you crush a sound until only its *direction* is left (a
    "fuzz" that throws away loudness), what survives? (Exactly the root count, as brightness.)
12. A sound card cannot play a constant. Which arm of the spirograph does that delete, and
    what goes wrong?

## 2. Destinations (7): what the viewer could understand or feel at the end

1. **Every degree-n polynomial is a chord that starts in silence and ends on harmonic n; the
   note can only change with a click when the pen passes the pin; so there are n clicks, n
   zeros.** The whole proof heard, not only seen.
2. **The loop count is about direction, not loudness**: the ear judges a chord mostly by how
   loud each harmonic is, and that is not enough to count roots (same loudnesses, phases
   changed: 0, 1 or 2 loops, checked). The pin's question needs the arrows' angles too, which
   is why we need complex numbers (two channels) and not one waveform.
3. **"The loudest harmonic wins"**: when one arm is longer than all the others put together,
   the pen loops exactly as many times as that arm turns (the dog on a leash). The knob only
   hands the lead from the constant (harmonic 0) to the top (harmonic n); the zeros sit where
   the lead changes hands, roughly where two harmonics are equally loud (A: guesses 0.577 and
   1.442; truth 0.575 and 1.415/1.509).
4. **The radius knob is a tilt EQ**: R multiplies harmonic k by R^k, i.e. 20·log10 R dB per
   harmonic (R = 2: +6.02 dB per harmonic; R = 0.5: −6.02). Dark to bright. Brightness rises
   smoothly (chord centroid in A: 0.14, 1.65, 2.09, 2.64, 3.48, 4.63, 4.96 at R = 0.3 … 3)
   but the loop count is a staircase (0, 2, 2, 2, 4, 5, 5). Smooth timbre, integer topology.
5. **A closed curve's loop count is the number of octaves a Shepard tone climbs per lap**:
   the pitch-class circle is the angle, the endless staircase is the winding. The viewer
   leaves with "winding number" as something they have heard.
6. **For the person (EE background), Jensen's formula as a Bode plot**: average the pen's
   distance from the pin over a lap, in dB, and plot it against the knob in dB. The line is
   exactly piecewise straight with slopes 0, 40, 80, 100 dB per decade in A (20 dB/decade
   per zero inside), kinks at the zero radii. The Bode asymptote you were told is an
   approximation is *exact* once you average round the circle. (Checked to 1e-15.)
7. **Every nth-order linear ODE (every linear instrument) has exactly n modes**, counted with
   repeats, because its characteristic polynomial is a spirograph. With real coefficients the
   double jump is one real ringing tone: two arrows turning opposite ways,
   cos = (e^{iθ} + e^{−iθ})/2, which the viewer already holds from Euler.

## 3. Central pictures (12): frame, motion, what it proves

**P1. The oscilloscope spirograph.** Frame: a round green-on-black XY scope face fills the
frame, the pin a small cross at centre; below it, thin, the two channel waveforms (left =
Re p, right = Im p) scrolling. Motion: the beam draws the spirograph at audio rate (it looks
static, a glowing closed curve) while the sound plays; slow the lap down and the beam becomes
the pen crawling round. Proves: the curve and the chord are one object (oscilloscope music is
real: Jerobeam Fenderson's albums are drawn this way). With real coefficients the right
channel is exactly the Hilbert transform of the left (checked).

**P2. Spectrum bars that topple into arms.** Frame: n + 1 vertical bars (harmonic 0 … n) on
a floor, height = |a_k| R^k on a dB scale, like a synth's spectrum display. Motion: each bar
tips over, becomes an arm, and starts turning at k turns per lap; the chain of arms is the
spirograph. Turn the knob: the bars tilt like a seesaw about harmonic 0 (a straight line in
dB). Proves: arm length = harmonic loudness; the knob is a tilt.

**P3. The pin's ear (the fuzz).** Frame: the spirograph full frame; a single arrow from the
pin to the pen, always drawn at unit length (direction only), glowing; its tip traces the
unit circle. Motion: as the pen runs, the unit arrow spins; play its x-coordinate as sound
(a complex "hard limiter", the 2D cousin of a fuzz pedal that keeps only the sign). Proves:
its average turning rate is the loop count, and its power-weighted brightness (spectral
centroid, counting backward-turning harmonics as negative) is **exactly** the loop count,
an integer: 0, 2, 2, 2, 4, 5, 5 for A at R = 0.3 … 3 to three decimals. (Caveat: the
*loudest* harmonic of the fuzz is not always the loop count: at R = 1.45 the count is 4 but
harmonic 5 is loudest. The centroid is exact; the perceived pitch is a guide.)

**P4. The bugle.** Frame: the spirograph left two-thirds, a tall harmonic-series staff right
(A2, A3, E4, A4, C♯5 for lap = 110 Hz; harmonic 5 is 13.7 cents flat of equal temperament).
Motion: example B, knob turned slowly; the pin's note climbs 0 → 1 → 2 → 3 → 4 → 5, a bugle
call, each step announced by a click. Proves: n steps, one per zero; the final note is always
harmonic n. Then example A: a bugle with missing notes (0 → 2 → 4 → 5), the double jumps.

**P5. Tick and tock: the loop count as a rhythm.** Frame: the spirograph with one ray from
the pin (to the right); under it a one-bar drum grid that loops every lap. Motion: each time
the pen crosses the ray counter-clockwise, a high tick lands on the grid; clockwise, a low
tock. The bar repeats every lap. Rotate the ray: the pattern changes, the net ticks − tocks
does not. Proves: winding number as a signed count, independent of the ray; "a back-and-forth
across the ray cancels" is heard as tick-tock.

**P6. The Shepard helix.** Frame: a spiral staircase (Shepard's pitch helix: angle = pitch
class, height = octave) standing over the plane with the pin at its axis; the spirograph on
the floor. Motion: a bead rides the staircase directly above the pen's direction from the pin;
a Shepard tone plays its height. One lap: the bead climbs n floors and the tone *sounds* back
where it began. Proves: the pin hears only direction (pitch class), yet the climb is counted;
the helix is the topologist's way to define winding number (lifting the angle), and the
musician's way to build an endless staircase.

**P7. The tritone at the pin.** Frame: close-up of the pin, the curve sliding over it as the
knob turns; a small up/down indicator. Motion: just before the crossing the pen sweeps past
on one side and the direction swings fast by about half a turn (Shepard: a half-octave whoop
one way); just after, on the other side (a whoop the other way); the two differ by one full
turn (B at R = 1.149 vs 1.151: −0.757π vs +1.236π over 1/40 lap, difference 1.99π). At
the exact crossing the direction jumps by exactly π: a half-octave, a tritone, the one
interval where Shepard tones are ambiguous (Deutsch's tritone paradox: some hear it go up,
some down). Proves: the count is undefined exactly at the crossing, and the ear agrees.

**P8. The race of harmonic meters.** Frame: a mixing desk's level meters, one per arm; on the
right a plot of each arm's level in dB against the knob in dB: straight lines of slope k
(0, 40, 100 dB per decade in A). Motion: sweep the knob; the loudest meter changes hands at
the crossings of lines (0.577, 1.442). A "dominant" flag lights when one meter beats the sum
of the others (A: harmonic 0 below 0.561, harmonic 2 on 0.598-1.348, harmonic 5 above 1.507;
in the gaps nobody dominates and the zeros live there). Proves: the leash argument at both
ends, and where to look for zeros (the Newton polygon, unnamed).

**P9. Jensen's Bode plot.** Frame: the P8 plot, then a new curve drawn on it: the
lap-average of 20·log10 |pen − pin|. Motion: it hugs the loudest-line envelope (within 0.38
dB in A), and its slope is an integer multiple of 20 dB/decade everywhere: 0, 40, 80, 100,
with a kink at every zero radius. Proves: the slope counts the zeros inside (exact; for the
person and a coda, not for this viewer's main line).

**P10. The polyrhythm that becomes a chord.** Frame: three drummers (the arms of A: harmonic
0 a drone, 2 and 5 hitting 2 and 5 times per bar) around a dancer at the pin. Motion: start at
one lap per two seconds: you hear 2 against 5; speed up the lap smoothly; past about 20 laps a
second the hits fuse into pitch and the polyrhythm becomes a chord (standard psychoacoustics,
not derived here). Proves: the same arms are rhythm and harmony; the loop count is "which
drummer the dancer follows".

**P11. The beat null.** Frame: two arms only, p = 1 + B z^k (k = 3), the pen's distance from
the pin drawn as a tone's loudness envelope under the curve. Motion: raise R; the envelope
wobbles (beats) at 3 per lap; it only reaches true silence when the two arms are exactly
equal, like two tones beating to silence only when equally loud, and at that radius the count
jumps from 0 to 3 at once (all three zeros sit at radius B^{-1/3}). Proves: zero = complete
cancellation; why zeros sit near "equally loud".

**P12. The headphones bee.** Frame: a head seen from above at the pin; the pen as a buzzing
bee. Motion: with binaural audio the bee circles the listener's head as many times per lap as
the curve loops. Proves: winding as "how many times it goes round your head". Doubt: plain
stereo panning cannot tell front from back (the cone of confusion), so a left-right wobble
and a full circle sound alike. Needs real binaural rendering (HRTF) or the tick of P5. The
failure is itself a point: one channel (or a left/right pan) cannot count loops; you need both
coordinates.

## 4. Ways of seeing each insight

- **Loop count**: the drawn curve (eye); ticks minus tocks (rhythm, P5); Shepard octaves per
  lap (P6); the fuzz's brightness, exactly (P3); the bee round your head (P12); slope of the
  dB plot (P9).
- **Zeros**: points the circle passes over (eye); a click in the fuzz (jump discontinuity:
  buzzy, harmonics falling as 1/k); a moment of true silence each lap in the loudness envelope
  (|p| = 0); a tritone in the Shepard tone (P7); a kink in the Bode line (P9).
- **The knob**: radius of the circle; tilt EQ in dB per harmonic; the seesaw of spectrum
  bars; a filter sweep from dark to bright; the lead changing hands on the mixing desk.
- **Why n**: the last note is harmonic n (bugle, P4); the top drummer wins (P10); the top
  meter's line has slope n (P8); the Bode line ends at 20n dB/decade, the same as z^n.
- **Conjugate pairs (real coefficients)**: double jumps; two clicks per lap at mirror times
  (the pen passes the pin twice, at t and −t); in ODE language one real ringing tone.
- **Multiplicity**: (z − 1)^3 passes the pin with a swing of about three half-turns either
  side (±2.4π measured over 1/200 lap, tending to ±3π): a one-and-a-half-octave Shepard jump.

## 5. The math (a few named results)

1. **Arms are harmonics**: z = Re^{it}, z^k = R^k e^{ikt}; p on the circle is a finite
   Fourier series with only non-negative harmonics (callback: Euler, e^(rt)).
2. **The loudest arm wins (dog on a leash; Rouché unnamed)**: if |a_m| R^m > Σ_{k≠m} |a_k|
   R^k, the pen loops m times. Gives 0 on tiny circles and n on huge ones.
3. **Loop count changes only through the pin** (continuity, said in words, heard as a click).
   With 1 and 2: n jumps, so n zeros (counted with repeats). The FTA.
4. **Tilt**: knob R ⇒ harmonic k gains 20k·log10 R dB.
5. **Fuzz centroid = loop count** (for the unit arrow u = e^{iθ}, Σ k|û_k|^2 = average of
   θ'/(2π) over a lap). Exact; a coda gem, not for the main line.
6. **Jensen's formula** as a dB plot: lap-average of log|p| = log|a_n| + Σ_j log max(R,
   |z_j|). Slope = zeros inside. Coda or footnote for the EE-minded.
7. **Characteristic polynomial**: n roots ⇒ n modes e^{r t} for an nth-order linear ODE;
   for a damped oscillator s^2 + 2ζω0 s + ω0^2 both roots have modulus ω0 (checked), so the
   knob passes a mode exactly at its natural frequency ω0 (not its ringing frequency
   ω0√(1 − ζ^2): say so).
8. **FIR filters (connection)**: the net phase lag of an FIR filter over the whole band, in
   turns, equals its number of zeros outside the unit circle (random 8-tap filter: 3 and 3);
   "minimum phase" is a winding number.

## 6. Cases to test it on

- **A, z^5 + 3z^2 + 1**: harmonics 0, 2, 5 only, so no arm turns once a lap, yet the chord's
  repetition rate is the lap: a "missing fundamental" (doubt: with only harmonics 2 and 5 the
  virtual pitch is weak). Loops 0, 2, 2, 2, 4, 5. The 4 lives only on 1.415 < R < 1.509: a
  brief, easy-to-miss note, a good "did you hear it?" moment. As an ODE (y⁽⁵⁾ + 3y″ + y = 0)
  two of its modes grow (real part +0.773): an unstable instrument. Pick a different
  polynomial if the ODE beat is used.
- **B, the bugle**: single jumps 0..5, complex coefficients, the clean demonstration.
- **x^2 + 1**: zeros ±i at radius 1, double jump 0 → 2 at R = 1; at R = 1 the curve is a
  circle of radius 1 centred at 1, run twice per lap, through the pin twice (two clicks).
- **z^n − 1**: all n zeros on R = 1: n clicks at once, a crash rather than a click; then
  silence-to-harmonic-n in one step.
- **(z − 1)^3**: three zeros in one place: one big swing (1.5 octaves of Shepard) instead of
  three clicks.
- **A random degree-30 polynomial**: 27 of its 30 zeros lie within 0.85 < |z| < 1.15 (seeded,
  checked): sweeping R through 1 is a drum roll of clicks.
- **Same loudnesses, different phases**: arms 1, 1.3, 1.0, 0.6 at R = 1; phases changed only:
  0, 1 or 2 loops. The ear (by Ohm's acoustic law, roughly) hears the same timbre; the pin
  does not.
- **The sound card case**: play A through a real, AC-coupled sound card: it deletes the
  constant (the lap-average of the pen is exactly a_0). The scope then counts the zeros of
  p − a_0 = z^2(z^3 + 3), so a tiny circle shows 2 loops, not 0. Fix: turn the scope's
  position knob to put the constant back.

## 7. Connections

- **Oscilloscope music** (XY mode, left = x, right = y): the spirograph is literally playable.
- **Hammond organ**: tonewheels spinning at (nearly) harmonic speeds, drawbars setting the
  loudness of each; a polynomial on a circle with real parts only. The radius knob is
  "pull all drawbars along a straight dB slope". (Drawbar details unchecked here.)
- **Fourier series / epicycles**: the duality hunter's link, from the ear's side.
- **Shepard's pitch helix = the covering space** that defines winding number.
- **Ring modulators = the factored form**: each factor (z − z_j) on the circle is the
  simplest sound (constant + fundamental); multiplying signals is ring modulation; the FTA
  says every one-sided harmonic chord is a chain of n such ring mods (in DSP words: every FIR
  filter factors into first-order sections).
- **Bode plots and Jensen** (P9), **minimum-phase filters** (math 8), **Nyquist/Mikhailov**:
  walking the same polynomial up the imaginary axis is the stability test from the person's EE
  class; the spirograph walks a circle instead of a line.
- **The z-transform**: evaluating on |z| = R instead of the unit circle is the DTFT of
  a_k R^k: the radius knob is the z-transform's circle.
- **Characteristic polynomials** of the viewer's ODE course: every linear instrument has n
  modes. A double jump is one real tone (two arrows, opposite turns).
- **Card 1 of the play (directivity)**: the bee's front/back confusion is the cone of
  confusion again.

## 8. Things that can be heard (the lens's own branch, with doubts)

| # | Sound | What it carries | Works? |
|---|---|---|---|
| H1 | Re p as a waveform (mono) | the chord, arm lengths as harmonic levels | Yes. But by itself it cannot count loops (one coordinate; phase-deaf ear). |
| H2 | Stereo L = Re p, R = Im p | the full pen; on an XY scope, the picture | Yes; channels are a Hilbert pair. Through headphones the image is wide; the loop count is not audible directly. |
| H3 | Knob sweep on H1 | tilt EQ, dark to bright, from DC (silence) to pure harmonic n | Yes. Harmonic 0 is DC: a speaker can't play it, so a tiny circle really is silent. Smooth, so it hides the jumps: that contrast is the point. |
| H4 | The fuzz: Re(p/|p|) | direction only; brightness centroid = loop count exactly; a click/buzz at each crossing (a jump of π) | Physically exact. Perceptually: the click is clear; the steady pitch usually sits at the loop count but not always (A at R = 1.45). Harsh timbre: keep it short or soften. |
| H5 | Bugle (H4 on example B, lap 110 Hz) | the staircase as a melody A2 A3 E4 A4 C♯5 | Likely the strongest single sound. Doubt as H4 on pitch; centroid exact. |
| H6 | Tick/tock at a ray | the signed count as a rhythm per bar | Yes, at a slow lap (one lap ≈ 2-4 s). Too fast and ticks fuse. |
| H7 | Shepard tone of the direction | octaves per lap = loops | Yes if the lap is slow (one octave per ~1 s or slower); counting octaves of a Shepard glide is hard without H6's ticks as markers. |
| H8 | Tritone at the crossing | ambiguity of the count at the pin | The tritone paradox is real (Deutsch, 1986) but depends on the listener and on context: a glide before the jump will bias it. Cleanest as two isolated Shepard tones and a "did it go up or down?" poll. |
| H9 | |p| as loudness envelope of a carrier | a moment of true silence per lap at a crossing; beating otherwise | Yes; the silence is very short near the crossing (a dropout or a crackle). |
| H10 | Slow → fast lap | polyrhythm 2 against 5 fusing into a chord | Yes (fusion ~20 Hz is standard psychoacoustics, not derived here). |
| H11 | Binaural bee | winding as circles round your head | Only with HRTF rendering; plain panning fails front/back. |
| H12 | Random polynomial sweep | drum roll near R = 1 | Yes, with the fuzz or the ticks. |
| H13 | "Same timbre, different count" A/B | phase matters | Roughly true for steady tones with resolved harmonics; at low fundamentals phase changes the waveform's peakiness and can be heard. Use a mid-pitch lap (~200-400 Hz) for the A/B. |
| H14 | The final chord: zeros as modes | the ODE ending: n modes ring | Needs a stable polynomial (A is not). |

Music bed note: harmonic 5 of 110 Hz is C♯5, 13.7 cents flat of equal temperament; if the
score sits under the bugle, tune the bed to just intonation on A or keep it drone-based (an
A drone is harmonic 0's octave-shifted ghost).

## 9. Transitions (one animation becomes the next)

1. **Bars topple into arms** (P2): the spectrum display becomes the spirograph.
2. **Beam becomes pen** (P1): slow the scope's lap until the bright dot is the pen.
3. **Rhythm to pitch** (P10): one speed knob turns a drum loop into a chord, and back.
4. **The unit arrow lifts onto the helix** (P3 → P6): the pin's arrow rises into Shepard's
   staircase; the floor drawing stays.
5. **Meters become lines** (P8 → P9): the mixing desk tips into the dB-vs-knob plot.
6. **Two arms, then three** (P11 → A): the beat null of a two-arm toy grows into the full
   polynomial by adding an arm.
7. **Ticks become a ledger**: each bar's net tick count is written as a number that slides
   into the ledger column (0, 2, 2, 4, 5), the staircase of loop counts.

## 10. Endings (6)

1. **The bugle call in full** over the final drawing, then the knob all the way up: one
   pure harmonic n, and n marks on the plane where each click happened.
2. **The scope draws the zeros**: the end music *is* the polynomial (L/R channels), the
   scope shows the curve, and as the knob turns the clicks put five dots on the plane.
3. **The silent start, the pure end**: open and close on the same two sounds (silence at
   R → 0, pure harmonic n at R → ∞) and ask the viewer, now, to hear the n clicks between.
4. **Every instrument has n voices**: the characteristic polynomial of a stable 4th- or
   6th-order system played as its modes (each double jump one ringing tone), tying back to
   the viewer's ODE course.
5. **The Shepard staircase climbed**: the helix seen from the side, n floors per lap,
   endless, and "the pin only ever hears direction".
6. **For the person**: the Bode line of Jensen's formula drawn over the meter race,
   integer slopes: "your EE class's asymptotes, exact on a circle".

---

## Flags for the weavers

- The strongest musician beats are probably H3 + H5 (smooth timbre vs. a staircase of notes),
  H6 (ticks as the signed count) and H8 (the tritone as the moment of ambiguity). H4's
  "pitch = loop count" must be phrased as brightness/average turning, not loudest harmonic.
- Listening to the ordinary chord (H1-H3) never counts loops; say so, and make it the reason
  the pin's own ear (H4/H7) is built. That is honest and is destination 2.
- Sound cards drop DC: any real-world demo of the constant arm must add it back.
- Real coefficients double up the clicks (two per lap at mirror times); choose B for the
  clean bugle, A for the "missing notes" beat.
