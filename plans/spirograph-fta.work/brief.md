# Brief: a spirograph proves the fundamental theorem of algebra (shared by every agent)

## The idea

From a `/scene-play` card the person picked (`plans/fun-first.play.md`, a beat of card 1;
`plans/fun-first.play/fit.md`): **a spirograph proves the fundamental theorem of algebra.**
Walk a polynomial p(z) = a_n z^n + ... + a_1 z + a_0 round a circle |z| = R: each term is an
arm spinning at its own speed (the z^k arm turns k times per lap), and the pen at the end of
the chain of arms draws the curve p(Re^{it}). The number of times the drawn curve loops round
the centre pin counts the zeros inside the circle. On a tiny circle the constant arm is
longest and the pen loops 0 times; on a huge circle the fastest arm (z^n) is longest and the
pen loops n times. Turn a "radius knob" up slowly: the loop count can only change when the
curve passes through the pin, i.e. when the circle passes over a zero, so there are zeros,
and counting the jumps gives n of them.

Checked facts and a correction from the fit test (fit_checks.py there):
- z^5 + 3z^2 + 1 loops 5 times on |z| = 3 and 0 times on |z| = 0.3.
- With **real** coefficients, complex zeros come in conjugate pairs with equal modulus, so
  the count jumps by **two** at once (z^5 + 3z^2 + 1: 0, 2, 2, 5 at R = 0.3, 0.8, 1.2, 3; zero
  radii 0.575 x2, 1.415 x2, 1.509). Use complex coefficients for single jumps, or make the
  double jump a beat.
- A real spirograph has fixed gear ratios and no radius knob: the look is an idealised
  linkage of arms whose lengths |a_k| R^k change with R. Say where the look breaks.

The look's role is **vehicle** (it carries the idea from start to end). It is the person's
choice: brainstorm how it teaches and where the beautiful breakdown goes, not a replacement.
Fun is a goal alongside teaching (the person's 2026-12-31 taste: fun first, beauty later).

The person's own background (not the viewer's): has done the Liouville and argument-principle
(line integral) proofs at university, from an EE class that branched from complex analysis.
Other routes up the same mountain may appear, but the video is for the viewer below.

Do not decide where the video ends; destinations are for the brainstorm to find.

## The viewer

Knows (introductory level, literally):
- Intro ODEs: e^(rt), Euler's formula e^(iθ) = cos θ + i sin θ.
- Intro linear algebra.
- Complex numbers as arrows: adding is tip to tail, multiplying rotates and scales,
  e^(iθ) is the unit arrow at angle θ, z^k turns k times as fast as z.
- Polynomials, degree, roots; x^2 + 1 has no real roots; the quadratic formula.
- Signals and Fourier at an introductory level (helpful, not required).

Does NOT know: complex analysis, contour integrals, analytic functions, the argument
principle, winding number (must be introduced from the picture), Liouville, Rouché,
continuity arguments stated formally, topology.

## Math on screen

The person's words: "a few named results, but the essentials stay on screen for when they are
NECESSARY. go look at how 2swap and 3b1b use text on screen and you'll see". Research on how
they do it: `plans/spirograph-fta.work/text_on_screen.md` (read it if present). Not line-by-line
derivations; a few named results, built from the picture, kept on screen when needed.

## Feel

Playful. Fun first; the beautiful breakdown comes after the toy has won the viewer.

## House rules

Binding: `kit/TASTE.md` (newest lines win where they conflict with older ones), and in
`kit/skills/scene-plan/SKILL.md` the sections "House rules", "Math on screen" and
"Introduce, then use", read in the light of the "Math on screen" line above.
