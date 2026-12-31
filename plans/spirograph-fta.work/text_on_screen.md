# Text on screen: how 3Blue1Brown and 2swap use words and equations

Research note for the spirograph + fundamental theorem of algebra plan. The person's
instruction: "a few named results, but the essentials stay on screen for when they are
NECESSARY. go look at how 2swap and 3b1b use text on screen and you'll see."

## How this was researched, and the limits

- **I could not watch video**, and this session's network blocked 3blue1brown.com,
  wikipedia.org, youtube.com, academic.oup.com, web.archive.org and most blogs. So the main
  evidence is **the creators' own scene source code**, which is public on GitHub, plus web
  search snippets for what Grant Sanderson has *said* about explaining.
- **2swap's source is the stronger evidence.** Each swaptube project file has the narration
  sentence next to the visual commands for that sentence (`stage_macroblock(FileBlock("..."))`),
  so it shows directly what text is on screen *during which spoken sentence*. I read the
  project files of the uploaded videos *Quintic* (the "solutions to the quintic" video),
  *Billiards* (outer billiards), *C4* (Connect 4), *Klotski* and *XSet*, as they stood in the
  repository's history.
- **3b1b's source shows what is drawn and in what order, but not the narration** (his
  scene files have no voice-over lines). Wherever I say when text appears relative to
  speech for 3b1b, I am **inferring** it from the order of `self.play(...)` calls.
- The code is the code that rendered the video, but it can differ from the final cut
  (scenes cut in editing, commented-out lines). Counts below are approximate.
- "Inference" marks what I conclude rather than read.

### Sources

2swap (swaptube; permalinks to the last commit that held each file):
- S1 README: https://github.com/2swap/swaptube
- S2 Quintic: https://github.com/2swap/swaptube/blob/79d0e609f647ddf17acfd091b30a0a5d178bdb4a/src/Projects/Uploaded%20Videos/Quintic.cpp
- S3 Billiards: https://github.com/2swap/swaptube/blob/91f6e99a3b79cc1641d5cc05bfed6d0f4736615b/src/Projects/Billiards.cpp
- S4 Connect 4: https://github.com/2swap/swaptube/blob/80fe46a9d0c6149129aea55c109dec806082c965/src/Projects/Uploaded%20Videos/C4.cpp
- S5 Klotski: https://github.com/2swap/swaptube/blob/79d0e609f647ddf17acfd091b30a0a5d178bdb4a/src/Projects/Uploaded%20Videos/Klotski.cpp
- S6 XSet: https://github.com/2swap/swaptube/blob/79d0e609f647ddf17acfd091b30a0a5d178bdb4a/src/Projects/Uploaded%20Videos/XSet/XSet.cpp
- S7 Commutators (a collaborator's video built in swaptube, current master): https://github.com/2swap/swaptube/blob/cad304df6fcb5783d34c14ae3d21c0bf8792df84/src/Projects/Commutators.cpp
- S8 subtitles come from the narration text: https://github.com/2swap/swaptube/blob/8e355ed5dd599ca2377a77ba5e108ced648a7ecc/src/Core/Macroblock.cpp
- S9 collaboration terms ("Swaptube / 2swap have an extreme emphasis on visualization"): https://github.com/2swap/swaptube/blob/master/collabs.md

3Blue1Brown (github.com/3b1b/videos at c2ecb90a4a5c1138b9483de3b5153dab96b47d41):
- G1 roots-and-coefficients scenes (a quintic / roots project; I could not confirm which
  published video they belong to): https://github.com/3b1b/videos/blob/c2ecb90a4a5c1138b9483de3b5153dab96b47d41/_2022/quintic/roots_and_coefs.py
- G2 polynomial basics, same project: https://github.com/3b1b/videos/blob/c2ecb90a4a5c1138b9483de3b5153dab96b47d41/_2022/quintic/polynomial_baisics.py
- G3 Newton's fractal (2021, published): https://github.com/3b1b/videos/blob/c2ecb90a4a5c1138b9483de3b5153dab96b47d41/_2021/newton_fractal.py
- G4 Fourier series, drawing with circles (2019, published; closest to a spirograph): https://github.com/3b1b/videos/blob/c2ecb90a4a5c1138b9483de3b5153dab96b47d41/_2019/diffyq/part4/fourier_series_scenes.py
- G5 community caption translations live in a separate repo (captions are not burned in): https://github.com/3b1b/captions

What Grant has said (search snippets only; I could not open the pages):
- G6 "concrete before abstract" as his main advice for Summer of Math Exposition, and
  leading with the key example: https://www.3blue1brown.com/about/ and his ODSC talk
  "Concrete before Abstract": https://www.conferencecast.tv/talk-30070-concrete-before-abstract-by-grant-sanderson-odscindia
- G7 Dropbox profile: the motivating example should come first, before the general
  abstraction: https://blog.dropbox.com/topics/work-culture/grant-sanderson-channels-his-passion-for-math-into-marvelously-i
- G8 Lex Fridman interview: vectors pictured as arrows first, formal definition after:
  https://podscripts.co/podcasts/lex-fridman-podcast/grant-sanderson-3blue1brown-and-the-beauty-of-mathematics
- G9 a study that interviewed him: he animates a transformation continuously instead of
  showing before and after pictures:
  https://www.researchgate.net/publication/374466963_Dynamic_visualization_in_animated_mathematics_videos_I_a_classification_of_didactic_roles
- G10 his "How I animate 3Blue1Brown" demo has a chapter on adding equations (I saw only the
  chapter list): https://www.3blue1brown.com/lessons/manim-demo/

---

## 1. What each creator puts on screen as text

### 2swap

From the project files, by kind of text:

| Kind | What it looks like | Evidence |
|---|---|---|
| **Part titles** | One short sentence that states the part's *claim*, not just its topic: "Linear Polynomials are Easy", "Quadratics are Multi-Valued", "Cubics have Commutators", "Quartic Recursion", "Quintics, and Beyond". Drawn on a 3D surface that drifts slightly (a small sinusoidal wobble), over the main picture dimmed to about 30%. | S2 `get_part_1_title` … `get_part_5_title`, `part_1`, `part_2` |
| **One small equation, briefly** | A single short expression near the top of the frame (y ≈ 0.15–0.2): `ax^3+bx^2+cx+d`, `2x+4=0`, `x^2+1=0`, `(x - x_1)(x - x_2)`, `f(a,b,c) → x_1`. | S2 throughout |
| **A named result, big, once** | "ℂ is algebraically closed." is faded in on the line "What happens on the complex plane stays on the complex plane." Then, on "This is so important, that it's called the Fundamental Theorem of Algebra", the words "The / Fundamental / Theorem / of / Algebra" come in one at a time at different sizes across the top. Then *everything except the picture* fades out. | S2 lines ~986–1020 |
| **Labels on objects** | Points on the complex plane labelled `2i`, `-i`, `3-2i`; edge labels `a` → `2a` on the billiards construction; numbers `1`, `2`, `3` on permuted roots. | S2 ~919–942; S3 ~173–208; S2 part 3 |
| **Short captions for named concepts** | When the narration names a thing, a 2–4 word card appears: "Strong Solution (Depth 5)", "Weak Solution (Depth 5)", "Evidence for Compressibility!", "Common opening worth memorizing". | S4 ~814–1152 |
| **Reference charts, built row by row** | Table of "Single Swap → √·, Commutator → √√·, …" with later rows reserved as invisible `\phantom{}` space and revealed one per spoken item; XSet's table of z₀, z₁, … filled one cell at a time, showing `0^2+1` and then collapsing it to `1`. | S2 ~4630; S6 ~152–210 |
| **A long formula only as an object** | The cubic formula appears once, as a *skeleton* first (∛( ⋯ + √( ⋯ ))) with the insides invisible, then filled in, then dropped. It is there to show the *shape* (a root inside a root), not to be read. | S2 ~3519–3545 |
| **Citations, credits** | Small corner text "[1] Tabachnikov (1995)", "[2] Hughes (2014)" during a silent stretch, faded out a beat later; person and book names ("James Dow Allen", "Victor Allis") when they are mentioned; end credits. | S3 ~614, ~1035; S4 ~306–313 |
| **No burned-in captions** | The narration sentence of each block is written to a subtitle file, not drawn. | S8 |

How much: the Quintic file has about 295 narrated sentences and roughly 170 lines that
create or change text, but most of those are a few equations morphing through many states;
large stretches (the domain-colouring tour, the Riemann surface, the permutation sections)
have no text but point labels. **The Billiards file has about 84 narrated sentences and, in
the body of the video, only the `a`/`2a` and `b`/`2b` edge labels and two citations.** Even
the line "but I want to show you _outer_ billiards" has its title card **commented out**
(S3 line 122: `//ls->begin_latex_transition(MACRO, "\\text{Outer Billiards}");`), and named
terms ("mathematicians call this inner billiards", "We call this a singularity", "a depth 2
singularity") are spoken, not written. (Counts from grep; approximate.)

### 3Blue1Brown

From the scene code:

| Kind | What it looks like | Evidence |
|---|---|---|
| **Two-word axis/panel labels** | "Roots" and "Coefficients" under the two complex planes; "Input"/"Output"; "Real numbers"/"Complex numbers"; "Frequencies:" beside a row of integers. | G1 `add_planes`; G3 ~2503; G2 ~541; G4 ~498 |
| **The governing equation above each picture** | Over the roots plane, the polynomial in factored form with the roots coloured; over the coefficients plane, the expanded form with the coefficients coloured, with an `=` between them. | G1 ~334–354 |
| **Symbols stuck to moving objects** | Labels like `r_1`, `c_0`, `√c`, `f_4(x)` attached to dots with updaters (`label.add_updater(lambda m: m.next_to(dot, UR))`) so they ride along as the dot moves. | G2 ~1336–1339, ~1383–1385; G1 `add_r_labels`, `add_c_labels` |
| **Live numbers** | `c = 0.53 - 1.20i` style readouts (`DecimalNumber` with an updater) that change while you drag. | G2 ~496, ~606, ~1259–1280 |
| **Questions as text** | "Is this always possible?", "Find the roots!", "What does this complexity reflect?", "Why is this true?", "How do you compute these?", "Pause and Ponder". | G2 ~287, ~472; G3 ~317, ~1560, ~1985, ~4611 |
| **A standing challenge** | The problem statement ("Can you construct a cubic polynomial P(x) = … with roots at x = 1, 2, 4?") parked in the upper-left corner, coloured to match the picture, while the work happens. | G2 `ConstructPolynomialWithGivenRoots` |
| **Names, big, when introduced** | "Newton's method" at font size 60 at the top; later "Newton-Raphson method"; "Quintic formula?" then "There is none.*" / "And there never can be." with a small footnote `*Using +, −, ×, /, ⁿ√, exp, log, sin, cos, etc.` | G3 ~1275–1300, ~1484, ~2238 |
| **Braces with words** | A brace on a system of equations with "Continuous" / "Symmetric"; on a Taylor series with its truncation. | G2 ~697–700, ~1377 |
| **Placeholders that get filled** | Under each circle of the Fourier epicycle row, "??" (and "Formulas:"), replaced one at a time by the actual expression. | G4 `ask_about_labels` ~524–583 |
| **Derivations, short** | Algebra steps done by morphing one equation into the next (`TransformMatchingTex`, `TransformMatchingShapes`), usually 2–4 steps. | G2 ~176–191, ~1072–1114 |
| **Pi creature speech bubbles** | Informal asides ("Note the symmetry!", "Wait, what is that function exactly?"). | G2 ~227; G3 ~946 |
| **No burned-in captions** | Captions are YouTube subtitles, translated by the community in a separate repository. | G5 |

Most text items are 1–5 words. Labels are small (font size 18–36); names and section
titles big (60–72) (G3).

---

## 2. When text appears and leaves

**2swap** (read directly from the narration-keyed code):
- Text **arrives on the sentence that speaks it**, usually with a fade (`add_scene_fade_in`)
  in the first micro-step of that sentence. Example: "There are equations with no solution,
  like 2x+4=0." brings in `2x+4=0` (S2 ~683–685).
- It **usually stays for one to three sentences** (up to about six when it is the thing
  being argued about) and is faded out (`fade_subscene(..., 0)`) as soon
  as the narration moves on, often in the same sentence that finishes the point. The
  `2x+4=0` card is the long case: about six sentences (it is the object being argued
  about), then it goes; `ℂ is algebraically closed` lives two.
- **Titles last exactly one sentence**: fade in title and dim the picture → speak one line
  → fade title out, bring the picture back to full → remove the title object (S2 `part_1`,
  `part_2`).
- **Equations are never a running log.** A new idea gets a new small equation, and the old
  one is gone first. The exception is the reference chart, which is built up and kept while
  it is being talked through, then removed.
- **Citations** appear in silent stretches and leave within a beat (S3 ~614–624).
- **Pacing around text**: many sentences are followed by deliberate silences
  (`SilenceBlock(1)`, up to 8 s), so a picture or a card can be looked at without talk (S2,
  S3 throughout).

**3b1b** (inferred from call order):
- Labels and the governing equations are **set up with the scene and stay** as a reference
  while the picture moves (G1: plane labels and both polynomials are `self.add`ed at once).
- Words and questions are `Write`n or faded in, and leave with a **directional fade**
  (`FadeOut(x, UP)` / `FadeOut(x, DOWN)`) when the topic changes (G2 ~282, ~352, ~462, ~1085).
- **Focus by dimming, not deleting**: parts not being discussed go to 20–50% opacity and
  come back (`set_opacity(0.2)`, `set_opacity(0.5)`) (G2 ~146–165, ~691–708, ~1307).
- Transient highlights (`FlashAround`, a `SurroundingRectangle` that fades in then out)
  point at a symbol for a moment (G2 ~481, ~595; G3 ~437–451).
- In 3D, reference text is pinned to the screen (`fix_in_frame`) while the camera moves (G3
  ~427, ~2215).

---

## 3. How equations relate to the picture

1. **One colour per kind of thing, used in both the picture and the equation.** 3b1b's roots
   project fixes `root_color = YELLOW` and `coef_color = RED_B`; root dots, root symbols in
   the factored form, and root values in the challenge text are all yellow; coefficient
   dots and coefficient symbols are red (G1 ~280–281, ~336–341; G2 `t2c`). 2swap does the
   same with less colour: the equation is drawn in dark grey (`0xff333333`) with *only the
   spoken part* in white, so the white term is the one the narration is talking about
   ("each term has an associated coefficient" lights up a, b, c, d; "the values of x"
   lights up the x's; "The highest exponent is 2" lights up the 2) (S2 ~368–391, ~1045).
   XSet colours `z_next` and `z` red, then `c` teal, to tie them to points (S6 ~158–161).
2. **The equation's symbol is attached to the object it names.** 3b1b's `r_i`, `c_i`, `√c`
   labels ride on their dots; 2swap labels points `2i`, `-i`, and edge lengths `a`, `2a` on
   the segment itself (G2; S2 ~919; S3 ~173–181).
3. **Equations morph instead of being replaced** (2swap `begin_latex_transition`, 3b1b
   `TransformMatching…`): solving `x^2+6x+5=0` → … → `x=-1,-5`, `ax+b=0` → `ax=-b` →
   `x=-b/a`; swapping `b` and `c` in `x^2+bx+c` *while* the roots jump; swapping `x_1`,
   `x_2` in the factored form *while* the coefficients stay put (S2 ~1731–1736,
   ~1839–1897; Demos/LatexDemo.cpp in S1). Grant's stated reason for continuous motion over
   before/after (G9) applies to symbols too (inference).
4. **The picture comes first, the symbol names what you already saw.** In 2swap's Quintic,
   the coefficient–root graph is shown and played with for a sentence before
   `ax^3+bx^2+cx+d` fades in; "Let's call these solutions i and -i" comes after showing
   that no solution lies on the number line; the Fundamental Theorem of Algebra is *named*
   only after "Wherever we put the coefficients … the solutions don't jump out" has been
   shown (S2 ~335–365, ~876–908, ~973–991). This matches Grant's stated "concrete before
   abstract" and visuals before formal language (G6, G7, G8).
5. **A formula can be a picture of structure.** 2swap's cubic formula skeleton (roots
   inside roots), revealed while saying "we need to use a root as input to another root";
   3b1b's "??" under each Fourier circle that become `e^{n·2πit}` one by one (S2 ~3519;
   G4 ~524–583).
6. **The equation is the reference, the picture is the argument.** In 3b1b's two-plane
   setup the polynomials sit above the planes and do not change while you drag dots; the
   *dots* do the work (G1). In 2swap the equation is usually gone before the key motion
   happens ("Swapping the solutions with each other, the coefficients go right back": the
   factored form fades first, then the swap is shown on the plane) (S2 ~1895–1911).

---

## 4. Differences between the two

| | 2swap | 3Blue1Brown |
|---|---|---|
| Amount | Less. Many sentences have no text at all; Billiards is nearly text-free. | More, but each item short. Labels and governing equations often stay as a frame. |
| Persistence | Transient: in with the sentence, out one to three sentences later. | Reference items persist through a scene; words and questions come and go. |
| Highlighting | Grey-out everything but the spoken term (one accent: white). | A fixed colour per kind of object, plus dimming and flash boxes. |
| Names | Often spoken only; when written, a short card, then gone. The FTA got the one big, word-by-word title. | Written big at the top (60–72 pt) when introduced, sometimes with a footnote asterisk for the fine print. |
| Section titles | Claim-sentence cards ("Quadratics are Multi-Valued") over the dimmed picture, gently wobbling in 3D. | Chapter/title cards exist (a `title` at 72 pt in G3 ~208), plus question cards; I could not see how often from code alone. |
| Derivations | A handful of short morphs; long formulas only as shapes. | Short morph chains (2–4 steps), braces, the occasional system of equations. |
| Voice of the text | Plain, a bit playful ("Evidence for Compressibility!"). | Plain plus the pi creatures' asides and on-screen questions ("Pause and Ponder", "Gut check!"). |
| Numbers | Counts, table values, depths. | Live decimal readouts of the quantity being dragged. |

Both: no burned-in captions; labels attached to objects; colour or brightness ties symbol
to picture; equations morph instead of cutting; the picture carries the argument.

---

## 5. Rules for "a few named results; essentials on screen only when necessary"

Each rule says where it comes from. "Inference" means I am generalising from the evidence,
not quoting a stated principle.

1. **Show it, then name it, then write the name.** Text for a concept arrives only after
   the picture has made the viewer feel it, on the sentence that says its name. (S2:
   FTA, `i`, the polynomial's standard form all come after the picture; G6–G8: concrete
   before abstract, visual before formal language.)

2. **Budget the named results: one big title card for the headline theorem, short cards
   for at most two or three supporting names, and speak the rest.** 2swap's Quintic
   gives exactly one result the big treatment (FTA); Billiards writes none of its named
   terms (title card commented out). (S2 ~986–1020; S3 line 122. The numbers are inference.)
   For this video: "The Fundamental Theorem of Algebra" is the one big card; "winding
   number" (or "loop count") maybe one short card; everything else is said.

3. **A text item lives for one to three sentences (a few more if it is the object of the
   argument) unless it is a reference.** Fade it in on
   the sentence that speaks it; fade it out when the narration moves on; never stack old
   equations. (S2 throughout: `add_scene_fade_in` … `fade_subscene(…, 0)`.)

4. **Essentials that the viewer must keep in mind may stay, small and out of the way, while
   the picture works.** A standing question in a corner, the polynomial above its plane, a
   live readout. These are the only persistent items. (G1 two-plane setup; G2 challenge
   parked in the upper-left; G2 `DecimalNumber` readouts.) For this video: the polynomial
   `p(z) = a_n z^n + … + a_0` and a live loop count are the candidates; the radius R as a
   readout on the knob.

5. **Put symbols on the objects, not in a legend.** The `z^k` arm's label rides on the arm;
   a zero's label rides on its dot; edge lengths sit on the edge. (G2 updater-attached
   labels; S2 point labels; S3 edge labels.) Drop a label once the pattern is learned:
   2swap labels the first two billiard jumps (`a`→`2a`, `b`→`2b`) and then no more (S3
   ~173–229).

6. **One colour per kind of thing, the same in picture and formula.** E.g. zeros one
   colour, coefficients/arms another, the pen and its curve a third; those colours also
   tint the symbols in `p(z)`. (G1 `root_color`, `coef_color`, `tex_to_color_map`.)

7. **Highlight by turning everything else down.** When a sentence is about one term, grey
   the rest of the equation (2swap's dark grey with a white term) or dim the rest of the
   picture (3b1b's 0.2–0.5 opacity), then restore. (S2 ~368–391, ~1045; G2 ~146–165.)

8. **Change an equation by morphing it, keeping matching parts in place.** Solving,
   swapping, specialising (general `p(z)` → the example `z^5 + 3z^2 + 1`) are transforms,
   never cuts. (S2 `begin_latex_transition`; G2 `TransformMatchingTex`; G9.)

9. **Section titles are claims, one sentence long, over the dimmed picture.** "Quadratics
   are Multi-Valued", not "Part 2: Quadratics". In and out within one narrated line.
   (S2 part titles.) For this video, e.g. "Tiny circles don't loop", "Huge circles loop n
   times", "Loops can't change without a crossing".

10. **Long formulas appear only as shapes; reserve their space and reveal structure.** If a
    formula is shown at all for its form (the arms of the spirograph as terms of `p`), show
    the skeleton with blanks or "??" and fill pieces as they are explained; keep invisible
    space for later rows so nothing jumps. (S2 cubic formula skeleton and `\phantom` chart;
    G4 "??" placeholders.)

11. **Keep the rigour in a footnote, not in the headline.** State the result in plain words
    on screen and put the precise condition small, with an asterisk, for a beat. (G3:
    "There is none.*" with the footnote listing the allowed operations.) For this video,
    e.g. "Every polynomial has a zero.*" with "*degree ≥ 1, complex coefficients; counted
    with multiplicity" (inference from G3's pattern).

12. **Leave silence after a picture that has to be looked at, and keep text off the screen
    during it.** 2swap pads key moments with 1–8 s of silence and little or no text; the
    citations sit in such gaps. (S2, S3 `SilenceBlock`s; inference that this is deliberate
    pacing, from how consistently it follows key reveals.)

Rule of thumb that combines them (inference): **if the sentence could be understood with
the sound off from the picture alone, it gets no text; if the viewer has to hold something
in mind for longer than the sentence, it gets one small persistent item; if the narration
names a result the video is about, it gets a card.**

### Mapping to phasor (for the planner)

From `docs/ai/API.md`: `Text` (with `.always(...)` to follow an object, rule 5), `Equation`
with `parts` and per-part `colors` (rules 6 and 7), `transform(a, b)` with part `keys`
(rule 8), `write(...)` and `reveal(...)` on a marker (rules 1 and 3), `Counter` for a live
readout (rule 4). Roles: text `title label annotation math`; emphasis `muted` is the
grey-out for rule 7. I have not checked how a footnote or a 3D-wobbling title card would be
built.
