# Directional-hearing headphones: design notes

Merged from the "for the headphones" branches of the 16 round-1 files in `round1/`. These are
engineering notes for building the device, not a video plan.

**How the numbers were checked.** Every number below was recomputed with the scripts in
`headphones_checks/` (run with `uv run python headphones_checks/<name>.py`). Speed of sound
c = 343 m/s. "Free field" means mics in empty space. "Sphere model" means a rigid sphere of
radius 8.75 cm for the head, with the cup mics 2 cm off its surface (r = 10.75 cm). The
scattering is solved exactly in series. The cups and pinnae are not modelled, and the model
was checked against the free field as the sphere shrinks to nothing. Anything taken from the
lenses that could not be computed is marked **(unverified)**. Where lenses disagreed, the
disagreement and the computed answer are given. DI = 10·log10(D). Against diffuse babble the
SNR gain of a beam equals its DI.

---

## 1. The physics limits, in one page

**Size against wavelength.** The useful quantities are k = 2πf/c and the product ka (or kd,
kL). λ is 34 cm at 1 kHz, 8.6 cm at 4 kHz and 4.3 cm at 8 kHz. Everything that fits on a head is
under about one wavelength across the speech band, so the array is "small". At these sizes
the long-array formulas stop being reliable.

**Ceilings.**
- *Normal (non-superdirective) ceiling* ≈ (ka + 1)², where a is the radius of the smallest
  sphere around the array. For the whole head (a = 9 cm) this is 3.0 / 5.2 / 8.5 / 12.7 / 17.6 /
  23.0 dB at 0.25 / 0.5 / 1 / 2 / 4 / 8 kHz. For the earcup mics (a = 10.75 cm) it is 3.5 /
  6.0 / 9.5 / 13.9 / 19.0 / 24.5 dB. For one earcup alone (a = 4 cm) it is 4.8 dB at 1 kHz and
  11.9 dB at 4 kHz. This is a soft ceiling: you can beat it with superdirective weights, but
  only by paying in noise. In the sphere model, 4 cup mics reach 8.9 dB at 1 kHz, above the
  a = 9 cm figure of 8.5 dB, at a white-noise gain of −5 dB.
- *Element-count ceilings.* Broadside or any steering with spacing λ/2: D = N (8 mics → 9.0 dB).
  An endfire line with optimal weights as kd → 0: D → N². That gives 2 mics 6.0 dB, 3 mics
  9.5 dB, 4 mics 12.0 dB (computed). With first-order (two-mic) patterns of the form
  a + (1−a)cosθ: cardioid D = 3 (4.8 dB), supercardioid 3.73 (5.7 dB), hypercardioid 4
  (6.0 dB, the maximum).
- *Long-array rules* (L ≫ λ): broadside D ≈ 2L/λ, endfire D ≈ 4L/λ. At head sizes these are
  only rough guides (the next bullet shows why).

**Disagreement (cross-head D).** analyst.md and physicist.md used 2L/λ for the ear-to-ear
line: D ≈ 1 at 1 kHz and ≈ 4 at 4 kHz. hearing_engineer.md used the exact two-mic formula:
D ≈ 2 at 1 kHz. Computed with D = 2/(1 + sin kd / kd), d = 18 cm: 1.06 / 1.25 / 2.10 / 2.49 /
1.91 / 1.92 at 0.25 / 0.5 / 1 / 1.5 / 2 / 4 kHz. **Two mics can never do much better than 2
broadside.** The 2L/λ ≈ 4 at 4 kHz is right only for a *filled* 18 cm line (an exact
continuous line gives 4.4). Even then 2L/λ underestimates at low frequency: it gives 1.05 at
1 kHz where the exact value is 1.32.

**Endfire beats broadside for the same length.** 8 mics on 15 cm (free field), delay-and-sum:

| band | endfire DAS | broadside DAS | endfire, WNG ≥ 0 dB | broadside, WNG ≥ 0 dB |
|---|---|---|---|---|
| 1 kHz | 3.4 dB | 1.1 dB | 9.4 dB | 3.2 dB |
| 4 kHz | 9.0 dB | 6.2 dB | 14.2 dB | 6.9 dB |

(textbook_writer.md's 9.4 dB at WNG ≥ 0 and 11.3 dB at WNG ≥ −10 dB for this line, at 1 kHz,
were reproduced.) Ordinary endfire delay-and-sum gives D = N at λ/4 spacing, so it reaches D = N
in half the length that broadside needs. The lesson: **line the mics up along the look
direction** (front to back on the cup, along a glasses temple), not across the head.

**Superdirectivity and its price.** Small endfire arrays get their directivity by subtracting
nearly equal signals. The cost is measured by the white-noise gain, WNG = |wᴴa|²/‖w‖², taken
relative to one omni mic. It is the SNR change against noise that is uncorrelated between mics:
self-noise, wind, and also capsule mismatch. For a two-mic delay-and-subtract cardioid with
spacing d:
- on-axis signal = 2 sin(kd) relative to one mic, so −6 dB/octave toward the bass;
- noise gain after EQ = 1/(2 sin² kd), which is 3 dB worse than the signal loss;
- a hypercardioid costs a further ≈ 3.5 dB at small kd (WNG ≈ (kd)²/(2·0.75²)).

| spacing | 250 Hz | 500 Hz | 1 kHz | 2 kHz |
|---|---|---|---|---|
| 1 cm, cardioid noise gain | +23.8 | +17.8 | +11.8 | +5.9 |
| 1.2 cm, cardioid / hyper | +22.2 / +25.7 | +16.2 / +19.7 | +10.2 / +13.7 | +4.4 / +7.8 |
| 2 cm, cardioid / hyper | +17.8 / +21.3 | +11.8 / +15.3 | +5.9 / +9.3 | +0.6 / +3.5 |
| 3 cm, cardioid | +14.3 | +8.3 | +2.6 | −2.0 |

All values are dB. **Disagreements resolved.** The lenses quote three different quantities:
the signal loss 2 sin kd (phasor_expert.md: −15 dB at 500 Hz for 1 cm), the noise gain
(probabilist.md and musician.md: ≈ 18 dB), and the hypercardioid value. analyst.md's "−16 dB WNG
at 500 Hz for 1.2 cm, hypercardioid" is the *cardioid* figure; the hypercardioid figure is
−19.7 dB. geometer.md's "2 cm at 500 Hz loses ≈ 18 dB" is too high: it is 11.8 dB for a
cardioid and 15.3 dB for a hypercardioid; 18 dB is the 1 cm cardioid value. Mic mismatch acts
like extra uncorrelated noise scaled by 1/WNG (probabilist.md). Monte Carlo confirms this:
with random 0.5 dB / 3° errors per mic, the mean rear leakage equals σ²/WNG to within 0.1 dB.

**The head as a baffle (sphere model).** The head starts to matter at ka = 1, which is 624 Hz
for a = 8.75 cm (several lenses say "≈ 600 Hz"; verified). For a single mic on the side of the
sphere:
- ILD for a source at 90° is 1.8 / 2.8 / 3.9 / 4.7 / 6.1 dB at 0.5 / 1 / 2 / 4 / 8 kHz.
- Its DI toward its own side is 1.9 to 3.2 dB above 500 Hz. **Its DI toward the front is about
  0 dB:** −0.7 to −0.2 dB in every band for a mic on the surface. A cup mic 2 cm off the
  surface gets −0.7 to +0.2 dB up to 2 kHz and about +2 dB at 4 to 8 kHz.

**Disagreement.** Several lenses (analyst, geometer, physicist, twoswap_student) say the head
gives "several dB of free directivity above ~600 Hz". In the sphere model that is true only
*toward the side of that ear*, not toward the front. Real heads with pinnae give larger ILDs
than a sphere (often quoted up to ~20 dB at high frequency, **unverified**), and pinnae add some
front/back difference (**unverified magnitude**). The practical consequence: the head does not
give a forward beam by itself. Its main value is a free left/right separation.

**Cone of confusion.** Any line of mics, your two ears included, responds only to the angle
from its own axis. Every direction on a cone around the axis gives the same delays, so front
and back are mirror images. For an ear-to-ear line, front 30° and back 150° are the same
source. The maximum ITD is d/c = 510 µs for 17.5 cm in free field. The Woodworth sphere formula
gives (a/c)(π/2 + 1) = 656 µs. A mic combination without delays or frequency-dependent filters
has |f(û)| = |f(−û)| (geometer.md), so it cannot reject the back. To break the symmetry, use a
second axis (front/back mics on each cup), the head's asymmetry, or head movement (archivist.md:
Wallach).

**Spatial aliasing.** With delay-and-sum, grating lobes appear above c/(d(1 + |sin θ0|)), where
θ0 is the steering angle from broadside (musician.md; this is the standard rule). Steered
anywhere, including endfire, the limit is c/(2d): 2 cm → 8.6 kHz, 2.14 cm → 8.0 kHz,
4.3 cm → 4.0 kHz, 5 cm → 3.4 kHz, 7 cm → 2.45 kHz. A fixed broadside beam only needs c/d.
**Disagreement:** for the 18 cm ear-to-ear pair, phasor_expert.md and combinatorialist.md say
"aliases above 953 Hz", while twoswap_student.md says "grating lobes above 1.9 kHz". Both are
right: 953 Hz (d = λ/2) applies to steering anywhere, and 1906 Hz (d = λ) to the fixed
broadside beam. story.md's "λ/2 = 9 cm at 1.9 kHz, the spacing is half a wavelength" mixes
the two up: at 1.9 kHz the 18 cm spacing is one full wavelength.

**Near field.** The far-field distance is 2L²/λ. For L = 18 cm it is 0.19 / 0.38 / 0.76 /
1.51 m at 1 / 2 / 4 / 8 kHz. For L = 20 cm at 4 kHz it is 0.93 m. For a 2 cm cup pair it is
under 2 cm at every frequency.

**Disagreement.** analyst.md says a talker at 1 m is in the far field "for speech
frequencies". physicist.md, dynamicist.md and textbook_writer.md say they are inside it at high
frequency. Both are partly right: for an ear-to-ear aperture, 1 m is far field up to about
5 kHz and near field above. 2L²/λ is a conservative criterion. Focusing (spherical delays) is
an option for the across-head part at high frequency, and is irrelevant for the cup pairs.

---

## 2. Geometry options and expected directivity

The table gives DI in dB toward the front (sphere model / free field). The weights are
superdirective, w = (Γ + μI)⁻¹a, with μ chosen so that WNG ≥ −10 dB. These are **ideal-model
upper bounds**: they assume perfect calibration, diffuse noise and no cup scattering.

| geometry | 250 Hz | 500 Hz | 1 kHz | 2 kHz | 4 kHz | 8 kHz |
|---|---|---|---|---|---|---|
| one cup mic, no processing | −0.2 / 0 | −0.7 / 0 | −0.1 / 0 | 0.2 / 0 | 1.9 / 0 | 2.1 / 0 |
| endfire pair on one cup, 2 cm | 2.3 / 1.9 | 4.5 / 3.9 | 5.5 / 6.0 | 6.0 / 5.9 | 6.6 / 5.4 | 5.1 / 3.3 |
| cross-head pair (21.5 cm) | 0.4 / 0.3 | 1.7 / 1.3 | 3.4 / 3.9 | 3.5 / 2.5 | 4.9 / 3.0 | 5.1 / 3.0 |
| **4 mics: 2 per cup** | **4.0** / 3.1 | **7.0** / 6.5 | **8.9** / 8.9 | **8.8** / 8.7 | **9.6** / 8.3 | **8.2** / 6.4 |
| headband arc, 6 mics over the top | 0.4 / 0.3 | 1.6 / 1.1 | 4.2 / 3.9 | 5.4 / 6.0 | 8.6 / 8.3 | 8.8 / 6.9 |
| glasses, 4 mics per temple over 8 cm (crude) | 6.5 / 6.4 | 8.2 / 7.9 | 11.1 / 11.3 | 14.2 / 14.3 | 13.7 / 13.6 | 9.2 / 8.3 |

Notes on the table:
- With a stricter WNG ≥ 0 dB floor (quieter output, less directivity), the 4-mic sphere
  figures fall to 1.4 / 3.7 / 7.1 / 8.8 / 9.6 / 8.2 dB. The floor matters only below 1 kHz.
- *Plain delay-and-sum is useless on the cup pairs* below 2 kHz: 0.0 / 0.0 / 0.2 / 0.8 dB at
  0.25 / 0.5 / 1 / 2 kHz in free field. The cup pairs need differential or superdirective
  weights.
- With calibration errors of 0.5 dB / 3° rms per mic, the 4-mic design keeps
  3.7 / 6.2 / 8.3 / 8.7 / 9.6 dB (250 Hz to 4 kHz, WNG ≥ −10 dB, median of 500 draws). With
  1 dB / 5° it keeps 3.1 / 4.9 / 7.3 / 8.4 / 9.5 dB. Errors hurt mostly below 1 kHz.
- The 2 cm pair falls at 8 kHz because it is near its c/(2d) = 8.6 kHz alias and the
  cardioid's first on-axis notch.
- The headband arc lies in the left-right/up-down plane, so it is front/back symmetric: its
  "front" beam has an equal back lobe. It is a poor choice for "hear what is in front".
- The glasses row is crude: the face and the frame are not modelled. hearing_engineer.md's
  "7–10 dB claimed for hearing glasses" is (unverified) as a product claim, but this model
  says it is plausible.
- **Disagreement (realistic target).** textbook_writer.md proposed a planning figure of "about
  6 dB at 500 Hz to 10 dB at 1–4 kHz". That matches this table for 4+ mics in the ideal model.
  probabilist.md and story.md say hearing-aid directional mics give "a few dB" in real rooms
  (unverified). Real rooms are not diffuse, cups scatter, and keeping binaural cues costs
  something. Treat the table as a ceiling for each geometry, and expect the prototype to
  measure lower. How much lower is unknown until measured.

**Steering away from the front costs a lot on small arrays** (sphere model, WNG ≥ −10 dB):

| target direction | 500 Hz | 1 kHz | 2 kHz | 4 kHz |
|---|---|---|---|---|
| 4 mics, front | 7.0 | 8.9 | 8.8 | 9.6 |
| 4 mics, 45° | 7.6 | 7.1 | 6.7 | 5.2 |
| 4 mics, side | 4.6 | 4.1 | 3.6 | 1.9 |
| one cup pair, side | 1.9 | 2.1 | 1.6 | −5.8 |

All values are dB. An endfire pair cannot be steered to its side, only its null can be moved
(hearing_engineer.md). This model's front and back are mirror symmetric (back = front); a real
head is not. For "a chosen direction", the cheapest steering is to **turn your head**. Next
best is a beam held fixed in the room using an IMU, which keeps it near the array's good axis
for small head turns.

**Options, in order of recommendation.**
1. *Two mics per cup, front/back, 15–20 mm apart, combined as one 4-mic array* (wired through
   the headband). This is the best ratio of directivity to effort, and it is the standard
   binaural hearing-aid layout. 20 mm has 6 dB less low-frequency noise gain than
   10 mm. It aliases above 8.6 kHz, so pass the plain front mic through above about 7–8 kHz.
2. *Per-cup pair only, with no link between cups.* At most 6 dB (hypercardioid) per side,
   simple, and the two ears are processed independently, which keeps cues naturally.
3. *A third non-coplanar mic* (top of the headband) to resolve the cone of confusion without
   relying on the head (geometer.md). It is mostly useful for direction finding, not for a
   forward beam.
4. *Longer forward endfire lines* (glasses temples or a short boom, 4 mics over 6–10 cm): the
   most directive forward option in the model (11–14 dB at 1–4 kHz). It needs a different
   form factor.
5. *The cross-head pair alone, or a broadside headband line:* weak below about 2 kHz and
   front/back ambiguous. Useful only as the left-right part of option 1.
6. *Sparse layouts* (Golomb ruler 0:1:4:6, whose six differences are all distinct, verified;
   combinatorialist.md) help direction finding by correlation. They do not help a listening
   beam, which gets higher sidelobes.

---

## 3. Processing

**The design recipe in one line** (linear_algebraist, geometer, probabilist, analyst agree).
Per frequency band, compute w = (Γ + μI)⁻¹ a₀:
- a₀ is the steering vector *measured on the head* for the look direction;
- Γ is the diffuse-noise coherence. In free field, Γᵢⱼ = sin(k dᵢⱼ)/(k dᵢⱼ). On a head,
  measure it from noise recorded in a reverberant room or from many measured directions;
- μ is the smallest value that keeps WNG above a floor.

Plot D = |wᴴa₀|²/(wᴴΓw) and WNG against frequency, and choose the floor from the mics'
self-noise. Diagonal loading is the single knob between directivity and hiss. Without it the
weights are useless: an 8-mic headband line at 1 kHz gives WNG of about −80 dB or worse (textbook_writer.md
says −108 dB for its geometry; either way, unusable).

**Delay-and-sum.** It is fine only where the aperture is at least about λ: the across-head
part above about 2 kHz. Use *true time delays* (fractional-delay FIR, or per-bin weights in
the STFT), not one phase shift. Speech is broadband, and a phase-steered beam squints with
frequency (dynamicist, musician, analyst). At 48 kHz one sample is 7.15 mm, so a 2 cm pair
spans 2.8 samples. With integer delays it can steer to only 5 directions (combinatorialist).

**Differential / first order** (per cup). Delay-and-subtract: y = x_front(t) − x_rear(t − τ).
- τ = d/c gives a cardioid (null at the back);
- τ = d/(3c) gives a hypercardioid (D = 4).

EQ by +6 dB/octave toward the bass, then roll the directivity off where the WNG floor is hit.
The frequency where the floor is reached:

| WNG floor | cardioid, 1 cm | cardioid, 2 cm | hypercardioid, 2 cm |
|---|---|---|---|
| −10 dB | 1.23 kHz | 616 Hz | 916 Hz |
| −15 dB | 688 Hz | 344 Hz | 515 Hz |
| −20 dB | 386 Hz | 193 Hz | 290 Hz |

**Disagreement:** hearing_engineer.md and dynamicist.md say fall back to omni "below
300–500 Hz", while archivist.md says "below 1–2 kHz for 2 cm". The table resolves it: it
depends on the floor, so on the mics' self-noise and how quiet the room is. For a 2 cm pair
and a −15 dB floor, 350–500 Hz is right.

**Adaptive nulling (MVDR / GSC, or an adaptive back-to-back cardioid).** Replace Γ with the
measured covariance R. N mics can place N − 1 nulls. A null on one loud point interferer can
give far more than the diffuse-field DI against that interferer (analyst, physicist, archivist).
- Constrain the null to the rear half-space so it can never cancel a frontal target.
- Keep diagonal loading for robustness.
- In reverberant rooms MVDR can cancel the target through its own reflections. Freeze
  adaptation while the target talks (voice activity detection), or constrain with relative
  transfer functions measured on the head (hearing_engineer.md; the magnitude of the effect is
  unverified).
- Elko and Pong's adaptive first-order array (archivist.md) is (unverified) as a citation.

**Keeping binaural cues.** A mono beam played to both ears sounds inside the head and throws
away the brain's own spatial unmasking (several dB, **unverified**). This point is unanimous.
Three ways to keep the cues:
1. *Common gain.* Apply the beam as one real gain per time-frequency bin to both ears'
   unprocessed signals (physicist, cinematographer). Every source keeps its ITD/ILD. The SNR
   gain comes from the post-filter, not from a linear beam.
2. *Re-spatialise.* Render the mono beam to each ear with the look direction's HRTF or ITD
   (duality_hunter, analyst, story).
3. *Binaural MVDR.* Two outputs, w_L and w_R, that keep the target's interaural transfer
   function. That it distorts the interferers' cues is (unverified, check the literature).

A cheap complement is to *mix in some unprocessed reference*. For an MVDR beam with DI D mixed
with the reference mic at level η, the gain is SNR = (1+η)²/(1/D + η² + 2η/D). The 2η/D cross
term was verified numerically.

| beam DI | mix at −20 dB | mix at −12 dB | mix at −6 dB | mix at 0 dB |
|---|---|---|---|---|
| 8 dB | 7.8 dB | 7.2 dB | 6.0 dB | 4.3 dB |
| 10 dB | 9.7 dB | 8.7 dB | 7.0 dB | 4.9 dB |

So mixing at −12 dB costs about 1 dB and keeps some natural cues.

**Diffuseness post-filter.** The coherence between left and right is high for a direct source
and low for reverberant babble, so it can drive a Wiener-style post-filter (probabilist.md;
the benefit is unverified).

**Latency budget.** Where outside sound leaks past the cup, the processed copy arrives late
and the two comb-filter.
- Notches fall every 1/latency: 1 ms → 1 kHz, 5 ms → 200 Hz, 10 ms → 100 Hz.
- Peak-to-notch ripple depends on how far below the processed signal the leak is: leak at
  −6 dB → 9.6 dB ripple; −10 dB → 5.7 dB; −20 dB → 1.7 dB; −30 dB → 0.5 dB.

**Disagreement:** musician.md says "under ~1 ms or closed cups", while hearing_engineer.md,
physicist.md and cinematographer.md say "5–10 ms". The computation shows that the comb only
matters where the leak is within about 20 dB of the processed sound. With closed cups that is
mainly the bass, where passive isolation is weak (closed cups give 15–30 dB at mid/high,
**unverified**; ANC can help). Outside the comb, the limits are own-voice feel and lip sync
(hearing aids keep to ~5–10 ms, **unverified**).

Budget the pieces:
- STFT frames: 128 samples at 16 kHz = 8 ms, 256 = 16 ms (too long), 32 samples at
  48 kHz = 0.7 ms;
- converter delays (unverified; codec dependent);
- FIR group delay.

Prefer time-domain FIR beams or low-delay filterbanks, with frames of at most about 2–4 ms.

**Steering input.** The options are fixed forward ("turn to listen"), an IMU that holds the
beam fixed in the room (archivist, musician; this also helps front/back), a tap UI, or gaze
(research exists, **unverified**). A monopulse Σ/Δ pair can auto-aim at the talker in front
(archivist.md). Steering is just recomputing delays and weights per band.

---

## 4. Pitfalls

- **Mic mismatch** (every lens). Gain error is the killer at low frequency, because it does not
  shrink with ω while the differential signal does. For a cardioid pair (free field):

  | pair, frequency | 0.5 dB gain error | 1 dB gain error | 2° phase error | 3 µs delay error |
  |---|---|---|---|---|
  | 12 mm, 500 Hz | front/back 11.9 dB, DI 4.2 | 6.7 dB, DI 3.2 | 17.2 dB, DI 4.1 | 27.7 dB, DI 4.6 |
  | 20 mm, 250 Hz | 10.5 dB, DI 4.0 | 5.5 dB, DI 2.8 | 15.9 dB, DI 4.0 | 32.0 dB, DI 4.7 |

  The ideal cardioid has DI 4.8 dB and an infinite front/back ratio. At 500 Hz, 12 mm, the
  wanted phase difference is kd = 0.110 rad = 6.3° (hearing_engineer.md, verified), so a 2°
  capsule phase error is about a third of it. **Disagreement:** cinematographer.md says "a
  few µs of delay error ruins a low-frequency null". Computed: 3 µs still leaves 26–32 dB
  front/back. A pure time error scales with frequency just like the signal, so it is benign. A
  *gain* error, or a phase error that grows toward the bass (capsule vent roll-off differences,
  **unverified** as a typical figure), is what ruins the null. musician.md's "1 dB ruins it in
  the bass" is confirmed: front/back about 5.5 dB at 500 Hz with 1 cm. Fixes:
  - use matched MEMS mics from one batch;
  - calibrate per unit, at the factory or online in diffuse noise where the pair should match;
  - recheck over temperature (unverified magnitude);
  - set a WNG floor, since the leakage scales as σ²/WNG.
- **Self-noise.** A MEMS mic's equivalent input noise is 94 dB − SNR: SNR 65 dB(A) → 29 dB(A)
  SPL, 70 → 24 dB(A), 74 → 20 dB(A). Typical part values are (unverified). Add the 12–18 dB
  differential noise gain at 500 Hz and the hiss can be audible in a quiet room. Choose the
  quietest mics available, use wider spacing (2 to 3 cm buys back 6 to 10 dB of the 1 cm cost;
  verified: 6.0 and 9.5 dB), and set the WNG floor per band.
- **Wind and handling noise** are uncorrelated between mics, so the 1/WNG noise gain applies
  to them in full (physics follows from the WNG definition; the size in real wind is
  unverified). Detect wind by low inter-mic coherence at low frequency, fall back to omni, and
  use mesh or foam.
- **Low-frequency noise in general.** Below about 300–500 Hz nothing on a head is directional
  without large hiss (see the tables). Passive isolation is weakest there too. ANC is the tool
  for the bass, not the beamformer.
- **Latency.** See the comb table in section 3. Measure end-to-end with a click and loopback,
  not from the code.
- **Front/back ambiguity.** Any ear-to-ear line (a cross-head pair, the headband arc,
  broadside lines) is front/back symmetric. You need front/back mic offsets with delays. The
  sphere model shows the head itself breaks the symmetry only weakly.
- **Own voice.** Your mouth is close (≈ 15 cm from each cup) and in front and below. A forward
  cardioid on a cup passes it at only about −2 dB relative to a frontal talker (crude
  free-field estimate). The near-field level difference across a 2 cm pair is only 0.6 dB, so
  there is no strong proximity effect to exploit. Expect your own voice to be boosted. Plan a
  separate own-voice path, or a near-field (focused) null.
- **Head and cup diffraction.** Free-field steering vectors are wrong on a head. The sphere
  model already shifts DI by 1–2 dB at high frequency, and real cups and pinnae will shift it
  more. Measure a(θ, f) on the actual headset worn on a head or dummy head, and design from
  the measured vectors (every lens agrees).
- **Spatial aliasing.** Fade any pair spaced more than λ/2 out above c/(2d). For 2 cm pairs,
  pass the plain front mic above about 7–8 kHz.
- **Leakage floor.** The beam cannot improve on what leaks around the cup. Passive isolation
  plus ANC sets the best achievable improvement (unverified numbers).
- **Expectations.** Each dB of SNR is often said to be worth ~10% intelligibility near
  threshold in babble (**unverified**). Speech intelligibility weight sits mostly at 1–4 kHz
  (**unverified**), which is where the arrays above work best. Against diffuse noise, 6 dB of
  DI doubles the critical distance (√D; verified: × 2.0).

---

## 5. A suggested first prototype, and how to measure it

**Build** (merged from hearing_engineer.md, with the numbers above):
1. Four matched omni MEMS mics, two per cup on the outer shell, front/back, 20 mm apart (15 mm
   if the shell is small). Pick the lowest-noise parts available. Run all four to one
   multichannel USB interface at 48 kHz. Process offline on a laptop first, in Python.
2. Add a quick mismatch check before anything else. Put the mics side by side in diffuse noise
   and measure the gain/phase transfer function between capsules per band. Aim for under about
   0.5 dB / 3° after calibration (with these, the model keeps 6–10 dB DI from 500 Hz to 4 kHz).

**Measure the steering vectors.**
3. Mount the headset on a dummy head, or on yourself on a turntable. Play a sine sweep from one
   loudspeaker at 1–2 m and step 15° in the horizontal plane (24 positions), plus a few
   elevations if you can.
4. Deconvolve to get a(θ, f) for each mic. Also record 1–2 minutes of diffuse noise in a
   reverberant room to estimate Γ(f) directly.

**Design.**
5. Per band, w = (Γ + μI)⁻¹a₀ with a WNG floor of −10 to −15 dB. Use a fixed forward look.
   Also run the per-cup hypercardioid as a baseline. Output with a common gain (or mono
   re-spatialised), plus the reference mixed at about −12 dB.
6. Plot the designed D and WNG against frequency, and compare with the table in section 2.
   The 4-mic row (about 4 / 7 / 9 / 9 / 10 dB) is the ideal ceiling.
7. Then add an adaptive rear null (constrained to the rear half, frozen while the target
   talks), and only then head-tracked steering.

**Measure the result.**
- *Polar pattern per band:* turntable plus one speaker playing a sweep. This is the "walk
  around the array" demo (cinematographer, twoswap_student, musician). Compare it with the
  pattern predicted from the measured vectors.
- *DI:* integrate the measured pattern, which is approximate with only one ring of
  directions. Alternatively, measure the SNR gain directly: a talker in front, and diffuse
  babble from 8 loudspeakers around (or recorded diffuse babble). Report the SNR improvement
  per octave band from 250 Hz to 8 kHz. In diffuse babble, that improvement *is* the DI.
- *Front/back ratio* and the depth of the rear null at 250 and 500 Hz: these are the
  mismatch-sensitive numbers.
- *Self-noise:* record in the quietest room available with the beam on and off, and give the
  A-weighted and per-band noise level at the output.
- *Latency:* a click into the mics, measured at the drivers.
- *Listening:* a blind A/B with the beam on and off, and whether the talker still sounds where
  they are (cue check).
- Only after this, move to an embedded DSP with a real-time budget.

**Honest uncertainty.** The directivity numbers come from an idealised model (rigid sphere,
diffuse noise, no cups, perfect or Monte-Carlo-perturbed calibration). The real numbers will
be lower, and how much lower is not known until step 6 is measured. The literature figures
flagged (unverified) above should be checked against sources before relying on them.
