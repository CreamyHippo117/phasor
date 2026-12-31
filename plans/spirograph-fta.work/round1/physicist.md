# Round 1, physicist / machinist lens

Lens: **what machine does this?** The spirograph stays the vehicle. The question this lens keeps
asking is: if I had to build the thing on a workbench, what would the gears, rods, rope and
knob be, and what does each part prove? All numbers were checked with NumPy (scripts in the
scratchpad: `phys.py`, `phys2.py`, `phys3.py`). The values are listed at the end.

Running example throughout: **p(z) = z^5 + 3z^2 + 1** (from the brief). As a machine it has
only **three arms**: a fixed offset of length 1 (the constant does not spin), an arm of length
3R^2 geared to turn 2 times per crank turn, and an arm of length R^5 geared 5:1.

---

## 1. Opening questions (12)

1. **"Here is a machine with a crank, a knob and a pen. Turn the knob up. Will the pen ever hit
   the pin?"** (Let the viewer bet yes or no before anything is explained.)
2. **"A child's spirograph has only gears and a pen. Can it solve an equation?"** The cold
   open shows a real ring and wheel drawing, and then the same drawing labelled with a polynomial.
3. **"Venus draws a five-petalled rose in our sky every eight years. Why five, and why does
   it never leave the Sun?"** The answer turns out to be the same rule as the machine's.
4. **"Stand on the pin and keep your eyes on the pen. How many times do you spin round?"**
   This is the tethered-toy-plane pilot's question, and it is the winding number before it
   has a name.
5. **"x^2 + 1 = 0 has no answer on the number line. Build its machine and turn the knob:
   where does the pen hit the pin?"** (At 90° and 270° on the circle R = 1, which is ±i.)
6. **"If I tie a rope from the pin to the pen, like a tetherball, how tangled is it after one
   crank turn?"**
7. **"The constant arm never moves, and the z^5 arm spins five times as fast. Which one is
   in charge?"** The viewer predicts that it depends on the knob, and is then asked where it
   changes.
8. **"Every degree-5 polynomial machine starts untangled and ends wrapped five times. How
   can the rope get from 0 wraps to 5?"** (Only by slipping over the top of the pole, that
   is, through the pin.)
9. **"Could you build a machine that finds roots by feel: turn the knob until the pen
   kisses the pin, then read the answer off the dials?"**
10. **"A fairground teacup on a turntable on a turntable: how many times does the rider
    face the centre of the park?"**
11. **"Why can't the toy in the shop do this? What is wrong with its gears?"** This one
    shows the machine first and the toy afterwards, as the breakdown.
12. **"Ptolemy put circles on circles to draw Mars's loops. Was he secretly computing
    polynomials?"**

---

## 2. Destinations (8): what the viewer can explain or feel at the end

1. **Every polynomial machine must hit the pin.** At the bottom of the knob it winds 0 times
   and at the top it winds n times. The winding can only change when the pen passes through
   the pin, and that passage is a root. This is the fundamental theorem of algebra, as a
   statement about a machine.
2. **The rope can only unwrap through the pole.** The winding count moves continuously with
   the knob, except that it cannot move at all: it is a whole number, so it can only jump,
   and a jump needs the pen to cross the pin. (This is continuity, felt and not stated.)
3. **The longest arm wins** (the dog-on-a-leash rule). If one arm is longer than all the
   others put together, the pen winds exactly as that arm does. That rule gives 0 at small R
   and n at large R. The viewer can apply it to a planet, a teacup or a polynomial.
4. **The count is exactly the number of roots inside the circle, not just a count that
   changes at roots.** Write p(z) = (z − r_1)…(z − r_5). Each factor is a rope from a pole
   r_k to the point z. Multiplying adds angles, so the pen's total turning is the sum of the
   ropes' turnings. A rope whose pole is inside the circle turns once and one whose pole is
   outside turns 0 times. (This is the argument principle with no integral, built from
   "multiplying adds angles", which is on the viewer's list.)
5. **Roots can be read off the machine.** The knob gives the modulus and the crank angle at
   the kiss gives the argument. For our example the readings are 0.575 at 91.8° (and 268.2°),
   1.415 at 56.9° (and 303.1°), and 1.509 at 180°.
6. **Mirror machines kiss in pairs.** Real coefficients make every arm start at 0° or 180°,
   so the drawing is symmetric top to bottom, and the pen hits the pin at two mirror moments
   at once (a jump of 2). It hits singly only on the real axis. This is the physical reason
   for the double jump in the brief: 0, 2, 4, 5.
7. **On a log ruler, root sizes can be guessed by eye.** Plot each arm's log-length against
   log R. Each arm gives a straight line whose slope is its gear ratio. The corners of the
   top envelope guess the root moduli, and the slope jump at each corner tells how many
   roots sit there. (This is the Newton polygon, as a machinist's rule of thumb.)
8. **Feeling: the sky already runs this machine.** Earth and Venus are a two-arm machine
   whose winding obeys the longest-arm rule. A planet with a longer arm than Earth's winds at
   its own rate, and Venus, with a shorter arm, is dragged around by the Sun.

---

## 3. Central pictures (12)

For each: **frame** (how it fills the stage), **motion** (what moves), **proves**.

### P1. The polynomial machine on the bench (the main stage)
- **Frame:** top-down view, full frame on black. A brass gear train sits at the left (a drive
  gear plus 2:1 and 5:1 followers). The chain of three arms reaches into the middle, a pen
  at its tip, a pin at the centre of the paper, and the trace glows in the prism spectrum
  along the curve. A single knob labelled R sits on the bench edge.
- **Motion:** the crank turns once and the pen draws p(Re^{it}). Then the knob turns slowly:
  the arms telescope, and the drawing breathes from a little curl near the offset to a
  five-lobed flower round the pin.
- **Proves:** p on a circle is just arms tip to tail, with arm k turning k times per lap
  (built from "z^k turns k times as fast", which the viewer knows). Every later picture is a
  zoom or a costume of this one.

### P2. Tetherball rope on the pin
- **Frame:** a close-up of the pin as a short pole, with a rope from the pole to the pen.
  The drawing stays faint behind it.
- **Motion:** each crank turn wraps the rope. As the knob turns up, the wraps build up from
  0 to 5. At a root the pen passes exactly over the pole, the rope flips over the top, and
  the count steps.
- **Proves:** the winding number defined physically, as wraps of a rope. It can change only
  if the pen goes over the pole, so changes happen only at roots.

### P3. Dog on a leash round a lamppost
- **Frame:** a park at night seen from above, the lamppost as the pin, a man walking a big
  loop (the longest arm's tip), and a dog on a leash (the rest of the arms) running in
  circles round him.
- **Motion:** the man circles the post 5 times and the dog darts about. The leash shown is
  shorter than the man's distance to the post, so the dog circles the post 5 times as well.
  Then the leash grows (the knob goes down) until the dog can reach the post.
- **Proves:** the longest-arm rule. Worked numbers: the z^5 arm beats the other two together
  (R^5 > 3R^2 + 1) for R > 1.509, so the count is 5 there. The constant beats the rest
  (1 > 3R^2 + R^5) for R < 0.561, so the count is 0. Surprise: at 1.509 the bound is exact,
  because all three arms line up along the negative axis and the dog touches the post. That
  moment is the real root at −1.509.

### P4. The sky as a two-arm machine (a breathtaking segment)
- **Frame:** Earth at the centre as the pin, the Sun and a planet on their arms, and the
  planet's path traced against stars. The view moves between the heliocentric picture (two
  arms) and the geocentric picture (pen trace).
- **Motion:** 8 years of Venus is a five-petalled rose. 79 years of Mars is a dense loop
  wreath.
- **Proves:** winding versus curls. Venus's arm (0.723) is shorter than Earth's (1), so
  Venus winds round Earth **8** times in 8 years, the same as the Sun, and never strays more
  than **46°** from it. Mars's arm (1.524) is longer, so Mars winds **42** times in 79 years
  at its own rate. The little retrograde loops (curls) are not windings: Venus makes 5 curls
  (13 − 8) and Mars 37 (79 − 42). This guards against the main misconception: **only loops
  round the pin count**, not every curl in the drawing.

### P5. The toy in the shop (where the look breaks)
- **Frame:** a real spirograph ring and wheel, photographed-flat style, next to the
  idealised machine.
- **Motion, part A (inside the ring):** ring 96 teeth, wheel 84 teeth, try the holes one by
  one. Holes inside 12 units of the wheel's centre give a winding of **7**. The hole at 12
  draws through the ring's centre, and holes beyond it give **−1**. The count can go
  *negative*, because a wheel rolling inside a ring spins backwards (a z̄ arm, not a z^k arm).
- **Motion, part B (outside the ring):** wheel 24 rolling outside ring 144. The pen traces
  exactly **168z − d z^7** on the unit circle, a genuine polynomial in which every arm spins
  forward. But the pen hole is at most d ≈ 24, far short of 168, so the toy always draws
  winding 1. **The shop toy is a polynomial machine stuck at small R: its gears are too
  small to ever find the other six roots.** (Checked: the winding becomes 7 only when
  d > 168.)
- **Proves:** why the look is idealised. The real knob is the pen hole, not R. Inside the
  ring the arms run backwards and the count can drop, and outside they run forwards but
  cannot grow. The fundamental theorem needs arms that all spin forward *and* can grow
  without limit: the idealised machine.

### P6. Constant-Q harmonograph: the knob becomes time
- **Frame:** a damped pendulum drawing machine whose single continuous spiral drawing
  fills the frame.
- **Motion:** feed z = 3e^{(−γ+i)t}, a decaying spiral, so R shrinks from 3 to 0.3 over 60
  turns. Then z^k = 3^k e^{k(−γ+i)t}: arm k spins at k times the rate *and* decays at k
  times the rate. That is a pendulum with the same quality factor Q at every speed. The
  drawing's loops-round-the-pin per turn read **5, 5, …, 4, 2, …, 2, 0, 0** as it decays.
- **Proves:** sweeping the knob in one stroke. It also calls back the viewer's ODE course:
  e^{rt} with complex r = −γ + i is the decaying spiral they already know.

### P7. The polar root-finder (turn until it kisses)
- **Frame:** the machine with two big dials, R on the knob and θ on the crank, and a
  contact buzzer on the pin.
- **Motion:** the knob creeps up while the crank spins. The buzzer sounds at R = 0.575
  with the crank at 91.8° and 268.2° (a mirror pair), at 1.415 (56.9° and 303.1°), and at
  1.509 (180°). Five pins drop onto the plane where the buzzer sounded.
- **Proves:** a root is literally "the pen on the pin", and its polar coordinates are dial
  readings. Existence becomes finding.

### P8. The product machine: five tetherball poles
- **Frame:** the input plane, not the output. The five roots appear as five poles, z walks
  the circle |z| = R, and a rope runs from every pole to z.
- **Motion:** z walks once round the circle. The ropes from poles inside the circle each
  turn once, and the ropes from poles outside swing back and forth and return unturned.
  Beside it, the output pen's turning is the sum of the ropes' turnings (multiplying adds
  angles).
- **Proves:** destination 4, that the count *equals* the number of roots inside. It is the
  argument principle with only "multiplying adds angles".

### P9. The log-rack (slide-rule knob)
- **Frame:** a graph that is also a mechanism. The horizontal axis is log R (the knob's
  travel) and the vertical axis is the log of each arm's length. Each arm is a straight rack
  with slope 0, 2 and 5 (its gear ratio!), and a pinion on the knob drives all three.
- **Motion:** the knob slides right and the top line is highlighted. Its corners fall at
  R = 3^{−1/2} = **0.577** (slope jumps by 2, giving 2 roots; true value 0.575) and at
  R = 3^{1/3} = **1.442** (slope jumps by 3, giving 3 roots; true values 1.415 and 1.509).
- **Proves:** which arm is in charge at each R, and how a machinist would design the knob
  (log-length k·log R + log|a_k| is linear, so racks geared k:1 do it). It also gives a free
  estimate of root sizes. It ties P1 to P3.

### P10. Teacup ride (stacked rotations, the silly costume)
- **Frame:** a fairground at night from a drone. A big turntable carries small turntables,
  which carry spinning cups, with a light on a rider's hat. The light's trail is the pen
  trace, and the park's centre lamp is the pin.
- **Motion:** at small speeds the hat light wobbles near its start (winding 0). Then the
  operator lengthens the arms (the knob), and the rider ends up circling the lamp 5 times
  per ride.
- **Proves:** a chain of arms adds tip to tail, and only the windings round the lamp count,
  not the rider's dizzy spins (the curls). Fun first.

### P11. Stand on the pin and spin (the pilot's view)
- **Frame:** first person from the pin, looking at the pen, with the world rotating round
  the viewer. A tethered toy plane on a string is the pen.
- **Motion:** the pilot turns to keep facing the plane. A counter ticks once for each full
  turn of the pilot.
- **Proves:** the winding number as "how many times you turn to keep watching". It is the
  plainest definition, built before the name.

### P12. Building it for real: the size problem
- **Frame:** a blueprint on black, with the arm lengths drawn to scale at R = 0.3 and at
  R = 3 side by side.
- **Motion:** at R = 0.3 the z^5 arm is 0.0024 of the offset, the width of a hair. At R = 3
  it is 243 times the offset. Over the knob's travel the arm must grow **100,000-fold**. The
  machinist's fix: rescale the whole drawing at each R (divide every arm by the longest),
  because shrinking a drawing never changes how many times it winds round the pin.
- **Proves:** scale invariance of winding, the honest reason the idealised machine is
  allowed to stay on one sheet of paper, and a moment of fun ("a microscope at one end of
  the knob and a stadium at the other").

---

## 4. Ways of seeing each insight (by insight)

- **Winding number:** rope wraps on a pole (P2); the pilot's turns (P11); ticks of a counter
  as the pen crosses a ray from the pin (count the up-crossings minus the down-crossings);
  rope tangle after a tetherball game.
- **Count can change only at a root:** a rope can only unwrap by passing over the top of the
  pole; a gear count can only click, not slide (it is a whole number); a buzzer that must
  sound between two different readings.
- **Longest arm wins:** dog and lamppost (P3); inner versus outer planets (P4); the teacup
  rider and the lamp; the log-rack top line (P9).
- **Count equals roots inside:** five ropes to five poles (P8); a chain of factor arms,
  where the pen's angle is the sum of the factor angles; "each pin you enclose costs one
  turn".
- **Roots exist:** the knob's full travel goes from 0 wraps to n wraps, so the rope must
  pass over the pole at least n times (P2 and P7).
- **Why the arms are the right picture at all:** gear ratios 0:2:5 equal the exponents;
  arm lengths are |a_k|R^k; arm phase is the angle of a_k. Coefficients are the machine's
  settings.

---

## 5. The math (named results, worked numbers, results the viewer knows)

- **Already known:** tip-to-tail addition; multiplying rotates and scales, so angles add;
  z^k turns k times as fast; e^{rt} with complex r is a spiral (ODEs); x^2 + 1 has no real
  roots.
- **Built here, then named:** *winding number* (rope wraps, then the name); *the dog-on-a-
  leash rule* (folk name; Rouché's theorem in disguise, which is the person's background and
  not the viewer's; name Rouché at most in one line); *the fundamental theorem of algebra*
  (named at the end of the knob sweep); optionally *the argument principle* (P8, named as
  "what engineers call ..." only if the Nyquist link is used).
- **The equations on screen (few):**
  1. p(Re^{it}) = a_0 + a_2 R^2 e^{2it} + a_5 R^5 e^{5it}, each term coloured as its arm.
  2. The leash inequality, with the numbers: R^5 > 3R^2 + 1 ⇔ R > 1.509; 1 > 3R^2 + R^5 ⇔
     R < 0.561.
  3. p(z) = (z − r_1)⋯(z − r_5), and turning of p = Σ turning of (z − r_k) (P8).
  4. Optional: log(arm k) = log|a_k| + k·log R (P9).
- **Worked numbers (all checked):**
  - z^5 + 3z^2 + 1 winds 0, 0, 2, 2, 4, 5 at R = 0.3, 0.5, 0.6, 1.2, 1.45, 3.
  - Root moduli: 0.575 (×2, at 91.8° and 268.2°), 1.415 (×2, at 56.9° and 303.1°), 1.509
    (at 180°).
  - Leash thresholds 0.561 and 1.509 (the latter exact because of the real root at −1.509).
  - Log-rack corners 0.577 and 1.442.
  - Complex-coefficient cubic with single jumps: roots 0.5, 0.2 + i, −1.5 + 0.5i (moduli
    0.5, 1.02, 1.58); coefficients 1, 0.8 − 1.5i, −1.45 − 0.65i, 0.4 + 0.7i. It winds 0,
    1, 2, 3 at R = 0.3, 0.7, 1.2, 2.
  - Planets: Venus winds round Earth 8 times in 8 years (13 orbits, 5 curls, max 46° from
    the Sun). Mars winds 42 times in 79 years (37 curls). Jupiter winds 7 times in 83 years
    (76 curls).
  - Toy: inside the ring, 96/84, the winding is 7 for holes at d < 12 and −1 for d > 12.
    96/64 gives 2, then −1, across d = 32. Outside the ring, 144 + 24, the trace is
    168z − d z^7, with winding 1 for d < 168 and 7 for d > 168.
  - Harmonograph: R from 3 to 0.3 over 60 turns, arm k decaying by a factor 0.962^k per
    turn; loops per turn 5, then 4, then 2, then 0.
  - Machine span: the z^5 arm grows 3^5 / 0.3^5 = 100,000-fold over the knob's travel.

---

## 6. Cases to test it on (10)

1. **z^2 + 1** (the viewer's own rootless polynomial): arms 1 and R^2. It winds 0 until
   R = 1 and 2 after, kissing the pin at 90° and 270°, which is ±i. Best first case.
2. **z^5 + 3z^2 + 1** (main): three arms, with jumps 2, 2, 1.
3. **z^n − 1**: all n roots on R = 1, so the pen hits the pin n times in a single lap, and
   the count jumps from 0 to n at once. It looks like a star snapping shut.
4. **Complex cubic** (above): single clean jumps 0, 1, 2, 3, the tidy version.
5. **(z − 1)^2**, a repeated root: the curve passes through the pin once and the count
   jumps by 2. The pen touches the pin with a cusp, the toy's way of saying "double".
6. **Degree 1, az + b**: a single arm, a circle. It encloses the pin exactly when R > |b/a|.
   It is the smallest machine, and lets the viewer check the rule by eye.
7. **A constant**: no spinning arms, never loops, no roots. The "degree 0 machine" is a
   lone fixed offset.
8. **A backward arm, z + 2z̄^2 (the spirograph-inside-the-ring)**: the count can be
   negative. The rule "count = roots" needs forward arms (P5).
9. **e^z, the infinite machine**: infinitely many gears and no last arm to win at large R.
   It winds 0 on every circle and has no zeros. "The proof needs a last gear."
10. **A high-degree random machine** (degree 30 with random coefficients): count from 0 to
    30, each kiss a buzz. The roots crowd near the unit circle (a hand-off to the
    probabilist's lens).

---

## 7. Connections (8)

1. **Ptolemy's epicycles.** The two-arm sky (P4) is a deferent and an epicycle, so his
   circles-on-circles were trig polynomials.
2. **Kelvin's tide-predicting machine** (1870s): pulleys on cranks at the tidal
   frequencies summing cosines. It is a Fourier machine built of the same parts. *(Year and
   number of components to verify: archivist.)*
3. **A Bell Labs "Isograph" (c. 1937)**: as remembered, a mechanical root-finder that summed
   crank arms of lengths |a_k|R^k at gear ratios 1…n and watched for the curve to pass the
   origin. This would be exactly P1, built. *(Unverified from memory: the archivist must
   confirm the name, date, degree and mechanism before any of it is claimed.)*
4. **Torres Quevedo's algebraic machine** (c. 1900), which solved polynomial equations with
   logarithmic spindles. It would be a cousin of the log-rack P9. *(To verify.)*
5. **Fourier series and harmonics**: arm k is the k-th harmonic, so a polynomial on a circle
   is a finite Fourier series with only positive frequencies (the duality hunter's link).
6. **Nyquist stability criterion** (EE, the person's background): count how many times a
   plot loops round −1 to learn how many unstable roots a feedback loop has. For the
   viewer: the roots of an ODE's characteristic polynomial decide whether e^{rt} grows, and
   this machine counts them in a region. One line at most.
7. **Kempe's universality theorem**: linkages can trace any algebraic curve, which grounds
   "a machine that computes p(z)".
8. **Harmonographs and oscilloscope art**: real pendulum drawing machines; damping as a knob
   (P6).

---

## 8. Things that can be heard (7)

1. **The rope's ratchet:** a click on the pin each time the rope completes a wrap, so clicks
   per crank turn equal the winding. When a root passes, the rhythm changes (2 clicks per
   lap becomes 4).
2. **The buzzer at a kiss:** a bright contact tone when the pen touches the pin, the sound
   of a root. Mirror pairs give two buzzes per lap.
3. **Each arm as a harmonic:** arm k sounds at k·f0 (for example 110 Hz for the z arm,
   220 Hz for z^2, 550 Hz for z^5), loudness ∝ |a_k|R^k. Turning the knob up is a
   brightness sweep. At small R it is near silence (the constant arm is a DC offset, which
   cannot be heard) and at large R the 5th harmonic dominates. The longest arm is the
   loudest voice.
4. **Up- and down-crossing ticks:** a high tick when the pen crosses the ray from the pin
   going anticlockwise and a low tick going clockwise. The net count is the winding, and
   the curls make high-low pairs that cancel by ear.
5. **Oscilloscope stereo:** the pen's x and y fed to left and right, so an XY-mode scope
   draws the flower. "You can hear the polynomial."
6. **Gear whine:** the pitch of each gear ∝ its ratio, making a chord of 2 and 5 under the
   crank.
7. **Planet chord:** Venus 13 to Earth 8 (close to 8:5, a minor sixth), and the pentagram
   as a ratio you can hear.

---

## 9. Transitions (8; no hard cuts)

1. **Toy to machine:** the real ring and wheel (P5) dissolve; the wheel's gear teeth
   detach into the gear train, and the pen hole slides out along a telescoping rod (the
   idealised arm).
2. **Machine to rope:** the camera dives into the pin, the pin rises into a pole, and the
   pen's trace becomes a rope (P1 to P2).
3. **Machine to sky:** the pin becomes Earth, the arms become orbits, and the paper becomes
   the starfield (P1 to P4). Coming back, the Venus rose shrinks onto the paper as a
   two-arm drawing.
4. **Knob to graph:** the knob's travel unrolls into the horizontal axis of the log-rack
   and the arms' lengths become lines (P1 to P9).
5. **Output to input:** when the buzzer sounds, a pin drops onto the *input* plane at the
   reading. After five buzzes the camera swings to the input plane with its five poles, and
   ropes grow from them (P7 to P8).
6. **Harmonograph to machine:** the spiral drawing's turns are sliced into rings, one ring
   per knob setting (P6 to P1).
7. **Dog to arms:** the man's path becomes the z^5 arm's circle, and the leash becomes the
   other arms folded up (P3 to P1).
8. **Blueprint zoom:** the stadium-sized z^5 arm at R = 3 is rescaled down to the sheet as
   the camera pulls back (P12 to P1), showing that scaling does not change the count.

---

## 10. Endings (6)

1. **Five pins, five ropes:** the machine's final drawing at R = 3, the five poles visible
   through it, each rope wrapped once. Ledger: 0 → 2 → 4 → 5, and "every degree-n machine
   kisses the pin n times."
2. **The product machine rebuilt:** the three-arm machine morphs into five factor arms
   (z − r_k), each pointing from a pole to z. It is the same pen and the same drawing, with
   different gears. "Two machines, one curve."
3. **Venus showcase:** the last image is the eight-year rose, held in silence. "The sky has
   been running a two-arm machine all along. Its longest arm is the Sun's."
4. **The shop toy, honest:** back to the real spirograph outside the ring tracing
   168z − d z^7. "It's a degree-7 polynomial machine that will never find six of its roots:
   its pen can't reach far enough." Then the idealised machine reaches out past the toy's
   limit and finds them.
5. **The machinist's build sheet:** the gear train, the log-rack and the buzzer as a real
   blueprint, plus the (verified) historical isograph if the archivist confirms it. "People
   built this."
6. **The infinite machine fails:** e^z, an endless gear train with no last arm, never winds
   and has no zeros. "The theorem needs a last gear." This is a punchline about what makes
   polynomials special.

---

## Where the look breaks (for the weavers)

- A real spirograph has **fixed ratios and no R knob**. The pen hole is the only knob, and
  it changes one arm only.
- **Inside the ring** the wheel turns backwards (a z̄ arm), so the count can go down or
  negative (7 to −1 for 96/84). This is not a polynomial.
- **Outside the ring** the arms do turn forwards (168z − d z^7 for 144 + 24, a genuine
  polynomial), but d ≤ 24 ≪ 168, so the count is stuck at 1.
- The idealised machine needs telescoping arms (|a_k|R^k), a log-rack or rescaling (a
  100,000-fold span), and arms that all turn forward. Saying this is the beautiful
  breakdown: the toy is a polynomial machine with its knob welded in place.
- **Curls are not windings** (Venus: 5 curls, 8 windings). Whoever narrates "loops" must
  say "loops round the pin".

## Checked values (NumPy)

- Roots of z^5 + 3z^2 + 1: −1.5094; 0.7727 ± 1.1858i (|·| 1.4154); −0.0180 ± 0.5748i
  (|·| 0.5751).
- Winding at R = 0.3, 0.5, 0.575, 0.6, 0.8, 1.2, 1.4, 1.45, 1.5, 1.52, 3: 0, 0, 0, 2, 2, 2,
  2, 4, 4, 5, 5.
- Leash thresholds: R^5 = 3R^2 + 1 at 1.5094; 1 = 3R^2 + R^5 at 0.5611.
- Kiss angles (crank): 268.2° at R = 0.5751 (mirror 91.8°), 303.1° at 1.4154 (mirror 56.9°),
  180.0° at 1.5094.
- Planets (Earth arm 1, circular orbits): Venus 0.7233 AU, 224.70 d, 8 yr: winding 7.99,
  5 retrograde episodes, max elongation 46.3°. Mars 1.5237 AU, 686.98 d, 79 yr (42.00
  orbits): winding 42.0, 37 episodes. Jupiter 83 yr (7.00 orbits): winding 7.0, 76
  episodes.
- Hypotrochoid 96/84: winding 7 for d ≤ 11.9 and −1 for d ≥ 12.1. 96/64: 2 for d ≤ 31.9 and
  −1 for d ≥ 32.1.
- Epitrochoid 144 + 24, i.e. 168z − d z^7: winding 1 at d = 166.3 and 7 at d = 169.7.
- Log-rack corners 3^{−1/2} = 0.5774 and 3^{1/3} = 1.4422.
- Complex cubic roots 0.5, 0.2 + i, −1.5 + 0.5i: winding 0, 1, 2, 3 at R = 0.3, 0.7, 1.2,
  2.0.
- Harmonograph spiral 3 → 0.3 over 60 turns: per-turn loop count 5 (R ≥ 1.66), 4 (≈ 1.47),
  2 (1.32 to 0.59), 0 (≤ 0.52).
- Unverified, from memory (archivist to check): the Isograph, Kelvin tide machine details,
  Torres Quevedo, and the tooth counts of commercial spirograph sets. The 96/84/144/24 tooth
  counts above are used only as example ratios.
