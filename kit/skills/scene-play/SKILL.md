---
name: scene-play
description: Brainstorm fun video ideas from any concept by finding it a costume - a playful, surprising or silly representation in which the concept really happens (billiard balls, a board game, dominoes, a block-game circuit, a party, a vending machine) - then sketching how the real animations break the concept down beautifully afterwards. Fun first, truth always, beauty later. Use for /scene-play, or when asked for a fun, silly, playful or less serious way to show an idea, "what's an interesting way to animate X", "give me fun video ideas", or to turn a concept into something people would want to watch for fun. Writes idea cards, no code; /scene-plan plans the one the person picks. Not the scheduled ledger scout (/scene-brainstorm).
argument-hint: "<a concept, a field, or nothing (then it picks)>"
---

# /scene-play: a cool concept in a fun costume

The concept: $ARGUMENTS

This skill finds videos that are **fun first**. It starts from a concept (a theorem, an
algorithm, a mechanism, a strange fact) and asks: what is an interesting, new, playful or
silly way to show this? The answer is a **costume**: something the viewer already enjoys,
or would enjoy, in which the concept actually happens. The careful, beautiful breakdown of
the concept comes later, in the real animations, once the costume has made the viewer want
it. It writes idea cards and no code; the person picks one and `/scene-plan` plans it.

## The pattern (from the person's references, 2swap)

- **Billiards.** The video did not start from billiards. It started from geometry in many
  dimensions, and billiards was chosen for fun: a ball bouncing round a table shows points
  touching around a shape. Then it generalised, from rectangles to polygons, and the
  costume kept carrying the idea.
- **Connect 4.** The core is a cool concept: a different, much faster algorithm that does
  not rely on unbounded search. Then a dumb, fun connection: it is simple enough that even
  block-game redstone wiring can run it. The beautiful animations of how it works come
  later.

So every idea here has the same shape:

1. **A cool concept** (the engine): something with a real how or why.
2. **A costume** (the fun look): fun, new, interesting or silly. Beauty is welcome in the
   costume but not required; a scrappy toy that grins is fine.
3. **The dumb, delightful moment**: the reveal that this silly thing really does the hard
   thing ("and yes, the dominoes never lose").
4. **Escalation**: the costume makes the next step natural (rectangles to polygons, three
   in a row to four, one speaker to eight), and is pushed until it surprises or breaks.
5. **The breakdown, beautiful**: the real animations of why it works, in the house look
   (`TASTE.md`, the prism look), then back to the costume, now understood.

## House rules

- **Fun first.** The test is whether someone would describe it to a friend in one sentence
  and smile ("a pile of dominoes that never loses at Nim"). Seriousness is not a virtue
  here; the person asked for less of it.
- **Truth always.** The costume must really do the maths: billiard paths really are the
  geometry, the redstone really runs the algorithm. Could it be built or simulated and
  behave as the concept says? A metaphor ("it's like a party where...") is not a costume.
  Silly is fine; false is not.
- **The costume earns its place.** It must make something easier to see, more fun to try,
  or more surprising than the plain version. A costume pasted on top of a normal lecture
  is a hat, not a costume.
- **One costume carries the thread.** It opens the video, comes back for the escalation,
  and closes it. Switching costumes each scene loses the fun.
- **Beauty comes later, not never.** Do not let beauty veto a fun costume at this stage.
  Note where the beautiful breakdown will happen; `/scene-plan` and the house look take it
  from there.
- **The viewer should want to try it.** The best costumes are playable: a game, a toy, a
  trick, a thing to build at home.
- **Draw it in your own style.** When the costume is a real product or game (a block game,
  a board game, an app), the narration may name it as a reference, but the animation draws
  a generic version in phasor's look, not the product's art, characters or levels.

## Where costumes come from (a pantry to raid, not a checklist)

Games (board, card, video, sports, playground) · toys and machines (marbles, dominoes,
bricks, chain reactions, vending machines, clocks) · worlds with rules (block-building
circuits, cellular automata, ant farms) · everyday life (kitchens, traffic, lifts, queues,
parties, post) · the body (juggling, dancing, folding paper, clapping) · nature (sand,
slime mould, birds, crystals) · sound and music (instruments, choirs, rooms, speakers) ·
physics toys (billiards, mirrors, pendulums, light, water) · people (crowds, voting,
gossip, a stadium) · absurd scale (a computer made of people, a choir of a thousand
phones, a proof done by hand on a football pitch).

Two directions, both allowed: **concept to costume** (what fun thing would this happen in?)
and **costume to concept** (what cool concept hides inside this toy or game?).

## The steps

Work files go in `plans/NAME.play/`, the cards in `plans/NAME.play.md`. Subagents write to
files and return a two-line summary. This run is lighter than `/scene-plan`: say in one line
that it uses a handful of subagents, then do it in full.

### 1. Read and find the engines

Read `TASTE.md` (it rules the breakdown's look; the rules above rule the costume) and any
earlier `plans/*.play.md`, so cards are not repeated. Then:

- **A topic** ("directivity", "group theory"): find three to five concrete engines inside
  it, each one sentence of the form "X is true because Y" or "X can be done fast because
  Y". A topic is not an engine.
- **Nothing given**: pick five engines from different fields, at least two from things the
  person has mentioned liking, and at least one from pure play (a game or a toy, costume
  first).
- **One engine given**: keep it, and add two neighbours (a generalisation, a surprising
  special case) so the costume hunt has room.

### 2. Costume hunt

Spawn five or six costume hunters in parallel, each with the engines, the house rules, and
one family from the pantry (games and toys; worlds with rules; everyday life and people;
the body, nature and sound; physics toys; absurd scale and pure silliness). One of them works
backwards, costume to concept. Each returns at least six pairings, quantity over judgement,
silly ones included, each with:

- the costume in one sentence;
- the mapping: which costume object plays each part of the concept (two to five rows);
- the dumb, delightful moment;
- the escalation the costume makes natural;
- one line on how scrappy or how pretty it could look.

They write to `plans/NAME.play/hunt_FAMILY.md`.

### 3. Fit test

A fresh agent, playful but strict, reads every pairing and keeps the ones that pass:

1. **Does it really happen?** Every step of the concept is a step of the costume. Where it
   can be checked, check it with a few lines of NumPy (a billiard path, a game tree, a
   circuit truth table); otherwise mark it "unchecked". A metaphor fails.
2. **Does the costume add something?** It shows what the plain version hides, or makes the
   viewer want to know why. A hat fails.
3. **The grin test.** Write the one-sentence pitch a viewer would tell a friend. If it
   cannot be written, it fails.
4. **Escalation.** Is there a next step the costume makes natural? Without one, the video
   is a single trick; keep it only if the trick is great.
5. **Can it be animated at all?** Scrappy is fine. If phasor lacks something, note it.

It merges pairings that found the same costume, and writes `plans/NAME.play/fit.md`.

### 4. Arc sketch

For the survivors (about ten), one agent sketches each video in four to seven beats:
cold open in the costume; play with it; "wait, why does this work?"; the concept broken down
beautifully (say what the beautiful pictures are); the escalation in the costume; the close,
back in the costume, now understood. Mark the beat where the beauty lives, and the one where
the viewer laughs.

### 5. Cards and hand-off

Write `plans/NAME.play.md`: about ten cards, ranked, your top three marked with a sentence on
why. Show the person the list (the grin sentence and one line each), with your
recommendation, and stop. When they pick, they run `/scene-plan` on that card (or ask you
to); keep the costume as the person's choice there.

```markdown
### N. The grin sentence (the one-line pitch)
- **Concept:** the engine, as "X because Y".
- **Costume:** what it is dressed as.
- **Mapping:** concept object -> costume object (two to five rows).
- **The dumb fun moment:** ...
- **Escalation:** ...
- **Arc:** the four to seven beats, with where the beauty lives and where the laugh is.
- **Truth:** checked (how) or unchecked (what would check it).
- **Draws with:** phasor objects that could draw it, or what is missing (also a line in
  `WISHLIST.md`).
```

A worked card, so the shape is clear:

```markdown
### 1. Eight speakers, eight songs, no headphones
- **Concept:** N speakers can make exactly N beams that do not disturb each other, because
  each beam's loudest direction is every other beam's silence (the beams are the DFT).
- **Costume:** a party: eight cheap speakers on a table, eight friends round the room, each
  hearing their own song.
- **Mapping:** speaker -> sample of the DFT; song k -> beam k; a friend's seat -> a beam
  direction; walking across the room -> sweeping the angle.
- **The dumb fun moment:** you walk across the room and the songs change like radio
  stations, from one table of speakers.
- **Escalation:** one frequency is easy; a whole song drifts, because a beam aimed at one
  pitch points elsewhere at another. Fixing that is the second half. Run backwards, it is
  eight microphones listening to eight people at once.
- **Arc:** party cold open -> walk the room -> "why eight?" -> the arrows that cancel, the
  beams as the DFT (the beauty: the prism polar flower) -> the song that drifts -> the fix ->
  back at the party.
- **Truth:** checked for one frequency at half-wavelength spacing; broadband unchecked.
- **Draws with:** `ac.PhasedArray`, `ac.Directivity`; missing: several beams with their own
  signals at once.
```

## Never

- Write scene code or a full plan; that is `/scene-builder` and `/scene-plan`.
- Keep a costume that is only a metaphor, or claim the costume does something it cannot.
- Drop a fun costume because it is not beautiful yet.
- Draw a real product's art, characters or levels; draw a generic version.
- Fix the person's choice for them: show the cards and stop.
