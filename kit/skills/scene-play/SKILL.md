---
name: scene-play
description: Brainstorm fun video ideas from any concept by asking "what's an interesting way to animate this?" - a cool concept gets a fun, new, interesting or silly representation in which it really happens (billiard balls for geometry, a block-game circuit for a fast algorithm, dominoes, a party, a new picture of the whole space), then a sketch of where the beautiful breakdown goes later. Fun first, truth always, beauty later. Use for /scene-play, or when asked for a fun, silly, playful or less serious way to show an idea, "what's an interesting way to animate X", "give me fun video ideas", or to make a concept something people would watch for fun. Writes idea cards, no code; /scene-plan plans the one the person picks. Not the scheduled ledger scout (/scene-brainstorm).
argument-hint: "<a concept, a field, or nothing (then it picks)> [quick | deep]"
---

# /scene-play: a cool concept, a fun look

The concept: $ARGUMENTS

One question drives this skill: **what is an interesting way to animate this?** Start from
any concept, find what is cool about it, then find a fun, new, interesting or silly way to
show it in which it really happens. Beauty is welcome in that look but not required; it
comes later, in the real animations that break the concept down. The skill writes idea
cards and no code; the person picks one and `/scene-plan` plans it.

## The pattern (from the person's references, 2swap)

- **Billiards (a vehicle).** The video began from geometry in many dimensions, not from
  billiards. Billiards was picked for fun: a ball bouncing round a table shows points
  touching around a shape. Then it generalised, rectangles to polygons, and billiards
  carried the idea the whole way.
- **Connect 4 (a stunt).** The core is a cool concept: a different, much faster algorithm
  that does not rely on unbounded search. Then, as a set piece, a dumb and fun connection:
  it is simple enough that block-game redstone wiring can run it. The beautiful animations
  of how it works come after.

So a fun look plays one of three roles, and a video may use more than one:

- **Vehicle**: carries the idea from start to end (billiards). The viewer learns inside it.
- **Stunt**: a set piece that dramatises one property of the concept, usually that it is
  simple, small, fast or universal, by doing it somewhere absurd (redstone, dominoes, people
  passing notes in a stadium). It is a payoff, not the thread.
- **New picture**: not a costume from life but a fresh way to draw the concept itself: every
  position of a game as one city map, every starting point coloured by its outcome, time
  laid out as space, the space of all shapes at once. Often where the beauty lives.

## House rules

- **The concept must be cool.** It has a surprise: faster than seems possible, simpler than
  it looks, impossible that turns out possible, two unrelated things secretly the same, a
  rule so small it makes something huge. No surprise, no video, however fun the look.
- **Fun first.** It passes the grin test: someone would describe it to a friend in one
  sentence and smile ("a pile of dominoes that never loses at Nim").
- **Truth always.** A vehicle is a faithful model (billiard paths really are the geometry); a
  stunt really works (the redstone really computes, at some size). Silly is fine; false is
  not. A metaphor ("it's like a party where...") is neither.
- **Say where the look breaks.** Every costume stops matching somewhere (the table needs
  unfolding, the circuit needs a million blocks). Name the edge; it is often the best beat.
- **The look earns its place.** It shows what the plain version hides, or makes the viewer
  want to know. A costume pasted over an ordinary lecture is a hat, not a costume.
- **A vehicle carries the thread; a stunt does not have to.** Don't switch vehicles every
  scene. Stunts can arrive late, as the punchline.
- **Beauty comes later, not never.** Never drop a fun look for not being pretty yet. Note
  where the beautiful breakdown happens; `/scene-plan` and the house look take it from there.
- **Things the person likes.** Read `TASTE.md` for their interests (games, hobbies, music)
  and pull costumes from them first. If it says nothing about interests and the person is
  there, ask once: "anything you've been into lately?", and add the answer to `TASTE.md`.
- **Draw it in your own style.** A real product or game may be named in the narration as a
  reference; the animation draws a generic version in phasor's look, never its art,
  characters or levels.

## What makes it fun (use at least one per card)

A **challenge** ("can I make X do Y?") · **stakes** (a bot against a person, a race, a bet)
· **suspense** (will it work? when does the ant stop?) · **absurd scale** (ten thousand
dominoes, a choir of phones) · **play-along** (the viewer predicts, tries it at home, or
can't stop seeing it) · **a joke the maths makes** (the impossible golf hole, the two drums
that sound the same).

## Match the mechanism, not the theme

The looks that felt fresh in trial runs all **do what the concept does**: a spirograph adds
spinning arms, and so does a polynomial walked round a circle; a hallway switch toggles, and
so does XOR; a conga line adds steps, and so do waves. The flat ones only share a theme (a
stadium is "lots of people", so "lots of speakers"). So before hunting, break each engine
into its **verbs**: what it physically does (adds rotations, toggles, counts turns, cancels,
folds, samples, spreads, delays, sorts, pairs up, wraps round), then look for things in the
world that perform that verb.

## Moves (verbs to apply to any engine; the references are each one)

| Move | Example |
|---|---|
| Run it on something dumb | an algorithm in block-game redstone, dominoes, marbles |
| It's already in your house | Nim in the hallway light switches |
| Make the abstract space a place you can walk | billiards for geometry, the complex plane as a football pitch |
| Give abstract points a body, a name and stakes | zeros as players; a red card changes the count |
| A toy secretly performs it | a spirograph traces a polynomial round a circle |
| Make it a game with a win condition | find the hidden zeros in fewest loops |
| Let people be the parts | a conga line of dancers adds the arrows |
| Listen to it | the ant's walk as a song |
| Run it backwards | a speaker beam as a listening beam |

Moves generate more than the pantry below: apply each one to each engine. The pantry says
where to look; the moves say what to do there. Add a move whenever a run finds a new one.

## Where looks come from (a pantry, not a checklist)

Games (board, card, video, sports, playground) · toys and machines (marbles, dominoes,
bricks, chain reactions, vending machines, clocks) · worlds with rules (block-game circuits,
cellular automata, ant farms) · everyday life (kitchens, traffic, lifts, queues, parties,
post) · the body (juggling, dancing, folding paper, clapping) · nature (sand, slime mould,
birds, crystals) · sound and music (instruments, choirs, rooms, speakers) · physics toys
(billiards, mirrors, pendulums, light, water) · people (crowds, voting, gossip, a stadium) ·
absurd scale (a computer made of people, a proof done on a football pitch) · **new pictures**
(the whole space at once, colour by outcome, time as space, the graph of all states).

Two directions, both allowed: **concept to look** (what would this happen in?) and **look to
concept** (what cool concept hides in this toy or game?).

## Two sizes

- **Quick** (the default when the ask is casual, or when the person says "quick"): no
  subagents. Do steps 1 to 5 yourself in one go, about ten cards, a truth check for each
  where a few lines of NumPy can do it, and reply with the list. Minutes, not an hour.
- **Deep** (when the person says "deep", "take your time", or the topic is big): the
  subagents described below. Say in one line that it is a longer run.

## The steps

Deep runs keep work files in `plans/NAME.play/` and the cards in `plans/NAME.play.md`; quick
runs write only the cards file. Subagents write to files and return a two-line summary. Any
check script is saved beside its notes (`plans/NAME.play/hunt_FAMILY_checks.py`), never only
in a scratch folder, so it can be run again.

### 1. Find what is cool

Read `TASTE.md`, `plans/play-verdicts.md`, earlier `plans/*.play.md`, the titles of the person's other plans in
`plans/`, and any reference video they named, so cards repeat neither this skill's past runs
nor the person's own videos nor the reference. Then find three to five **engines**, each one
sentence, "X is true because Y" or "X can be done fast because Y", and name each one's
surprise (from the list in "The concept must be cool").

- **The person's own words come first.** If they named an interest or a question ("why big
  sources beam", "the directivity factor"), copy it verbatim into an engine before choosing
  any others. Do not let it drift into a neighbouring idea.
- **A topic** ("directivity", "group theory"): the engines inside it. A topic is not an
  engine.
- **Nothing given**: engines from different fields, at least two near the person's
  interests, at least one found look-first (a game or toy hiding a concept).
- **One engine given**: keep it, add two neighbours (a generalisation, a surprising special
  case) so the hunt has room.

Drop an engine with no surprise now. For each engine that stays, write its verbs (see "Match
the mechanism, not the theme").

### 2. Hunt for looks

Deep: three or four hunters in parallel, each with the engines, the house rules, and part of
the pantry (games, toys and rule worlds; life, people and the body; physics, nature and
sound; new pictures and absurd scale). One works backwards, look to concept; it may propose
new engines, but at most three of them go on, through the same surprise test as step 1.
Quick: run the same families yourself, one after another.

Hunters vary their venues (no stadium, party or kitchen more than twice in one hunt) and
never reuse the worked card's look below: it shows the card's shape, not an idea to copy.

Hunt in two passes:

1. **Cheap one-liners.** For each engine, many one-line looks (about fifteen per hunter in a
   deep run, fifteen in all in a quick one), from the verbs, every move and the hunter's
   pantry families, silly ones in. Score each on two axes, 1 to 3: **far** (how distant the
   look is from the concept's home field) and **tight** (how exactly the look performs the
   maths). Far but loose is a metaphor; close but tight is the textbook picture; only far and
   tight is new. Add for each its **second question**: what does pushing this look answer
   next? (The spirograph has a radius knob: the loop count jumps, and the whole theorem
   follows. A look that answers one question is a trick.)
2. **Expand the top corner.** Only the far-and-tight ones with a second question become full
   pairings: the look and its role (vehicle, stunt, new picture); the mapping (which part of
   the look plays each part of the concept, two to five rows); the fun ingredient; the dumb,
   delightful moment; the escalation; where the look breaks; and for a stunt, its size (how
   many dominoes, blocks, people), with a line of arithmetic.

Each hunt ends with a summary table: engine, look, role, far, tight, real or metaphor,
checked or not.

**Second generation (deep runs).** One round gives the first ideas, and first ideas are the
obvious ones. Collect the best ten pairings from all hunts and give them to two fresh agents
to mutate: cross two of them, push one to absurd scale, swap its substrate, run it backwards,
give its parts names and stakes, apply a move it has not had. Their best go to the fit test
beside the first generation.

### 3. Fit test

Deep: a fresh agent that wrote none of the pairings; quick: yourself, honestly. It re-checks
the numbers a pairing relies on itself, without reusing the hunters' scripts: in a trial run
this caught four wrong claims among about sixty. Keep a pairing only if it passes:

1. **Is the concept cool?** Its surprise is real, and the look shows it.
2. **Does it really happen?** A vehicle is faithful, a stunt works at its stated size.
   Check with a few lines of NumPy where possible (a billiard path, a game tree, a truth
   table); otherwise mark "unchecked". A metaphor fails. An unchecked stunt may stay as an
   optional rung only if a checked rung carries the card.
3. **Does the look add something?** It reveals or makes the viewer want to know. A hat fails.
4. **The grin test.** Write the one-sentence pitch; if you can't, it fails.
5. **Is there somewhere to go?** An escalation, or a great break in the look. Without
   either, it is a single trick; keep it only if the trick is great.

Then shape the survivors into cards:

- **Merge**: pairings that found the same look become one.
- **One card per engine and vehicle**: other looks for the same engine become beats of that
  card (a stunt, a new picture), not cards of their own. At most two cards per engine.
- **Fold**: a pairing that failed as a card but has one great moment gives that moment to a
  survivor as a beat (the seven-bounce billiard computer as the "where it breaks" of a Nim
  card).
- **Variety**: ten cards should not be ten board games, nor six stadiums. At most two cards
  from one pantry family.

### 4. Arc sketch

For each survivor, four to seven beats. They need not follow one template; say which shape:
a **vehicle arc** (in the look, play, "why does this work?", the beautiful breakdown,
escalate, back in the look), a **stunt arc** (the cool concept and its beautiful breakdown
first, then the stunt as the punchline that proves how simple it is), or a **quest arc** (a
challenge set at the start and won, or failed, at the end). Mark the beat where the beauty
lives and the beat where the viewer laughs.

**Rough stills (deep runs).** "Visually cool" is the one thing a written judge is bad at. For
the top five, make one scrappy still each with phasor (about ten minutes each, no polish, no
lint pass; see `CLAUDE.md` for the commands), saved as `plans/NAME.play/still_N.png`, and let
the pictures reorder the ranking.

### 5. Cards and hand-off

Write `plans/NAME.play.md`: about ten cards, ranked, your top three marked with a sentence on
why, and at the top a short list (rank, grin sentence, one plain line each). Show the person
that list and your recommendation, and stop. When they pick one, `/scene-plan` takes the card
as its idea and keeps its look. Add what the cards need and phasor lacks to `WISHLIST.md`.

**Verdicts.** When the person reacts to cards ("the spirograph is cool", "too many stadiums",
"that one's a hat"), add one dated line per reaction, in their words, to
`plans/play-verdicts.md`. Step 1 reads it: which moves, looks and kinds of surprise they like
is the best signal there is. Only the person's words go in it.

**Write for the person first, the planner second.** A card opens in everyday words: what is
on screen and what happens, as if describing the video to a friend. No jargon there; if a
technical idea is needed, say what it does, not its name. The technical part comes after,
for `/scene-plan`. Describe ideas to the person the same way in chat: a title alone is not a
description.

```markdown
### N. The grin sentence (the one-line pitch, everyday words)
**What you see:** three to five plain sentences: what is on screen and what happens.
**Why it works:** one or two plain sentences giving the real reason.
**The laugh:** the dumb, delightful moment.
**Where it goes:** the escalation, plainly.
**Where it breaks:** plainly.
**For the planner:**
- Concept: "X because Y" (technical names allowed here). Surprise: which kind.
- Look and role: vehicle, stunt or new picture.
- Mapping: look object -> concept object (two to five rows).
- Arc: shape and four to seven beats; where the beauty lives, where the laugh is.
- Truth: checked (how) or unchecked (what would check it). Size, for a stunt.
- Draws with: phasor objects that could draw it, or what is missing.
```

A worked card, to show the shape only (never reuse its look):

```markdown
### 1. Photograph a clock every 59 minutes and the minute hand runs backwards
**What you see:** a time-lapse of an ordinary wall clock, one photo every 59 minutes. The
minute hand creeps backwards, while the hour hand races forwards and overtakes it. Then the
same clock photographed every 61 minutes, and every 55, each lying in a different way.
**Why it works:** between two photos the minute hand goes almost all the way round, so it
looks as if it went a little way back; a camera can't tell the two apart.
**The laugh:** the slow hand overtakes the fast one, in the opposite direction.
**Where it goes:** one picture, frequencies wrapped round a circle, predicts every lie at
once; then the wagon wheel in films, and the same mistake in digital audio.
**Where it breaks:** almost nowhere, which is why it is a good opener.
**For the planner:**
- Concept: a sampled rotation of f turns per photo looks like f - k turns for any whole k
  (aliasing). Surprise: the eye is lied to exactly, and the lie is predictable.
- Look and role: a clock time-lapse (stunt, play-along).
- Mapping: hands -> two signals; one photo per 59 min -> the sampling rate; what the
  time-lapse shows -> the folded frequencies.
- Arc: stunt. Time-lapse cold open (laugh) -> "how fast is it really?" -> the frequency
  circle and the fold (beauty: frequencies wrapping round a glowing circle) -> 61 and 55
  minutes predicted, then shown -> the wagon wheel.
- Truth: checked: minute hand -6.0 deg per photo, hour hand +29.5 deg per photo.
- Draws with: the hands as `Arrow`s; missing: a frame-rate sampler.
```

## Never

- Write scene code or a full plan; that is `/scene-builder` and `/scene-plan`.
- Keep a look that is only a metaphor, or claim a stunt works when it cannot.
- Keep an engine with no surprise because its look is fun.
- Drop a fun look because it is not beautiful yet.
- Draw a real product's art, characters or levels; draw a generic version.
- Choose for the person: show the cards and stop.
