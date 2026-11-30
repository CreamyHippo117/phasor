# Round two: Topologist (a fresh outsider)

Lens: what survives stretching, and what is glued to what. Four topological facts carry most of
what follows; each was checked with NumPy (script summary at the end).

1. **An exact silence is a point where every phase meets (a whirl, or "vortex").** In a flat
   slice of a sound field it is a point; in space it is a ring or a line; a far-field null
   direction is only a limit that is never reached at any distance you can stand.
   Whirls are born and die in pairs of opposite turn.
2. **Zeros are conserved and can only be moved.** N mics give N − 1 zeros of the array
   polynomial, never more or fewer. Moving one through the unit circle leaves the loudness
   pattern unchanged and changes only the phase winding (the argument principle).
3. **Whether a null survives depends on dimension.** "Complex number = 0" is two real
   conditions. On a line array's one angle variable it needs a symmetry (balance), so small
   errors fill it in. On a 2-D sky (a flat or 3-D array) it is a point with a handedness, and
   small errors move it but cannot remove it.
4. **The window of real directions is a covering of the phase circle.** The visible segment
   wraps the ψ-circle 2d/λ times. Its ends are glued at λ/2, it overlaps itself (ghosts) beyond
   that, and D = N exactly whenever it wraps a whole number of times, for any steering.

Ids are TP-. Map ids are cited where an addition leans on one. **[HP]** = useful for the
headphones.

---

## 1. Opening questions (TP-Q)

- TP-Q1 **Eight mics in a row, half a wavelength apart.** Set the volume knobs however you
  like, as long as the left half mirrors the right. Can they ever hear a sound coming straight
  along the row? (Never: whatever the knobs, the response there is exactly 0. With seven mics,
  yes.) Predict first. [HP]
- TP-Q2 **What does a wave look like at a point of perfect silence?** (Every crest line meets
  there like spokes of a wheel, and the colours of phase whirl round it.)
- TP-Q3 **Two speakers, one tone: the "dark rivers" (P2). Stand in one: is it ever truly
  silent?** (No, never, at any distance. It gets darker the farther you walk, about λ/(4R)
  of the level beside it. Three speakers do make true silences, at points.)
- TP-Q4 **Nudge one volume knob by 1 dB: does a null disappear, or just move?** (It depends
  on the shape of the array. On a line it fills in; in a triangle it slides away but stays
  perfectly silent.) [HP]
- TP-Q5 **A ring of speakers, each a little later than its neighbour, once round the ring.
  What do you hear standing on the axis above it?** (Nothing, at any pitch. The sound makes a
  doughnut with a hole that cannot close.)
- TP-Q6 **Could a mic array read your direction like a dial, a phase that turns once as you
  walk round the horizon? What happens when the voice comes from straight overhead?** (It
  has to go deaf there. Any such dial does.) [HP]
- TP-Q7 **Here are two sets of three gains, (6, −5, 1) and (3, −7, 2). Which array beams
  better?** (Neither. Their loudness is identical in every direction, at every spacing and
  frequency.)
- TP-Q8 **Why is half a wavelength magic, and why are λ and 3λ/2 also exactly magic (D = N)
  while 3λ/4 is not?** (The window wraps the circle a whole number of times.)
- TP-Q9 **In a flat world, sound spreading only in a plane, would the λ/2 row still have
  D = N?** (No: 12.2 instead of 8. D = N is a gift of living in three dimensions.)
- TP-Q10 **A line of mics can't tell up from sideways (a cone). A flat array can't tell front
  from back. What can't a 3-D array tell apart?** (Nothing. Each new axis un-glues one fold.)
  [HP]
- TP-Q11 **Where do silences come from when you raise the pitch? Out of nowhere?** (They are
  born in pairs that turn opposite ways, and they die the same way.)
- TP-Q12 **A cardioid's rear null is perfect in the textbook. Is it perfect for the person
  talking half a metre behind you?** (No: at 200 Hz only about 12 dB down. A null is only
  perfect infinitely far away.) [HP]
- TP-Q13 **How many perfectly silent points are there in your living room right now, at one
  tone?** (About π per square wavelength in any flat slice: ~27 per m² at 1 kHz.)
- TP-Q14 **Why can't an even-length, symmetric filter be a high-pass?** (It is the same fact
  as TP-Q1: a Möbius band.) [For the Fourier-literate viewer.]

---

## 2. Destinations (TP-D)

- TP-D1 **Silence is a point, not a line, and it is conserved.** An exact silence is where the
  phase is undefined and all its values meet. It has a handedness (+1 or −1), comes and goes
  only in opposite pairs, and is nudged rather than destroyed. The dark cones of the far field
  are limits, never reached: the level in a null falls 12 dB per doubling of distance, against
  6 dB everywhere else.
- TP-D2 **Zeros are the real design variables, and the loudness pattern forgets half of each
  one.** N − 1 beads, parked on the visible arc (nulls), on the invisible arc
  (superdirectivity, P35) or off the circle (dips as deep as the bead's distance from it).
  Reflecting a bead through the circle changes nothing you can measure with a level meter;
  2^(N−1) arrays (counting mirror pairs) share each pattern.
- TP-D3 **The geometry of an array decides what it glues together.** One mic sees a point; a
  line sees a segment (each cone crushed to a point); real weights fold the segment in half
  (front and back along the line); a flat array sees a disc (two hemispheres pressed
  together); only a 3-D array sees the sphere. Delays, a third axis and a head turn un-glue
  the folds one at a time. [HP]
- TP-D4 **Robust nulls need two dimensions of freedom.** A line array's null exists only
  through balance and fills in with mismatch. A flat or 3-D array's null is a point that
  survives, and in a slice of the near field a silence is a point that survives. Put the
  nulling mics off one line. The protection is against errors that are small beside the
  pattern's slope; a sub-wavelength array's zeros are weak and wander far. [HP]
- TP-D5 **"Half a wavelength is special" is a covering statement, and a 3-D one.** D = N when
  the visible segment wraps the phase circle evenly (2d/λ an integer), and this holds only
  because on a 2-sphere the cosine of a random direction is uniform (Archimedes). In flatland
  or four dimensions it fails.

---

## 3. Central pictures (TP-P)

Each: **fills / moves / proves**.

- TP-P1 ★ **Whirlpools of silence (vortex births in the near field).** *Fills:* the complex
  pressure of three speakers in a row, in prism domain colouring (hue = phase, brightness =
  loudness, as phasor's `cx.DomainColoring` does for functions), full frame, with the crest
  lines drawn thin and white. *Moves:* the spacing grows from 0.5λ to λ (or the pitch rises).
  Nothing happens, and then at d ≈ 0.865λ a dark point appears about 0.5λ beside the middle
  speaker and splits into two pinwheels. In one the hues run clockwise, in the other
  anticlockwise, and the pair slides apart along the row. At each pinwheel a crest line forks
  (one extra wavefront appears out of nowhere, like an extra row in a crystal). The slice
  then spins about the row's axis, and the points become two rings of silence round the
  array. *Proves:* an exact silence in a plane is a point where all phases meet; silences are
  created in opposite pairs (the total turn is conserved); in space they are rings. Checked:
  N = 3, 4, 8 uniform at λ/2 have no exact silence within 40λ; N = 3 at λ has 4 rings, N = 4 at
  λ has 6, with charges summing to 0.
- TP-P2 **The river that never runs dry.** *Fills:* P2's fan of dark rivers, with one river
  shown as a valley in a 3-D loudness landscape (height = dB) and a meter riding its floor
  outward. *Moves:* the meter walks out from 3λ to 100λ: −23, −32, −42, −52 dB below the
  level beside it. The floor sinks for ever and never reaches black. Beside it, the first null
  cone of the 8-element row read at 20, 80 and 320λ gives −18, −30, −42 dB: 12 dB lower per ×4
  of distance. *Proves:* two in-phase sources have no exact silence anywhere: equal loudness
  needs equal distance, and at equal distance they are in step. The far-field null is the
  limit of a valley whose depth ≈ λ/(4R). "Silence in a direction" is a statement about
  infinity, and the far field (M4) is that limit.
- TP-P3 ★ **The Möbius pattern (even arrays are forced deaf).** *Fills:* the signed (real)
  pattern R(ψ) of a mirror-symmetric even array, drawn as a glowing curve on a band wrapped
  once around a drum. The band is glued with a half twist, so after one turn of ψ the top
  edge meets the bottom edge. *Moves:* the gains change at random (uniform, Hann, anything
  symmetric). The curve wriggles but always crosses the band's centre line at the half turn,
  ψ = π. Switch to an odd N: the band becomes a plain cylinder and the curve can float clear
  of the centre (gains (1, 3, 1): minimum 1). Then square the curve: the power pattern lives
  on the untwisted circle and the forced zero is a touch-down. *Proves:* with an even number of
  mirror-symmetric real gains, the positions are half-integers times d, so every term flips
  sign over one turn: R(ψ + 2π) = −R(ψ). A continuous curve that ends at minus its start
  crosses zero, here at exactly ψ = π. At λ/2 that is endfire for every taper (checked to
  machine zero). For the earcup pair (18 cm, equal gains) the forced null sits at endfire at
  953 Hz, 39.4° at 1.5 kHz, 28.4° at 2 kHz and 13.8° at 4 kHz. [HP]
- TP-P4 **Zeros as conserved beads (the parking lot).** *Fills:* P34's unit circle in domain
  colouring with its N − 1 zero beads, the circle split into three zones that glow
  differently: the visible arc, the invisible arc, and the plane off the circle. A dip-depth
  meter is tied to each bead. *Moves:* a mismatch dial jiggles the beads. Those on the visible
  arc drift off it radially, and each null's meter reads a finite dip proportional to the
  bead's distance from the circle. A taper slides beads along the arc (P39); a superdirective
  design herds them into the invisible arc (P35); a frequency change re-cuts the zones
  rather than moving the beads. *Proves:* there are always exactly N − 1 zeros (the
  fundamental theorem of algebra); a null is a bead on the visible arc; null depth = distance
  from the circle times the slope there; design is choosing where to park N − 1 beads.
- TP-P5 **Two arrays, one beam (a zero reflected through the circle).** *Fills:* left, three
  mics with gains (6, −5, 1) and their zeros {2, 3}; right, (3, −7, 2) with zeros {3, ½}. One
  shared polar plot sits in the middle. *Moves:* a bead slides from 2 in along the radius
  through the circle to ½ (the reflection z → 1/z̄). The shared polar curve does not change
  by a pixel; spacing and frequency are swept and the two curves stay locked. Under each,
  the phase of the output is drawn as a hand that turns as ψ goes once round: 0 turns for
  (6, −5, 1), 1 for (3, −7, 2), 2 for its mirror (1, −5, 6). *Proves:* on |z| = 1,
  |z − a| = |a|·|z − 1/ā|, so loudness cannot tell a zero from its reflection. The count of
  zeros inside the circle is the phase winding (argument principle). Both have Σw² = 62 and
  peak 12, so the same noise gain too. Loudness alone cannot pin down an array: the
  phase-retrieval problem (X27, Q67) in three numbers.
- TP-P6 ★ **The sphere crushed in steps (what each array glues).** *Fills:* the glowing
  direction globe (P71), with a small array icon in the corner. *Moves:* start with a tetrahedron
  of mics: the globe is whole. Flatten the array into a triangle: the globe flattens into a
  disc, its upper and lower hemispheres pressed together, each disc point marked with its
  two mirror directions. Pull the mics into a line: the disc squeezes into a segment, each
  latitude circle crushed to one point (the cone of confusion, P112, now as a squashing).
  Take away the delays (real gains only): the segment folds at its middle (P114's fold on a
  line). Keep one mic: a point. Then run it backwards, with a delay, a third axis and a head
  turn un-gluing each fold in turn. *Proves:* an array of a given shape can only read the
  quotient of the sphere its geometry allows. Directions in one fibre are indistinguishable
  under any weights; dimension (and time) is what buys distinctions. [HP]
- TP-P7 ★ **The rubber band round the drum (covering number, and why D = N).** *Fills:* a
  drum standing for the ψ-circle, the visible segment as a glowing rubber band wrapped round
  it; its brightness at each ψ counts how many real directions land there, and a D meter sits
  beside. *Moves:* the frequency rises and the band stretches. Below λ/2 it leaves a gap (the
  invisible region). At λ/2 its two ends meet: endfire-forward and endfire-backward are glued
  to one ψ, which is why an endfire beam at λ/2 has a twin behind (C14). Beyond, it overlaps
  itself, and the doubled stretch is where ghosts live. The D meter for N = 4 reads 2.16,
  4, 5.58, 4, 3.42, 4, 4 at d = 0.25, 0.5, 0.75, 1, 1.25, 1.5, 2λ; steered to 30°, 2.29, 4, 3.20,
  4, 4.71, 4, 4. *Proves:* the meter hits N exactly whenever the band wraps evenly (2d/λ an
  integer), whatever the steering. Averaging over directions is then averaging over whole
  turns of ψ, and Parseval gives Σ|w|². Between, the band is uneven and D drifts either way.
  This is the reason behind M16's checked "N also at λ and 3λ/2".
- TP-P8 **Whirls on the sky (vortex pairs on the sphere of directions).** *Fills:* the
  direction globe of a small 3-D cluster of mics (say five, a wavelength across), its far-field
  pattern in domain colouring. Pinwheels mark the silent directions. *Moves:* the weights or
  the frequency drift. Pinwheels wander; an opposite pair meets and annihilates in a flash of
  darkness; elsewhere a pair is born. A counter keeps "+ turns" and "− turns". *Proves:* on a
  closed sky, silences are points with a handedness, and the counts are always equal (checked
  on random clusters: 6/6, 7/7, 4/4, 9/9). A loop drawn round any region counts the charge
  inside by how many times the hue goes round it.
- TP-P9 ★ **The null that survives (line, triangle, tetrahedron under mismatch).** *Fills:*
  three small arrays side by side, the same 5 cm spacing at 2 kHz, each with its sky map (or, for
  the line, its polar plot) and a null steered at an interferer. *Moves:* a mismatch dial
  grows on all three at once. The line's null fills in to a grey dip; the triangle's and the
  tetrahedron's dark points slide a few degrees and stay black. *Proves:* a line array's null
  is a ring held up only by balance, while a 2-D or 3-D array's null is a point with a handedness
  that errors can move but not delete (until it meets a partner or leaves through the edge of
  the visible region). Second beat: shrink all three to 2 cm at 1 kHz and the same errors fling
  the black points tens of degrees: on a small array the slope round a zero is gentle, so it
  wanders far. Numbers: TP-C4. [HP]
- TP-P10 **The ring with a twist (a forced hole overhead).** *Fills:* a ring of 8 speakers seen
  from above, their phase clocks advancing once round the ring, then the 3-D balloon above it.
  *Moves:* the wavefronts above the ring are corkscrews; the balloon is a doughnut with a dark
  shaft straight up. The twist goes to 2 and the shaft widens; the frequency sweeps and the
  shaft never closes. Then the same doughnut from a two-mic X and Y pair, X + iY = sin θ·e^{iφ}.
  *Proves:* on the axis the 8 arrows are the 8th roots of unity (P16) and sum to exactly 0 at
  every frequency. More deeply, a phase that turns once round the horizon cannot be extended
  over the dome without a silence: the horizon loop can be shrunk over the pole, and the
  winding has nowhere to go. A phase-based azimuth dial must be deaf overhead. [HP]
- TP-P11 **The room's skeleton (silent points of a diffuse field).** *Fills:* a horizontal
  slice of a reverberant room at one tone, in domain colouring: a speckle (P12) seen with its
  phase. *Moves:* the tone glides slowly; pinwheels swarm, pair up and vanish, are born in
  pairs; a head with two ear beads drifts through, and a tone meter at each ear drops to
  nothing when an ear crosses a pinwheel. *Proves:* a diffuse field is threaded with exact
  silences, about π per square wavelength (k²/4π; checked 3.07 per λ² against 3.14), half of
  each handedness: ~27 per m² at 1 kHz, ~1 per m² at 200 Hz. Speckle's darkest grains are
  zeros, not dips.
- TP-P12 **World-lines of silence.** *Fills:* frequency (or spacing) as the vertical axis, a
  plane slice of the near field as the floor; each whirl's position stacked up as a glowing
  thread, coloured by its turn. *Moves:* the camera orbits the stack. Threads appear as
  U-turns (a pair born) and vanish as inverted U's (a pair dying); threads never end alone.
  *Proves:* conservation of turn drawn as a picture: every thread that starts or stops does so
  with a partner of the opposite colour. (A 1-D cousin: P45's beam map, angle × frequency,
  where the null curves are lines of zeros of a real pattern.)

---

## 4. Ways of seeing (TP-W)

- TP-W1 **A null**: a point where all phases meet (2-D slice); a ring or line of silence (3-D
  near field); a direction only at infinity (far field); a bead on the unit circle (polynomial);
  a crossing of the centre line of a Möbius band (even symmetric arrays).
- TP-W2 **Exactness by counting**: zero of a complex number = 2 real equations. On a 1-D
  domain (the angle of a line array, a frequency axis) a zero needs balance or symmetry, and
  so it is fragile. On a 2-D domain (a sky, a plane slice) zeros are points and are stable.
  The cardioid's rear null is exact at every frequency because "two equal magnitudes" is
  built in (one real condition left: the delays match); a 1 dB gain error breaks the balance
  (M41).
- TP-W3 **The visible region as a covering**: the multiplicity function (how many real
  directions land on each ψ) is 0 or 1 below λ/2, exactly 1 at λ/2 with the ends glued, 1 or 2
  above, and constant again whenever 2d/λ is an integer. Grating lobes are extra sheets; the
  invisible region is a gap in the cover.
- TP-W4 **Front/back and the cone of confusion as quotient spaces**: sphere → disc (planar) →
  segment (line) → half-segment (real weights) → point (one mic).
- TP-W5 **Endfire as a fold point.** The projection θ ↦ u = cos θ (from the axis) turns round at
  the axis, so near it u ≈ 1 − θ²/2. A beam whose width in u is λ/L becomes, at the fold, a cap of
  angular radius √(2λ/L) rather than two thin arcs: wider in angle (41.4° against 14.5° for
  N = 16 at λ/4), yet D doubles (16 against 8.16) because half of it hangs off the end of the
  segment (W27, D18). It also says why the 1/cos θ₀ fattening of M10 does not blow up at endfire:
  the fold catches it.
- TP-W6 **Phase winding as a count**: as ψ goes once round, the output's phase winds once per
  zero inside the unit circle. The loudness pattern is the winding forgotten.
- TP-W7 **Antiperiodic as twisted**: half-integer positions make the real pattern a section of
  a Möbius band; the power pattern |R|² untwists it.
- TP-W8 **"Near" as "not yet at the limit"**: a null fills in by about 1/(2kr) for a source at
  distance r behind a delay-and-subtract pair, whatever its spacing: proximity is a topological
  failure (the zero is at infinity, the talker is not). [HP]

---

## 5. The math (TP-M)

- TP-M1 **Argument principle (counting zeros by winding).** (1/2π)·(total turn of arg AF(e^{iψ})
  as ψ goes 0 → 2π) = number of zeros with |z| < 1 (none on the circle). Worked: (6, −5, 1) → 0,
  (3, −7, 2) → 1, (1, −5, 6) → 2 (checked). Callback: the characteristic equation from ODEs:
  "how many roots on the wrong side" (stability) is the same kind of counting, and control's
  Nyquist criterion is this theorem.
- TP-M2 **Reflection through the circle.** For |z| = 1, |z − a| = |a|·|z − 1/ā|. Replacing a zero a
  by 1/ā scales |AF| by a constant on the whole circle. Worked: (z − 2)(z − 3) = z² − 5z + 6 and
  (2z − 1)(z − 3) = 2z² − 7z + 3, i.e. gains (6, −5, 1) and (3, −7, 2): identical |AF| (checked at
  ψ = 0, 1, 2: 2, 4.380, 9.126), Σw² = 62 both, peak 12 at ψ = π both.
- TP-M3 **The Möbius identity.** Even N, positions xₙ = (n − (N−1)/2)d are half-integers × d;
  real symmetric weights give R(ψ) = Σ wₙ cos((n − (N−1)/2)ψ) with R(ψ + 2π) = −R(ψ), hence
  R(π) = 0. In polynomial form: a palindromic polynomial of odd degree has the root z = −1.
  Visible iff kd ≥ π: the forced null sits at sin θ = λ/(2d). Worked: λ/2 → endfire (any taper,
  checked); 18 cm pair → c/(2d) = 953 Hz to reach endfire; at 2 kHz 28.4°. Odd N: (1, 3, 1)
  gives 3 + 2 cos ψ ≥ 1, no forced zero; uniform N = 3 at endfire gives 1/3 of the peak.
- TP-M4 **Covering and D = N.** u uniform on [−1, 1] (Archimedes, M15) ⇒ ψ = kd(u − u₀) uniform
  on an interval of length 2kd, which wraps the circle 2d/λ times. If 2d/λ ∈ ℕ, the
  direction-average of |S|² is a whole number of period-averages ⇒ Σ|wₙ|² (Parseval) ⇒ D = N
  for uniform weights at every steering u₀. Equivalently every cross term sinc(kd m) vanishes
  iff kd ∈ πℕ (D17's "round cloud", Γ = I). Checked table in TP-P7.
- TP-M5 **Dimension.** For a random direction in n dimensions, u = cos(angle to the axis) has
  density ∝ (1 − u²)^{(n−3)/2}: arcsine (n = 2), uniform only for n = 3, semicircle (n = 4). The
  cross term averages to J₀(kd) (2-D), sin kd/kd (3-D), 2J₁(kd)/kd (4-D). Only sinc has evenly
  spaced zeros (π, 2π, 3π…), so only in 3-D do all cross terms vanish together. Worked (checked),
  N = 8 at λ/2 broadside: D = 12.16 (flatland), 8 exactly (ours), 6.42 (4-D), 5.53 (5-D); N = 16:
  24.7, 16, 12.7, 10.9. In flatland a pair has D = N at d = 0.383λ (J₀'s first zero 2.405), and no
  spacing works for N ≥ 3 (zeros 2.405, 5.520, 8.654: not 1 : 2 : 3). Bonus, first order: ⟨u²⟩ = 1/n
  ⇒ the best mix α + (1 − α)u has α = 1/(n + 1) and D = n + 1 (flatland 3 at α = ⅓; ours 4 at ¼:
  M18). Modes up to order M give D = 2M + 1 in a plane (1 + 2 + 2 + …) against (M + 1)² in space
  (1 + 3 + 5 + …, P94).
- TP-M6 **Charge (topological turn).** q = (1/2π)∮dφ around a point ∈ ℤ; for any smooth f on a
  sphere the charges sum to 0 (checked); the turn along the equator equals the total charge in
  each hemisphere (with opposite orientation), so an equator winding of 1 forces a zero above and
  below (TP-P10). Ring of N with phase step 2πm/N: on axis Σe^{2πimn/N} = 0 for m ≢ 0 (mod N).
- TP-M7 **How deep a null is at finite distance (worked, checked).** Two in-phase sources:
  relative depth on the dark hyperbola ≈ λ/(4R): −23.1, −32.3, −41.7, −52.1 dB at 3, 10, 30,
  100λ. N = 8 row at λ/2, first null cone: −7.7, −18.2, −30.2, −42.2 dB at 5, 20, 80, 320λ.
  Delay-and-subtract pair, source behind at r: |rear|/|front| ≈ 1/(2kr), independent of the
  spacing. 1 cm pair: r = 0.5 m, 200 Hz −11.7 dB (formula −11.3), 500 Hz −19.4, 1 kHz −25.3; r =
  1 m: −17.4, −25.3, −31.3 dB. [HP]
- TP-M8 **Silent points of a diffuse field.** Density k²/(4π) = π/λ² per unit area of a plane
  slice (Berry & Dennis 2000, citation to check); checked 3.07 per λ² by simulation (300 random
  plane waves, 20λ square) against 3.14; 1 kHz ≈ 27 per m², 200 Hz ≈ 1.07 per m². Net charge ≈ 0
  (615 + against 612 −, with the 3 left over crossing the window's edge).
- TP-M9 **Ring phase modes for a head-size ring** (a = 8.75 cm): the far field of mode m is
  ∝ J_m(ka sin θ)e^{imφ}; |J_m(ka)| for m = 0…3: 500 Hz (ka 0.80) 0.85, 0.37, 0.08, 0.01;
  1 kHz (1.60) 0.45, 0.57, 0.26, 0.07; 2 kHz (3.21) 0.32, 0.26, 0.48, 0.34. Orders up to about ka
  are usable: the flat-world version of M30's (ka + 1)². [HP]
- TP-M10 **Endfire fold, worked.** u = cos θ ≈ 1 − θ²/2 ⇒ first null arccos(1 − λ/L) ≈ √(2λ/L).
  N = 16 at λ/4 (L = 4λ), steered to endfire: first null 41.41° (arccos(1 − 1/4) = 41.41°,
  √(2λ/L) = 40.5°); broadside 14.48° (= arcsin(λ/L)); D 16.0 against 8.16.

---

## 6. Cases (TP-C)

- TP-C1 **The earcup pair with equal gains**: forced null at sin θ = c/(2fd), d = 18 cm: endfire
  at 953 Hz, 39.4° at 1.5 kHz, 28.4° at 2 kHz, 13.8° at 4 kHz. No equal-gain setting removes it;
  unequal gains remove it and give up the mirror symmetry. [HP]
- TP-C2 **(6, −5, 1) against (3, −7, 2)**: one beam, two arrays, winding 0 against 1.
- TP-C3 **Three speakers, spacing swept**: no exact silence at 0.5–0.86λ; at 0.865λ a pair of
  rings is born ~0.5λ from the axis beside the middle speaker; at λ there are two pairs. N = 3,
  4, 8 at λ/2: no silence within 40λ.
- TP-C4 **Three mic shapes under the same mismatch** (5 cm spacing, 2 kHz; one null steered at
  an interferer; random errors of 0.5 dB and 2° rms, the zero tracked as the errors grow):
  line: the null fills in to −28 … −53 dB and barely moves (≤ 4°); triangle (null 30° above
  the mics' plane): still exactly zero in 6 of 6 trials, moved 2–13°; tetrahedron (null at ear
  level): exactly zero in 4 of 6, moved 7–21° (in the other two the track ended at a −35 dB dip:
  the zero met a partner or the tracker lost it). The same errors on a 2 cm array at 1 kHz
  (kd = 0.37) throw the zeros 12–66° or off the sky: a small array's zeros are weak (the pattern
  is flat around them) and wander far. Protection is real but only against errors small
  beside the pattern's slope at the null. [HP]
- TP-C5 **A ring of 8 round a headband with one twist of phase**: a doughnut beam, deaf straight
  up at every pitch. And the first-order X + iY pair (sin θ e^{iφ}). [HP]
- TP-C6 **A 1 cm cardioid against a talker 0.5 m behind**: −11.7 dB at 200 Hz, −25.3 dB at
  1 kHz; at 1 m, −17.4 / −31.3 dB. (Against the textbook's −∞.) [HP]
- TP-C7 **N = 4 at d = 0.25…2λ, broadside and steered**: the covering table (TP-P7).
- TP-C8 **Flatland against our world**: N = 8 at λ/2, D 12.16 against 8; best first-order mix
  α = ⅓, D = 3 against α = ¼, D = 4.
- TP-C9 **A diffuse room at 200 Hz, 1 kHz and 4 kHz**: ~1, ~27 and ~430 silent points per m² of
  a slice (π/λ²); where an ear lands decides whether a tone vanishes. (4 kHz figure from the
  formula, π/(0.0858)² ≈ 427.)

---

## 7. Connections (TP-X)

- TP-X1 **Argument principle, Nyquist stability criterion, root locus**: counting roots by
  winding, next to the characteristic equation the viewer met in ODEs.
- TP-X2 **Minimum-phase filters and phase retrieval**: a magnitude response forgets which side of
  the circle each zero is on; crystallography's phase problem (X27) and homometric sets (Q67)
  are the same loss.
- TP-X3 **Linear-phase FIR type II**: an even-length symmetric filter has a forced zero at
  Nyquist and cannot be a high-pass. That is TP-P3 with the axis stood up (P44). [Dual]
- TP-X4 **Wave dislocations and vortices**: Nye & Berry (1974, check) on dislocations in wave
  trains; optical vortices and orbital angular momentum; acoustic vortex beams, acoustic
  tweezers and levitation (e.g. Marzo et al. 2015; check); knotted nodal lines in waves (Berry &
  Dennis 2001, optics experiments ~2010; check).
- TP-X5 **Poincaré–Hopf, the hairy-ball theorem's cousin**: a winding round the equator forces
  zeros in each hemisphere. VOR air-navigation beacons read bearing from a phase and have a
  "cone of confusion" overhead (check how it is described).
- TP-X6 **Archimedes' theorem is special to the 2-sphere**: the uniform projection holds only in
  3-D; in other dimensions the density of a projected direction is (1 − u²)^{(n−3)/2}.
- TP-X7 **Covering spaces and the wagon wheel**: the visible segment wrapped on the phase circle
  is a covering, and grating lobes are its sheets (X5).
- TP-X8 **Morse counting on the sky**: for a generic (non-symmetric) pattern on the sphere,
  #peaks − #saddles + #nulls = 2 (Euler characteristic). Lobes force saddles between them.
  (Theorem; no worked example computed yet.)
- TP-X9 **Speckle statistics (X18, P12)**: the zeros of a Gaussian random wave are its vortices,
  with density k²/4π.

---

## 8. Things to hear (TP-H)

- TP-H1 **Walking out along a null against along the beam**: the same tone, two walkers. The
  beam walker drops 6 dB per doubling of distance, the null walker 12 dB (N = 8 row: −18, −30,
  −42 dB relative at 20, 80, 320λ). The null is never silent, only ever quieter.
- TP-H2 **The forced deafness**: pink noise coming in at endfire to a mirror-symmetric even
  array at λ/2. Every taper the voice names (uniform, Hann, Chebyshev) leaves the same silence
  at the design pitch; switch to seven mics and it comes back. Also on the earcups: a side
  talker through equal gains, a notch at 953 Hz; tilt one gain by 3 dB and the notch fills.
  [HP]
- TP-H3 **The near talker behind a cardioid**: a voice at 3 m behind (nearly gone) against
  the same voice at 0.5 m behind (its bass back at about −12 dB). [HP]
- TP-H4 **The hole overhead**: a listener rising up the axis of a twisted ring: noise vanishes
  completely on the axis at every pitch; untwist it and the axis is the loudest place.
- TP-H5 **Two arrays, one beam**: a steady tone heard round (6, −5, 1) and (3, −7, 2) is the
  same everywhere. A click off-axis from a widely spaced version (taps a few ms apart) comes back
  in a different order of sizes: the phase winding heard as time order. (Whether listeners can
  tell the two clicks apart: unverified.)
- TP-H6 **Ears across a pinwheel**: a tone in a diffuse room while a head drifts through it;
  as one ear crosses a silent point, that ear's tone vanishes and the phase between the ears
  swings fast. (Perceived effect unverified; render binaurally and listen first.)

---

## 9. Transitions (TP-T)

- TP-T1 **The river floor touches down**: two speakers' dark valley (TP-P2), seen in dB, sinks
  but never reaches zero; a third speaker fades in and the valley floor touches zero at two
  points, which open into pinwheels (TP-P1). The two-source picture becomes the vortex picture
  without a cut.
- TP-T2 **Spin the slice**: the pinwheels of the plane slice, spun about the row's axis, trace
  rings (vortex rings); the camera pulls far back and the rings shrink to the array while the
  dark cones stretch outward as the only far-field trace (into P8's near-to-far ride).
- TP-T3 **Drag a bead through the circle**: on the Schelkunoff stage (P34), a zero is pulled
  out through the circle and the polar plot beside it does not move; the stage splits into the
  two arrays of TP-P5.
- TP-T4 **Wrap and unroll**: the rubber band round the drum (TP-P7) is cut and unrolled into
  P37's periodic row; the same covering seen as a row of copies or as a band wound round.
- TP-T5 **Squaring untwists**: the Möbius band of TP-P3 is cut down its middle line (the classic
  trick gives one long untwisted loop); on screen, squaring the pattern turns the twisted band
  into an ordinary ring (power is periodic), and the forced crossing becomes a touch-down on the
  polar plot.
- TP-T6 **The fibre lifts**: in TP-P6's ladder, one point of the segment lifts back into the
  circle it came from and the circle opens into a cone around the ear axis (into P112).
- TP-T7 **Shrink the loop over the pole**: the twisted ring's horizon circle with its turning
  phase is slid up the dome; it shrinks to a point overhead, and the point is dark (TP-P10).

---

## 10. Endings (TP-E)

- TP-E1 **Silence is the conserved thing**: the pinwheels of a field pair off and annihilate as
  the music settles, the last pair meeting in the dark; the ledger lines beside it: N − 1 zeros,
  net turn 0, nulls perfect only at infinity.
- TP-E2 **Un-gluing the sphere**: TP-P6 run backwards to the end: a headband with mics on three
  axes and a delay reads the whole sky. "Every axis you add un-glues one fold."
- TP-E3 **A gift of three dimensions**: flatland's D = 12.2 beside ours, exactly 8; the hat box
  glows; "half a wavelength is magic because we live in three dimensions."
- TP-E4 **The headphone rules in topological form** (each from a picture already seen): don't
  put nulling mics on one line; a near talker is never nulled better than about 1/(2kr); equal
  earcup gains are deaf at c/(2d) along the ear axis; a phase dial for direction is deaf
  overhead. [HP]
- TP-E5 **The room's skeleton**: the field of a café in domain colouring, a lattice of
  pinwheels, and the listener's beam threading between them toward one voice.

---

## 11. Crossings with other lenses (TP-K)

- TP-K1 **P14/P16's closing polygon on TP-P10's twisted ring.** On the ring's axis every element
  is at the same distance, so the chain is the regular N-gon of P16 at every frequency: the chain
  that closed only at special angles for a line closes for ever on the ring's axis. *Proves* that
  the forced hole is the roots-of-unity sum, and that geometry, not tuning, can make a silence.
- TP-K2 **Prob's speckle (P12, P30) on TP-P11's pinwheels.** The exponential intensity statistics
  have zeros at points, and the points are vortices, π per λ² of a slice. *Proves* "a random field
  is dark in places" as a count, and answers Q45 (a tone swelling and fading as you walk) with
  the exact silences inside it.
- TP-K3 **LA's round cloud (D17, P101) on TP-P7's rubber band.** Γ = I iff every sinc(kd m) is 0
  iff kd ∈ πℕ iff the band wraps evenly. *Proves* that "the noise cloud is round" and "the window
  covers the circle evenly" are the same statement; also why the LA argument breaks at 0.75λ.
- TP-K4 **Dual's axis that lies down (P44, D11) on TP-P3's Möbius band.** An even-length
  symmetric FIR filter is deaf at Nyquist for the same reason an even symmetric array is deaf at
  endfire at λ/2: the band's half twist. *Proves* a result in the viewer's signals course and an
  array fact with one picture.
- TP-K5 **Hear's null sweeper (P106) on TP-P9's surviving null.** The two-cardioid sweeper is a
  line, so a mismatch fills its null in; add a third mic off the line and the null becomes a
  point that only moves. And by TP-M7, a vacuum cleaner 0.5 m behind is never nulled past about
  1/(2kr). *Proves* two design rules for the headband from one stage. [HP]
- TP-K6 **Geo's projective fold (P114) and cone of confusion (P112) on TP-P6's ladder.** The
  fold and the cone are two rungs of one ladder of quotients, and a head turn (Wallach, X36) is a
  lift that un-glues the fibre by adding time.

---

## 12. Notes for the map (stay true)

- P2 / Q24 / H4 call the dark rivers "silence". For two in-phase sources there is no exact
  silence at any finite distance; the depth is ≈ λ/(4R) (−32 dB at 10λ). Say "almost silent,
  and darker the farther you go", or add a third source.
- P20 "a null is silent at every instant" holds in the far field only.
- H27 "the null landing" on a vacuum cleaner: if the interferer is within a metre or so, the
  null's depth is limited to about 1/(2kr) (−12 dB at 0.5 m, 200 Hz), even with perfect mics.
- M16's "N also at d = λ, 3λ/2" has a one-line reason: 2d/λ ∈ ℕ (TP-M4). It holds for any
  steering; at 0.75λ steered to 30° D falls to 3.20.

---

## Checks (NumPy, c = 343 m/s)

Scripts in the session scratchpad (not kept). What was computed:
- Möbius: random symmetric positive gains, N = 2, 4, 6, 8 at λ/2: endfire |AF| = 0 to machine
  precision; N = 7: 0.03–0.39 of peak. (1, 3, 1): min |AF| = 1.
- Zero reflection: (6, −5, 1), (3, −7, 2), (2, −7, 3), (1, −5, 6): equal |AF| at all ψ tested;
  windings 0, 1, (1), 2.
- Two in-phase sources 2.92λ apart (1 m at 1 kHz), on the r₂ − r₁ = λ/2 hyperbola: −23.1, −32.3,
  −41.7, −52.1 dB at 3, 10, 30, 100λ relative to 2/r; λ/(4R) = 0.083, 0.025, 0.0083, 0.0025.
- Vortex search (3-D point sources, 1/r, axisymmetric half-plane, plaquette winding):
  N = 3, 4, 8 at λ/2: none within 40λ; N = 3: first pair at d between 0.86λ and 0.87λ, at
  ρ ≈ 0.50λ; N = 3 at λ: 4; N = 4 at λ: 6; charges sum to 0.
- N = 8 row at λ/2, first null cone minimum (×r/N): −7.7, −18.2, −30.2, −42.2 dB at 5, 20, 80,
  320λ.
- Cardioid pair, 1 cm, source behind at r: matches 1/(2kr) within 0.4 dB (values in TP-M7).
- D across dimensions and spacings: values in TP-M5 and TP-P7.
- Far-field sky of random 5-mic clusters (~λ across, random complex weights): +/− vortex counts
  6/6, 7/7, 4/4, 9/9; polar-cap windings 0.
- Random 2-D wave (300 plane waves), 20λ × 20λ: 3.07 vortices per λ² (theory 3.14).
- Endfire N = 16 at λ/4: first null 41.41°, broadside 14.48°; D 16.00 and 8.16.
- Narrowband check (corrects a tempting claim): a fixed-weight line array's null is *not* lost
  when the frequency changes; the zero stays on the circle and the null slides in angle
  (sin θ ∝ 1/f), exactly as phase steering squints (P80). Fragility comes from the weights
  (mismatch), not from frequency.
- Mismatch survival (TP-C4): 3 mics on a line, in a triangle, 4 in a tetrahedron; min-norm
  weights with unit response ahead and one null; errors 10^(s·g/20)·e^{i s·φ}, g ~ N(0, 0.5 dB),
  φ ~ N(0, 2°), s stepped 0 → 1 in 40 steps with the zero followed by local minimisation over
  the sphere. Results as quoted in TP-C4 (6 trials each).
