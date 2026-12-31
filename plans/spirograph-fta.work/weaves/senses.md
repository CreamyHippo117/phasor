# Weaves across senses (the thing seen is the thing heard)

Weaver: across senses. Read: brief, TASTE, the scene-plan house rules and Weave paragraphs,
`map.md` (counts, crossings, fertile lenses, ★ list, settled facts, the ★ items in place, and
the round-two pictures, sounds and crossings of RM, LM, CS, GD).

Every new number here is printed by `weaves/senses_checks.py` (NumPy; run
`uv run python plans/spirograph-fta.work/weaves/senses_checks.py`), section given as [n].
Numbers cited from the map keep the map's own check marks.

## Two sounds the machine really makes, and one correction

Every weave below uses one of two sounds that the toy itself produces. Neither is a sound
assigned to it.

- **The pin's note** (map P23, H3, W5). Play the needle at the pin (P14): an arrow of fixed
  length from the pin toward the pen, so it keeps the pen's *direction* and throws away the
  distance. Send its x-coordinate to a speaker, with the lap running at audio rate (110 laps
  a second). Arm k turns k times a lap, so a pen that goes round the pin W times plays near
  harmonic W (W × 110 Hz). A tiny circle is silent, because harmonic 0 is DC.
- **Ticks** (map P17, H6). With a slow lap (2 to 4 s), play a high tick each time the pen
  crosses a ray from the pin anticlockwise and a low tock each time it crosses clockwise. The
  count is ticks minus tocks.

**Correction to the map: the pin's note does not climb in clean steps.** H3 and the ★ bugle
(P73, H4) promise a melody 0 → 2 → 4 → 5. The checks show something different [1]:

- In a window where one arm beats the others, the note is nearly a pure harmonic equal to the
  count. For A: harmonic 0 (silence) carries 96% of the power at R = 0.3; harmonic 2 carries
  87% at R = 1.0; harmonic 5 carries 99% at R = 3.0.
- In the amber rings (P29) the note is a *mixture of the two arms that are fighting*. At
  R = 1.45 the count is 4, but harmonic 4 carries 0.1% of the power. Harmonics 5 and 2 carry
  43% and 37%. On a mono speaker the shares are 40% and 37% [1b]. **The 4 is never heard as a
  note.** The count is exact only as the note's average frequency: its power centroid is
  4.000 [1].
- The note's low partials change *continuously* as the knob crosses a root. The jump lives
  only in a burst of high-frequency fuzz at the moment the needle whips past the pin. At audio
  rate that burst is a buzz, not a separate click; separate clicks need a slow lap.
- **The bugle quintic** (zero radii 0.5, 0.8, 1.15, 1.6, 2.2) has zero radii spaced only
  about ×1.45 apart. Its middle notes come out as mixtures: the count's harmonic carries
  1-41% of the power, depending on the angles of the zeros. With zeros spaced ×4 apart in
  radius, each middle note carries 65-69% and would be heard as that note [1c]. A clean bugle
  needs a polynomial whose arm race has a winning window for every harmonic, so the drawing
  spans a huge range of scales (P70).

So "the staircase as a melody" is true only where one arm wins. Weave 1 makes that fact the
point.

---

## Ranked weaves

### 1. The tug of war, heard (pure in green, a two-note chord in amber)

- **The object:** the pin's note during the knob sweep, on A, with the arm race (P29) beside
  it.
- **Idea 1:** the biggest arm wins (D4 ★, P27 ★, P29 ★, M4): where one arm is longer than
  all the others together, the pen turns as that arm turns, and the count is that arm's
  speed. Between the winning windows lie the amber rings, where no arm wins and the zeros
  hide.
- **Idea 2:** the pin's note (H3 ★, P23, W5) is phase-deaf to lengths and keeps only
  direction (H2, W46, B15).
- **Why the second follows from the first in this object:** if one arm wins, the pen's
  direction is that arm's direction plus a wobble of less than a quarter turn. That arm spins
  k times a lap, so the note is harmonic k with weak sidebands: one clean note. Where no arm
  wins, the direction is shared between the two arms that are neck and neck, and the note
  holds both their harmonics at once. The ear hears the leash lemma: one note means a winner
  and a count you can name; two notes means a contest, and roots can hide there. Without the
  lemma the note's purity has no explanation. Without the sound, the green and amber bands are
  an abstract chart.
- **What the viewer sees and hears:** the knob sweep (P4 ★), with the log arm race (P29)
  beside it and a cursor riding the knob. The pin's note plays throughout.
  - R up to 0.56: near silence, which is the constant arm winning; a faint 220 Hz grows (the
    z^2 arm) as the cursor enters amber.
  - Through the inner amber ring: silence and 220 Hz mix, about 50:32 at R = 0.56. Past the
    twins at 0.575 the 220 Hz takes over and stands alone in green: 87% at R = 1.
  - At 1.348 the cursor enters the outer amber ring and 550 Hz arrives beside 220 Hz: a major
    tenth, two notes fighting.
  - The count steps to 4 at 1.415, but no 440 Hz ever sounds. The voice points this out:
    "four is the average, and nobody plays it."
  - Past 1.509 the 220 Hz fades and 550 Hz stands alone: 93% at R = 2, 99% at R = 3.
- **Spine sentence:** "On a tiny circle the fixed arm wins (0 loops); on a huge one the
  fastest arm wins (n loops)." Also the honest limit of that lemma: it is silent exactly where
  the roots are.
- **Returns and what each one gains:**
  - The bot's opening book (GD-P14, GD-K4) returns *heard*. The bot answers instantly while
    the note is pure, and must draw a lap when it hears two notes. Gain: the viewer can
    predict, by ear, where the computer has to search. This is the Connect 4 theme of
    replacing search, made audible.
  - The cage rattle (RM-P1 ★, RM-H3) returns with a new question: what if we twist an arm's
    angle instead of growing its length? In green the note's *pitch* is locked and only its
    timbre wobbles. In amber the pitch flips between mixtures. Gain: lengths decide the
    count, and angles only matter where no arm wins.
  - The bugle (P73 ★) returns as an outcome the viewer could not predict: A's melody skips
    the 4 and every odd note. Gain: the bugle is a polynomial whose zeros are far apart in
    size, a consequence and not a given.
- **Listening flags:**
  1. In amber, harmonics 2 and 5 of 110 Hz may also produce a faint virtual pitch at 110 Hz
     (the missing fundamental). Test it with listeners.
  2. In the inner amber ring, "silence plus 220 Hz" is heard as 220 Hz getting louder, not
     as two notes, because DC is inaudible. Only the outer ring is a true two-note chord.
  3. Purity weakens toward the edges of a green window (70% at R = 0.5, still in the
     constant's window). Say "the further ahead the winner, the purer the note."

### 2. The palindrome tripwire (the mirror heard, and the real line's two probes)

- **The object:** the tick track of one ray: the positive real axis from the pin, which is
  also the drawing's mirror line. Slow lap, one bar per lap, beat 1 at t = 0.
- **Idea 1:** count = ticks minus tocks on any ray (P17 ★, W2, GD-P3 lap counter).
- **Idea 2:** real coefficients mirror the drawing (P34 ★, p(z̄) = conj p(z)), so roots
  cross in pairs (B10, the brief's double jump). Also, from GD-P12, the parity of the count
  is set by the real line alone, by the intermediate value theorem.
- **Why the second follows from the first in this object:** the mirror maps the pen at time
  t to the pen at time −t. So every crossing of the real ray at t has a twin at −t, in the
  same direction (a tick's twin is a tick, a tock's twin a tock). The bar is a *rhythmic
  palindrome* about the half-bar. Only two beats have no twin:
  - Beat 1 (t = 0, where z = R): it always ticks for A, because p(R) > 0.
  - The half-bar (t = π, where z = −R): it sounds only if p(−R) > 0.

  Everything else comes in mirrored pairs, so the count is odd exactly when the half-bar is
  silent. With p(R) > 0 that means p(−R) < 0: the real graph crosses zero on (−R, R), which
  is GD-P12's 50:50 lifeline, heard. Each event the mirror allows has its own sound:
  - A pair of roots crosses as *two mirrored beats appearing or vanishing together*, so +2
    is heard.
  - A real root crosses as *the half-bar beat changing*, so +1 is heard.
- **What the viewer sees and hears (A, [2]):**
  - R = 0.3: tick on 1, tock at 0.251 of the bar, tick at the half-bar, tock at 0.749. Net 0,
    a palindrome.
  - As the twins at ±0.575i cross (crank angles 91.8° and 268.2°, map D7), the two tocks
    fall silent together. By R = 0.6 the bar is tick … tick: net 2.
  - Between R = 1.0 and 1.1 a tick-tock-tick grows around the half-bar (the curl born at the
    cusp radius 1.063, M34). The net is unchanged, and the ear hears that a tick-tock pair
    born together cancels (W14, P39 ★).
  - As the pair at 1.415 crosses (56.9°, 303.1°), two mirrored ticks appear together, at
    0.161 and 0.839 of the bar by R = 1.42: net 4.
  - At R = 1.509 the half-bar tock vanishes, which is the pen passing through the pin at
    z = −1.509. The count goes 4 → 5 and turns odd: bar 1.52 is tick, tick, tick, tick, tick,
    with a silent half-bar.
  - Switch to q (one complex coefficient): the mirror breaks, the palindrome breaks, and
    beats appear one at a time.
- **Spine sentence:** the pairs beat, "real coefficients mirror the drawing, so roots cross
  in pairs." It also serves "the count changes only at the pin": ticks come and go in
  cancelling pairs everywhere else.
- **Returns and what each one gains:**
  - The fold (P34) returns as a sound. Gain: the double jump is no longer a coincidence seen
    on one frame; the ear hears it forced by the symmetry of the rhythm.
  - x^2 + 1 (Q34 ★) returns. Its drawing is a circle of radius R^2 round 1, traced twice.
    For R < 1 the bar is tick (1), tock (¼), tick (½), tock (¾), net 0. At R = 1 the pen
    passes through the pin at beats ¼ and ¾, and the two tocks fall silent together: tick,
    tick, net 2. Gain: the viewer hears *why* its two missing roots arrive as a pair, and
    that the real line could never have heard them, since beat 1 and the half-bar always
    tick (p(±R) = R^2 + 1 > 0).
  - The 50:50 lifeline (GD-P12) returns. Gain: the IVT from school is one beat of this bar,
    and the plane hears everything the line cannot.
- **Listening flags:** the ticks are robust (high against low, 2-4 s lap). A rhythmic
  palindrome is only weakly heard on its own, so draw the one-bar drum grid of P17 with its
  mirror line at the half-bar, and let the eye confirm what the ear suspects.

### 3. The metal detector sings the count (lasso, tiny circle, quadtree)

- **The object:** the pin's note of a lasso dragged over the fogged plane: first a tiny
  circle, then any loop, then the quadtree's squares (P57 ★ root hunter, which is already
  called a metal detector; CS-P6 ★).
- **Idea 1:** a loop's count is the number of roots inside it (D6, P57).
- **Idea 2:** on a tiny circle round a point, the local spirograph is one big fixed arm plus
  one tiny arm spinning m times, where m is the point's multiplicity (P52 ★, K6, P36).
- **Why the second follows from the first in this object:** shrink the lasso round one spot.
  Away from roots, the fixed arm wins and the note is silent. Round a simple root, the tiny
  circle's drawing is a circle round the pin, so the note is pure harmonic 1. Round a double
  root it is the octave, harmonic 2. The detector's *pitch* is the number of mines under it,
  and on a tiny circle that number is the multiplicity.
- **What the viewer sees and hears [3]:**
  - A small circle (radius 0.05) roams the fog in silence: 99.6% DC at 0.4.
  - Over a root of A it hums 110 Hz (99.4% pure).
  - Over the double root of (z − 1)^2(z + 2) it hums 220 Hz, an octave (99.8%). Over that
    polynomial's simple root at −2 it hums 110 Hz again.
  - Then the quadtree. The parent square sings harmonic 5. Split it, and the children sing
    2, 1, 1, 1 (110 Hz each, and the octave for the square holding the twins). Silent
    squares go dark.
  - The voice: "the children's notes add up to the parent's."
- **Spine sentence:** "the count is the number of roots inside," and the 2swap Connect 4
  theme: "a dumb machine finds the roots with no formula."
- **Returns and what each one gains:**
  - Multiplicity (Q32 "is the double root cheating?", P36) returns heard. Gain: a double
    root is one spot that sings an octave, so "counted twice" is something you hear, not a
    convention.
  - The quadtree (CS-P6) returns as sound. Gain: harmonic numbers add like counts, so the
    viewer hears that no root is lost or created when a square splits (conservation, the
    "exactly n" gap the map names).
- **Listening flags:** silence against tone against octave is easy for anyone to hear.
  Naming harmonic 3 or 4 by ear is not, so the quadtree beat leans on the visual counter
  beyond 2. A lasso holding two separate roots is less pure (74% for A's twins on radius 0.7
  [3]). Keep the lassos snug.

### 4. Whole gears, harmonic chord (the slipped gear melts both)

- **The object:** the arm machine with its gear train, played as the pen's chord (H1: arm k
  at k × 110 Hz, loudness = arm length), with its drawing.
- **Idea 1:** the count is whole because the curve closes after one lap (Q5 ★, W9, P22).
- **Idea 2:** a sound that repeats every lap holds only whole multiples of the lap rate, a
  harmonic chord (H1, LM-H1 ★, Fourier series from the viewer's signals course).
- **Why the second follows from the first in this object:** both are one fact about whole
  gear ratios. Integer speeds close the curve, which the eye sees. Integer speeds also make
  the chord harmonic: it fuses into one sound, which the ear hears. The slipped gear (LM-P4
  ★) breaks both at once:
  - The curve precesses and never closes.
  - The chord turns inharmonic and stops fusing.
  - The count's average per lap slides through 2.61 in the amber ring (LM-K1: 0 → 0.79 →
    1.00 → … → 2 across 0.56-0.60).

  A real 61:12 gear restores both, more slowly: the curve closes after 12 laps, and the
  chord repeats every 12 laps (at a 110 Hz lap, a 9 Hz flutter).
- **What the viewer sees and hears:**
  - The exact machine at R = 1.45: the closed rosette and a fused, organ-like chord.
  - Turn the top gear's tooth count to a slipped value: the rosette starts to wander, and
    the chord goes sour and bell-like.
  - The staircase beneath melts into a ramp in the amber rings.
  - Snap the true gear back: the curve closes, the chord fuses, the staircase snaps back.
- **Spine sentence:** "a closed loop goes round the pin a whole number of times." This weave
  shows the condition hidden in that sentence: whole-number speeds, which is why the theorem
  is about polynomials. It pairs with e^z (P65 ★), which fails at the other end.
- **Returns and what each one gains:**
  - Q5 (can it go round 2.5 times?) returns with an answer the viewer could not predict:
    *yes, with a slipped gear*. Gain: wholeness comes from whole speeds, not from loops in
    general.
  - The real Spirograph (P69 ★, B6) returns. Gain: tooth counts close only after many laps,
    so the shop toy is a 61:12-style machine, one more honest way the look breaks.
- **Listening flags:**
  1. LM-P4's 1.2% slip (5.0618) moves harmonic 5 by about 7 Hz at 550 Hz. A single
     mistuned partial that small is barely noticed; partials mistuned by a few percent start
     to stand out. **Use a larger slip (about 5.3-5.5) for the ear, and recompute LM-P4's
     ramp numbers for it.**
  2. "Bell" overstates it with three partials. Say "sour" or "unfused".
  3. The 61:12 flutter at 9 Hz is heard as roughness, not as a pitch.

### 5. The back-driven ratchet: five clicks to one bell

- **The object:** the back-driven machine (LM-P6 ★): a hand pushes the pen, and the crank
  follows.
- **Idea 1:** the degree is the machine's reduction ratio. Push the pen once round a huge
  circle and the crank turns a fifth of a turn (0.199, LM §5). The five crank settings
  that put the pen at one far spot are five assembly modes, and dragging the pen in from
  each lands on a different root.
- **Idea 2:** the local multiplicity is the local arm's spin (K6, P52 ★): near a simple root
  the machine is one-to-one, and near the critical point z = 0 (p' = 0, pen at w = 1) it is
  two-to-one.
- **Why the second follows from the first in this object:** the sound is the machine's own
  ratchet (LM-H4): a click for each pen lap, and a bell when the input comes home to where
  it started. The ratio of clicks to bells is the number of input positions that share one
  pen position near the hand's loop:
  - Far out: five clicks to one bell. The degree, so exactly five roots.
  - Hand circling the pin: one click, one bell. Each root is one assembly mode.
  - Hand circling w = 1: two clicks to one bell, where two settings swap (LM-K3, P59).
- **What the viewer sees and hears:**
  - The hand pushes the pen round a huge circle, click … click … click … click … bell. The
    crank dial has crept round once.
  - Then the five drags inward, each ending on a gem with a bell.
  - Then a tiny circle round the pin: bell, bell, bell.
- **Spine sentence:** the "exactly n" step (divide out and repeat, M29), which the map says
  most pictures miss: the far rhythm is 5:1 for every degree-5 machine.
- **Returns and what each one gains:**
  - The z^k fan / arm-k-turns-k-times bridge (LM-P1 ★, P2) returns run backwards. Gain: the
    viewer hears that the top gear's ratio, not the drawing, fixes how many roots there are.
- **Listening flags:**
  1. Clicks and bells at a slow push (1-2 s per pen lap) are robust; counting five is easy.
  2. The w = 1 2:1 return is a side road (2swap's monodromy territory, RM warning 1). Keep
     it to one line or drop it.

### 6. The thump that sharpens into a click (the passage through the pin)

- **The object:** the needle at the pin (P14), with a slow lap (2 s), its angle played as a
  tone (cos of the needle's angle), on A as the knob nears 0.575.
- **Idea 1:** the count is the needle's turns, and it is undefined only when the pen sits on
  the pin (P14, W12, B12, LM-P7's dead centre).
- **Idea 2:** the near-miss distance (P8) shrinks to zero exactly at a root radius (P7 ★, the
  passage).
- **Why the second follows from the first in this object:** the needle's speed is about the
  pen's speed divided by its distance from the pin. So the tone's instantaneous pitch, once
  per lap, peaks at a value set by the near miss. With map P14's needle speeds 6.2, 112,
  7577, 118 and 9.3 rad per unit of lap angle at R = 0.5, 0.57, 0.575, 0.58 and 0.65, a 2-s
  lap gives peaks of about 3 Hz, 56 Hz, 3.8 kHz, 59 Hz and 4.7 Hz:
  - a dull thump each lap far from the root,
  - sharpening to a click as the knob nears it,
  - dulling again after.

  The sound has a top pitch everywhere except at a root. The only place the sound can break
  is the only place the count can change.
- **What the viewer sees and hears:** the P7 slow-motion dive. The strand sweeps toward the
  bead, and the needle whips harder every lap. The thump at crank angle 91.8° sharpens to a
  bright click on the frame the bead flares, then softens. Nudge R the other way and the
  same thing happens in reverse.
- **Spine sentence:** "the count changes only when the pen passes through the pin."
- **Returns and what each one gains:**
  - The near-miss meter (P8) returns as a sharpness rather than a strip. Gain: the viewer
    hears a root coming before it arrives, the same warning the computer gets as its cost
    explodes (CS-P4, CS-H6).
- **Listening flags:** a single burst lasting a fraction of a lap has no definite pitch. It
  is heard as brightness or sharpness, so do not call it a note. P14's speeds are rad per
  unit t; at another lap length, rescale the Hz figures (Hz = speed / lap seconds).

### 7. Same tremolo on both sides (why the ear needs both coordinates)

- **The object:** a two-arm machine 1 + Bz^n (P32), or the clock (P33), or z^5 + 1 from the
  bomb's middle snip (GD-P13). Played as a drone whose loudness is the pen's distance from
  the pin (H10, AM radio X10).
- **Idea 1:** the pen passes through the pin only when the two arms are equally long, the
  modulation index m = 1. There all n roots sit on one circle and the count leaps 0 → n
  (P37, B11, K11).
- **Idea 2:** the count lives in direction, not distance (W46, B15: one channel can't
  count).
- **Why the second follows from the first in this object:** the tremolo depth,
  max/min of |1 + m e^{int}|, is (1 + m)/|1 − m|. It is unchanged when m is replaced by 1/m:
  3.000 for m = 0.5 and for m = 2 [7]. So the loudness at index 0.5 (count 0) and at index 2
  (count n) is the same tremolo. Only at m = 1 does the ear hear something new: silence n
  times a lap.
- **What the viewer sees and hears:**
  - The arm-length knob turns. The tremolo deepens until it hits silence 5 times a lap (11
    times for the clock), then grows shallower again, *the same as before*.
  - Meanwhile the eye sees the pen go from beside the pin to five loops round it.
  - Switch the speaker to the pin's note and the difference appears: silence, then harmonic
    n.
- **Spine sentence:** the bridge "why winding is a matter of direction" (introducing the
  count from the needle). It also serves the multiple-jump case: equal arms put every root on
  one circle.
- **Returns and what each one gains:**
  - The pin's note (weave 1's sound) returns as the fix. Gain: the viewer hears *why* the
    needle throws away distance, since distance alone sounds the same on both sides of the
    jump.
- **Listening flags:** the symmetry is exact for the envelope. Played on a carrier, the
  spectra differ (the carrier is louder for m < 1 and the sideband for m > 1), so some
  listeners hear a timbre change. Claim only "the same wobble", which is true.

### 8. The wagon wheel, heard (counting is sampling)

- **The object:** the arm machine drawn from N dots a lap (CS-P1 ★, GD-P5), with the pen's
  chord resampled at N per lap.
- **Idea 1:** arm k is harmonic k (H1).
- **Idea 2:** a count from samples aliases: A at R = 3 reads −3 at N = 8 and −4 at N = 9,
  and is right from 11 = 2n + 1 on [8]. This is the backward count a polynomial can never
  give (Q28).
- **Why the second follows from the first in this object:** because the arms *are*
  harmonics, sampling the drawing is sampling a chord. Nyquist's rule from the viewer's
  signals course predicts the counting threshold: harmonic 5 folds to 5 − N. The wrong note
  and the wrong count are one fold (CS-K2, GD-K5).
- **What the viewer sees and hears:** the N dial turns down. The polygon still turns
  forwards while it is right, then visibly winds backwards. At the same moment the top note
  drops from 550 Hz to 440 Hz at N = 9, and to 330 Hz at N = 8.
- **Spine sentence:** none of the core three. It serves a fun costume after the proof:
  "the count is a frequency." A good 2swap-style stunt, not a spine beat.
- **Returns and what each one gains:**
  - Q28 (can it go round backwards?) returns with a case whose outcome the viewer could not
    predict. Gain: the only backward spirograph is a lie told by sampling.
- **Listening flags:** **the ear hears the alias's size, not its sign.** A mono speaker plays
  −4 and +4 as the same 440 Hz, and stereo XY does not convey a turning direction either.
  So "it went backwards" is only *seen*; the ear hears "a wrong, lower note". Say so, or the
  beat claims more than it shows.

---

## Considered and left out

- **Homecoming hemiola** (RM-H1 on RM-P1, RM-P2). This one is a real consequence: the
  roof's edge lengths 2 and 3 set both the cages and the shuffle periods, so bells ring in
  3 : 2. It is left out because a bell per root returning to its seat is a sound *assigned*
  to roots, not one the machine makes, and it sits in 2swap's monodromy territory (RM
  warning 1). As a one-line aside under weave 1's cage return, it is fine.
- **Voices under a drone** (RM-H2). A drone pitched at R and root voices at |r|, where a
  crossing is a unison. This is a sonification: the root-to-pitch map is chosen by us. One
  true detail is worth keeping if it is used: A's twins are exact unisons, because
  conjugates share a modulus, and with q they detune into beating pairs (RM-P5 heard).
- **Piano roll of the sweep** (K4, D7, P45, H10). Near-miss pulses land at (bar, beat) =
  (modulus, angle), so the roll is the log-polar plane. This is close to a staple of D7 and
  P45. Weave 2 already places the twins' beats at 91.8° and 268.2°.
- **Polyrhythm → chord** (P72, H16): it restates H1 (arms are harmonics). Its fusion near
  20 Hz is unverified. It could be a transition from the slow lap (ticks) to the audio lap
  (notes), and that is how weaves 1 and 2 might share one machine.
- **Notch filter** (P78, H15, X8): pen through the pin at R = 1 means a frequency the filter
  erases. It is a real across-senses weave for the person (EE), but off this viewer's spine.
- **Binaural bee, Shepard tone, tritone** (P25, H12, H13, H17): perception is
  listener-dependent or needs HRTF (the map's own doubts). They are not load-bearing.

## Notes for the paths and the sound step

- Weaves 1, 3 and 7 share one sound, the pin's note at an audio-rate lap. Weaves 2, 5 and 6
  use a slow lap. A natural plan introduces the slow lap first (ticks, before "winding" has
  a name) and speeds the lap up into a note later. The speed-up itself is the polyrhythm → chord
  transition.
- Never narrate "the note climbs 0, 2, 4, 5" over A: the 4 is inaudible [1].
- phasor's sound plan lists sonification ("a cue or bed driven by a scene value") under
  "Later" in `SOUND.md`. Weaves 1-8 need it, so it is a Wanted addition.
