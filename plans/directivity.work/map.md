# Map: directivity (round one, merged and crossed)

Sources: `merge/partA.md` (physicist, analyst, textbook writer, hearing engineer), `partB.md`
(linear algebraist, geometer, combinatorialist, probabilist), `partC.md` (dynamicist, duality
hunter, story, archivist), `partD.md` (cinematographer, musician, phasor expert, 2swap student).
Repeats across the four parts are merged into one line with every lens tagged.

Tags: Phy physicist, Ana analyst, Txt textbook writer, Hear hearing engineer, LA linear
algebraist, Geo geometer, Comb combinatorialist / number theorist, Prob probabilist, Dyn
dynamicist, Dual duality hunter, Story story (skeptic, newcomer, puzzle, misconception), Arch
archivist, Cin cinematographer, Mus musician, Phx phasor expert, 2sw 2swap student.
Flags kept: (checked) = a lens computed it; (check) / (unverified) / (approx.) = still to verify.
★ = one of the strongest ideas (list at the end). Headphone-relevant ideas carry **[HP]**.

## Counts

| Branch | Prefix | Round one | Target (both rounds) | Status |
| --- | --- | --- | --- | --- |
| Opening questions | Q | 98 | 40 | met |
| Destinations | D | 44 | 20 | met |
| Central pictures | P | 118 | 40 | met |
| Ways of seeing | W | 27 | 20 | met, thinnest (one line per insight, many ways each) |
| The math | M | 44 | 20 | met |
| Cases | C | 46 | 20 | met |
| Connections | X | 40 | 20 | met |
| Things to hear | H | 46 | 20 | met |
| Transitions | T | 44 | 20 | met |
| Endings | E | 34 | 20 | met; many are "ledger" or "back to the opening" variants |
| Crossings | K | 17 | 12 | met |

No branch is short in count. Short in kind (for round two): ways of seeing that are not
Fourier, arrow or matrix (topology, hyperbolic or projective views beyond P104); 2-D and ring
arrays (planar grids, circular arrays, the headband as a curved array) have few pictures;
wideband and time-varying beams (moving talkers, adaptive beams learning) have few; the
headphone itself (what goes on two earcups and a band, end to end) has no single picture;
endings that are not recaps; "run backwards" and "another scale" variants of most pictures.

## Shared ruler and conventions

c = 343 m/s. λ: 100 Hz 3.43 m; 343 Hz 1 m; 500 Hz 68.6 cm; 1 kHz 34.3 cm (k = 18.3 rad/m,
period 1 ms, λ/2 = 17.15 cm ≈ head width); 2 kHz 17.15 cm; 4 kHz 8.6 cm; 8 kHz 4.29 cm (λ/2 =
2.14 cm); 20 kHz 1.7 cm. Head radius a ≈ 8.75 cm. [Phy, Ana, Txt, Hear]
Two recurring arrays [Txt]: **1 kHz demo array** N = 8, d = λ/2 = 17.15 cm, L = 1.37 m;
**headband array** N = 8 mics, d = 2.14 cm, L = Nd = 17.2 cm (15 cm centre to centre), λ/2 at
8 kHz. Convention to fix once: θ from broadside, u = sin θ, ψ = kd sin θ; endfire and
differential-mic formulas use the cosine from the axis; say so on screen when switching.
Bridges the viewer lacks (introduce before use): wave and wavelength; phase delay kΔ ("one
wavelength of extra path is one turn"); superposition; far field (parallel rays); intensity
∝ |p|²; 1/r; dB; solid angle. [Ana, Phy, Txt]

---

## 1. Opening questions (Q)

**Everyday beams and size**
- Q1 Walk round a loudspeaker playing music (or a friend turns away): the cymbals leave, the bass stays. Why? Predict which frequencies reach you behind it. [Phy, Txt, Story, Cin, Mus, 2sw]
- Q2 Is walking round a big loudspeaker the same as turning a treble knob? [Dual]
- Q3 Turn your back while talking: people lose your consonants, not your vowels ("s" dies first); a bass drum sounds the same from every side. [Story, Mus, Phx]
- Q4 A 25 cm woofer and a 2.5 cm tweeter play the same 3 kHz tone: step to the side, which goes quiet? Nobody aims a subwoofer; everyone aims a tweeter. [Phy, Ana, Story]
- Q5 Why can't you find the subwoofer with your eyes closed, yet you can point at the tweeter? [Story]
- Q6 A lighthouse throws a beam, a foghorn fills the sea: same job, why is one narrow? [Phy, Arch]
- Q7 You hear round a corner but cannot see round it; both are waves (34 cm against 0.5 µm). How can anything send sound in a beam? [Txt, Story, Arch, 2sw]
- Q8 Cup a hand behind your ear, or both hands to shout: how much does it help, and why more for "hey!" or a whistle than a hum or a drum? (Reciprocity before it is named.) [Phy, Story, Cin, 2sw]
- Q9 A megaphone makes you louder in front with no battery: does it amplify? Why a cone and not a tube; shape or size? [Phy, Geo, Cin]
- Q10 Isn't a bigger speaker just a louder speaker? [Story]
- Q11 Why are concert speaker stacks tall thin sticks, hung curved? [Txt]
- Q12 Every point of a cone sends exactly the same sound at the same moment: why should the sum care where you stand? [Ana]
- Q13 A 50 cm bird dish is useless for an owl's hoot and wonderful for a wren. Why? [Story]
- Q14 Lighthouses, radio telescopes, bats and dolphins all have big mouths for their waves. Why must a radio telescope be valley-sized when your 3 mm pupil out-resolves Arecibo (0.77′ vs 2.9′)? [Story, Dual, Geo]
- Q15 Why do the rings round a star in a telescope photo look exactly like a loudspeaker's lobes? [Dual]
- Q16 Why does a bat shout at 50 kHz from a mouth a few mm wide, and why does an owl have a dish for a face? [Cin, 2sw]
- Q17 Why is a trumpet brighter with the bell at you, and why do horn players face backwards? [Mus]
- Q18 Is "directional" a property of the sound or of the thing making it? (One speaker, two notes, two patterns.) [Mus]
- Q19 Rain on a wide roof is a big source. Does it beam? [Prob]
- Q20 Paint a loudspeaker's loudness on a globe round it: what does the map look like, and how much of it is bright? [Geo]
- Q21 Does a line of speakers beam into a disc, a fan, a cone or a pencil? [Geo]
- Q22 The Dungeness concrete wall (~60 m, unverified) was built to hear aeroplanes. Why so enormous, when a shaving mirror focuses light? [Arch]
- Q23 Old photos show soldiers under giant twin horns ("war tubas") metres apart, a tube to each ear. What were they making bigger? [Arch]

**Two sources, many sources**
- Q24 ★ Two speakers, one tone, 1 m apart: twice as loud everywhere? Four times? Silent somewhere? "Put your finger where it is quietest." What shape are the quiet places, and why do they move with pitch? (Hyperbolas → rays; 9.9°, 31.0°, 59.0° at 1 kHz.) [Phy, Txt, Geo, Story, Arch, Dual, Cin, 2sw]
- Q25 The same two speakers playing noise: the silence becomes a whoosh, a jet flanger. What is the whoosh? [Mus, Dual]
- Q26 Eight (or 16) speakers in a row at λ/2: where loudest, and how wide is the loud part: 1/16 of a circle? 1/4? (16: ~6° half power, 7.2° first null.) Predict before the field lights. [Ana, Txt, Dyn, Phx]
- Q27 Why is silence possible at all when every speaker is still on, and does it survive adding a ninth? (No: the polygon has the wrong number of sides.) [Dyn]
- Q28 Eight equal arrows, each turned a little more than the last, tip to tail: what shape, and when are they back at the start? Four arrows: when do they add to nothing? [Dyn, Comb]
- Q29 Huygens: every point of a wave radiates everywhere. Then where does a beam come from? [Arch]
- Q30 Twice as long, half as wide: a hundred wavelengths long, does sound become a ray of light? [Ana]
- Q31 The same array one octave up: narrower, wider, or extra beams? [Txt]
- Q32 sin x/x was the spectrum of a box: why is it a loudspeaker's beam? Is a pulse that can't be short and pure the same question as a speaker that can't be small and directional? [Ana, Dual]
- Q33 A polynomial has roots; an array has directions of silence: the same thing? Why exactly N − 1 nulls, at exactly those angles? [Ana, Phx]
- Q34 How far must you back away before the pattern stops changing (2 m line at 2 kHz: ~47 m)? Walking in, does the loud direction keep its shape? [Ana, Dyn]
- Q35 A chirp 100 Hz → 10 kHz from a row, you 30° off: steady, fading or pulsing? [Dyn, Cin]
- Q36 One click from every speaker at once: one click ahead; to the side, a buzz, a note. Which note? [Dyn, Mus]
- Q37 Clap at the foot of a stone staircase (Chichen Itza) and it chirps back: where does a pitch come from? [Comb, Mus]
- Q38 Twirl a ringing tuning fork by your ear: why is it almost silent four times a turn? (A quadrupole; try it now.) [Mus]
- Q39 Two speakers at 440 and 441 Hz: everyone hears the beat, but not at the same moment. What is moving? [Mus]
- Q40 Clap once in front of a row of mics: what rhythm does the row play, and how does it change as you walk round? [Comb]
- Q41 Sixteen people shout "hey!" at once: 16×, 4× or 256× as loud? (It depends where you stand; that is the video.) [Prob]
- Q42 Add a hundred unit arrows pointing at random: how long is the sum (≈ 10)? A choir of 100 is not 100× one singer in amplitude: what would make it so? [Prob]
- Q43 Off the beam a regular array's phasors are not random at all; why does treating them as random give the right answer? [Prob]
- Q44 Average a faint click 100 times in noise and it clears up. Is that a beam? [Prob]
- Q45 Why does a laser spot sparkle, and a tone swell and fade as you walk through a room? Is that a sidelobe? [Prob]

**Energy**
- Q46 ★ Can a speaker be louder one way without more power? Eight speakers: "8× louder ahead" is half right (8× pressure, 64× intensity, in a sliver; 8× on average). Where was it borrowed from? [Phy, Txt, Prob, Story, Cin, Phx, 2sw]
- Q47 Where does the sound go at a direction of perfect silence, and where does the noise go when a beamformer "rejects" it? (Nowhere: it cancels in the sum.) [Ana, Hear, 2sw]
- Q48 How loud is "nowhere in particular"? Average over every direction: does steering change it? [Prob]
- Q49 Pick a direction at random round an array: what is the chance you are in its beam? [Prob]

**Steering**
- Q50 Can a row of speakers or mics turn its head without moving, only by timing? A lighthouse with no motor; one delay dial and a friend off to the side; Braun (1905) with fixed masts. Does the beam swing the same for every pitch? [Phy, Txt, Hear, Story, Dyn, Arch, Cin, Phx, 2sw]
- Q51 The stadium wave: each person stands a moment after their neighbour. Could speakers do that and send sound diagonally? [2sw]
- Q52 Radar dishes used to turn; new radars are flat and still. What replaced turning? [Phy]
- Q53 Why does turning a beam to 60° make it twice as wide? [Dual]
- Q54 Ghost beams: spread the mics apart, or raise the pitch, and a second beam appears; eight mics λ apart hear 0° and 30° identically. Where is it born, and where have you seen it (a wagon wheel on film)? [Geo, Comb, Dyn, Dual]
- Q55 Is a sonic boom a beam? (The Mach cone is a line array steered by its own motion.) [Phx]
- Q56 A soundbar sends English to one seat and French to the next: why does the bass of both reach both? [Mus]
- Q57 Concert crews put one subwoofer of a pair facing backwards: why does that quiet the stage? [Story, Mus]
- Q58 Here are the eight taps of a filter and eight mics in a row: which is which? Where does the filter's stopband go? (Into the sky.) [Dual]
- Q59 Your phase shifters have 8 settings: can three mics ever cancel a sound exactly? (No.) [Comb]
- Q60 What if you put microphones at the prime numbers? [Comb]

**What an array knows**
- Q61 Two mics, one sound; the second hears it a little late. That lateness is all there is: how much can two numbers know? [LA]
- Q62 Write "from the left" as N complex numbers: what is "from the right", are they perpendicular? All directions trace a curve in Cᴺ: how much room does no direction use? [LA]
- Q63 A beamformer is a dot product. What has a dot product to do with listening? [LA]
- Q64 If you could only count pairs of mics by their distance, what could you know? (The whole power pattern.) [Comb]
- Q65 How many separate, non-overlapping beams can a line make; is there a set where every sound is heard by exactly one? (≈ 2L/λ; the DFT beams.) [LA, Comb, Dual]
- Q66 With only volume knobs and no delays, can any mic arrangement tell front from back? [Geo]
- Q67 Two arrays with different gaps and identical loudness in every direction: possible? (Homometric {0,1,4,10,12,17} and {0,1,8,11,13,17}, checked.) [Comb]
- Q68 Puzzle: four mics, a ruler with seven marks: where do they go to hear the most? ({0,1,4,6}) [Comb]
- Q69 Scatter thirty mics at random on a table: still a beam? Worse, or only different? [Prob]
- Q70 Can a surface reflect equally into every allowed direction, with no favourite? (Schroeder's diffuser.) [Comb]

**Listening, small arrays, the limit**
- Q71 Is a mic's pattern the speaker pattern of the same shape? Is a megaphone played backwards an ear trumpet? Predict yes or no. [Phy, Hear, Dyn, Dual, Arch, Phx] [HP]
- Q72 How long must a row of mics be to pick one voice from a party (metres at 300 Hz, a forearm at 3 kHz; a 10° beam at 1 kHz needs ~2 m)? A parabolic mic hears the quarterback; why can't a phone's 1 cm pair at 200 Hz? [Phy, Hear, Txt, Mus] [HP]
- Q73 The narrowest beam a 20 cm headband buys at 1 kHz ("almost none"), and at 200 Hz (λ = 1.7 m)? Mics along the band or across it? [Phy, Geo, Dual, Phx] [HP]
- Q74 ★ Two omni mics 1 cm apart, far smaller than any wave: can they hear only the front? It feels impossible ("they hear the same thing!"). What does it cost? [Hear, Ana, Story, Dyn, Cin, Mus, Phx, 2sw] [HP]
- Q75 Add the two signals: nothing. Subtract them: a direction appears. Why does minus do what plus cannot, and why does the difference hiss? [Hear, Ana, Prob] [HP]
- Q76 A cardioid capsule has nothing that points: how does one capsule with two openings ignore what is behind it? [Txt]
- Q77 Why does every hearing aid have two holes ~1 cm apart, earbud stems two mics, a phone three? [Hear, Dual] [HP]
- Q78 Push mics ever closer: ever more directional? Uzkov (1946): N tiny mics reach N². Why is your phone not a perfect spy mic, and who sends the bill? [Phy, Hear, Dyn, Arch, LA, Comb, Cin, Phx] [HP]
- Q79 Is there a speed limit on directivity for a given size, and can it be broken? (Mathematically no, physically yes.) Guess a size for 1 kHz. [Ana, Txt, Cin, Phx, 2sw] [HP]
- Q80 How much louder than average can a beam be? Guess for 4 mics (exactly 4). Why is a cardioid exactly 3, the best two-mic pattern 4, the best three-mic 9: why squares? [Comb]
- Q81 How small a patch of sky can a mic be limited to; could a perfect one hear only a 1° circle? [Geo]
- Q82 With 4 mics, how many directions can you silence while keeping one (3)? Can you point a deaf spot at a vacuum cleaner and keep the voice? [LA, Hear] [HP]
- Q83 Old direction finders hunted for the silence, not the peak. Why would a null give direction better? [Arch]
- Q84 What is special about half-wavelength spacing? (The noise from everywhere is "round".) [LA]
- Q85 In a café two mics 2 cm apart hear almost the same: how similar exactly (sin kd/kd)? What does the room's noise look like as a shape in Cᴺ, and can we squash it into a ball? [LA, Prob] [HP]
- Q86 Directivity is a ratio of quadratic forms: where have you met "maximise a ratio of quadratic forms" before? [LA]
- Q87 Can more microphones hear a sound one microphone could not? [Story]
- Q88 Headphones block the world: could they let back only what you look at? With as many mics as you like on your head, how quiet could the other 99 voices get? [Hear, Story, Cin] [HP]
- Q89 Misconception quiz, five true/false: a bigger speaker is just louder; a dish works at every pitch; more mics always narrow the beam; a cardioid needs a sealed box; directivity makes sound. All false. [Story]
- Q90 The random walk was solved for sound 25 years before it had a name: which problem? (Rayleigh 1880.) [Prob]

**The head**
- Q91 Two ears, no dish: how do you know left from right, and why not front from back? A snap in front or behind, eyes closed. [Phy, Txt, Story, Arch, Mus, Phx, 2sw] [HP]
- Q92 Your left ear hears a sound 0.3 ms early: where can it be? (A whole cone.) [Geo]
- Q93 At a party you follow one voice among twenty; a phone mic cannot. What does your head do: is it a nuisance, or a free set of weights? [Hear, LA, Cin] [HP]
- Q94 Your head is 18 cm wide: from what frequency does it cast a sound shadow (ka = 1, ~620 Hz)? Where is the shadow loudest? (A bright spot right behind.) [Ana, Geo]
- Q95 Turn your head toward a voice: how many dB does the turn buy, and from what? [Hear]
- Q96 Sound takes 0.66 ms round your head; you notice ~10 µs, 3.4 mm of path. How? [Hear, Arch]
- Q97 Above what pitch can't the brain trust interaural timing; why is that an integer question; why are you bad at bass and at one middle band? (The ears alias.) [Comb, Dual]
- Q98 A fly (Ormia) with ears 0.5 mm apart finds a cricket to ~2°. How, if 0.5 mm is 1.5 µs? (approx., check) [Hear, Arch] [HP]

---

## 2. Destinations (D)

Obvious first, then past it.
- D1 **Big sources beam, small ones don't; only size in wavelengths matters.** Beam ≈ λ/L rad; first null at sin θ = λ/L, where the edge-to-edge path difference is one λ; the same speaker is omni in the bass and a torch in the treble. [all]
- D2 **A pattern is a sum of arrows.** Each piece of the source sends an arrow turned by its delay; beam where they line up, null where they close into a polygon (after one full turn of total curl, kL sin θ = 2π). Huygens, Young, Rayleigh, Braun and a beamformer draw the same chain. [Cin, Phx, Dyn, Arch, LA, Geo, Comb, Prob]
- D3 **Escaping against trapped.** Off the beam the chain is trapped on a circle of diameter 1/sin(ψ/2) however many arrows are added (random: ≈ √N); on the beam it grows like N. Directivity is the ratio of an escaping orbit to a trapped one. [Dyn, Prob]
- D4 **A beam is borrowed, not made (a loan, not a gift).** Interference moves energy between directions; D = peak/average = 4π I_max/∫I dΩ; the average is fixed by Σ|wₙ|² (Parseval). [Phy, Txt, Prob, Comb, Story, Arch, Cin, 2sw]
- D5 **D is a ratio of areas on the sphere.** D = 4π/Ω of the equivalent flat-top cap, cos α = 1 − 2/D (cardioid 70.5°, hypercardioid 60°); the sky is 41 253 square degrees, D ≈ 41 253/(θ°·φ°). [Geo, Arch]
- D6 **Steering is just delay, i.e. the shift theorem.** A linear phase ramp slides the pattern in sin θ, not θ, so a steered beam widens as 1/cos θ₀ (twice at 60°); true delays steer every pitch (a mirror), phase shifts steer each pitch differently (a prism). [Phy, Txt, Ana, Story, Arch, Geo, Mus, Cin, Phx]
- D7 **Spacing beyond λ/2 lets ghosts in: aliasing, Nyquist in space.** The array knows path difference only mod λ; two coprime sparse arrays recover it mod the product (CRT, a vernier). [Txt, Ana, Comb, Geo, LA, Dyn, Dual, Mus, 2sw]
- D8 **Listening is the same film backwards (reciprocity).** G = Gᵀ; a mic array hears in exactly the beam it would shout in, so every speaker picture is a listening picture and a headband can be designed as loudspeakers. [Phy, Hear, Txt, Ana, LA, Dyn, Dual, Story, Arch, Cin, Phx, 2sw] [HP]
- D9 **Angle and frequency are one variable, ψ = 2πf d sin θ/c.** Walking round and changing pitch slide along the same curve; off-axis is a comb filter / low-pass; "grating lobe" and "repetition pitch" are one thing; at every angle a source is a filter. [Phy, Txt, Mus, Dual]
- D10 **The pattern is the Fourier transform of the aperture seen through a window** (|u| ≤ 1). A small source's transform is wide and the window sees only its flat top; beamwidth × aperture ≈ λ is "short pulse, wide spectrum". [Phy, Ana, Txt, Geo, LA, Dyn, Dual, Cin, 2sw]
- D11 **A row of mics is an FIR filter with its taps in space**: averaging = broadside beam, windows = tapers, shift = steering, aliasing = grating lobes, zeros = nulls. [Dual, Txt]
- D12 **The time domain says the same.** Clicks from all elements agree in one direction; off axis they smear over L sin θ/c, and a period longer than the smear cannot tell: low notes don't beam. [Dyn, Txt, Mus]
- D13 **Directivity counts.** D = N at λ/2, ≈ 2L/λ for a line, 4πA/λ² for an aperture, (n+1)² for order n; the number of independent beams and of big eigenvalues; Shannon's 2BT in space. [Ana, Txt, Comb, Prob, Dual]
- D14 **An array is a polynomial in z = e^{iψ}.** Nulls are its roots on the unit circle (regular or star polygons); frequency sets how much circle real directions see; steering rotates it; design is root placement. [Ana, Comb, LA, Dual, Cin, Phx, 2sw]
- D15 **Sidelobes are spectral leakage; a taper is a window** (Hann, Dolph–Chebyshev equiripple). [Ana, Txt, Dual, Arch]
- D16 **The pattern is a shadow**: |wᴴa(θ)|, one fixed vector's shadow on a moving one; a null is a(θ) ⊥ w. [LA]
- D17 ★ **D is a Rayleigh quotient**, |wᴴa₀|²/(wᴴΓw), Γ the inertia of the cloud of steering vectors (entries sin kd/kd). D = N exactly at λ/2, three ways: the cloud is round (Γ = I, Cauchy–Schwarz, delay-and-sum optimal); hat box + Parseval; cross terms average to sinc(kd) = 0 ("the dice are the direction"). [Txt, Hear, Ana, LA, Geo, Comb, Prob] [HP]
- D18 **A line's directivity is a 1-D integral** (Archimedes' hat box); broadside D ≈ 2L/λ (a disc), endfire ≈ 4L/λ (a pencil) for free: D = N at λ/4 endfire. [Geo, Comb, Prob, Cin, Story] [HP]
- D19 **Beam width comes from size, D from the number of independent elements**: a sparse random array over 500λ has a hairline beam but D ≈ N, the rest a fog at 1/N. [Prob]
- D20 **Size alone does not beam; size with order does** (rain on a roof, a breaking-up cone). [Prob]
- D21 **Subtraction makes direction.** Two close omni mics, delayed and subtracted, make a cardioid at any size; the pair takes a spatial derivative, and a derivative along an axis is a dot product with it: that is where cos θ comes from. [Hear, Phy, Ana, Txt, Dual, Story, Dyn, Arch, Cin, Mus, Phx, 2sw] [HP]
- D22 **Superdirectivity is real and almost always too expensive.** The signal shrinks like (kd)ⁿ while mic hiss does not (~6 dB/octave per order toward the bass); the beam is built from parts outside the window that never radiate; huge nearly cancelling weights. "Size buys direction cheaply; cleverness buys it expensively." [all home fields, LA, Geo, Comb, Prob, Dyn, Dual, Story, Arch, Cin, Mus, Phx, 2sw] [HP]
- D23 **The thin directions are the multipoles.** For close mics Γ's eigenvectors are (1,1,1), (−1,0,1), (1,−2,1) = monopole, dipole, quadrupole = differential mics, eigenvalues 1, (kd)², (kd)⁴; order n is (1 − z)ⁿ. [LA, Comb] [HP]
- D24 **The ceiling and its dial.** Closer spacing raises max D toward N² (endfire, Uzkov); past ≈ 2L/λ eigenvalues it divides by tiny ones; diagonal loading Γ + μI is the one knob between max D (superdirective) and max WNG (delay-and-sum); they agree only at λ/2. [Txt, Hear, Ana, LA, Geo, Comb, Prob, Dual] [HP]
- D25 **There is a best mix and a size bound.** Of α + (1−α)cos θ the hypercardioid (α = ¼, D = 4) wins and has a back lobe; a body of radius a reaches about (ka + 1)². [Hear, Ana, Txt, Comb, Geo, 2sw] [HP]
- D26 **Var(X − Y) = 2σ²(1 − ρ) is the whole trade**: close mics cancel correlated diffuse noise and double uncorrelated hiss. [Prob] [HP]
- D27 **Nulls are cheaper and sharper than beams.** N mics place N − 1 exact nulls; a null on one loud interferer buys 20 dB+ where the beam buys 6 dB on everything; MVDR finds it by minimising power; nulls locate better (flat peak, steep zero: loop finders, monopulse). [Hear, LA, Arch, Story] [HP]
- D28 **Directivity is distance and quiet.** D in dB is the voice's gain over diffuse babble; with D you can stand √D times farther (critical distance). [Hear, Mus, Prob, LA, Cin] [HP]
- D29 **Beamforming is signal averaging in space**: signal ×N, noise ×√N, SNR ×N (9 dB for 8 mics). [Prob, Comb, Story, Hear]
- D30 **Orthogonal beams are a change of basis.** At λ/2 the DFT columns are N beams at once (Butler matrix, FFT); random directions in Cᴺ are nearly orthogonal anyway (|cos|² ≈ 1/N). [LA, Prob, Txt, Dual]
- D31 ★ **Your head is a two-element array with a baffle.** ITD up to 0.66 ms goes ambiguous above ~760 Hz (the ears' Nyquist); the shadow works once ka > 1 (~620 Hz): Rayleigh's duplex theory from two numbers, directivity plus aliasing. [Phy, Txt, Hear, Dyn, Dual, Story, Arch, Mus, Phx, 2sw] [HP]
- D32 **Two sensors on an axis measure one cone.** The cone of confusion is Young's fringe spun round the ear axis; real weights cannot tell front from back (a delay can); three non-coplanar baselines, a pinna or a head turn pin a direction. [Phy, Txt, Hear, Geo, Arch, Story, Mus] [HP]
- D33 **Far field is a first-order Taylor term.** Close in the chain winds into a Cornu spiral and an array focuses on a point, not a direction. [Ana, Dyn, Geo]
- D34 **Order against chance.** Regular sparse arrays make ghosts, random ones a fog, designed ones (Gauss sums, sunflowers, quadratic residues) exactly √N everywhere; the beam's opposite, perfect diffusion, is just as hard. [Prob, Comb]
- D35 **A budget the viewer can compute**: from aperture, frequency and mic count, the D possible and its noise cost. [Phy, Hear] [HP]
- D36 (Feel) The sinc is a picture: equal arrows bending into an arc, loudness = chord over arc, silence = a chain closed into a circle. [Ana]
- D37 (Feel) One sentence explains a woofer, a telescope, a radar, a hearing aid and a concert stick; one picture at every scale (EHT, pupil, dish, crystal). [Txt, Dual, Cin]
- D38 (Feel) A beam is an improbable coincidence made certain: in one direction N strangers agree. [Prob]
- D39 (Feel) A beamformer is a drummer who un-staggers a rhythm into one hit. [Comb]
- D40 (Feel) The sky is a frequency axis: a beam a band-pass, a null a notch, the hemisphere one period. [Dual]
- D41 (Feel) The world of sound is sorted by size in wavelengths (a head is a 600 Hz object, a tweeter a 4 kHz one); bass everywhere and treble beaming now feels obvious. [Cin, Story]
- D42 (Feel) The whole zoo of arrays is one landscape the viewer has walked, cliffs (grating lobes) included. [2sw]
- D43 (Feel) "Listening toward" is a sum of rotating arrows, and you already do it; a directional headphone is a second, steerable head. [Hear, Mus, Phx, 2sw] [HP]
- D44 (Feel) Physics doesn't forbid tiny beams; it bills for them. [Cin, Phx]

---

## 3. Central pictures (P)

Each: **fills / moves / proves**.

**Fields and the beam appearing**
- P1 **The pebble** [Cin]. One bead, warm/cool rings to the edges, a probe circle / rings breathe, the probe circle grows dimmer / small source sends equally everywhere; p ∝ 1/r.
- P2 ★ **The fan of dark rivers (two sources, ripple tank)** [Phy, Txt, Geo, Story, Arch, Cin, 2sw]. Two beads, field as heat map or complex hue / d grows λ/4 → 4λ, dark rays born at endfire swing in with a soft click; f rising gives the same film; a listener dot's meter dips at each river / silence where paths differ by λ/2 (9.9°, 31.0°, 59.0° at d = 1 m, 1 kHz); rivers per side ≈ 2d/λ; none below λ/2; hyperbolas straighten into rays.
- P3 **The spear condenses / the field becoming a beam** [Txt, Cin]. A line at λ/2 gains beads N = 2 → 32, camera pulls out ten, a hundred lengths / ripples blur into one bright spear with faint feathers; a ring of probes reads the same profile at every radius past 2L²/λ / the beam is superposition; it narrows as 1/N; side lobes (~−13 dB) stay.
- P4 **The polar curve rising out of the field** [Phx]. `ac.Interference`/`PhasedArray` full frame / `blend` → intensity freezes ripples to spokes; `ac.Directivity` revealed on top / the polar plot is what the field does far away.
- P5 **Huygens' wall / the opening / the lift** [Phy, Arch, Cin]. A flat source (or a slit in a wall) with a wavelet at every point; or a camera rising off one bead / width 10λ → λ/4: flat front fraying at the edges → a circle; 64 ripples merge into a marching front / one rule makes both the beam and the everywhere-wave; spread ≈ λ/width.
- P6 **Doorway: sound against light** [Txt]. A 1 m doorway from above / 343 Hz floods the room, 500 nm leaves a 0.5 µrad beam (inset) / one formula θ ≈ λ/L for both facts.
- P7 **The staircase of path differences / path as a shadow** [Txt, Geo]. Array with parallel rays at θ, a right triangle per element; or feet of perpendiculars on the direction line / triangles stack into a staircase, each step a turning arrow; θ steepens it / extra path = x·û (a dot product), phase linear in n, ψ = kd sin θ the one number.
- P8 **Near to far: the pattern is born at a distance** [Cin, Phx, Geo, Phy]. A 1 m, 32-source line at 3.4 kHz; near it a tube of hot spots / ride along a wavefront or a 50× log zoom-out; the tube becomes a cone, spokes straighten; a sagging wavefront flattens (sag L²/8r); arrival-time parabola straightens / direction exists only far away; far field from ~2L²/λ (check convention).
- P9 **The concert field from above** [Story]. Venue, crowd dots, a cardioid sub pair / toggle the delay: the stage floods, back on: a dark pool / two sources and one delay make quiet with no wall.
- P10 **The image source** [Dual]. A source over a hard floor, its mirror image, a spectrum beside / raise the source: lobes multiply in space and notches in frequency together / a wall makes a 2-element array and a 2-tap comb at once.
- P11 **The moving fringes** [Mus]. Two speakers, ten listeners / 440 vs 441 Hz: fringes sweep once a second, listeners pulse like a stadium wave / beats are an interference pattern moving past you.
- P12 **Speckle field** [Prob]. Intensity in front of a random array / a listener walks, meter flutters; source jitters, grains rearrange / off-beam intensity is exponential, grain size = beam width.
- P13 **Rain on a roof** [Prob]. 200 sources on a disc, polar curve / random phases: grainy, round; a "temperature" knob orders them and the beam grows out of the grain / size without order has no beam.

**The chain of arrows**
- P14 ★ **The curling chain closing into polygons and stars** [all 16 lenses]. The complex plane owns the frame; N arrows tip to tail, hue by element (kept all video), white resultant; source and direction ray as a corner glyph / θ sweeps, each arrow turns ψ more: straight (beam) → arc → closed N-gon (null) → "a polygon and a half" (sidelobe, chord = diameter) → star {N/m} (next nulls; gcd > 1 traces a smaller polygon several times) → straight at ψ = 2π (grating lobe); N grows 4 → 200 into a smooth arc / loudness = chord; null when total curl is one turn, sin θ = λ/L; nulls = roots of unity; sidelobe ≈ 2N/3π of the peak (−13.5 dB; exact N = 8: 0.229, −12.8 dB); steering = pre-rotating the arrows.
- P15 ★ **The circumscribed circle** [Ana, Txt, Dyn, Phx]. Same chain with the faint circle through its joints and the half-angle triangles / ψ grows, the circle shrinks (radius 1/(2 sin ψ/2)), chain slides round / chord = 2R sin(Nψ/2) ⇒ |AF| = sin(Nψ/2)/sin(ψ/2) with no algebra; = the geometric series (zᴺ−1)/(z−1); the chord never exceeds the diameter ("trapped").
- P16 **Closing polygons and stars, a grid** [Dyn, Comb]. Closed chains at every null: N = 5 pentagon/pentagram, N = 8 octagon, square twice, {8/3}, folded segment / one chain sweeps and pauses at each closure / nulls are N-th roots of unity summing to 0; N − 1 of them.
- P17 ★ **Escaping against trapped** [Dyn]. Two chains side by side, on- and off-axis, N 8 → 128, camera pulls back / the on-axis line grows forever; the off-axis chain loops its small fixed circle / on-axis ∝ N, off-axis ≤ 1/sin(ψ/2): why big sources beam.
- P18 **The continuous chain: an arc** [Dyn, Ana]. N → ∞ at fixed length / straight → semicircle (chord 2/π) → circle (null) → 1.5 turns (2/3π, −13.5 dB) / sinc = chord over arc, Φ = kL sin θ.
- P19 **The chain draws the pattern (the walker)** [Txt, Phy, Story, 2sw]. Polar plot centre stage, chain small in a corner / a listener walks the rim leaving a trace of radius = chord; N = 2, 4, 8, 16 redraws / the polar plot is |resultant| vs angle; doubling N halves the width.
- P20 **Polygon spinning in time** [Dyn]. The rigid chain rotating at ω, its shadow scrolling as a waveform / beam: wide swing; null: closed polygon spins, shadow flat / pressure = Re(S e^{iωt}); a null is silent at every instant.
- P21 **The tip's trail (rosette)** [Dyn]. Only the chain's end, ψ over 2π / a rosette with N − 1 petals through the origin / the pattern is a closed orbit; periodicity = grating lobes.
- P22 **Tapered chain** [Dyn, Txt]. Hann arrows (long middle) beside uniform / sweep / closes later (wider beam), sidelobe loops shrink to curls; the piston is a naturally tapered line (−17.6 dB).
- P23 **Hansen–Woodyard over-curl** [Dyn]. Endfire chain pre-bent into a half circle by π/N / peak drops, neighbours close sooner / curling at the target narrows the beam (~1.8× endfire D): the first taste of superdirectivity.
- P24 **The arc winding into a Cornu spiral** [Ana, Dyn, Txt, Phy]. On-axis listener's chain for a long source / walks in from 3·2L²/λ: ends wind into the two eyes; chord wobbles / far field = first-order Taylor; near a big array you focus on a point (0.18 m at 10 kHz: 1.9 m) [HP].
- P25 **On-axis piston: Fresnel zones** [Dyn]. Equal-area rings and their chain / listener slides in, chord swings 2 → 0 / silent points on axis; far field when the arc is under half a turn.
- P26 **The phasor stack (Cᴺ made visible)** [LA, Phx]. N small unit circles, one arrow each, under a wavefront (or `filt.PhasorField` clocks) / θ sweeps, arrow n turns n·ψ / a direction *is* a list of N phases, linear in n: a(θ) is all the array knows.
- P27 **Ordered curl against random wander** [Prob]. One chain / jitter element positions: the circle unwinds into a walk / regular off-beam power goes to a few sidelobes and exact nulls; random spreads it; both average N.
- P28 ★ **The two walks** [Prob]. Chain of 16 with a direction needle on the array / on the beam a straight line of 16; off it crumples inside a circle of radius √N = 4 / on-beam N, off-beam ≈ √N: power ratio N.
- P29 **The ladder of N** [Prob]. Chains at N = 4, 16, 64, 256, camera pulling back / straight ×4, walk ×2 per step / D grows as N.
- P30 **A thousand walks, one cloud** [Prob]. Endpoints pile into a Gaussian blob, beam endpoint far right / radii² become an exponential with mean 16 / off-beam power averages N, speckle statistics.
- P31 **Curlicues: aligned, random, quadratic** [Comb, Prob]. Three 101-arrow walks / laid in sync; circles of radius N and √N / quadratic phase (near-field, mis-focus) ends exactly √p away (Gauss sum, checked).
- P32 **Half-and-half cancellation** [Geo, Ana, Txt, Story, 2sw]. Aperture L with a λ-high right triangle / halves pair point by point, λ/2 apart, thin arcs joining / first null sin θ = λ/L from one triangle.
- P33 **The accordion chain** [Dyn]. Superdirective chain: long alternating arrows, tiny chord, fuzz at each tip / spacing shrinks, arrows grow to keep the pattern, fuzz balloons / directivity from a small array costs noise; up to N² at a diverging price. [HP]

**Circle, window, Fourier**
- P34 ★ **The unit circle of z (Schelkunoff)** [Ana, Dual, Arch, Cin, Phx, 2sw]. Unit circle, N − 1 zeros as beads (or `cx.DomainColoring` of (z⁸−1)/(z−1) in prism hue), a bright visible arc, a walker with lines to every zero / θ sweeps: product of distances drawn live as the polar plot; raise f: arc lengthens (2kd), wraps past z = 1 (grating lobe); lower: a sliver near z = 1 (omni); steer: arc rotates; drag a zero: a silence moves / nulls are roots; loudness a product of distances; at low f no ordinary weighting beams (the arc never reaches the roots).
- P35 **The invisible region holds the superdirective beam** [Ana, Dual, Arch, Phx]. P34 with a short arc, |AF| as radial height all round / crowd the zeros into the arc: the invisible part shoots up by orders; the domain colouring off the arc blazes / a superdirective beam is the visible sliver of a huge function, stored not radiated. [HP]
- P36 **The Fourier window** [Ana]. Aperture a(x) below, transform A(u) above, the window |u| ≤ 1/λ lit and mapped to a polar plot / shrink the box (window sees the flat top: omni); grow it; raise f (window widens: same film); phase ramp slides it / pattern = transform through a window; steering = shift; fattening 1/cos θ.
- P37 ★ **The periodic pattern through the window of real directions** [Phy, Txt, Ana, Geo, Comb, LA, Dyn, Dual]. A long u (or ψ) axis: an endless row of main lobes labelled by integers m, the slot |u| ≤ 1 bright, a semicircle of real directions projecting down onto it (ticks crowd at the edges) / steering slides the row; widening d (or f) squeezes it until lobe m = ±1 walks in (sooner from one side when steered); superdirective weights tower outside / steering is a shift; grating lobes are aliasing (d < λ/(1 + |sin θ₀|)); superdirectivity spends its effort in directions that do not exist. 18 cm earcup pair: fine below ~950 Hz for endfire steering. [HP]
- P38 **The Ewald sphere (3-D k-space)** [Geo]. The array's FT as fog (sheets for a line, rods for a plane, a lattice of copies), a thin sphere of radius 2π/λ / frequency inflates the sphere through the fog: rings (sidelobe cones), next lattice copy (grating lobe); steering moves its centre / far field = FT on a sphere; a line beams in rings; a planar array cannot tell front from back; Bragg peaks.
- P39 **Taper slider / mowing the side lobes** [Ana, Txt, Arch]. Weight bars, pattern in dB, roots on a corner circle / uniform → triangle → Hann → Dolph–Chebyshev: lobes sink and level like a mown lawn, main lobe fattens, roots slide / lower sidelobes cost width; equiripple is optimal (Chebyshev minimax); edge smoothness sets decay (1/u, 1/u², 1/u³).
- P40 **One aperture, frequency swept (L/λ dial, breathing flower, 40-second searchlight hold)** [Phy, Txt, Cin, 2sw]. One polar curve or the intensity field, full frame / f 100 Hz → 10 kHz: circle → lobe → petals bud one per λ; each frequency leaves its curve in spectrum colour (a nested prism fan); at d = λ new beams bloom at the sides / width ≈ λ/L, sidelobe count ≈ L/λ; a fixed array is good over about an octave.
- P41 **The piston sweep (balloon from sphere to finger)** [Phy, Txt, Story, Arch, Phx]. A cone in a wall, 3-D balloon, a one-λ ruler shrinking / chirp, ka 0.18 → 18, rings bud / beaming starts near ka ≈ 1 (30 cm woofer ~360 Hz), first null 1.22λ/D (the Airy number); why tweeters exist.
- P42 **Aperture ↔ pattern pairs** [Dual, Story, Cin, 2sw]. Split frame, weights and pattern vs sin θ; third panel, a pulse and its spectrum / widen, then rect → Hann → Gaussian → two points (cos fringes) → comb (comb) / the pattern is the aperture's FT; constant width product; the pairs look identical to the viewer's own.
- P43 **The ladder of scales / speaker beside telescope** [Dual, 2sw]. One still Airy pattern; objects swap round it (woofer at 4 kHz, pupil, Arecibo, Earth for the EHT, audio spotlight) / only the L/λ label changes / 1.22 λ/D for light, radio and sound.
- P44 **The axis that lies down** [Dual]. Eight FIR taps on a time axis / the axis tilts into a floor; taps become mics; a plane wave sweeps / array sum and filter sum are the same expression, ψ for Ω.
- P45 **The beam map: angle × frequency** [Phx, Dual, Comb]. Heat map, θ across, log f up / the main lobe a funnel narrowing upward, grating lobes as twin funnels above c/2d (Comb: curves u₀ + m·c/(fd), one per integer); a playhead row lifts into the polar curve; a column is the filter at one angle; averaging over a speech band blurs ghosts, keeps the m = 0 stripe / every polar plot at once; off-axis is low-passed; broadband smears grating lobes.
- P46 ★ **The ψ-strip** [Mus]. One curve |sin(Nψ/2)/(N sin ψ/2)| across the width, two dials "angle" and "pitch" / turn either, the same cursor slides; a tone's loudness follows / walking and changing pitch are one move; periodic in ψ; only [−kd, kd] visible.
- P47 **Space-time stripes and the (k, ω) cone** [Dual]. Mic position across, time up: a wave is tilted stripes / delay-and-sum shears them upright; 2-D FT: plane waves become lines inside the cone |k| ≤ ω/c / a beamformer is a fan filter; the visible region is the cone.
- P48 **Pattern multiplication / the Mills Cross / descent into one element** [Dual, Arch, Cin]. Element ⊛ comb, element pattern × array factor; or two crossed thin arrays whose fan beams meet in a pencil; or a zoom into one bead that is itself a mic pair / swap the element (omni, cardioid, piston); grating lobes cut by the element / convolution ↔ product; earcup pair × cross-head pair. [HP]
- P49 **The beam as a product of pairs** [Comb]. 8 mics under an FFT-butterfly tree / each level's cos pattern multiplies into the 8-mic pattern; more levels → sin x/x / 1+…+z⁷ = (1+z)(1+z²)(1+z⁴); sin x/x = Π cos(x/2ᵏ) (checked).
- P50 **The cyclotomic tree** [Comb]. 1+…+z¹¹ and its integer factors, the 12th roots coloured by order / each factor claims its roots; patterns multiply / pattern multiplication is factoring over the integers.
- P51 **The atlas of all arrays** [2sw]. Tiles of small polar plots: columns d/λ, rows steering (or N) / camera drifts; the frontier d/λ = 1/(1 + sin θ₀) drawn; diagonals of constant Nd/λ light together / one frontier curve; the main lobe depends on L/λ only.
- P52 **The directivity ladder** [2sw]. Log-log D vs L/λ, the line 2L/λ; icons (mouth, tweeter, column, bat, melon, headband, radio dish) / a frequency knob slides them / one rule organises everything; the headband sits bottom-left where only superdirectivity helps. [HP]
- P53 **2-D lattices: square, hex, sunflower** [2sw, Comb]. Reciprocal lattice dots with a disc of radius k; or a grid beside a golden-angle sunflower with heat-map patterns / frequency grows the disc, steering slides it; the grid sprouts four copies, the sunflower a low haze; hex tolerates ~13% wider spacing / grating lobes are lattice points in the visible disc; irrational placement spreads them into a floor.
- P54 **Shadow on a curve, torus of phases** [LA, Comb]. For N = 2 or 3, a(θ) as a curve on a torus, w a fixed arrow / projection traces the pattern; integer positions: the line closes (grating lobes); golden-ratio: it never closes / steering moves w; commensurate = periodic ghosts.
- P55 **Two combs and the Chinese remainder theorem** [Comb]. Coprime sparse arrays (M = 3, N = 4) each full of ghosts / source moves; their product keeps only the true direction; {0,3,4,6,8,9} drops onto a line / each knows direction mod its spacing; together mod the product (a vernier).
- P56 **The prime array** [Comb]. Mics at primes to X, pattern in prism glow, Farey marks / lobes rise at 1/2, 1/3, 1/5, 1/6 to |μ(q)/φ(q)|; 1/4 never (checked to 20 000) / arithmetic in positions shows as lobes at rationals (a showcase, ties to `prism_primes`).
- P57 **Ghosts into fog** [Prob]. Polar dB pattern of a 5λ regular line / positions jitter: full-height ghosts sink into a grainy floor at −10 log N; total power bar fixed / randomness trades ghosts for fog; width came from aperture.
- P58 **Vanishing sums with quantised phase** [Comb]. 8 pegs on a circle, k arrows / k = 3 never closes (all 120 tried); 12 pegs, k = 5 closes / Lam–Leung: exact nulls need k in ℕp₁ + ℕp₂.
- P59 **The pair matrix** [Comb]. N × N grid coloured by separation / diagonals slide off into a triangle histogram that plays into the Fejér kernel; remove mics / the power pattern depends only on the co-array (Toeplitz).
- P60 **The ruler puzzle (Golomb)** [Comb]. Ruler with 7 marks, four tokens, arcs labelled / tokens hop, repeats flash; settles on {0,1,4,6}; 5 on 10 marks has no perfect answer / four mics measure every separation seven do.
- P61 **The budget in bins / quadratic-residue diffuser** [Prob, Comb]. p direction bins with glowing sand, or a wall of wells n² mod 7 / mirror: all in one bin; random: uneven skyline; QR: exactly p each (|FFT|² = 7,…,7, checked) / a beam and a diffuser are two ends of one budget.

**Energy and the sphere**
- P62 ★ **The balloon of fixed volume and its ghost sphere** [Phy, Story, Arch, Cin, Phx, 2sw]. A 3-D glowing pattern (radius = intensity) inside a glass sphere at the average, a power gauge, latitude mesh of 41 253 sq. deg / N = 1, 2, 4, 8: a finger grows while the body drains; ghost and gauge never move; D counter steps 1, 2, 4, 8 / a beam concentrates, it doesn't create; D = finger/ghost ≈ 4π/Ω (10° × 10° → 412).
- P63 ★ **Archimedes' hat box (sphere → segment → phase wheel)** [Phy, Txt, Geo, Prob, Comb]. Pattern-painted sphere in a snug cylinder / equal-height bands light, each equal in area to its cylinder band; the cylinder unrolls to u ∈ [−1, 1]; the segment winds once round the phase wheel at d = λ/2; a cross-term arrow e^{iψ} spins evenly and averages to 0 / ∮dΩ = 2π∫du; a line's D is a 1-D integral; ⟨cross term⟩ = sin kd/kd = 0 at λ/2 ⇒ D = N exactly.
- P64 **The paint budget** [Txt]. The u-strip with fixed glowing area under the curve / N = 1 → 8: peak ×N², width ÷N, area N; D reads 1, 2, 4, 8 / D = N; redistribution.
- P65 **The flood** [Cin]. Globe unrolled into a light landscape / water pours in, levels at the average; a ruler to the peak is D; source changes dipole → cardioid → line / D = peak over average; dipole and cardioid tie at 3, hyper 4.
- P66 **The equivalent cap** [Geo]. A painted globe / the glow pours into a uniformly lit cap as bright as the peak, half-angle read off / cos α = 1 − 2/D: cardioid 70.5°, hyper 60°, 1 m line at 1 kHz 49°.
- P67 **Darts on the sphere / the beam as a target** [Prob]. Pattern surface round a line array / random darts, each flashing its chain; running average settles at N while the peak is N²; hit rate ≈ 1/D / D is a Monte Carlo average, independent of steering; D counts beam-sized patches.
- P68 **Counting beams (coins on the window)** [Ana, Dual]. The u-segment tiled with adjacent beams of width λ/L / L grows: coins shrink, counter reads 2L/λ (exactly N at λ/2) / D = the number of independent directions = half-wavelengths across the source.
- P69 **The fan of DFT beams** [Txt, LA, Prob, Dual]. Eight beams in eight hues like a hand of cards; the 8 × 8 DFT matrix (or a Butler butterfly) beside / beams appear one by one, each peak on every other's null; a sound sweeps and only one lights / orthogonal beams; an FFT forms all at once; a unitary change of basis.
- P70 **Two monopoles talking** [Phy, Txt]. Two pulsating spheres, a power gauge / pushed together: in step → 4× one, out of step → 0; P = 2P₀(1 ± sin kd/kd) draws itself; at λ/2 exactly 2× / at λ/2 sources don't feel each other (why D = N); close antiphase pairs barely radiate: the transmit face of the noise cost (a bare woofer needs a box).
- P71 **The direction globe** [Geo]. Translucent sphere with loudness glow / the source grows from a dot to a long line: the glow gathers into an equatorial band thinning as λ/L / directivity lives on the sphere; a line beams into a solid of revolution.
- P72 **Disc, cone, pencil** [Story, Cin, Geo]. 3-D surfaces: omni sphere, dipole donut, cardioid apple, a line's broadside pancake / camera orbits; steering folds the pancake into a cone and closes it into an endfire pencil / broadside focuses in one angle (2L/λ), endfire in two (4L/λ).
- P73 **The sinc of spacing, three names** [Prob]. sin kd/kd against d, two dots sliding apart / the curve takes three labels with their pictures: cross term averaged over directions; diffuse-noise correlation; mutual radiation push / the three are one number.
- P74 **The dimming sky** [Prob]. A listener inside a sphere of twinkling incoherent sources / the beam switches on, every source dims by the pattern except a patch ahead; total meter falls to 1/D / DI = fraction of diffuse noise rejected. [HP]

**Steering and time**
- P75 ★ **Delay-and-sum on sliding tapes** [Phy, Txt, Hear]. A row of 8 mics under a tilted wavefront (a clap, a voice); 8 stacked traces like a mixing desk; the sum below / arrivals form a slanted line of spikes; sliders delay each trace until they line up: one spike of 8; a sound from elsewhere stays a staircase (√N-ish), its spectrum a Dirichlet comb / steering without moving; coherent N, incoherent √N; at a fixed angle the array is an FIR moving average (off-axis is dull); true delays steer every frequency. [HP]
- P76 **The click fan / click smear** [Mus, Dyn, Txt]. N elements on the left third, a time axis right, the arrivals' spectrum live / one click: on axis one spike; as θ turns, a train spaced d sin θ/c; continuous: a flat smear of width L sin θ/c / the off-axis response is the aperture read as time; smear = low-pass (zero at c/(L sin θ) ⇔ null at sin θ = λ/L); train spacing = a pitch = the grating lobe.
- P77 **The frequency twin / pitch sweep at a seat** [Phy, Txt, Mus]. Fixed listener 30° off a row (8 at 5 cm); a spectrogram or live spectrum / chirp 100 Hz → 20 kHz: lobes, notches sliding as the angle tilts, a full-height flash at 13.7 kHz / one function read one way a beam, the other a comb filter, periodic in f with period c/(d sin θ).
- P78 **The lighthouse with no motor (the delay staircase)** [Cin, Phx, 2sw, Dyn, Story]. Line of beads with phase clocks; Huygens wavelets and their envelope; a delay dial; a friend off-axis / the staircase of delays tilts, hands fan into a ramp, the front tilts, the beam swings and lands on the friend; beads never move; beamwidth counter grows as 1/cos / sin θ₀ = cτ/d; at cτ = d the front runs along the line (endfire); the array looks shorter from the side.
- P79 **Huygens envelope → Mach cone (the jet is a steered array)** [Geo, Phx]. Elements each emitting a little later; then `ac.Doppler` with ghost beacons left along the path / the envelope tilts; morph into one moving source; speed falls toward Mach 1, the cone closes / steering by delay = a moving virtual source; a delay "slower than sound" has no real angle (invisible region).
- P80 ★ **The sound prism** [Mus, Dyn]. A row of 16 speakers, white noise in, a fan of beams coloured by frequency / fixed phase step: a rainbow; a walker hears a sliding whistle; switch to true delays: the rainbow folds into one white beam (variant: two polar plots, phase-steered squints with f, delay-steered holds) / phase steering squints (sin θ₀ ∝ λ), delay steering doesn't; a sound rainbow is a CD's rainbow. [HP: steer speech with delays]
- P81 **The spotlight of hearing / cocktail ring** [Phy, Hear, Cin, Mus]. Top-down room, coloured talkers on a ring, listener with a headband, beam as a soft cone (fat red at 300 Hz, slim violet at 3 kHz), SNR and per-talker meters / beam steers by delays or gaze; each talker brightens as passed; more mics narrow it, until it breaks into hiss / a receive beam is a selector; DI is the SNR gain; at 300 Hz the beam is as wide as the room. [HP]
- P82 ★ **Reciprocity: the film run backwards** [Hear, Phy, Dyn, Dual, Story, Arch, Cin, Phx, 2sw]. A steered transmit beam (or a speaking trumpet) / time reverses: wavefronts converge on the array at the delays the speakers used; speakers relabel as mics in place; the trumpet becomes an ear trumpet; the overlay pattern never changes / receive pattern = transmit pattern (G symmetric); every picture so far is a listening picture. [HP]
- P83 **Mason's compensator** [Arch]. A hull with receivers, a submarine's slanted front, coiled delay tubes to one output / a dial grows each delay with position until arrivals align and the output rings / delay-and-sum steering is a dial; the operator's own two ears were the null detector (details unverified).
- P84 **The dish as a delay machine** [Story, Arch]. A parabola (or the Dungeness wall at night) with equal glowing paths to the focus / the parabola unbends into a row of mics with delay bars; λ grows and the focal smudge (≈ λf/D) fills the bowl / a dish is delay-and-sum by geometry; mirrors had to be tens of metres.
- P85 **The chord beams** [Mus]. A 1 m line; nested beams for C3, C5, C7; a keyboard at the listener / walking across, C7 drops first and flickers in its sidelobes, C3 barely changes / width ∝ λ/L; nulls fall at different angles per note.
- P86 **The circle walk** [Mus]. A speaker, a listener on a 2 m circle, bass/mid/treble polar curves, a spectrum at the listener / one walk round: bars rise and fall where curves cross the radius / off-axis loss grows with f; only direction changed.
- P87 **The staircase chirp** [Mus, Comb]. Stepped pyramid side view, a clapper, a spectrogram / echoes return as a click train whose spacing grows; a falling chirp is drawn / a periodic structure turns a click into a pitch: a grating lobe heard. (check frequencies)
- P88 **The Leslie** [Mus]. Rotating horn from above, a listener's band-split waveform / 6 rev/s: treble pulses deeply, bass barely; off-axis mouth adds Doppler wobble / a rotating beam is tremolo deepening with f.
- P89 **The rhythm of a clap** [Comb]. Mics with a timeline each, a clap on a big semicircle / broadside one hit; toward endfire a rhythm whose gaps are the positions × sin θ (Golomb {0,1,4,6}: all gaps differ); delays re-align one direction / direction = the tempo of a fixed rhythm.

**Small arrays and the bill**
- P90 ★ **Two dots, one heart (the two-mic cardioid builder)** [Phy, Ana, Txt, Hear, Dyn, Story, Dual, Arch, Cin, Mus, Phx, 2sw]. Two mic dots ~1 cm apart magnified, a plane wave whose direction turns; framings: a two-arrow hinge, front/back traces and their difference, a derivative, or Braun's masts λ/4 apart shrinking to two earcup ports; a polar plot, a delay slider T, meters for D and sensitivity / the wave circles; the rear is delayed and subtracted; the difference's length traces a heart; T = 0 figure-8 (D 3), cT = d/3 hypercardioid (4), cT = d cardioid (3, exact rear null); then f falls: the heart keeps its shape but shrinks (∝ kd) while a grey hiss disc stays / two blind sensors make a directional pair at any size; shape is free, loudness is not (cardioid 1 cm: −8.8 dB at 1 kHz, −22.7 dB at 200 Hz). [HP]
- P91 **Plus against minus** [Hear]. Two dots, two polar plots growing together / the wave turns once: the sum stays a circle (one louder omni), the difference grows a figure-8; prediction beat "which one will point?" / for d ≪ λ all direction is in the difference. [HP]
- P92 **The gradient mic is a dot product** [Hear, Ana]. A plane wave's pressure as a frozen tilted ripple surface, a short rod (the pair) on it / the rod rotates; the height difference of its ends traces cos θ; the wave arrow and rod arrow from one origin give the same projection / p(x+d) − p(x) ≈ d∇p·u: the figure-8 is literally a dot product.
- P93 **The first-order family slider (mix dial balloon)** [Hear, LA, Phx, 2sw]. One big polar plot / 3-D balloon, omni and figure-8 faint, noise dots on a sphere round it, a D(α) curve / α runs 1 → 0: sphere → cardioid → supercardioid → hypercardioid (small back lobe) → figure-8; D 1 → 3 → 3.73 → 4 → 3 (checked) / a single best first-order mix, D = 4 at α = ¼, with a back lobe; a Rayleigh-quotient maximum in a 2-D eigenspace. [HP]
- P94 **Odd numbers make a square** [Comb]. Pattern sphere left, a square of tiles built from L-shapes 1, 3, 5 right / order 0 → 1 → 2: omni → cardioid (3) → hyper (4) → 9 / D_max = Σ(2l+1) = (n+1)²; the 1/3 behind "3" is ⟨cos²θ⟩; Uzkov's N² is the same square.
- P95 **Spherical-harmonic lanterns and the (ka + 1)² staircase** [Hear, Geo]. A head-sized glowing sphere, order 0–3 patterns floating round it like lanterns, D(f) staircase below / f rises; each lantern lights when ka passes its order (a = 9 cm: ka 0.82 at 500 Hz, 1.65 at 1 kHz, 3.3 at 2 kHz) / how directive you can be is size in wavelengths; low frequencies are hard for a head-sized device whatever you do. [HP]
- P96 **Pascal's triangle with signs** [Comb]. Rows 1; 1 −1; 1 −2 1; 1 −3 3 −1 over rows of close mic dots / a wave sweeps; patterns cos θ, cos²θ, cos³θ; on-axis output shrinks like (kd)ⁿ / an n-th order mic is (1 − z)ⁿ, an n-fold root at z = 1; restoring the low end multiplies noise by ω⁻ⁿ. [HP]
- P97 ★ **The noise cliff / snowfall / sinking sliver** [Hear, Phy, Story, Cin, Phx]. Log f axis 100 Hz – 8 kHz: the pair's voice response falling 6 dB/oct and a flat fog of self-noise; or two near-identical 200 Hz traces whose difference is a sliver under a hiss band; or a snowfall of sparkle round the arrows / an EQ lifts the voice flat and the fog lifts into a cliff (12 mm cardioid: +10 dB at 1 kHz, +16 at 500, +22 at 250, computed); drag d wider: the cliff drops but a comb breaks the top (first notch at kd = π: 14 kHz for 12 mm, 8.6 kHz for 2 cm) / small spacing costs noise low, wide spacing costs pattern high: spacing is a trade. [HP]
- P98 **The diffuse sky and its sinc** [Ana, Prob]. Two mic dots in a sphere of twinkling noise; their traces landing as a scatter plot; a correlation-vs-d curve / slide d: the scatter thins to a diagonal needle when close, rounds at λ/2; correlation follows sin kd/kd, zero at λ/2 / at λ/2 mics hear independent room noise (D = N, delay-and-sum optimal); closer, shared noise is both the danger and the opportunity. [HP]
- P99 **The ellipse and the subtraction** [Prob]. Scatter of two mic signals (X, Y) / diffuse noise: a thin diagonal ellipse; "subtract" projects onto the anti-diagonal: it collapses; add self-noise: a round blob that projects full width and dominates / Var(X − Y) = 2σ²(1 − ρ). [HP]
- P100 **The noise ellipse in weight space** [Ana, Hear, Geo]. The (w₁, w₂) plane, constraint line wᴴa = 1, circles ‖w‖ (hiss) and ellipses wᴴBw (diffuse) / d shrinks λ/2 → 1 cm: ellipse flattens into a needle (eigenvalues 1 ± sinc kd: 1.992, 0.008 for 12 mm at 1 kHz); the tangent point runs off with opposite signs; a hiss circle through it balloons; μ is a leash / max D = aᴴB⁻¹a; at λ/2 the ellipse is a circle and both optima agree; WNG = ‖a‖² cos²∠(w, a). [HP]
- P101 ★ **The cloud of directions and whitening** [LA]. One steering vector per direction as a point cloud in 3 real axes, with its inertia ellipsoid; the target a₀ as a bright arrow / spacing shrinks: round ball (λ/2, Γ = I) → cigar with thin wings; apply Γ^{−½}: the ellipsoid inflates to a sphere, the best w is a₀ (matched filter), mapped back it swings onto the thin axes; D 1.0 → 4.0 for 2 endfire mics / Γ is the shape of noise from everywhere; w = Γ⁻¹a₀; "delay-and-sum is optimal" means "the cloud is already round". [HP]
- P102 ★ **The eigenvalue cliff (R heat map, Slepian plunge)** [Txt, Comb, Dual]. Left an N × N heat map of sinc(k d_mn), right its sorted eigenvalues on a log scale / spacing shrinks λ/2 → λ/16: the identity blurs into a band; bars split into a plateau of ≈ 2L/λ (+1) and a cliff (N = 16, L = 2λ: 4.00, 3.99, 3.85, 2.91, 1.08, 0.16, 0.011, 0.0005…); a slider "ask for more D" walks past the edge while a noise meter shoots up / about 2L/λ cheap directions (Slepian's 2WT); past them noise ~1/eigenvalue. [HP]
- P103 ★ **Eigen-patterns: the multipoles fall out** [LA]. Three polar plots over eigenvector bars (1,1,1) omni, (−1,0,1) figure-8, (1,−2,1) four-leaf; log eigenvalue bars / kd decreases; eigenvalues fall at slopes 0, 2, 4; eigenvectors freeze into difference stencils / differential mics are the eigenvectors of the noise; order of difference = multipole = power of kd. [HP]
- P104 **The weights blow up / the pattern shatters** [LA, 2sw]. Weight bars to scale beside the pattern, a rising grey sea of hiss / N = 4 endfire, kd shrinks: D 14.7 → 15.7 → 16 while |w| 5 → 40 → ~5000 (alternating) and WNG −14, −32, −74 dB; then a 0.1% tremor on each weight shatters the pattern / superdirectivity costs 1/eigenvalue in noise; mismatch dominates. [HP]
- P105 **The D-versus-WNG frontier** [LA]. One curve (WNG across, D up), a bead, inset pattern and weights / μ from 0 to ∞; the pattern relaxes, weights shrink / no free lunch but a smooth menu; adding μI is "pretend the noise is a bit rounder". [HP]
- P106 **The null sweeper** [Hear]. Top view, a voice in front, a vacuum cleaner wandering behind, back-to-back cardioids C_F − βC_B / β adapts each few frames, the null swings 180° → 90° (cos θ_null = (β−1)/(β+1)); the cleaner goes quiet each time / one extra mic buys one steerable null; minimising output power finds it (MVDR in miniature). [HP]
- P107 **Nulls as an orthogonal complement** [LA]. Cᴺ cartooned as R³: two unwanted steering vectors spanning a sheet, the target bright / w forced perpendicular to the sheet, unit gain on the target; pattern shows two exact zeros / N mics place N − 1 nulls. [HP]
- P108 **The critical-distance bubble** [Hear, Mus]. A reverberant room plan, a talker with a bubble where direct = reverberant / omni → cardioid → hypercardioid: the bubble grows √3, then 2× (50 m³, 0.5 s: 0.57 m → 1.14 m, computed) / D is how much farther you can stand; reverberation is diffuse noise. [HP]
- P109 **Peak against null: the loop finder** [Arch]. A figure-8 round a pivot, a source on the horizon / turn 5° near the peak (0.4% change) and near the null (9%) / nulls locate more precisely; direction finders, monopulse and the brain compare two.

**The head**
- P110 ★ **The head in a plane wave** [Phy, Ana, Txt, Hear, Dual, Cin, Mus, 2sw]. Top view, a rigid circle (a = 8.75 cm) with two ear beads in a wave from the side; field as glowing pressure; ILD strip below, crest-gap ITD marker / f 200 Hz → 8 kHz: waves wrap round like water round a post; past ka ≈ 1 a shadow forms; by ~6 kHz deep, with a bright spot behind; ILD 0 → ~15–20 dB (approx., check) / the λ/size rule makes the head a baffle above ~620 Hz; below, only timing (ITD up to 0.66 ms): the duplex split. [HP]
- P111 **The Woodworth path / ITD on a clock** [Hear, Txt, Phx]. The head outline, a side wavefront; or two phasor hands at the ears and a µs counter / a bead runs a sin θ straight plus aθ round; clock reads 0.66 ms at 90°, ~10 µs at 1° / ITD = (a/c)(θ + sin θ); the brain resolves millimetres of path.
- P112 **Cone of confusion: hyperbolas spun into cones** [Hear, Phy, Geo, Arch, Story, Mus]. Two sources' field (P2) rotating about their line, each dark hyperbola sweeping a cone; a head grows between, the sources become ears / a source slides round one cone (front, top, back) and the ITD clock is still; a 10° head turn splits front (ITD shrinks) from back (grows); a pinna filter parts their spectra / two sensors on an axis cannot tell a cone's points apart; turning, a third sensor or a pinna breaks it. [HP]
- P113 **Triangulation on the sphere** [Geo]. The direction globe / pair A draws a latitude circle, pair B a second crossing it twice, pair C (off-plane) picks one; mics on a headband and earcups as three axes / a direction needs three non-coplanar baselines. [HP]
- P114 **The projective fold** [Geo]. A real-weight array's globe pattern / chords join antipodes glowing alike; the globe folds onto a hemisphere; a delay breaks the symmetry into a cardioid / f(−û) = conj f(û): to tell ahead from behind you need time.
- P115 **Grating lobes across the head** [Hear]. One mic per earcup, 18 cm, a polar plot / f 300 → 4000 Hz: side nulls reach endfire near 950 Hz; above, lobes sprout; a talker at 60° flickers / the cross-head pair is a low-frequency tool. [HP]
- P116 **Wavefront and pinna** [Hear, Phy]. One enlarged ear, a click from above then front / reflections off folds reach the canal as 2–3 close copies; a notch moves with elevation (6–10 kHz, approx., check) / one ear is directional at high f by comb-filtering itself.
- P117 **Ormia's seesaw** [Hear, Arch]. Two eardrums joined by a lever / a 1.5 µs lead drives the rocking mode; tiny delay becomes a big amplitude difference / coupled oscillators (normal modes) amplify a phase difference: a mechanical differential mic, with its noise weakness. (numbers unverified) [HP]
- P118 **The war tuba** [Arch]. A head beside two horns ~3.5 m apart piped to the same ears / the source crosses; ITD max 0.66 ms vs ~10 ms; the angle for a 10 µs JND shrinks / a wider baseline turns a fixed time resolution into a finer angle (angle ≈ cΔt/baseline). (spacing unverified)


---

## 4. Ways of seeing (W)

- W1 **A direction**: N phases on N clocks; a point on an N-torus; a sampled e^{inψ}; a Vandermonde column [LA]; the tempo of a fixed rhythm [Comb]; a list the array "knows" [LA].
- W2 **Path difference**: projection of x onto û (a shadow, a dot product); time between a front touching neighbours; the front's tilt in wavelengths [Geo, Txt]; a right triangle with hypotenuse L and short side λ [Geo].
- W3 **Why a big source beams**: edge-to-edge path reaching λ [Phy, Story, Arch]; chain closing (P14) [all]; Fresnel half-and-half pairing [Ana, Txt, Story, 2sw]; Huygens flat front vs curling short front [Phy, Txt, Dual, Arch]; FT, rect ↔ sinc [Phy, Ana, Txt, Dyn, Dual, Cin, 2sw]; uncertainty Δ(sin θ)·L/λ ≈ 1 [Phy, Ana, Txt, Hear, Dual]; optics' single slit, a laser spot growing [Phy, Hear, 2sw]; counting beams in the window [Ana, Dual]; click smear vs period [Txt, Dyn, Mus]; energy: D ≈ 2L/λ with fixed paint [Txt]; bounded orbit vs linear growth [Dyn]; a crowd clapping lands together in one direction [Story]; scale model at 10× frequency (unverified history) [Arch]; a bass that stays as treble dims [Mus].
- W4 **The sinc / array factor**: chord over arc; FT of a box; N → ∞ Dirichlet; the integral done once [Ana]; iterated rotation z, zw, zw² on a circle [Dyn]; geometric series "end minus start over one step" [Dyn]; DTFT of N ones [Dyn, Dual, Story]; Fourier series of a pair histogram (Fejér) [Comb]; a product of two-mic patterns cos x cos 2x cos 4x [Comb]; a dot product / shadow [LA].
- W5 **Nulls**: closed polygons; roots of unity of zᴺ − 1; Fresnel pairing; zeros of a box's FT at u = m/L [Ana, Txt]; a(θ) ⊥ w, one linear condition [LA]; a dark river [Cin]; a notch in a noise spectrum, a whoosh when it moves [Mus]; geometry = algebra = number theory = silence [Comb, Geo].
- W6 **Energy is borrowed / D**: balloon and ghost [Phy, Cin, Phx, 2sw]; paint budget [Txt]; flood water level [Cin]; equivalent cap, 1/D of the sky [Geo, Prob]; darts / Monte Carlo [Prob]; cross terms vanish like sines over a period [Phy]; Parseval after the hat box [Txt, Ana, Comb, Arch, 2sw]; Cauchy–Schwarz [Txt, Ana, LA]; counting independent looks [Ana, Comb, Prob, Dual, 2sw]; crest factor [Dual]; Kraus' square degrees [Arch]; a lens redirects light, a megaphone matches impedance [Phy]; low-entropy vs maximum-entropy spread [Prob]; signal-to-diffuse-noise gain, √D distance, (n+1)² modes [Hear, LA, Prob, Mus].
- W7 **Steering**: delay lines on tapes [Phy, Txt, Hear]; shift theorem, curve slides through the window [Phy, Ana, Txt, Dual, Geo, Comb]; rotating the visible arc or all zeros [Ana, Comb, Dual, Arch]; pre-rotating each arrow [Txt, Dyn, Story, 2sw]; a virtual tilted face / tilted front [Phy, Txt, Dual, Cin]; a marching band wheeling, refraction [Phy]; a moving virtual source (Mach) [Geo, Phx]; projection: L cos θ₀ looks shorter [Txt, Ana, Geo]; shear space-time stripes upright [Dual]; tilted pipes (Mason) [Arch]; a stadium wave / pinball pulses [2sw, Cin]; moving the k-sphere's centre [Geo]; rotating w [LA]; turning a head [Mus].
- W8 **True delay vs phase**: beam squint; a mirror vs a prism; linear phase vs constant phase shift in a filter [Ana, Txt, Dyn, Dual, Mus].
- W9 **Delay-and-sum**: sliding tapes; sum of rotating arrows; spatial DFT; projection onto the steering vector; matched filter in space; FIR moving average in time [Hear, Txt]; a drummer un-staggering a rhythm [Comb]; signal averaging [Prob].
- W10 **Grating lobes**: a periodic copy entering the window [all math]; chain straight again at ψ = 2π [Dyn, Dual]; the k-sphere touching the next sheet [Geo]; the wagon wheel in space, aliasing in time [Geo, LA, Dyn, Dual, Mus, Phx]; an array measures path mod λ like a clock measures mod 12, CRT recovers the lost integer [Comb]; repetition pitch, a CD's orders, the staircase chirp [Mus, 2sw]; lattice points in the visible disc [2sw]; the ears' ambiguity [Dyn, Dual].
- W11 **Side lobes**: window tables (−13.3, Hann ≈ −31.5 dB) [Dual]; Gibbs ringing of sharp edges [Dual, Ana]; tapered chain curls [Dyn]; equiripple Chebyshev [Arch, Dual]; the chain going round more than once [Ana].
- W12 **Reciprocity**: film backwards [Phy, Hear, Story, Dual, Dyn, Arch, Cin, Phx]; Helmholtz swap [Phy]; paths same length both ways [Txt]; G = Gᵀ, transpose [Phy, Txt, Hear, LA, Dual]; same weights wᴴa read both ways [Txt, Hear, Ana, Story]; "if I can hear you through it, you can hear me" [Story]; sonar's two-way pattern is the square [Txt]; cupped hands both ways [Cin, 2sw].
- W13 **Delayed subtraction (the differential mic)**: a phasor difference; a spatial derivative; a dot product with the axis (P92); a comb 1 − e^{−iωτ'}; a high-pass ∝ iω undone by an integrator [Hear, Ana, Txt, Dual]; Braun's masts at λ/4 [Arch, Phy]; a two-arrow hinge [Dyn]; Taylor p(x+d) − p(x) ≈ d ∂p/∂x [2sw, Dual]; the first difference 1 − z⁻¹ [Dual].
- W14 **Superdirectivity and its cost**: hidden lobes outside the window [Phy, Ana, Geo, Dual]; zeros crammed into a tiny arc [Ana, LA, Dual, Arch]; shrinking heart over a fixed hiss disc [Phy, Hear, Mus]; nth difference = nth derivative, (iω)ⁿ [Ana, Txt, Hear]; multipoles [Phy, LA]; spherical harmonics (n+1)² [Ana, Hear, Geo, 2sw]; high-Q oscillator storing reactive energy (Chu) [Phy, Arch, Dual]; needle ellipse, eigen-cliff, inverting a near-singular matrix [Ana, Txt, Hear, LA, Comb]; subtracting nearly equal big numbers (numerical differentiation from ODEs) [Txt, Hear, Geo, Story]; evanescent parts [Hear, Phy]; transmit face: drivers nearly cancel, radiate nothing [Txt, Phy]; a bet on correlation that loses when correlation breaks (mismatch, hiss) [Prob]; accordion chain [Dyn]; weights as towering alternating bars [Cin, 2sw]; noise snowfall / hiss in the bed [Cin, Mus, Phx]; borrowing past the cliff [Comb]; Var(X − Y) [Prob].
- W15 **Mismatch**: a 1% gain error at 1 cm is a fifth of the difference at 250 Hz, half at 100 Hz (check) [Txt]; a 1 dB error leaves |1 − g| = 0.12 against 0.18 at 500 Hz: front/back only 3.5 dB [Mus]; 0.5 dB collapses a superdirective pattern toward omni [LA].
- W16 **D = N at λ/2 / why λ/2 is special**: Γ = I, the cloud is a ball [LA]; sinc zero [Prob]; ψ sweeps exactly one turn [Comb, Geo]; elements don't push on each other [Phy, Prob]; DFT's orthogonal columns [LA, Txt]; N independent noises averaging [Hear, Dual].
- W17 **√N against N**: random walk; variances add (only the diagonal survives); signal averaging; choir +10 log N vs +20 log N [Prob, Comb, Hear, Story].
- W18 **Directivity as counting**: N; 2L/λ; (n+1)² = 1 + 3 + 5 + …; big eigenvalues; non-overlapping beams; beam patches on the sphere [Comb, Prob, Ana, Dual].
- W19 **Diffuse-noise rejection**: a dimming sky; the same sphere first as "directions to average over", then "directions noise comes from"; Γ with sinc entries, output wᴴΓw [Prob].
- W20 **Random vs regular arrays**: ghosts vs fog; extreme values (tallest of M grains ≈ ln M × mean); commensurate vs incommensurate on the torus [Prob, Comb].
- W21 **Size vs order**: a temperature knob on phases; speckle vs beam; a laser vs a bulb the same size [Prob].
- W22 **Front/back ambiguity**: cone of confusion; antipodal symmetry (projective plane); planar FT rods cutting the sphere twice [Geo]; axial symmetry of any line [Comb, Phy, Hear, Txt, Mus].
- W23 **The head**: a two-element array with a sphere between [Phy, Hear, Dual]; Young's two slits [Arch, Story]; a pair with frequency-dependent delay and gain, an HRTF per direction [Hear, LA]; a baffle, an array, a filter bank (the pinna notch) [Mus]; a war tuba made small [Arch]; Wallach's head turn [Arch, Story].
- W24 **Angle = frequency**: the ψ-strip; the angle-frequency map; the click fan; "at every angle a source is a filter" [Mus, Dual, Phy, Txt].
- W25 **Near vs far**: arc vs Cornu spiral [Ana, Dyn]; wavefront sag below λ/8 [Geo, Phy]; Fresnel zones [Arch, Dyn]; beamforming becomes focusing (a lens, a chirp) [Dual].
- W26 **Adaptive nulling**: minimise energy with one constraint (Lagrange); project the noise direction out; a ball rolling downhill in β [Hear]; rank-one update (Sherman–Morrison) [LA].
- W27 **Endfire vs broadside**: disc vs pencil [Cin, Story]; the visible arc at each end of the circle [Cin]; the wave sliding along the line picking each mic up at its moment [Cin]; half the main lobe off the segment's end [Geo].

---

## 5. The math (M)

In order of introduction; each line pairs with a picture.
- M1 **A wave from the oscillator**: p₀ = A cos ωt (x'' = −ω²x) → the air at r copies the cone r/c ago, p = A cos ω(t − r/c); k = ω/c = 2π/λ, λ = c/f. Worked: 1 kHz → 1 ms, 34.3 cm; 17 cm at 1 kHz is 0.496 λ (180°); 1 cm is 29 µs, 10.5°, 0.18 rad. [Phy, Txt, Hear, Dyn, Story, Geo, LA]
- M2 **1/r, intensity, dB**: power over 4πr²; I = p²/(ρc); dB = 10 log (intensity) = 20 log (pressure); −6 dB per doubling of distance. [Phy, Txt, Cin, Mus, Phx]
- M3 **Going complex**: cos x = (e^{ix} + e^{−ix})/2; a delay becomes ×e^{−ikr}; drop the shared e^{iωt}, keep the frozen arrow; e^{ikx} in space as e^{rt} in time. [Phy, Txt, Geo, LA, 2sw]
- M4 **Far field, each drop with its reason**: law of cosines + √(1+ε) → rₙ ≈ r₀ − xₙ sin θ + xₙ² cos²θ/(2r₀); drop the curl when its phase < π/8 → r₀ > 2L²/λ; keep 1/r₀ in amplitude, not in phase; ψ = kd sin θ. Worked (2L²/λ): 1.2 m at 1 kHz 8.4 m; 2 m at 2 kHz 47 m; 20 cm at 4 kHz 0.93 m; 0.18 m at 10 kHz 1.9 m; 15 cm at 2 kHz 26 cm. A talker 1 m from a headband is far at speech frequencies, at the edge or inside at 4–8 kHz. [Phy, Ana, Txt, Geo, Dyn, Arch, Dual] (see R1)
- M5 **Two sources**: |1 + e^{iψ}| = 2|cos ψ/2|; silence at d sin θ = (m + ½)λ. Worked: d = 1 m, 1 kHz → 9.9°, 31.0°, 59.0°; d = 1 m at 343 Hz → ±30°, and loud at ±90° (a surprise); d = λ/2 peanut; out of step endfire; first sighting of the budget: peak 4, average 2. [Phy, Ana, Txt, Story, Arch]
- M6 **N sources, the geometric series**: S = Σzⁿ = (zᴺ − 1)/(z − 1) = e^{i(N−1)ψ/2} sin(Nψ/2)/sin(ψ/2); the half-angle step 1 − e^{iNψ} = −2i e^{iNψ/2} sin(Nψ/2) pairs with chord = 2R sin(half angle). Peak N, nulls at ψ = 2πm/N. Worked, demo array (ψ = π sin θ): first null 14.5°, half power 12.8°, first sidelobe 0.229 (−12.8 dB), "diameter" estimate 1/(8 sin 3π/16) = 0.225; N = 16: 7.2°, ~6°. Bound |S| ≤ 1/|sin ψ/2| off axis. [all]
- M7 **First null and width**: sin θ₁ = λ/(Nd) = λ/L; half power ≈ 0.886 λ/L ≈ 51°·λ/L. Worked: 20 cm at 1 kHz λ/L = 1.7 (no null), 4 kHz 25°, 8 kHz 12°; 18 cm at 2 kHz 72°, 4 kHz 29°, 8 kHz 14°; 10° at 1 kHz needs ~2 m; 1 m at 1 kHz 20°, 10 kHz 2°; 5° at 1 kHz needs 3.9 m; 2 m line 59° at 200 Hz vs 5° at 2 kHz; light through 1 m: 5 × 10⁻⁷ rad. [Phy, Ana, Txt, Hear, Dyn, Story, Cin, 2sw]
- M8 **Continuous line → sinc → FT of the aperture**: S/N → (1/L)∫e^{ikx sin θ}dx = sin(πLu/λ)/(πLu/λ); weights: AF = FT of a(x) at u/λ, visible |u| ≤ 1; DTFT of the weights, sampled at 2πm/N = DFT; sidelobe 0.217 (−13.3 dB); pattern multiplication = convolution theorem; smoothness → decay 1/u, 1/u², 1/u³ (Riemann–Lebesgue). [Ana, Txt, Phy, Dyn, Dual, Story, 2sw]
- M9 **The array polynomial (Schelkunoff)**: AF(z) = a_{N−1}Π(z − z_k); visible arc length 2kd; (1,1)*(1,1) = (1,2,1) binomial: cos²(ψ/2), no sidelobes; factoring 1+…+z⁷ = (1+z)(1+z²)(1+z⁴); sin x/x = Π cos(x/2ᵏ) (checked). [Ana, Comb, Dual, Arch, Phx]
- M10 **Steering = shift theorem**: wₙ = e^{−inβ} → S₀(ψ − β); β = kd sin θ₀ = ωτ, τ = d sin θ₀/c; width Δθ ≈ 0.886λ/(L cos θ₀). Worked: demo 12.8° → ~25.6° at 60°; τ = 0.25 ms per element to 30°; d = 5 cm, 30°: 73 µs; d = 4 cm: 58 µs. Phase-only steering points at sin θ₀ = ψ₀λ/(2πd): moves with λ. [all]
- M11 **Delay-and-sum in time = FIR**: h(t) = Σδ(t − nτ), H = Σe^{−iωnτ} (M6 again, ψ = ωτ), the N-tap moving average. Worked: headband, source at 90°: τ = 62.5 µs, first notch 2 kHz; continuous L = 1 m at 30°: silences every 686 Hz; click train pitch 1/Δt (d = 0.5 m, 30°: 0.73 ms → 1.37 kHz) = the grating lobe f = c/(d sin θ). [Txt, Phy, Ana, Mus, Dyn]
- M12 **Coherent vs incoherent**: N aligned arrows power N², N random arrows power N (cross terms average to 0: the N × N grid of terms, diagonal lit); SNR gain N (9 dB for 8). Worked N = 100: 20 dB; mean |S| ≈ 0.886√N (check); P(|S|² > xN) = e^{−x}. [Hear, Phy, Prob, Comb, Story]
- M13 **Visible region, grating lobes = aliasing**: AF periodic (2π in ψ, λ/d in u); a copy enters when d ≥ λ/(1 + |sin θ₀|); any steer d ≤ λ/2; broadside d < λ; grating equation d(sin θ − sin θ₀) = mλ. Worked: 60° needs d < 0.536λ; headband 2.14 cm safe to 8.0 kHz any steer, 16 kHz broadside; d = 2 cm λ/2 at 8.6 kHz; d = 5 cm: 3.43 kHz (any steer), 6.86 kHz (broadside); demo array at 4 kHz: lobes at ±30°, ±90°; steered 60° with d = λ: ghost at −7.7°; ear-to-ear 17.5–18 cm: λ/2 at 950–980 Hz, λ at ~1.9 kHz. [all] (see R3)
- M14 **Delay quantisation**: one sample at 48 kHz = 7.1 mm; a 2 cm pair spans 2.8 samples, so whole-sample delays reach 5 directions. [Comb] [HP]
- M15 **Directivity and Archimedes**: D = 4π I_max/∮I dΩ, DI = 10 log D; zone between heights u₁, u₂ has area 2π(u₂ − u₁) ⇒ ∮I dΩ = 2π∫I du; a random direction has uniform cos θ; Ω_A ≈ 4π/D; sky = 41 253 sq. deg; 10° × 10° → D ≈ 412 (26 dB). [Phy, Ana, Txt, Geo, Comb, Prob, Arch]
- M16 **D = N at λ/2, three routes**: Parseval (ψ = πu sweeps one period, ⟨|S|²⟩ = Σ|wₙ|²); cross terms Σ sinc(kd(m − n)) all zero at kd = π, for any steering; Cauchy–Schwarz with R = I. Checked: 4.000, 8.000; also N at d = λ, 3λ/2; not between (d = 0.75λ, N = 4: 5.58; λ/4 broadside: N = 4 2.16, N = 8 4.16); d → 0: 1. Planar grids not exactly N (check). [Phy, Ana, Txt, LA, Comb, Prob, Geo, Dyn, 2sw]
- M17 **Long lines and apertures**: ∫sinc² = λ/L → broadside D ≈ 2L/λ; endfire ≈ 4L/λ (checked 2.03, 4.03 L/λ at 10λ, 20λ); endfire at λ/4: averaged cross term sin(2kd p)/(2kd p), D = N in half the length; Hansen–Woodyard ≈ 1.8× endfire (≈ 7.2 L/λ, check); endfire first null √(2λ/L) or arccos(1 − λ/L); aperture 4πA/λ² = (ka)². Worked: 20 cm broadside 1.2 / 4.7 / 9.3 at 1, 4, 8 kHz; 2 m at 2 kHz 23; 1 m at 1 kHz 5.8; 1 m column at 3.4 kHz ~20; 20 cm dish at 4 kHz 54. [Phy, Ana, Txt, Geo, Comb, Prob, Dyn, Mus] [HP] (see R6)
- M18 **First-order patterns**: ⟨u²⟩ = 1/3 ⇒ D = 1/(α² + (1−α)²/3); figure-8 3, cardioid 3, supercardioid 3.73, hypercardioid (dD/dα = 0 → α = ¼) 4 (6.0 dB) = 1 + 3; equivalent caps cos α = 1 − 2/D (70.5°, 62°, 60°; D = 10: 36.9°; 100: 11.5°); order n: (n + 1)². [all home, Geo, Comb, Prob, LA, Arch, Cin, Mus, Phx, 2sw]
- M19 **Two mics make a cardioid**: Y = 1 − e^{−iω(T + d cos θ/c)}, |Y| = 2|sin((ωT + kd cos θ)/2)|; small ω: ≈ kd(cT/d + cos θ) → α = cT/(cT + d); T = 0 figure-8, d/3c hyper, d/c cardioid; output ∝ ω; λ/4 + quarter-period bridge from arrays; order n: (1 − z)ⁿ, (cT/d + cos θ)ⁿ, D to (n+1)²; N close endfire → N² (Uzkov: 2 → 3.997 at kd = 0.1, 3 → 8.99, 4 → 15.99; broadside only 2.25). Worked on-axis level vs one mic: see R2 (cardioid 1 cm: 1 kHz −8.8, 500 Hz −14.8, 250 Hz −20.8, 200 Hz −22.7, 100 Hz −28.7 dB; figure-8 6 dB lower). [Phy, Ana, Txt, Hear, LA, Comb, Dyn, Dual, Story, Arch, Cin, Mus, Phx, 2sw] [HP]
- M20 **White-noise gain**: WNG = |wᴴa|²/(wᴴw) ≤ N (Cauchy–Schwarz), D&S = N; cardioid pair (2 sin kd)²/2 ≈ 2(kd)²; restored by EQ the hiss rises 1/(2(kd)²) in power. Worked: 1 cm cardioid 2 kHz −6 dB, 200 Hz −26 dB; 12 mm cardioid noise rise +22 / +16 / +10 / +4 dB at 250 / 500 / 1k / 2k Hz (hyper ~3.5 dB worse); 1 cm endfire hyper −15.3 dB at 1 kHz, −27.3 dB at 250 Hz; superdirective N = 2, kd = 0.5: −6.7 dB; N = 4, kd = 0.5: −32 dB (D = 15.7); N = 3, kd = 0.1: −46 dB. [Phy, Ana, Txt, Hear, LA, Geo, Cin, Mus, Phx, 2sw] [HP] (see R2)
- M21 **Var(X − Y) = 2σ²(1 − ρ)**: diffuse ρ = sin kd/kd ≈ 1 − (kd)²/6; self-noise ρ = 0. [Prob] [HP]
- M22 **Diffuse coherence**: ½∫e^{ikdu}du = sin kd/kd (an exponential integral from ODEs); 2 cm at 1 kHz: kd = 0.37, 0.98; 2-D field J₀(kd), first zero ~0.38λ (check). [LA, Geo, Prob, Ana]
- M23 **D as a Rayleigh quotient**: a(u)ₙ = e^{ikxₙu}; S = wᴴa; D(w) = wᴴa₀a₀ᴴw/(wᴴΓw), Γ = ⟨aaᴴ⟩ (hat box again) with sinc entries; Γ = I ⇒ D ≤ N at w = a₀; else max D = a₀ᴴΓ⁻¹a₀ at w ∝ Γ⁻¹a₀; whitening Γ^{−½}; the denominator is also the power the array radiates as a transmitter. [Txt, Ana, Hear, Phy, LA, Geo, Comb, Prob, Dyn, Dual, Story, Arch, Phx, 2sw] [HP]
- M24 **Eigen form and the cliff**: w = Σ(vᵢᴴa₀/λᵢ)vᵢ; small kd, N = 3: eigenvalues ≈ 3, (2/3)(kd)², (kd)⁴/67.5, eigenvectors (1,1,1), (−1,0,1), (1,−2,1) (checked at kd = 0.05); cond ~ 1/(kd)^{2(N−1)}; cliffs (computed): N = 16, L = 2λ: 4.00, 3.99, 3.85, 2.91, 1.08, 0.16, 0.011, 0.0005; N = 8, L = λ/2: 6.28, 1.63, 0.085, 0.0014, then < 10⁻⁴. [Txt, LA, Comb, Dual] [HP]
- M25 **Diagonal loading**: w ∝ (Γ + μI)⁻¹a (ridge / Tikhonov); μ = 0 max D, μ → ∞ D&S. Worked headband (computed): D&S broadside D 1.29 / 2.20 / 4.16 / 8 at 1 / 2 / 4 / 8 kHz; endfire 2.20 / 4.16 / 8.0 at 1 / 2 / 4 kHz; optimum endfire 1 kHz D = 63 (18 dB) at WNG −108 dB (impossible); constrained endfire 1 kHz DI 9.4 / 11.3 / 12.4 dB at WNG ≥ 0 / −10 / −20 dB; 500 Hz 6.9 / 9.4 / 10.4; broadside 1 kHz at WNG ≥ 0: 3.2 dB. Endfire wins on a small array. [Ana, Txt, Hear, LA, Geo, Prob] [HP]
- M26 **MVDR and nulls**: minimise wᴴRw s.t. wᴴa = 1 → R⁻¹a/(aᴴR⁻¹a) (Lagrange, one line); R = Γ + σ²bbᴴ nulls b (Sherman–Morrison); w ⊥ a(θ₁…θ_{N−1}) with wᴴa₀ = 1: N equations, N unknowns. [Phy, Hear, LA] [HP]
- M27 **Adaptive null (two cardioids)**: y = C_F − βC_B; null at cos θ = (β−1)/(β+1); β = Re E[C_F C_B*]/E|C_B|². [Hear] [HP]
- M28 **Two-source power with coupling**: P = 2P₀(1 ± sin kd/kd); antiphase close ≈ 2P₀(kd)²/3; woofer front/back 20 cm at 50 Hz radiates 0.0028 (−25.5 dB): why it needs a box. [Phy, Txt]
- M29 **The piston**: 2J₁(ka sin θ)/(ka sin θ) (stated, "the round sinc"); first null sin θ = 0.61λ/a = 1.22λ/D; sidelobe −17.6 dB; D ≈ (ka)². Worked: see R5 (ka = 1 vs first null); 30 cm woofer: ka 0.27 at 100 Hz, 2.75 at 1 kHz, 11.0 at 4 kHz (null 20.4°, D ≈ 120); 10 cm radius at 5 kHz ka 9.16, null 24.7° (checked); mouth ~2 cm: ka 0.18 at 500 Hz, 2.9 at 8 kHz. [Phy, Ana, Txt, Dyn, Dual, Story, Arch, Cin, Mus, Phx, 2sw]
- M30 **The size bound**: modes up to n ≈ ka with reasonable noise ⇒ D ≲ (ka + 1)² (cf. Harrington (ka)² + 2ka; rough). Head a = 9 cm: 3.3 / 7.0 / 18.5 / 58 at 0.5 / 1 / 2 / 4 kHz; earcup a = 4 cm: 3.0 at 1 kHz, 15.5 at 4 kHz; Chu Q ≳ 1/(ka)³. [Hear, Phy] [HP]
- M31 **Critical distance**: r_c ≈ 0.057√(DV/T₆₀); 50 m³, 0.5 s: 0.57 m omni, 1.14 m hyper; restaurant 300 m³, 0.8 s: 1.10 m omni (computed). [Hear, Mus] [HP]
- M32 **Reciprocity**: G(x, y) = G(y, x) (stated); transfer matrices are transposes; sending w = listening conj(w). [Phy, Txt, Hear, LA, Dual]
- M33 **The head**: Woodworth ITD = (a/c)(θ + sin θ), 656 µs at 90°; 1° ≈ 9 µs; free-field straight 18 cm 0.52 ms; phase ambiguous above 1/(2·ITD) ≈ 760 Hz (full period ~1.5 kHz); shadow ka > 1 ≈ 620 Hz; ka = 4.8 at 3 kHz. [all home, Geo, Comb, Dyn, Dual, Story, Arch, Phx] [HP] (see R3)
- M34 **Pairs and co-array**: |A|² = Σ_δ R(δ)e^{iδψ}; uniform R(δ) = N − |δ| → Fejér; D depends only on R(δ). [Comb]
- M35 **Golomb and coprime arrays**: {0,1,4,6} covers 1..6 once; best 5-mic {0,1,4,7,9}, {0,1,2,6,9} cover 1..9 with one repeat; 6 mics reach 13, 7 reach 17 (search); coprime 3, 4: {0,3,4,6,8,9}, lags 0..6, 8, 9. [Comb]
- M36 **Gauss sums and the diffuser**: |Σe^{2πin²/p}| = √p (checked 5, 7, 11, 13, 101); complete the square for every order; Parseval Σ|S_m|² = p². [Comb, Prob]
- M37 **Exotic sums**: primes (1/π(X))Σe^{2πiap/q} → μ(q)/φ(q); Lam–Leung vanishing sums (8 pegs: k = 3 impossible; 12: k = 5). [Comb]
- M38 **Random sparse arrays**: width ≈ λ/L; sidelobe floor 1/N; M ≈ 2L/λ cells, tallest ≈ ln M × mean (Gumbel); N = 100 over 500λ: fog −20 dB, peak sidelobe ~−11.6 dB (check), D ≈ 100. [Prob]
- M39 **Dolph–Chebyshev**: Tₙ(x) = cos(n arccos x) (de Moivre: T₂ = 2x² − 1, T₃ = 4x³ − 3x); x = x₀ cos(ψ/2) puts every sidelobe at 1/T_{N−1}(x₀). [Arch]
- M40 **Time smear and endfire width**: smear L sin θ/c; beam where smear < one period ⇔ sin θ < λ/L; endfire ψ ≈ −kdθ²/2. [Dyn]
- M41 **Mismatch**: back gain g: rear residue |1 − g|; 1 dB: 0.12 against 0.18 (1 cm, 500 Hz): front/back 3.5 dB; 16 dB at 2 kHz. [Mus, Txt, LA] [HP]
- M42 **Fringes, beats, Mach**: fringes at sin θ = mλ/d, screen spacing λz/d; two tones Δf apart rotate the pattern at Δf; jet: τ = d/v, cos θ = c/v. [Mus, Arch, Phx, Geo]
- M43 **Scale numbers**: EHT λ/D ≈ 21 µas; Arecibo 1.22λ/D ≈ 2.9′ (2.4′ without 1.22); eye 0.77′; audio spotlight 40 kHz, 20 cm: ~2.5°; acoustic mirror 9 m at 200 Hz ~11°; war tuba angle ≈ cΔt/baseline. [Dual, Arch]
- M44 **Callbacks at a glance**: ODEs (oscillator, Euler, Taylor/eˣ ≈ 1 + x, d/dt ↔ iω, Q and stored energy, coupled oscillators); linear algebra (dot product, Cauchy–Schwarz, Rayleigh quotient, generalised eigenproblem, change of basis, condition number, ridge, null space, symmetric matrices, circulant → Fourier modes, Toeplitz, Vandermonde); Fourier (geometric series, roots of unity, DTFT/DFT/FFT, shift, Parseval, windows, Nyquist, uncertainty, FIR, convolution, Poisson summation, Dirichlet/Gibbs, Fejér, Slepian 2WT); calculus (dD/dα = 0, Riemann–Lebesgue, Archimedes); probability (random walks, variances add, coherence as an average). [all]

---

## 6. Cases (C)

**Two sources and small N**
- C1 Two sources at λ/2 (peanut, broadside), out of step (endfire), λ (grating pair at ±90°), 2λ, 0.1λ; count lobes on the globe. [Phy, Ana, Txt, Geo, 2sw, Phx]
- C2 λ/4 apart with a quarter-period delay: a heart, the bridge from arrays to differential mics (Braun's masts). [Phy, Ana, Arch, Cin, Phx]
- C3 N = 1: one arrow, omni at every f. [Ana, Cin]
- C4 N = 3 triangle; N = 4 square, doubled segment, square reversed; N = 5 pentagon/pentagram; N = 6 vs 7 (composite traces small polygons repeatedly, prime gives full stars; 1+…+z⁶ irreducible). [Dyn, Comb]
- C5 N = 2, 4, 8, 16 (and 100, 256) at λ/2: width halves, D doubles, D = N each time. [Txt, Prob, Phx]
- C6 Two mics broadside vs endfire, kd π → 0.1: D 2 → 1 broadside, 2 → 4 endfire. [LA] [HP]

**Lines**
- C7 16 at λ/2 (7.2°, −13.3 dB, D = 16); at λ/4 (half the roots invisible, D ≈ 8: "elements don't count, length counts"); at 1.5λ (grating lobes, D ≈ N, three beams per half plane). [Ana, Dyn]
- C8 The 1 kHz demo array at 250 Hz, 1, 2, 4 kHz (near circle, 14.5° null, ±90° grating, a fan of five beams). [Txt, 2sw]
- C9 Steered 0°, 30°, 60°, 90°: fattening, disc → cone → pencil; d = λ ghost at −7.7°. [Phy, Txt, Geo, Dyn, Dual, 2sw]
- C10 Tapers: rect, triangle, Hann (−31 dB, wider), Gaussian (no sidelobes, a laser), binomial (1,2,1), (1,3,3,1), Dolph–Chebyshev −30 dB, 8 elements. [Txt, Ana, Dyn, Dual, Arch, Comb, Cin, 2sw]
- C11 Random spacing (8 over 1.37 m; 16 over 1 m; a radio interferometer): no grating lobes, raised floor ~1/N. [Txt, Dual, Phx, 2sw, Prob]
- C12 Spacing sweep at fixed N: d → 0 (D → 1), λ/2 (N), 5λ regular (ghosts, D ≈ N), 5λ random (fog, D ≈ N). [Prob]
- C13 ±1 alternating weights at tiny spacing: the beam that "should" exist and its invisible spike. [Ana]
- C14 Endfire at λ/2 (equal front and back lobes) vs λ/4 with the right delay (one-sided). [Cin, Comb, Geo, Prob]
- C15 Near field: the same 8-element array at 1 m vs 20 m; a talker at 1 m vs 10 m for a 20 cm array at 4 kHz; 1 m at 10 kHz near to 58 m. [Txt, Dyn, Dual] [HP]
- C16 Phase-steered vs delay-steered broadband speech. [Dyn, Mus] [HP]
- C17 Sparse 2λ array; stadium array d = 0.5 m with a 1.37 kHz repetition pitch at 30°; 4 mics at 2λ₀ across frequency (the fan of integers). [Cin, Mus, Comb]
- C18 Arithmetic arrays: {0,1,2,3} vs {0,1,4,6}; homometric pair; primes; 8- vs 12-step phase shifters. [Comb]
- C19 2-D: square grid (reciprocal lattice, X-ray spots), hexagonal, sunflower; a planar array's front/back mirror removed by a rigid baffle. [Dual, 2sw, Comb, Geo]
- C20 Ring array (smart speakers, `PhasedArray(layout="ring")`): Bessel ring, steers 360° with no shape change. [Geo, Phx] [HP]

**Loudspeakers and everyday sources**
- C21 Woofer vs tweeter: 10 cm radius at 200 Hz and 8 kHz; 25 cm vs 2.5 cm at 3 kHz (ka 6.9 vs 0.69); 30 cm woofer at 100 Hz / 1 / 4 kHz; 1.25 cm tweeter ka = 1 at 4.4 kHz; crossovers near 2–3 kHz. [Phy, Ana, Txt, Story, Arch, Dyn, Cin, Mus, Phx, 2sw]
- C22 A phone speaker (1.5 cm): omni across speech. [Story]
- C23 Mouth (~2–5 cm) for vowels and sibilants: why "s" dies when someone turns. [Phy, Story, Arch, Mus, Phx]
- C24 Concert line arrays: tall, beam vertically, wide horizontally, near field to tens of metres, J-curved (steering by bending). [Phy, Ana, Story, Cin]
- C25 Cardioid subwoofer pair (~λ/4 at 60 Hz ≈ 1.4 m, rear delayed and inverted; check spacing). [Story, Mus]
- C26 Bare woofer (antiphase pair) and its box. [Txt]
- C27 Cupped hand (~10 cm dish), megaphone, trumpet bell (~6 cm, check), ear trumpet; parabolic sports mic (none at 200 Hz, strong at 4 kHz); 50 cm bird dish (above ~1 kHz). [Phy, Story, Cin, Mus, Phx]
- C28 A speaker near a floor: comb notches and lobes together. [Dual]
- C29 Tuning fork (quadrupole); staircase pyramid (~26–30 cm steps, check); foghorn vs whistle; Leslie. [Mus, Arch]

**Mics and hearing devices**
- C30 Headband line of 8 over 17–20 cm at 300/500 Hz, 1, 2, 4, 8 kHz: nothing → beam (λ/L 6.4, 1.9, 0.48); broadside vs endfire (M25); 4 mics over 18 cm; 8 at 5 cm (grating at 6.9 kHz). [Phy, Ana, Txt, Dyn, Arch, Cin, Mus] [HP]
- C31 Two omni mics 1–2 cm apart as a cardioid / hyper at 100 Hz – 8 kHz: shape fixed, hiss price −30 dB → ~0 dB, alias above ~14 kHz (12 mm); 1.5 cm wrong at 10 kHz (kd ≈ 2.7). [Txt, Ana, Dyn, Story, Dual, Arch, Mus, 2sw] [HP]
- C32 Hearing aid: two mics ~10–12 mm, adaptive first order, hyper falling apart below ~300 Hz, real DI ~3–5 dB (check), bass omni. [Phy, Hear, Ana, Story] [HP]
- C33 Earbud stem endfire toward the mouth; near-field proximity boost. [Hear] [HP]
- C34 Two earcups 18 cm apart: broadside forward look, the disc through front/back/up/down, aliasing above ~950 Hz, binaural linking. [Hear, Story] [HP]
- C35 Hearing glasses: 4 mics per temple (~7–8 cm) endfire, DI ~7–10 dB upper speech band (check). [Hear] [HP]
- C36 Spherical array (32 mics on 8.4 cm, order 4): its numbers are the head's numbers. [Hear] [HP]
- C37 Three mics: the first quadrupole (D 9, WNG −46 dB at kd = 0.1). [LA] [HP]
- C38 Studio mics: cardioid, super, hyper, figure-8 ribbon (proximity effect = near-field bass boost). [Hear, Arch]
- C39 Interferers: one loud vacuum cleaner behind vs diffuse babble (nulls win the first, D the second); talker at 0°, interferers at 40° and 70°; two talkers and three mics; a crowd with D = 3, 4, 16. [Hear, Txt, LA, Prob] [HP]
- C40 Mismatch: 0.5–1 dB gain error; superdirective collapses toward omni, D&S barely moves. [LA, Mus] [HP]
- C41 Rooms: living room 50 m³ / 0.5 s; restaurant 300 m³ / 0.8 s. [Hear]

**Head, nature, big instruments**
- C42 The head at 200 Hz (ITD only), 700 Hz (shadow begins), 3 kHz (shadow strong, phase ambiguous), 8 kHz (ILD only); front vs exactly behind; ear level vs above on one cone; minimum audible angle ~1°. [Hear, Txt, Geo, Dyn, Dual, Arch]
- C43 Subwoofer at 50 Hz (λ ≈ 7 m): ears see almost no ITD or ILD, can't locate it. [Story]
- C44 Bat (50 kHz, λ 6.9 mm, mouth ~5 mm), dolphin melon, owl facial disc and asymmetric ears, whale at 20 Hz (λ 75 m), Ormia (0.5 mm, kd ≈ 0.05 at 5 kHz), seet alarm call (contested). [Phy, Hear, Story, Arch, Cin, 2sw]
- C45 Big instruments: radio interferometer fringes = cones of confusion ×10⁶; VLA/VLBI; Arecibo; EHT; Dungeness 60 m at 100/500 Hz and a 9 m dish (unverified); audio spotlight. [Phy, Geo, Dual, Arch, Cin]
- C46 Radar/5G/Starlink panels and a Mach 1.6 jet in `ac.Doppler`. [Story, Cin, Phx]

---

## 7. Connections (X)

**Mathematics**
- X1 Geometric series and roots of unity; nulls are N-th roots; the array factor is a DFT row. [Phy, Ana, Txt, Dyn, Story, Arch, Cin, 2sw]
- X2 Dirichlet kernel of Fourier partial sums; Gibbs ↔ the −13 dB edge; Fejér kernel for the power pattern. [Ana, Comb, Cin, Phx]
- X3 DTFT/DFT/FFT; Butler matrix (1961) before Cooley–Tukey (1965) (check). [Phy, Ana, Txt, Dual]
- X4 Shift theorem, Parseval, windows and leakage ↔ steering, budget, tapers. [Phy, Ana, Txt, Dual, Cin]
- X5 Nyquist, aliasing, Poisson summation, the wagon wheel ↔ grating lobes. [Ana, Txt, Hear, Mus, Phx]
- X6 FIR design (windows, Parks–McClellan), z-transform: design beams with a filter routine by renaming Ω to ψ. [Dual, Txt, Mus, Phx]
- X7 Uncertainty (Δt·Δf, Δx·Δk ≥ ½, photon through a slit); Slepian's 2WT / Shannon's 2BT and prolate spheroidal functions (check how far the analogy goes). [Phy, Ana, Txt, LA, Comb, Dual, Cin]
- X8 Cauchy–Schwarz, matched filter, Rayleigh quotient, generalised eigenproblem, whitening (Mahalanobis), PCA/Karhunen–Loève. [Phy, Ana, Txt, Hear, LA, Geo]
- X9 Ill-conditioning, condition number, Tikhonov/ridge = diagonal loading; MUSIC/subspace methods. [LA, Ana, Txt]
- X10 Vandermonde, Toeplitz, circulant (rotational symmetry ⇒ Fourier modes, circular arrays). [LA, Ana, Comb]
- X11 Chebyshev polynomials and minimax. [Ana, Arch, Dual]
- X12 Spherical harmonics, multipoles, Ambisonics; p-orbitals; dimensions 2l + 1, odd numbers summing to squares. [Phy, Ana, Txt, LA, Geo, Comb, 2sw]
- X13 Bessel J₁ (piston, Airy), J₀ (ring array, 2-D diffuse field). [Ana, Prob, Geo]
- X14 Taylor expansion of distance; Fresnel integrals and the Cornu spiral; stationary phase (L/λ → ∞ gives rays). [Ana, Txt, Dyn]
- X15 Archimedes' hat box; uniform cos θ of a random direction. [Phy, Txt, Geo, Comb, Prob]
- X16 Finite differences, numerical differentiation (noise blows up as h shrinks). [Txt, Story, Arch, LA]
- X17 Rotations and orbits, rational vs irrational rotation, Weyl equidistribution, Kronecker on the torus, golden angle. [Dyn, Comb, Prob]
- X18 Random walks, CLT, Rayleigh distribution, exponential intensity, Gumbel extremes; near-orthogonality in high dimension (Johnson–Lindenstrauss); compressed sensing. [Prob, Dyn, LA]
- X19 Golomb rulers, Sidon sets, difference sets (Singer {0,1,3} mod 7, Fano plane), turnpike and homometric sets; CRT and verniers. [Comb]
- X20 Gauss sums, quadratic residues (Schroeder's book), exponential sums over primes, Möbius, circle method, Lam–Leung, cyclotomic polynomials, Viète/Euler product. [Comb, Prob]
- X21 Conics: hyperbolas of constant difference, asymptotic cones; the cardioid as an envelope of circles; projective plane RP². [Geo]
- X22 Ewald sphere, reciprocal lattice, Bragg; projection–slice and the Radon transform (slant stacks). [Geo, Dual]

**Physics, engineering, world**
- X23 Optics: single slit, grating orders, Airy disc and 1.22λ/D, Rayleigh criterion, Fraunhofer/Fresnel, Huygens, Babinet, zone plates, Fourier optics (a lens takes an FT), holography, CD rainbows, speckle. [all]
- X24 Evanescent waves, total internal reflection, Chu/Harrington limits (Q ≳ 1/(ka)³); superdirective antennas abandoned for the same reason. [Phy, Arch, Dual, Hear]
- X25 Antennas and radio: gain 4πA/λ², phased-array radar, 5G/Wi-Fi/MIMO, Starlink, Yagi (endfire, Hansen–Woodyard), radio telescopes, VLA, LOFAR, EHT, aperture synthesis (van Cittert–Zernike; each baseline fills the co-array), Chain Home, monopulse. [all]
- X26 Sonar, ultrasound imaging (delay-and-sum per pixel), time-reversal mirrors (Fink), seismic f-k filtering. [Ana, Txt, Hear, LA, Dual, Phx, 2sw]
- X27 X-ray crystallography: Bragg peaks = 3-D grating lobes, the Patterson map is the co-array, the phase problem is the homometric problem, Photo 51's X. [Comb, Geo, Dual]
- X28 Loudspeakers: woofers omni, tweeters beam, crossovers, line arrays, cardioid subs, the box, sound bars, ultrasonic parametric speakers. [Ana, Txt, Story, Dyn, Mus]
- X29 Megaphone, cupped hands, ear trumpet, speaking trumpet; brass bells and orchestra seating; the Leslie. [Ana, Phy, Arch, Mus, LA]
- X30 Mechanics: coupled oscillators (mutual radiation impedance, Ormia), a marching band wheeling, refraction, Mach cones, boat wakes. [Phy, Hear, Geo, Phx]
- X31 Quantum: a photon through N slits gives the same sin(Nψ/2)/sin(ψ/2). [Phy, Dual]
- X32 Mics and devices: hearing aids, cardioid studio mics, ribbon figure-8, conference ceiling arrays, smart-speaker rings, ANC headphone feed-forward mics, earbud voice pickup, acoustic cameras (sunflower layouts). [Ana, Txt, Hear, Arch, Comb, Mus, Phx] [HP]
- X33 Rooms: Schroeder diffusers; statistical room acoustics (Rayleigh-distributed pressure; diffuse coherence measured by Cook et al. 1955, check); spaced-pair stereo sounds wide; Rayleigh fading and antenna diversity at λ/2. [Prob, Comb]
- X34 GPS and LORAN (hyperbolas from time differences); WWI sound ranging. [Geo, Arch]
- X35 Biology: ears, pinna, owl discs and asymmetric ears, bat noseleaves, dolphin melons, foxes, elephants' rumbles, Ormia. [all home, Dyn, Dual, Story, Arch, Cin]
- X36 Hearing science: duplex theory (Rayleigh 1907), cones of confusion, Wallach's head turn (1940), pinna notches (Batteau 1967), binaural unmasking (~15 dB, check), cue preservation in binaural beamformers. [Phy, Txt, Hear, Arch, Story] [HP]
- X37 History of the idea: Huygens, Young, Rayleigh 1880 random walk and Pearson 1905, Braun 1905, war tubas, Mason's compensator, acoustic mirrors, Bellini–Tosi, Jansky 1932, Michelson 1920, Schelkunoff 1943, Dolph 1946, Uzkov 1946, Mills Cross 1954, Blumlein 1931 shuffler, Ader 1881 (many unverified). [Prob, Arch, Dual]
- X38 Signals course: stacking/averaging repeated measurements; noise adds in power, signals in amplitude. [Prob]
- X39 Everyday: a choir, crowd noise, a stadium chant, laser sparkle, a tone swelling as you walk through a room. [Prob, Story]
- X40 Earlier course results written beside the new ones (M44): the array factor next to the geometric series, D ≤ N next to Cauchy–Schwarz, grating lobes next to aliasing. [Txt, LA, Geo, Comb]

---

## 8. Things to hear (H)

Listening rule [Mus]: anechoic, listener on a fixed-radius circle facing the source (only direction changes); render to one ear or mono when the point is a comb filter; tell the viewer to use headphones.
- H1 **Walk round a source**: music, a voice or pink noise round a loudspeaker or a turning talker; highs leave first; woofer vs tweeter sweeps; then the polar plot that explains it. [Phy, Ana, Txt, Story, Arch, Cin, Mus, 2sw]
- H2 **Angle is a treble knob**: off-axis noise from an array, then a real low-pass on the on-axis sound: the same. [Dual]
- H3 **Bass everywhere**: the same music in front of and behind a speaker. [Story]
- H4 **Two speakers, one tone, a walk across** (binaural): dips at 9.9°, 31°, 59°; count them by ear, then see the rivers; then a chirp and the nulls sweep past. [Phy, Txt, Geo, Story, Cin, Mus]
- H5 **The comb whoosh**: noise from two speakers with a walking listener: a flanger; the flanger is a delay sweeping, the walk a position sweeping. [Story, Dual, Arch, Cin, Mus, 2sw] (doubt: one ear)
- H6 **Walking round an array on a tone**: swells and clean silences at each null, faint sidelobes; 4 sources vanishing at the square/star moments. [Dyn, Comb, Phx, 2sw]
- H7 **Fixed angle, frequency sweeping**: a comb of silences; full-strength flash at the grating-lobe frequency; every 686 Hz for 1 m at 30°. [Phy, Ana, Dyn, Cin, Mus]
- H8 **The click smear / the click that becomes a note**: one click from 8–16 sources at 0°, 15°, 30°, 60°: a click, then a buzz whose pitch falls with angle (repetition pitch; needs d of tens of cm). [Txt, Dyn, Mus]
- H9 **The Dirichlet buzz**: N equal harmonics make a pulse train shaped like the Dirichlet kernel; play it while the beam is on screen. [Ana]
- H10 **Steering by ear with clicks**: eight staggered clicks fuse into one only when delays match. [Phx]
- H11 **A steered beam passing over you**: swell and fall, sidelobes ticking by; pink noise dull off axis; a voice whose treble arrives first and leaves first. [Ana, Txt, Story, Mus, 2sw]
- H12 **The Mach-like sweep**: delays scanned broadside → endfire make a source "fly". [Geo]
- H13 **The ghost**: spacing past λ (or λ/2 steered), a second loud direction; a talker at 30° coming through a beam aimed at −40°; a 5 cm array's ghost leaking back at ~6.9 kHz; the impostor muffled as the band widens. [Phy, Ana, Txt, Hear, LA, Geo, Comb, Story, Dyn, Cin, 2sw]
- H14 **The cross-head pair's flicker**: a talker at 60° through 18 cm earcup mics with a rising chirp. [Hear] [HP]
- H15 **The sound prism**: white noise through a phase-stepped row; a walker hears a sliding whistle; delays fold it back to noise. [Mus] (N ≥ ~12)
- H16 **Phase- vs delay-steered speech** off the target: one coloured and swinging, one clean. [Dyn] [HP]
- H17 **The chord whose notes drop out** (C3, C5, C7 from a 1 m array, a walker). [Mus]
- H18 **The searchlight with two languages**: the far language's bass leaks into each seat. [Mus]
- H19 **The cocktail party / ring**: a beam sweeps eight (or three) talkers, each coming forward; one voice through omni → cardioid → hyper → 4-mic superdirective, hiss arriving last; honest version: others thinner and bass-heavy, not gone (6–8 mics over 15–20 cm give only a few dB below ~1.5 kHz). [Phy, Txt, Hear, LA, Geo, Dual, Arch, Story, Cin, Mus, Phx, 2sw] [HP]
- H20 **Shrink the array, the selection blurs**; spread past λ/2 and a second talker leaks in. [Dual, Arch] [HP]
- H21 **The café test**: babble plus one talker: omni, cardioid (−4.8 dB babble), hyper (−6), 16-element (−12). [Geo, Prob] [HP]
- H22 **Critical-distance switch**: one talker at 2 m in a reverberant room through omni, cardioid, hyper: the room recedes. [Mus] [HP]
- H23 **Plus vs minus**: the sum (louder), the difference (thin, directional), equalised (full, hissier); a voice walking behind disappears. [Hear, Txt, Dyn, Story, Arch, Cin, Mus, 2sw] [HP]
- H24 **The noise bill**: a close pair equalised flat: hiss rising as pitch falls, 6 dB/oct (12 for second order); as d shrinks; wind into a roar; superdirective under-regularised: talker clean over a roar; μ turned: the trade heard; with a 1 dB mismatch the bass from behind returns. [all home, LA, Geo, Prob, Comb, Dyn, Dual, Arch, Cin, Mus, Phx, 2sw] [HP]
- H25 **Eigen-listening**: a café through each eigen-beam of a close 3-mic array: monopole full, dipole thin, quadrupole quiet and bass-less (EQ'd, then not). [LA] [HP]
- H26 **The DFT fan as eight channels** panned round the listener: the array decodes the room into directions. [LA]
- H27 **The null landing**: a vacuum cleaner circling behind drops out each time; one null on one interferer (anechoic; weaker with reflections, say so). [Hear, LA, Mus] [HP]
- H28 **N against √N**: 1, 4, 16, 64 voices random-phase (+6 dB per ×4) then coherent (+12 dB per ×4); mics with their own hiss (3 dB per doubling). [Prob, Comb]
- H29 **Signal averaging**: a click emerging 6 dB per ×4 repeats. [Prob]
- H30 **Walking through speckle**: scrambled-phase speakers, loudness lurching; steady on the beam. [Prob]
- H31 **Off-beam colour**: pink noise from a random sparse array: clean "shh" on the beam, rough and phasey off it. [Prob]
- H32 **Coherence as width**: two mics in a diffuse field sliding apart: the sound moves from inside the head to around it. [Prob]
- H33 **The darts**: each random direction a short tone at its loudness; one loud ping on a hit. [Prob]
- H34 **The rhythm of a clap** across a Golomb row: x x . . x . x, re-aligned into one hit. [Comb]
- H35 **The diffuser**: a clap off a flat wall (a slap) vs a QRD (an even spray). [Comb]
- H36 **Primes**: clicks at prime times, dips and swells (speculative experiment). [Comb]
- H37 **The staircase chirp**, simulated, steps shown. [Mus, Comb]
- H38 **Tuning fork twirl**: four silences per turn. [Mus]
- H39 **Beats as a moving pattern**: 440/441 Hz at two seats, pulses out of step. [Mus]
- H40 **The Leslie**: tremolo deepening with frequency, then Doppler wobble. [Mus]
- H41 **ITD on headphones**: a click delayed 0 → 0.66 ms walks across the head; 10 µs steps; 5 ms splits into an echo (war tuba). [Phy, Ana, Txt, Hear, Dyn, Arch, Cin, Phx, 2sw]
- H42 **The ears alias / duplex**: ITD-only tone at 300–400 Hz moves cleanly, at 1.5 kHz jumps; low hum vs high hiss from the side; ILD-only vs ITD-only. [Phy, Hear, Dyn, Dual, Arch, Mus]
- H43 **Cone of confusion**: front and back with the same ITD and no pinna are identical; add an HRTF, or a small head turn (Wallach): obvious. [Phy, Hear, Geo, Story, Arch]
- H44 **Cue preservation**: a binaural beamformer that collapses to mono (clear, inside the head) vs one that keeps cues (clear and in front). [Hear] [HP]
- H45 **Near field**: walking toward a long source or a piston on axis, loudness wobbles (Cornu, Fresnel zones) then settles to 1/r; a whisper close vs far. [Phy, Ana, Dyn]
- H46 **Reciprocity heard**: record a talker through a mic-array beam; play a tone out of the same array with negated delays and walk round: loudest where the talker stood. Sonic-boom crack as `ac.Doppler` passes Mach 1. [Dual, Phx]

---

## 9. Transitions (T)

**Field to chain to plot**
- T1 Pebble → fan → spear: beads added to one field, never a cut; two speakers become eight. [Cin, Txt]
- T2 The field zooms out until rings are tiny; dark rays become spokes; a ring at the edge reads brightness and unrolls into the polar plot; or the probe ring shrinks to parallel rays (staircase). [Phy, Txt, 2sw]
- T3 The field `blend`s to intensity, the polar curve rises out of it, the field fades. [Phx]
- T4 Zoom on one listener point: the arrows arriving there lay themselves tip to tail; or Huygens wavelets shrink into dots and the opening becomes an array; or the staircase steps become arrows. [Dyn, Arch, Txt, Cin, 2sw]
- T5 The N clock faces lift off and lay head to tail. [LA]
- T6 The chain's length leaves a trail that is the polar plot (walker). [Phy, Txt, Story, LA, Comb]
- T7 Polygon → arc as arrows multiply; arc → Cornu as the listener walks in, and back out. [Dyn, Dual, Ana]
- T8 The chain spinning → its shadow a waveform → the sound. [Dyn]
- T9 The straight chain crumples into a random walk as the needle turns; many walks build a cloud; radii become an exponential whose mean is the sidelobe floor. [Prob]
- T10 Iris close: the polygon closing at a null shot as an iris; the null's black becomes the next scene's black. [Cin]

**Circle, window, transform**
- T11 Polygon vertices lift onto the unit circle: each tip a power zⁿ, the closed polygon the roots of unity; the chain's probe locked to the circle's probe, camera slides across. [Ana, Arch, Phx, 2sw]
- T12 The polar curve's angle axis wraps onto the complex circle like a crown. [Cin]
- T13 The visible arc unrolls into the window |u| ≤ 1; the window bends back onto a semicircle as the polar plot; the u-axis is recognised as a frequency axis and wrapped into the z-plane. [Ana, Dyn, Dual]
- T14 The chain straightens into the source line, which becomes the box a(x) of the Fourier window; the ripple tank's source row is pulled to the bottom edge, its brightness profile drawn. [Ana, Story]
- T15 Aperture widens, pattern narrows, split frame, the width product written and constant. [Dual]
- T16 FIR taps' time axis lies down into a row of mics (and back up). [Dual]
- T17 Space-time stripes Fourier-transform into the (k, ω) cone; tilt a line = steer. [Dual]
- T18 The 1-D window spun about its axis becomes the 3-D k-sphere, whose cut reads as rings on the globe. [Geo]
- T19 D1's comb plotted for every frequency rises into the fan of integers; two fans overlay into the CRT picture; the beam-map row lifts into a polar curve. [Comb, Phx]
- T20 Unit circle shrinks into one tile; camera pulls back to the atlas. [2sw]
- T21 Frequency as colour drift: when f turns the field shifts hue along the spectrum, so frequency never needs a cut. [Cin]

**Sphere and budget**
- T22 The polar plot spins about the array axis into a 3-D balloon (pancake for a line; the cardioid into the mix-dial balloon); balloon flattens back onto the plane. [Phy, Txt, Hear, Story, Phx, 2sw]
- T23 The 2-D field tilts back, the camera rises, the plane becomes the globe's equator. [Cin]
- T24 Globe → hat box → strip → paint budget; the strip extended periodically → the window and the row (C12/P37); or the segment winds onto the phase wheel and its arrow becomes a point on the sinc-of-spacing curve. [Phy, Txt, Geo, Prob]
- T25 Globe unpeels into the flood landscape. [Cin]
- T26 The darts' sphere becomes the diffuse sky: same sphere, first "directions to average", then "directions noise comes from". [Prob]
- T27 The periodic row sampled at the null positions → the fan of DFT beams, the DFT matrix forming beside it; the fan's steering vectors stacked and averaged → the R heat map. [Txt]

**Steering, time, reciprocity**
- T28 The delay-and-sum traces are the staircase turned 90°; the clap rhythm's timelines rotate into the Golomb ruler. [Txt, Comb]
- T29 Click fan → spectrum → ψ-strip; slide by ψ₀ → the click fan tilts → steering; the angle and frequency sliders swap places (beam ↔ comb filter). [Mus, Phy, Ana]
- T30 Phase steering → rainbow → delays → white beam → arrows reversed → a mic array listening. [Mus]
- T31 Time reverses: outgoing wavefronts run back into the array, speaker icons become mics in place; the speaking trumpet runs back into an ear trumpet, shrinks into a microphone, multiplies into an array. [Phy, Hear, Dyn, Dual, Story, Arch, Cin, 2sw]
- T32 Huygens wavelets tilting → a Mach cone round a moving dot → the cone seen round the array axis is the cone of constant path difference; the beam swung to endfire becomes the jet's path. [Geo, Phx]
- T33 Dish unbends into a row of delay bars; Denge concrete → steel dish → radio dish → flat array of dots. [Story, Arch]
- T34 A floor bounce → a 2-element array → a 2-tap comb filter. [Dual]
- T35 Staircase click → chirp; flip time: a chirp into the array → the pitch sweep at a seat. [Mus]

**Small arrays, noise, head**
- T36 The row shrinks to two dots that slide together: arrays become differential pairs; the 8 arrows fold into the accordion as spacing shrinks; reverse: the pair gains elements one by one, a hiss meter climbing per order; the two dots multiply into eight tapes (spread out instead of squeezed). [Phy, Hear, Dyn, Story]
- T37 Braun's masts shrink from metres to centimetres into two earcup ports, keeping the pattern; tuning fork → two out of phase → in phase → N in a row. [Arch, Mus]
- T38 R with N = 2 → zoom into two dots → the cardioid; the noise ellipse's needle direction is the (+1, −1) weight; the flattening ellipse becomes the noise cliff. [Txt, Ana, Hear]
- T39 Noise-cloud chain: torus curve sampled → cloud → squashed into a ball (whitening) → axes become multipole stencils → dipole + monopole slide into the cardioid slider → weights grow → frontier curve; back at λ/2 the ball cut by N axes lights the DFT fan; the weight-space needle is the spectrum outside the k-sphere (one cost, two spaces). [LA, Geo]
- T40 Scatter ellipse projected onto the anti-diagonal; the leftover blob is the hiss, which grows into the price curve vs frequency. [Prob]
- T41 Grating ghosts melt into fog as positions jitter; fog grains become speckle; a random-phase disc cools into a beam. [Prob]
- T42 A head grows round the two dots: the pair becomes the ears; the ITD becomes the cardioid's delay τ; Young's fringe fans spin into cones and a head grows between them; the eight sources fade to two and the pancake becomes the cone of confusion. [Phy, Ana, Txt, Hear, Story, Arch, Dyn, 2sw]
- T43 Horns of the war tuba slide inward until they sit at the ears; two ports appear on each earcup; the cocktail ring's listener is the line of beads curled round a head; ring-array beacons slide onto a headband circle; the head grows mics round its band and becomes the lantern sphere. [Arch, Cin, Phx, Txt, Hear]
- T44 Cardioid heart → its bubble in a reverberant room → the listener's own head as the bubble's first owner; the null sweeper zooms out into the critical-distance room (one interferer → diffuse reverberation). [Mus, Hear]

---

## 10. Endings (E)

- E1 **The ledger around one sum**: Σwₙe^{inψ} (or one chain) at the centre, each result lighting the part it describes: λ/L, N vs √N, d < λ/2, τ = d sin θ₀/c, D = peak/average, 2L/λ, D ≤ N at λ/2, N² and (n+1)² with the bill ~6n dB/oct; read as sum, size, steer, budget, ceiling, cost; costumes and ancestors return for a beat. "Size buys direction cheaply; cleverness buys it expensively." [all home, Dyn, Dual, Story, Arch, Cin, Phx, 2sw]
- E2 **Three readings of the ledger**: LA (a(θ) → wᴴa → Rayleigh → Γ = I ⇒ N → Γ⁻¹a₀ → N² and 1/λ_min: "how well one vector leans on the thin directions of the world's noise"); Prob (N vs √N → D = N → DI = rejected noise → Var(X−Y)); Comb (a ledger of integers: N, 2L/λ, 3, 4, (n+1)², m, roots of unity, {0,1,4,6}). [LA, Prob, Comb]
- E3 **Back to the opening, new ears**: the friend turning away with the balloon round their mouth shrinking its finger as f falls; the corner frequency behind a speaker computed; woofer/tweeter side-step silence predicted from ka; the 1 cm pair telling front from back and its cost said aloud. [Phy, Txt, Ana, Hear, Phx]
- E4 **Predict a case never shown**: every dark ray for d = 3λ; every silence of the row (N − 1 per sweep); the staircase chirp's pitch; a third speaker's lines; the circle-walk curves for an unseen speaker. [2sw, Dyn, Mus, Geo]
- E5 **Back to the corner**: going round corners and beaming are one fact; the door is narrow for the bass, wide for the whistle. [Story]
- E6 **The quiz answered**: the five false statements flip one by one in pictures already seen. [Story]
- E7 ★ **The headband in the crowd, steered by gaze**: a ring of mics on a head, the person turns, the beam and the field behind it turn; one voice steps forward; head pattern faint, headphone beam on top; the three formulas beside the meters. [Phy, Hear, Dyn, Dual, Cin, Mus, Phx, 2sw] [HP]
- E8 **Reciprocity close**: the opening's speaker line becomes mics, arrows reversed, the same beam listening, landing on a headband; or a listening array turned into speakers throwing sound to the same spot; the searchlight hold reversing to point at the viewer. [Ana, Txt, LA, Dyn, Dual, Arch, 2sw] [HP]
- E9 **What fits on your head**: the (ka + 1)² staircase with the head and the speech band shaded; the ladder plot with the headband in the superdirective corner; 2L/λ for their own headband (200 Hz 0.2, 1 kHz 1.2, 4 kHz 4.7, 8 kHz 9.3; check). [Hear, Dual, Arch, 2sw] [HP]
- E10 **The headphone sketch with its numbers**: arrays on the head blooming as f rises; the cloud morphing pancake (low f, hissy) → ball (≈ 1 kHz) → aliased (high f) while the front voice stays; mic pairs drawing circles on a globe that converge on one point. [Txt, LA, Geo] [HP]
- E11 **The cliff**: plateau = what size buys, cliff = what noise buys; a hearing aid lives on the first step; eigenvalues 1, (kd)², (kd)⁴: "each new direction you lean on is one more derivative of the air". [Txt, LA, Comb] [HP]
- E12 **The round ball returns**: the café's noise whitened into a sphere, the target arrow glowing: "every beamformer is a matched filter, once you look at the noise the right way". [LA]
- E13 **The window of real directions**: everything outside it is what a beam costs. [Phy]
- E14 **"A beam is a debt that other directions pay"**: the balloon and its ghost. [Phy]
- E15 **The unit circle for the headphones**: a few roots, a tiny visible arc at speech frequencies, one root placed exactly on the talker beside you. [Ana, Comb] [HP]
- E16 **What you cannot beat, and the one door**: L·Δ(sin θ) ≈ λ beside T·B ≈ 1 and Δx·Δp ≥ ħ/2; superdirectivity as the door (accordion, zeros crowding into the arc, hiss rising): "any beam you like on a small head, if you pay in hiss"; why real devices stop near the cardioid. [Dual, Dyn, Arch]
- E17 **The limit both ways**: L/λ → ∞ the beam is a ray and sound behaves like light; L/λ → 0 everything is omni unless you take derivatives and pay; two ends of one sinc. The flower closing back into the red circle: below a certain note nothing has a direction. [Ana, Cin]
- E18 **Scale out**: ripple tank → stadium array → VLA → a sky of antennas; or the ladder closes on the viewer (EHT → Arecibo → pupil → loudspeaker → a headband: "and this one you can build"); "your ear has a resolution limit for the same reason your telescope does". [Phy, Ana, Dual, Cin]
- E19 **Nested caps**: the globe with caps for omni, cardioid 70.5°, hyper 60°, a 1 m line at 49°. [Geo]
- E20 **The k-sphere showcase**: the sphere inflating through the FT fog, rings, the first grating lobe, music forward. [Geo]
- E21 **The projective fold reversed**: a delay unfolds the globe into a cardioid: "to tell ahead from behind, you need time." [Geo]
- E22 **The fan of DFT beams** all lit, a knob sweeping through them: hearing the room one direction at a time. [Txt, LA]
- E23 **The opposite**: the same sums make a wall that refuses to beam; the curlicue beside the beam: one budget spent in one direction or evenly in all. [Comb, Prob]
- E24 **The sixteen shouters again**: 16× in the beam (256 in power), ~4× elsewhere, like sixteen people not coordinating. [Prob]
- E25 **"In one direction, N strangers agree"**: the chain straightens one last time among crumpled walks. [Prob]
- E26 **The dimming sky**: the beam switches on, the sky fades except one patch; 1/D left. [Prob] [HP]
- E27 **The puzzle returns**: four mics, seven marks, and why five can't be perfect; Rayleigh 1880: the random walk was invented for sound. [Comb, Prob]
- E28 **The prime array coda** in the prism look; or the rosette for N = 8 morphing as d grows, petals multiplying. [Comb, Dyn]
- E29 **Your own head**: pull back to a listener in a café: two ears, a baffle, a brain resolving 10 µs; a small turn swings the cone away; "you already carry a two-element array; everything here is how to make it better"; end on a sound placed behind the viewer. [Story, Arch, Mus]
- E30 **Uzkov's promise against Ormia's solution**: the theorem says size doesn't limit you; the fly shows how nature pays; or Ormia's seesaw alone as coda. [Arch, Hear]
- E31 **A null, not a beam**: pointing silence at a noise is easier than pointing a beam at a voice. [Story, Arch] [HP]
- E32 **Dawn over the Dungeness mirrors**, then the earcup: the same job in 2 cm, done by delays and arithmetic. [Arch]
- E33 **The playful close / the prism**: the delay dial in the viewer's hands, a friend walking round, the beam following; or noise through the row fanned into a rainbow, one last switch to delays folds it white. [Story, Mus]
- E34 **Silence, then one sound**: the room gone, one voice, as the beam closes on it; or "listen to your room": walk round your own speaker. [Hear, Mus]

---

## 11. Crossings (K)

One lens's motion on another lens's shape. Each says what it would show and what it proves.

- K1 **Dyn's curling chain on Geo's visible window.** The chain's turn ψ is pinned to a point walking the window |u| ≤ 1; as frequency falls the window shrinks and the chain can no longer reach a full closure before the walker hits the window's edge. *Shows* the chain for a small source never closes in any real direction. *Proves* a first null exists iff L ≥ λ (Nkd ≥ 2π at u = 1): "small sources are omni" as a fact about where the orbit is allowed to go.
- K2 **Prob's darts on Geo's hat box.** Darts land uniformly on the cylinder strip (uniform u), each flashes its chain; at d = λ/2 uniform u is uniform ψ over exactly one turn, so the "random" phases are exactly random. *Shows* the running average settling at N with no approximation. *Proves* D = N exactly at λ/2, and why the probabilist's random-phase argument is exact there and only approximate elsewhere (Q43).
- K3 **Dyn's escaping/trapped orbits on Cin's balloon of fixed volume.** As N grows, the balloon's finger is drawn as the escaping straight chain (length N), its body as the trapped chains looping their small circles; the ghost sphere is the mean square of the trapped chains. *Proves* the finger grows like N² while the body's mean stays N: the budget and the orbit picture are one statement.
- K4 **LA's whitening on Dyn's accordion chain.** The superdirective chain (huge alternating arrows, tiny chord) is shown in the whitened coordinates Γ^{−½}: there it is an ordinary straight delay-and-sum chain. *Proves* a superdirective beam is a matched filter in a warped space; the warp's stretch along thin axes is exactly the arrow growth, hence the noise bill 1/λ_min.
- K5 **Comb's Pascal-with-signs on Ana's Schelkunoff circle.** (1 − z)ⁿ is an n-fold zero at z = 1; at low kd the visible arc is a tiny sliver around that very zero. *Shows* the walker's distance to an n-fold zero: |z − 1|ⁿ ≈ (kd·u)ⁿ. *Proves* the pattern cosⁿθ and the (kd)ⁿ bass loss (6n dB/oct) come from one root's multiplicity.
- K6 **Mus's ψ-strip on LA's eigen-cliff.** Hold the headband fixed and sweep pitch; beside the strip, the Γ cloud morphs pancake → ball (at λ/2) → aliased, and the eigenvalue bars rise over the cliff. Heard: hiss falling as the pitch rises, then a ghost talker arriving. *Proves* one physical array is superdirective at 250 Hz, ideal near 8 kHz, aliased above: frequency alone decides which regime you are in. [HP]
- K7 **Mus's click fan on Hear's head.** A two-element click fan for the two ears: the interaural click pair is a train of period ITD; its "repetition pitch" 1/ITD is where the ears' phase wraps. *Shows* the ears' grating lobe heard as a pitch. *Proves* ITD becomes ambiguous above ~1/(2·0.66 ms) ≈ 760 Hz, the same rule as d < λ/2. [HP]
- K8 **Prob's scatter ellipse on Hear's noise cliff.** At each frequency along the cliff's axis, a small (X, Y) scatter: diffuse noise ellipse thinning as ρ = sinc(kd) → 1 when f falls, while the hiss blob stays round. *Proves* the cliff's 6 dB/oct is Var(X − Y) = 2σ²(1 − ρ) with 1 − ρ ≈ (kd)²/6: the cliff drawn frame by frame from one formula. [HP]
- K9 **Dual's axis-that-lies-down on LA's eigen-patterns.** The stencils (1, −1) and (1, −2, 1) stand up into FIR taps; their frequency responses (∝ ω, ∝ ω²) are drawn beside the dipole and quadrupole patterns. *Proves* a differential mic is a high-pass filter in space and in time at once; its bass loss is the filter's slope.
- K10 **Arch's war tuba on Geo's window (P37).** Widen the tuba's baseline: the ITD angle resolution improves (angle ≈ cΔt/baseline), but the window now laps the periodic row and ghost directions enter above c/(2·baseline). *Shows* why a 3.5 m tuba is a low-frequency instrument (λ/2 = 3.5 m at ~50 Hz). *Proves* baseline buys angle until aliasing, the same trade as the cross-head earcup pair. [HP]
- K11 **Comb's Golomb ruler on Prob's ghosts-into-fog.** Three 4-mic arrays of the same span (regular sparse, random, {0,1,4,6}) with their pair histograms and patterns. *Shows* regular → ghosts, random → uneven fog, Golomb → every separation once, a flat co-array and the most even floor. *Proves* the power pattern depends only on the difference histogram (P59), so placement design is counting.
- K12 **Geo's Mach cone on the Schelkunoff arc.** A delay per element "slower than sound" moves the steering phase beyond kd: on the circle the walker's arc no longer contains z = 1 (the beam sits in the invisible region); Hansen–Woodyard's π/N over-curl pushes it just past the edge. *Proves* a subsonic plane has no shock cone for the same reason an over-steered array has no real beam, and Hansen–Woodyard is a beam placed a hair outside the window.
- K13 **Hear's critical-distance bubble on Prob's dimming sky.** The same D drawn twice in one room: the sky of reverberant sources dims to 1/D, and the talker's bubble grows by √D. *Proves* "D is how much quieter the room gets" and "D is how much farther you can stand" are one number (direct ∝ 1/r², diffuse constant). [HP]
- K14 **Phy's two monopoles talking on Ana's noise ellipse.** The weight plane's thin needle (+1, −1) is the antiphase pair; drive it as a transmitter and the power gauge reads 2P₀(kd)²/3; listen with it and the hiss circle balloons by the inverse. *Proves* reciprocity of the cost: an inefficient radiator is a noisy receiver; the R matrix is both mutual radiation and diffuse coherence (F10's three names). [HP]
- K15 **Cin's near-to-far ride on Dyn's Cornu spiral, for the headband.** A camera rides from a talker 1 m away toward infinity, a small inset chain per frequency: at 1 kHz an arc (far field), at 8 kHz a Cornu spiral (near). *Proves* a headband must focus on a nearby talker at high frequency and can treat them as a direction at low frequency (2L²/λ: 0.2 m at 2 kHz, 1.9 m at 10 kHz for 18 cm). [HP]
- K16 **Mus's sound prism on Geo's breathing window.** Fixed phase steering is a fixed shift ψ₀; the window's width 2kd breathes with frequency, so the beam lands at sin θ = ψ₀/(kd), different for every colour; true delay makes the shift proportional to k, and every colour lands at the same u. *Proves* beam squint and its cure in one picture, with no formula beyond the window.
- K17 **Story's skeptic ("where did the extra sound come from?") on Comb's QR diffuser budget.** The same p bins of sand: a beam piles p² in one bin; a quadratic-residue surface spreads exactly p to each; random heights make an exponential skyline. *Proves* that Parseval's budget is the answer to the skeptic and that "no beam at all" is as designed as a beam.

---

## 12. The most fertile lenses

1. **Linear algebraist.** It turned directivity into the viewer's own course: a direction is a vector, a beamformer a dot product, D a Rayleigh quotient, λ/2 "the noise cloud is round", superdirectivity "leaning on thin axes", and, unexpectedly, differential mics as the eigenvectors of noise (P101, P103, D17, D23). It is also the design recipe the headphones need (Γ, Γ⁻¹a, μ). Round-two sub-lenses: eigen-pictures, decompositions (SVD of the steering matrix, subspaces/MUSIC), high dimensions (concentration, random arrays in Cᴺ).
2. **Geometer.** It found the shapes everything else is drawn on: the hat box (the bridge from the sphere to a 1-D integral), the window of real directions and the Ewald sphere, equivalent caps, cones of confusion and triangulation, the projective fold, the Mach cone (P37, P38, P63, P66, P112–P114). Round-two sub-lenses: projective (front/back, antipodes), differential (curved arrays on a head, wavefront curvature, the near field), hyperbolic (hyperbolas of constant time difference, the geometry of the cone of confusion), spherical/Euclidean.
3. **Musician.** The one ear-first lens: "the array only sees ψ" (walking = changing pitch), the click fan (the off-axis response is the aperture read as time), grating lobe = repetition pitch, the sound prism, the chord beams, the staircase chirp (P46, P76, P80, D9). It gives the video its sound bed and turns the Fourier view into something heard. Round-two sub-lenses (not in the table): psychoacoustician, instrument builder, sound designer/mixer.

Close fourth: **dynamicist** (escaping vs trapped, the rosette, Cornu, accordion, Hansen–Woodyard over-curl); sub-lenses: orbits, phase space, bifurcation (when does a new lobe or null appear as L/λ grows).

---

## 13. The strongest ideas (for the weavers)

1. **P14 The curling chain closing into polygons and stars**: all sixteen lenses found it; one moving picture gives loudness = chord, null = closed polygon, sin θ = λ/L, roots of unity, sidelobes and grating lobes from Euler alone.
2. **P15 + P17 The circumscribed circle and escaping vs trapped**: the array factor read off a chord with no algebra, and "why big sources beam" as an orbit that escapes against one that is trapped.
3. **P34 The unit circle with the visible arc**: nulls, beam, grating lobes, steering and (P35) the superdirective blaze on one stage, in phasor's prism domain colouring.
4. **P37 The periodic pattern through the window of real directions**: steering is a shift, grating lobes are integers walking in (aliasing), superdirectivity lives outside the window.
5. **P63 Archimedes' hat box → D = N exactly at λ/2**: the sphere unrolls to a segment, wraps once round the phase wheel, the cross term averages to zero; also the diffuse-noise sinc.
6. **P62 The balloon of fixed volume**: "a beam is a loan, not a gift" made undeniable; answers Q46.
7. **P90 Two dots, one heart**: directivity by subtraction at any size, the headphone builder's main tool.
8. **P97 The noise cliff / snowfall**: the cardioid's bill in computable dB (1 cm: −22.7 dB at 200 Hz; 12 mm: +16 dB hiss at 500 Hz); spacing is a trade.
9. **P101 The noise cloud and whitening (D17)**: D as a Rayleigh quotient; λ/2 = "the cloud is round"; w = Γ⁻¹a₀.
10. **P103 + P94 Differential mics are the eigenvectors of noise; odd numbers make a square**: (1,1,1), (−1,0,1), (1,−2,1) with eigenvalues 1, (kd)², (kd)⁴; best D 1, 4, 9.
11. **P102 The eigenvalue cliff at ≈ 2L/λ**: the number of cheap directions; past it noise ~1/eigenvalue; Slepian's 2WT in space.
12. **P75 + P76 Delay-and-sum on tapes and the click fan**: steering without moving; the array at a fixed angle is an FIR moving average, which answers Q1 (why a turned-away voice goes dull).
13. **P46 The ψ-strip (D9)**: walking and changing pitch are one move; grating lobe = repetition pitch.
14. **P80 The sound prism**: phase steering squints into a rainbow, true delays fold it white; a design rule for steering speech.
15. **P82 Reciprocity as the film run backwards**: every sending picture becomes a listening picture.
16. **P110 + D31 The head in a plane wave and duplex theory from two numbers**: shadow past ka ≈ 1 (~620 Hz), ITD aliasing above ~760 Hz.
17. **P28 The two walks (N vs √N)** and **P2 the fan of dark rivers** with Q24/Q74: the strongest openings, both predictable by the viewer.

---

## 14. To reconcile (conflicting numbers)

- R1 **Far-field distance.** Most lenses use 2L²/λ (Fraunhofer, sag < λ/8); [Story] and [Cin] use L²/λ (1 m at 10 kHz: 29 m vs 58 m; 18 cm at 2 kHz: 0.19 vs 0.38 m, [Cin] quotes "0.2–0.4 m"). Pick 2L²/λ on screen and say "about".
- R2 **The "≈ −18 dB at 500 Hz" for 1–2 cm pairs** (and other two-mic levels). Computed (c = 343): a 1 cm *cardioid* at 500 Hz is −14.8 dB on axis (2 sin kd = 0.18); after EQ its two mics' hiss is +17.8 dB (the extra 3 dB is two uncorrelated mics) — this is [Prob]'s and [Mus]'s "+18 dB". A 2 cm *figure-8* (no delay) has the same on-axis gain (2 sin(kd/2)), so its signal-to-self-noise loss is also −17.8 dB — [Geo]'s "−18 dB". A 2 cm cardioid is −8.8 dB ([Comb] −8.8, [Story] −9). 12 mm cardioid: −13.2 dB level, WNG −16.2 dB ([Ana] −16, [Hear] +16). [Txt]'s 1 cm list (−34.7 / −26.8 / −14.7 dB at 100 / 250 / 1000 Hz) is the figure-8; [Hear]'s 0.36 at 1 kHz and [Cin]'s −29 dB at 100 Hz are the cardioid. So the lenses agree once four conventions are stated: cardioid vs figure-8 (6 dB), level vs equalised hiss (+3 dB for two mics), d vs 2d, and 1 cm vs 12 mm. Choose one (suggest: cardioid, 1 cm, "hiss after EQ") and keep it.
- R3 **When interaural timing fails.** ~760 Hz (ITD 656 µs exceeds half a period: [Txt, Dyn, Arch]); ~780 Hz for a 22 cm path ([Dual]); ~1.5 kHz (a whole period fits: [Comb], and "fully ambiguous" [Txt]); 950–980 Hz (λ/2 = ear spacing 17.5–18 cm, the free-field array rule: [LA, Hear, Phx]); ~1.9 kHz (spacing = λ, broadside grating lobe: [Prob, 2sw]). All are right for their condition; the on-screen number needs its condition. Psychoacoustic fine-structure ITD use fades ~1–1.5 kHz (check).
- R4 **Duplex handover.** Shadow begins at ka = 1 ≈ 620 Hz; [Hear] says level cues are useful above ~1.5 kHz; [Txt] gives the duplex split ~1–1.5 kHz (measured; check); [Dyn] puts the handover at 600–800 Hz. Say "shadow starts near 600 Hz, takes over by 1–1.5 kHz".
- R5 **When a piston starts to beam.** ka = 1 (10 cm radius → 550 Hz [Ana, Mus]; 30 cm woofer → 360 Hz [Story]) vs the first null at ka = 3.83 (10 cm radius → 2.1 kHz [Phy]); [Dyn]'s "10 cm cone beams above about 3 kHz" (radius or diameter unclear); [Mus]'s head (a ≈ 9 cm) "beams above ~2 kHz". Pick one definition ("starts to narrow" at ka ≈ 1, "first silence" at ka ≈ 3.8) and say radius.
- R6 **Headband D at speech frequencies.** 2L/λ gives 1.2 / 4.7 / 9.3 at 1 / 4 / 8 kHz for L = 20 cm [Phy, Dual]; the computed delay-and-sum broadside values for the 8-mic, 2.14 cm headband are 1.29 / 4.16 / 8.0 at 1 / 4 / 8 kHz [Txt]; [Arch] gives ≈ 1 and ≈ 4. 2L/λ is asymptotic and L is Nd (17.2 cm) or (N−1)d (15 cm); use the computed values on screen and 2L/λ as the rule.
- R7 **Interaural numbers.** Max ITD 0.66 ms (Woodworth, a = 8.75 cm) vs 0.65 ms [Story] vs 0.52 ms straight-line for 18 cm [Geo]; ear spacing given as 17.5 cm, 18 cm, "22 cm around the head". State a and the model once.
- R8 **Hann taper.** Sidelobes −31 dB [Ana, Txt] vs −31.5 dB [Dual]; main lobe "doubles" [Ana, Txt] (null to null) vs "about half again wider" [Cin] vs "1.6×" [2sw] (half power). Say which width.
- R9 **First sidelobe.** −13.5 dB (the "diameter" estimate, large N), −13.26/−13.3 dB (continuous sinc), −12.8 dB (exact N = 8), −13.0 dB ([Dyn], N = 8 at ψ = 3π/N). All consistent; label which.
- R10 **Grating-lobe frequencies for the same array.** d = 5 cm: 3.43 kHz (steer anywhere, λ/2), 6.86 kHz (broadside, appears at endfire), 13.7 kHz (a listener fixed at 30° hears the full flash) [Geo, Mus]; earcup 18 cm: 953 Hz (λ/2) vs ~1.9 kHz (λ) (the merger of part D noted this). Say the condition.
- R11 **Hyper vs super caps / small D values.** Supercardioid D 3.73 and cap ~62° are consistent; no conflict, but [Geo]'s "D = 2: hemisphere" uses the flat-top cap, not a real pattern; say so if used.
- R12 **Mouth size.** ~2 cm radius [Phy], 2.5 cm aperture [Phx], 5 cm [Story]; ka values differ by 2–5×. Pick one.
- R13 **Hearing-aid DI and ILD.** Real-world DI "3–5 dB" vs "D ≈ 4 max" (6 dB, free field) [Comb]; ILD "15–20 dB" vs "up to ~20 dB": all flagged check; quote ranges with "about".
- R14 **Hansen–Woodyard** ≈ 1.8× ordinary endfire (≈ 7.2 L/λ) appears in three lenses, all with (check).
- R15 **Unverified history** to check before narrating: Dungeness size and date, war-tuba spacing, Mason's compensator details, Braun's three masts, Morland's trumpet date, Mills Cross date, Butler-before-Cooley–Tukey, Uzkov citation, Chu 1948, Ormia amplification figures, the seet-call claim (contested).

---

## Appendix: what phasor has / lacks [Phx] (compressed)

**Has.**
- `ac.Directivity(kind="array"|"piston"|"cardioid", elements, spacing [m], radius [m], frequency [Hz], steer [deg], pos, size)`: glowing polar curve, unit ring, side lobes dimmer; `steer`, `frequency`, `elements`, `spacing` tween. Uniform weights, linear magnitude.
- `ac.Interference(sources, frequency, speed, time, phases, amplitudes (signed), onsets, mode="field"|"intensity", blend, …)`: up to 64 point sources, prism heat map, beacons; `sources` tween, `onsets` switch on one by one, `blend` freezes to intensity. 2-D slices with 1/√r spreading (say so once).
- `ac.PhasedArray(count ≤ 64, spacing [λ], steer, layout="line"|"ring", ray, amplitudes, onsets)`: steered field with a beam ray; semantics beam direction, phases, beamwidth.
- `ac.Doppler(speed [Mach], …)`: rings, Mach cone, semantics.
- `cx.DomainColoring(function, a, …)`: the array polynomial on the z plane in prism hue; animate `a` to rotate/steer.
- `filt.PoleZero(kind="custom", zeros, probe)`, `filt.FrequencyResponse`, `filt.PhasorField(layout="line", …)` (per-element clocks).
- `fourier.Aliasing` (wagon wheel), `fourier.Spectrum`, `fourier.PartialSum` (Dirichlet/Gibbs), `fourier.Spectrogram(wav=…)`, `fourier.Winding`.
- `linalg.Arrow`, `linalg.Matrix`; `geo.ParametricSurface(color_by="radius")` + orbit camera (3-D balloons); `geo.ParametricCurve` (any polar formula); `cloud.PointCloud(twinkle)` (noise fuzz); `Equation`, `Counter`, `Tracer`, `Value`; verbs `sweep`, `morph`, `transform`, `write`, `focus_pull`, `dim_others`; log camera zoom.
- Sound: `s.bed`, `s.cue("tone"|"tick"|"chime"|"whoosh"|"pop"|"swell"|file, gain, pan, midi, dur)`, any script-written WAV, `Engine.sound_report()`, the owner's voice takes. Scene-local types and composites (ADR 0005) for anything missing.

**Lacks (closest substitute).**
1. `ac.PhasorChain` (tip-to-tail arrows for θ, resultant, inscribed circle, hue by element; semantics |AF|) → composite of `linalg.Arrow`s.
2. Weights, arbitrary positions, element patterns and a dB scale on `ac.Directivity` → `geo.ParametricCurve` with a formula.
3. A first-order family `kind="first_order"` with `a`, reporting D.
4. D, DI, half-power width, sidelobe level and null angles in semantics.
5. A beam-map (angle × frequency) heat map → scene-local `ctx.field` type.
6. `ac.Balloon` (3-D pattern with the average sphere and its 2-D slice).
7. Plane-wave receive field and the summed output trace → a far source in `ac.Interference`.
8. Wideband / pulse fields (clicks with delays) → script-written WAV + `fourier.Spectrogram`; needed by the click fan, staircase, pitch sweep and comb walk.
9. Scattering by a head (shadow, creeping wave, ILD) → none today; needed by every head-in-the-wave picture.
10. Binaural / HRTF rendering (`pan` is level only) → script-written stereo WAV for ITD.
11. A mic self-noise / WNG readout for a weight set.
12. The visible-region arc as an object (arc |ψ| ≤ kd, probe, wrap count) to pair with `cx.DomainColoring`.
13. A units bridge (`PhasedArray.spacing` in λ, `Directivity.spacing` in m).
Also without an object: the flood landscape, the 2-D grating-lobe lattice, the shattering-weights and family-slider pictures (need 2/3), the atlas (possible with many uniform `ac.Directivity` tiles).
