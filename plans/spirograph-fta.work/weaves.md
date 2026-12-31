# Weaves

Four weavers. Full files in weaves/. Correction from the senses weaver: the 'bugle' (one clean note per count) holds only where one arm beats the others together; in the amber rings the note is a chord and the count is only its average frequency.

## Weaves across senses

### Weaves across senses (the thing seen is the thing heard)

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

## Weaves across fields

### Weaves across fields (one lens's object doing another lens's job)

Weaver: across fields. Read: brief, TASTE, scene-plan House rules and Weave, map.md (counts,
crossings, fertile lenses, ★ list, settled facts, the ★ items in place, every round-two picture and
crossing). New numbers come from `weaves/fields_checks.py` (NumPy; run with `uv run python
plans/spirograph-fta.work/weaves/fields_checks.py`), marked ✓f. Numbers marked ✓ are the map's own.

Spine sentences these weaves can serve (labels only; the paths choose the real spine):
- **S1** A closed loop goes round the pin a whole number of times, and that number can change only
  when the curve passes through the pin, i.e. at a zero.
- **S2** On a tiny circle the constant arm is longer than all the others together (0 loops); on a
  huge circle the fastest arm is (n loops). *The biggest arm wins.*
- **S3** So turning the knob from tiny to huge sweeps over zeros: n of them.
- **S4** Every arm turns forwards, so the count can only climb (never negative).

Ranked strongest first. Seven weaves; two near-misses are noted at the end as staples.

---

## 1. Why you never see Venus at midnight (the leash wedge)

**The one object:** the *wedge* from the pin: two lines from the pin, tangent to the leash disk
that rides on the walker's arm tip (P27's disk, seen from the lamppost).

**Idea 1 [PH/ARC, P41, D37, M42]:** Ptolemy's sky. From Earth, Venus is a two-arm machine: the
Sun's arm (length 1, once a year) plus Venus's arm round the Sun (0.723). Venus is never seen
more than 46.3° from the Sun (✓f: arcsin 0.7233 = 46.33°), so it is a morning or evening star and
never stands high at midnight.

**Idea 2 [TOP/TW, D4 ★, P27 ★, M4]:** the dog-on-a-leash lemma: if one arm is longer than all the
others together, the pen loops the pin exactly as that arm does. The map asserts it and checks it
with 243 > 28, but has no picture of *why* it is true.

**Why the second follows from the first, in the one object:** the 46° rule *is* the lemma's proof.
A dog within leash length L of a walker at distance W from the post is never more than
arcsin(L/W) off the walker's bearing, as seen from the post (the two tangent lines). The wedge is
narrower than a half-plane, so the dog can never get to the far side of the post without the
wedge (that is, the walker) going round too. Their turn counts are equal. Venus loops Earth once a
year because the Sun's arm is longer: 8 windings in 8 years (✓, P41). The same wedge on A:
at R = 3 the walker is the z^5 arm (243), leash 28, wedge half-angle 6.62°; the pen's actual
largest deviation is 6.52° (✓f), so it loops 5 times. At R = 0.3 the walker is the constant arm
(1, standing still), leash 0.272, wedge 15.8° about due east (✓f: max deviation 15.80°): the pen
can never get round the pin, 0 loops. Both ends of the proof are one wedge.

**The failure is the same object:** turn the knob down from 3: the wedge opens (23.97° at R = 2,
55.87° at R = 1.6 ✓f) and becomes a flat half-plane, a straight line through the pin, exactly when
L = W, at R = 1.5094 (✓f). That is the instant P27's arms fold into the closed triangle at the real
root (−7.835 + 6.835 + 1 = 0, ✓). At the low end the wedge goes flat at R = 0.5611 (✓f), where GD-K6
says the arms line up against the constant arm. A flat wedge is the arms lying on one line; that
is the only way the leash bound can be reached, which is why both bounds are tight (RM-D2's cage
walls are these two radii).

**What the viewer sees and hears:** a night sky from above, Earth as the white pin, the Sun on its
yearly arm, Venus on its small arm drawing its five-petalled rose (P41). From Earth two faint
searchlight lines graze the circle Venus rides on: a 46° wedge round the Sun's direction that
sweeps round once a year, Venus swinging inside it and never leaving. Voice: "Venus is never more
than 46 degrees from the Sun; that is why you have never seen it at midnight. And that is enough
to tell you how many times it goes round us." Cross-fade the sky into A's chain at R = 3: the same
searchlight wedge, 6.6° wide, round the z^5 arm, the pen inside it. The knob turns down and the
wedge opens like a fan; a soft rising tone with the wedge angle; at 1.509 the wedge goes flat with a
click, the three arms lie on one line, the pen touches the pin.

**Spine:** S2 (and the tight bounds 0.561 and 1.509 that the arm race uses).

**Returns:**
- *A's chain at R = 3 (return of P27).* Gain: the lemma, which the viewer had only as an
  inequality, now has a reason they can see: a wedge narrower than a half-plane cannot be got round.
- *The tiny circle, R = 0.3 (return of P28).* Gain: the "0" end is the same wedge with a walker that
  stands still, so the viewer sees one rule, not two lemmas.
- *The wedge going flat at 1.509 (return of P27's triangle).* Gain: the "not a coincidence" beat now
  has its cause: the bound is reached only when the wedge is a straight line, i.e. the arms are
  collinear, i.e. the pen can touch the pin.
- *Optional: Mars.* Mars's own arm (1.524) beats Earth's (1), so Mars is the walker: it winds round
  us 42 times in 79 years, its own count, and it can stand at midnight; its 37 retrograde curls
  are not loops (✓ P41; ✓f 79/1.881 = 42.0, 79/2.135 = 37.0). Gain: the *other* end of the lemma in the
  sky (the bigger arm sets the count whichever arm it is), plus the curls-are-not-loops warning
  (P39 ★) in a picture already loved. Drop it if P39 has already done that job.

**Introduce first:** Venus geocentric needs ~15 s (Earth at the centre, the Sun on an arm, Venus on
an arm on the Sun). The wedge needs "the tangent lines from a point to a circle"; arcsin can stay
off screen (say "the wedge is narrower the shorter the leash"). Honest: planets' speeds are not
whole multiples (B21); the lemma never needs them to be.

---

## 2. The pin walks home (why the tripwire counts)

**The one object:** a frozen drawing (A at R = 1.2) with the tripwire ray from the pin to the edge,
and the pin itself as a bead that can slide along that ray.

**Idea 1 [TOP/MU/GD, P17 ★, GD-P3]:** the tripwire: count signed crossings of one ray (tick
anticlockwise, tock clockwise) and you get the loops. The map states it and checks it (A at
R = 1.2: 4 crossings, net 2 ✓) but never says why it works.

**Idea 2 [DH/EE, K10, P48, D24, X4]:** the moving pin (Nyquist's way: the curve sits and the pin
moves). Each strand the pin crosses changes the count by one; far outside the drawing the count is 0.

**Why the second follows from the first, in the one object:** slide the pin out along the
tripwire. It crosses exactly the strands the tripwire crosses, at exactly those ticks, and each
one changes its count by one, with the tick's sign; at the edge the count is 0. So the count at
the pin = the signed sum of the ticks. The tripwire rule is the moving pin's walk home, read
backwards. Up-ray numbers for A at R = 1.2 (✓f): crossings at distances 1.552 (tock), 2.532, 4.278,
6.630 (ticks); the pin's count walking out goes 2 → 3 → 2 → 1 → 0. That is a region of count 3
the viewer did not expect, between 1.552 and 2.532 (P48's region map, earned rather than shown).

**The EE and root-locus consequence, in the same object [GEO P35, RM-K1, X5]:** moving the pin to
w is the same as subtracting w from the constant arm ("the pin is just a_0", P35). So the
pin's count at distance K up the ray is the number of zeros of A − iK inside |z| = 1.2, and each tick
is a zero of a neighbouring polynomial crossing the circle. On the left ray the two ticks sit at
K = 5.0, crank angles ±100.4°, and A + 5 has a mirror pair at modulus 1.2001 (✓, ✓f): a double tick
for a real shift, as P34 predicts.

**What the viewer sees and hears:** the drawing held still; the tripwire glows; the pin lifts off
the centre as a bead on that wire and slides outward. Each strand it passes rings (high for a tick,
low for a tock) and the count beside it steps; the region it sits in brightens or dims (P48's
shading). At the frame's edge: 0, silence. Then the bead slides back in and the same notes play in
reverse, counting up to 2: "that is all the tripwire was doing: walking the pin home." For the person
only, one line: "move the pin to −1/K and this is Nyquist."

**Spine:** S1 (the count changes only at a crossing, now seen with the pin moving), and it makes
the tripwire, the viewer's hand-counting tool, a consequence, not a trick.

**Returns:**
- *The tripwire (return of P17).* Gain: the viewer learns why signed crossings count, so the
  tool can be trusted on drawings too tangled to follow.
- *The pin as a_0 (return of P35, or its first use).* Gain: "move the pin" and "change the
  constant arm" are one move, so every tick on the ray is a root of a family member; the knob
  proof secretly finds zeros of every A − w, not only of A (seeds D11, "every value is hit n
  times").
- *For the person: Nyquist (X4, P75).* Gain: their EE criterion is this walk with the roles
  swapped, said in one line; cut for the viewer if it costs more than that.

**Introduce first:** S1 and the tripwire must already exist; the region shading is new and is
introduced by the walk itself.

---

## 3. The camera swears it went backwards (aliasing builds the forbidden arm)

**The one object:** A's chain at R = 3 filmed at N frames a lap; the dots joined by chords (CS-P1 ★),
plus the ghost machine the camera "thinks" it saw.

**Idea 1 [CS, CS-P1 ★, CS-P2, GD-P5, CS-D4]:** aliasing: sampled N times a lap, harmonic 5 shows up
as 5 − N. At N = 9 the dot polygon winds −4: "four times round backwards".

**Idea 2 [DH/PH/TOP, D10, P49, Q28, B2, P69 ★]:** a polynomial cannot wind backwards, because every
arm turns forwards; only a backward arm (a pole, or the shop toy's pen arm) can give a negative count.

**Why the second follows from the first, in the one object:** the N dots are exactly fitted by one
machine with frequencies folded into (−N/2, N/2]. At N = 9 that machine is 243·e^{−4it} +
27·e^{2it} + 1 (✓f): the camera has built a machine whose biggest arm turns *backwards*. The leash
lemma (D4) then predicts the wrong answer exactly: the backward arm wins, so −4. The same holds for
every N (✓f: ghost-machine count = polygon count = 1, 0, −1, −2, −3, −4 for N = 4 ... 9; N = 10 is the
coin toss, the top harmonic on the fold; 5 from N = 11 on). So the miscount is not noise: it is the
forbidden backward arm, made by the observer, and it lies exactly as the lemma says it should. The
cure (more than 2n frames a lap) is the Nyquist rate from the viewer's signals course.

**What the viewer sees and hears:** a wagon wheel in an old western spinning backwards (10 s
bridge, CS-P2); then the toy, the frame-rate dial lowered: the chords cut corners, the count holds
at 5 to N = 11, flickers at 10, then the polygon visibly winds the wrong way. Beside it the ghost
machine assembles from the dots: three arms, the big one glowing a warning colour and turning
clockwise. "The camera has invented an arm that turns backwards. And a backward arm that wins gives
exactly this count: 5 − 9 = −4." One line on screen: −4 = 5 − 9. A shutter click per frame; it goes
from a rattle to a slow tick as N drops.

**Spine:** S4 (forward arms ⇒ never negative), and S2 used as a predicting tool.

**Returns:**
- *The leash lemma (return of D4/P27).* Gain: the viewer uses the lemma to predict a number they
  could not have guessed (−4), so the lemma becomes a tool, not a slogan.
- *The shop toy's backward pen arm (P69, B2, later).* Gain: when the real toy's count comes out
  negative, the viewer can predict it before it is drawn, having seen a backward arm win once.
  The camera's backward arm is fake and the toy's is real, and the arithmetic is the same.

**Introduce first:** sampling in one phrase ("a computer only looks now and then"), via the wagon
wheel. Place after S2, before the shop-toy break. Honest: the ghost machine is not a shop toy (its
two arms have speeds 2 and −4 and the backward one wins, which an inside wheel cannot do);
don't claim it is.

---

## 4. The bot's opening book (where the computer has to think is where the zeros are)

**The one object:** P29's arm-race chart (log arm length vs log R; green where one arm beats the
rest, amber where none does), read as a bot's opening book, with a "thinking time" strip beneath.

**Idea 1 [GD, GD-P14, GD-K4; the 2swap Connect 4 reference]:** a bot that answers instantly from a
book in green (0 below 0.561, 2 on 0.599-1.348, 5 above 1.5094, settled) and must search (draw a
lap) in amber.

**Idea 2 [CS, CS-P4, CS-P5, CS-D4]:** a certified count's cost (samples needed so no step can
reach the pin) spikes exactly at root radii: 3,778 at R = 0.574, 1,388 at 1.4, 2,070 at 1.5, but 36
at 0.8, 61 at 2, 38 at 3 (✓).

**Why the second follows from the first, in the one object:** a book move in green holds for *every*
choice of arm angles (the leash reads only lengths: RM-D2 ★, RM-P1 ★, GD-P11), so the count is
constant across each green band, so no zero radius can lie in green. Every zero lives in amber,
where the bot must search, and inside amber the search gets slowest exactly where the curve
grazes the pin. The bot's thinking-time strip *is* a root map. This is the person's own
inspiration point (no unbounded search): the proof is a book plus a bounded search, and the search
is needed only near zeros.

**What the viewer sees and hears:** the chart with a scoreboard (human guess card vs bot); the knob
jumps to random R; in green the bot slaps down its answer with a buzzer-beater "book!"; in amber it
says "must draw", a lap runs, and its think-time bar grows, towering at 0.575, 1.415, 1.509. The
cursor holds still while the twist knob (RM-P1) spins the arm angles: green answers do not move;
amber ones flicker (R = 1.45: 3 or 4, ✓).

**Spine:** S2 (the ends) and S3 (zeros hide where no arm wins: the amber rings 0.561-0.599 holding
two, 1.348-1.509 holding three).

**Returns:**
- *The arm-race chart (return of P29).* Gain: the chart becomes a strategy with a payoff: it
  tells you where you need not look, which is the same as where the zeros can't be.
- *The twist knob over green (return of RM-P1's cage).* Gain: the book does not even need the
  angles, so one chart answers for a whole family of machines, an outcome the viewer would not
  predict.

**Introduce first:** P29 (arm lengths as lines on a log chart) and S2; the "certified" idea needs
one sentence ("step shorter than your distance to the pin and you can't jump over it").

---

## 5. The toy you bought does the proof after all (the shop toy in the coefficient plane)

**The one object:** a real two-arm Spirograph curve with ring : wheel = 5 : 3, drawn in the plane of
A's middle coefficient c, with a pin at c = 3.

**Idea 1 [PH/GEO, P69 ★, B2, B25, K2]:** the shop toy fails: its pen arm turns backwards, its count
can be negative, it can never give 5, and its only knob is the pen hole (K2: "the wrong kind of
knob").

**Idea 2 [RM, RM-P8, RM-K2; TOP D4]:** count of A's zeros inside |z| = R = 2 + (loops of that toy
curve round c = 3) (✓, ✓f at R = 0.3, 0.8, 1.2, 1.45, 3: 0, 2, 2, 4, 5).

**Why the second follows from the first, in the one object:** for which c does z^5 + cz^2 + 1 hit the
pin on |z| = R? Divide by z^2: c = −(z^3 + z^{−2}), a forward arm at speed 3 and a backward arm at
speed −2: the shop toy's shape, forced by algebra. The toy's own failure mode decides the ends:
for small R its backward arm (R^{−2}) is longest and wins, −2; for large R the forward arm (R^3)
wins, +3; so 2 + (−2) = 0 and 2 + 3 = 5 by the leash lemma. The backward gear that broke the toy is
exactly what makes the small-R count 0. And the knob is (nearly) the toy's pen hole: the ratio
of backward to forward arm is R^{−5} (✓f), so turning R up slides the pen hole in, while the pin drifts
toward the centre (the forward arm also grows like R^3).

**What the viewer sees and hears:** the comic purchase beat (B25: "it doesn't have a knob, and its
gear goes backwards") ends with the toy put back in the drawer. Later the same toy, glowing, slides
onto a new plane labelled c with a pin at 3; the knob turns; a small backward-wound flower round the
pin (count −2) slowly swells into a forward rosette (+3), sweeping the pin at 0.5751, 1.4154, 1.5094
(✓ RM-P8), the same chimes as the knob sweep. "2 plus the toy's count": 0, 2, 4, 5.

**Spine:** S2 and S3, from a second plane; it also redeems the "where it breaks" beat.

**Returns:**
- *The shop toy (return of P69).* Gain: the viewer finds that the backward arm is not wrong,
  only a different count, and that the toy which "can never give 5" gives the hero's staircase.
- *The knob-sweep chimes at 0.575, 1.415, 1.509 (return of P4).* Gain: the same three moments
  from a picture in which nothing about A is drawn, only one of its coefficients, which is an outcome
  they could not predict.

**Introduce first:** the c-plane needs one sentence ("now ask the question the other way: which
values of the middle number make this machine touch the pin?") and "multiplying adds turns" (z^2
contributes its 2). It belongs after the theorem or as a coda; it is heavy for mid-proof. Check a
real set has a 5 : 3 pair (105-tooth ring with 63-tooth wheel is the likely one: unverified).

---

## 6. The two-bit counter is Gauss's 1799 picture

**The one object:** the quadrant clicker (CS-P3 ★): two signs (is Re p positive? is Im p positive?)
and a counter, its wiring drawn back on the input plane.

**Idea 1 [CS, CS-P3 ★, CS-D6]:** the dumbest machine (two bits plus a counter, "you could build this
in a block game") counts loops: four lamp steps per loop; A at R = 3 makes 20 steps (✓).

**Idea 2 [GEO/ARC, P61, M10, D17, X16]:** Gauss's 1799 proof: the curves Re p = 0 (blue) and Im p = 0
(orange) leave by 2n alternating doors far out, so inside they must cross n times; the crossings are
the zeros.

**Why the second follows from the first, in the one object:** a lamp changes exactly when z crosses
a blue or an orange curve, so the clicker's two wires drawn on the input plane *are* Gauss's two
curves (CS-K1). Far out the circle passes 2n blue and 2n orange doors: 4n lamp steps, n loops. As
the circle shrinks the lamp sequence can lose steps in two ways only: a grazed curve (two opposite
steps vanish, no change) or a point where blue meets orange, where both bits are zero at once, the
one state the machine cannot show: a zero. So Gauss's crossings are exactly the places where the
two-bit machine goes blind.

**What the viewer sees and hears:** a crude block-game build: two comparators, four lamps in a ring,
a counter. It runs on A at R = 3, clicking round 20 times. Then the camera pulls back to the input
plane and every click leaves a coloured stub where the circle crossed a wire: blue stubs and orange
stubs, alternating, 20 of each colour round the big circle. Shrink the circle and the stubs join into
Gauss's curves, bending and meeting at five points. "This toy computer's wiring diagram is the
picture Gauss drew at 22." (History framing to check: Gauss 1799 at 22.)

**Spine:** S1 (changes only at a zero: here, where both bits vanish together) and S3 (n crossings).

**Returns:**
- *The clicker (return of CS-P3, after the knob sweep).* Gain: the fun costume turns out to be a
  historical proof, so the viewer meets a second route up the mountain without a new picture.
- *For the person: the 50:50 lifeline (GD-P12) as one line.* The real axis is one of the orange curves'
  rays, and the sign of p on it is one bit (parity). Gain: why the line sees only odd/even and the
  plane sees the number. Drop it if D13 or GD-D4 is used elsewhere.

**Introduce first:** quadrants of the pen plane, Re/Im in words ("left or right of the pin, above or
below"); the clicker before Gauss.

---

## 7. Five ways to build the machine (exactly n, by hand and by y' = −y)

**The one object:** the back-driven machine (LM-P6 ★): a hand on the pen instead of the crank.

**Idea 1 [LM/PH, LM-P6 ★, LM-D4]:** driven backwards the machine is a 5 : 1 reduction gear: push the
pen once round a big circle and the crank creeps a fifth of a turn (0.199, ✓); five pushes bring it
home. So over one far pen position there are five crank settings: five ways to assemble it.

**Idea 2 [DY/CA, P55, D22, M15]:** continuous Newton: pull the pen straight in toward the pin, its
distance shrinking like e^{−t} (y' = −y from the viewer's ODE course); the input slides onto a root.

**Why the second follows from the first, in the one object:** take each of the five assemblies over
a far point and pull the pen straight in. Each one is carried along by the rigid machine and lands on
a root, and two of them cannot land on the same simple root, because the machine near a simple zero
is a rotation and scaling (LM-P12: it can't fold two inputs onto one). So five assemblies, five
different roots (✓f: from w = 1000e^{0.3i} the five lifts land on −1.5094, 0.7727 ± 1.1858i,
−0.0180 ± 0.5748i, all five). This is the map's stated gap, a picture for *exactly* n rather than
at least one, and it needs no factor theorem.

**What the viewer sees and hears:** the brass machine, crank dial large; a gloved hand grabs the pen
and walks it round a huge circle; the crank dial creeps a fifth; four more laps, each with a
ratchet click, and the dial is home. Five ghost copies of the machine, one per click, stand over
the same far point. Then each in turn: the hand draws the pen straight into the pin with a long
decaying glide (the pen's distance printed shrinking like e^{−t}); a clunk as it seats; a gem lights
on the input plane. Five clunks, five gems.

**Spine:** S3 (n zeros, not only one).

**Returns:**
- *The big circle's 5 loops (return of the S2 end).* Gain: run backwards, the "n" in "loops n
  times" becomes the number of ways to assemble the machine, which the viewer can count with their
  hand.
- *y' = −y (return of their ODE course).* Gain: the first equation they ever solved steers a root
  finder. Keep it to one line; drop it if the pull is just shown.

**Introduce first:** S2 at the big circle; "the machine is rigid, so the input follows the pen" in one
sentence. Honest: the straight pull must avoid the machine's stuck points (critical values 1,
3.033, −0.016 ± 1.760i, ✓ LM-P6); a pull that hits one is where two assemblies meet.

---

## Near-misses (staples, left out)

- **The fat pen = the leash disk (LM-P5, LM-K2, CS-D1).** True (at R = 3 the machine could be 215
  sloppy and still say 5), but in one object it only says weave 1's inequality again with another
  name. At most one spoken line inside weave 1, not a weave.
- **Bernoulli's recurrence meets the leash at 1.5094 (CS-K3).** The two numbers agree for A because
  the leash bound happens to be reached at a root; neither follows from the other in general. Two
  good ideas side by side.
- **Bugle from samples (CS-K2) and the wagon wheel heard (GD-K5)** are across-senses weaves; left to
  that weaver.

## Weaves across scales

### Weaves: across scales or states

Pairing: the small with the whole (a tiny circle round one point and the huge circle; one arm
and the whole chain), and a still shape with a process (the drawing at one radius and the knob
sweeping; the tower of every radius and the moment of one snag).

New numbers below were checked with NumPy/SciPy in
`/tmp/claude-0/s/941267601588/scratchpad/scales_checks.py` and `quad.py` (scratch, not kept);
everything else is cited from `map.md` and its settled facts.

Spine sentences referred to below (from M29, the three-sentence proof):
- **S1** On a tiny circle the fixed arm wins (0 loops); on a huge circle the fastest arm wins
  (n loops).
- **S2** Turning the knob, the count changes only when the curve passes through the pin, that
  is, where p(z) = 0.
- **S3** Each zero adds exactly its multiplicity, never takes any away, so there are exactly n.
- **S4** The count is a zero counter that finds roots without a formula.

The map says its pictures mostly prove "at least one". Weaves 1, 3 and 4 below each close
**exactly n** without the factor theorem; that is the main thing this pairing found.

---

## 1. The crescent: every jump is a tiny loop (rank 1)

**One object.** The knob's input circle at two radii either side of a zero (R = 0.574 and
0.5765 for A), with its pen drawing on the right.

**Idea 1.** P52 ★ / K6: Argand's tiny spirograph. Close up, a polynomial is "multiply the small
step by one complex number": p(z0 + h) ≈ p(z0) + p'(z0)h. At a zero the fixed arm is gone, so a
tiny circle round a simple zero maps to a tiny circle round the pin, once (✓ winding 1.000 at
ε = 0.01 and 0.001). Round a double zero the tiny arm turns twice (✓ (z − 1)^2: 2.000).
**Idea 2.** P5/P7 ★: the knob's jump (A: 0 → 2 at 0.5751), plus LM-P12: the machine's local 2×2
matrix is always [[a, −b], [b, a]], with determinant a² + b² > 0. It turns and stretches, and it
never mirrors.

**Why the second follows from the first.** The circle just after the zero is the circle just
before it plus a thin crescent round the zero. The crescent squeezes down into a tiny loop round
the zero, joined to the circle by a corridor that is walked out and back, so the corridor's turns
cancel. Turns add when loops are joined, so the jump in the big count equals the tiny loop's
count. That tiny loop is idea 1, and its sign is the sign of the determinant, which is positive.
So every crossing adds its multiplicity, and nothing ever subtracts. The staircase only climbs,
from 0 to n (S1), so it climbs by exactly n, counted with multiplicity.

**Seen and heard.** Freeze the knob sweep at the first chime. On the left, two input circles a
hair apart; the region between them lights up as two thin slivers, at 91.8° and 268.2°. Each
sliver pinches off into a tiny circle round its gem, with a corridor back to the ring that
flashes "there and back = 0". On the right, each tiny circle's image is a small circle round the
pin, drawn once anticlockwise. Beside it the matrix [[0.434, −3.517], [3.517, 0.434]],
determinant 12.56 (✓ p'(z0) = 0.434 + 3.517i at −0.018 + 0.5748i), built entry by entry while
the voice says "rotate and stretch, which you know from linear algebra, and never a mirror".
At the real root −1.5094 the matrix is a pure stretch, 16.897 (✓), and the tiny circle grows
without turning. Sound: one chime per tiny loop, so two separate chimes at 0.575 a hair apart in
stereo, not one double chime.

**Serves.** S3, which is the step the map lacks.

**Returns.**
- *The first jump of the knob sweep (P4), frozen.* The viewer learns why that jump was +2 and
  not −2 or +1: two slivers, one loop each.
- *The cusp of (z − 1)^2 (P36), under the same zoom.* There is one sliver, but its tiny image
  goes round twice, so the viewer can tell a double zero from two zeros that share a radius. The
  staircase cannot tell them apart (both risers are 2); the zoom can.
- *The backward arm z̄ (P67), under the same zoom.* Its matrix is [[1, 0], [0, −1]], with
  determinant −1: a mirror. The viewer gets the reason backward arms produce negative counts:
  the one thing a forward machine cannot do locally.

**Bridge needed.** "Turns add when you walk one loop and then another; a path walked there and
back adds nothing" (ten seconds with the needle of P14). Also p' by the power rule, from
(z0 + h)^k expanded, which is algebra the viewer has.

---

## 2. Argand's circle grows into the knob: the first act predicted (rank 2)

**One object.** The circle round z = 0 itself, first tiny, then grown by the knob.

**Idea 1.** P52 ★ at z0 = 0 (with P28): the tiny spirograph there is 1 + 3h², a fixed arm plus
one small arm turning twice. That arm points straight back at the pin when 2t = 180°, at
t = 90° and 270°. These are the two downhill directions (✓ |p(0.1i)| = 0.970 against
|p(0.1)| = 1.030).
**Idea 2.** P29 ★ / LM-P9 / D7: arm-race corners are where a two-arm sub-machine touches the pin;
the dial readings are the roots' angles.

**Why the second follows from the first.** The knob's circle *is* Argand's circle round 0,
growing. While it is small, only the first spinning arm matters, so the first touch must come
where that arm points straight back at the pin, once it has grown as long as the constant arm.
The sub-machine 1 + 3z² touches at R = 0.5774, at 90° and 270°. A touches at 0.5751, at 91.8° and
268.2° (✓). At the far end the same rule applies to the two big arms: 3z² + z⁵ = z²(3 + z³)
touches where z³ points back, at 60°, 180° and 300°, at R = 1.4422. A's roots are at 56.9° and
303.1° (R = 1.4154) and at 180° (R = 1.5094) (✓). So the tiny circle predicts where and roughly
when, and also why the first jump is two: the first spinning arm turns twice.

**Seen and heard.** Before the knob sweep, zoom into the pin's neighbourhood at z = 0. The tiny
arm whirls twice per lap, and two arrows mark where it points back. The voice asks: "When the
circle grows, where will the pen first hit the pin?" Pencil marks go on the crank dial at 90°
and 270°, and later at 60°, 180° and 300°. The knob runs (P4 showcase), and each chime lands a
couple of degrees from a mark. The miss is shown, not hidden ("the arms we ignored nudge it").

**Serves.** S1 (the two ends are this same rule at two scales). It also sets up D5's "zeros hide
where arms are neck and neck" as a prediction the viewer makes before the reveal.

**Returns.**
- *The knob sweep (P4) after the prediction.* The viewer now watches a bet being settled rather
  than a reveal: each chime confirms or misses a mark.
- *d'Alembert's walk (P52, later, if the path takes the landscape route).* The downhill arrows
  the viewer drew at z = 0 turn out to point at the first two roots (±i, toward ±0.575i). The
  second proof is then the same toy the viewer has already used.

**Honest limit.** The rule "the first touch is where the lowest spinning arm points back" needs
that arm to be on Newton's roof. Say "for this machine", or show one where a tiny a_1 is skipped.

---

## 3. The quadtree's leaves are tiny spirographs (rank 3)

**One object.** A square lasso and its children: the root hunter P57 ★ in its quadtree form
(CS-P6 ★).

**Idea 1.** Q16 / P52 / K6: a tiny loop round a point reads 0 unless the point is a zero (the
fixed arm wins), and reads m at a zero of multiplicity m.
**Idea 2.** CS-P6 / GD-P7: the four children's counts add to the parent's count ("the fourth
quarter is free"), because shared edges are walked both ways and cancel.

**Why the second follows from the first.** The big square reads 5 (the leash, S1). Splitting
keeps the total: ✓ [−1.97, 2.03]² reads 5, and its quarters read 2, 1, 1, 1. Keep splitting
the nonzero squares. Idea 1 says every tiny square away from a zero reads 0, so the 5 cannot
disappear into empty space. It must end up in tiny squares that sit on zeros, whose
multiplicities add to 5 (✓ a 0.01 square on −0.018 + 0.5748i reads 1; one at 0.3 + 0.3i reads 0).
That is existence and exactly n, run as a program that always halts.

**Seen and heard.** A fogged plane with a running counter of squares tested. Each square's
spirograph runs round its edge. The four children's numbers drop into place and visibly add up
to the parent's. Dark squares fall away. Then the camera dives into one surviving leaf: its
drawing is Argand's tiny spirograph with the fixed arm gone and one arm turning once. A dive
into a dark leaf shows a big fixed arm with a wobble that never reaches the pin. The snag beat
from CS-P6 stays: an edge through −1.509 gives nonsense, so jiggle the grid by 0.03. A click per
leaf found, five in all.

**Serves.** S4, with S3 as its result.

**Returns.**
- *The tiny spirograph (P52), at a leaf.* The viewer learns why the recursion's last answers can
  only be 0 or a whole number of loops: there is nothing left but the one arm.
- *The circle generalised to squares (2swap's rectangles → polygons).* The viewer learns that the
  knob's circles were never essential; only "counts add, and tiny reads 0 unless on a zero" is.

**Note for the paths.** Weaves 1 and 3 share a bridge (loops add, corridors cancel). Use one to
carry the proof and the other as the return that generalises it. Do not use both as proof.

---

## 4. The back-driven machine shares out its five laps (rank 4)

**One object.** LM-P6 ★: the machine with a hand on the pen, pushing the pen once round a circle
|w| = c about the pin, with a counter of "pushes until the input loop closes".

**Idea 1.** LM-P6 / P54: for a big c, one push moves the crank a fifth of a lap (0.199), and five
pushes close it. The degree acts as a reduction gear: the whole.
**Idea 2.** K6 / P52 at a simple zero: for a tiny c, the input circles one root and closes after
one push. Near a zero the machine is "multiply by p'(z0)", which is one-to-one: the small.

**Why the second follows from the first.** As c shrinks, the one input loop that needed five
pushes has to turn into loops that need one push each. A loop can only change how it closes by
pinching where the machine jams (p' = 0, the dead points), and each pinch splits the pushes
between the two pieces. The pushes are never lost: 5 → 4 + 1 → 2 + 1 + 1 + 1 → 1 + 1 + 1 + 1 + 1,
pinching at c = 3.033, 1.760 (twice, as a mirrored pair) and 1.000 (✓ critical values; ✓ the
pieces of |p| < c at c = 4, 2.5, 1.4, 0.6 hold [5], [1, 4], [1, 1, 1, 2] and [1, 1, 1, 1, 1] roots).
The five laps the whole machine owes end up as five separate roots, one lap each.

**Seen and heard.** The hand on the pen and the input inset. The circle the hand pushes shrinks
in steps. Each time the input loop pinches it makes a figure eight and splits with a clunk (the
dead point from LM-P7), and the "pushes to close" counter splits its number among the pieces.
At the end there are five tiny input loops, each round a gem. Five pushes made by hand on the
big circle, five roots at the end.

**Serves.** S3, as an alternative to weave 1 (no knob at all: the pen is the knob).

**Returns.**
- *The inverse spirograph (P54), now with a hand on the pen.* The viewer gains a mechanism:
  the laps are not just "shared out", they are pushes a person makes, and they are conserved
  in the hand.
- *Pushing the pen straight in (LM-P6 (4)) after the split.* Each of the five starting settings
  lands on its own piece's root, so the five assembly modes and the five roots are the same
  five things.

**Caveat.** This uses critical points, which no other part of the spine needs. Put it after the
theorem, or offer it as the "second proof" ending.

---

## 5. The mirror tower: double beads, a single bead, and the real root (rank 5)

**One object.** The tower P12 ★ of A, its sheet inked by crank angle t (so a bead's colour is its
root's angle, which is D7's dial reading).

**Idea 1.** P12: every radius at once; beads where the sheet meets the pin's pole; 5 counted
with multiplicity.
**Idea 2.** P34 ★ / K3: real coefficients give a mirror; the double snag; q splits it.

**Why the second follows from the first.** With real coefficients each slice is mirrored about
the real axis, so the whole tower has a vertical mirror plane, and the pole lies in it. A strand
at angle t that pierces the pole has a twin at −t piercing at the same height. Beads therefore
come two strands at a time, and the only exceptions are the strands that are their own mirror,
t = 0° or 180°, which come from real z. Five is odd, so at least one bead must sit on such a
strand: **every real quintic has a real root**. That is the viewer's own "an odd-degree curve
must cross the axis" (IVT, Q36), now coming out of the plane. Twist in 0.4i (q) and the mirror
breaks: each double bead slides apart vertically, 0.575 into 0.514 and 0.642, and 1.415 into
1.386 and 1.448 (✓).

**Seen and heard.** A slow orbit of the tower. At 0.575 two colours (91.8° and 268.2°) meet at
one bead. At 1.509 a single strand of one colour (180°) touches. The mirror plane is drawn as
faint glass. A slider labelled 0.4i: the glass shatters, and the double beads part like
zippers. In sound, the double chime splits into two chimes, a short interval apart.

**Serves.** The pairs beat (B10), turned from a problem into a theorem the viewer predicts, plus
the parity bonus that links to what they already know.

**Returns.**
- *The tower, re-inked by crank angle.* The viewer learns that a still object explains the
  process's double clicks: symmetry, not luck.
- *q on the tower.* An outcome the viewer can predict from the symmetry: break the mirror and
  the beads must part.

**Colour caution.** If the ink elsewhere means direction from the pin to the pen (P18), the
tower's crank-angle ink needs its own key, so that hue means one thing per scene.

---

## 6. The rescaled frame: why a hair and a stadium stack into one honest tower (rank 6)

**One object.** One frame of the knob sweep, divided by its own size (the breathing camera T17,
or the tower's 1/(1 + R⁵)).

**Idea 1.** P70: the z⁵ arm is 0.0024 of the constant at R = 0.3 and 243 times it at R = 3, so
the real machine must grow 100,000-fold.
**Idea 2.** P12 ★: the tower stacks every radius into one object.

**Why the second follows from the first.** Shrinking a frame by a positive number leaves the
direction from the pin to the pen unchanged at every instant, so the count is untouched. That is
the only reason a 100,000-fold range can be stacked into one tower without lying. Take away the
rescale and the tower is a hair at its base and the size of a stadium at its top. Take away the
tower and the rescale is just a camera move.

**Seen and heard.** A blueprint of the size problem with a scale bar running. The camera
breathes out to keep the drawing framed, and the voice says once "shrinking never adds or
removes a loop: the needle only sees direction". The framed frames lift off one by one and stack
into the tower.

**Serves.** S2 (the count holds under smooth change), by making the definition "direction only"
do visible work.

**Returns.**
- *The needle (P14), on a rescaled frame.* The viewer sees that the needle's angle is unchanged
  by the shrink, which is the definition being used rather than merely stated.

---

## 7. Cages at two scales: a twist that can't move a root, a hair that moves it a mile (rank 7)

**One object.** The arm-race chart (P29 ★) with its green windows and amber rings.

**Idea 1.** RM-P1 ★ / RM-D2: green windows cage the roots. Twisting A's z² arm through a full
turn leaves its roots rattling inside 0.561-0.599 and 1.348-1.509, and the count at R = 1 never
leaves 2.
**Idea 2.** CS-P10 / LM-P14 / CS-K4: Wilkinson's (z − 1)...(z − 20) has no green window between
R = 0.2 and 296. A nudge of 2^−23 to one arm sends ten roots off the line, yet the count on
|z| = 30 stays 20.

**Why the second follows from the first.** If cages come only from green windows, then a chart
that is amber everywhere has no cages, so its roots must be free to fly. A huge change of angle
can't move A's roots across a wall, but a hair can scatter Wilkinson's, while the whole count on
a far circle, where the top arm wins, stays the same.

**Seen and heard.** A's chart and cage rattle, then the same chart for Wilkinson: a flat amber
roof. The voice asks: "Predict what a hair does." Roots burst into pairs, and the far circle's
counter sits on 20 unmoved.

**Serves.** S4 ("counting is digital, finding is analog"). This is an aside after the theorem.

**Returns.**
- *The arm-race chart for a new machine.* An outcome the viewer can predict from the cage idea
  before seeing it.

---

## 8. The peeled chain: where along the arms the count is decided (rank 8, weakest)

**One object.** The belt tower LM-P2 with its layers peeled apart, so that every joint is a pen
inking its own partial sum.

**Idea 1.** LM-P2: joint k draws a_0 + ... + a_k z^k.
**Idea 2.** D4 ★: an arm shorter than its joint's distance from the pin cannot change that
joint's count.

**Why the second follows from the first.** Read the joints' counts up the chain. At R = 3 they
are 0, 2, 5, because each arm beats everything before it (27 > 1, 243 > 28). At R = 1 they are
0, 2, 2: the top arm, length 1, is shorter than joint 2's distance (≥ 2), so it passes the count
on. At R = 1.45 they are 0, 2, 4 (✓). Here the top arm (6.41) is long enough to reach the pin
from joint 2 (≥ 5.31) but does not beat the rest (7.31), so it changes the count by 2, which is
not its own speed of 5. The amber "4" becomes visible as a disagreement between two inks.

**Seen and heard.** Three inks in the arms' colours, each with its own small counter by the pin.

**Serves.** S1, and the honest note of P29 ("the step to 4 sits where no arm wins").

**Returns.**
- *The knob sweep with the inks peeled.* The viewer learns that the 4 was decided by angles, not
  by any one arm, which motivates GD-P11 if the path wants it.

---

## Considered and left out

- **The tower's bead is P7's passage** (the slicing plane at 0.5751). This restates one event in
  two coats, and neither changes what the other means. It is a staple. P7 is better entered from
  the knob sweep (T15).
- **P20's lasso pulled tight with P3's star.** Both say "at huge R the chain is the top arm";
  this is D4's own proves line.
- **P13's harmonograph spiral as a still that holds the whole process.** Its per-turn thresholds
  are not root radii (FLAG), so the still misreports the process.
- **Gauss's sun far out (P61) with the two-bit clicker on a tiny circle (CS-P3).** It makes
  "20 doors = 5 × 4" tempting, but doors can join without a root, so it proves only at least
  one, and only with Gauss's gap filled.
- **LM-P1's fan with D4.** The fan shows R against 1, but A's handovers sit at 0.56-0.60 and
  1.35-1.51 because of the coefficient 3, so the fan alone predicts the wrong place.
- **e^z (P65) as one arm against the whole chain.** P65 already says it.

## Weaves across courses

### Weaves: across the viewer's own courses

Pairing: an object from this video that is secretly an object the viewer already owns from intro
ODEs, intro linear algebra or signals, so that seeing one is seeing the other. Ids are `map.md`'s.
Numbers marked ✓ are printed by `weaves/courses_checks.py`
(`uv run python plans/spirograph-fta.work/weaves/courses_checks.py`); other numbers are the map's
own ✓ or settled facts.

No spine has been chosen yet, so "serves" names the candidate spine sentences that the map's
three-sentence proof (M29) and D14 point to:

- **S1** A tiny circle loops 0 times and a huge one loops n times (the biggest arm wins).
- **S2** The count can only change when the pen crosses the pin, and that is a zero.
- **S3** So a degree-n polynomial has n zeros, counted with multiplicity.
- **S4** (optional) Your courses stood on this: the roots your ODE and matrix courses took for
  granted are these snags.

Text on screen follows `text_on_screen.md`: the matrix or equation appears as an object and is
built while the voice talks, each weave writes at most one small callback beside the new result, and
named terms ("eigenvalue", "natural frequency", "aliasing") are spoken, not carded.

Ranked. The first two are the strongest, and they share a first case (y'' + y = 0, which is
x^2 + 1). If both are used they make one segment, and Q34 returns only once (see W1).

---

## W1. The gear train is your ODE's matrix

**The one object.** The matrix S with ones just above the diagonal and A's arm list, negated, in its
bottom row (−1, 0, −3, 0, 0) (CS-P8). Read three ways at once:
(a) the toy's gear train. Row k says "the next entry is r times this one", which is how each arm
turns z times as fast as the one before (z^{k+1} = z · z^k).
(b) the first-order system for y^(5) + 3y'' + y = 0 with state (y, y', y'', y''', y''''). Row k says
"the derivative of y^(k) is y^(k+1)", and the bottom row is the ODE itself.
(c) a matrix from their linear algebra course, with eigenvalues.

**Idea 1 (video):** a root is where the arm chain closes onto the pin (P6, P27; CS-P8): at
z = −1.5094 the arms 1, 6.835, −7.835 add to 0 ✓.
**Idea 2 (courses):** Q43 / X2: guess e^{rt}, get a polynomial, take its n roots ("who promised?").
Q44 / X3: every square matrix has an eigenvalue once complex ones are allowed.

**Why the second follows from the first.** Multiply S by the column of powers (1, r, r^2, r^3, r^4).
Rows 1 to 4 just shift, for every r. That is the gear train, and it is also d/dt e^{rt} = r e^{rt}:
the column is the list of derivatives of e^{rt} at t = 0. Row 5 holds exactly when 1 + 3r^2 + r^5 = 0,
which is when the arm chain at z = r closes on the pin. So "the column is an eigenvector", "the chain
is closed" and "e^{rt} solves the ODE" are **one equation** (residuals ≤ 1.8e−14 for all five roots ✓).
The toy's n snags therefore give the ODE its n modes and give S its n eigenvalues. The other way
round: for any matrix M, det(M − λI) is a degree-n polynomial (their course), so the toy guarantees M
an eigenvalue. That answers Q44's "who promised?" with the video's own proof.

**What the viewer sees.** First 2 × 2: y'' = −y written as (y, y')' = [[0, 1], [−1, 0]](y, y'). This
matrix turns the plane a quarter turn (they know that; it sends (1, 0) to (0, −1) ✓), and its
eigenvalues are ±i ✓. On the same frame, x^2 + 1's toy at R = 1 hits the pin at crank angles ±90°,
z = ±i (Q34). Then 5 × 5: the arm bars rotate down into the bottom row (CS-T3). A glowing column of
powers slides r over the plane and locks at the five gems (CS-P8). At each lock the column's
entries are drawn as A's three arms frozen at that r, and they close: a genuine triangle at each
complex root, and P27's flat one at −1.509. Callback, written once beside the matrix: `S v = r v`
next to `p(r) = 0`.

**Serves** S4, and S3 read in their courses' language.

**Returns, and what each adds:**
- **Q34, x^2 + 1 at R = 1.** The rotation they found ±i for in linear algebra is the frictionless
  spring's own matrix, and the "missing" roots of x^2 + 1 are its eigenvalues: the same two flashes,
  now known as cos t and sin t. (If W2 has already brought Q34 back, skip this return and start at
  the 2 × 2 matrix. W2's return is the stronger one.)
- **P27, the closed arms at −1.509.** The "not a coincidence" flat triangle is now one of five
  closed triangles, one per eigenvector. Each closed chain of arms *is* a mode e^{rt}, which the
  viewer could not have read from P27 alone.
- **P6, the gems.** The points the knob found without solving are the points where a matrix
  from their course locks. Seeing the knob is seeing an eigenvalue routine (CS-X1: `np.roots` builds
  this matrix).

**Cautions.** Use only after the theorem (S3). Bridge: the viewer's own eigenvector definition,
about 30 s (CS-P8). Conventions differ: numpy calls the transpose "the companion matrix", so call
S "the ODE's matrix" on screen. Say "every square matrix has at least one eigenvalue, possibly
complex". y^(5) + 3y'' + y = 0 is unstable (real part +0.773), which is fine for this beat, but
don't let it ring as a sound. CS-D3's "so no eigenvalue routine can finish in fixed steps" leans on
Abel–Ruffini, which the video never proves: one spoken aside at most.

---

## W2. The spring on the knob

**The one object.** The toy for a spring's characteristic polynomial r^2 + 2ζr + 1 (ω_0 = 1): arms
1, 2ζR, R^2 spinning 0, 1, 2 times a lap, with the staircase strip under it and a **damping slider**
ζ. A small mass on a spring rings beside it.

**Idea 1 (video):** count = zeros inside the circle (P5, M8). Real coefficients make mirrored
pairs, so the riser is double (P34, M7, W35). An m-fold zero is m steps, because the local arm spins m
times (K6, P36).
**Idea 2 (ODE course):** m y'' + c y' + k y = 0. Complex roots give a ringing e^{−ζt}cos(ω_d t); a
repeated root needs t e^{rt}; overdamped gives two decaying exponentials. Natural frequency ω_0 is
not the ringing frequency ω_d (M24).

**Why the second follows from the first.** The pair is mirrored, so both roots share one radius.
Their product is the constant arm, 1 (Vieta for a quadratic, which they know), so |r|^2 = 1. **For
every ζ < 1 the double riser sits at R = ω_0 = 1 and does not move**, while the ringing frequency
drifts (√(1 − ζ^2) = 0.866 at ζ = 0.5 ✓; counts 0, 0, 2, 2 at R = 0.4, 0.9, 1.1, 2.5 for ζ = 0, 0.25,
0.5, 0.99 ✓). At ζ = 1 the pair meets on the circle at −1. The riser is still 2 (the cusp of P36,
the local arm spinning twice), so the counter insists on two solutions there, and the course's
"trick" second solution t e^{−t} is that insistence. For ζ > 1 the roots go real with product 1:
one inside the circle, one outside. The double riser tears into two single risers placed around
1 (ζ = 1.25: radii 0.5 and 2, counts 0, 1, 1, 2 ✓). The double jump the brief treated as a nuisance
becomes a fact about springs: a ringing mode is two counter-spinning arrows,
cos = (e^{iθ} + e^{−iθ})/2, so it costs two steps.

**What the viewer sees.** The damping slider moves. The middle arm grows from nothing. The mass's
ringing slows and dies faster, yet the double riser on the staircase stays nailed at 1 (predict
first: "more friction, where does the step go?"). At critical damping the curve touches the pin with
a cusp, and the riser is still two high. Then the riser splits and the halves slide apart as a
mirrored pair around 1 on a log scale. Callback, written once: `r^2 + 2ζr + 1 = 0 ⇒ |r|^2 = 1`. Case
(the same stage, a new question): two coupled springs (r^2 + 0.2r + 1)(r^2 + 0.4r + 4) climb 0, 2, 4
at R = 0.5, 1.5, 3 ✓, with double risers at ω_0 = 1 and 2: the knob reads off the instrument's
natural frequencies.

**Serves** S2 and S3 (with multiplicity), and S4.

**Returns, and what each adds:**
- **Q34, x^2 + 1.** At ζ = 0 the toy *is* x^2 + 1's circle of radius R^2 round 1. The polynomial
  "with no roots" is the first ODE they ever solved, y'' + y = 0, and its two pin touches at ±i are
  the cos t and sin t they wrote down. The "where did they go?" question gets a physical answer.
- **P34, the double snag.** The double jump now has a meaning (one real ringing mode is two
  complex arrows), and a dial the viewer controls can break it. The outcome, that the riser stays put
  through the whole ringing range and then splits, is one they could not predict.
- **K6 / P36, the cusp.** Multiplicity 2 turns out to be t e^{rt}. The count's "a double zero is
  worth two" and the course's "a repeated root needs a second solution" are the same fact.

**Cautions.** The roots come from the quadratic formula, so this can run as a test case *before*
the theorem without the M8 trap. Pick a stable polynomial: A is not one. H31 and E36 (modes as a
final chord) belong to the across-senses weaver. If both W1 and W2 are used, W2 comes first and
W1 opens on the same spring's 2 × 2 matrix.

---

## W3. The determinant that makes the staircase climb

**The one object.** The slow-motion passage through the pin (P7), with a small lattice square
carried by the machine from the input plane to the pen plane, and the machine's local 2 × 2
matrix beside it (LM-P12, LM-M4).

**Idea 1 (video):** each simple zero adds exactly +1, never −1, and the staircase only climbs (P7,
W33, Q28).
**Idea 2 (linear algebra):** multiplying by a + bi is the matrix [[a, −b], [b, a]], a rotation and
scaling with det = a^2 + b^2 ≥ 0. A negative determinant means a mirror.

**Why the second follows from the first.** Near a root z_0 the machine multiplies the hand's small
move by one complex number c = p'(z_0). That comes from the binomial expansion
(z_0 + h)^k ≈ z_0^k + k z_0^{k−1} h, which they have. So locally the machine is that matrix, with
det |c|^2 > 0. It cannot mirror, so the anticlockwise little circle round z_0 comes out as an
anticlockwise little loop round the pin: +1. The sign of each jump is the sign of a determinant.
The breaker shows the converse. Conjugation is the mirror [[1, 0], [0, −1]], and in z^2 + 2·conj(z)^3
(M38, settled) the mirror part wins at its five zeros on |z| = 0.5, where det = |2z|^2 − |6z̄^2|^2 =
−1.25 ✓. Each zero counts −1, and the count falls 2 → −3 ✓.

**What the viewer sees.** The filament at R = 0.5751 (P7), with a small square riding through it.
Beside it the matrix [[0.434, −3.517], [3.517, 0.434]] at the zero −0.018 + 0.5748i, det 12.56 ✓. The
square arrives turned and stretched, never flipped. Then the breaker: the square arrives mirrored
(an arrowhead on it flips), and the counter steps down by five. Callback, written: the 2 × 2 matrix
and `det = a^2 + b^2`.

**Serves** S2 (and why the jumps add up to n rather than cancelling, S3).

**Returns, and what each adds:**
- **P7, the passage.** "+1, never −1" stops being an observation and becomes a determinant the
  viewer can compute.
- **M38's conj breaker.** From the matrix alone the viewer can predict −1 per zero *before* the
  counter moves. The one thing that breaks the climb is a mirror, and a mirror is det < 0.

**Cautions.** At a multiple zero, p' = 0 and det = 0, so the matrix argument is silent. There K6
(the local arm z^m, still forward) carries it. Cusps away from roots are also det = 0 (LM-W7), which
fits the "curls are not loops" point of P39.

---

## W4. Degree is bandwidth: the aliased count

**The one object.** A's drawing at R = 3 seen through N dots a lap (CS-P1), with its blueprint
Σ a_k R^k e^{ikt} (M1) shown as bars at harmonics 0, 2 and 5 (P30).

**Idea 1 (video):** p on a circle is a finite one-sided Fourier series whose top harmonic is n (M1).
On a huge circle the top arm leads, so the count is n (D4, P27). A polynomial's count is never
negative (W33, Q28).
**Idea 2 (signals):** sampling N times a period folds harmonic k onto k − N (aliasing, the wagon
wheel). The Nyquist rate is twice the bandwidth.

**Why the second follows from the first.** The polynomial's spectrum stops at harmonic n, so the
degree *is* the bandwidth. More than 2n samples a lap pin the curve down, and A's count from dots is
right from N = 11 ✓. With fewer, harmonic 5 masquerades as 5 − N, and because the z^5 arm dominates at
R = 3, the dot count *is* that alias: 1, 0, −1, −2, −3, −4 for N = 4 to 9 ✓ (CS-M3). A forward-only
machine "loops four times backwards", the one thing the theorem forbids, and only by being sampled.

**What the viewer sees.** CS-P1. N steps down, the chord polygon cuts corners while the count
holds, then flickers at N = 10, then winds visibly backwards while every arm still turns forwards.
The harmonic-5 bar slides off the end of a folded axis and lands at −4. Written once: `N > 2n`, and
`5 − 9 = −4` under the backward polygon.

**Serves** S1: on a huge circle the count is the frequency of the fastest arm, and the miscount
proves it.

**Returns, and what each adds:**
- **P69, the shop toy's backward arm.** A backward arm turns out to be what a forward arm looks
  like when it is sampled too slowly. "Forward-only" now means "one-sided spectrum", which says
  exactly what the shop toy lacks.
- **W33, the count only climbs.** A negative count from a polynomial becomes a diagnosis
  (undersampled), not a paradox. The viewer leaves able to spot the error.

**Cautions.** 2n + 1 samples is enough only far from roots. Near one, a certified count needs far
more (3,778 at R = 0.574, CS-D4). Bridge: the wagon wheel (CS-P2), about 10 s. CS-K2 (hearing the
alias) belongs to the across-senses weaver.

---

## W5. The last riser rules the repeat

**The one object.** W1's matrix S run as a repeated rule, x_{k+5} = −3x_{k+2} − x_k (CS-Q10, CS-P9),
beside A's staircase.

**Idea 1 (video):** A's staircase has risers at 0.575, 1.415 and 1.509 (P5, settled), and the count
at R = 1 is 2.
**Idea 2 (ODE course):** in the long run the fastest-growing e^{rt} dominates. In discrete form, r^k
(and the power method, if their linear algebra reached it).

**Why the second follows from the first.** With W1's eigenvectors, x_k = Σ c_j r_j^k, one term per
root. So the repeat is ruled by the largest |r|, which is the knob's **last** riser: the ratio of
successive terms tends to −1.50941 ✓ (CS-D5). The count at R = 1 says how many of the five modes die
(2 ✓) and how many grow (3), read off the knob without solving. With x^2 + 1 the repeat 1, 0, −1, 0, 1
never settles ✓ (CS-C3), because its two roots tie on one circle, the same tie that made its riser
double.

**What the viewer sees.** Bars x_k growing and flipping sign. A ratio trace wobbles with a
period of about 3 steps (the 1.415 pair) and settles on a dashed line drawn level with the
staircase's last riser. The R = 1 line on the staircase lights up as the border between dying and
growing. Callback: `x_k ≈ c r^k` beside `e^{rt}`.

**Serves** S4.

**Returns, and what each adds:**
- **P5, the staircase at R = 1.** R = 1 gains a meaning (die versus grow) and makes a prediction
  about a rule they can run on a calculator.
- **The last riser at 1.509.** The last root the knob meets is the one that runs the long-term
  behaviour.
- (Optional) **x^2 + 1's tie.** A tie on one circle means no winner. Drop this if Q34 has already
  come back in W1 or W2, since a third return restates.

**Cautions.** It needs W1 first. Convergence is slow (about 240 steps for six digits, ratio
0.938 a step, CS-M5), so show it sped up. The leash threshold also being 1.5094 (CS-K3) is
special to A, so don't claim it in general.

---

## W6. Stability is lost through a pure tone

**The one object.** The curve p(iω) for the characteristic polynomial (s + 1)^3 + K of
y''' + 3y'' + 3y' + (1 + K)y = 0, with gain K on a slider (P76, X6, Q45).

**Idea 1 (video):** the count changes only when the curve passes the pin (M3). It makes no
difference who moves, the circle or the roots (RM-D1, K10).
**Idea 2 (ODE course):** all solutions decay when every root has negative real part. A root on
the imaginary axis is an undamped pure oscillation e^{iωt}.

**Why the second follows from the first.** A root crossing the imaginary axis is the curve passing
through the pin at that ω. So the ODE cannot go from all-decaying to growing except through a K at
which it rings forever at one pitch: K = 8, ω = √3 ✓, since (1 + i√3)^3 = −8. K = 4 gives about 3
anticlockwise quarter turns, and all modes decay ✓. K = 10 gives −1, with roots 0.077 ± 1.866i ✓.

**What the viewer sees.** The curve walked up the axis while K rises. At K = 8 it passes the pin
at ω = √3, and a small oscillator beside it holds a steady ring. Past 8 the ring grows. Written
once: `(s + 1)^3 + 8 = 0 at s = i√3`.

**Serves** S2, in the ODE's costume.

**Return:** **the flash at a touch (P6, P7).** The flash now means "rings forever at this pitch", a
new sense for the video's central event.

**Cautions, and why it ranks low.** The vehicle breaks here. On a line the arms do not spin: arm
k points along i^k and only grows. Say so (B). The quarter-turn counting rule for stability is
stated, not derived. The Nyquist version (P75, X4) is the person's EE route, not the viewer's.

---

## W7. The notched crank (for the person or a coda)

**The one object.** The N × N cyclic shift P ("turn the crank one notch") put into the machine:
C = Σ a_k R^k P^k, a circulant matrix.

**Idea 1 (video):** CS-P1's N dots, which are the pen at N evenly spaced crank angles (M1).
**Idea 2 (linear algebra and signals):** eigenvalues and matrix powers. The eigenvectors of P are the
Fourier vectors (CS-X7, X3's circulant).

**Why the second follows from the first.** P^N = I, so its eigenvalues satisfy λ^N = 1: the N
notches on the unit circle ✓. p(P) shares P's eigenvectors, so its eigenvalues are p at R times each
notch, which are **exactly the N dots** ✓. det C is the product of the dots' distances to the pin ✓,
so C is singular exactly when a dot lands on the pin. And P^9 = I forces P^5 = P^{−4} ✓: with nine
notches the matrix cannot tell a forward gear of 5 from a backward gear of 4. Aliasing (W4) is a
matrix identity.

**What the viewer sees.** A 9 × 9 grid filling with diagonal stripes in the arm colours. Its nine
eigenvalues drop as dots onto the dotted spirograph. The P^5 and P^{−4} grids appear side by side,
identical. Written: `P^9 = I`, `P^5 = P^{−4}`.

**Return:** **CS-P1's dots.** The dots are eigenvalues, and the miscount is P^N = I.

**Cautions.** The bridge is heavy (a polynomial of a matrix, a shift matrix). It is worth it only if
both W1 and W4 are in the video, and otherwise it belongs to the person's coda.

---

## W8. The needle's average frequency is the count (coda)

**The one object.** The needle's direction u(t) = p/|p| (P14), taken as a signal with a spectrum.

**Idea 1 (video):** the count is the needle's full turns (M2, P14).
**Idea 2 (signals):** Fourier series and Parseval: the power of a periodic signal spread over its
harmonics.

**Why the second follows from the first.** u = e^{iθ(t)} and u' = iθ'u, so u' has coefficients
ik·û_k, and Parseval gives the lap average of θ'/2π = Σ k|û_k|^2 (M22). The left side is the count.
So the needle's spectrum spreads over many harmonics (its biggest bar holds only 79% of the power
at R = 1.2 ✓), yet always balances on a whole number: 0, 2, 2, 5 at R = 0.3, 0.8, 1.2, 3, to six
digits ✓. The pen's own spectrum (P30) does not do this: its centroid is 1.65 where the count is 2
(M34).

**What the viewer sees.** Spectrum bars under the needle, with a fulcrum at their balance point
that sits on an integer and jumps only at the roots.

**Return:** **P30's spectrum bars.** The pen's bars don't count, but the needle's do. This shows
why the pin's ear has to hear direction only (H3), which the viewer could not have guessed from
the bars.

**Cautions.** This is the exact statement under the across-senses weaver's bugle, and the right
place for it is a coda or the person's notes, not the main path.

---

## Considered and left out

- **D14 / E2 "your courses re-floored", said alone.** That is a staple (pointing at the courses).
  It becomes real only inside W1 and W2, where the same object does both jobs.
- **z = e^s, one exponent twice (P77, LM-D1, X12).** "Its speed is its slope" (P29) follows from
  arm k = a_k e^{k(ln R + it)}, but that is an identity, not a consequence, and the arm race does not
  weaken without it. Use it as W5's one-sentence bridge (R = e^σ is a growth rate), not as a weave.
- **P13, the constant-Q harmonograph.** Its input really is the ODE spiral e^{rt}, but its per-turn
  counts are not root radii (the map's FLAG), so a weave built on it would mislead.
- **FIR notch (P78, X8).** Pen-to-pin distance at R = 1 is |H|, so the notch is a root on the
  circle. That is the same fact restated, and its value is being *heard*, which is the across-senses
  weaver's job.
- **Eigenvalue braiding (RM-X3).** 2swap's *Quintic* owns that motion, so it would be a staple
  callback, not a weave.
- **Nyquist K/(s + 1)^3 (P75, X4), Jensen as Bode (P74).** These are the person's EE courses, not the
  viewer's. W6 takes the viewer's ODE version of the same event.
- **"No eigenvalue routine is finite" (CS-D3).** It needs Abel–Ruffini, which the video doesn't
  build, so it would be used before it is introduced.
