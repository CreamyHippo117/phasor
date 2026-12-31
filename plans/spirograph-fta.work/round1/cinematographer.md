# Round 1: cinematographer (craft lens)

The question behind every line: what is the unforgettable shot, and how does each picture
move, hold, and become the next one? Midnight black; glowing strokes; hue means something.
The spirograph stays the vehicle the whole way. No judging yet: quantity first.

Numbers I checked (numpy, scratch script, winding by unwrapped angle):
- z^5 + 3z^2 + 1: loops 0, 2, 2, 4, 5 at R = 0.3, 0.8, 1.2, 1.45, 3; zero radii 0.575 (x2),
  1.415 (x2), 1.509 (the real root, -1.509). |p| on the circle runs from about 0.73 at R = 0.3
  to about 271 at R = 3: the drawing grows ~300x, so the camera must do something (see T3).
- z^2 + iz + 1: zeros at 0.618i and -1.618i (radii 1/phi and phi, the golden ratio). Single
  jumps: 0, 1, 2. A two-arm-plus-pin case small enough to watch every strand.
- z^3 + (1-i)z + 1: zero radii 0.693, 1.000, 1.443, single jumps 0, 1, 2, 3. Well spaced.
- z^2 + 1: both zeros at radius 1, so the count jumps 0 -> 2 at R = 1 (the x^2 + 1 callback).
- (z-1)^2: loops 0 at R = 0.9, 2 at R = 1.1 (a double zero: one crossing, a jump of two).

---

## 1. Opening questions (what the first frame asks)

1. **"How many times does this pen go round the pin?"** A finished glowing spirograph rosette
   with a single bright pin in the middle; the viewer counts. Then the same toy on a smaller
   circle: the pin is suddenly outside the drawing. What changed?
2. **"Can you build a spirograph that never touches the pin?"** A dare. Any arms you like,
   any lengths, any knob setting. The video is the proof you cannot (unless you have no
   spinning arms at all).
3. **"x^2 + 1 has no roots. Or does it?"** The arms of z^2 + 1 drawn; turn the knob; at R = 1
   a double flash at the pin. The roots were never missing, they were off the real line.
4. **"Where is the pen when the knob is at zero?"** Viewer predicts: the pen sits still at
   a_0, the end of the constant arm. Then the knob creeps up and the drawing hatches as a
   tiny circle off to one side of the pin.
5. **"Turn the knob all the way up: what does the drawing look like?"** Predict: the fastest
   arm wins, the drawing becomes n fat loops round the pin. Show it. Then ask what happened
   in between.
6. **"0 loops at the start, 5 at the end. How did it get from 0 to 5?"** The question the
   whole proof answers: loops are whole numbers, so they cannot slide from 0 to 5; they must
   jump, and a jump needs something to happen.
7. **"Can a loop just... let go of the pin?"** A rubber band round a nail: you cannot unhook
   it without lifting it over the nail. Is the drawing like that?
8. **"Which arm is in charge?"** Five arms, one knob. At each setting, a different arm is
   longest. Who is the boss, and when does the job change hands?
9. **"Does a spirograph know algebra?"** The silly framing: a children's toy that solves
   quintics (it does not give the roots; it proves they exist and counts them). Honest about
   which half it does.
10. **"Why does every polynomial have exactly n roots, when no formula exists past degree 4?"**
    A ledger line from school (quadratic formula; Abel says no general formula for degree 5)
    sat next to the toy that does not need a formula.

## 2. Destinations (what the viewer has at the end that they lacked at the start)

1. **Feel:** a polynomial on a circle IS a machine of spinning arms; z^k is an arm that turns
   k times per lap. They will never see a_n z^n + ... + a_0 the same way again.
2. **Understand:** the winding number, built from the picture (count how many times the pen
   goes round the pin), and that it is a whole number that can only change when the drawing
   passes over the pin.
3. **Derive:** small circle -> 0 loops (the constant arm is a stake holding the pen away);
   huge circle -> n loops (the fastest arm is the boss); so somewhere in between the drawing
   crossed the pin n times, i.e. there are zeros, counted n of them. They can say this in
   three sentences, which is the proof of the fundamental theorem of algebra.
4. **Feel:** the domain colouring is the same spirograph seen from the other side: the
   ink's colour is the colour of the plane, and a zero is where every colour meets.
5. **Understand:** why the theorem needs *polynomials*: all the arms spin the same way, and
   there are finitely many, so one arm is the boss at large R. An arm spinning backwards (z̄)
   or a chain with no fastest arm (e^z) breaks the picture, and they see where.
6. **Hear:** a polynomial on a circle is a chord of harmonics; the knob brightens the timbre
   from silence to the n-th harmonic. (Fourier at intro level becomes a callback.)
7. **Know where the toy lies:** a real spirograph has fixed gears; ours has telescoping arms
   whose lengths |a_k| R^k grow at different rates. They know exactly where the costume breaks.

## 3. Central pictures (each: how it fills the frame, how it moves, what it proves)

### P1. The arm chain and the glowing pen (the costume)
- **Frame:** pin dead centre, a tiny white-hot dot. Arms are thin pale rods, tip to tail,
  each with a small pivot ring; the constant arm a_0 is fixed like a crank to the table. The
  pen tip is the brightest thing on screen. Ink trails behind it.
- **Moves:** each arm spins at its own speed (arm k turns k times per lap); the pen lays
  glowing ink, the newest ink brightest, older ink settling to a calm glow. One full lap
  closes the curve; a soft pulse runs round the finished drawing.
- **Proves:** p(Re^{it}) = a_0 + a_1 R e^{it} + ... + a_n R^n e^{int}: adding arrows tip to tail
  with z^k turning k times as fast. This is the viewer's own "complex numbers as arrows",
  animated, so nothing new is assumed.

### P2. Ink that knows which way the pin is (hue = direction)
- **Frame:** the same drawing, but the ink colour is the direction from the pin to the pen
  (the colour wheel: red pointing right, round through yellow, green, cyan, blue, magenta).
  A small colour-wheel compass sits beside the pin.
- **Moves:** as the pen goes once round the pin, the ink runs through the whole rainbow; a
  drawing that does not enclose the pin goes red -> orange -> red, never completing the wheel.
- **Proves:** the loop count can be *read off the ink*: count the full rainbows. This makes
  winding visible without any formula and sets up the domain colouring (P7).

### P3. The pin's-eye view (a camera that turns its head)
- **Frame:** split once: left, the drawing as usual; right, a first-person view from the pin,
  a narrow cone looking at the pen, horizon marked with the colour wheel.
- **Moves:** the pin-camera swivels to keep the pen in view; a counter ticks each full turn of
  its head. For a curve not round the pin, the head sways and comes back.
- **Proves:** the winding number defined as "how many full turns does someone at the pin make
  to keep watching the pen". The thing first; then its name: winding number.

### P4. The breathing drawing (the radius knob)
- **Frame:** the whole drawing fills the frame; a large brass-looking knob (or a slider of
  light) sits low in a corner with R written beside it, the only text. The ledger column
  holds "loops = 0".
- **Moves:** the knob turns slowly and continuously. The arms telescope (the fastest arm grows
  fastest: lengths |a_k| R^k), and the entire drawing reshapes every frame: a tiny circle off
  to the side swells, wrinkles, grows lobes, and the lobes reach for the pin. The loop count in
  the ledger stays frozen... then clicks.
- **Proves:** the loop count is a whole number that holds steady under smooth change: it cannot
  drift from 2 to 2.3. It only changes in discrete clicks.

### P5. The passage through the pin (the one shot to remember)
- **Frame:** as a click approaches, the camera dives toward the pin until a single strand of
  ink fills the frame like a glowing filament, the pin a bright bead beside it.
- **Moves:** slow motion. Near the crossing the drawing near the pin is almost a straight
  segment (p ≈ p'(z_0)(z - z_0) near a zero z_0), so we see one filament sweep across the bead.
  At the instant of contact the bead flares; the strand passes; a new full rainbow appears in
  the ink. Pull back out to the whole drawing, one more loop now enclosing the pin.
- **Proves:** the only way to change the loop count is for the drawing to pass through the pin,
  and the drawing passing through the pin means p(z) = 0 for some z on the circle: a zero. This
  is the hinge of the whole proof, so it is the shot that gets the slow motion.

### P6. The boss arm (who is longest?)
- **Frame:** the arm chain alone, no ink. Above it, a bar for each arm's length |a_k| R^k,
  each bar in its arm's colour (colour ties symbol to object), on a log scale so all fit.
- **Moves:** as the knob turns, the bars race: a_0's bar (flat, never grows) is tallest at
  first; the z^n bar (steepest) overtakes everyone at large R. When one arm is longer than all
  the others put together, it gets a crown and the drawing visibly "obeys" it.
- **Proves:** small R: the constant arm is longer than all the rest together, so the pen can
  never reach the pin: 0 loops. Large R: the z^n arm is longer than all the rest together, so
  the pen follows it round n times: n loops. (This is the dog-on-a-leash lemma, P9.)

### P7. Two planes, one ink (spirograph beside domain colouring)
- **Frame:** left half, the z-plane in domain colouring of p (hue = direction of p(z), the
  same colour wheel as the ink), with the circle |z| = R drawn as a white ring and a moving dot
  on it. Right half, the w-plane: the spirograph with its pin.
- **Moves:** the dot runs round the ring on the left while the pen draws on the right; the ring
  takes on, point by point, the exact colours of the ink. Turn the knob: the ring expands on the
  left; on the right the drawing breathes. Whenever the ring touches a pinwheel point (where
  all colours meet), the right-hand drawing passes through the pin, the same frame.
- **Proves:** the zeros of p are the pinwheels of the colouring, the circle passing over one is
  the drawing passing over the pin, and "loops of the ink" = "rainbows round the ring" = zeros
  inside the ring. The simple argument principle, seen, not stated as a contour integral.

### P8. The loom (all drawings at once, stacked in 3D)
- **Frame:** a slow 3D orbit. Each knob setting's drawing is stacked at height R above the
  w-plane, forming a glowing woven sheet (a tube that widens and twists upward). The pin
  becomes a vertical needle of light through the middle.
- **Moves:** the camera circles; the sheet is drawn bottom to top as R grows. Where the sheet
  passes through the needle, a bright stitch lights up: one stitch per zero, at height |z_0|.
  At the top the sheet wraps the needle n times; at the bottom it does not touch it.
- **Proves:** the whole proof in one picture: the sheet starts off the needle and ends wrapped
  n times round it, so it must be pierced, and counting piercings (with multiplicity) gives n.
  Also the breathtaking candidate (showcase segment): it is true and the video explains it.

### P9. Dog on a leash
- **Frame:** literal and silly first: a glowing walker (the tip of the boss arm) circles a lamp
  post (the pin) n times; a dog (the pen) on a leash (all the other arms joined) runs about.
- **Moves:** shorten and lengthen the leash. While the leash is shorter than the walker's
  distance to the post, the dog cannot get to the other side of the post, and loops exactly as
  many times as the walker. Let the leash grow too long and the dog can wrap the post the
  wrong way.
- **Proves:** if the extra arms together are shorter than the boss arm, the pen loops as many
  times as the boss arm (Rouché's theorem in costume; name it only if it earns its place).

### P10. The rubber band on the nail
- **Frame:** the drawing redrawn as a taut glowing rubber band, the pin as a nail.
- **Moves:** try to wiggle the band off the nail without lifting it: it slides, stretches,
  never comes off. Then lift a strand over the nail: snap, one fewer loop.
- **Proves:** the loop count is a property that survives every smooth wiggle that avoids the
  pin. A ten-second intuition pump before P5's real thing.

### P11. Watchers at the roots (why each zero inside is exactly one loop)
- **Frame:** the z-plane with the zeros as small glowing beads, the moving point on the circle,
  an arrow from each bead to the point. On the right, the product of the arrows (the drawing).
- **Moves:** as the point goes round, each bead inside the circle turns its arrow a full turn;
  beads outside sway and return. Angles add when you multiply, so the drawing's total turn is
  the number of beads inside.
- **Proves:** loops = zeros inside, by p(z) = a_n (z - z_1)...(z - z_n). Caution for the
  weavers: this picture *assumes* the zeros exist, so it is a check or an after-proof bonus
  ("now that we know they exist, here is why each one is worth exactly one loop"), never the
  proof itself. It is the only place multiplicity has a clean picture (two beads at one spot).

### P12. The toy that cannot exist (where the costume breaks)
- **Frame:** a photoreal-ish (still dark, glowing) real spirograph: a ring gear, a wheel, a pen
  hole. Next to it, our idealised linkage.
- **Moves:** the knob turns on our linkage; the real toy is asked to follow, and its gears would
  have to grow at different rates (arm k by R^k): the wheel visibly stretches like rubber and
  the shot gives up with a comic wobble.
- **Proves:** a real spirograph is one frozen knob setting of a two- or three-arm machine. The
  idea needs arms whose lengths change at different rates. Says where the look breaks, honestly.

## 4. Ways of seeing each insight

**Winding number (from the picture, then named)**
1. Count full rainbows in the ink (P2).
2. Count the full head-turns of the pin's-eye camera (P3).
3. Shine a lighthouse beam from the pin in one fixed direction; count the pen's crossings,
   anticlockwise +1, clockwise -1 (a clicker that adds and subtracts).
4. Tie a string from pin to pen; after one lap, pull it taut and count the wraps.

**"It can only change through the pin"**
1. The rubber band and the nail (P10).
2. The slow-motion filament sweep (P5).
3. The loop counter as an odometer whose wheels only roll when a flash happens at the pin.
4. The loom's stitches (P8): every change in wraps is a stitch through the needle.

**Small circle -> 0 loops**
1. The constant arm as a stake: the pen is tethered far from the pin and only wobbles (P6).
2. The drawing hatches as a tiny circle beside the pin, nowhere near it (P4 at R ≈ 0).
3. The ink stays one colour family: never a full rainbow (P2).
4. The domain colouring: a tiny ring sits inside one colour patch (P7).

**Huge circle -> n loops**
1. The boss arm with the crown (P6).
2. The dog and the walker (P9).
3. Zoomed far out, the drawing is n fat loops, the smaller arms just a shimmer on its line.
4. The ink runs n full rainbows; the pin-camera spins n times.

**Each arm k turns k times**
1. Number the arms by colour and give each a tick mark; at the end of one lap, arm k's tick
   has passed the top k times (a little counter on each pivot).
2. The sound: arm k is the k-th harmonic (see Heard).
3. The callback: z^k turns k times as fast as z, from the viewer's own list.
4. Freeze-frame at t = 1/k of a lap: arm k has just finished its first turn.

## 5. The math (a few named results, each earned by a picture)

1. **Polynomial on a circle = chain of spinning arms:** p(Re^{it}) = Σ a_k R^k e^{ikt}.
   Earned by P1; colour of each term = colour of its arm.
2. **Winding number** (loops of the drawing round the pin). Earned by P2/P3; named after.
3. **Loops can only change when the drawing passes through the pin** (continuity: a whole
   number that varies smoothly is constant). Earned by P10 and P5.
4. **Dog on a leash (Rouché, if named):** |rest| < |boss| on the circle ⇒ same loops as boss.
   Earned by P9 and P6. The inequality |a_n| R^n > |a_{n-1}| R^{n-1} + ... + |a_0| written as
   bars.
5. **Argument principle, the simple form:** loops of p on |z| = R = number of zeros inside.
   Earned by P7 (pinwheels) and P11 (watchers).
6. **Fundamental theorem of algebra (Gauss, 1799; his proof also had a gap a careful viewer
   would like hearing about):** every degree-n polynomial has n zeros, counted with
   multiplicity. Earned by P8, the loom.
7. **Conjugate pairs:** real coefficients ⇒ zeros come as z, z̄ with equal modulus ⇒ the count
   jumps by two. Earned by the double flash in z^5 + 3z^2 + 1 and z^2 + 1.
8. **Callback, written beside:** quadratic formula for z^2 + 1 gives ±i, the same two points the
   double flash at R = 1 lands on.

## 6. Cases to test it on (come back to the same picture with new cases)

1. **z^2 + iz + 1** (zeros at radii 0.618 and 1.618, golden ratio): single clicks, 0 -> 1 -> 2.
   The cleanest first case: two spinning arms and a crank.
2. **z^3 + (1-i)z + 1**: zero radii 0.693, 1.000, 1.443; three single clicks, evenly spaced
   enough to anticipate each one ("predict where the next click comes").
3. **z^5 + 3z^2 + 1** (the brief's): 0, 2, 4, 5: two double clicks then a single one. The
   prediction game: "five loops at the end, two came at once; why?" -> conjugate pairs.
4. **z^2 + 1**: 0 -> 2 at R = 1, both strands crossing the pin in the same frame, opposite
   sides of the drawing. The "x^2 + 1 has no roots" opener paid off.
5. **z^n - 1** (say n = 6): all n zeros on |z| = 1, so at R = 1 the drawing passes through the
   pin n times in a single frame: a starburst, every strand touching at once. Showpiece.
6. **(z - 1)^2**: a double zero. The drawing touches the pin with a pinch (cusp-like kiss)
   rather than a clean crossing, and the count jumps by two at once: multiplicity seen.
7. **A constant**: no spinning arms; the pen never moves; 0 loops forever. "Degree 0 has 0
   roots": the theorem's smallest case, and the reason "non-constant" is in its statement.
8. **Breakers** (where the picture must fail, and does):
   - **|z|^2 + 1**: the "arm" z z̄ has length R^2 but spins at speed 0 (z turns forward, z̄
     backward). The pen sits still at R^2 + 1; never loops; never zero. Shows the arms must all
     spin the same direction.
   - **z̄ (an arm spinning backwards)**: loops −1. A backwards arm counts negatively; polynomials
     in z have none.
   - **e^z = 1 + z + z^2/2 + ...**: infinitely many arms, no single boss at any R; the drawing
     never wraps the pin at all (e^z has no zeros). Shows finiteness matters.

## 7. Connections

1. **Fourier / epicycles:** a polynomial on a circle is a finite Fourier series with only
   positive frequencies; the famous "draw anything with epicycles" videos are the same machine.
   Here the machine is used backwards: not to draw a picture, but to count zeros.
2. **Ptolemy's planets:** looped orbits seen from Earth (retrograde loops) are spirograph
   curves; the pin is Earth. A one-shot visual rhyme.
3. **Signals and EE (the person's own road):** the Nyquist stability criterion counts
   encirclements of a point by a drawn curve: the same winding, in a control engineer's coat.
   The person did argument-principle proofs in EE; a viewer with intro signals can be told it
   exists in one line.
4. **ODEs:** characteristic polynomials: "every linear ODE of order n has n exponential
   solutions e^{rt}" quietly needs the fundamental theorem. The viewer's own course leaned on it.
5. **Linear algebra:** every n x n matrix has n eigenvalues (counted with multiplicity) because
   det(A − λI) is a degree-n polynomial: the toy is why.
6. **Domain colouring** (prism look): the colour wheel on the plane is the ink colour on the
   drawing; one picture, two sides.

## 8. Things that can be heard

1. **Arms as harmonics:** arm k sounds at k times a base pitch with loudness |a_k| R^k. At tiny
   R only a_0 (DC, silent) and a whisper of the fundamental; as the knob turns the timbre
   brightens and the n-th harmonic takes over. The knob is literally a brightness control.
2. **The click:** each time a strand passes the pin, a bell rings; its pitch steps up the scale
   with the new loop count (0, 1, 2, ... a rising arpeggio over the whole knob sweep; the
   conjugate-pair double click is a dyad, two notes at once).
3. **The proximity hum:** volume swells as the drawing's closest point nears the pin (1/distance
   to the pin), so the viewer hears a click coming before it lands.
4. **The ratchet:** the loop counter is a mechanical odometer that clicks only at crossings and
   is silent in between: the sound of "it cannot drift".
5. **The breakers sound wrong:** |z|^2 + 1 is a held note that never changes; e^z is a smear
   with no top harmonic.

## 9. Transitions (one animation becomes the next; no hard cuts)

1. **Arms -> ink:** the arms dim to ghosts and the finished drawing stays, brightening; the pin
   is the anchor across the cut.
2. **Ink -> domain colouring:** the drawing's colours lift off it and flow backwards through the
   arm chain onto the circle |z| = R in a new left-hand plane, which then floods with colour
   outwards from that ring (the colouring grows out of the ink).
3. **Whole drawing -> passage:** the camera dives into the pin as a click approaches (P5) and
   pulls back out to the whole drawing after.
4. **Breathing camera:** the drawing grows ~300x over the knob sweep (z^5 + 3z^2 + 1, R = 0.3 to
   3). Options: a camera that zooms out to keep the drawing framed (the arms then look like they
   shrink: honest about scale), or a radial squash lens r ↦ r / (1 + r) about the pin, which keeps
   every angle and so every loop count exactly, and is stated as such once.
5. **One knob setting -> all of them:** the breathing drawing leaves a ghost at each R; tilt the
   camera up and the ghosts are stacked into the loom (P8).
6. **Loom -> ledger:** pull straight down from above the loom; the stitches project onto the
   domain colouring as the n zeros, each lighting in turn; the ledger reassembles.
7. **Toy -> real toy:** from our linkage at a frozen R, morph the arms into the gears of a real
   spirograph that draws the same curve, then try the knob (P12).

## 10. Endings

1. **The dare answered:** back to "build one that dodges the pin". Let the viewer's polynomial
   (any coefficients, shuffled live) run the knob sweep; the clicks always count up to n. Ledger
   on screen: 0 loops small, n loops large, change only through the pin ⇒ n zeros.
2. **The sonar ping:** on the domain colouring, the ring expands from the origin like a ripple;
   each pinwheel flashes and rings as the ripple passes it (the arpeggio of 8.2); the last note
   is the n-th, and the ring keeps going into darkness, silent: there are no more.
3. **The loom from above at night:** the slow orbit of P8 as the final held shot, the needle
   pierced n times, the music forward.
4. **The starburst:** z^n − 1 at R = 1, every strand through the pin at once, the roots of unity
   lighting the circle; it pays forward to anything about the FFT or roots of unity.
5. **The honest toy:** a real spirograph drawing on paper, with one line spoken: this one is
   frozen at a single R; give it a knob and it proves the theorem.
6. **The callback chain:** the ledger, then the viewer's own courses written beside it: n roots of
   the characteristic polynomial (ODEs), n eigenvalues (linear algebra).

---

## Notes for the weavers (craft, not decisions)

- **The unforgettable shot** is P5 inside P4: the drawing breathing as the knob turns, and the
  slow-motion filament sweeping across the pin with a flare and a bell. Everything else sets it
  up or counts it. P8 (the loom) is the showcase candidate if the video wants one held segment.
- **Hue must mean one thing.** If the ink is coloured by direction from the pin (P2), arms cannot
  also use the colour wheel; give arms their own muted identity colours (and their terms in the
  equation the same colours), and keep the full wheel for direction only.
- **Single clicks first, double clicks later as a surprise** (the brief's correction): open on a
  complex-coefficient case (z^2 + iz + 1 or z^3 + (1-i)z + 1), then let z^5 + 3z^2 + 1 or z^2 + 1
  produce a double click the viewer did not predict, and pay it off with conjugate pairs.
- **The scale problem is real** (~300x growth): decide early between zoom-out and the radial
  squash lens; the lens is honest because winding depends only on angle round the pin, and that
  sentence is itself a nice teaching beat.
- **P11 assumes the zeros exist.** Keep it after the proof, never as the proof.
