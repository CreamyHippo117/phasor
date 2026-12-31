# Engines (step 1)

Run: /scene-play, deep, no topic given (2026-12-31). Interests from TASTE.md and the
conversation: acoustics and directivity (directional-hearing headphones), complex analysis
and domain colouring (the prism look), signal processing, 2swap (billiards, a Connect 4 bot
run in block-game redstone), fun first. No earlier plans/*.play.md.

Each engine: "X because Y", and its surprise.

E1. **Many private beams from one array.** N speakers in a row can send N different signals
in N directions with no crosstalk at the beam centres, because each beam's loudest direction
is exactly every other beam's silence (the beam weights are the rows of the DFT matrix).
Surprise: one table of speakers, many private channels. (acoustics; the person's interest)

E2. **A game solved by one bit-rule, no search.** Nim (piles of objects; take any number from
one pile; whoever takes the last wins) is won by making the XOR of the pile sizes zero,
because from XOR zero every move makes it nonzero, and from nonzero some move makes it zero.
Surprise: a whole game tree collapses to a parity rule a machine with no memory can follow.
(combinatorial games; the Connect 4 spirit)

E3. **Counting hidden zeros from the fence.** The number of zeros of a polynomial (or
analytic function) inside a closed loop equals how many times its colour wheel turns as you
walk the loop once, because each zero inside adds one full turn of phase and each zero
outside adds none. Surprise: you can count what is inside without ever looking inside.
(complex analysis; the domain-colouring look the person loves)

E4. **Two rules, chaos, then a highway.** Langton's ant (white: turn right; black: turn left;
flip the square; step) makes about 10,000 steps of chaos and then builds a straight diagonal
highway with period 104 forever, from an empty grid, because (nobody knows: it is observed,
not proved, that it always ends in a highway). Surprise: order from nowhere, and an open
problem a child can run.
(cellular automata; simple rules)

E5. **Fast looks slow or backwards.** A wheel filmed at 24 frames a second can appear to
spin slowly backwards, because a sampled rotation of f turns per second is indistinguishable
from f − 24k turns per second for any whole k (sampling folds frequencies). Surprise: your
eyes (and every digital recording) can be lied to exactly, and the lie is predictable.
(sampling, signal processing)
