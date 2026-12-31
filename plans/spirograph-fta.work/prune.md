# Prune: 21 to 5

Seven fresh judges (content x2, beauty, intuition, cohesiveness, immersion, simulated viewer,
and fun, the sixth judge for a /scene-play card); files in judges/.

| path | total | cont | beau | intu | cohe | imme | view | fun |
|---|---|---|---|---|---|---|---|---|
| A2 | 61 | 9 | 9 | 9 | 7 | 6 | 6 | 6 |
| A1 | 58 | 7 | 7 | 7 | 7 | 8 | 6 | 9 |
| C7 | 58 | 9 | 6 | 7 | 8 | 6 | 7 | 6 |
| A7 | 57 | 7 | 7 | 7 | 8 | 8 | 5 | 8 |
| C1 | 57 | 6 | 5 | 8 | 9 | 7 | 7 | 9 |
| C2 | 56 | 8 | 6 | 8 | 7 | 6 | 6 | 7 |
| A5 | 55 | 6 | 6 | 6 | 8 | 8 | 7 | 8 |
| B7 | 55 | 8 | 6 | 8 | 7 | 6 | 7 | 5 |
| (rest) | <= 54 | | | | | | | |

## The five kept (best that are still unlike one another)

- **A2** "0 loops here, 5 there: what happened in between?" -> every crossing adds one loop per
  zero and none can take one away (near a zero the machine only turns and stretches); spot an
  impostor drawing. Top on content, beauty and intuition.
- **A1** "I bought a Spirograph to film this, and it can't do it" -> the same shop toy, moved into
  the plane of one coefficient, counts the zeros. Top on fun.
- **C7** "Who promised your ODE course n roots?" -> the gear train is the ODE's matrix. Top on
  content (B3 is its near-duplicate and is dropped).
- **C1** "Let's build a polynomial with no roots, on purpose" (a quest you keep losing) -> the
  theorem's fine print is exactly the list of cheats that work. Top on fun and cohesiveness.
- **C2** "No formula for degree five: find all five roots using only the toy" (a quest that wins)
  -> the proof is a program that always halts. Chosen over A7 (57), which leans on root shuffling
  close to 2swap's Quintic; A5 overlaps C1 (fine print word by word).

Shared gaps every developer must close (simulated viewer, content judge): show *why* the biggest
arm wins (the Venus wedge, fields weave 1); give "the count changes only at the pin" its own
picture and a checkable continuity sentence ("a step shorter than your distance to the pin can't
jump over it"), plus one sentence that the rigorous form stays out; prove exactly n (det > 0 so
every crossing adds, with z-bar as the impostor; or divide out a root; or counts that add over cut
loops). Claims to fix: C4/C-paths "forwards so only climbs" (the reason is det > 0); "more than 2n
samples" is necessary, not sufficient; mention the gap in Gauss's 1799 proof if it is used; np.roots
uses eigenvalues of the companion matrix (not the other way round).
