# 43 — Recipe: one-shot AI short film prompt (Higgsfield Arena Prompt Battle, 2026-12-14)

Aly liked two results and asked to keep the knowledge for every short film / AI scene in any project
(«عجبني فيديو التنورة اللي على الشمال و نفس الكلام في الفيديو بتاع الشاي … لما نعمل فيلم قصير في اي بروجكت بعد كدا»):
1. **Tea seller on a Cairo rooftop** (entry 1, 15 s) — both models good; the stronger one followed the camera plan.
2. **Tannoura dancer in an old Cairo courtyard** (entry 2, 15 s) — the LEFT video of the pair: five skirt bands peel off as rings
   in the right colours, skirt turns white, gold ring becomes the boy's bracelet in a close-up, boy runs to camera.

Both prompts are below word for word. Reuse the STRUCTURE, never the same text (the contest rejects prompts ≥ 90% alike).
Paid generations: docs/33 rules (say the credits before every generation). Video models: Higgsfield `generate_video`;
a 15 s Seedance test cost 105 credits (2026-12-14); arena generations after the 2 free ones = 300 credits.

## 1. The prompt skeleton (what made both work)
1. **First line = the frame of the whole film:** «One continuous 15-second shot, no cuts, photoreal cinema camera, <time of day>, <place>.»
2. **The character from a reference image**, then a FULL description anyway (face, age, skin, hair, clothes) and
   «same face in every frame / stays identical from the first frame to the last, including when he turns his head».
3. **Timeline in seconds** (0-4 s, 4-8 s …): ONE clear beat per block, written as visible actions with counts
   («exactly two sugar cubes», «exactly five bands», «exactly three small pyramids»).
4. **Camera written as its own action** in each block (height, framing, arc direction, end position). A drawn staging plan
   (top view + red camera path + timeline) as a reference image made the stronger model follow the move (tea, ref 2).
5. **Guard lines against the classic failures**, right after the action they protect: «Nothing spills», «The tea level stays exactly where it
   stopped», «nothing else appears or disappears», «appears once and only once … never duplicates», «comes out the other side unchanged».
6. **Sound line at the end** (real sounds of each action) + «No voice-over, no captions, no text, no logos» (or «the only text is the sign»).
7. **Story turn in the last 4 s** (toast to camera / wink + reply / child runs to camera). A small human ending beats a big generic action.
8. 1-3 references only. 8 references made both models look the same (octopus entry); 0-1 grey refs + big action (speedboat) did too.

## 2. Egyptian people (models drift to Indian / Pakistani / Gulf)
- Write the Egyptian look in words even with a reference: warm medium-brown Egyptian skin, broad nose, moustache/stubble,
  age lines, cap or skullcap, striped galabeya, vest, checked scarf.
- Say what NOT to wear: «no collared Gulf robe, no head cloth or cord, no turban».
- Make the reference image first (gpt_image_2_6, 3:4, ~1 credit) and check it is clearly Egyptian before any video.

## 3. Model weak spots that split two models (Aly's list, use 1-3 per film, never all)
| Weak spot | How we wrote it |
|---|---|
| Counter-motion | «spins counter-clockwise … while the camera circles him clockwise, against his spin»; ending: boy runs TOWARD camera while camera pushes PAST him |
| Hide and reappear (occlusion) | gold band «passes behind the spinning white skirt, comes out the other side unchanged» |
| Morphing | skirt bands → rings of light, each keeping its colour; gold band → bracelet |
| Dialogue to the right mouth | two short Egyptian lines, one per character, voice described, then «Only the boy speaks the first line and only the dancer the second, with matching lips» |
| Landmarks that duplicate with camera moves | «ONE tall lotus-shaped tower … appears once and only once»; «exactly three small pyramids … staying the same three» |
| Liquids / physics | one unbroken stream, bends in the breeze, glass fills to three quarters, two last drops, surface stays level when tilted |
| Arabic text | a hand-painted sign as a reference image + «reads «…» right to left, exactly as shown, letters keep the same shapes at every angle» |
| Still open for the next film | sea and waves, wide establishing shot, breakage revealing what is behind, smart transition (camera follows a wave into the water and comes up on the dock) |

Already done by others in the arena (don't repeat): mirror reflection (juggler), many-reference fable (octopus), speedboat jump.

## 4. What still went wrong (fix next time)
- Tea: landmark repeats in both videos (Qasr El Nil lions, Muhammad Ali dome, many minarets) and an unreal telecom tower alone on an island.
  → name fewer landmarks, each with «once only», and describe the skyline as generic low buildings.
- Tea first test: face cropped during the pour, loose sugar cubes on the tray → fixed by framing («from the top of his skullcap to his waist») and «no loose cubes».
- Tannoura left video still had a few cuts despite «no cuts» → keep «one continuous shot» in line 1 AND in the camera lines.
- Audio was not checked on the tannoura pair → listen before choosing.

## 5. Prompt 1 — tea seller (3 refs: character, staging plan, Arabic sign)
> One continuous 15-second shot, no cuts, real handheld cinema camera, late golden hour on a flat Cairo rooftop. Follow the staging plan in reference 2 exactly: positions, the red camera path and the timeline. CHARACTER (reference 1, same face in every frame): an Egyptian tea seller from old Cairo, about 65. Warm medium-brown Egyptian skin with sun lines, deep laugh lines, a broad nose, thick salt-and-pepper moustache, short grey stubble, short grey hair under a white knitted skullcap. He wears a faded blue-and-white striped cotton galabeya with a round neck and wide sleeves, a brown wool vest, and a checked scarf over his left shoulder. Plain Cairo street clothes: no collared Gulf robe, no head cloth or cord, no turban. His face, moustache, skullcap and clothes stay identical from the first frame to the last, including when he turns his head. 0-4 s: Camera at chest height, facing him, framed from the top of his skullcap to his waist so his face is visible while he pours. He holds a dented brass teapot in his right hand and a small clear tea glass in his left. He lifts the pot about 60 cm above the glass and pours one unbroken amber stream. The stream bends slightly in the breeze, lands inside the glass, the glass fills to three quarters, a thin foam forms, steam rises. He tilts the pot back up, the stream thins and stops, two last drops fall into the glass. Nothing spills. The tea level stays exactly where it stopped. 4-7 s: He sets the pot down on the round brass tray on the wooden stool. With his right thumb and finger he drops exactly two white sugar cubes into the glass, one after the other. Each cube makes a small splash and sinks. The cubes come from a small open sugar bowl on the tray; no loose cubes lie on the tray. The tray now shows the pot and the sugar bowl, nothing else appears or disappears. 7-13 s: The camera rises slowly and arcs 180 degrees clockwise around him, following the red path of the staging plan, ending 4 m high behind his right shoulder. While it moves: The hand-painted sign from reference 3 hangs on the stair-house wall. It reads «شاي على السطح» in white Arabic letters, right to left, exactly as shown, and the letters keep the same shapes at every angle. The city opens up behind him with real parallax: the water tank and satellite dishes slide past fast, the city moves slowly. Below, the Nile with two white-sailed wooden boats. A stone bridge with four lion statues, two at each end. On the river island, ONE tall lotus-shaped lattice tower. It appears once and only once: when the camera moves it slides across the frame and never duplicates or reappears in a second place. Far away on the left horizon, exactly three small pyramids in warm haze, staying the same three while the camera moves. 13-15 s: He turns his head to the camera, lifts the glass toward us, smiles under his moustache. As the glass tilts, the tea surface inside stays level with the ground. The glass never leaves his hand. Sound: tea pouring into glass, a glass clink on brass, distant Cairo car horns, wind, a few pigeon wings. No music, no voice-over, no captions, no subtitles. The only text anywhere in the video is the sign. No logos.

## 6. Prompt 2 — tannoura dancer (1 ref: the dancer, @Image 1) — the LEFT video Aly liked
> One continuous 15-second shot, no cuts, photoreal cinema camera, night, the stone courtyard of an old Cairo house lit by hanging brass lanterns. Three musicians with a tabla and a mizmar sit in the shadows by the wall; a seven-year-old Egyptian boy with curly black hair, brown skin and a striped galabeya sits beside the tabla player. The dancer is the man in @Image 1: same Egyptian face, short black beard, white cap, and the same skirt with exactly five bands from top to bottom, red, green, yellow, blue, orange, and a thin gold band at the hem. 0-4 s: Low camera. He spins on the spot counter-clockwise and the skirt opens into a flat disc, while the camera circles him clockwise, against his spin. 4-8 s: Still spinning, the five bands peel off one by one, orange first, and rise around him as glowing rings of light, each keeping its own color and turning at its own speed; the skirt underneath is now plain white. 8-11 s: On a loud drum beat the colored rings fall and burst into sparks on the stones. Only the gold hem band floats away toward the boy, passes behind the spinning white skirt, comes out the other side unchanged, and shrinks around the boy's wrist into a glowing gold bracelet. The boy raises his wrist and shouts in Egyptian Arabic, in a child's voice: "شوف يا عمو!" 11-15 s: The dancer stops dead, the white skirt falls still, he winks and answers in Egyptian Arabic, in a deep calm voice: "بتاعتك يا بطل." Only the boy speaks the first line and only the dancer the second, with matching lips. The boy laughs and runs toward the camera while the camera keeps pushing forward past him toward the dancer. Sound: tabla speeding up, mizmar, skirt whoosh, sparks, a soft chime as the bracelet closes. No voice-over, no captions, no text, no logos.


## 7. Files
- Prompts, refs and drafts: Claude project folder `prompt-battle/` (ref2_staging_plan.png, ref3_sign_arabic.png, ref_entry2_price_board.png).
- Higgsfield jobs: tea seller ref (Image Generations), dancer ref c23fcc74-f078-41b2-acaa-3665d6c60df1, arena pair 830058c5-3cbe-40c2-9196-fa9991c0e3b1.
- X posts: entry 1 x.com/alyshorosh/status/2132586753773252911, entry 2 x.com/alyshorosh/status/2132607117680841078.
