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

---

# Round two additions

Six round-two lenses (prefixes EG eigen-pictures, HD decompositions, SG sphere/2-D, TW time/wideband, TP topologist, CS builder). Each file lists only additions to the map above, plus its corrections to map items. Full text in round2/; inlined here.

## Round two: eigen

### Round two: Eigen-pictures (sub-lens of the linear algebraist)

Lens question: the eigenvectors of Γ (the diffuse-field sinc matrix) and of nearby operators,
drawn as *beams*: what does each one look like, sound like, cost; how does the set of them
change with size, frequency, shape and dimension; what is the opposite, the other scale, the
film run backwards. Only additions to `map.md`. Ids `EG-`. Map ids cited as in `map.md`.

Every number here was computed with NumPy/SciPy (scripts in the session scratchpad; c = 343 m/s,
Γ_mn = sin(k|x_m − x_n|)/(k|x_m − x_n|), 3-D diffuse field, free field unless a head is named).
**[HP]** = useful for the directional-hearing headphones.

## Corrections and sharpenings for the map (found while checking)

- **The quadrupole eigen-beam is P₂(cos θ), not cos²θ** (affects P103, D23, H25). For three
  close mics the third eigenvector is (1, −2, 1)/√6 to four decimals, but it carries a hidden
  admixture of 0.045(kd)²·(1, 1, 1). That admixture is invisible in the weight bars and decides
  the pattern: the eigen-beam is (3cos²θ − 1)/2, with nulls at **54.74°** (checked 54.737°)
  and a girdle at 90° of −½ (half height, inverted phase). The bare stencil (1, −2, 1) gives
  cos²θ, which is not orthogonal to the monopole over the sphere. Draw the eigen-beam, not the
  stencil.
- **"About 2L/λ + 1 modes"** made exact: the number of eigenvalues above half the plateau is
  **exactly 2L/λ with L = Nd** in every case tried (N = 8 to 64, d = λ/16 to λ/4). Above 1 % of
  the plateau there are 2 to 3 more; the "+1" belongs to small arrays, where the monopole is
  always there. The plateau height is λ/(2d), and the trace is always N.
- **What the eigenvalue is**: λᵢ·(2d/λ) = **the fraction of the eigen-beam's pattern energy
  that falls inside the window of real directions** (checked to 4 digits for 11 modes). A
  cliff mode keeps its light in the invisible region (P35, P37).

---

## 1. Opening questions (EG-Q)

- EG-Q1 Eight microphones in a row: how many *different* things can they hear? Eight? (At 1 kHz on a 17 cm headband, one cheaply, two at a pinch; at 8 kHz, eight.) [HP]
- EG-Q2 Wiggle a row of eight speakers in every pattern you like. How many patterns actually reach the back of the room, and where do the others go?
- EG-Q3 Is there a way to drive eight speakers so they are loud at arm's length and silent across the room? (Yes: the last eigen-beams. Personal sound zones use it.)
- EG-Q4 A microphone array may pick any weights at all. Which pattern would it pick first, and which would it never pick?
- EG-Q5 Turn the pitch up slowly under a fixed headband: at what moments does it gain a new way of listening? Can you hear the moment? [HP]
- EG-Q6 Everyone draws the quadrupole as a four-leaf clover. Where are its silences really? (54.7°, the "magic angle" of NMR.)
- EG-Q7 Let a beamformer learn from the noise around it. What does it learn in the first millisecond, and what will it still not know in a thousand years? [HP]
- EG-Q8 Listen, then play back what you heard, reversed in time; listen again; repeat. Where does the beam end up pointing, if nobody told it where the talker is?
- EG-Q9 Build a soap bubble of microphones the size of a head. At what pitch does it go deaf to plain loudness? (1.9 kHz, unless the bubble is solid, like a head.) [HP]
- EG-Q10 Two ears, two numbers: the sum and the difference. Which one hears more of the room's noise? Does the answer change with pitch? (It swaps at 953 Hz.) [HP]
- EG-Q11 How many talkers in front of you (±30°) can a headband tell apart without paying in hiss? (1 at 2 kHz, 2 at 4 kHz, 4 at 8 kHz.) [HP]
- EG-Q12 A wave hits a string, a drum, a room: each has modes. Does the *sky* have modes?

## 2. Destinations (EG-D)

- EG-D1 **The eigen-beams are the standing waves of the sky.** Ordered by eigenvalue, eigen-beam n has exactly n nulls inside the window of real directions (checked for n = 0 to 10), like the n-th mode of a string. For a tiny array they are the Legendre polynomials Pₙ(cos θ), i.e. the multipoles drawn correctly (zonal spherical harmonics); for a long one they are Slepian's prolate spheroidal beams; one family morphs into the other as spacing grows.
- EG-D2 **Each eigenvalue is a fraction of light inside the window**, times λ/(2d). The plateau modes put all their light into real directions and radiate; the cliff modes put it into directions that do not exist and only slosh air near the array. The cliff at 2L/λ is where the light moves out of the window.
- EG-D3 **D is a sum over eigen-beams; so is the bill.** With qᵢ the eigen-beam normalised to unit average power, D_max = Σ|qᵢ(u₀)|² (each beam's height in the look direction, squared) and the hiss is Σ|qᵢ(u₀)|²/λᵢ. Uzkov's N² at endfire is 1 + 3 + 5 + … because the Legendre beam n stands 2n + 1 high (squared) at its tip; broadside only gets the even ones (1, 1, 2.25, 2.25, 3.52 for N = 1 to 6, matching M19's 2.25). **Superdirectivity, defined: using an eigen-beam past the cliff.** [HP]
- EG-D4 **The eigenvalue budget is fixed at N** (the trace: each mic hears unit noise). Frequency only redistributes it: at low pitch the monopole holds almost all of it, the modes climb out one by one as the pitch rises, all stand level at 1 at the λ/2 pitch (Γ = I), and the level returns at every multiple of it (d = λ, 3λ/2, …).
- EG-D5 **A learning beamformer is the viewer's ODE x' = −(Γx − a), and its eigenvectors are the eigen-beams.** Each mode converges as e^{−λᵢt}: the cheap beams arrive at once, the cliff beams never. Stopping early is the same soft cut as diagonal loading (D24). [HP]
- EG-D6 **Symmetry chooses the eigen-beams.** Line: even/odd prolates; ring (a headband): circular harmonics e^{imφ} in ±m pairs; sphere (a head): spherical harmonics in groups of 1, 3, 5, 7. The count is 2L/λ, ≈ 2kR + 1, ≈ (ka + 1)² respectively. [HP]
- EG-D7 (Feel) An aperture has a vocabulary: about one word per half wavelength of size. Everything it says beyond that is whispered at huge cost.

## 3. Central pictures (EG-P)

Each: **fills / moves / proves**.

- EG-P1 ★ **The concentration gauge.** *Fills*: the long periodic ψ (or u) axis of P37 across the frame, the window |u| ≤ 1 lit, one eigen-beam's |pattern|² glowing along the whole axis in its mode hue; a vertical gauge at the side reading "light inside the window"; the eigenvalue bar chart of P102 small in a corner with the current mode lit. *Moves*: step through the modes of a 32-element, 4λ line: the first eight keep all their glow in the window (gauge 100 %, 100 %, …), mode 6 starts to spill (94 %), mode 7 is 70 % in, mode 8 is 30 % in, mode 10 is 0.7 % in: its glow towers outside the window in the dark. Then hold one mode and lower the pitch: the window narrows and the gauge drains. *Proves*: eigenvalue = (λ/2d) × fraction of light in real directions; the cliff (P102) is the window's edge (P37); a cliff mode is a superdirective beam (P35) whose light is stored, not sent.
- EG-P2 ★ **The standing waves of the sky (mode gallery).** *Fills*: a column of six polar plots (or six u-strips) for the first eigen-beams of a long line, a vibrating string at the left doing its n-th mode beside each. *Moves*: the modes enter one by one, a null counter ticks 0, 1, 2, 3 …; the string and the beam share each null's position colour. *Proves*: eigen-beams are ordered by the number of silences inside real space, as modes of a string are by their nodes; the radiating ones run out at about 2L/λ.
- EG-P3 ★ **Lanterns become prolates (the spacing morph).** *Fills*: five eigen-beams of a five-mic line as 3-D balloons around the line's axis, eigenvalue bars below on a log scale. *Moves*: spacing grows from λ/50 to λ/2: at first the balloons are P₀ … P₄ (sphere, dipole, magic-angle quadrupole, …) with bars spaced (kd)² apart; they flatten and redistribute into prolate beams as bars climb; at λ/2 all bars meet at 1 and the shapes go loose (any basis is an eigenbasis; they snap to the DFT beams of P69). *Proves*: the multipoles (P103) and the prolates are one family at two sizes; the λ/2 roundness (P101) is degeneracy.
- EG-P4 **The magic-angle quadrupole.** *Fills*: the second-order eigen-beam in 3-D: two bright lobes along the axis, a dimmer girdle round the equator in opposite hue, two dark null cones at 54.7°; noise dots on a sphere around it carry the pattern's sign. *Moves*: integrate visibly: positive paint from the lobes and negative from the girdle pour into a meter that stays at zero. *Proves*: the eigen-beam is orthogonal to the monopole over the sphere (∫P₂ = 0), which is exactly why it rejects the omni part of diffuse noise; the stencil cos²θ would not.
- EG-P5 **The eigenvalue budget in glass tubes.** *Fills*: N glass tubes in a row (one per eigen-beam, each labelled by its tiny pattern), luminous liquid, a frequency dial. *Moves*: headband (N = 8, 2.14 cm), 250 Hz: tube 0 holds 7.87 of 8, the rest near empty; the dial turns: liquid pours into tube 1 (1.63 at 1 kHz), tube 2 (0.95 at 2 kHz), tubes 3 and 4 (1.48, 0.51 at 4 kHz); at 8.0 kHz all eight stand at 1; past it they slosh (1.34 … 0.67 at 12 kHz) and level again at 16.0 kHz. *Proves*: trace Γ = N; the staircase is a redistribution, not a gain; λ/2 is the level state. (Crossing with P62 and P65, the fixed-volume balloon and the flood.)
- EG-P6 **The eigenvalue braid.** *Fills*: log-log plot, frequency across, eight eigenvalue curves of the headband, a falling dashed line λ/(2d) (the plateau) and a vertical playhead that reads P102's bars. *Moves*: the playhead sweeps up in pitch; each curve rises with slope 2n until it meets the falling plateau, then rides it down; all eight knot at 1 at 8.01 kHz, unravel, knot again at 16.0 kHz. *Proves*: mode n comes online roughly when 2L/λ passes n; low notes have one mode, which is why bass is omni and why superdirectivity is the only route there.
- EG-P7 ★ **Gain bars and bill bars.** *Fills*: one column per eigen-beam (its little pattern on top), two bars each: gold "what it adds to D in the look direction" (|qᵢ(u₀)|²) and grey "what it adds to hiss" (|qᵢ(u₀)|²/λᵢ, log scale); running totals D and WNG at the side; a μ slider. *Moves*: four close mics at endfire (kd = 0.3): gold bars rise 0.93, 2.93, 5.01, 7.02 (≈ 1, 3, 5, 7) and stack into a 4 × 4 square (D 15.9); grey bars rise 0.24, 20, 6900, 8.3 × 10⁶. Switching modes on one at a time: D 0.93 → 3.85 → 8.86 → 15.9 while WNG +5.5 → −1.4 → −19.5 → −45.2 dB. The μ slider dims each column by λᵢ/(λᵢ + μ), cliff columns first. Then broadside: every odd column's gold bar is zero (an odd beam is silent at 90°). *Proves*: D_max = Σ heights², bill = Σ heights²/eigenvalue; N² = odd numbers summed (P94) mode by mode; diagonal loading is a soft truncation of the eigen-sum; endfire beats broadside because odd beams help it. [HP]
- EG-P8 ★ **The bowl and the slow valley (the learning beamformer).** *Fills*: a 2-D slice of weight space as a glowing bowl (the output-power surface), long and thin along the cliff direction; a ball (the weights); beside it the polar pattern the ball's position makes, and a clock with a log scale. *Moves*: gradient flow from rest: the ball drops down the steep wall at once (the pattern becomes a broad front-facing beam), then crawls along the flat valley; the clock races. Headband at 1 kHz, eigenvalue ratios 1 : 3.9 : 74 : 4.5 × 10³ : 6 × 10⁵ : 1.6 × 10⁸ : 8 × 10¹⁰ : 10¹⁴; if mode 1 settles in 1 ms, mode 4 needs 4.5 s, mode 6 about 43 hours, mode 8 about 3 500 years. *Proves*: the adaptive beamformer is a linear ODE that decouples in the eigen-beam basis (the viewer's x' = Ax course); the cliff is slowness as well as noise; stopping early regularises. [HP]
- EG-P9 **Radiation modes: sound that stays home.** *Fills*: a row of 8 speakers (1 λ long) in the field of P2/P3's ripple tank, driven in one eigen-pattern at a time with equal drive power; a power meter on a far ring; brightness on a near ring. *Moves*: mode 0: a broad wave leaves to the edges, far meter 3.93; mode 3: 0.086; mode 5: the near field boils in a tight halo round the speakers and the far ring is dark (4.6 × 10⁻⁵); the near/far brightness ratio climbs 1.03, 1.12, 1.29, 1.83, 3.74, 13.4 across modes 0 to 5 (at 0.6 λ). *Proves*: the far-field power for unit drive *is* the eigenvalue (checked); the beams a mic array cannot hear are the patterns a speaker array cannot send (reciprocity, P82, K14); cliff modes are reactive near field. [HP: a headphone-mounted speaker array could use this for leakage control]
- EG-P10 **The ring's pinwheels.** *Fills*: a ring of 16 mics round a head-sized circle (R = 9 cm, 3.5 cm apart) seen from above; the eigen-beams are circular harmonics, drawn as the ring coloured by phase e^{imφ} in the prism wheel (a pinwheel with m turns) and the pattern around it; eigenvalue bars in ±m pairs. *Moves*: pitch rises: at 500 Hz (kR = 0.82) only m = 0 (12.7) and ±1 (1.58) stand; at 1 kHz m = 0 (6.3), ±1 (4.1), ±2 (0.66); at 2 kHz up to ±3 (1.14); at 4 kHz up to ±6. Each pair climbs over the cliff together. *Proves*: symmetry picks the eigen-beams (a circulant matrix's eigenvectors are the Fourier modes, X10); degenerate pairs are a beam that can be turned to any azimuth for free; a headband ring has about 2kR + 1 cheap orders (≈ 4–5 at 1 kHz). Phase hue is meaningful here, so the full wheel is allowed. [HP]
- EG-P11 **The sphere's staircase with odd steps, and the hole a head fills.** *Fills*: a head-sized sphere of mics; eigenvalue bars grouped in runs of 1, 3, 5, 7 equal bars, each group under its spherical-harmonic lantern (P95). *Moves*: 1 kHz (64 mics, a = 9 cm): 23.4; 11.0 × 3; 1.41 × 5; 0.086 × 7 (= 64·jₗ(ka)², checked). Pitch rises toward 1.9 kHz: the monopole bar sinks to zero and falls below the others (0.14 at 2 kHz against 5.2 and 6.0): an open bubble of mics goes deaf to plain loudness at ka = π. Then the sphere turns solid (a head): the bar stops sinking (rigid-sphere mode strength |b₀| = 0.30 at ka = π). *Proves*: the (ka + 1)² of M30 is an eigen-count; degeneracy 2l + 1 is where the odd numbers (P94) come from; mics on a head beat mics on an open frame. [HP]
- EG-P12 **Szegő's sharpening: the cliff is the window, sorted.** *Fills*: sorted eigenvalue staircases for N = 8, 16, 32, … 512 at d = λ/8, each squeezed to the same width and stacked, brightest the longest. *Moves*: each doubling, the staircase hardens toward a perfect step at one quarter of the width (2d/λ), the soft shoulder grows only from 4 to 8 modes over a 64-fold growth in N. The step then lifts off and lies down on P37's u-axis as the lit window. *Proves*: the eigenvalue histogram is the window's indicator function (Toeplitz symbol); "about 2L/λ" becomes exact for long arrays; the transition is thin (∝ log N).
- EG-P13 **The echo that finds a talker (power iteration, run backwards).** *Fills*: top view, headband array, three talkers of different loudness and a diffuse haze; the beam drawn as a soft cone; an iteration counter. *Moves*: start from random weights; each step the array listens, then "replies" with what it heard (reciprocity: P82), and listens again; the cone swings 36° → 35° → 29° → 2° → 0.4° onto the loudest talker at 4 kHz in four steps (R eigenvalues 8.49, 3.89: ratio 0.46). *Proves*: the principal eigenvector of the room's covariance is the fixed point of listen-and-reply; convergence speed is the eigenvalue ratio. Real counterpart: time-reversal focusing (DORT). [HP: unsupervised "lock on to the loudest voice"]
- EG-P14 **How many talkers fit in front (sector Slepians).** *Fills*: the frontal ±30° sector shaded on a half-plane round the headband; the sector-concentrated eigen-beams drawn inside it; a gauge per beam "share of its light in the sector". *Moves*: pitch 2, 4, 8 kHz: beams with more than half their light in the sector: 1, 2, 4 (share 0.79; 0.98, 0.75; 1.00, 1.00, 0.97, 0.74). *Proves*: the number of separable directions in a sector is size × sector width (in u) / λ = 1.0, 2.0, 4.0; asking for more is superdirectivity. [HP]
- EG-P15 **The mode that is its own pattern.** *Fills*: an eigenvector's weight bars along the array on the left, its eigen-beam across the window on the right. *Moves*: the right panel rotates and rescales onto the left: they coincide (correlation 1.000 for the first five modes of a 64-mic line of length 2λ). *Proves*: prolate beams are their own finite Fourier transforms: aperture and window are interchangeable (D10 in its most symmetric form). Note: on a saturated plateau (long arrays) the top modes are degenerate and any mix is an eigenvector; the picture needs a moderate length.
- EG-P16 **The two-ear swap.** *Fills*: the cross-head pair (18 cm), two bars (sum eigen-beam, difference eigen-beam), their patterns, a pitch dial. *Moves*: 500 Hz: sum 1.60, difference 0.40; 953 Hz: tied at 1; 1.4 kHz: difference 1.22 beats sum 0.78; tie again at 1.9 kHz. *Proves*: for two mics the eigen-beams are always sum and difference (symmetry), but which one collects more diffuse noise flips at λ/2, where the sinc crosses zero. [HP]

## 4. Ways of seeing (EG-W)

- EG-W1 **An eigenvalue** is: the share of a beam's light in real directions (×λ/2d); the power it radiates as a speaker for unit drive; the diffuse noise it collects as a mic; its learning rate in an adaptive filter; one value of the window's indicator function, sorted.
- EG-W2 **The eigen-count 2L/λ** is: half-wavelengths across the source; Nyquist samples of the pattern across the window (a pattern of an aperture L is "band-limited" in u and fixed by one sample per λ/L: Woodward's sampling); independent beams (P68); Slepian's 2WT with W ↔ 1/λ, T ↔ L.
- EG-W3 **Superdirectivity** is: using a beam past the cliff; light parked outside the window; a mode that would take millennia to learn; a speaker mode that stays home.
- EG-W4 **The multipoles** are: Gram–Schmidt applied to 1, u, u², … on [−1, 1] (the viewer's linear algebra course gives Legendre polynomials directly); the eigen-beams of a tiny array; the tip of the prolate family.
- EG-W5 **Steering is free inside a degenerate group**: a ring's ±m pair, a sphere's 2l + 1 group, the λ/2 line's whole basis; rotating within the group costs nothing.
- EG-W6 **Diagonal loading** is: λ/(λ + μ) filter factors on the eigen-sum; stopping a learner early (1 − e^{−λt}); pretending the noise is rounder (P105); truncating at the cliff, softly.

## 5. The math (EG-M)

- EG-M1 **Γ as an average over the window.** wᴴΓw = ½∫_{−1}^{1}|A(u)|²du (power to real directions) while wᴴw = (1/2π)∫_{−π}^{π}|A(ψ)|²dψ (Parseval, all ψ). So the Rayleigh quotient wᴴΓw/wᴴw = (π/kd) × fraction of |A|² inside |ψ| ≤ kd. Plateau λ/(2d); N = 16, d = λ/8: plateau 4.00, bars 4.00, 3.99, 3.85, 2.91, 1.08, 0.16, 0.011 (fractions 1, .998, .962, .726, .271, .040, .003). Cliff pairs mirror around one half: .723 + .274, .702 + .296, .940 + .061 (approx.).
- EG-M2 **Counting.** trace Γ = N; eigenvalues above half the plateau = 2Nd/λ = 2L/λ (checked six cases); between 1 % and 99 %: 4, 4, 4, 6, 6, 6, 8 for N = 8 … 512 (Landau–Widom: ∝ log N).
- EG-M3 **D and the bill as eigen-sums.** qᵢ(u) = vᵢᴴa(u)/√λᵢ (unit average power). D_max(u₀) = Σ|qᵢ(u₀)|², WNG⁻¹ ∝ Σ|qᵢ(u₀)|²/λᵢ, loaded: weights λᵢ/(λᵢ + μ). Tiny array: qₙ → √(2n+1) Pₙ(u) ⇒ endfire Σ(2n + 1) = N² (computed 4.00, 9.00, 16.0, 25.0, 36.0 at kd = 0.05); broadside Σ(2n + 1)Pₙ(0)² = 1, 1, 2.25, 2.25, 3.52, 3.52 (N = 1 … 6). Long line, 32 mics over 4λ: broadside plateau modes alone give 7.85 (2L/λ = 8; delay-and-sum 8.20); endfire plateau modes give only 5.25, the two edge modes (70 % and 30 % in) lift it to 15.2 and 30.8: endfire lives on the window's edge, where the half-in modes are.
- EG-M4 **Learning as an ODE.** ẇ = −η(Γw − a₀) ⇒ cᵢ(t) = cᵢ*(1 − e^{−ηλᵢt}): one exponential per eigen-beam, the integrating factor once per mode. Filter factor 1 − e^{−ηλt} ≈ λ/(λ + 1/(ηt)): early stopping ≈ loading with μ = 1/(ηt).
- EG-M5 **The quadrupole correction.** Third eigenvector ≈ (1, −2, 1)/√6 + 0.045(kd)²(1, 1, 1); pattern ∝ u² − ⅓ ∝ P₂(u); nulls u = ±1/√3 (54.74°, 125.26°); eigenvalues 3, (2/3)(kd)², (kd)⁴/67.5 (M24, rechecked).
- EG-M6 **Ring and sphere.** Ring: Γ circulant ⇒ eigenvectors e^{imφₙ}, eigenvalues = DFT of the first row; falls off for |m| > kR. Sphere of radius a: sin(k|x−y|)/(k|x−y|) = Σ(2l + 1)jₗ(ka)²Pₗ(cos γ) ⇒ eigenvalue M·jₗ(ka)², multiplicity 2l + 1, ≈ (ka)^{2l} at low ka; j₀ = 0 at ka = π (a = 9 cm: 1.91 kHz); rigid sphere: never zero. (Spherical Bessel functions are named, not derived; "say what is left out".)
- EG-M7 **Sector concentration.** Maximise (share of |A|² in a sector)/(total, white-noise norm): eigenvalues of a sinc-like matrix restricted to the sector; count ≈ LΔu/λ (headband ±30°: 1, 2, 4 at 2, 4, 8 kHz).
- EG-M8 **Power iteration.** w ← Rw/‖Rw‖ converges to the top eigenvector at rate (λ₂/λ₁)ᵏ (0.46 per step in EG-P13).

## 6. Cases (EG-C)

- EG-C1 Three mics, kd = 0.02: monopole, dipole, P₂ quadrupole with its 54.7° cones; eigenvalues 3, 2.7 × 10⁻⁴, 2.4 × 10⁻⁹. [HP]
- EG-C2 Headband 8 mics, 2.14 cm, across 250 Hz → 20 kHz: counts 0, 0, 1, 2, 4, 8 above half-plateau at 0.25, 0.5, 1, 2, 4, 8 kHz; level at 8.01 and 16.0 kHz. [HP]
- EG-C3 The cross-head pair (18 cm): sum/difference swap at 953 Hz and 1.9 kHz. [HP]
- EG-C4 A ring headband (16 mics, R = 9 cm, free field): cheap orders |m| ≤ 1 at 500 Hz, ≤ 2 at 1 kHz, ≤ 3 at 2 kHz, ≤ 6 at 4 kHz. [HP]
- EG-C5 Open sphere vs rigid sphere (a head) at 1.9 kHz: the monopole's zero and its cure (why spherical mic arrays are built rigid). [HP]
- EG-C6 A long line, 32 mics over 4λ: the clean prolate gallery and the edge modes that make endfire.
- EG-C7 Four close endfire mics, kd = 0.3: the 1, 3, 5, 7 gold bars and their bills (EG-P7).
- EG-C8 Three talkers and diffuse haze, 4 kHz: power iteration converging in four steps.
- EG-C9 The smallest eigen-beam of each array as a speaker: the quietest way to be on.

## 7. Connections (EG-X)

- EG-X1 Slepian, Landau and Pollak (Bell Labs, 1961 onward): prolate spheroidal wave functions; the "lucky accident" that they also solve a Sturm–Liouville ODE (the string connection of EG-P2 is literal); Landau–Widom's log N transition; Kaiser windows approximate the top prolate (the best window *is* the top eigen-beam's weights).
- EG-X2 Szegő's theorem: eigenvalues of long Toeplitz matrices follow the symbol; here the symbol is the window.
- EG-X3 Legendre polynomials by Gram–Schmidt; zonal spherical harmonics; NMR's magic angle 54.7° (where P₂ vanishes; magic-angle spinning cancels dipolar coupling); the l = 2 orbital shape.
- EG-X4 Vibroacoustics: radiation modes of a vibrating panel (only a few radiate; active structural acoustic control cancels just those); personal sound zones (acoustic contrast control: a generalised eigenvector of bright-zone over dark-zone energy, the same Rayleigh quotient as D). [HP: leakage control from headphone speakers]
- EG-X5 Adaptive filters: LMS convergence and eigenvalue spread (Widrow); early stopping = Tikhonov; PCA/Karhunen–Loève of the room's covariance.
- EG-X6 Time-reversal mirrors and DORT (Prada and Fink): eigenvectors of the round-trip operator focus on individual scatterers; iterated time reversal is power iteration.
- EG-X7 MIMO and optics: spatial degrees of freedom of an antenna aperture (≈ 2L/λ per dimension); the number of resolvable spots of a lens; Woodward's pattern sampling (1940s radar).
- EG-X8 Spherical microphone arrays (rigid sphere, Bessel zeros of open ones) and Ambisonics orders: the head is a rigid sphere. [HP]

## 8. Things to hear (EG-H)

- EG-H1 **Each eigen-beam is a high-pass filter.** Pink-noise diffuse field through eigen-beam n of the headband (per frequency band): mode 0 full and bassy, mode 1 thinner, mode 3 only sizzle; the corner where each comes alive is where it crosses the cliff (≈ 1, 2, 4 kHz for modes 1, 2–3, 4). Then add mic hiss: below each corner the mode is hiss alone. [HP]
- EG-H2 **Climbing the staircase**: a café through the sum of the first 1, 2, 3, … eigen-beams aimed at a talker (equalised): each added plateau mode sharpens the talker; each cliff mode adds a layer of hiss (WNG +5.5, −1.4, −19.5, −45 dB for EG-C7). [HP]
- EG-H3 **The learning beamformer**: an adaptive headband switched on in a café: in tens of milliseconds the room thins (the cheap modes), then nothing more happens; a forced "fast-forward" of the slow modes brings a roar of hiss. [HP]
- EG-H4 **The 54.7° silence**: a voice walking round a three-mic quadrupole eigen-beam: loud on the axis, silent near 55° and 125°, half as loud (−6 dB) and phase-inverted at the side.
- EG-H5 **Sound that stays home**: walking away from a speaker row in mode 0 vs mode 5: mode 0 fades as 1/r; mode 5 is present up close and gone a step later.
- EG-H6 **Listen-and-reply**: three talkers; each iteration of power iteration rendered as a short clip: the loudest voice steps forward, the others recede, in four steps.
- EG-H7 **The open-bubble notch**: pink noise through the monopole of an open 9 cm mic sphere (a notch near 1.9 kHz) vs a rigid one (none). [HP]

## 9. Transitions (EG-T)

- EG-T1 P102's eigenvalue bars stretch into a step that lies down on P37's u-axis as the lit window (EG-P12), so the cliff becomes the window's edge without a cut.
- EG-T2 An eigenvector's weight bars rotate 90° and rescale into its own eigen-beam (EG-P15): the aperture becomes the window.
- EG-T3 The P103 eigen-patterns open the spacing dial and morph into the prolate gallery (EG-P3); the gallery's string swaps in from the right.
- EG-T4 The bowl's ball (EG-P8) leaves a trail; the trail's pattern-snapshots fan out into EG-P7's columns (each mode arriving in order).
- EG-T5 The line of mics curls into a ring round a head (EG-P10), the ring gathers rows into a sphere (EG-P11), the sphere turns solid and becomes P110's head.
- EG-T6 The glass tubes (EG-P5) tip over and pour into P65's flood landscape: the same fixed budget, in mode space then in direction space.
- EG-T7 A transmit field in a cliff mode (EG-P9) runs backwards (P82): the halo collapses into the mics, which now hear only their hiss.

## 10. Endings (EG-E)

- EG-E1 **"Eight microphones, a few words"**: the headband's eight eigen-beams in a row, lit by the pitch: one at 1 kHz, two at 2, four at 4, eight at 8; the rest dark, each with its bill written under it. "You can buy the dark ones, in hiss." [HP]
- EG-E2 **The square rebuilt**: gold bars 1, 3, 5, 7 stack into Uzkov's 4 × 4; the grey bills stack beside them off the top of the frame. Size buys the plateau; cleverness buys the cliff. [HP]
- EG-E3 **The learner that stops where physics charges**: the adaptive headband settles in a second and stays on the plateau forever; "it has found the cheap beams on its own". [HP]
- EG-E4 **Run backwards**: an array that only listens and replies, again and again, finds the voice by itself: the eigenvector as an echo that keeps itself.
- EG-E5 **Another scale**: the same staircase for a pupil, a dish, a radio telescope, a headband: "an aperture can say about one thing per half wavelength of its size".
- EG-E6 **The modes of the sky**: the string, the drum and the sky side by side, each with its modes; the sky's are the beams.

## 11. Crossings (EG-K)

- EG-K1 **P37's window on P102's cliff** → EG-P1/EG-P12: each eigenvalue is the share of light inside the window; the cliff is the window's edge sorted. One picture replaces two; the noise cost (P102) and the invisible region (P35, P37) become the same fact.
- EG-K2 **P94's odd numbers on P103's eigen-patterns** → EG-P7: each Legendre eigen-beam adds exactly 2n + 1 at endfire, so the square N² is built mode by mode, and broadside's 2.25 for three mics (M19) is explained by odd beams being silent at 90°.
- EG-K3 **P82's reciprocity, iterated** → EG-P13: one listen-and-reply is reciprocity; many are power iteration; the fixed point is the top eigenvector of the room. The film run backwards, repeatedly, finds the talker.
- EG-K4 **P97's noise cliff on the viewer's ODE course** → EG-P8: the same eigenvalues are noise multipliers and inverse time constants; a cliff mode is both hissy and impossibly slow to learn.
- EG-K5 **P62's balloon of fixed volume on Γ's trace** → EG-P5: two fixed budgets, one in directions (Parseval) and one in eigen-beams (trace = N); at λ/2 both are "level".
- EG-K6 **P110's head on P95's lanterns** → EG-P11: the rigid head fills the open sphere's zero; the head is a good place for mics because it is solid.

## Introductions this lens needs (for the teacher)

Each eigen-picture stands on Γ and the Rayleigh quotient (introduced elsewhere in the map: P101, M23). Extra ground, smallest form: "the sum of the eigenvalues is the trace" (one line, on their list); Legendre polynomials as Gram–Schmidt on 1, u, u² over [−1, 1] (a ten-second bridge from their own course); "the window" of real directions (P37) before EG-P1; spherical harmonics and spherical Bessel functions only if EG-P11 is used, named and shown, not derived (say so). The gradient-flow ODE (EG-P8) is pure callback.

## Wanted in phasor (for the phasor expert)

An eigen-beam object (array geometry → Γ, eigenvectors, patterns, eigenvalues and window
fraction as semantics); bar-chart columns with tiny patterns on top; ring/sphere arrays in a
3-D diffuse field; rigid-sphere scattering (shared with map lack 9).

## Round two: decompositions

### Round two: decompositions and high dimensions (sub-lens of the linear algebraist)

Prefix HD-. Only additions not already in `map.md`. Where an idea sits next to a map entry, the
entry is named and the difference is said. Numbers marked (checked) were computed with NumPy in
this round (scripts in the session scratchpad; c = 343 m/s, the map's arrays: 1 kHz demo array
N = 8 at λ/2, headband N = 8 at 2.14 cm, head radius a = 8.75 cm). **[HP]** = useful for the
directional headphones.

**What this lens adds to the map.** The map already has a(θ) as a vector, the beamformer as a
dot product, D as a Rayleigh quotient, whitening, the eigen-cliff, multipoles as eigenvectors,
nulls as an orthogonal complement (P107) and the DFT fan (P69). What it lacks is the *curve
itself* as an object with a shape (its self-similarity, its speed, where it closes and crosses
itself, how many dimensions it really uses), the *decompositions* a device is made of (SVD of
the propagation, adjoint against inverse, Gram–Schmidt as the adaptive beamformer, subspaces
for locating), and *high-dimensional geometry* turned into pictures (almost everything is
perpendicular; each null costs a dimension). It also fills three of the map's "short in kind"
gaps: ring arrays round a head (HD-P3, HD-P12), adaptive beams learning and moving talkers
(HD-P4), and the headphone end to end as a budget of dimensions (HD-P5, HD-E2).

**Bridges this lens needs (introduce before use).** The viewer knows real dot products and
change of basis. Before any of the below: (1) the complex dot product aᴴb = Σ conj(aₙ)bₙ, with
one sentence of reason ("conjugate so that a vector dotted with itself is its length squared,
|z|² = z̄z"); (2) "cos of the angle between two complex vectors" = |aᴴb|/(‖a‖‖b‖), the same
Cauchy–Schwarz they know; (3) every 3-D drawing of Cᴺ is a cartoon (a shadow), and the voice
says so once; (4) for the SVD pictures, the SVD itself as "rotate, stretch, rotate" (a matrix
sends some orthogonal inputs to orthogonal outputs, each scaled), which an introductory course
may not have reached: it is a bridge, built from eigenvectors of GᴴG, which they have.

---

## 1. Opening questions (HD-Q)

- HD-Q1 Where a sound comes from is two numbers (two angles). Eight microphones write it down as
  eight complex numbers. Where does the extra room go, and could you use it? (The sky is a thin
  curve in a big space; the room left over is where nulls, averaging and separation live.)
- HD-Q2 Write "straight ahead" and "10° to the left" as arrows in that eight-dimensional space.
  Is "20° to the left" farther from straight ahead than "10°"? Predict, then watch: no, the
  distance rises, falls back and rises again (sidelobes are the curve swinging back toward you).
- HD-Q3 Can two different directions be *exactly the same arrow* to an array? (Yes: when the
  curve crosses itself. A grating lobe is a self-intersection.) Can two different arrays have
  curves of exactly the same shape? (Yes: homometric arrays, Q67; no listening can tell them
  apart.) [Comb crossing]
- HD-Q4 Pick two directions at random in a space of a thousand dimensions. What angle is between
  them? (Almost exactly 90°.) So in an 8-mic array, how alike does a random direction look to the
  one you are listening to? (Mean cos² = 1/8 exactly at λ/2, checked.) Is that the beam?
- HD-Q5 Four people talk at once into four microphones. Can you get each voice back perfectly?
  Five people? Two of the four standing shoulder to shoulder? (A linear system; square and
  invertible, too few equations, nearly singular.) [HP]
- HD-Q6 You silence a vacuum cleaner with a null. What does that cost the voice you want? Predict
  for the cleaner 30°, 10°, 5° from the talker (8 mics at λ/2: nothing, 0.7 dB, 4.7 dB; at 3°,
  8.7 dB; checked). [HP]
- HD-Q7 How many separate "listening channels" does a head-sized ring of microphones have at
  250 Hz, at 1 kHz, at 4 kHz? Guess before the bars rise (about 1–3, 5, 13; checked, HD-M4). [HP]
- HD-Q8 Delay-and-sum is a transpose. Separating voices needs an inverse. When are a matrix's
  transpose and its inverse the same thing, and what does that have to do with λ/2? (When the
  columns are orthonormal: the DFT beams at λ/2.)
- HD-Q9 Two talkers stand 5° apart, well inside one beam of an 8-mic array (its first null is at
  14.5°). The beam hears one blob. Can the array still tell there are two, and where? (Yes, with
  enough quiet and time: subspaces, HD-P7.) [HP]
- HD-Q10 How precisely can a headband of 8 microphones say where a talker is: to 10°, 1°, 0.1°?
  What sets it: the number of mics, how far apart they are, or how loud the talker is? (All three,
  in one formula; the spread of the mics enters squared.) [HP]
- HD-Q11 Run it backwards: can a soundbar make one seat loud and the seat next to it quiet, with
  no wall between? The best answer is an eigenvector.
- HD-Q12 Your two ears give your brain one complex number per frequency: the right ear's sound
  divided by the left's. Each direction lands somewhere on a sphere. Where do "front" and
  "behind" land? (On the same point.) [HP]

## 2. Destinations (HD-D)

- HD-D1 **The sky is a curve in Cᴺ, and the pattern is a distance on it.** Every direction is a
  point a(u) on one curve (the array manifold). The beam pattern is the cosine of the angle
  between the target's point and every other point: beam = same point, null = perpendicular
  point, sidelobe = the curve swinging back, grating lobe = the curve passing through the target
  point again (self-intersection). At λ/2 a line's curve over all real directions exactly closes
  into a loop (the two endfires are the same vector); closer it is an open arc, wider it laps
  itself. (Map has the dot product D16 and the torus P54; new here: pattern as a distance map on
  the curve, aliasing as self-intersection, λ/2 as closure.)
- HD-D2 **Directivity is the reciprocal of how alike a random direction looks.** For delay-and-sum,
  D = 1/⟨cos²∠(a₀, a(Ω))⟩ over random directions Ω. Random unit vectors in Cᴺ have mean cos² =
  1/N exactly; a λ/2 array makes its sky exactly that spread (D = 8.000 for N = 8, any steering),
  closer spacing makes the sky lean together (λ/4: mean cos² 0.240, D 4.16; λ/8: 0.454, D 2.20;
  checked). "In high dimensions almost everything is perpendicular to what you want; a beam is
  the one direction that isn't."
- HD-D3 **A device has as many channels as its propagation matrix has non-tiny singular values.**
  Sky → mics is a matrix G; its SVD pairs a sky pattern with a mic weighting and a gain. For a
  ring of radius a the pairs are the circular harmonics (cos mφ beams, DFT round the ring) and
  the gains are |J_m(ka)|: about 2ka + 1 usable channels in a plane, (ka + 1)² on a sphere (map
  M30). Using channels past that is superdirectivity (dividing by small singular values). An open
  ring has frequencies where a channel goes deaf (zeros of J_m); a rigid head in the middle
  removes them: **the head is a gift to a headband array, not a nuisance**. [HP]
- HD-D4 **Each null costs a dimension.** N mics are N dimensions: the voice takes one, each nulled
  interferer takes one, what is left averages the diffuse noise. On average each null costs
  exactly one mic of white-noise gain (mean WNG = N − K, checked to two decimals for N = 8), and a
  single interferer costs a factor 1 − |ρ|², ρ the pattern's value at the interferer: free on a
  null, 3 dB on the half-power edge, everything inside the beam. Adaptive beamforming is
  Gram–Schmidt: a fixed beam along a₀ plus a canceller that lives only in a₀⊥ (the generalised
  sidelobe canceller), so it can never hurt the voice. For two mics a₀⊥ is the difference pair
  (1, −1): the hearing aid's adaptive null (P106) is the smallest case. [HP]
- HD-D5 **Adjoint against inverse.** Delay-and-sum is Gᴴ (lean on each source); separating sources
  or superdirectivity is G⁻¹ or G⁺ (undo the mixing). They agree exactly when G's columns are
  orthonormal (DFT directions at λ/2: GᴴG = NI, checked). Otherwise the inverse pays 1/σ²_min in
  noise: superdirectivity (one talker against the diffuse sky), separating two close talkers and
  super-resolution are one bill. Diagonal loading (map M25) is the dial between Gᴴ and G⁻¹.
- HD-D6 **Precision is the speed of the curve; beam width is not the limit of "where".** How finely
  an array can locate a talker is how fast a(u) moves: speed k·σ_x·√N, σ_x the RMS spread of the
  mics (Cramér–Rao). And two talkers inside one beam can still be found apart when you know how
  many there are, because their two points span a plane the curve pierces twice (MUSIC). The beam
  width is the limit of *listening* with one fixed weighting, not of *knowing*. [HP]

## 3. Central pictures (HD-P)

Each: **fills / moves / proves**.

- HD-P1 ★ **The self-similarity map (the curve's Gram matrix).** *Fills:* a square heat map, u
  across and u′ up (u = sin θ, both from −1 to 1), colour = |a(u)ᴴa(u′)|/N in prism glow; a small
  polar plot in the corner is one row of it. *Moves:* spacing grows λ/4 → 2λ: the bright diagonal
  band narrows as 1/L (the beam narrowing); exactly at λ/2 two new bright points touch the far
  corners (u = −1 and u = +1 are the same vector: the curve has closed); past λ/2 those points
  grow into parallel bands sliding in from the corners (grating lobes: the curve meets itself);
  at d = λ they run corner to centre. Then jitter the positions: the side bands crumble into a
  grainy fog. Steer: the corner polar plot is just a different row; every row is the same profile
  shifted. *Proves:* the pattern is the curve's similarity to itself; for any line array the map
  depends only on u′ − u (bands always parallel to the diagonal), which is *why* steering is a
  shift (D6) for every layout, regular or not; aliasing is self-intersection. Callback: the
  viewer's Gram matrix AᴴA. (Music analysts draw exactly this "self-similarity matrix" of a song;
  the chorus repeating is a grating lobe.)
- HD-P2 ★ **The equator of the target (concentration of measure).** *Fills:* a sphere with the
  target a₀ at its north pole; a strip on the right showing where random points fall in cos θ.
  *Moves:* in 3-D, random points spread evenly in height (Archimedes again: cos θ uniform, the
  hat box of P63); a dimension dial turns 3 → 8 → 64 → 1000 and the strip's histogram collapses
  onto the equator (density ∝ (1 − t²)^((N−3)/2) for real vectors; for complex, cos² is
  Beta(1, N − 1) with mean 1/N); the sphere is drawn as a cartoon whose points crowd into a
  glowing equatorial belt. Then the array's own directions are dropped in as beads along their
  curve: most land in the belt, a short run lands in the cap (the beam). Meter: mean cos² of the
  beads reads 0.125 for N = 8 at λ/2, the same as random vectors. *Proves:* off-beam sound is weak
  because, in many dimensions, almost every direction is nearly perpendicular to the target; D =
  1/⟨cos²⟩ = N. And the twist: a curve is not a cloud. Random vectors reach the half-power cap
  with probability 2^−(N−1) (0.8% for N = 8, checked); the array's curve must pass through the
  target continuously, so it spends 11% of the sky there (0.886/N, checked). The beam is the
  stretch where the curve is forced to come home.
- HD-P3 ★ **The SVD of a head (channels of a ring).** *Fills:* left, a head from above with a ring
  of 8 (or 32) mic dots at ear height; right, a row of glowing singular-value bars in dB; above
  each bar its sky pattern (a polar rose cos mφ), below it its mic weighting (one wave round the
  ring: a DFT row). *Moves:* frequency sweeps 200 Hz → 4 kHz. The bars rise in pairs as ka passes
  each m, each bar tracing its Bessel curve |J_m(ka)| as a trail (checked: at −10 dB, 1 channel at
  250 Hz, 3 at 500 Hz, 5 at 1 kHz, 9 at 2 kHz, 13 at 4 kHz for 32 mics; 2ka + 1 = 1.8, 2.6, 4.2,
  7.4, 13.8). With only 8 mics the bars stop at 8 and fold back above ~2.2 kHz (ka = 3.5: mode
  aliasing, the ring's grating lobe). Then the open ring's bars dip to nothing one by one (J₀ at
  1.50 kHz, J₁ at 2.39, J₂ at 3.20, J₃ at 3.98 kHz; checked) and a rigid head slides into the ring:
  the dips fill in (rigid-cylinder mode gain never below 0.26 for m = 0, 1 above 300 Hz; checked,
  2-D model). *Proves:* a device's independent directions = singular values above the noise ≈ 2ka
  + 1 in a plane; the circular symmetry makes GGᴴ circulant, so its eigenvectors are the DFT round
  the ring (checked to 10⁻¹⁵); a baffle in the middle is what keeps every channel alive. [HP]
- HD-P4 ★ **Gram–Schmidt cancels the vacuum cleaner (the generalised sidelobe canceller).**
  *Fills:* Cᴺ as a cartoon R³; the voice's vector a₀ bright, the cleaner's vector b, the plane
  a₀⊥ softly shaded; w drawn as a fixed arrow along a₀ plus an adaptive arrow lying in the plane;
  the polar plot below with a voice meter and a cleaner meter. *Moves:* the adaptive arrow slides
  in the plane, step by step (an LMS learner), until w is perpendicular to b; the cleaner's meter
  falls to zero, the voice's never moves (the adaptive part cannot touch a₀); a null lands on the
  polar plot. Then the cleaner walks toward the voice: b swings toward a₀, the adaptive arrow must
  grow to keep up, a hiss meter (‖w‖²) climbs: 0 dB at 30°, 0.7 dB at 10°, 4.7 dB at 5°, 8.7 dB at
  3° (N = 8, λ/2, checked); when b enters the beam the cost runs away. Then the voice walks (a
  moving talker): the fixed arrow slides along the curve and the plane turns with it. *Proves:*
  adaptive nulling is projection, and the constraint is kept by construction (the blocking part
  lives in a₀⊥); the cost of a null is 1/(1 − |ρ|²), the inverse sin² of the angle between the two
  vectors. For two mics the plane is a line and its direction is (1, −1): the difference pair.
  [HP]
- HD-P5 **The budget of dimensions (slots).** *Fills:* N tall slots like a mixing rack, one per
  dimension of Cᴺ, beside the polar plot and a diffuse-noise meter. *Moves:* the voice claims
  slot 1 (bright); interferers walk on one at a time, each claiming a slot and dropping a null
  onto the polar plot; the unclaimed slots glow as "averaging", the noise meter rising a step per
  claimed slot (mean WNG 8, 7, 5.9, 5.0, 4.0, 2.9, 2.0, 1.0 for K = 0…7 random interferers;
  checked). The median falls much faster near the end (4.4 at K = 4, 0.06 at K = 7; checked): the
  last slots are expensive because crowded interferers lean on the voice. At K = 8 no slot is left
  and the next talker leaks through. *Proves:* N mics = one voice + up to N − 1 nulls; each null
  costs one mic of averaging on average; a headband of 8 can cancel a few loud neighbours and
  still average the café, not seven. [HP]
- HD-P6 **The knot unties (how many dimensions the curve really uses).** *Fills:* the manifold of
  8 mics drawn by its three biggest principal axes as a glowing 3-D curve coloured by u (prism
  spectrum along the curve), slowly turning; eigenvalue bars of the sky's covariance beside.
  *Moves:* spacing shrinks λ/2 → λ/16. At λ/2 the 3-D shadow is a tangle that shows only 43% of
  the curve's spread (every axis equal: Γ = I), at λ/4 89%, at λ/8 99.9%: a smooth arc in a plane
  (checked). The bars collapse in step (λ/8: 3.92, 3.02, 0.96, 0.087, 0.003, …). *Proves:* a small
  array's sky lives in about 2L/λ + 1 dimensions; the rest of Cᴺ is empty, and "superdirective"
  means reaching into those empty directions. (Differs from P101, which shows the cloud and its
  whitening; this shows the curve flattening, a picture of effective dimension.)
- HD-P7 **The curve pierces the plane (MUSIC).** *Fills:* the cartoon space with two talkers'
  points on the manifold, the plane they span (signal subspace), its perpendicular (noise
  subspace); below, two spectra over angle: delay-and-sum (one broad hump) and 1/‖P_noise a(θ)‖²
  (needles). *Moves:* the curve is traced point by point; wherever it passes through the plane its
  distance to the plane drops to zero and a needle shoots up. Talkers 5° apart with N = 8 at λ/2
  (first null 14.5°): the beam shows one peak at 2.5°; MUSIC finds 0° and 5° in 200/200 trials at
  10 dB, 20/200 at 0 dB (100 snapshots, uncorrelated talkers; checked). The noise rises: the plane
  wobbles and the needles blunt and merge. *Proves:* locating needs geometry, not width; a curve
  meeting a subspace gives directions finer than λ/L when the noise is low and the count is known.
  Honest note: echoes are correlated copies and break plain MUSIC (they need spatial smoothing);
  say so. [HP: knowing where talkers are, to steer and to null]
- HD-P8 **Adjoint against inverse (two talkers, one parallelogram).** *Fills:* the two talkers'
  vectors as the sides of a parallelogram (their 2 × 2 Gram), and two outputs, "lean" (Gᴴ) and
  "undo" (G⁺), each with a crosstalk meter and a hiss meter. *Moves:* the talkers drift apart in
  angle: the parallelogram opens into a square. Headband, talkers at 0° and 10°: at 1 kHz the two
  vectors are 8.9° apart in C⁸ (|ρ| = 0.988), the inverse costs 16.2 dB of hiss over delay-and-sum;
  2 kHz 10.3 dB; 4 kHz 4.8 dB; 8 kHz 0.7 dB (vectors 67.6° apart; checked). At the DFT angles of a
  λ/2 array the parallelogram is a square and both outputs coincide. *Proves:* the transpose
  leaks, the inverse doesn't but pays 1/(1 − |ρ|²); frequency opens the angle between voices,
  which is why separation is easy high and hard low. Crossing to superdirectivity: the same flat
  parallelogram is the needle ellipse of P100, seen between two voices instead of voice and sky.
  [HP]
- HD-P9 **The speed of the curve (how precisely a headband locates).** *Fills:* the polar plot of
  the headband with the manifold beside it as a curve carrying a tick every 1° of direction; an
  error arc on the polar plot. *Moves:* a talker walks from broadside toward the end of the band:
  in u the ticks are evenly spaced (the curve has constant speed kσ_x, a helix), but in θ they
  bunch near endfire and the error arc widens as 1/cos θ. Then the mics spread to the two ends
  (σ_x up): ticks spread, error shrinks, until the curve starts to lap itself (grating). Numbers
  (checked by Monte Carlo against the bound): headband (σ_x = 4.9 cm), one snapshot, 10 dB per mic:
  ±5.0° at 1 kHz, ±1.3° at 4 kHz broadside, twice that at 60°; K snapshots divide by √K.
  *Proves:* Var(u) ≥ 1/(2·K·SNR·N·k²σ_x²): precision grows with the mics' spread squared, the
  count, the loudness and the frequency squared; spreading buys speed until the curve crosses
  itself. [HP]
- HD-P10 **The two ears on a sphere.** *Fills:* a glowing Riemann sphere (the complex ratio
  p_R/p_L, stereographically projected), a head from above in the corner with a source walking
  round. *Moves:* free field first (two ear points, no head): the ratio is e^(−iωτ), so the point
  rides the equator, and a full walk round the head traces an arc *forwards and back again*:
  front and behind retrace the same arc (the cone of confusion as a curve folding onto itself).
  Pitch rises: the arc lengthens until near 980 Hz (ear points 17.5 cm apart) it wraps the whole
  equator and different directions share a point (ITD aliasing). Then a rigid head appears: the
  arc lifts off the equator toward the louder ear's pole (level difference: about 3, 10, 21 dB at
  300 Hz, 1, 3 kHz in a 2-D rigid-cylinder model; approx., a real head is less), opening into a
  loop, but the front and back points still coincide exactly (checked, 30° vs 150°). A pinna
  bump: they finally peel apart. *Proves:* two mics give one complex number per frequency, so a
  pair's whole knowledge of direction is a point on a sphere; ambiguity is two directions landing
  on one point; more mics add coordinates (C³, C⁴…) and give the points room. (Map W23 has the
  HRTF pair; the sphere picture is new.) [HP]
- HD-P11 **The sound-zone eigenvector (bright seat, dark seat).** *Fills:* a soundbar of 8 drivers
  (5 cm apart) from above, two seats 2 m away with meters, a Rayleigh-quotient readout "bright ÷
  dark". *Moves:* the weights iterate (power iteration on R_dark⁻¹R_bright) and the dark seat's
  meter sinks while the bright one holds; then the seats slide together and the contrast falls.
  Anechoic model with 10 cm seat zones: at 250 Hz, dark seat 20° off, delay-and-sum gives 0.1 dB
  contrast, the eigenvector 26 dB at about 15 dB more drive (approx., model-dependent, checked in
  that model only). *Proves:* "loud here, quiet there" is a generalised eigenproblem; by
  reciprocity it is also the microphone question "most from the front half, least from the back
  half", whose first-order answer is the supercardioid (HD-M8). Run backwards, a listening picture
  becomes a soundbar.
- HD-P12 **The blocking line in C² (the smallest Gram–Schmidt).** *Fills:* two mic dots; the plane
  C² cartooned as the familiar 2-D (w₁, w₂) plane of P100 with the voice vector (1, 1) for a
  broadside talker; the line perpendicular to it drawn bright. *Moves:* the perpendicular line is
  labelled (1, −1): the difference pair; its polar plot (a figure-8 with its null on the voice)
  appears; the adaptive weight slides along it to null a cleaner at 60°. For endfire pairs, the
  blocking signal is the back-facing cardioid. *Proves:* the hearing aid's "C_F − βC_B" (P106) and
  the general canceller are one construction; the differential pair is the orthogonal complement
  of the look direction. [HP]

## 4. Ways of seeing (HD-W)

- HD-W1 **The pattern as a distance.** |AF(θ)| = cos of the angle between a₀ and a(θ) in Cᴺ (the
  Fubini–Study angle of quantum states): beam = distance 0, null = 90°, sidelobe = partial return.
- HD-W2 **The manifold as one orbit (a helix).** a(u) = exp(iuk·diag(x))·1: one diagonal unitary
  rotation group applied to the all-ones vector. Every point of the curve sees the same view, so
  the beam has the same shape wherever it is steered (in u); a ring's symmetry is cyclic
  permutation, hence circulant, hence DFT modes.
- HD-W3 **λ/2 as closure.** The curve over all real directions closes exactly at λ/2 (open arc
  below, lapping above): the same fact as "ψ sweeps one turn" (W16), seen as topology.
- HD-W4 **D as reciprocal similarity.** D = 1/⟨cos²⟩; λ/2 makes the sky as spread as random
  vectors in Cᴺ (second moment), but a curve is not a cloud: continuity forces it through the beam.
- HD-W5 **Adjoint vs inverse.** Every beamformer in the video is a point on (GᴴG + μI)⁻¹Gᴴ between
  Gᴴ (cheap, blurry) and G⁺ (sharp, noisy).
- HD-W6 **Adaptive beamforming as Gram–Schmidt.** Cᴺ = span(a₀) ⊕ a₀⊥; fixed beam plus blocking
  canceller; the constraint can't be broken because the learner cannot leave the plane.
- HD-W7 **A device as an SVD.** Sky patterns in, mic weightings out, a gain each; channel count =
  gains above the hiss; superdirectivity = using the small ones.
- HD-W8 **Separation and resolution as angles between vectors.** Two voices are separable as far
  as their vectors are not parallel; frequency opens the angle; locating is a curve meeting a
  subspace.
- HD-W9 **Two ears as a point of CP¹** (the Riemann / Bloch sphere): one ratio, one point; front
  and back on one point.

## 5. The math (HD-M)

- HD-M1 **D = 1/⟨cos²⟩.** For w = a₀: D = N²/⟨|a₀ᴴa(Ω)|²⟩ = 1/⟨cos²∠(a₀, a)⟩. Random unit vectors
  in Cᴺ: E cos² = 1/N exactly. N = 8: λ/2 0.125 → D = 8.000 (also steered 60°), λ/4 0.240 → 4.16,
  λ/8 0.454 → 2.20 (checked). Valid for delay-and-sum weights only; optimum weights use the
  Rayleigh quotient (map M23).
- HD-M2 **Concentration.** Random complex unit vectors: P(cos² > t) = (1 − t)^(N−1) (Monte Carlo:
  N = 8, t = ½: 0.0080 vs 0.0078). Real vectors in Rᴺ: density of cos θ ∝ (1 − t²)^((N−3)/2),
  uniform exactly at N = 3 (Archimedes). Array N = 8, λ/2: 11.1% of the sky (uniform u) within half
  power (checked).
- HD-M3 **The cost of nulls.** w = P⊥_B a₀/‖P⊥_B a₀‖²; WNG = ‖P⊥_B a₀‖² = N − a₀ᴴP_B a₀. One
  interferer: N(1 − |ρ|²), ρ = AF at the interferer; −3 dB exactly at the half-power edge. N = 8,
  λ/2: 3° −8.7, 5° −4.7, 10° −0.7, 14.5° 0, 20° −0.2 dB. K random interferers: mean WNG = N − K
  (checked; E|ρ|² = 1/N makes K = 1 exact).
- HD-M4 **Ring SVD.** G_mn = e^(ika cos(φ_m − θ_n)); GGᴴ circulant ⇒ eigenvectors DFT round the ring,
  gains ∝ |J_m(ka)| (checked: mode powers 0.633, 1, 0.204, 0.016 vs J_m² ratios at 1 kHz). a =
  8.75 cm: ka 0.40 / 0.80 / 1.60 / 3.21 / 6.41 at 250 / 500 / 1k / 2k / 4k Hz; singular values in dB
  at 1 kHz: 0, 0, −2.0, −6.9, −6.9, −17.9, −17.9 (checked). Open-ring zeros: J₀ 1.50 kHz, J₁ 2.39,
  J₂ 3.20, J₃ 3.98 kHz. Rigid cylinder surface gain 2/(πka|H′_m(ka)|) (Wronskian), never zero.
  Introduce J_m by its integral (1/π)∫cos(mt − x sin t)dt, "the average of one DFT row round the
  ring", which the viewer can read from the picture; no Bessel theory.
- HD-M5 **Cramér–Rao for a line.** Var(û) ≥ 1/(2·K·SNR·‖P⊥ ∂_u a‖²), ‖P⊥ ∂_u a‖² = k²Nσ_x²;
  in θ divide by cos θ. Headband 1 kHz: ±0.088 in u = ±5.0°; 4 kHz ±1.3° (K = 1, 10 dB per mic;
  Monte Carlo ML gives 0.0897 and 0.0225 against bounds 0.0880 and 0.0220; checked).
- HD-M6 **Two-talker separation.** cond(G) = √((1 + |ρ|)/(1 − |ρ|)); inverse's noise over
  delay-and-sum 1/(1 − |ρ|²). Headband, 0° and 10°: |ρ| 0.988 / 0.952 / 0.816 / 0.382, cond 12.8 /
  6.4 / 3.1 / 1.5, cost 16.2 / 10.3 / 4.8 / 0.7 dB at 1 / 2 / 4 / 8 kHz (checked). λ/2 DFT
  directions: GᴴG = NI, so G⁺ = Gᴴ/N (checked).
- HD-M7 **The generalised sidelobe canceller.** w = a₀/N − B w_a, columns of B spanning a₀⊥, w_a =
  (BᴴRB)⁻¹BᴴR a₀/N (least squares, the normal equations from their course); N = 2: B = (1, −1)ᵀ/√2.
  Learned by LMS: w_a ← w_a + μ·(BᴴX)·conj(output).
- HD-M8 **Front-to-back as a generalised eigenproblem.** In the (omni, dipole) basis with u = cos θ
  uniform: maximise wᵀΓ_F w / wᵀΓ_B w → α = (√3 − 1)/2 = 0.366, ratio 13.9 = 11.4 dB (the
  supercardioid); maximise wᵀaaᵀw / wᵀΓw → α = ¼, D = 4 (the hypercardioid) (both checked). Two
  quadratic forms, two "best" mics: the name depends on which noise you divide by.
- HD-M9 **Homometric = isometric.** |a(u)ᴴa(u′)| = |Σ e^(ikxₙ(u′−u))| depends only on the difference
  multiset; {0,1,4,10,12,17} and {0,1,8,11,13,17} give identical maps (difference 4 × 10⁻¹⁵;
  checked): congruent curves.
- HD-M10 **Effective dimension.** Real-PCA share of the top 3 axes of the N = 8 curve: λ/2 0.43,
  λ/4 0.89, λ/8 0.999 (checked); complex Γ eigenvalues λ/4: 2.00, 1.99, 1.94, 1.49, 0.52, 0.06,
  0.002 (checked).

## 6. Cases (HD-C)

- HD-C1 Headband (8 mics, 2.14 cm) on a talker with a vacuum cleaner at 30°, 10°, 5°, 3°: the null
  cost in dB per frequency (cheap high, ruinous low). [HP]
- HD-C2 A ring of 8 mics round a head (a = 8.75 cm) vs a ring in free air: channel counts at 250 Hz
  – 4 kHz, the deaf frequencies of the open ring (1.50, 2.39, 3.20, 3.98 kHz), aliasing above
  ~2.2 kHz; the head-mounted ring keeps every channel. [HP]
- HD-C3 Two talkers 10° apart through the headband: inverse costs 16 dB at 1 kHz, under 1 dB at
  8 kHz. [HP]
- HD-C4 Two talkers 5° and 3° apart, N = 8 at λ/2: one beam blob; MUSIC resolves at 10–20 dB SNR,
  not at 0 dB (5°: 20/200; 3° at 10 dB: 53/200). [HP]
- HD-C5 A café with K = 0…7 loud talkers and 8 mics: the budget of slots (HD-P5). [HP]
- HD-C6 Two ears (free field, then rigid cylinder) at 300 Hz, 1 kHz, 3 kHz on the Riemann sphere.
  [HP]
- HD-C7 A 1000-element random radio array: mean cos² 1/1000, fog at −30 dB, still a beam (the
  concentration picture at scale).
- HD-C8 Soundbar, two seats 20° and 40° apart at 250 Hz – 2 kHz: delay-and-sum contrast vs the
  eigenvector (HD-P11).

## 7. Connections (HD-X)

- HD-X1 Quantum states: a direction to an N-mic array is a state in CP^(N−1); |AF| is the overlap
  |⟨ψ|φ⟩|; two ears are a qubit's Bloch sphere.
- HD-X2 Least squares, the normal equations, QR and Gram–Schmidt (their course) = the generalised
  sidelobe canceller (Griffiths and Jim, 1982, check) inside hearing aids and phones.
- HD-X3 MIMO wireless and spatial degrees of freedom: streams = significant singular values; a
  region's field has about 2ka + 1 degrees of freedom on a circle (Bucci, Franceschetti, check).
- HD-X4 Fisher information and Cramér–Rao; GPS "dilution of precision" (geometry of the receivers
  sets the precision, as σ_x does here).
- HD-X5 Johnson–Lindenstrauss and compressed sensing: random directions are nearly orthogonal, so a
  few talkers in a sparse sky can be found with randomly placed mics (sparse DOA).
- HD-X6 Self-similarity matrices in music analysis (Foote): the song's repeat is the array's
  grating lobe; kernel (Gram) matrices in machine learning.
- HD-X7 PCA / eigenfaces: the sky's principal components are the eigenbeams; Bessel functions as
  the "eigenfaces" of a ring.
- HD-X8 Capon (1969, MVDR) and Schmidt (MUSIC, 1979/1986) (check dates); personal sound zones by
  acoustic contrast control (Choi and Kim, 2002, check).

## 8. Things to hear (HD-H)

- HD-H1 **The canceller learning**: a voice steady throughout, a vacuum cleaner fading over a few
  seconds as the adaptive arrow converges; then the cleaner walks into the beam and hiss swells
  while the voice thins. [HP]
- HD-H2 **One null per slot**: a beam on a talker while 1, 2, …, 7 neighbours are nulled in turn;
  each neighbour disappears and the café's hiss steps up; the eighth talker cannot be removed. [HP]
- HD-H3 **Lean against undo**: two talkers 10° apart through the headband: delay-and-sum hears both
  (one a bit louder); the inverse hears one clean voice in hiss; band-limited to 1 kHz vs 4 kHz,
  the hiss falls by ~11 dB. [HP]
- HD-H4 **Two in one beam**: delay-and-sum steered between two talkers 5° apart (both, blended);
  then MUSIC finds them and a null on each gives each voice alone. [HP]
- HD-H5 **The head ring's channels**: a café through the m = 0, ±1, ±2 channels of a head-mounted
  ring at 1 kHz band: m = 0 full and roomy, ±1 directional (decoded as left/right and front/back),
  ±2 thin and hissy once equalised; with the open ring, a channel drops out at its deaf frequency.
  [HP]
- HD-H6 **The two ears' point**: a click at 30° and at 150° through a rigid-cylinder head (no pinna):
  identical; turn the head 10°: they part.

## 9. Transitions (HD-T)

- HD-T1 The N phase clocks (P26) leave their dials and become N coordinates of one point; θ sweeps
  and the point draws the curve: the stack becomes the manifold.
- HD-T2 The polar plot is drawn by an arrow a(θ) sweeping past a fixed a₀ in the cartoon space, its
  radius the cosine between them: pattern into geometry and back.
- HD-T3 One row of the self-similarity map lifts out and bends into the polar plot; sliding to
  another row is steering.
- HD-T4 The DFT fan (P69) bends round into a ring: the line's Butler beams become the ring's
  circular-harmonic channels and their bars (HD-P3).
- HD-T5 The plane a₀⊥ in C⁸ shrinks to a line in C²: the blocking vector is (1, −1), and the two
  dots of P90 appear (HD-P12).
- HD-T6 The Riemann sphere of the ears projects down onto the complex plane where the ratio is one
  arrow: the two-arrow chain of P14 with N = 2.
- HD-T7 The equatorial belt's dots become the dimmed sources of the diffuse sky (P74); the cap's
  dots are the patch that stays bright.

## 10. Endings (HD-E)

- HD-E1 **The curve in the dark**: the manifold turning in its 3-D shadow, every bead dimmed by its
  cosine to the target; the camera pulls out until the curve is nearly all dark and one short
  bright run remains: "in many dimensions almost everything is perpendicular to what you want; a
  beam is the one place the curve comes home."
- HD-E2 **The headphone's eight slots, allocated**: one for the voice, two for the loudest
  neighbours, five averaging the café; under each slot its cost in dB at 500 Hz and 4 kHz; beside
  it the head ring's channel bars, "this is the room you have to build in". [HP]
- HD-E3 **The dial between transpose and inverse**: one slider μ, the parallelogram, the polar plot
  and the hiss meter: every beamformer in the video lands somewhere on it.
- HD-E4 **Two inside one**: two voices inside one beam, the curve piercing the plane twice, two
  needles: "the beam is the limit of listening, not of knowing where." [HP]
- HD-E5 **Your two ears, my eight**: the Riemann sphere of the ears (front and back on one point)
  beside the ring's bars (3 channels at 500 Hz, 5 at 1 kHz, 9 at 2 kHz): what a headband adds is
  room for the points to stand apart. [HP]

## 11. Crossings (HD-K)

- HD-K1 **HD-P1 self-similarity map × Comb P59 pair matrix and Q67 homometric arrays.** The map's
  rows are the Fourier transform of the pair histogram (co-array), so two homometric arrays give
  identical maps (checked). *Shows* two different rulers drawing the same curve up to rotation.
  *Proves* the power pattern sees only the shape of the curve, never its position: arrays with the
  same differences cannot be told apart by any listening, and the "phase problem" of
  crystallography (X27) is the curve's missing orientation.
- HD-K2 **HD-P4 Gram–Schmidt × Hear P106 null sweeper (and D27).** The back-facing cardioid C_B has a
  null on the front, so it lies in a₀⊥: C_F − βC_B *is* the generalised sidelobe canceller in C².
  *Shows* the hearing aid's one knob β as the adaptive arrow sliding on the blocking line.
  *Proves* the cheap null of D27 and the textbook adaptive beamformer are one construction; the
  null's cost rises as 1/(1 − |ρ|²) when the cleaner nears the voice. [HP]
- HD-K3 **HD-P2 concentration × Geo/Phy P63 Archimedes' hat box.** In 3-D a random direction's
  height is uniform (the hat box); raise the dimension and it piles onto the equator. *Shows* the
  hat box as the one dimension where nothing concentrates. *Proves* why D = N at λ/2 has the same
  1/N as random vectors in Cᴺ: the hat box turns the sky into a uniform phase, and uniform phases
  make the array's sky look random in the second moment.
- HD-K4 **HD-P9 speed of the curve × Arch P109 loop finder.** Locating by the peak reads cos near 0°
  (flat), by the null reads it near 90° (steepest): the curve's speed turned into a meter's slope.
  *Proves* "nulls locate better" is the shape of the cosine; the Cramér–Rao bound is the same slope
  with noise in it.
- HD-K5 **HD-P3 ring SVD × LA P102 eigen-cliff and Hear P95 lanterns.** The cliff's bars seen from
  the sky side: each bar carries the pattern it listens with (cos mφ for a ring, the lanterns for a
  sphere). *Proves* 2ka + 1 (plane) and (ka + 1)² (sphere) are one count of non-tiny singular
  values, and that a superdirective weight is a weight on a bar below the hiss. [HP]

## Wanted additions (for the phasor expert)

A manifold object (a(u) for any layout, drawn by a 3-D projection with beads and a target, plus its
Gram heat map); a singular-value bar strip linked to patterns; a rigid-cylinder (and sphere)
scattering field for a ring on a head; a Riemann-sphere plot of a complex ratio. Closest substitutes
today: `geo.ParametricCurve` (a 3-D projection computed in the script), `linalg.Matrix` as a heat
map, `ctx.field` for the Gram map, `geo.ParametricSurface` for the sphere.

## Round two: sphere_2d

### Round two: spherical and differential geometer, 2-D and ring arrays (SG)

Lens: the beam as a patch on the sphere of directions; planar arrays and the 2-D Fourier
transform; rings, Bessel functions and 360° steering; spherical arrays and spherical
harmonics; the head as a scattering sphere; curved arrays; solid angle. Only additions not
already in `map.md`. Ids `SG-`. Map ids cited where an idea builds on one.

All numbers below were computed with NumPy/SciPy for this file (c = 343 m/s, head radius
a = 8.75 cm, λ/2 spacing unless stated); flagged **(checked)**. Anything not computed is
flagged **(check)**. Headphone-relevant ideas carry **[HP]**.

## 0. Corrections and resolutions for the map

- **M16 "planar grids not exactly N (check)" is resolved, and the answer is a surprise.** A
  free-standing N×N grid at λ/2, broadside, delay-and-sum: D = 5.11 (2×2), 22.4 (4×4), 94.1
  (8×8), 216 (12×12), i.e. D/N_elements = 1.28, 1.40, 1.47, 1.50 → π/2. A flat array gets
  **more** than one unit of D per element; steered, the 8×8 falls to 81.0 at 30° and 40.7 at 60°
  (≈ (π/2)N cos θ₀). Line arrays at λ/2 stay exactly N (8.000). (checked) See SG-D1.
- **P53 "hex tolerates ~13% wider spacing"**: the grating-free spacing for any steering is
  λ/√3 = 0.577λ for a triangular (hex) lattice against λ/2 for a square one: **15.5% wider
  spacing, 13.4% fewer elements** for the same aperture. (checked)
- **M22 J₀ first zero "~0.38λ (check)"**: J₀(kd) = 0 at kd = 2.405, d = 0.383λ. (checked)
- **P110 "ILD 0 → ~15–20 dB"**: a rigid sphere with ears at ±90° gives at most about 11–13 dB
  (3–8 kHz), and **less at 90° than at 60°** (the bright spot, SG-P9). Real heads with pinnae
  and ears set back reach more (check against measured HRTFs before narrating 15–20).
- **D5 / M15 "D ≈ 41 253/(θ°φ°)"**: that constant is the flat-top cap. A uniform aperture's
  real constant is **32 400**, a Gaussian beam's **36 400** (SG-D8). (checked)
- **C36 spherical array**: an open (transparent) sphere goes deaf at Bessel zeros; the rigid
  sphere the map assumes does not. Say which (SG-D6).

---

## 1. Opening questions (SG-Q)

- SG-Q1 **Why is the best microphone for 3-D sound shaped like a football?** Thirty-two
  capsules on a 4.2 cm ball, one per face of a truncated icosahedron (the em32; face layout
  check). What does a ball know that a row cannot? [HP]
- SG-Q2 **Eight mics, one headband: in a row across the forehead, or in a ring round the
  head?** Predict which hears a voice better at 1 kHz. (Free field, delay-and-sum: ring
  D = 4.0; row broadside 1.3, endfire 2.2 from map M25. checked) [HP]
- SG-Q3 **Fill a shoebox with 64 mics, or lay the same 64 flat on its lid?** Which beams
  harder? (4×4×4 cube at λ/2: D = 27.8; 8×8 sheet: 94.1. checked)
- SG-Q4 **A flat array of 64 mics: can its directivity beat 64?** Everyone who has met
  "D ≤ N" predicts no. (94. checked)
- SG-Q5 **Bend a straight row of speakers into an arc: does the beam get narrower, wider, or
  stop caring about pitch?** (It stops caring: SG-C6.)
- SG-Q6 **A ring of mics round your head: is your head in the way, or is it helping?** (It
  helps: an open ring goes deaf at certain notes; a solid head fills them in. SG-D6.) [HP]
- SG-Q7 **A sound comes from exactly your right. Is your left ear in the deepest shadow?**
  (No: the far point of a sphere is a bright spot; the deepest shadow is about 30° either side
  of it. SG-P9.) [HP]
- SG-Q8 **A smart speaker's ring of mics can turn its beam to any compass point; why can it
  never tell the ceiling from the floor?** (A flat ring is mirror-symmetric in its own plane.)
  [HP]
- SG-Q9 **Every antenna book says D ≈ 41 253/(θ°·φ°). Why is it about 25% too generous for
  every real beam?** (SG-D8.)
- SG-Q10 **A lighthouse paints a stripe round the horizon, a searchlight a spot. What does a
  line paint on the sky, what does a ring paint, what does a ball paint?** (Band or cone;
  a fat ring of rings; a spot anywhere.)
- SG-Q11 **Can a flat array be silent in a single direction and nowhere near it?** A row's
  silences are whole cones; a flat grid's are lines; jiggle the grid and the lines break into
  single points, each with the sound's phase turning round it. (SG-D9.)
- SG-Q12 **How many directions can you tell apart by timing alone, and are they spread evenly
  over the sky?** (By straight-line ITD, exactly evenly: Archimedes on the head, SG-D10.) [HP]
- SG-Q13 **Your head is a ball 17.5 cm across. At what pitch does it start to have an
  opinion about direction, and what happens every 624 Hz after that?** (SG-D7.) [HP]

---

## 2. Destinations (SG-D)

- SG-D1 ★ **Archimedes is exact for a line and fails for a plane.** A line's pattern depends
  on one direction cosine u, and the hat box makes u uniform on the sphere, so Parseval gives
  D = N exactly at λ/2. A flat array's pattern lives on the disc (u, v), the sphere seen from
  far above (orthographic projection), and that map squashes the rim: dΩ = du dv/cos θ. The
  period cell of a λ/2 grid is a 2×2 square; a broadside beam spends its whole budget at the
  centre, where the squash is 1, and the corners of the square (21.5%) are not real
  directions at all. Result: D → (4π/(2·4))·N = (π/2)N broadside, falling as cos θ₀ when
  steered (the array looks smaller from the side). (checked: 94.1, 81.0, 40.7 for 8×8 at 0°,
  30°, 60°)
- SG-D2 **Directivity grows with outline, not with count.** The same 64 mics as a 4×4×4 cube
  give D = 27.8 broadside (45.5 along the diagonal), as an 8×8 sheet 94.1. At λ/2 the inner
  mics add no beam; a beam is made by how wide the array looks from the target, its projected
  area. (The cube's superdirective maximum a₀ᴴΓ⁻¹a₀ is 63: the extra layers are spent on
  options, front/back and nulls, not on width.) (checked)
- SG-D3 **Bend a line and D stays; bending only moves where the beam goes.** A dense ring of
  radius R steered in its plane has D ≈ 2kR = 2·(circumference)/λ, the straight wire's 2L/λ
  (kR = 2, 4, 8, 16, 32: D = 4.5, 8.4, 17.1, 33.4, 65.6). With λ/2 spacing round the rim that
  is D ≈ N again. The ring buys what the line cannot: its in-plane pattern J₀(2kR sin(Δφ/2))
  turns to any azimuth without fattening (steering is a rotation); it pays with high side
  rings (−7.9 dB, the first trough of J₀) and an up/down mirror. (checked) [HP]
- SG-D4 ★ **Beams come from flatness; coverage comes from curvature.** At high frequency
  a curved source sends to each direction mainly from the one patch that faces it, and the
  brightness there is λ × (radius of curvature of that patch) in 2-D, λ²R₁R₂ in 3-D
  (stationary phase; checked on an ellipse to within 6–8%). A flat patch has infinite radius:
  all its points face one way, and that is a beam. A circle has the same radius everywhere:
  even coverage over the angle it spans, whatever the pitch. A 60° arc of radius 1 m keeps a
  −6 dB width of 50–58° from 500 Hz to 16 kHz, where a straight 1 m line goes from 20° to 2°.
  Concave curvature focuses (the dish, the mirror). (checked)
- SG-D5 ★ **Every shape of array has a window, written in its own Fourier basis.** Line: the
  segment |u| ≤ 1 (map P37). Plane: the disc u² + v² ≤ 1 inside a lattice of copies. Ring:
  the circular harmonics e^{imφ} with |m| ≲ kR, because a plane wave puts J_m(kR) of itself on
  mode m and J_m dies fast past m ≈ kR. Sphere: the spherical harmonics with n ≲ ka, through
  j_n(ka) ≈ (ka)ⁿ/(2n+1)!!. The counts are the familiar ones (2L/λ; 4πA/λ²; 2kR + 1;
  (ka + 1)²) and superdirectivity is, in every shape, reaching for modes outside the window.
  (checked) [HP]
- SG-D6 ★ **A solid head is a free upgrade, not an obstacle.** An open ring or sphere of mics
  (in free air) hears mode n with strength j_n(ka) (sphere) or J_m(kR) (ring), and these
  have zeros: an open head-sized sphere's omni channel goes deaf at 1.96 kHz (j₀ zero),
  its dipole channel at 2.80 kHz; an open 9 cm ring's omni mode at 1.46 kHz. On a rigid
  sphere the strength is i/((ka)² h_n′(ka)), which never vanishes. Real spherical arrays are
  rigid for this reason; a headband sits on one. (checked) [HP]
- SG-D7 **624 Hz three times.** For a = 8.75 cm, ka = 1 at 624 Hz: it is where the head starts
  to cast a shadow (map D31), where the first-order mode (left/right/front/back) becomes
  cheap, and where first-order Ambisonics' sweet spot (kr ≈ 1) shrinks to the size of a head.
  Each further order switches on about 624 Hz higher (1.25, 1.87, 2.50 kHz). One number, the
  head's size in wavelengths, runs all three. (checked) [HP]
- SG-D8 **The sky has 41 253 square degrees, but a real beam only gets 32 400 of them.** The
  rule D ≈ 41 253/(θ°φ°) treats the beam as a flat-topped patch. A Gaussian beam's constant is
  36 400; a uniform aperture's is 32 400 (= 4π(0.886·57.3)²), because its beam has a soft
  shoulder and side lobes. Worked: 8×8 at λ/2, half-power 12.8°: the flat-top rule says 126,
  the 32 400 rule 99, the true value 94. (checked)
- SG-D9 (Feel) **Silences have a shape that depends on dimension.** A line's silences are
  cones (map W5); a square grid's are lines crossing in the (u, v) disc; a generic flat array's
  are single points, each a whirl round which the phase turns once (a vortex). On the closed
  sphere of directions the whirls come in opposite pairs, total turning zero. (checked:
  random 10-mic 3-D array, 4 of each sign; a jittered 4×4 breaks its null lines into isolated
  whirls)
- SG-D10 **The ears draw the sky in their own spherical coordinates, and Archimedes makes them
  fair.** Put the sphere's pole through the two ears: ITD depends only on the latitude about
  that pole (cones of confusion are latitude circles, map D32). With the straight-line model
  ITD = (2a/c) sin(lateral angle), the hat box makes ITD uniformly distributed over all
  directions: every microsecond covers the same area of sky. 0.51 ms / 10 µs ≈ 51 equal
  bands. (Woodworth's wrap-round model bunches them toward the middle.) (checked) [HP]

---

## 3. Central pictures (SG-P)

Each: **fills / moves / proves**.

- SG-P1 ★ **The squashed sky (globe onto disc).** *Fills*: a glowing hemisphere of directions
  over a flat 8×8 array, an equal-area latitude mesh on it, the disc (u, v) below, a D
  counter. *Moves*: the hemisphere lowers straight down onto the disc; the mesh's equal tiles
  crowd into thin crescents at the rim; the beam is a fixed round blob on the disc; steering
  slides the blob toward the rim, and lifted back to the globe it stretches into an ellipse,
  then a smear at the horizon; the counter reads 94 → 81 → 41. *Proves* SG-D1: the array
  sees the sky orthographically; D counts it by area; their mismatch is cos θ₀.
- SG-P2 ★ **The prism disc: a planar pattern in domain colouring.** *Fills*: the visible disc
  with AF(u, v) in prism hue (phase) and brightness (|AF|), the periodic copies outside it in
  dim glow (a square lattice of copies for a square grid, a hexagonal one for hex). *Moves*:
  frequency grows the disc relative to the lattice; a copy's bright centre crosses the rim
  (a grating lobe enters) sooner for the square than for the hex lattice; steering slides
  the lattice; for a uniform square grid the zeros are straight dark lines crossing; a slider
  jitters the weights by 5% and each crossing snaps into colour pinwheels. *Proves* 2-D
  grating lobes as lattice points entering a disc (SG-M2), hex's 15.5% margin, and SG-D9.
  Ties to the `prism_primes` look directly: this is domain colouring with a physical meaning.
- SG-P3 **Cube to lid.** *Fills*: 64 beads in a 4×4×4 cube, its 3-D pattern balloon above
  (map P62's glass ghost sphere kept), D counter. *Moves*: the beads flow, layer by layer,
  out of the box into one 8×8 sheet; the balloon's finger lengthens and thins; D 27.8 →
  94.1. Reverse with the target along the diagonal (45.5). *Proves* SG-D2: projected
  outline, not count, buys the beam.
- SG-P4 ★ **Bending the line (curvature dial).** *Fills*: a row of 32 beads with its field and
  polar curve, a curvature dial, a frequency dial, a D counter. *Moves*: curvature 0 → arc →
  half ring → full ring; the broadside pancake swings into a fan, then the ring's 360° pattern;
  D stays near 2L/λ throughout; then at a fixed 60° arc the frequency sweeps 500 Hz → 16 kHz
  and the coverage holds while a ghost of the straight line beside it narrows 10×. *Proves*
  SG-D3 and SG-D4: bending redistributes the beam without changing its budget, and curvature
  makes coverage independent of pitch.
- SG-P5 **The Gauss-map painter.** *Fills*: a curved source outline (an ellipse arc) with its
  outward normals as needles; the sky as a circle round it. *Moves*: each needle flies out to
  the point of the sky it faces and drops a grain of light; grains pile into a brightness
  ring whose height follows the radius of curvature; flatten a segment of the curve and its
  needles become parallel and pile into one spike: a beam; a frequency dial blurs the pile by
  λ/size. *Proves* SG-D4 (I ≈ λR) with no integral on screen until the voice asks for it.
- SG-P6 ★ **The ring's phase cosine (Jacobi–Anger seen).** *Fills*: a ring of 8 mic beads,
  each with a phase clock (map P26's clocks bent into a circle); a plane wave crossing.
  *Moves*: the clock hands, read round the ring, rise and fall as a cosine of position
  (phase = kR cos(φ − φ_s)); the ring unrolls into one period of e^{ikR cos φ}; its Fourier
  bars rise beneath, heights J_m(kR); frequency up: more bars light, roughly m ≲ kR
  (at 1 kHz, R = 9 cm: 0.43, 0.57, 0.27, 0.08, 0.02 for m = 0…4); the wave turns: the bars'
  phases rotate, heights stay. *Proves* the ring's window (SG-D5) and gives the Bessel
  function its definition: "the m-th Fourier coefficient of the ring's phase cosine".
- SG-P7 **The ring lighthouse.** *Fills*: top view, a head outline with an 8-bead headband
  ring, the in-plane pattern (J₀ with its fat side rings), a width readout. *Moves*: the
  weights rotate round the ring like a lit stripe; the beam turns a full 360° with constant
  width (a line beside it fattens and folds at endfire); then the camera tilts down to the
  side: the balloon is a mirror image above and below the band; a talker above and one below
  light identically. *Proves* steering on a ring is rotation (circulant weights), the
  sidelobe price (−7.9 dB), the up/down mirror (SG-Q8). [HP]
- SG-P8 ★ **Open sphere against solid head.** *Fills*: two head-sized spheres side by side, a
  wireframe one (mics in free air) and a solid one (mics on a rigid ball), each with five
  lanterns for orders 0–4 (map P95's lanterns), brightness = mode strength. *Moves*: a chirp
  100 Hz → 8 kHz: on both, lanterns light in turn near ka = n (every 624 Hz); on the
  wireframe the omni lantern blacks out at 1.96 kHz and the dipole at 2.80 kHz, then relight;
  on the solid head nothing blacks out. *Proves* SG-D6 and SG-D7. [HP]
- SG-P9 **The bright spot behind the head.** *Fills*: top view of a rigid sphere in a plane
  wave from the right, the field glowing round it, the surface pressure drawn as a ring of
  light on the sphere, an ILD meter. *Moves*: creeping waves slide round the top and bottom
  of the ball and meet at the far point in step: it lights up (3 kHz: +1.2 dB there, −6.0 dB
  30° away); the source then moves from the front to the side, and the ILD meter rises to
  about 11 dB near 60° and falls to 4 dB at 90° (3 kHz). *Proves* the head's level cue is
  not monotone, and why: two paths of equal length meet at the antipode (the acoustic Arago
  spot). (checked; real ears sit behind the 90° line, which softens it: check) [HP]
- SG-P10 ★ **The tiled sky.** *Fills*: a sphere of directions round a head, tiled with beam
  patches, a tile counter, a frequency dial. *Moves*: as f rises the tiles divide like cells:
  1 → 4 → 9 → 16 → 25, one division per 624 Hz for a head-sized array; each tile is the
  equivalent cap of the best order-n beam (n = 1: cap 60°, null at 109.5°; n = 4: cap 23°,
  null at 43.9°); a talker's tile lights. At n = 4 the 32 faces of a football appear under
  the 25 tiles: one mic per tile and some spare. *Proves* "D counts patches" on the sphere,
  (n + 1)² as the number of mics needed, and frequency as the thing that buys tiles. [HP]
- SG-P11 **The fair globe of the ears.** *Fills*: a globe with its pole through the ears,
  latitude bands of equal ITD step (10 µs), the hat-box cylinder faint round it. *Moves*: the
  bands are projected sideways onto the cylinder and are seen to be equal heights, hence equal
  areas (P63 with the axis turned to the ears); a source slides round one band, the ITD clock
  frozen (cone of confusion); then Woodworth's wrap-round bends the bands so they bunch at the
  equator. *Proves* SG-D10. [HP]
- SG-P12 **The headband's wavefront sag.** *Fills*: a 15 cm headband line, a talker at a
  distance dial, the spherical wavefront touching three beads, an arrival-time parabola,
  phase readouts at 2 and 8 kHz. *Moves*: the talker walks from 0.5 m to 2 m; the sag
  shrinks 5.6 → 2.8 → 1.4 mm (16, 8, 4 µs); at 8 kHz that is 47°, 24°, 12° of phase, at 2 kHz
  12°, 6°, 3°; the three-bead second difference reads L²/(4r). *Proves* that a headband can
  hear distance (focus) only in the treble, and at 1 m must focus there. (checked) [HP]
- SG-P13 **The beam's footprint in three dimensions of array.** *Fills*: three globes, a line,
  a sheet, a ball under each. *Moves*: the frequency rises together; the line's footprint is a
  band (or near endfire a cap) thinning in one direction only, area ∝ λ/L; the sheet's a spot
  thinning in two, area ∝ (λ/L)²; the ball's a spot that can sit anywhere. *Proves* SG-W1: a
  line squeezes the sky once, a plane twice, and only the ball does it in every direction.

---

## 4. Ways of seeing (SG-W)

- SG-W1 **D as a footprint on the sphere, by the dimension of the array**: line → band, area
  2π·(λ/L), D ≈ 2L/λ; plane → spot, area ∝ (λ/L)², D ≈ 4πA/λ² with a baffle, 2πA/λ² free-standing; sphere →
  a spot in any direction, D ≤ (ka + 1)². Directivity grows like size to the power of the
  number of directions the array is long in.
- SG-W2 **The window in three shapes** (SG-D5): a segment, a disc, a ladder of modes.
  "Outside the window" means, respectively, |u| > 1, the lattice copies past the rim, m > kR,
  n > ka. One sentence covers all: the array can make any pattern; the air only carries the
  part inside.
- SG-W3 **The Bessel function as a Fourier coefficient**: J_m(z) = (1/2π)∫e^{i(z cos φ − mφ)}dφ,
  the share of mode m in a ring's view of a plane wave. And, the same line read aloud, FM
  synthesis: a tone whose phase wobbles as β cos φ has sidebands J_m(β) (SG-X3).
- SG-W4 **Steering is the array's symmetry**: line → a shift in u (shape changes: 1/cos θ₀);
  plane → a slide in the disc (spot stretches); ring → a rotation (exact for 360°/N steps,
  circulant weights; at 2 kHz D 7.27 on a mic vs 7.36 between mics, at 8 kHz 6.83 vs 8.67
  once it aliases: checked); sphere → any rotation, shape unchanged. The more symmetric the
  array, the less steering costs.
- SG-W5 **Curvature is built-in delay**: an arc of chord L and radius R is a straight line
  with a quadratic delay of sag L²/(8R); a convex arc is the near-field focus (map P24) run
  backwards, a concave arc is the focus. Bending a line is steering each piece of it
  separately.
- SG-W6 **The head is a rigid-sphere array with two capsules**; a headband is the same
  sphere with eight. Every number for spherical arrays (orders, ka, mode strength) is a
  number about the person's own head.
- SG-W7 **Nulls as topological defects**: cones (1-D), crossing lines (separable 2-D),
  vortices (generic 2-D and on the sphere, signed ±1, summing to 0 on the closed sphere).
- SG-W8 **Two maps of the same sky**: the orthographic disc (how a flat array sees it) and
  Lambert's equal-area cylinder (how D counts it; Archimedes' hat box is exactly Lambert's
  1772 cylindrical equal-area map). The line array sees the cylinder's axis directly, so its
  two maps agree; the flat array does not.

---

## 5. The math (SG-M)

Each with the picture that earns it.

- SG-M1 **Orthographic Jacobian** (SG-P1): u = sin θ cos φ, v = sin θ sin φ ⇒ dΩ =
  du dv/cos θ, cos θ = √(1 − u² − v²). Parseval on the period cell (area (λ/d)² = 4 at λ/2):
  ∬|AF|² du dv = 4N. A broadside beam's energy sits at cos θ ≈ 1, counted on both faces:
  D ≈ 4πN²/(2·4N) = (π/2)N; steered, ×cos θ₀. Worked: 8×8: 100 predicted, 94.1 true; 30°: 81.0;
  60°: 40.7. Baffled one-sided: πN = 4πA/λ² with A = N(λ/2)² (Kraus' aperture gain, map M17).
  (checked)
- SG-M2 **The 2-D array factor is a 2-D DTFT**; a square grid's separates, AF = AF_x(u)AF_y(v)
  (pattern multiplication, map P48); copies sit on the reciprocal lattice, spacing λ/d.
  Grating-free for any steering: square d ≤ λ/2; triangular d ≤ λ/√3 = 0.577λ. Area per
  element 0.25λ² vs 0.289λ²: 13.4% fewer elements. An N×N DFT (Butler) beam set at λ/2 tiles
  the 2×2 square; only those inside the disc are real: 47 of 64 for 8×8, 795 of 1024 for 32×32,
  → π/4. (checked)
- SG-M3 **Jacobi–Anger and the ring** (SG-P6): e^{iz cos φ} = Σ i^m J_m(z)e^{imφ} (checked to
  10⁻¹⁵ at z = 3.3). Delay-and-sum on a continuous ring, in-plane: AF = J₀(2kR sin(Δφ/2)),
  from cos(φ − φₙ) − cos(φ₀ − φₙ) = −2 sin(Δφ/2) sin(…) (checked against N = 32 to 10⁻¹⁵).
  First null 2kR sin(Δφ/2) = 2.405; first side ring J₀ = −0.403, −7.9 dB. Worked, R = 9 cm:
  kR = 0.82, 1.65, 3.30, 6.59 at 0.5, 1, 2, 4 kHz; first null none, ±94°, ±43°, ±21°. (checked)
- SG-M4 **Ring phase modes**: rotational symmetry makes every ring matrix circulant, so the
  DFT diagonalises it (map X10); in a 2-D diffuse field the noise eigenvalues are exactly
  N·Σ_q J_{m+qN}(kR)², in ± twins (8 mics, 9 cm, 500 Hz: 5.61, 1.14 ×2, 0.052 ×2, 0.001 ×2, …).
  Modes up to |m| ≤ (N − 1)/2 need N ≥ 2kR + 1: 8 mics at 9 cm are clean to ~2.1 kHz.
  Open ring deaf where J_m(kR) = 0 (omni mode, 9 cm: 1.46 kHz). Free-field D for that ring
  (delay-and-sum): 1.71, 4.02, 7.27, 7.43 at 0.5, 1, 2, 4 kHz. (checked) [HP]
- SG-M5 **Spherical expansion** (SG-P8): e^{ik·r} = Σ(2n + 1)iⁿ j_n(kr) P_n(cos γ); order n has
  2n + 1 shapes, (n + 1)² in all (map P94); j_n(x) ≈ xⁿ/(2n + 1)!! for x < n (j_n(n/2):
  0.16, 0.062, 0.028, 0.014 for n = 1…4). Rigid sphere: the bracket j_n − j_n′h_n/h_n′
  collapses by the Wronskian to i/(x²h_n′(x)), never zero. Worked, em32-sized (a = 4.2 cm), mode
  strength of orders 1–4 below the omni: 1 kHz 7, 22, 41, 62 dB; 2 kHz 1, 7, 20, 35 dB; 4 kHz
  all within ~8 dB; 200 Hz 22, 52, 84, 119 dB. "Order n arrives at ka ≈ n, and each order below
  that costs about 20 dB more." Rule-of-thumb aliasing kR = n: 5.2 kHz for order 4. (checked) [HP]
- SG-M6 **Best order-n beam** (SG-P10): Σ_{l≤n}(2l + 1)P_l(cos γ) gives D = (n + 1)² (1, 4, 9,
  16, 25: checked), first null 109.5°, 73.1°, 54.9°, 43.9° for n = 1…4 (n = 1 is the
  hypercardioid, map M18), equivalent cap cos α = 1 − 2/(n + 1)² (n = 4: 23.1°). (checked)
- SG-M7 **Sky constants** (SG-D8): 4π sr = 41 252.96 deg²; Gaussian beam 36 407; uniform
  aperture 4π(0.8859·57.30)² = 32 376. (checked)
- SG-M8 **Stationary phase on a curve** (SG-P5): far field from a curved source,
  |∫e^{ik û·r(s)}ds|² ≈ λR(φ), R the radius of curvature where the normal is û; the
  integral near that point is the Fresnel integral ∫e^{iks²/2R}ds = √(λR)e^{iπ/4} (checked
  numerically: 0.702 vs 0.707). On an ellipse 60λ × 30λ: I/(λR) = 1.08, 1.03, 0.94, 0.94 at
  0°, 20°, 40°, 60° (edge ripple). 3-D: λ²R₁R₂ = λ²/K, K the Gaussian curvature (standard;
  not computed). (checked in 2-D)
- SG-M9 **Wavefront sag and range** (SG-P12): extra path at x is ≈ x²/(2r); sag over a line L
  is L²/(8r); second difference across three mics L²/(4r). Headband L = 15 cm: 2.8 mm at
  1 m = 8.2 µs = 24° at 8 kHz, 6° at 2 kHz. (checked) [HP]
- SG-M10 **Ambisonic sweet spot** (run backwards, SG-E2): order n reproduces a plane wave
  within kr ≲ n: order 1 at 1 kHz, 5.5 cm; covers a head (8.75 cm) up to 624·n Hz; a head at
  4 kHz needs order 7 (64 channels), at 8 kHz order 13 (196). (checked arithmetic; rule
  standard)
- SG-M11 **Vortex count** (SG-D9): for a smooth complex pattern on the closed sphere the
  windings of its zeros sum to 0 (checked once: 4 + 4 −, random 10-mic array). A plane wave
  sum has no reason to vanish on a curve unless the array is separable or a line.
- SG-M12 **Rigid-sphere surface pressure** (SG-P9): p(γ) = Σ(2n + 1)iⁿ [i/(x²h_n′(x))] P_n(−cos γ),
  γ from the source direction. Worked, a = 8.75 cm, ears at ±90°: ILD at azimuth 30°, 45°, 60°,
  90°: 1 kHz 4.9, 5.3, 4.3, 2.8 dB; 3 kHz 6.1, 7.4, 11.2, 4.2; 8 kHz 7.9, 11.0, 12.9, 6.1.
  Far-point level at 1 / 3 / 8 kHz: +0.9, +1.2, −0.2 dB, against −0.8, −6.0, −7.1 dB 30° from it.
  Facing point +3.7 to +5.9 dB (pressure doubling at high f). (checked)

---

## 6. Cases (SG-C)

- SG-C1 **8×8 at λ/2, free-standing**: D 94.1 (> 64); half-power 12.8°; flat-top rule 126,
  32 400 rule 99; DFT beams 47 of 64 visible; steered 30°/60°: 81.0/40.7. (checked)
- SG-C2 **64 mics as a cube vs a sheet**: 27.8 (broadside), 45.5 (diagonal), max 63 (cube)
  against 94.1 (sheet). (checked)
- SG-C3 **Headband ring, 8 mics, R = 9 cm, free field**: D 1.7, 4.0, 7.3, 7.4 at 0.5, 1, 2,
  4 kHz; first null ±94° at 1 kHz, ±43° at 2 kHz; chord spacing 6.9 cm (λ/2 at 2.5 kHz),
  phase modes clean to ~2.1 kHz; up/down mirror. With the head inside, the numbers change
  (rigid-sphere scattering): compute with SG-M12 before quoting. (checked free field) [HP]
- SG-C4 **em32-like ball** (32 capsules, a = 4.2 cm, rigid): order 4, D up to 25 (14 dB);
  orders arrive at 1.3, 2.6, 3.9, 5.2 kHz (ka = n); aliasing ~5.2 kHz by kR = n (vendors
  quote higher: check); low-frequency noise per SG-M5. [HP]
- SG-C5 **Open head-sized sphere** (a = 8.75 cm, mics in free air): omni deaf at 1.96 and
  3.92 kHz, dipole at 2.80 kHz, quadrupole at 3.60 kHz. em32-sized open: omni deaf 4.08 kHz.
  (checked)
- SG-C6 **60° arc, R = 1 m, uniform drive**: −6 dB width 50, 54, 52, 56, 56, 58° at 0.5, 1, 2,
  4, 8, 16 kHz; tapered to zero at the ends: 69° at 500 Hz, then 37–40° from 1 to 16 kHz.
  Against a straight 1 m line: 20° at 1 kHz, 2° at 10 kHz (map M7). (checked) The concert
  J-array and the constant-beamwidth transducer (Keele; check) are this case.
- SG-C7 **Hex vs square, same aperture**: 13.4% fewer elements, grating-free to λ/√3 (any
  steer). An 8 kHz planar array: square 2.14 cm, hex 2.48 cm. (checked)
- SG-C8 **The sphere head's ILD** (SG-M12): not monotone in azimuth, maximum near 40–80°
  depending on frequency (1 kHz: 41°, 3 kHz: 66°, 8 kHz: 80°). (checked; sphere only) [HP]
- SG-C9 **Smart-speaker ring** (6–8 mics a few cm across; check a real model's size): through
  much of the speech band kR < 1 (R = 3.5 cm: kR = 1 at 1.56 kHz), so it lives on modes 0 and 1 (a steerable first-order pattern,
  D ≤ 4 in the plane's best case); its "360°" is a rotating cardioid, not a beam.
- SG-C10 **The listener's own head as a two-capsule rigid sphere** (SG-W6): orders 0 and 1
  only, left/right but not front/back, from the capsules' placement on the axis. [HP]

---

## 7. Connections (SG-X)

- SG-X1 **Cartography**: Archimedes' hat box is Lambert's cylindrical equal-area projection
  (1772); the (u, v) disc is the orthographic projection (the Moon as we see it, rim
  foreshortened). Which map a device "sees" decides its D.
- SG-X2 **Spherical harmonics elsewhere**: the CMB power spectrum (multipole ℓ ↔ angular
  scale ≈ 180°/ℓ), hydrogen orbitals (s, p, d: 1, 3, 5), Earth's gravity field, Ambisonics
  (Gerzon, 1970s; check). The odd numbers 1, 3, 5 of map P94 are the shapes per order in all
  of them.
- SG-X3 **Bessel functions elsewhere**: the drumhead's modes (Bessel's equation is an ODE the
  viewer could have met: x²y″ + xy′ + (x² − m²)y = 0); FM synthesis (Chowning; sidebands
  J_m(β) are Jacobi–Anger, so a ring hearing a plane wave *is* an FM tone in space with
  modulation index kR); the piston's J₁ (map M29) and J₀ diffuse coherence (map M22).
- SG-X4 **Hexagonal sampling**: optimal for a disc-limited 2-D signal (Petersen–Middleton
  1962; check); retina mosaics, compound eyes, honeycombs, graphene's Brillouin zone.
- SG-X5 **Points on a sphere**: Thomson's problem, spherical t-designs, the Fibonacci
  (sunflower) sphere, geodesic domes, C₆₀ and the football: how to place mics on a ball evenly
  has no regular answer beyond 20 points.
- SG-X6 **The Arago (Poisson) spot**: the bright point behind an opaque disc in optics is the
  bright spot behind a head in acoustics; also the glint radar sees from the far side of a
  sphere, creeping waves.
- SG-X7 **Phase singularities**: optical vortices and wave dislocations (Nye & Berry 1974);
  amphidromic points in the oceans, places with no tide round which the tide rotates once a
  cycle: the same object as a planar array's point null.
- SG-X8 **Geometric optics and curvature**: a flat mirror makes one blinding glint, a ball
  bearing reflects the whole room dimly; brightness ∝ radius of curvature; caustics. Concert
  J-arrays and curved monitor arrays are the acoustical case.
- SG-X9 **Radio astronomy's naming trap**: astronomers call direction cosines (l, m) and
  baseline coordinates (u, v); this file's (u, v) are their (l, m). Say so if both appear.
- SG-X10 **Gauss and differential geometry**: the Gauss map (normals onto the sphere), the
  Gaussian curvature K = 1/(R₁R₂) as the area-stretch of that map; stationary phase as the
  physics of it.

---

## 8. Things to hear (SG-H)

- SG-H1 **The deaf note of an open sphere**: a chirp through the omni channel of a simulated
  open head-sized sphere: a hole at 1.96 kHz (and 3.92); the same through a rigid sphere:
  smooth. (Simulate from SG-M5; a script-written WAV.) [HP]
- SG-H2 **Hear the Bessel functions (FM)**: a carrier whose phase wobbles as β cos(ω_m t),
  β = kR swept 0 → 7: sidebands bloom one by one; the bars of SG-P6 are those sidebands.
- SG-H3 **Ambisonic order ladder**: a voice circling the listener, rendered binaurally at
  orders 1, 3, 7: blurry → sharp; at order 1 the treble smears first (sweet spot smaller than
  the head above ~620 Hz). Needs an HRTF set (wanted addition). [HP]
- SG-H4 **Arc against line**: pink noise from a straight 1 m line and from a 60° arc, a walker
  crossing ±40°: the line's colour changes with angle (treble leaves first), the arc's barely
  does.
- SG-H5 **The bright spot by ear**: a 3 kHz tone, the source moving round from front to
  exactly right, heard at the far ear of a sphere head: it gets quieter, then louder again in
  the last 30°. (Sphere model only; tell the viewer.) [HP]
- SG-H6 **The ring lighthouse round you**: eight talkers on a circle, a ring beam sweeping
  them at constant width; then a talker above and one below the band passed through at equal
  strength (the up/down mirror). [HP]
- SG-H7 **Orders on a café**: one talker through order 0, 1, 2, 3, 4 beams of a rigid ball
  (DI 0, 6, 9.5, 12, 14 dB); then the same at 300 Hz, where orders 2–4 bring up hiss instead.
  [HP]

---

## 9. Transitions (SG-T)

- SG-T1 **Globe lowers onto the disc** (orthographic), and lifts back (SG-P1); the line
  version: the globe slides into its hat-box cylinder (map P63). Two maps of one sky.
- SG-T2 **Straight → arc → ring → headband → sphere**: the curvature dial bends the row into a
  ring (SG-P4); the ring settles round a head (SG-P7); the ring sweeps through latitudes and
  leaves a ball of mics behind (SG-P8). One continuous object.
- SG-T3 **Segment grows a second axis**: the 1-D window [−1, 1] with its row of copies (map
  P37) gains a v axis; the segment fattens into the disc and the row into a lattice (SG-P2).
- SG-T4 **The ring unrolls**: the clocks round the ring unroll into one period of a curve,
  its Fourier bars rise (Bessel); the bars wrap into lanterns on a sphere (SG-P6 → SG-P8).
- SG-T5 **The wireframe fills in**: the open sphere becomes a solid head; its black-out notes
  heal (SG-P8), and the solid ball becomes the viewer's head in the plane wave (map P110).
- SG-T6 **Zoom into a null**: the disc's colours spin into a pinwheel at the zero; pull out
  onto the whole sphere to find its opposite twin (SG-D9).
- SG-T7 **Normals fly to the sky**: the Gauss-map needles leave the curve and pile into the
  polar curve (SG-P5 → map P4's polar plot).
- SG-T8 **The cube unpacks onto its lid** (SG-P3), the sheet then tilts up to become the
  vertical 8×8 that SG-P1 sits over.

---

## 10. Endings (SG-E)

- SG-E1 **The tiled sky round a head**: the person's own head with a headband ring, the sky
  tiled with beam patches that divide every 624 Hz; one tile lights on the voice: "how many
  directions a device can keep apart is how many tiles fit, and pitch buys the tiles." [HP]
- SG-E2 **Run backwards: a sphere that speaks.** A ring of loudspeakers round the viewer's
  head rebuilds one voice from one direction (Ambisonics, reciprocity on the sphere, map
  P82); the sweet-spot bubble shrinks with pitch to head size at 624 Hz per order. What a
  sphere of mics can hear, a sphere of speakers can say, through the same window. [HP]
- SG-E3 **Three windows in a ledger**: a segment (line), a disc with its lattice (plane), a
  ladder of Bessel modes (ring, sphere), each lit inside and dark outside, with D = N, (π/2)N,
  2kR, (n + 1)² beside them: "the beam lives inside the window; the bill comes from outside."
- SG-E4 **The football and the head**: the 32-capsule ball turning in the prism look, 25 tiles
  glowing; it shrinks and becomes a head with two capsules (two ears): "your head is a
  spherical array with two microphones; everything in this video is how to add more." [HP]
- SG-E5 **Flat makes beams, curved makes coverage**: a flat mirror's single glint, a ball
  bearing's dim whole room, a straight line's beam, a curved concert array's fan, one
  formula, I ≈ λR.
- SG-E6 **The amphidromic coda**: a tide map with its whirling points of no tide; zoom down to
  the prism disc of a flat array, its null pinwheels turning the same way: silence as a place
  the wave turns round.

---

## 11. Crossings (SG-K)

- SG-K1 **SG-P1's orthographic disc on map P63 (Archimedes' hat box) and K2 (darts).** The
  same pattern-painted sphere unrolled two ways side by side: onto the cylinder (equal area:
  uniform darts land uniformly, the line array's D = N exact) and onto the disc (darts crowd
  at the rim). *Shows* the line array lives on the first map, the flat array on the second.
  *Proves* D = N for a line and D = (π/2)N cos θ₀ for a sheet from the one fact "which map the
  array's Fourier transform is drawn on, and which map D counts on". (checked numbers SG-M1)
- SG-K2 **SG-P6's ring Fourier bars on map P102 (the eigenvalue cliff) and P103
  (eigen-patterns).** For a ring the noise matrix is circulant, its eigenvectors are the
  circular harmonics e^{imφ}, and its eigenvalues are N·J_m(kR)² (plus aliases), in twins.
  *Shows* the cliff of P102 as a Bessel staircase: at 500 Hz, R = 9 cm, 5.61 | 1.14 1.14 |
  0.052 0.052 | 0.001 …; the eigen-patterns are omni, a pair of figure-8s, a pair of
  four-leaf clovers. *Proves* the differential mics of P103 reappear on a ring as circular
  harmonics, and the ring's superdirectivity costs 1/J_m(kR)², the same bill. (checked) [HP]
- SG-K3 **SG-P8 (open vs solid sphere) on map P110 (head in a plane wave) and D31 (duplex).**
  The scattering that makes the head's shadow is the same scattering that keeps the
  rigid-sphere modes from going deaf. *Shows* the head's ILD map and the rigid lanterns
  lighting at 624 Hz steps in one frame. *Proves* SG-D7: the shadow onset (ka = 1), the first
  cheap order, and FOA's head-sized sweet spot are one number; a headband should treat the
  head as part of the array, not as an obstacle. [HP]
- SG-K4 **SG-P5's Gauss-map painter on map P24 (the Cornu spiral) and P84 (the dish).** Near
  the patch that faces a direction, the chain of arrows from the curve is a Cornu spiral
  whose chord between the eyes is √(λR): its square is the brightness λR. *Shows* the eye of
  the spiral sliding along the curve as the direction turns, its chord growing on flat parts
  and shrinking on tight bends; a concave curve (the dish) makes the eyes meet: a focus.
  *Proves* SG-D4 from the arrow picture the video already owns. (checked: 0.702 vs 0.707)
- SG-K5 **SG-H2 (FM sidebands) on map P46 (the ψ-strip) and H9 (the Dirichlet buzz).** The
  musician's "play the pattern as a sound" extended to the ring: its mode spectrum is an FM
  tone of index kR. *Proves* the ring's window (m ≲ kR) is Carson's rule for FM bandwidth
  (about 2(β + 1) sidebands, check the exact form), heard.

---

## Bridges these need (introduce, then use)

- **Solid angle and the sphere of directions**: a patch's area on the unit sphere, 4π for all
  (a phrase plus the globe; map lists it).
- **Direction cosines (u, v)**: "look straight down on the sky": one sentence and SG-T1.
- **Bessel J_m**: defined only as the m-th Fourier coefficient of e^{iz cos φ} (SG-P6), from
  the viewer's Fourier series. No Bessel ODE needed; mention it as a callback if at all.
- **Spherical harmonics**: "Fourier on the circle, then on the sphere": on a circle each
  order has 2 shapes (cos, sin), on the sphere 2n + 1; show orders 0–2 as lanterns before
  any count. j_n gets the same treatment as J_m ("how much of order n a plane wave puts on a
  ball of radius a"). Rigid-sphere formula stays off screen; its one fact (never zero) is said.
- **Curvature**: radius of the circle that fits a curve best at a point; ten seconds with the
  osculating circle rolling along the ellipse.
- **Vortex / winding**: the domain-colouring pinwheel the prism look already shows; "walk round
  it and the colour goes round once".

## Wanted additions (for phasor)

- A planar-array pattern on the (u, v) disc as a complex `ctx.field` (domain colouring +
  copies outside, lattice choice), with D in semantics.
- Ring pattern J₀ / phase-mode bars, and curved-line arrays (arbitrary element positions and
  normals) in `ac.Directivity` / `ac.PhasedArray`.
- Rigid-sphere scattering (field and surface pressure; map lacks #9) and spherical-harmonic
  lanterns with mode strength (open / rigid).
- Orthographic-projection morph (hemisphere → disc) on a `geo` surface.
- Binaural HRTF rendering (map lacks #10) for SG-H3, SG-H6.

## For the headphones, in short [HP]

A ring round the head beats a row across it in free field (D 4.0 against 1.3–2.2 at 1 kHz
with 8 mics), steers 360° without fattening, but mirrors up and down and has −8 dB side rings.
The head is not in the way: it is a rigid baffle that keeps every order alive (no deaf notes)
and adds its own shadow; treat headband + head as one rigid-sphere array and design in its
modes, which switch on every ~624 Hz (order 1 at 624 Hz, order 2 at 1.25 kHz …). At 1 m a
talker's wavefront sags 2.8 mm across 15 cm: focus, don't steer, above ~4 kHz. Sphere-model
ILD peaks near 60°, not 90°, so a binaural beamformer that keeps cues must keep that shape.

## Round two: time_wideband

### Round two: time, pulses and wideband (sub-lens of the musician)

Lens: look at directivity in the time domain and across a band, not at one frequency. The
map has the seeds (P75 tapes, P76 click fan, P45 beam map, P80 sound prism, D12, M11, M40,
K7, K16, H7, H8, H15, H16). It does not have: the angle × time image, the broadband pattern
(what a click's "beam" is), the fill-time rule for when phase steering is enough, beams that
don't change width with frequency, finding a direction from time (cross-correlation, the
Jeffress delay line, precedence), moving and tracking beams, fractional delays, the
frequency-bin bridge to real devices, and the off-axis click of a piston (which derives the
"round sinc" M29 only states). Everything below is new to the map.

Conventions as in the map (c = 343 m/s, u = sin θ from broadside, the 1 kHz **demo array**
N = 8, d = 17.15 cm; the **headband** N = 8, d = 2.14 cm). "(checked)" = recomputed with
NumPy for this file (scripts in the scratchpad; the numbers are repeated here). Listening
demos I doubt are marked **(doubt)**. **[HP]** = useful for the headphones.

**One fact under everything (checked).** For any line array with weights that do not change
with frequency, element n hears a plane wave from direction u with delay x_n·u/c, so

H(u, f) = Σ w_n e^{−i2π f x_n u / c},  which depends on f and u only through the product f·u.

This holds for any positions, regular or not. It is D9 ("angle and frequency are one
variable") made exact for every array, and most of this lens unfolds from it.

---

## 1. Opening questions (TW-Q)

- TW-Q1 A click contains every pitch, and every pitch has its own beam width. So what is the
  beam of a click? Predict: the widest beam, the narrowest beam, or the average? (Answer:
  a narrow pin standing on a flat plateau at exactly 1/N of the power, with no nulls and no
  sidelobes; TW-P3.)
- TW-Q2 Where do the silences go when the music is a drum hit? Every polar plot so far had
  perfect nulls. Walk round the array while it plays a snare: is there anywhere it vanishes?
  (No. The nulls belong to one frequency; a click fills them in.)
- TW-Q3 A voice reaches your headband beam from the side. Is it quieter or duller? (Duller:
  a delay-and-sum beam rejects a side talker's consonants and lets their vowels through. At
  90° the headband passes everything below ~890 Hz, checked; TW-C1.) [HP]
- TW-Q4 You aim a row of speakers at a friend 30° off with phase knobs set at 1 kHz. Do they
  hear all of your voice? (No: 500 Hz goes to 90°, 2 kHz to 14.5°, 4 kHz to 7.2°, checked.
  The friend hears a band; the rest of your voice lands elsewhere.)
- TW-Q5 How long does a sound take to cross your headphones (about half a millisecond, end
  to end), and why does that one number decide whether a beamformer can use phase knobs or
  needs real delays? (The fill-time rule, TW-M3.) [HP]
- TW-Q6 Can a beam be the same width for a bass note and a cymbal? Loudspeaker makers sell
  "constant directivity"; what would the array have to do as the pitch rises? (Shrink; TW-P7.)
- TW-Q7 Two mics hear a pure whistle. Lining up their recordings, you find a match every
  millisecond: which one is the real delay? Now snap your fingers: how many matches?
  (One. Wideband sound has no ghosts; TW-P9.) [HP]
- TW-Q8 Your brain has no phase knobs and no microphones on a stick, only two ears and
  nerve fibres of different lengths. How could it steer? (A ladder of delay lines and
  coincidences: Jeffress' model; TW-P10.)
- TW-Q9 Spin a single microphone in a circle on a turntable while a whistle plays. Can it
  tell where the whistle is? (Yes, from the pitch wobble: TW-P12.)
- TW-Q10 Swing a listening beam fast from left to right: does the voice in it change pitch?
  (A delay that changes in time is a Doppler shift; slowly, never audible; fast, yes;
  TW-M8.)
- TW-Q11 A speaker beams its treble forward. Does the room behind you sound darker than the
  speaker in front of you? (Yes: the reverberant field gets the sound power, ∝ 1/D(f);
  TW-C11.)
- TW-Q12 Stack the click you hear at every angle, one row per angle, into one picture. What
  shape do you get? (A fan of straight lines through one point; for a continuous source a
  bowtie; TW-P1.)
- TW-Q13 A bat's call sweeps down an octave in a few milliseconds. Is its searchlight the
  same at the start and the end of one call? (No: it about doubles in width, approx.; TW-C8.)
- TW-Q14 A coin-shaped loudspeaker clicks. A listener off to the side hears the click
  arrive over a short time. What is the shape of that arrival in time? (A half ellipse, the
  coin's chord lengths; its spectrum is the round sinc; TW-P5.)

## 2. Destinations (TW-D)

- TW-D1 **A direction is a filter, and a tone sees only one slice of it.** At angle u the
  array's response to a click is the aperture laid out in time (TW-P1); its spectrum is the
  beam map row (TW-P2). Because H depends only on f·u, beam width ∝ 1/f for every fixed
  array: contours of the beam map are hyperbolas f·u = const. Nulls and sidelobes are
  single-frequency things; for a click the pattern is a pin on a plateau at exactly 1/N
  (energy of N clicks of height 1/N), the budget of P62 drawn directly.
- TW-D2 **Steering wide sound needs time, not phase.** A phase shift is a delay that is right
  at one frequency. It is enough only while the array's fill time L sin θ₀/c is short
  against 1/B (the band's reciprocal). For speech on a headband steered sideways (fill
  0.44–0.5 ms, B several kHz) it is not: real delays, and fractional-sample delays, are
  needed. In the beam map, true delay is a vertical ridge; phase steering a hyperbola (the
  prism). [HP]
- TW-D3 **A beam that does not colour must shrink as the pitch rises.** Frequency-invariant
  (constant-beamwidth) beams need an aperture ∝ λ: scale the weights with f, or nest
  octave sub-arrays (13 mics over 1.37 m for 500 Hz – 8 kHz at d = 2.14 cm, checked).
  Small differential pairs are frequency-invariant for free: after equalisation their
  click response is a box whose length is the pattern (TW-P6). The headphone answer:
  differential below ~2 kHz, delay-and-sum with a shrinking aperture above. [HP]
- TW-D4 **Direction is found in time, then listened to in frequency.** A wideband delay
  estimate (the cross-correlation spike, GCC-PHAT) has no grating ghosts where a tone's
  phase does; the barn owl's brainstem and a steerable headphone both find the talker by
  coincidences, then beam. The ear trusts the first wavefront (precedence), and so can a
  device. [HP]
- TW-D5 (Feel) Off-axis sound is not quieter, it is duller; a beam is a timbre before it is
  a loudness. A tone has a pattern; a voice has a film.

## 3. Central pictures (TW-P)

Each: **fills / moves / proves**.

- TW-P1 ★ **The angle × time image (the fan of lines; the bowtie).** Full frame, angle
  (u = sin θ) across, time up, midnight black. Each row is the click the array delivers at
  that angle. For the demo array: N glowing straight lines through one point (u = 0, t = 0),
  line n with slope x_n/c, hue by element as in P14 (the same colour code the whole video).
  For a continuous line: a filled bowtie, brightness 1/|u| (the same energy spread thinner).
  / Rows light one at a time from broadside outward, each with its click sounded; then the
  aperture grows (the bowtie opens), N grows (lines fill into the bowtie), a Hann taper
  (each row becomes a Hann bump: the taper read as time). Steering by true delay rotates
  the whole bundle about a new pivot (u₀, 0). Run backwards (transmit): the same image, so
  reciprocity holds clip for clip. / The off-axis response is the aperture seen in time
  with a zoom ∝ sin θ; broadside every element agrees at one instant; this one image holds
  every polar plot at every frequency (TW-P2).
- TW-P2 ★ **Bowtie to hyperbolas.** TW-P1 on the left; each row Fourier-transforms (the
  viewer's own course) into the right panel, the angle × frequency beam map (P45), drawn
  first on linear f, then on log f and log u. / Rows sweep across, the right panel fills; on
  log-log axes every contour becomes a straight 45° line; a "hold" draws the hyperbola
  f·u = c/L through the first null. Steering: true delay keeps the ridge vertical at u₀;
  phase steering bends it into the hyperbola u = f₀u₀/f (the sound prism's rainbow, P80,
  as a curve). / Beam width ∝ 1/f for any fixed weights and any positions; the map is one
  function of f·u; squint is a hyperbola.
- TW-P3 ★ **The pin on the plateau (a bandwidth slider).** One polar plot in dB (or on the
  u-strip), demo array; a "band" slider below a spectrum strip. / Start at a pure 1 kHz
  tone: the familiar lobes and perfect nulls (max sidelobe −12.8 dB). Widen the band
  900–1100 Hz: nulls lift to about −24 dB; 500–2000: the floor sits between −20 and −11;
  100 Hz – 8 kHz: everything off-axis lies within −10.4 to −8.4 dB of the peak; 20 Hz –
  20 kHz: −9.5 to −8.6 dB, a flat plateau at 1/N = −9.0 dB, and the main lobe narrows to a
  pin set by the highest frequencies (3.2° full width at half power against 12.8° at 1 kHz)
  (all checked). A ghost-ready sparse band (3.5–4.5 kHz) shows its grating lobe at −3.3 dB
  near 29°; widen the band and the ghost melts into the plateau. / For a click the off-axis
  energy is exactly 1/N wherever the N clicks do not overlap in time (d·u/c > 1/B; 14.5°
  for 8 kHz here): nulls, sidelobes and grating lobes are how one frequency arranges a
  budget the click shows plainly.
- TW-P4 **The click that phase knobs cannot re-stack (squint in time).** Eight traces (P75's
  mixing desk) for the headband steered to the side; top half true delays, bottom half
  phase shifts set at 2 kHz. / A band-limited click (100 Hz – 8 kHz) arrives from the target
  direction: with true delays the eight copies slide into one spike; with phase shifts each
  copy turns into a click plus a slowly decaying tail (a constant phase shift mixes in the
  Hilbert transform, sin φ/(πt)), and the sum is a smeared thud: peak 0.28 of the true one,
  energy −6.2 dB (checked). Beside it, the target's own spectrum through phase steering: a
  band 1.1–2.9 kHz survives, 100 Hz is −25 dB (checked). / A phase shift is a delay that is
  right at one frequency; for wide sounds only true delay steers. [HP]
- TW-P5 **The coin's shadow (a piston's off-axis click).** A disc loudspeaker seen in 3-D, a
  plane wavefront sweeping across it at angle θ from the axis; the swept chord glows. Below,
  the click arriving at a far listener, built as the chord length at each instant. / θ
  grows from 0: the click (a spike on axis) stretches into a half ellipse of duration
  2a sin θ/c (10 cm radius: 0.29 ms at 30°, 0.58 ms at 90°, checked); its spectrum draws
  itself beside it, 2J₁(x)/x with x = ka sin θ (checked numerically to 10⁻⁸). / The "round
  sinc" of the piston (M29, stated in the map) is the spectrum of a half ellipse: the
  disc's chord lengths are its off-axis click. The line array's box (P76) and the piston's
  half ellipse are the same idea in two shapes (a projection of the aperture: X22's Radon
  transform, one line).
- TW-P6 ★ **The cardioid is a box (two dots, in time).** Two mic dots 1 cm apart, a click
  arriving from a direction that turns; below, the front trace, the rear trace delayed by T
  and subtracted (a spike up, a spike down), then the integrator that equalises the pair
  (its 6 dB/octave lift, M19) turns the up-down pair into a glowing rectangle. / As the
  direction turns, the rectangle's length is τ(θ) = T + d cos θ/c; its area draws the polar
  plot as it goes: full at the front, half at 90°, zero behind (cardioid, cT = d: checked
  against the exact |1 − e^{−iωτ}|/ω to 0.02% at 200 Hz). The box is at most 58 µs long
  (2d/c), far shorter than any audible period, so every pitch sees the same pattern; its
  first spectral zero is 17.2 kHz (14.3 kHz for 12 mm, matching P97's comb). / A
  differential pair is frequency-invariant because its whole response fits inside one
  tiny box; the loudness price (P90, P97) is that the box's area is tiny. [HP]
- TW-P7 **Constant beamwidth: the shrinking aperture and the nested staircase.** Left, the
  weights as a surface over (position x, frequency f): a bright wedge narrowing as f rises
  (aperture ∝ 1/f). Right, the beam map (TW-P2). / Switch from fixed weights to the wedge:
  the map's hyperbolas straighten into vertical stripes; the angle × time image collapses
  from a bowtie to one vertical bar of brightness B(u) at t = 0 (every direction gets a
  click, only quieter). Then the wedge is replaced by its practical staircase: octave
  sub-arrays with spacing d, 2d, 4d, 8d, 16d sharing mics (13 mics over 1.37 m for five
  octaves with 5 per sub-array at d = 2.14 cm; 24 mics over 2.4 m with 8 per sub-array,
  checked); within each octave the width breathes 2× unless crossfaded. A 30° beam needs
  L = 2.3 m at 250 Hz, 58 cm at 1 kHz, 15 cm at 4 kHz (checked): on a 17 cm head the
  stripes start only near 2–4 kHz. / Frequency invariance is scale invariance: the
  aperture must be a fixed number of wavelengths. [HP]
- TW-P8 **Duller, not quieter (a voice split by direction).** Three spectrograms of the same
  sentence stacked: the target at 0°; a talker at 60° through a delay-and-sum headband;
  the same talker through a frequency-invariant beam. / The side talker's spectrogram
  loses its upper half (corner ~1.0 kHz at 60°, checked) while the low harmonics and first
  formants stay bright; the invariant beam dims every band equally. Then the talker walks
  from 0° to 90°: the dark curtain descends from the top, corner falling 1.79 kHz (30°) →
  1.03 kHz (60°) → 0.89 kHz (90°) (checked). / Delay-and-sum rejects by colouring:
  what survives from the side is mumbles; intelligibility (carried at 1–4 kHz) gains more
  than a single DI number says. [HP]
- TW-P9 ★ **Picket fence into spike (finding the talker in time).** Two traces (two ears or
  two earcups, 18 cm); below them the cross-correlation curve drawn by sliding one trace
  over the other (product summed, P75's tapes again); a delay axis ±0.52 ms shaded (the
  only real delays). / A pure tone: a picket fence of equal peaks every period, two inside
  the shaded window at 2 kHz: ambiguous (the ears' aliasing, K7). Widen the band to speech
  (300–4000 Hz) and whiten it (divide by |spectrum|, GCC-PHAT): the fence collapses to one
  spike, neighbours at 0.06 (checked); its half-width 72 µs is ~8° at broadside for an
  18 cm baseline (checked). The spike's position lights a cone round the ear axis (P112).
  / Bandwidth removes grating ambiguity; a delay estimate is how a device knows where to
  aim before it listens. [HP]
- TW-P10 **The Jeffress ladder.** Two ears as two inputs running in opposite directions
  along a ladder of delay lines; at each rung a coincidence cell (multiply, then average);
  rungs coloured like the DFT fan (P69). / A click moves round the head: the lit rung slides
  along the ladder; a tone lights a rung and its alias rungs (the fence again); speech lights
  one. / The model is delay-and-sum steered to every direction at once, a bank of fixed
  beams built from nerve lengths (barn owl nucleus laminaris, Carr & Konishi 1990; in
  mammals contested, say so).
- TW-P11 **The head's angle × time image (HRIRs).** TW-P1 for a real head: rows are the
  left ear's impulse response at each azimuth (a measured HRIR set, e.g. CIPIC/KEMAR, or
  the sphere model of `headphones.md`); right ear mirrored beside it. / Rows build up: a
  bright ridge of first arrival curving as (a/c)(θ + sin θ) (0 → 656 µs), dimming and
  smearing on the shadowed side; behind it faint pinna echoes within ~0.3 ms whose spacing
  shifts with elevation (approx., check). Front and back rows at the same ITD have the same
  ridge time and differ only in the echoes. / The head is a direction-dependent filter, and
  every cue (ITD, ILD, pinna notch) is a feature of this one picture. [HP] (needs data or
  a head-scattering solver; phasor lacks 9.)
- TW-P12 **The spinning microphone (pseudo-Doppler).** A mic on a turntable (or a ring of
  mics switched in turn, as radio direction finders do), a whistle far away, the received
  pitch as a wobbling trace. / Rotation 10 rev/s on a 10 cm radius at 1 kHz: pitch swings
  ±18.3 Hz (±31 cents, checked); move the whistle: the wobble's phase moves with it, one
  degree per degree. / Motion turns direction into a modulation; one moving sensor knows
  what two still ones know.
- TW-P13 **The lagging null (an adaptive beam learning).** Top view (P106), a vacuum cleaner
  circling behind, the null's needle and a learning-rate dial; below, the output level in
  time. / Slow learning: the null trails the cleaner like a dog on a long lead, the noise
  breathing back each time it moves; fast: it sticks but jitters and gnaws at the voice;
  then a hard reflection of the target arrives 3 ms late from the side: the adaptive beam
  treats the echo as an interferer and cancels part of the target itself. / Adaptive beams
  live in time: tracking speed against noise (step size), and coherent echoes of the
  target are its blind spot (signal cancellation). [HP]
- TW-P14 **Two compressions.** Split frame: a long chirp and its matched filter compressing
  to a spike of width 1/B; a long plane wavefront and the array compressing it to a beam of
  width λ/L. / Lengthen the chirp's sweep and the array together: both spikes narrow.
  / Pulse compression and beamforming are the same matched filter, one in time, one in
  space (time-bandwidth TB ↔ L/λ); a bat does both.

## 4. Ways of seeing (TW-W)

- TW-W1 **A direction is a short film**: at each angle the array plays the aperture back in
  time, sped up or slowed by sin θ (TW-P1); the polar plot is one frame of its spectrum.
- TW-W2 **The beam map is a function of one product, f·sin θ**: hyperbolic contours;
  straight 45° lines on log-log axes; any vertical feature (a ridge that does not move with
  f) needs weights that change with f.
- TW-W3 **D as energy in time**: N non-overlapping clicks of height 1/N carry 1/N of the
  energy; no cross terms because the copies never meet. A third route to "the average is
  fixed" (after the hat box and Parseval), where the cross terms vanish because the
  copies are apart in time, not because they average out over the sphere.
- TW-W4 **A differential mic is a box whose length is the pattern** (TW-P6); order n is n
  boxes convolved (TW-K3).
- TW-W5 **Steering is choosing a pivot**: true delays rotate the fan of lines about one
  point; phase shifts leave no common pivot (each line gets a tail).
- TW-W6 **Frequency invariance is constant-Q**: a beamformer whose aperture is a fixed number
  of wavelengths is a constant-Q filter bank in space, like the cochlea and like wavelets;
  nested octave arrays are the spatial wavelet tree.
- TW-W7 **A delay estimate is an autocorrelation**: ambiguity in direction = sidelobes of the
  source's autocorrelation; bandwidth = a narrow autocorrelation; a tone's is a fence.
- TW-W8 **Fill time against bandwidth**: the array is narrowband exactly when the wave
  crosses it faster than the signal can change (L sin θ₀/c ≪ 1/B).

## 5. The math (TW-M)

- TW-M1 **The off-axis impulse response.** h_u(t) = Σ w_n δ(t − x_n u/c); continuous uniform
  line: h_u(t) = (c/(L|u|))·rect(ct/(Lu)), whose FT is sinc(π f L u/c) (the map's M8 sinc
  with f·u in place of u/λ). Off-axis −3 dB corner f_c ≈ 0.443 c/(L sin θ). Worked
  (checked, exact discrete): headband 1.79 kHz at 30°, 1.03 kHz at 60°, 0.89 kHz at 90°;
  demo array 223 Hz at 30°, 111 Hz at 90°. A Hann taper makes each row a Hann bump: the
  off-axis frequency response's ripples drop from −13.3 to −31.5 dB (checked), i.e.
  sidelobes in angle are ripples in the off-axis tone colour.
- TW-M2 **The broadband pattern.** P_B(u) = (1/B)∫_band |H(u, f)|² df = 1/N + (2/N²) Σ_{m<n}
  ⟨cos(2π f (x_m − x_n)u/c)⟩_band → 1/N once B·d·u/c ≫ 1 (cross terms average out over
  frequency instead of over the sphere). Worked (checked): demo array, 100 Hz – 8 kHz:
  off-axis (u > 0.3) within −10.4 to −8.4 dB, 1/N = −9.0 dB; main-lobe full width 3.2°
  (12.8° at 1 kHz); broadband D = 7.07 (the bass is near omni). Resolution of an envelope
  (no carrier): Δu ≈ c/(B·L) (demo array, B = 8 kHz: 0.036).
- TW-M3 **Phase versus delay for a real signal.** A constant phase shift φ on a real signal
  is H(f) = e^{−iφ sgn f}, impulse response cos φ·δ(t) + sin φ/(πt) (a mix with the Hilbert
  transform; the viewer has e^{iθ} and the FT, nothing more is needed). Squint
  sin θ(f) = (f₀/f) sin θ₀ (checked: f₀ = 1 kHz, θ₀ = 30° → 500 Hz 90°, 2 kHz 14.5°, 4 kHz
  7.2°, 8 kHz 3.6°). Target response under phase steering H(f) = Σ e^{−i2π nτ(f − f₀)}, a
  Dirichlet in f centred on f₀ with first zeros at f₀ ± 1/(Nτ). Fill time T_fill = L sin
  θ₀/c, and phase steering is fine when B·T_fill ≪ 1. Worked (checked): headband endfire
  T_fill 0.44 ms (0.50 ms for 17.2 cm): phase set at 2 kHz passes 1.1–2.9 kHz of the
  target, −25 dB at 100 Hz; at 30°, 0.21–3.8 kHz. Demo array at 30°: 1.75 ms. A 1 m
  mm-wave panel at 45°: 2.36 ns, so B ≪ 424 MHz (5G bands of a few hundred MHz squint
  visibly).
- TW-M4 **The cardioid box.** (1 − e^{−iωτ})/(iω) = ∫₀^τ e^{−iωt} dt: the equalised
  delayed difference is the FT of a rectangle of length τ(θ) = T + d cos θ/c; at low f its
  gain is τ(θ) (checked to 0.02% at 200 Hz). First zero at 1/τ_max = c/(2d) on axis (1 cm
  17.2 kHz, 12 mm 14.3 kHz, 2 cm 8.6 kHz). Order 2: (1 − e^{−iωτ₁})(1 − e^{−iωτ₂})/(iω)² is
  a trapezoid (box ∗ box) of area τ₁τ₂ ∝ (cT₁/d + cos θ)(cT₂/d + cos θ); cardioid² gives
  1, 1/4, 0 at 0°, 90°, 180° (checked).
- TW-M5 **The piston's off-axis click.** Arrival times over a disc of radius a at angle θ
  have density ∝ chord length: h(t) ∝ √(1 − (ct/(a sin θ))²); ∫√(1 − s²) e^{−ixs} ds ∝
  2J₁(x)/x, x = ka sin θ (checked numerically: x = 1, 3.83, 5). Introduce J₁ as "the name
  of this spectrum", never as a series.
- TW-M6 **Constant beamwidth by scaling.** w(x, f) = (f/f₀)·a(x f/f₀) ⇒ H(u, f) =
  ∫a(x′) e^{−i2π f₀ x′ u/c} dx′ = A(f₀u/c), independent of f (substitute x′ = x f/f₀, one
  line). Valid down to f_min = f₀·L₀/L_max. Worked: 30° half-power beam, L = 0.886c/(fW):
  2.32 m at 250 Hz, 1.16 m at 500 Hz, 58 cm at 1 kHz, 29 cm at 2 kHz, 15 cm at 4 kHz, 7 cm
  at 8 kHz (checked).
- TW-M7 **Cross-correlation and GCC-PHAT.** R(τ) = ∫ S(f) e^{i2πf(τ − τ₀)} df; a tone gives
  cos 2πf(τ − τ₀) (peaks every 1/f); a band gives a carrier under an envelope of width
  ~1/B; PHAT divides by |S| so every frequency votes equally. Worked (checked): flat
  300–4000 Hz, nearest rival peak 0.06; 950–1050 Hz, rival 0.98 (useless); main-peak
  half-width 72 µs ↔ Δ sin θ 0.14 (~8°) for an 18 cm baseline.
- TW-M8 **Moving delays are Doppler.** A delay τ(t) gives instantaneous frequency
  f·(1 − dτ/dt). Worked (checked): head turn compensation, 0.5 ms over 0.25 s → 0.2%,
  3.5 cents (inaudible); a 2 m line swept end to end (11.7 ms) in 50 ms → 23%, ~360 cents
  (a glide); a talker walking at 1.4 m/s: 7 cents. Pseudo-Doppler: Δf = f R Ω/c (10 cm,
  10 rev/s, 1 kHz: ±18.3 Hz, ±31 cents). Jumps in delay instead of glides are clicks
  ("zipper"), hence crossfades.
- TW-M9 **Fractional delays.** The ideal delay of D samples is h[n] = sinc(n − D) (a delay
  between samples is a filter). Linear interpolation for half a sample is |H| = cos(πf/fs):
  at 48 kHz −0.3 / −1.25 / −6.0 dB at 4 / 8 / 16 kHz (checked). Headband per-element
  delay: 3.0 samples at endfire, 1.5 at 30° (checked). [HP]
- TW-M10 **The frequency-bin bridge.** A short-time FT turns one wideband problem into many
  narrowband ones; in bin k the weights are e^{−i2πf_k τ_n}, which is a true delay
  because the phase grows with f_k. Every single-frequency picture in the video is "one
  bin"; real devices run all bins at once (frames ≫ fill time: 8 ms ≫ 0.5 ms). One
  sentence, a picture of the beam map sliced into rows. [HP]

## 6. Cases (TW-C)

- TW-C1 Headband delay-and-sum facing forward, talkers at 30°, 60°, 90°: off-axis corners
  1.79, 1.03, 0.89 kHz; what remains of each side talker is below ~1–2 kHz (checked). [HP]
- TW-C2 Demo array at 30°: 1.75 ms smear, corner 223 Hz: a voice from 30° keeps only its
  fundamental region.
- TW-C3 The same click through uniform, Hann and random-spaced arrays: rows a box, a bump,
  an irregular comb; all three have the 1/N plateau for an ideal click (any distinct
  positions give distinct delays when u ≠ 0); they differ only inside a finite band.
- TW-C4 Phase steering on the demo array (f₀ = 1 kHz, 30°): 500 Hz at 90°, 2 kHz at 14.5°,
  4 kHz 7.2°, 8 kHz 3.6° (checked); headband steered sideways with phases: only ~1.1–2.9 kHz
  of the target survives (checked). [HP]
- TW-C5 Phased arrays at other scales: a 1 m mm-wave panel at 45° (fill 2.36 ns); a
  medical ultrasound probe (c = 1540 m/s) whose receive delays change during each echo
  (dynamic focusing: deeper echoes arrive later and need flatter delay curves); radio
  interferometers' "bandwidth smearing" (the plateau seen by astronomers) and delay
  tracking as the Earth turns (a moving source tracked by moving delays).
- TW-C6 Frequency-invariant devices: constant-directivity horns (1970s; check names and
  dates), nested conference-room arrays, first-order Ambisonic mics (patterns fixed with
  frequency, EQ'd), and the cardioid capsule itself (TW-P6). [HP]
- TW-C7 The 18 cm cross-head pair with a tone vs speech: tone ITD ambiguous above ~950 Hz
  (map M13), speech cross-correlation single-peaked (TW-M7). Envelope delays at high
  carriers are used by listeners too (transposed-tone experiments; Bernstein & Trahiotis,
  check). [HP]
- TW-C8 A bat's FM call: mouth radius ~4 mm (approx., unverified), 80 → 40 kHz: the
  half-power half-angle widens from ~16° to ~33° within one call (piston model, checked
  for a = 4 mm).
- TW-C9 A talker walking across a fixed headband beam: high frequencies are in the beam
  briefly, bass for a long time; the voice brightens at the crossing and darkens either
  side (TW-P8 played in time). Doppler at walking speed is negligible (7 cents).
- TW-C10 Coherent echo vs independent noise for an adaptive beam (TW-P13): a vacuum cleaner
  is nulled; the target's own wall reflection 3 ms later is partly cancelled with the
  target (MVDR signal cancellation); diagonal loading (M25) and short adaptation windows
  limit it. [HP]
- TW-C11 Room colour: the demo array's D rises 1.29, 2.2, 4.16, 8 at 125 / 250 / 500 /
  1000 Hz (DI 1.1 → 9.0 dB, checked); as a loudspeaker it fills the room with darker sound
  than it sends forward; as a mic its reverberant pickup is bass-heavy ("dry treble, wet
  bass"). [HP]
- TW-C12 Precedence in a room: the first wavefront fixes direction and later copies within
  a few ms (clicks) to tens of ms (speech) fuse into it (Wallach 1949, Haas; check ranges);
  a headphone can estimate direction on onsets, where the direct sound is alone. [HP]

## 7. Connections (TW-X)

- TW-X1 Seismology: the slant stack (τ-p transform), moveout, and the vespagram (beam power
  vs slowness and time): the angle × time image of a received wavefield; array seismology
  (NORSAR) as delay-and-sum on Earth's scale.
- TW-X2 Radio astronomy: bandwidth smearing, delay tracking and fringe stopping (steering
  delays that move with the sky), VLBI correlators as giant GCC engines.
- TW-X3 Radar and 5G: instantaneous bandwidth, true-time-delay units, beam squint; and
  squint used on purpose (frequency-scanned arrays, leaky-wave antennas): the sound prism
  as a feature.
- TW-X4 Constant-Q, wavelets and the cochlea: octave-nested arrays as a spatial wavelet
  tree; a frequency-invariant beam as a constant-Q filter bank.
- TW-X5 Neuroscience: the Jeffress model (1948), the barn owl's nucleus laminaris (Carr &
  Konishi 1990), the mammalian debate (slope coding); the precedence effect.
- TW-X6 Signal processing: GCC-PHAT (Knapp & Carter 1976), TDOA localisation, matched
  filtering and pulse compression (chirp radar, bat echolocation); fractional-delay filters
  and the Farrow structure (Laakso et al. 1996); filter-and-sum and STFT beamforming.
- TW-X7 Optics: the time-domain view of diffraction (a femtosecond pulse through a slit
  arrives smeared off-axis; "spatio-temporal coupling"); a grating's spectral angular
  dispersion is beam squint (CD rainbows, already in X23, here as the hyperbola).
- TW-X8 Radio direction finding by pseudo-Doppler (commutated antenna rings) and the Leslie
  (P88) as a rotating source rather than a rotating sensor.
- TW-X9 Ultrasound imaging's dynamic focusing and synthetic aperture sonar/radar: an array
  built in time by moving one element.
- TW-X10 Loudspeaker design: power response, directivity index curves and "constant
  directivity" horns; the room's sound as the speaker's power response.

## 8. Things to hear (TW-H)

- TW-H1 **Tone against click on the same walk.** A 1 kHz tone round the demo array: swells
  and clean silences. Then a click train on the same walk: on-axis a crisp click,
  off-axis a quieter buzz/rattle of steady loudness (within ~2 dB of −9 dB, checked) and
  no silences. The surprise is the missing nulls. (Off-axis smear must exceed a few ms to
  sound like a rattle rather than a duller click: demo array at 30° is 1.75 ms, borderline;
  use 16 elements or wider spacing, **doubt** until rendered.)
- TW-H2 **Duller, not quieter.** A side talker through a delay-and-sum beam, then through a
  frequency-invariant beam with the same broadband attenuation: muffled vs same voice,
  quieter. Use a large virtual array to make the contrast clean, then say what a headband
  can do (invariance only above ~2–4 kHz). (Equal-loudness matching is needed or it is
  unfair; **doubt** on how strong the effect is with real speech.) [HP]
- TW-H3 **Phase vs delay on a click from the target**: crisp click vs a thud with a soft
  tail (energy −6.2 dB, checked). (**doubt**: for N = 8 the tail may read only as "duller";
  try speech too: phase-steered speech from the side should sound band-passed, 1.1–2.9 kHz,
  which is surely audible.) [HP]
- TW-H4 **Steering Doppler**: a beam swept fast across a talker (50 ms on a 2 m line) gives
  an audible glide; the same sweep over 1 s does not; a jump in delays clicks, a crossfade
  does not.
- TW-H5 **Envelope ITD**: a 4 kHz pure tone with an ITD stays centred; the same carrier
  amplitude-modulated at 125 Hz with the same envelope ITD moves to the side.
  (Psychoacoustics with individual variation; **doubt** for some listeners.)
- TW-H6 **The spinning mic**: a whistle through a virtual rotating mic: a vibrato whose
  phase moves as the whistle moves (31 cents at the numbers above: clearly audible).
- TW-H7 **The lagging null**: the vacuum cleaner breathing back each time it moves, with
  slow vs fast adaptation. [HP]
- TW-H8 **Dry treble, wet bass**: a talker in a reverberant room through a delay-and-sum
  array: the room's tail turns boomy. (**doubt**: needs a simulated room; the effect is
  real but may be subtle at DI differences of a few dB.) [HP]
- TW-H9 **The bat call slowed 20×**, with its searchlight drawn widening during the sweep.

## 9. Transitions (TW-T)

- TW-T1 P76's click fan for one angle → the angle swept, rows stacked → the angle × time
  bowtie (TW-P1) → each row Fourier-transformed → the beam map (TW-P2, P45) → one row lifts
  into the polar plot.
- TW-T2 A tone's polar plot (P40) with its nulls → the band slider widens → nulls fill into
  the plateau (TW-P3) → the plateau height is the ghost sphere of P62, which rises out of it.
- TW-T3 Bowtie → aperture shrinks with f → a single vertical bar (TW-P7) → zoom into two
  close dots: the bar is the cardioid's box (TW-P6).
- TW-T4 P75's sliding tapes → slide one tape over another and sum the products → the
  cross-correlation curve (TW-P9) → run the slide for every delay at once: the Jeffress
  ladder (TW-P10) → the ladder bends round a head.
- TW-T5 Phase-steered fan with tails (TW-P4) → true delays: every line pivots on one point
  → the prism's hyperbola straightens into a vertical ridge (TW-P2) → P80 folds white.
- TW-T6 The HRIR image's first-arrival ridge (TW-P11) lifts off as a curve and becomes the
  Woodworth path (P111); the pinna echoes behind it become P116's folds.
- TW-T7 The coin's shadow (TW-P5) seen edge-on is a line, and its half ellipse becomes the
  line's box (P76): two apertures, one idea.

## 10. Endings (TW-E)

- TW-E1 **The bowtie and the bar.** The ideal directional headphone's angle × time image is
  one bright bar (every direction a click, only the front loud); the real one is drawn
  frequency band by band: a box (differential) below ~2 kHz, a shrinking bowtie above,
  ghosts held off by the 2.14 cm spacing. The design in one picture. [HP]
- TW-E2 **Find, then listen**: a café; the cross-correlation spike finds the talker, the
  beam turns with true delays, the voice clears, side talkers dull. The headphone loop end
  to end, in time. [HP]
- TW-E3 **The click from Q36, run backwards**: the off-axis rattle replayed in reverse from
  the array becomes N clicks that meet at the listener as one: a beam is a meeting in time.
- TW-E4 **A tone has a pattern; a voice has a film**: the last frame stacks a sentence's
  spectrogram at every angle round the array, and the ledger's λ/L is seen as the
  slope of the dark curtain.
- TW-E5 **Two ladders**: the owl's Jeffress ladder beside the headband's bank of beams,
  both lit at the same rung by the same voice.

## 11. Crossings (TW-K)

- TW-K1 **TW-P2's hyperbolas on Mus P46 (ψ-strip) and P80 (sound prism).** Because H depends
  on f·u only, the ψ-strip is the beam map read along one hyperbola; phase steering puts
  the ridge on u = f₀u₀/f, which *is* the prism's rainbow drawn as a curve, while true
  delay stands it up vertically. *Proves* D9 for any line array (regular or not) and the
  squint law sin θ ∝ 1/f with no algebra beyond "only the product matters".
- TW-K2 **TW-P3's plateau on Cin/Phy P62 (balloon and ghost) and Prob P28 (two walks).** The
  click's off-axis energy is 1/N at every angle where copies do not overlap: the ghost
  sphere drawn directly, with no interference at all; a tone rearranges the same paint into
  lobes and nulls (P64), and widening the band averages the arrangements back to flat.
  *Proves* the budget (D4) a third way, with cross terms killed by separation in time
  instead of averaging over the sphere (P63) or randomness (P28).
- TW-K3 **TW-P6's box on Comb P96 (Pascal with signs) and Ana/Comb K5 (n-fold root).** n
  equalised differences are n boxes convolved (a B-spline), whose area is the product of
  the box lengths (T_i + d cos θ/c): the cosⁿ family and every first- and second-order
  pattern read as an area; the boxes' tininess is the (kd)ⁿ bass loss. *Proves* why
  differential patterns do not change with frequency and why their price is per order.
  [HP]
- TW-K4 **TW-P9's PHAT on LA P101 (whitening).** PHAT divides each frequency by its own
  strength before correlating, as Γ^{−½} squashes the noise cloud before matching: both
  make the matched filter fair. *Proves* GCC-PHAT is whitening in frequency, the same move
  as superdirective design in space. [HP]
- TW-K5 **TW-P5's coin shadow on P41 (piston sweep) and M29.** The half ellipse's length
  2a sin θ/c sets where the spectrum's first zero lands: 2J₁(x)/x = 0 at x = 3.83, i.e.
  sin θ = 1.22 λ/D. *Proves* the piston's Airy number from a shadow, where the map only
  states it.

## Notes for the weavers

- Strongest here: TW-P1 + TW-P2 (one picture holding every polar plot, and the reason beam
  width ∝ 1/f for every array), TW-P3 (the missing nulls: a genuine surprise the viewer
  can predict wrong), TW-P6 (the cardioid is a box: the cleanest time-domain picture in
  the set, and the headphone's main tool), TW-P9 (how a headphone knows where to aim).
- Concept order: TW-P1 needs "a click is an impulse" (thing first, then the name) and the
  FT the viewer has; it fits right after P75/P76. TW-P3 needs D (P62) for its payoff.
  TW-P4 needs the Hilbert tail only as a picture; say "a fixed phase shift smears a click"
  and leave the formula off screen unless asked.
- Phasor: the angle × time image and the beam map are `ctx.field` scene-local types (map
  appendix, lacks 5 and 8); TW-P6 is traces plus `geo.ParametricCurve`; TW-P11 needs HRIR
  data or a head-scattering solver (lacks 9); TW-P5 needs a 3-D disc with a swept chord.
  All need script-written WAVs for sound (lacks 8).

## Round two: topologist

### Round two: Topologist (a fresh outsider)

Lens: what survives stretching, and what is glued to what. Four topological facts carry most of
what follows; each was checked with NumPy (script summary at the end).

1. **An exact silence is a point where every phase meets (a whirl, or "vortex").** In a flat
   slice of a sound field it is a point; in space it is a ring or a line; a far-field null
   direction is only a limit that is never reached at any distance you can stand.
   Whirls are born and die in pairs of opposite turn.
2. **Zeros are conserved and can only be moved.** N mics give N − 1 zeros of the array
   polynomial, never more or fewer. Moving one through the unit circle leaves the loudness
   pattern unchanged and changes only the phase winding (the argument principle).
3. **Whether a null survives depends on dimension.** "Complex number = 0" is two real
   conditions. On a line array's one angle variable it needs a symmetry (balance), so small
   errors fill it in. On a 2-D sky (a flat or 3-D array) it is a point with a handedness, and
   small errors move it but cannot remove it.
4. **The window of real directions is a covering of the phase circle.** The visible segment
   wraps the ψ-circle 2d/λ times. Its ends are glued at λ/2, it overlaps itself (ghosts) beyond
   that, and D = N exactly whenever it wraps a whole number of times, for any steering.

Ids are TP-. Map ids are cited where an addition leans on one. **[HP]** = useful for the
headphones.

---

## 1. Opening questions (TP-Q)

- TP-Q1 **Eight mics in a row, half a wavelength apart.** Set the volume knobs however you
  like, as long as the left half mirrors the right. Can they ever hear a sound coming straight
  along the row? (Never: whatever the knobs, the response there is exactly 0. With seven mics,
  yes.) Predict first. [HP]
- TP-Q2 **What does a wave look like at a point of perfect silence?** (Every crest line meets
  there like spokes of a wheel, and the colours of phase whirl round it.)
- TP-Q3 **Two speakers, one tone: the "dark rivers" (P2). Stand in one: is it ever truly
  silent?** (No, never, at any distance. It gets darker the farther you walk, about λ/(4R)
  of the level beside it. Three speakers do make true silences, at points.)
- TP-Q4 **Nudge one volume knob by 1 dB: does a null disappear, or just move?** (It depends
  on the shape of the array. On a line it fills in; in a triangle it slides away but stays
  perfectly silent.) [HP]
- TP-Q5 **A ring of speakers, each a little later than its neighbour, once round the ring.
  What do you hear standing on the axis above it?** (Nothing, at any pitch. The sound makes a
  doughnut with a hole that cannot close.)
- TP-Q6 **Could a mic array read your direction like a dial, a phase that turns once as you
  walk round the horizon? What happens when the voice comes from straight overhead?** (It
  has to go deaf there. Any such dial does.) [HP]
- TP-Q7 **Here are two sets of three gains, (6, −5, 1) and (3, −7, 2). Which array beams
  better?** (Neither. Their loudness is identical in every direction, at every spacing and
  frequency.)
- TP-Q8 **Why is half a wavelength magic, and why are λ and 3λ/2 also exactly magic (D = N)
  while 3λ/4 is not?** (The window wraps the circle a whole number of times.)
- TP-Q9 **In a flat world, sound spreading only in a plane, would the λ/2 row still have
  D = N?** (No: 12.2 instead of 8. D = N is a gift of living in three dimensions.)
- TP-Q10 **A line of mics can't tell up from sideways (a cone). A flat array can't tell front
  from back. What can't a 3-D array tell apart?** (Nothing. Each new axis un-glues one fold.)
  [HP]
- TP-Q11 **Where do silences come from when you raise the pitch? Out of nowhere?** (They are
  born in pairs that turn opposite ways, and they die the same way.)
- TP-Q12 **A cardioid's rear null is perfect in the textbook. Is it perfect for the person
  talking half a metre behind you?** (No: at 200 Hz only about 12 dB down. A null is only
  perfect infinitely far away.) [HP]
- TP-Q13 **How many perfectly silent points are there in your living room right now, at one
  tone?** (About π per square wavelength in any flat slice: ~27 per m² at 1 kHz.)
- TP-Q14 **Why can't an even-length, symmetric filter be a high-pass?** (It is the same fact
  as TP-Q1: a Möbius band.) [For the Fourier-literate viewer.]

---

## 2. Destinations (TP-D)

- TP-D1 **Silence is a point, not a line, and it is conserved.** An exact silence is where the
  phase is undefined and all its values meet. It has a handedness (+1 or −1), comes and goes
  only in opposite pairs, and is nudged rather than destroyed. The dark cones of the far field
  are limits, never reached: the level in a null falls 12 dB per doubling of distance, against
  6 dB everywhere else.
- TP-D2 **Zeros are the real design variables, and the loudness pattern forgets half of each
  one.** N − 1 beads, parked on the visible arc (nulls), on the invisible arc
  (superdirectivity, P35) or off the circle (dips as deep as the bead's distance from it).
  Reflecting a bead through the circle changes nothing you can measure with a level meter;
  2^(N−1) arrays (counting mirror pairs) share each pattern.
- TP-D3 **The geometry of an array decides what it glues together.** One mic sees a point; a
  line sees a segment (each cone crushed to a point); real weights fold the segment in half
  (front and back along the line); a flat array sees a disc (two hemispheres pressed
  together); only a 3-D array sees the sphere. Delays, a third axis and a head turn un-glue
  the folds one at a time. [HP]
- TP-D4 **Robust nulls need two dimensions of freedom.** A line array's null exists only
  through balance and fills in with mismatch. A flat or 3-D array's null is a point that
  survives, and in a slice of the near field a silence is a point that survives. Put the
  nulling mics off one line. The protection is against errors that are small beside the
  pattern's slope; a sub-wavelength array's zeros are weak and wander far. [HP]
- TP-D5 **"Half a wavelength is special" is a covering statement, and a 3-D one.** D = N when
  the visible segment wraps the phase circle evenly (2d/λ an integer), and this holds only
  because on a 2-sphere the cosine of a random direction is uniform (Archimedes). In flatland
  or four dimensions it fails.

---

## 3. Central pictures (TP-P)

Each: **fills / moves / proves**.

- TP-P1 ★ **Whirlpools of silence (vortex births in the near field).** *Fills:* the complex
  pressure of three speakers in a row, in prism domain colouring (hue = phase, brightness =
  loudness, as phasor's `cx.DomainColoring` does for functions), full frame, with the crest
  lines drawn thin and white. *Moves:* the spacing grows from 0.5λ to λ (or the pitch rises).
  Nothing happens, and then at d ≈ 0.865λ a dark point appears about 0.5λ beside the middle
  speaker and splits into two pinwheels. In one the hues run clockwise, in the other
  anticlockwise, and the pair slides apart along the row. At each pinwheel a crest line forks
  (one extra wavefront appears out of nowhere, like an extra row in a crystal). The slice
  then spins about the row's axis, and the points become two rings of silence round the
  array. *Proves:* an exact silence in a plane is a point where all phases meet; silences are
  created in opposite pairs (the total turn is conserved); in space they are rings. Checked:
  N = 3, 4, 8 uniform at λ/2 have no exact silence within 40λ; N = 3 at λ has 4 rings, N = 4 at
  λ has 6, with charges summing to 0.
- TP-P2 **The river that never runs dry.** *Fills:* P2's fan of dark rivers, with one river
  shown as a valley in a 3-D loudness landscape (height = dB) and a meter riding its floor
  outward. *Moves:* the meter walks out from 3λ to 100λ: −23, −32, −42, −52 dB below the
  level beside it. The floor sinks for ever and never reaches black. Beside it, the first null
  cone of the 8-element row read at 20, 80 and 320λ gives −18, −30, −42 dB: 12 dB lower per ×4
  of distance. *Proves:* two in-phase sources have no exact silence anywhere: equal loudness
  needs equal distance, and at equal distance they are in step. The far-field null is the
  limit of a valley whose depth ≈ λ/(4R). "Silence in a direction" is a statement about
  infinity, and the far field (M4) is that limit.
- TP-P3 ★ **The Möbius pattern (even arrays are forced deaf).** *Fills:* the signed (real)
  pattern R(ψ) of a mirror-symmetric even array, drawn as a glowing curve on a band wrapped
  once around a drum. The band is glued with a half twist, so after one turn of ψ the top
  edge meets the bottom edge. *Moves:* the gains change at random (uniform, Hann, anything
  symmetric). The curve wriggles but always crosses the band's centre line at the half turn,
  ψ = π. Switch to an odd N: the band becomes a plain cylinder and the curve can float clear
  of the centre (gains (1, 3, 1): minimum 1). Then square the curve: the power pattern lives
  on the untwisted circle and the forced zero is a touch-down. *Proves:* with an even number of
  mirror-symmetric real gains, the positions are half-integers times d, so every term flips
  sign over one turn: R(ψ + 2π) = −R(ψ). A continuous curve that ends at minus its start
  crosses zero, here at exactly ψ = π. At λ/2 that is endfire for every taper (checked to
  machine zero). For the earcup pair (18 cm, equal gains) the forced null sits at endfire at
  953 Hz, 39.4° at 1.5 kHz, 28.4° at 2 kHz and 13.8° at 4 kHz. [HP]
- TP-P4 **Zeros as conserved beads (the parking lot).** *Fills:* P34's unit circle in domain
  colouring with its N − 1 zero beads, the circle split into three zones that glow
  differently: the visible arc, the invisible arc, and the plane off the circle. A dip-depth
  meter is tied to each bead. *Moves:* a mismatch dial jiggles the beads. Those on the visible
  arc drift off it radially, and each null's meter reads a finite dip proportional to the
  bead's distance from the circle. A taper slides beads along the arc (P39); a superdirective
  design herds them into the invisible arc (P35); a frequency change re-cuts the zones
  rather than moving the beads. *Proves:* there are always exactly N − 1 zeros (the
  fundamental theorem of algebra); a null is a bead on the visible arc; null depth = distance
  from the circle times the slope there; design is choosing where to park N − 1 beads.
- TP-P5 **Two arrays, one beam (a zero reflected through the circle).** *Fills:* left, three
  mics with gains (6, −5, 1) and their zeros {2, 3}; right, (3, −7, 2) with zeros {3, ½}. One
  shared polar plot sits in the middle. *Moves:* a bead slides from 2 in along the radius
  through the circle to ½ (the reflection z → 1/z̄). The shared polar curve does not change
  by a pixel; spacing and frequency are swept and the two curves stay locked. Under each,
  the phase of the output is drawn as a hand that turns as ψ goes once round: 0 turns for
  (6, −5, 1), 1 for (3, −7, 2), 2 for its mirror (1, −5, 6). *Proves:* on |z| = 1,
  |z − a| = |a|·|z − 1/ā|, so loudness cannot tell a zero from its reflection. The count of
  zeros inside the circle is the phase winding (argument principle). Both have Σw² = 62 and
  peak 12, so the same noise gain too. Loudness alone cannot pin down an array: the
  phase-retrieval problem (X27, Q67) in three numbers.
- TP-P6 ★ **The sphere crushed in steps (what each array glues).** *Fills:* the glowing
  direction globe (P71), with a small array icon in the corner. *Moves:* start with a tetrahedron
  of mics: the globe is whole. Flatten the array into a triangle: the globe flattens into a
  disc, its upper and lower hemispheres pressed together, each disc point marked with its
  two mirror directions. Pull the mics into a line: the disc squeezes into a segment, each
  latitude circle crushed to one point (the cone of confusion, P112, now as a squashing).
  Take away the delays (real gains only): the segment folds at its middle (P114's fold on a
  line). Keep one mic: a point. Then run it backwards, with a delay, a third axis and a head
  turn un-gluing each fold in turn. *Proves:* an array of a given shape can only read the
  quotient of the sphere its geometry allows. Directions in one fibre are indistinguishable
  under any weights; dimension (and time) is what buys distinctions. [HP]
- TP-P7 ★ **The rubber band round the drum (covering number, and why D = N).** *Fills:* a
  drum standing for the ψ-circle, the visible segment as a glowing rubber band wrapped round
  it; its brightness at each ψ counts how many real directions land there, and a D meter sits
  beside. *Moves:* the frequency rises and the band stretches. Below λ/2 it leaves a gap (the
  invisible region). At λ/2 its two ends meet: endfire-forward and endfire-backward are glued
  to one ψ, which is why an endfire beam at λ/2 has a twin behind (C14). Beyond, it overlaps
  itself, and the doubled stretch is where ghosts live. The D meter for N = 4 reads 2.16,
  4, 5.58, 4, 3.42, 4, 4 at d = 0.25, 0.5, 0.75, 1, 1.25, 1.5, 2λ; steered to 30°, 2.29, 4, 3.20,
  4, 4.71, 4, 4. *Proves:* the meter hits N exactly whenever the band wraps evenly (2d/λ an
  integer), whatever the steering. Averaging over directions is then averaging over whole
  turns of ψ, and Parseval gives Σ|w|². Between, the band is uneven and D drifts either way.
  This is the reason behind M16's checked "N also at λ and 3λ/2".
- TP-P8 **Whirls on the sky (vortex pairs on the sphere of directions).** *Fills:* the
  direction globe of a small 3-D cluster of mics (say five, a wavelength across), its far-field
  pattern in domain colouring. Pinwheels mark the silent directions. *Moves:* the weights or
  the frequency drift. Pinwheels wander; an opposite pair meets and annihilates in a flash of
  darkness; elsewhere a pair is born. A counter keeps "+ turns" and "− turns". *Proves:* on a
  closed sky, silences are points with a handedness, and the counts are always equal (checked
  on random clusters: 6/6, 7/7, 4/4, 9/9). A loop drawn round any region counts the charge
  inside by how many times the hue goes round it.
- TP-P9 ★ **The null that survives (line, triangle, tetrahedron under mismatch).** *Fills:*
  three small arrays side by side, the same 5 cm spacing at 2 kHz, each with its sky map (or, for
  the line, its polar plot) and a null steered at an interferer. *Moves:* a mismatch dial
  grows on all three at once. The line's null fills in to a grey dip; the triangle's and the
  tetrahedron's dark points slide a few degrees and stay black. *Proves:* a line array's null
  is a ring held up only by balance, while a 2-D or 3-D array's null is a point with a handedness
  that errors can move but not delete (until it meets a partner or leaves through the edge of
  the visible region). Second beat: shrink all three to 2 cm at 1 kHz and the same errors fling
  the black points tens of degrees: on a small array the slope round a zero is gentle, so it
  wanders far. Numbers: TP-C4. [HP]
- TP-P10 **The ring with a twist (a forced hole overhead).** *Fills:* a ring of 8 speakers seen
  from above, their phase clocks advancing once round the ring, then the 3-D balloon above it.
  *Moves:* the wavefronts above the ring are corkscrews; the balloon is a doughnut with a dark
  shaft straight up. The twist goes to 2 and the shaft widens; the frequency sweeps and the
  shaft never closes. Then the same doughnut from a two-mic X and Y pair, X + iY = sin θ·e^{iφ}.
  *Proves:* on the axis the 8 arrows are the 8th roots of unity (P16) and sum to exactly 0 at
  every frequency. More deeply, a phase that turns once round the horizon cannot be extended
  over the dome without a silence: the horizon loop can be shrunk over the pole, and the
  winding has nowhere to go. A phase-based azimuth dial must be deaf overhead. [HP]
- TP-P11 **The room's skeleton (silent points of a diffuse field).** *Fills:* a horizontal
  slice of a reverberant room at one tone, in domain colouring: a speckle (P12) seen with its
  phase. *Moves:* the tone glides slowly; pinwheels swarm, pair up and vanish, are born in
  pairs; a head with two ear beads drifts through, and a tone meter at each ear drops to
  nothing when an ear crosses a pinwheel. *Proves:* a diffuse field is threaded with exact
  silences, about π per square wavelength (k²/4π; checked 3.07 per λ² against 3.14), half of
  each handedness: ~27 per m² at 1 kHz, ~1 per m² at 200 Hz. Speckle's darkest grains are
  zeros, not dips.
- TP-P12 **World-lines of silence.** *Fills:* frequency (or spacing) as the vertical axis, a
  plane slice of the near field as the floor; each whirl's position stacked up as a glowing
  thread, coloured by its turn. *Moves:* the camera orbits the stack. Threads appear as
  U-turns (a pair born) and vanish as inverted U's (a pair dying); threads never end alone.
  *Proves:* conservation of turn drawn as a picture: every thread that starts or stops does so
  with a partner of the opposite colour. (A 1-D cousin: P45's beam map, angle × frequency,
  where the null curves are lines of zeros of a real pattern.)

---

## 4. Ways of seeing (TP-W)

- TP-W1 **A null**: a point where all phases meet (2-D slice); a ring or line of silence (3-D
  near field); a direction only at infinity (far field); a bead on the unit circle (polynomial);
  a crossing of the centre line of a Möbius band (even symmetric arrays).
- TP-W2 **Exactness by counting**: zero of a complex number = 2 real equations. On a 1-D
  domain (the angle of a line array, a frequency axis) a zero needs balance or symmetry, and
  so it is fragile. On a 2-D domain (a sky, a plane slice) zeros are points and are stable.
  The cardioid's rear null is exact at every frequency because "two equal magnitudes" is
  built in (one real condition left: the delays match); a 1 dB gain error breaks the balance
  (M41).
- TP-W3 **The visible region as a covering**: the multiplicity function (how many real
  directions land on each ψ) is 0 or 1 below λ/2, exactly 1 at λ/2 with the ends glued, 1 or 2
  above, and constant again whenever 2d/λ is an integer. Grating lobes are extra sheets; the
  invisible region is a gap in the cover.
- TP-W4 **Front/back and the cone of confusion as quotient spaces**: sphere → disc (planar) →
  segment (line) → half-segment (real weights) → point (one mic).
- TP-W5 **Endfire as a fold point.** The projection θ ↦ u = cos θ (from the axis) turns round at
  the axis, so near it u ≈ 1 − θ²/2. A beam whose width in u is λ/L becomes, at the fold, a cap of
  angular radius √(2λ/L) rather than two thin arcs: wider in angle (41.4° against 14.5° for
  N = 16 at λ/4), yet D doubles (16 against 8.16) because half of it hangs off the end of the
  segment (W27, D18). It also says why the 1/cos θ₀ fattening of M10 does not blow up at endfire:
  the fold catches it.
- TP-W6 **Phase winding as a count**: as ψ goes once round, the output's phase winds once per
  zero inside the unit circle. The loudness pattern is the winding forgotten.
- TP-W7 **Antiperiodic as twisted**: half-integer positions make the real pattern a section of
  a Möbius band; the power pattern |R|² untwists it.
- TP-W8 **"Near" as "not yet at the limit"**: a null fills in by about 1/(2kr) for a source at
  distance r behind a delay-and-subtract pair, whatever its spacing: proximity is a topological
  failure (the zero is at infinity, the talker is not). [HP]

---

## 5. The math (TP-M)

- TP-M1 **Argument principle (counting zeros by winding).** (1/2π)·(total turn of arg AF(e^{iψ})
  as ψ goes 0 → 2π) = number of zeros with |z| < 1 (none on the circle). Worked: (6, −5, 1) → 0,
  (3, −7, 2) → 1, (1, −5, 6) → 2 (checked). Callback: the characteristic equation from ODEs:
  "how many roots on the wrong side" (stability) is the same kind of counting, and control's
  Nyquist criterion is this theorem.
- TP-M2 **Reflection through the circle.** For |z| = 1, |z − a| = |a|·|z − 1/ā|. Replacing a zero a
  by 1/ā scales |AF| by a constant on the whole circle. Worked: (z − 2)(z − 3) = z² − 5z + 6 and
  (2z − 1)(z − 3) = 2z² − 7z + 3, i.e. gains (6, −5, 1) and (3, −7, 2): identical |AF| (checked at
  ψ = 0, 1, 2: 2, 4.380, 9.126), Σw² = 62 both, peak 12 at ψ = π both.
- TP-M3 **The Möbius identity.** Even N, positions xₙ = (n − (N−1)/2)d are half-integers × d;
  real symmetric weights give R(ψ) = Σ wₙ cos((n − (N−1)/2)ψ) with R(ψ + 2π) = −R(ψ), hence
  R(π) = 0. In polynomial form: a palindromic polynomial of odd degree has the root z = −1.
  Visible iff kd ≥ π: the forced null sits at sin θ = λ/(2d). Worked: λ/2 → endfire (any taper,
  checked); 18 cm pair → c/(2d) = 953 Hz to reach endfire; at 2 kHz 28.4°. Odd N: (1, 3, 1)
  gives 3 + 2 cos ψ ≥ 1, no forced zero; uniform N = 3 at endfire gives 1/3 of the peak.
- TP-M4 **Covering and D = N.** u uniform on [−1, 1] (Archimedes, M15) ⇒ ψ = kd(u − u₀) uniform
  on an interval of length 2kd, which wraps the circle 2d/λ times. If 2d/λ ∈ ℕ, the
  direction-average of |S|² is a whole number of period-averages ⇒ Σ|wₙ|² (Parseval) ⇒ D = N
  for uniform weights at every steering u₀. Equivalently every cross term sinc(kd m) vanishes
  iff kd ∈ πℕ (D17's "round cloud", Γ = I). Checked table in TP-P7.
- TP-M5 **Dimension.** For a random direction in n dimensions, u = cos(angle to the axis) has
  density ∝ (1 − u²)^{(n−3)/2}: arcsine (n = 2), uniform only for n = 3, semicircle (n = 4). The
  cross term averages to J₀(kd) (2-D), sin kd/kd (3-D), 2J₁(kd)/kd (4-D). Only sinc has evenly
  spaced zeros (π, 2π, 3π…), so only in 3-D do all cross terms vanish together. Worked (checked),
  N = 8 at λ/2 broadside: D = 12.16 (flatland), 8 exactly (ours), 6.42 (4-D), 5.53 (5-D); N = 16:
  24.7, 16, 12.7, 10.9. In flatland a pair has D = N at d = 0.383λ (J₀'s first zero 2.405), and no
  spacing works for N ≥ 3 (zeros 2.405, 5.520, 8.654: not 1 : 2 : 3). Bonus, first order: ⟨u²⟩ = 1/n
  ⇒ the best mix α + (1 − α)u has α = 1/(n + 1) and D = n + 1 (flatland 3 at α = ⅓; ours 4 at ¼:
  M18). Modes up to order M give D = 2M + 1 in a plane (1 + 2 + 2 + …) against (M + 1)² in space
  (1 + 3 + 5 + …, P94).
- TP-M6 **Charge (topological turn).** q = (1/2π)∮dφ around a point ∈ ℤ; for any smooth f on a
  sphere the charges sum to 0 (checked); the turn along the equator equals the total charge in
  each hemisphere (with opposite orientation), so an equator winding of 1 forces a zero above and
  below (TP-P10). Ring of N with phase step 2πm/N: on axis Σe^{2πimn/N} = 0 for m ≢ 0 (mod N).
- TP-M7 **How deep a null is at finite distance (worked, checked).** Two in-phase sources:
  relative depth on the dark hyperbola ≈ λ/(4R): −23.1, −32.3, −41.7, −52.1 dB at 3, 10, 30,
  100λ. N = 8 row at λ/2, first null cone: −7.7, −18.2, −30.2, −42.2 dB at 5, 20, 80, 320λ.
  Delay-and-subtract pair, source behind at r: |rear|/|front| ≈ 1/(2kr), independent of the
  spacing. 1 cm pair: r = 0.5 m, 200 Hz −11.7 dB (formula −11.3), 500 Hz −19.4, 1 kHz −25.3; r =
  1 m: −17.4, −25.3, −31.3 dB. [HP]
- TP-M8 **Silent points of a diffuse field.** Density k²/(4π) = π/λ² per unit area of a plane
  slice (Berry & Dennis 2000, citation to check); checked 3.07 per λ² by simulation (300 random
  plane waves, 20λ square) against 3.14; 1 kHz ≈ 27 per m², 200 Hz ≈ 1.07 per m². Net charge ≈ 0
  (615 + against 612 −, with the 3 left over crossing the window's edge).
- TP-M9 **Ring phase modes for a head-size ring** (a = 8.75 cm): the far field of mode m is
  ∝ J_m(ka sin θ)e^{imφ}; |J_m(ka)| for m = 0…3: 500 Hz (ka 0.80) 0.85, 0.37, 0.08, 0.01;
  1 kHz (1.60) 0.45, 0.57, 0.26, 0.07; 2 kHz (3.21) 0.32, 0.26, 0.48, 0.34. Orders up to about ka
  are usable: the flat-world version of M30's (ka + 1)². [HP]
- TP-M10 **Endfire fold, worked.** u = cos θ ≈ 1 − θ²/2 ⇒ first null arccos(1 − λ/L) ≈ √(2λ/L).
  N = 16 at λ/4 (L = 4λ), steered to endfire: first null 41.41° (arccos(1 − 1/4) = 41.41°,
  √(2λ/L) = 40.5°); broadside 14.48° (= arcsin(λ/L)); D 16.0 against 8.16.

---

## 6. Cases (TP-C)

- TP-C1 **The earcup pair with equal gains**: forced null at sin θ = c/(2fd), d = 18 cm: endfire
  at 953 Hz, 39.4° at 1.5 kHz, 28.4° at 2 kHz, 13.8° at 4 kHz. No equal-gain setting removes it;
  unequal gains remove it and give up the mirror symmetry. [HP]
- TP-C2 **(6, −5, 1) against (3, −7, 2)**: one beam, two arrays, winding 0 against 1.
- TP-C3 **Three speakers, spacing swept**: no exact silence at 0.5–0.86λ; at 0.865λ a pair of
  rings is born ~0.5λ from the axis beside the middle speaker; at λ there are two pairs. N = 3,
  4, 8 at λ/2: no silence within 40λ.
- TP-C4 **Three mic shapes under the same mismatch** (5 cm spacing, 2 kHz; one null steered at
  an interferer; random errors of 0.5 dB and 2° rms, the zero tracked as the errors grow):
  line: the null fills in to −28 … −53 dB and barely moves (≤ 4°); triangle (null 30° above
  the mics' plane): still exactly zero in 6 of 6 trials, moved 2–13°; tetrahedron (null at ear
  level): exactly zero in 4 of 6, moved 7–21° (in the other two the track ended at a −35 dB dip:
  the zero met a partner or the tracker lost it). The same errors on a 2 cm array at 1 kHz
  (kd = 0.37) throw the zeros 12–66° or off the sky: a small array's zeros are weak (the pattern
  is flat around them) and wander far. Protection is real but only against errors small
  beside the pattern's slope at the null. [HP]
- TP-C5 **A ring of 8 round a headband with one twist of phase**: a doughnut beam, deaf straight
  up at every pitch. And the first-order X + iY pair (sin θ e^{iφ}). [HP]
- TP-C6 **A 1 cm cardioid against a talker 0.5 m behind**: −11.7 dB at 200 Hz, −25.3 dB at
  1 kHz; at 1 m, −17.4 / −31.3 dB. (Against the textbook's −∞.) [HP]
- TP-C7 **N = 4 at d = 0.25…2λ, broadside and steered**: the covering table (TP-P7).
- TP-C8 **Flatland against our world**: N = 8 at λ/2, D 12.16 against 8; best first-order mix
  α = ⅓, D = 3 against α = ¼, D = 4.
- TP-C9 **A diffuse room at 200 Hz, 1 kHz and 4 kHz**: ~1, ~27 and ~430 silent points per m² of
  a slice (π/λ²); where an ear lands decides whether a tone vanishes. (4 kHz figure from the
  formula, π/(0.0858)² ≈ 427.)

---

## 7. Connections (TP-X)

- TP-X1 **Argument principle, Nyquist stability criterion, root locus**: counting roots by
  winding, next to the characteristic equation the viewer met in ODEs.
- TP-X2 **Minimum-phase filters and phase retrieval**: a magnitude response forgets which side of
  the circle each zero is on; crystallography's phase problem (X27) and homometric sets (Q67)
  are the same loss.
- TP-X3 **Linear-phase FIR type II**: an even-length symmetric filter has a forced zero at
  Nyquist and cannot be a high-pass. That is TP-P3 with the axis stood up (P44). [Dual]
- TP-X4 **Wave dislocations and vortices**: Nye & Berry (1974, check) on dislocations in wave
  trains; optical vortices and orbital angular momentum; acoustic vortex beams, acoustic
  tweezers and levitation (e.g. Marzo et al. 2015; check); knotted nodal lines in waves (Berry &
  Dennis 2001, optics experiments ~2010; check).
- TP-X5 **Poincaré–Hopf, the hairy-ball theorem's cousin**: a winding round the equator forces
  zeros in each hemisphere. VOR air-navigation beacons read bearing from a phase and have a
  "cone of confusion" overhead (check how it is described).
- TP-X6 **Archimedes' theorem is special to the 2-sphere**: the uniform projection holds only in
  3-D; in other dimensions the density of a projected direction is (1 − u²)^{(n−3)/2}.
- TP-X7 **Covering spaces and the wagon wheel**: the visible segment wrapped on the phase circle
  is a covering, and grating lobes are its sheets (X5).
- TP-X8 **Morse counting on the sky**: for a generic (non-symmetric) pattern on the sphere,
  #peaks − #saddles + #nulls = 2 (Euler characteristic). Lobes force saddles between them.
  (Theorem; no worked example computed yet.)
- TP-X9 **Speckle statistics (X18, P12)**: the zeros of a Gaussian random wave are its vortices,
  with density k²/4π.

---

## 8. Things to hear (TP-H)

- TP-H1 **Walking out along a null against along the beam**: the same tone, two walkers. The
  beam walker drops 6 dB per doubling of distance, the null walker 12 dB (N = 8 row: −18, −30,
  −42 dB relative at 20, 80, 320λ). The null is never silent, only ever quieter.
- TP-H2 **The forced deafness**: pink noise coming in at endfire to a mirror-symmetric even
  array at λ/2. Every taper the voice names (uniform, Hann, Chebyshev) leaves the same silence
  at the design pitch; switch to seven mics and it comes back. Also on the earcups: a side
  talker through equal gains, a notch at 953 Hz; tilt one gain by 3 dB and the notch fills.
  [HP]
- TP-H3 **The near talker behind a cardioid**: a voice at 3 m behind (nearly gone) against
  the same voice at 0.5 m behind (its bass back at about −12 dB). [HP]
- TP-H4 **The hole overhead**: a listener rising up the axis of a twisted ring: noise vanishes
  completely on the axis at every pitch; untwist it and the axis is the loudest place.
- TP-H5 **Two arrays, one beam**: a steady tone heard round (6, −5, 1) and (3, −7, 2) is the
  same everywhere. A click off-axis from a widely spaced version (taps a few ms apart) comes back
  in a different order of sizes: the phase winding heard as time order. (Whether listeners can
  tell the two clicks apart: unverified.)
- TP-H6 **Ears across a pinwheel**: a tone in a diffuse room while a head drifts through it;
  as one ear crosses a silent point, that ear's tone vanishes and the phase between the ears
  swings fast. (Perceived effect unverified; render binaurally and listen first.)

---

## 9. Transitions (TP-T)

- TP-T1 **The river floor touches down**: two speakers' dark valley (TP-P2), seen in dB, sinks
  but never reaches zero; a third speaker fades in and the valley floor touches zero at two
  points, which open into pinwheels (TP-P1). The two-source picture becomes the vortex picture
  without a cut.
- TP-T2 **Spin the slice**: the pinwheels of the plane slice, spun about the row's axis, trace
  rings (vortex rings); the camera pulls far back and the rings shrink to the array while the
  dark cones stretch outward as the only far-field trace (into P8's near-to-far ride).
- TP-T3 **Drag a bead through the circle**: on the Schelkunoff stage (P34), a zero is pulled
  out through the circle and the polar plot beside it does not move; the stage splits into the
  two arrays of TP-P5.
- TP-T4 **Wrap and unroll**: the rubber band round the drum (TP-P7) is cut and unrolled into
  P37's periodic row; the same covering seen as a row of copies or as a band wound round.
- TP-T5 **Squaring untwists**: the Möbius band of TP-P3 is cut down its middle line (the classic
  trick gives one long untwisted loop); on screen, squaring the pattern turns the twisted band
  into an ordinary ring (power is periodic), and the forced crossing becomes a touch-down on the
  polar plot.
- TP-T6 **The fibre lifts**: in TP-P6's ladder, one point of the segment lifts back into the
  circle it came from and the circle opens into a cone around the ear axis (into P112).
- TP-T7 **Shrink the loop over the pole**: the twisted ring's horizon circle with its turning
  phase is slid up the dome; it shrinks to a point overhead, and the point is dark (TP-P10).

---

## 10. Endings (TP-E)

- TP-E1 **Silence is the conserved thing**: the pinwheels of a field pair off and annihilate as
  the music settles, the last pair meeting in the dark; the ledger lines beside it: N − 1 zeros,
  net turn 0, nulls perfect only at infinity.
- TP-E2 **Un-gluing the sphere**: TP-P6 run backwards to the end: a headband with mics on three
  axes and a delay reads the whole sky. "Every axis you add un-glues one fold."
- TP-E3 **A gift of three dimensions**: flatland's D = 12.2 beside ours, exactly 8; the hat box
  glows; "half a wavelength is magic because we live in three dimensions."
- TP-E4 **The headphone rules in topological form** (each from a picture already seen): don't
  put nulling mics on one line; a near talker is never nulled better than about 1/(2kr); equal
  earcup gains are deaf at c/(2d) along the ear axis; a phase dial for direction is deaf
  overhead. [HP]
- TP-E5 **The room's skeleton**: the field of a café in domain colouring, a lattice of
  pinwheels, and the listener's beam threading between them toward one voice.

---

## 11. Crossings with other lenses (TP-K)

- TP-K1 **P14/P16's closing polygon on TP-P10's twisted ring.** On the ring's axis every element
  is at the same distance, so the chain is the regular N-gon of P16 at every frequency: the chain
  that closed only at special angles for a line closes for ever on the ring's axis. *Proves* that
  the forced hole is the roots-of-unity sum, and that geometry, not tuning, can make a silence.
- TP-K2 **Prob's speckle (P12, P30) on TP-P11's pinwheels.** The exponential intensity statistics
  have zeros at points, and the points are vortices, π per λ² of a slice. *Proves* "a random field
  is dark in places" as a count, and answers Q45 (a tone swelling and fading as you walk) with
  the exact silences inside it.
- TP-K3 **LA's round cloud (D17, P101) on TP-P7's rubber band.** Γ = I iff every sinc(kd m) is 0
  iff kd ∈ πℕ iff the band wraps evenly. *Proves* that "the noise cloud is round" and "the window
  covers the circle evenly" are the same statement; also why the LA argument breaks at 0.75λ.
- TP-K4 **Dual's axis that lies down (P44, D11) on TP-P3's Möbius band.** An even-length
  symmetric FIR filter is deaf at Nyquist for the same reason an even symmetric array is deaf at
  endfire at λ/2: the band's half twist. *Proves* a result in the viewer's signals course and an
  array fact with one picture.
- TP-K5 **Hear's null sweeper (P106) on TP-P9's surviving null.** The two-cardioid sweeper is a
  line, so a mismatch fills its null in; add a third mic off the line and the null becomes a
  point that only moves. And by TP-M7, a vacuum cleaner 0.5 m behind is never nulled past about
  1/(2kr). *Proves* two design rules for the headband from one stage. [HP]
- TP-K6 **Geo's projective fold (P114) and cone of confusion (P112) on TP-P6's ladder.** The
  fold and the cone are two rungs of one ladder of quotients, and a head turn (Wallach, X36) is a
  lift that un-glues the fibre by adding time.

---

## 12. Notes for the map (stay true)

- P2 / Q24 / H4 call the dark rivers "silence". For two in-phase sources there is no exact
  silence at any finite distance; the depth is ≈ λ/(4R) (−32 dB at 10λ). Say "almost silent,
  and darker the farther you go", or add a third source.
- P20 "a null is silent at every instant" holds in the far field only.
- H27 "the null landing" on a vacuum cleaner: if the interferer is within a metre or so, the
  null's depth is limited to about 1/(2kr) (−12 dB at 0.5 m, 200 Hz), even with perfect mics.
- M16's "N also at d = λ, 3λ/2" has a one-line reason: 2d/λ ∈ ℕ (TP-M4). It holds for any
  steering; at 0.75λ steered to 30° D falls to 3.20.

---

## Checks (NumPy, c = 343 m/s)

Scripts in the session scratchpad (not kept). What was computed:
- Möbius: random symmetric positive gains, N = 2, 4, 6, 8 at λ/2: endfire |AF| = 0 to machine
  precision; N = 7: 0.03–0.39 of peak. (1, 3, 1): min |AF| = 1.
- Zero reflection: (6, −5, 1), (3, −7, 2), (2, −7, 3), (1, −5, 6): equal |AF| at all ψ tested;
  windings 0, 1, (1), 2.
- Two in-phase sources 2.92λ apart (1 m at 1 kHz), on the r₂ − r₁ = λ/2 hyperbola: −23.1, −32.3,
  −41.7, −52.1 dB at 3, 10, 30, 100λ relative to 2/r; λ/(4R) = 0.083, 0.025, 0.0083, 0.0025.
- Vortex search (3-D point sources, 1/r, axisymmetric half-plane, plaquette winding):
  N = 3, 4, 8 at λ/2: none within 40λ; N = 3: first pair at d between 0.86λ and 0.87λ, at
  ρ ≈ 0.50λ; N = 3 at λ: 4; N = 4 at λ: 6; charges sum to 0.
- N = 8 row at λ/2, first null cone minimum (×r/N): −7.7, −18.2, −30.2, −42.2 dB at 5, 20, 80,
  320λ.
- Cardioid pair, 1 cm, source behind at r: matches 1/(2kr) within 0.4 dB (values in TP-M7).
- D across dimensions and spacings: values in TP-M5 and TP-P7.
- Far-field sky of random 5-mic clusters (~λ across, random complex weights): +/− vortex counts
  6/6, 7/7, 4/4, 9/9; polar-cap windings 0.
- Random 2-D wave (300 plane waves), 20λ × 20λ: 3.07 vortices per λ² (theory 3.14).
- Endfire N = 16 at λ/4: first null 41.41°, broadside 14.48°; D 16.00 and 8.16.
- Narrowband check (corrects a tempting claim): a fixed-weight line array's null is *not* lost
  when the frequency changes; the zero stays on the circle and the null slides in angle
  (sin θ ∝ 1/f), exactly as phase steering squints (P80). Fragility comes from the weights
  (mismatch), not from frequency.
- Mismatch survival (TP-C4): 3 mics on a line, in a triangle, 4 in a tetrahedron; min-norm
  weights with unit response ahead and one null; errors 10^(s·g/20)·e^{i s·φ}, g ~ N(0, 0.5 dB),
  φ ~ N(0, 2°), s stepped 0 → 1 in 40 steps with the zero followed by local minimisation over
  the sphere. Results as quoted in TP-C4 (6 trials each).

## Round two: builder

### Round 2, lens: computer scientist / builder (a fresh outsider)

The question this lens keeps asking: **what computes this, and what does it cost to run?**
The map has the physics of the sum Σ wₙ e^{inψ} from every side, but no machine that
evaluates it: nothing about samples, a clock, a program, a latency budget, search, learning,
or bits. A directional headphone is that sum running on four sample streams in a couple of
milliseconds. This file adds only what the map lacks. Ids are prefixed `CS-`; map ids are
cited where an idea builds on one. **[HP]** = directly useful for the headphones.

Numbers were computed with NumPy (c = 343 m/s, fs = 48 kHz unless stated); the scripts are in
`round2/builder_checks/cs1.py … cs8.py` (one per topic, named in brackets). "(check)" marks
history or product facts not computed here.

Bridges this lens needs (introduce before use, cheap): **a sample** ("the computer measures
the pressure 48 000 times a second; one measurement is a sample", one phrase, the Signals
course has it); **a delay line** (a list you read from further back); **gradient descent**
(built from the ODE course: "roll downhill" is dw/dt = −∇J, a first-order linear ODE when J
is a quadratic bowl); **Euler's step** (one line: replace dt by a small finite step);
**argmax** (one phrase: "the direction where the output is loudest").

---

## 1. Opening questions (CS-Q)

- CS-Q1 **The one-line program.** Your laptop receives four streams of 48 000 numbers a second
  from four mics on two earcups. Write the program that outputs only the voice in front. How
  many lines? (One: y[n] = Σₘ Σₖ hₘ[k] xₘ[n − k]. The whole video is about choosing the h's.)
  [HP]
- CS-Q2 **Faster than sound crosses your head?** Sound takes 0.52 ms to cross 18 cm of head
  and 5.8 ms to come from a talker 2 m away. Your headphones must hear, decide and replay in
  about 2 ms. Predict: is that enough time to compute a beam? (Yes, easily: 4 mics × 64 taps is
  12.3 million multiply-adds a second; the limit is waiting, not computing; see CS-P1.) [HP]
- CS-Q3 ★ **Round to 2 or to 3?** A cardioid from a 2 cm pair needs the rear mic delayed by
  2.80 samples. Computers delay by whole samples. Round to 3, or to 2: which pattern do you get?
  (Neither is a cardioid: 3 gives no null at all (D 2.90, rear 29 dB down); 2 gives a null at
  135.6° and D 3.48, a better D than the cardioid's 3.) [cs1] [HP]
- CS-Q4 ★ **Find the talker by brute force.** Point the beam in every direction, one after
  another, and keep the loudest. What shape is the map of "loudness against where I pointed",
  and why is it the beam pattern itself, mirrored? (For one source |a(θ)ᴴa(θₛ)|² is symmetric
  in θ and θₛ, checked exactly for 8 mics at λ/2.) [cs5] [HP]
- CS-Q5 **Let it learn.** Give the headphones one rule: "make your output as quiet as possible,
  but never change the sound from the front." Start them as an omni. What do they become, and
  how fast? (A 2 cm pair with −20 dB mic hiss learns D = 3.83, the optimum is 3.85, in about
  twenty snapshots.) [cs4] [HP]
- CS-Q6 **Store the weights in 8 bits.** The superdirective 4-mic weights are numbers like
  36 + 56i and −33 − 58i. Round them to 8-bit integers: what happens to the beam? (D 15.8 → 2.7
  for 2 cm spacing; at 16 bits it holds at 15.8.) [cs3] [HP]
- CS-Q7 **Two earbuds, two clocks.** True-wireless earbuds each run their own 48 kHz clock,
  20 parts per million apart. After one minute, where does the beam made from both ears point?
  (Nowhere real: they have slipped 1.2 ms, more than the 0.52 ms any sound can take to cross the
  head.) [cs5] [HP]
- CS-Q8 **How long to learn a room?** Before the headphones can null the café, they must
  measure it. How many snapshots of four mics is enough? (About 2N: 5 snapshots cost 3 dB, 40
  cost 0.3 dB; at 750 snapshots a second per frequency band, a twentieth of a second.) [cs6] [HP]
- CS-Q9 **Direction, yes; distance?** An 18 cm headband can aim at a talker 1 m away. Can it
  tell whether they are 1 m or 20 m away? Predict. (No: at 8 kHz, a beam focused at 20 m still
  catches 96% of the power of one focused at 1 m. A 1.37 m array at 4 kHz can: its focus at 3 m
  is half-power from 2.1 to 5.3 m.) [cs5, cs8]
- CS-Q10 **Is there a beamformer in your brainstem?** Your two ears send spike trains along
  nerves of different lengths to rows of neurons that fire when two spikes arrive together. Is
  that a delay-and-sum array searching for the loudest direction? (Jeffress 1948; found in the
  barn owl; check details.)
- CS-Q11 **An array made of time.** Turn your head 30° while a sound plays: each ear moves
  4.5 cm. Did you just build a second array without adding a microphone? (Synthetic aperture;
  Wallach's head turn.) [cs6] [HP]
- CS-Q12 **Each bit is 6 dB.** A superdirective beam multiplies the mics' hiss by 1/WNG. How
  many bits of your 16-bit converter does a WNG of −46 dB eat? (7.6 bits: each 6.02 dB is one.)
  [cs3] [HP]
- CS-Q13 **Late is a filter.** The processed sound reaches your eardrum 1 ms after the sound
  that leaks round the cup. Is that just "a bit late", or does it change the timbre? (It is a
  two-element array in time: notches at 0.5, 1.5, 2.5 kHz.) [cs6] [HP]

---

## 2. Destinations (CS-D)

- CS-D1 ★ **A directional headphone is one line of code**, filter-and-sum
  y[n] = Σₘ Σₖ hₘ[k] xₘ[n − k], equivalently one dot product per frequency band,
  Y(f) = w(f)ᴴx(f). Every result in the video is a rule for choosing the h's (delays from the
  staircase, weights from Γ⁻¹a, loading from the hiss); its running cost is trivial (≈ 12 MMAC/s)
  and its real limit is latency (causality: wait for the last mic, L/c) and precision. [HP]
- CS-D2 ★ **Listening and finding are one computation run two ways.** Fix the beam and move the
  source: a beam pattern. Fix the source and move the beam: a search map. They are the same curve
  mirrored, so a source is found by an argmax, located only as finely as the beam is narrow, and
  a quiet talker under a loud one's sidelobe is found by nulling the loud one first (deflation).
  [HP]
- CS-D3 ★ **Learning is an ODE.** An adaptive beamformer is gradient flow on a quadratic bowl,
  dw/dt = −μP R w, so w(t) = w* + Σ cᵢ e^{−μλᵢt} vᵢ: the course's x' = Ax solved by
  eigenvectors. The noise matrix's thin directions (the multipoles that cost hiss, P103) are
  also the slow ones to learn (eigenvalue ratio 2320 for 3 mics 1 cm apart at 1 kHz); mic hiss
  both speeds them up and stops them at the diagonally loaded answer: loading is what the
  learner finds on its own. [HP]
- CS-D4 **Precision is the hidden budget, and it is one budget.** Hiss, wind, gain mismatch,
  weight rounding, converter bits and clock slip are all errors uncorrelated between mics, and
  each is multiplied by 1/WNG. A big delay-and-sum array shrugs them off (0.5 dB errors fill an
  8-mic null only to −34 dB); a superdirective one is a precision instrument (8-bit weights:
  D 15.8 → 2.7). A sample of time is 7.1 mm of position. [HP]
- CS-D5 **Small apertures know direction, not distance.** Range needs the wavefront's curvature
  across the array (sag L²/8r against λ); a head-sized device cannot measure it, a room-sized one
  can. [HP]

---

## 3. Central pictures (CS-P)

Each: **fills / moves / proves**.

- CS-P1 ★ **The whole machine (end to end)** [HP]. *Fills:* a top-down room on midnight black,
  a talker (warm hue) and three babblers; wavefront rings crossing the room to a head with four
  mic dots, two per earcup; from the dots, four sample streams drop as lollipop trains in each
  mic's hue, run through delay boxes (a short row of FIR tap bars), weight dials, one Σ node,
  and into the ear canal; along the bottom a latency ruler in ms: air 5.8 ms (2 m), block 0.67 ms
  (32 samples), fractional delay 0.08 ms, causality wait 0.06 ms (cup pair) or 0.52 ms
  (cross-head), converters (codec dependent, check). *Moves:* the viewer's "look" dial turns;
  delays and weights retune; the output trace changes from babble to the talker; the ruler stays
  under ~2–3 ms; the code line y[n] = Σₘ Σₖ hₘ[k] xₘ[n − k] writes itself beside the Σ node,
  each symbol lighting its box. *Proves:* the video's sum is a machine; 2 ms of processing is the
  same as standing 0.69 m farther away (343 m/s × 2 ms); computing is cheap, waiting is not.
- CS-P2 ★ **The clicking dial: a sampled array** [HP]. *Fills:* the 2 cm pair magnified, the
  axis between them ruled in sample ticks (20.8 µs = 7.1 mm each), a polar plot beside. *Moves:*
  the steering dial can only land on ticks: the beam jumps between five directions (44.4°, 69.1°,
  90°, 110.9°, 135.6°; endfire is unreachable); the cardioid's 2.80 samples is rounded to 3 (no
  null, D 2.90) and to 2 (null at 135.6°, D 3.48); then a fractional-delay filter (a windowed sinc
  whose taps slide under the stream) turns the dial smooth. *Proves:* a sampled array is a
  quantised array; a fractional delay is interpolation; linear interpolation keeps the cardioid's
  front/back above 47 dB up to 2 kHz but only 13 dB at 8 kHz, while a 4-tap Lagrange keeps 28 dB
  and an 8-tap windowed sinc 45 dB there. [cs1, cs2]
- CS-P3 ★ **The search map (steered response power)** [HP]. *Fills:* a polar plot centre stage,
  a talker dot on the rim; a second curve in a different hue, "output power against where I
  point". *Moves:* first the beam is fixed and the talker walks (the beam pattern); then the
  roles swap, the talker stays and the beam sweeps, and the same curve draws itself mirrored
  about the talker; a cursor climbs to the argmax; a second talker adds a second peak; a quiet
  third talker sits under the first one's sidelobe, invisible, until a null is placed on the
  loudest peak and the map is redrawn: the third peak surfaces (deflation). *Proves:* localization
  is beamforming backwards; search resolution = beamwidth, so a device can tell apart about D
  talkers; sidelobes are false peaks; deflation finds faint sources (radio astronomy's CLEAN).
- CS-P4 ★ **Rolling to the null: the learner as an ODE** [HP]. *Fills:* the weight plane of P100
  tilted back so the output power wᴴRw becomes a height: a glowing quadratic bowl, the constraint
  wᴴa = 1 a line across it; a small polar plot in a corner, a vacuum cleaner behind the listener.
  *Moves:* a bead starts at the delay-and-sum point and rolls downhill along the line; beside it
  its distance to the bottom is drawn against time and fits e^{−μλt}; the polar plot's null
  swings onto the cleaner as the bead settles. With three mics the bowl has two downhill
  directions, one steep (dipole) and one almost flat (quadrupole): the bead drops fast, then
  crawls (curvatures 0.088 and 3.8 × 10⁻⁵, ratio 2320); add −30 dB hiss and the flat floor tilts
  (ratio 85), −20 dB (ratio 9.7), and the bead stops short of the knife-edge optimum.
  *Proves:* adaptive beamforming is the linear ODE dw/dt = −μPRw from the viewer's course,
  solved by eigenvectors; time constants are 1/(μλᵢ); the costly directions are the slow ones;
  hiss is diagonal loading. [cs4]
- CS-P5 **The tower of bins (one beamformer per frequency)** [HP]. *Fills:* the four streams
  cut into short frames and transformed; 257 tiny polar plots stacked up a vertical frequency
  axis like the floors of a tower, fat red at the bottom, slim violet at the top, each floor
  with its own four weight dials and its own small 4 × 4 noise matrix Γ(f) beside it (all ones at
  the bottom, the identity near λ/2, aliased above). *Moves:* the tower turns slowly; a "frame
  length" dial: 64 samples (1.3 ms, floors 750 Hz apart, few and coarse) to 512 (10.7 ms, 94 Hz,
  fine); then the "constant width" switch picks which mics each floor uses, so the 8 kHz floor
  (central 4 mics, 2.14 cm) and the 4 kHz floor (every other mic, 4.28 cm) carry the identical
  pattern. *Proves:* a wideband beam is many narrow ones (the Fourier view the viewer already
  has); fine frequency resolution costs latency (uncertainty, Δt·Δf); true delay is a phase
  linear in the bin; a beam can be made the same at every pitch only by choosing mics per octave,
  and a headband runs out of room after about two octaves. [cs6]
- CS-P6 **The neuron** . *Fills:* a perceptron diagram: four inputs (mic dots), four complex
  weights as arrows, a Σ, a |·|² ; its "tuning curve" drawn by sweeping the input direction is
  the beam pattern. *Moves:* eight such neurons side by side become a layer whose weight matrix
  lights up as the DFT matrix (P69); their outputs feed an argmax (CS-P3); then the diagram
  morphs into Jeffress's picture: two axons entering a row of coincidence neurons from opposite
  ends, each neuron's position a delay, the row's brightest neuron the direction. *Proves:* a
  beamformer is a single linear neuron, a beam bank a layer, localization an argmax; the owl's
  brainstem built the same circuit (check details).
- CS-P7 **Bits fall off the weights** [HP]. *Fills:* the superdirective weight bars of P104 to
  scale (2 cm: |w| up to 67; 1 cm: 534), each with its binary digits as a column of lit cells;
  the pattern beside; and the unit circle of P34 with the three roots crowded inside the visible
  arc (±21° at 1 kHz, 2 cm). *Moves:* a bit-depth dial 24 → 16 → 12 → 8: at 16 bits nothing
  happens, at 8 bits the low bits go dark, the roots jump off the circle (|r| 1.09, 1.15, 0.78)
  and the pattern balloons (D 15.8 → 2.7); the same dial on a delay-and-sum weight set changes
  nothing visible. Then the converter: a 16-bit ruler whose bottom 7.6 bits sink under the hiss
  that a WNG of −46 dB lifts. *Proves:* error sensitivity is 1/WNG; superdirectivity is a
  precision instrument; clustered roots are fragile (root sensitivity); one bit per 6 dB.
  [cs3, cs8]
- CS-P8 **Two clocks drift apart** [HP]. *Fills:* two earbuds, each with its own sample grid
  ticking like a metronome, the cross-head beam drawn in front of the head as a cone. *Moves:* the
  grids slip one sample every 1.04 s (20 ppm); each slip swings the look direction 2.3°
  (about 1° every 0.46 s); after a minute the slip is 1.2 ms, beyond the 0.52 ms maximum, and the
  cone closes into nothing (cos θ > 1: the invisible region of P37); a wire through the headband
  joins the clocks and the cone holds. *Proves:* a time error is a position error (c·Δt = 7.1 mm
  per sample); cross-head beams need one clock; a cup pair on one converter chip is immune.
  [cs5]
- CS-P9 **Learning the room snapshot by snapshot** [HP]. *Fills:* a 4 × 4 heat map of the
  estimated noise matrix R̂, filling in like a long exposure; the MVDR pattern computed from it;
  an SINR-loss meter. *Moves:* snapshots arrive; the pattern wobbles then settles; the meter
  reads −4.0 dB at K = 4, −3.0 at 5, −1.8 at 8, −0.33 at 40 (Monte Carlo matches
  (K − N + 2)/(K + 1) to 0.1 dB). *Proves:* a data-driven beam needs about 2N snapshots; at 750
  snapshots a second per band, 40 take 53 ms; only if the room holds still and the target is
  silent while it learns (otherwise it learns to cancel the target). [cs6]
- CS-P10 **The commutator ring (an array made of motion)** [HP]. *Fills:* eight mics on a
  headband circle (r = 9 cm), a switch hopping round them, the selected mic's signal phase
  against the centre drawn as a moving dot on a phase dial. *Moves:* the hop makes a virtual mic
  that circles the head; its phase traces a sine of amplitude kr (0.82 rad at 500 Hz, 1.65 rad at
  1 kHz, 6.6 rad at 4 kHz, which wraps), and the sine's phase is the source's bearing; the source
  moves and the sine slides. Variant: one ear on a turning head; for a source at 30° front, a 10°
  turn drops the ITD from 261 to 176 µs; a source at 150° behind would rise. *Proves:* motion
  turns one sensor into an array (time traded for space); a head turn is a synthetic aperture
  (Wallach); pseudo-Doppler radio direction finders work this way; the 4 kHz wrap is aliasing
  again. [cs6]
- CS-P11 **Focus without range** [HP]. *Fills:* the forward axis in front of a head, with a
  focused beam (spherical delays) drawn as a bright spot on it; a power-against-range bar. *Moves:*
  the focus point walks out from 0.2 m to 20 m; for the 18 cm headband the bar hardly moves (0.96
  of peak at 20 m at 8 kHz, 0.999 at 1 kHz); swap in the 1.37 m demo array at 4 kHz focused at
  3 m and the bar becomes a hump from 2.1 to 5.3 m. *Proves:* distance needs the wavefront's sag
  across the aperture; the headband is a direction finder, not a range finder. [cs5, cs8]
- CS-P12 **The leak and the beam, a two-tap array in time** [HP]. *Fills:* the ear canal
  receiving two copies: the passive leak round the cup (now) and the processed beam (τ later),
  drawn as two arrows at each frequency on a small phasor dial, and the spectrum at the eardrum.
  *Moves:* a latency dial 0.5 → 5 ms; the second arrow turns 2πfτ, the comb's notches slide down
  (1 ms: 0.5, 1.5, 2.5 kHz; 5 ms: every 200 Hz from 100 Hz); a leak-level dial deepens or flattens
  the ripple (leak −10 dB: 5.7 dB ripple; −20 dB: 1.7 dB, from the headphone notes). *Proves:*
  latency is a comb filter, the first picture of the video (two sources, P2/P10) inside the
  ear; a short delay or a quiet leak, pick one. [cs6]

---

## 4. Ways of seeing (CS-W)

- CS-W1 **The beamformer as a program**: delays are buffer indices, weights are multiplies, the
  sum is a loop; a beam bank is a matrix-vector product; per band it is one dot product. [HP]
- CS-W2 **The beamformer as a neuron**: beam pattern = tuning curve (receptive field); a bank =
  a layer; localization = argmax; training = gradient descent; the DFT fan = a layer with
  orthogonal weights. (Analogy only: attention scores in a transformer are dot products of a
  query with keys, a beam pattern over keys.)
- CS-W3 **Delay as interpolation**: a fractional delay is resampling between samples; the ideal
  kernel is a shifted sinc; linear interpolation is a 2-tap low-pass (−0.76 dB at 8 kHz for
  0.8 of a sample), which is why it fails high. [cs2]
- CS-W4 **One error budget**: hiss, wind, gain mismatch, weight rounding, converter bits and
  clock jitter are each "independent noise per mic", and the beam multiplies every one by
  ‖w‖²/|wᴴa|² = 1/WNG. [cs3] [HP]
- CS-W5 **Localization as optimisation**: the search map is a non-convex landscape; sidelobes
  are local maxima, grating lobes are exact ties (no algorithm can break them), and the grid
  needs only about D look directions (one per beamwidth; finer is wasted work). [HP]
- CS-W6 **Adaptation as dynamics**: weights are a state, the noise matrix is the system matrix,
  the step size is Euler's step: discrete LMS is Euler's method on dw/dt = −μPRw, stable only
  for μ < 2/λ_max, the stability rule of explicit Euler from the ODE course. [cs4]
- CS-W7 **Newton = whitening = recursive least squares**: multiplying the gradient by R⁻¹
  makes every eigen-direction equally fast (all modes converge in ~2N steps); that R⁻¹ is the
  whitening of P101. The best beam and the fastest learner use the same matrix. [HP]
- CS-W8 **Time is position**: every clock or delay error δt is a microphone moved by c·δt
  (20.8 µs ↔ 7.1 mm); calibration and synchronisation are the same job as building the array
  accurately.

---

## 5. The math (CS-M)

- CS-M1 **Filter-and-sum**: y[n] = Σₘ Σₖ hₘ[k] xₘ[n − k]; per frequency Y = Σₘ Hₘ(f)Xₘ(f) =
  w(f)ᴴx(f) with wₘ = conj Hₘ(f); a delay τ is e^{−i2πfτ}; a fractional delay
  hₘ[k] = sinc(k − fsτ)·window. Worked: 2 cm endfire pair, τ = d/c = 2.80 samples; integer
  delays reach cos θ = 0.357m (m = −2…2): 135.6°, 110.9°, 90°, 69.1°, 44.4°; rounded cardioid
  α = cT/(cT + d): T = 2 → α 0.417, D 3.48, null 135.6°; T = 3 → α 0.517, D 2.90, no null.
  [cs1] [HP]
- CS-M2 **Steered response power and its symmetry**: P(θ) = w(θ)ᴴR w(θ); one source,
  R = aₛaₛᴴ, P(θ) = |a(θ)ᴴaₛ|² = |aₛᴴa(θ)|²: the search map equals the beam pattern steered at
  the source. GCC-PHAT for a pair: divide the cross-spectrum by its magnitude, keep only phase,
  invert: a sharper peak (speech-band noise, 18 cm pair, source at 40°: half-width 289 µs →
  151 µs; peak 338.5 µs, true 337.3 µs, angle 40.2°). Timing needed per degree at broadside:
  18 cm, 9.2 µs = 0.44 samples (the ear's ~10 µs!); 2 cm, 1.02 µs = 0.049 samples, so a cup
  pair must interpolate the correlation peak. [cs5, cs7] [HP]
- CS-M3 **LMS as an ODE**: minimise J(w) = wᴴRw subject to aᴴw = 1; projected gradient flow
  dw/dt = −μPRw, P = I − aaᴴ/‖a‖²; w(t) = w* + Σᵢ cᵢe^{−μλᵢt}vᵢ (eigenvalues of PRP on the
  constraint plane); LMS replaces R by one snapshot xxᴴ and dt by a step (Euler). Two-mic form
  (back-to-back cardioids, P106): dβ/dt = −μ(E|C_B|²β − E[C_F C_B*]) ⇒
  β(t) = β* + (β₀ − β*)e^{−μE|C_B|²t}, the integrating factor written beside it. Worked: 2 cm
  pair, 1 kHz, endfire, diffuse noise + −20 dB hiss: learned D 3.83 vs optimum 3.85 at WNG
  −8.5 dB, time constant ≈ 21 snapshots at μ = 0.5. 3 mics 1 cm: mode curvatures 0.088 and
  3.8 × 10⁻⁵ (ratio 2320); with −30 dB hiss ratio 85, −20 dB 9.7. [cs4] [HP]
- CS-M4 **Learning from K snapshots**: R̂ = (1/K)Σ xₖxₖᴴ; MVDR from R̂ loses on average
  (K − N + 2)/(K + 1) of the best SINR (Reed–Mallett–Brennan; target absent while learning).
  Worked N = 4 (Monte Carlo, 3000 trials): K = 4 −4.0, 5 −3.0, 8 −1.75, 16 −0.83, 40 −0.33 dB,
  all within 0.02 dB of the formula. [cs6] [HP]
- CS-M5 **Error sensitivity**: independent per-mic errors of power σ² add output power σ²‖w‖²
  against signal |wᴴa|², i.e. σ²/WNG; bits lost = −WNG(dB)/6.02 (−16 dB: 2.7 bits; −32: 5.3;
  −46: 7.6). Worked: 8 mics at λ/2, 0.5 dB rms gain errors: the first null fills to −34.0 dB
  (σ²/N predicts −33.8); 1 cm cardioid at 500 Hz with a 0.5 dB error: front/back 10.5 dB (rear
  residue 0.056 against front 0.183). 4-mic endfire optimum at 1 kHz, 2 cm (D 15.8, WNG −40 dB):
  12-bit weights D 15.7, 8-bit 2.7; at 1 cm (D 16.0, WNG −58 dB): 16-bit 15.9, 12-bit 9.7,
  8-bit 7.1. [cs3, cs8] [HP]
- CS-M6 **Clocks**: slip after time t is (Δf/f)·t; 20 ppm at 48 kHz slips one sample per 1.04 s;
  angle error of an 18 cm broadside pair per sample: arcsin(cΔt/d) = 2.3°; 1° after 0.46 s;
  1.2 ms after 60 s > d/c = 0.52 ms. [cs5] [HP]
- CS-M7 **Latency arithmetic**: causality forces a bulk delay of at least the aperture's travel
  time L/c (2 cm 0.058 ms, 15 cm 0.44 ms, 18 cm 0.52 ms) plus half the interpolator length
  (8 taps ≈ 0.08 ms) plus one block (32 samples 0.67 ms) plus converters (check); leak + late copy
  = 1 + g e^{−i2πfτ}, notches at (m + ½)/τ; frame length vs bin width fs/Nfft (64: 1.3 ms,
  750 Hz; 128 at 16 kHz: 8 ms, 125 Hz; 512 at 48 kHz: 10.7 ms, 94 Hz). [cs6] [HP]
- CS-M8 **Ring phase modulation**: a mic at angle φ on a ring of radius r sees phase
  kr cos(φ − θₛ); hopping round the ring traces a sine whose phase is θₛ; unambiguous only while
  kr < π (r = 9 cm: below ~1.9 kHz). [cs6]

---

## 6. Cases (CS-C)

- CS-C1 Sample rate as resolution: 48 kHz (7.1 mm, a 2 cm pair spans 2.8 samples, 5 integer
  directions) vs 192 kHz (1.8 mm, 11.2 samples). [cs1] [HP]
- CS-C2 A wired headband (one clock, cross-head beams possible) vs true-wireless earbuds (two
  clocks: per-ear pairs only, unless they re-synchronise continually). [cs5] [HP]
- CS-C3 Float DSP vs 8-bit microcontroller: delay-and-sum works on both; the superdirective
  4-mic beam needs ≥ 12–16-bit weights. [cs3] [HP]
- CS-C4 Search-and-listen devices: a smart-speaker ring (search the wake word's direction, then
  beam), a conference ceiling array tracking the talker, an acoustic camera (search over a 2-D
  grid = an image). [HP]
- CS-C5 Learning with and without the target talking: noise-only training reaches the RMB
  curve; training while the target talks, with a slightly wrong steering vector, teaches the
  beam to null the target (signal cancellation; magnitude check) — hence "freeze while the
  talker speaks". [HP]
- CS-C6 Big machines: 1000-microphone arrays (MIT LOUD, 1020 mics, check), radio telescopes
  that beamform in software (LOFAR, SKA, check): the same one line at petabit rates.
- CS-C7 Two frame lengths for a hearing device: 64 samples at 48 kHz (1.3 ms, coarse 750 Hz
  bands, fine for 4 mics) vs 512 (10.7 ms: fine bands, audible lateness). [cs6] [HP]
- CS-C8 Three talkers, four mics: one beam and three nulls, the full budget N − 1; a fifth
  talker cannot be nulled. [HP]

---

## 7. Connections (CS-X)

- CS-X1 Jeffress's delay-line coincidence model (1948) and the barn owl's nucleus laminaris
  (Carr and Konishi, 1990; check): the brain's steered response power.
- CS-X2 Neural beamformers: a network estimates which time-frequency bins are speech, those bins
  give R for speech and noise, and MVDR does the rest (mask-based beamforming, ~2016, check).
- CS-X3 Gradient descent on a quadratic = a linear ODE; LMS (Widrow–Hoff 1960) = stochastic
  Euler; RLS = Newton = whitening; explicit-Euler stability μ < 2/λ_max.
- CS-X4 CLEAN (Högbom 1974, radio astronomy, check) and matching pursuit: find the brightest
  peak, subtract its beam, repeat = deflation in the search map.
- CS-X5 Pseudo-Doppler and Watson-Watt radio direction finders; synthetic-aperture radar and
  sonar; Wallach's head turn (1940).
- CS-X6 Clock synchronisation (word clock in studios, PTP on networks, GPS time); fractional
  delay and the Farrow structure (polyphase interpolation).
- CS-X7 Floating vs fixed point, Wilkinson's polynomial (clustered roots are ill-conditioned),
  condition number as "bits lost".
- CS-X8 Tracking: a Kalman filter on the search map's peak for a walking talker; an IMU feeding
  the steering so the beam holds still in the room while the head turns. [HP]

---

## 8. Things to hear (CS-H)

- CS-H1 **The latency comb**: a voice through leak + processed copy at 0.5, 1, 2, 5 ms delay,
  leak at −10 dB: a hollow flange whose notches slide down as latency grows; then leak at −30 dB:
  almost gone. [HP]
- CS-H2 **The clicking dial**: a talker walking round a 2 cm pair whose look can only take five
  integer-delay settings: the voice jumps in and out; switch on fractional delay: it follows
  smoothly. [HP]
- CS-H3 **The learner converging**: a voice in front, a vacuum cleaner behind; the adaptive beam
  starts omni and the cleaner fades in about a tenth of a second (fast mode); with three mics, a
  low hum from the side fades much later (slow mode), time compressed and said so. [HP]
- CS-H4 **Bits falling off**: the voice through the 4-mic superdirective beam at 16 bits
  (babble low), then 12, then 8: the babble pours back in. [HP]
- CS-H5 **Two clocks**: a cross-head beam on a talker while the earbuds' clocks slip (a minute
  compressed into ten seconds): the talker drifts off and a neighbour drifts in. [HP]
- CS-H6 **The sonar sweep**: the search beam sweeps round a party; output power sonified as a
  soft tone whose loudness follows; it swells at each talker; after deflation a faint fourth
  talker's swell appears. [HP]
- CS-H7 **The ring**: a tone heard through a commutated 8-mic ring: a wobble whose phase shifts
  as the source walks round.

---

## 9. Transitions (CS-T)

- CS-T1 The chain of arrows (P14) becomes the program: each arrow is one multiply wₙxₙ, laying
  them tip to tail is the loop's +=, and the code line writes itself under the chain.
- CS-T2 Beam pattern → search map: the two dots swap roles (source stops, beam starts moving)
  and the curve redraws itself mirrored, without a cut.
- CS-T3 The weight-plane ellipse (P100) tilts back into a 3-D bowl (the quadratic form becomes
  height); a bead drops in; its track unrolls into the e^{−t} plot of the ODE course.
- CS-T4 The delay-and-sum tapes (P75) zoom into one tape until its sample lollipops show; the
  needed delay lands between two samples and the interpolation kernel slides in.
- CS-T5 The angle × frequency beam map (P45) is sliced into rows; each row lifts into a polar
  plot and the plots stack into the tower of bins.
- CS-T6 The towering weight bars of P104 zoom into one bar, which becomes a column of binary
  digits; the low digits go dark one by one.
- CS-T7 Zoom out from the cardioid builder (P90): the two dots become one earcup, the earcup a
  head, the head a room, and the machine of CS-P1 assembles around it.

---

## 10. Endings (CS-E)

- CS-E1 **The program**: the video collapses into about ten lines of pseudocode (frame → bins;
  search the map; pick the look; w = (Γ + μI)⁻¹a; learn R while the talker is silent; null the
  loudest; common gain to both ears; out in ≤ 2 ms); each line lights the picture it came from.
  "That is the whole headphone." [HP]
- CS-E2 **The cocktail party played as an algorithm**: a party seen from above; the device
  searches (peaks rise), the person looks (the beam lands), three nulls deflate the three
  loudest neighbours, the learner settles, one voice steps forward; a meter per step in dB;
  honest numbers (a few dB below ~1 kHz). [HP]
- CS-E3 **The brain did it first**: the machine of CS-P1 morphs into the owl's delay lines and
  coincidence neurons; "your brainstem runs the search map; the headphone is a second one you
  can program". 
- CS-E4 **The spec sheet**: the ledger rewritten as the builder's requirements: aperture and
  frequency → D; mic hiss → WNG floor; 0.5 dB matching; ≥ 16-bit weights for superdirective
  beams; one clock; ≤ 2–3 ms; ~2N snapshots to learn. The viewer could now write it. [HP]
- CS-E5 **Run backwards once more**: the learned listening weights, played out of the same
  positions as speakers, would throw a beam back at the talker (reciprocity, P82): finding,
  listening and speaking are one dot product read three ways.

---

## 11. Crossings (CS-K)

- CS-K1 **Builder's learning bowl on LA's eigen-cliff (P102, P103) and whitening (P101).** The
  bowl's curvatures are the noise matrix's eigenvalues: the plateau directions are learned at
  once, the cliff directions (the multipoles that cost hiss) crawl. Whiten the bowl with R^{−½}
  and it becomes round: every direction learns equally fast (Newton, RLS), and the bottom is the
  matched filter. *Proves:* the optimal beam and the optimal learner use the same matrix, and the
  noise bill and the learning time are one number, 1/λ_min. [HP]
- CS-K2 **Builder's search map on Prob's speckle (P12) and extremes (W20).** In a reverberant
  room the search map is speckle with true talkers on top; the tallest of M ≈ D false peaks is
  about ln M times the mean, which sets the threshold for "there is a talker here". *Proves:*
  detection needs peaks well above ln D × the floor; a small array (few cells) is fooled less
  often but resolves less. [HP]
- CS-K3 **Builder's clock slip on Geo's cone of confusion (P112) and the window (P37).** Each
  slipped sample turns the cross-head pair's cone by about 2.3°; once the slip passes d/c the
  cone needs cos θ > 1 and leaves the window of real directions. *Proves:* time error is steering
  error, and too much of it steers the beam into directions that do not exist. [HP]
- CS-K4 **Builder's latency comb on Dual's image source (P10).** The leak and the processed copy
  are a source and its image: a latency τ is a mirror c·τ/2 away (1 ms: 17 cm, about a head).
  *Proves:* the headphone's own lateness is the two-source comb of the video's opening, heard
  inside the ear. [HP]
- CS-K5 **Builder's rounded weights on Ana's Schelkunoff circle (P34, P35).** The superdirective
  roots crowd inside the visible arc (−12°, 3.8°, 17.2° within ±21° at 1 kHz, 2 cm); 8-bit
  rounding throws them off the circle (|r| 1.09, 1.15, 0.78) and the exact nulls vanish.
  *Proves:* superdirective fragility is root sensitivity of clustered roots (Wilkinson), the same
  fact as 1/WNG seen on the circle. [cs8] [HP]

---

## 12. For the headphones (builder's checklist, all computed above)

- Fractional delays: linear interpolation is enough below ~2 kHz; use a 4–8-tap interpolator
  for the cup pairs up to 8 kHz (front/back 28–45 dB at 8 kHz vs 13 dB linear).
- Integer-sample shortcut for a 2 cm pair at 48 kHz: T = 2 samples gives a supercardioid-like
  pattern (D 3.48, null 135.6°) with no interpolator at all.
- One clock for all four mics if the two cups are combined; true-wireless earbuds can only do
  per-ear pairs without continuous re-sync (1° error every ~0.5 s at 20 ppm).
- Weights for loaded superdirective beams at ≥ 16 bits (or float); 12 bits already costs at
  1 cm spacing.
- Bulk latency floor is tiny (0.06 ms per cup pair, 0.52 ms cross-head); keep frames ≤ 64
  samples at 48 kHz; budget 2–3 ms total.
- Learn the noise matrix from ~40 noise-only snapshots per band (≈ 50 ms), frozen while the
  target talks.
- The headband cannot range talkers; use direction only (IMU-held look, or argmax of the
  search map with a threshold above the speckle floor).
