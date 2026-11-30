# Brief: directivity (shared by every agent in this run)

## The idea

A start-to-end explanation video of **directivity**: why a source (or a listener, or a microphone) sends or hears sound more strongly in some directions than others; why big sources make beams and small ones don't; how a set of sources can be steered; how much directivity is possible. It is not a single theorem to prove; it is the whole idea explained from scratch to a real understanding.

Leads from the consult (possible endings among many, not the target):
- "Why big sources beam": a sum of phasors from across the source; the array factor
  sin(Nψ/2)/(N sin(ψ/2)); the beam is about λ/L wide; steering, and the piston, come out of the same sum.
- The directivity factor D = 4π·I_max / ∫ I dΩ (peak over average), and what limits it (≈ 2L/λ for a line, ≤ N for N
  half-wavelength-spaced elements; superdirectivity, and why it costs so much).

**The person's own motive:** they want to build **directional-hearing headphones** (hearing
sound from a chosen direction). Anything in that direction is welcome and useful to them:
reciprocity (a transmit pattern is also a receive pattern, so a mic array listens in a
beam), delay-and-sum and differential microphones (two omni mics making a cardioid),
endfire versus broadside, how small an array can be for a given directivity and frequency,
superdirectivity and its noise cost, the head itself as a directional baffle (interaural
time and level differences, HRTFs), what array fits on a headband or two earcups. A video
need not be about headphones; but note any idea that would help them build one.

## The viewer

Knows (introductory level, literally: a student just finished these courses):
- ODEs: e^(rt), characteristic equations, the integrating factor, oscillators, complex
  exponentials as solutions, Euler's formula e^(iθ) = cos θ + i sin θ.
- Linear algebra: vectors, dot products, matrices, eigenvectors, change of basis.
- Signals and Fourier transforms: a signal as a sum of sinusoids, the Fourier transform,
  spectra, convolution basics. **Do not belabor the Fourier transform**; they have it.

Must be introduced in the video when used: waves and wave physics (wavelength, speed of
sound, wavefronts, phase delay over a path, superposition in space, far field, intensity,
1/r spreading, dB), and anything acoustical.

## Math on screen

Derivations line by line, each step paired with a change in the picture. (At path stage:
of the five final paths, one should be mostly narrative, with key results on screen and
more beauty; the other four derive line by line.)

## Feel

Calm and playful. Length follows the spine; no ceiling given.

## House rules

Read these before working, they are binding:
- `kit/TASTE.md` (the person's taste; outranks everything).
- `kit/skills/scene-plan/SKILL.md`, sections "House rules", "Math on screen" and
  "Introduce, then use".

What phasor already draws here (only the phasor expert needs this): `ac.Directivity`
(polar patterns: line array with steering, baffled piston, cardioid), `ac.PhasedArray`
(beamforming field with phase delays), `ac.Interference` (field of point sources),
`ac.Doppler`; see `docs/ai/API.md`, `kit/examples/INDEX.md` if present, `examples/`.
