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
runs write only the cards file. Subagents write to files and return a two-line summary.

### 1. Find what is cool

Read `TASTE.md` and any earlier `plans/*.play.md`, so cards are not repeated. Then find three
to five **engines**, each one sentence, "X is true because Y" or "X can be done fast
because Y", and name each one's surprise (from the list in "The concept must be cool").

- **A topic** ("directivity", "group theory"): the engines inside it. A topic is not an
  engine.
- **Nothing given**: engines from different fields, at least two near the person's
  interests, at least one found look-first (a game or toy hiding a concept).
- **One engine given**: keep it, add two neighbours (a generalisation, a surprising special
  case) so the hunt has room.

Drop an engine with no surprise now.

### 2. Hunt for looks

Deep: three or four hunters in parallel, each with the engines, the house rules, and part of
the pantry (games, toys and rule worlds; life, people and the body; physics, nature and
sound; new pictures and absurd scale). One works backwards, look to concept. Quick: run the
same families yourself, one after another.

For each pairing: the look and its role (vehicle, stunt, new picture); the mapping (which
part of the look plays each part of the concept, two to five rows); the fun ingredient; the
dumb, delightful moment; the escalation it makes natural; where the look breaks; and for a
stunt, its size (how many dominoes, blocks, people). Quantity over judgement, silly ones in.

### 3. Fit test

Deep: a fresh agent; quick: yourself, honestly. Keep a pairing only if it passes:

1. **Is the concept cool?** Its surprise is real, and the look shows it.
2. **Does it really happen?** A vehicle is faithful, a stunt works at its stated size.
   Check with a few lines of NumPy where possible (a billiard path, a game tree, a truth
   table); otherwise mark "unchecked". A metaphor fails.
3. **Does the look add something?** It reveals or makes the viewer want to know. A hat fails.
4. **The grin test.** Write the one-sentence pitch; if you can't, it fails.
5. **Is there somewhere to go?** An escalation, or a great break in the look. Without
   either, it is a single trick; keep it only if the trick is great.

Merge pairings that found the same look. Prefer variety: ten cards should not be ten board
games.

### 4. Arc sketch

For each survivor, four to seven beats. They need not follow one template; say which shape:
a **vehicle arc** (in the look, play, "why does this work?", the beautiful breakdown,
escalate, back in the look), a **stunt arc** (the cool concept and its beautiful breakdown
first, then the stunt as the punchline that proves how simple it is), or a **quest arc** (a
challenge set at the start and won, or failed, at the end). Mark the beat where the beauty
lives and the beat where the viewer laughs.

### 5. Cards and hand-off

Write `plans/NAME.play.md`: about ten cards, ranked, your top three marked with a sentence on
why. Show the person the list (the grin sentence and one line each) and your recommendation,
and stop. When they pick one, `/scene-plan` takes the card as its idea and keeps its look.

```markdown
### N. The grin sentence (the one-line pitch)
- **Concept:** "X because Y". **Surprise:** which kind.
- **Look:** what it is, and its role (vehicle, stunt, new picture).
- **Mapping:** concept object -> look object (two to five rows).
- **Fun:** the ingredient(s); the dumb fun moment.
- **Escalation:** ... **Where it breaks:** ...
- **Arc:** shape and four to seven beats; where the beauty lives, where the laugh is.
- **Truth:** checked (how) or unchecked (what would check it). Size, for a stunt.
- **Draws with:** phasor objects that could draw it, or what is missing (also a line in
  `WISHLIST.md`).
```

A worked card, so the shape is clear:

```markdown
### 1. Eight speakers, eight songs, no headphones
- **Concept:** N speakers can make exactly N beams that do not disturb each other, because
  each beam's loudest direction is every other beam's silence (the beams are the DFT).
  **Surprise:** one table of speakers, many private songs.
- **Look:** a party, eight cheap speakers on a table, eight friends round the room (vehicle).
- **Mapping:** speaker -> sample of the DFT; song k -> beam k; a friend's seat -> a beam
  direction; walking across the room -> sweeping the angle.
- **Fun:** a challenge (no headphones allowed) and play-along; you walk across the room and
  the songs change like radio stations.
- **Escalation:** run backwards, it is eight microphones listening to eight people at once.
  **Where it breaks:** a beam aimed for one pitch points elsewhere at another, so a whole
  song smears; fixing that is the second half.
- **Arc:** vehicle. Party cold open -> walk the room -> "why eight?" -> the arrows that
  cancel, the beams as the DFT (beauty: the prism polar flower) -> the song that smears ->
  the fix -> back at the party (laugh: the friend between two beams hears a mash-up).
- **Truth:** checked for one frequency at half-wavelength spacing; broadband unchecked.
- **Draws with:** `ac.PhasedArray`, `ac.Directivity`; missing: several beams carrying their
  own signals at once.
```

## Never

- Write scene code or a full plan; that is `/scene-builder` and `/scene-plan`.
- Keep a look that is only a metaphor, or claim a stunt works when it cannot.
- Keep an engine with no surprise because its look is fun.
- Drop a fun look because it is not beautiful yet.
- Draw a real product's art, characters or levels; draw a generic version.
- Choose for the person: show the cards and stop.
