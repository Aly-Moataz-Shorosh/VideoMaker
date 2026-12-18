# 44 — Recipe: style 33 «drawn-story-reel» (mylifemesseges, 2026-12-17/18)

APPROVED by Aly 2026-12-18 after 4 versions + covers: «الستايل ده عجبني و مميز و غالبا هستخدمه كتير حتى الشخصيات و الصورة بتاعت ال thumbnail».
Job: `projects/2026-12-17 reel-h mylifemesseges` (his 9:16 phone talk, 4:37 + song + end card = 4:52, `output/mylife_full_v4.mp4`).
Style folder: `styles/33 drawn-story-reel/` (sample.mp4 = opening 12 s, sample_pdf_scene.mp4, characters.jpg, cover.jpg, thumbnail_youtube.jpg).
Code: `motion-library/src/story/` (comp `mylife`, `cast`, `mylife-thumb`, `mylife-thumb-w`). Scripts: `tools/recipes/mylife/`.
Sound kit: `brand/story/` (Suno bed + sea + swarm). Review sheet with all 62 notes: `<project>/review_notes.md`.

## 1. What it is
A personal STORY told by HIS FINISHED EDIT (his face, untouched, nothing cut) with DRAWN SCENES that open out of a shape in his shot,
tell the sentence he is saying, and fold back into him. Every few seconds: him → drawing → him. Kreel-style kinetic words while he talks.
Good for: personal stories, projects, life lessons, stats about himself, «what I built», anything with feeling. Reel 9:16 (works 16:9 too).

## 2. The look (rules that make it ours)
- **Refs**: Benoit Drigny / Brume (flat shapes + stippled spray shading + back light), Behance «Mental Health Shorts» (pixel entrance),
  «One Health Summit». Sheets in `<project>/work/ref/`.
- **Palette** (`kit.tsx` C): deep #050436, navy #0B0A52, royal #1B36C4, blue #2F6BE8, sky #7CCBFF, cream #FFF0D2, peach #FF9C8A,
  pink #F9BBD0, coral #EE5B4A, violet #7A63D6, teal #1FD1A8, amber #FFB23E; skin Aly #F7A58C. Night blue sky + peach glow = default scene.
- **Spray shading** = `Spray` (clip a stippled texture PNG to any path; dir t/b/l/r or rad). Textures made by `tools/recipes/mylife/make_spray.py`
  (lin/rad × 11 colours × 256/512/1024 + paper + 4 grain frames) → `public/projects/mylife/tex/`. NEVER flat gradients: always stipple.
- **Grain** over every drawn frame (`Grain`: paper soft-light .55 + film grain overlay .42, 4 frames cycling at 12 fps).
- **Drawings move on twos** (12 fps: `step12`, `jit` wobble), the camera footage stays 30 fps.
- **Sky / Ground / Person** (faceless silhouette for anyone private) / **Bub** (speech bubble = ONE outline with its tail) / **Tile** (app logo
  tile) / **PdfIcon** / **Lock** / **Phone** / **Big** (Montserrat 900 numbers) / **Lab** (Cairo label) — all in `parts.tsx` + `kit.tsx`.

## 3. The characters (reuse them!)
`people.tsx` — faces TRACED from MediaPipe face landmarks (`tools/recipes/mylife/lm.py` on a frame of his video), unit = face width 200.
- `AlyHead` / `AlyBust` (chest up, teal-blue quarter-zip polo, small black mic, zip) / `AlyFull` (feet at 0,0; arms = SVG paths armL/armR,
  hands drawn automatically at the arm end). Moods: smile, talk (mouth open 0..1), calm, sad, laugh; blink; look [x,y]; tilt.
- `YoussefHead/Bust/Full` = Youssef Mohamed (from his public Instagram page), glasses, cream hoodie, 1.13× Aly's height («أطول بـ 20 سم»).
  Use him only in videos about him. For a NEW real person: same method (lm.py on a public photo → new Head with their hair/glasses/clothes).
- Anyone private (people from his chats) = `Person` silhouette, NO face, NO name. Avatar heads = circle head close to the body.
- `cast` composition renders the sheet (`styles/33/characters.jpg`).
- Old/young people: the grandmother was redrawn «عجوزة أكتر بكتير» (sitting on a chair, hunched in a black galabeya, cane, thin hands, prayer beads, slow nod; `street.tsx` Grandma) — aging must be obvious.
  A hand must always connect to its arm (a floating hand was a review note).

## 4. Transitions (`Main.tsx` Rev)
- Scene = `<Rev T a b kind x y rim close>`: opens out of a CIRCLE / speech BUBBLE / PIXEL squares (Mental-Health-Shorts entrance: the real
  shot breaks into squares that fly off) centred on a point of his shot (his hand, his face); two coloured rims run ahead of the reveal.
  `close` = the scene folds back into a circle on him.
- Every return to him = calm push-in (TALK), never the same framing twice in a row.
- **NO camera flash between scenes** (Aly v2 + v4): if the gap between two scenes is < 1 s, the earlier scene stays until the next one
  covers it. ALSO check HIS edit's own cuts: run a spike cut detection on his video (frame diff > 3.5 and > 3× the median of ±6 frames;
  `<project>/work/cuts.json`, copy in tools/recipes/mylife) and extend a scene edge to the cut when his camera would show < 1 s before or
  after it (v4: 7 edges). Camera captions near an edge wait for the drawing to leave (`Kin after=`), never over a drawing.

## 5. Words on screen (`Kinetic.tsx`)
- `Kin g="word@sec:style …/ next line"`: Kreel way — 2-3 short staggered lines, white Cairo 800 bold + light italic (l), ONE glowing word
  in ArefRuqaa teal (a) or amber (A); N/L = Montserrat Latin (LTR). `_` = space inside a token. Each word appears on its spoken second.
- Captions = his EXACT words (fix Whisper by ear: «Feel free» not «في الفري», «طبيعي أكتر حاجة هقولها»). End each caption 0.02 s before
  the next one; never two at once.
- `Lyric` = a sung line (whole line dim, each word rises + turns gold) ; `sigh` = a breath written «هُـه… هُـه… هُـه» that fades.
- `Note` = HIS ASIDE written (not said): small taped paper at ONE SIDE (w 430, or 290 when space is tight), slides in from its side,
  leaves WITH its scene, never across the frame («حجمها كبير بتشتتني»). Shown only after the scene owns the whole screen.

## 6. Story scenes we have (pick / adapt)
pile of all chats falling into a hill he stands on (+ year disc ticking 2010→2026) · paper planes + 4 app lanterns pouring into a jar ·
real BTS clip with the three names · machine eating chats, giving sums/charts · laptop under a glass dome (privacy, AI never sees the chats) ·
funnel/sieve (1.7M → 700k, bots/groups fall out) · crowd where 20 people light up · language chart from his screenshot ·
the people who left (ring of silhouettes walking away, one with 90+ h of voice notes) · working late (clock, falling chart) ·
growing plant + people lighting up around him · locked box of private stats · recap/memories → «حكايتنا» script → PDF ·
Youssef follow card + the two river banks (Nile) + browser sinking / Chrome rising · PDF pages as motion (where 60/37/3, sea of monthly
messages, who talked more, 24-hour clock, topics, words, rank stairs among 467 with basis labels, months grid 2012-2026 with the two of
them at the desk, ranking per year, last message) · comment / DM · share to stories (3 people holding the PDF) · THE SYSTEM clip ·
blueprint · reach hearts · poll (reel or long video) · END CARD (him waving, «تابعني», «فيديو جديد كل يوم» with twinkling stars BEHIND the
text, 4 platform tiles, handle brackets: @alyshorosh = YouTube/TikTok/Instagram, aly.shorosh = Facebook only).
The REAL page of a document sits small top-right («الصفحة الحقيقية») while its motion plays; first/last pages shown big to read.

## 7. Privacy (this kind of story touches his private data)
- Only the PDF he chose may be shown. Everything from his system / chats: blur or pixelate; names, numbers, text never readable.
- THE SYSTEM screen: Aly allowed a LIGHT blur so viewers see «a big system full of detail» — `sys_blur.py`: mask = morphological gradient
  > 8 dilated 35 px over ±2 frames, pixelate W//12 + Gaussian σ6, sped up 6.5×. Check sheets must never show a readable name (delete any that do).
- Never send chat text to an online API; never open his databases. Private people = silhouettes.

## 8. Sound
- His voice untouched (gain only). Song cut in at its moment (here Ahmed Mekky at 1:39, after «كانت هتفرق في الوداع»), dark + slow.
- Low Suno bed `brand/story/story_bed_8a34.mp3` at −13 dB, ducked to 0 before the song, back after it.
- SFX on every visible action (`sfx_plan.py`: whoosh per reveal, pop per bubble, tick per year, ding+click per app, paper, stamp, sea, swarm,
  typing, wind). Library `motion-library/public/sfx/` + `brand/story/`. Mix = `mix.py` → work/mix.wav (−14 LUFS final ≈ −13.9).

## 9. Pipeline (commands)
1. `sh mlpub.sh` (slim public) → `sh mlbundle.sh` (bundle out/mlbundle). Always `export TEMP=TMP=$(cygpath -w $PWD/out/tmp)`.
2. Stills to check every change: `node mlstills.mjs out/sX.jpg 0.4 <frames…>` (frame of source second s = round(s*30), +SONG after F0).
3. Full render: `sh out/render_full.sh` (4 muted chunks → D:/Temp/ml_chunks; a chunk is skipped if complete — move old ones to ml_chunks_vN).
4. `OUT=mylife_full_vN sh work/join_full.sh` (concat filter + mix.wav, CRF 23) → frame count + blackdetect + ebur128.
5. Timeline: `Main.tsx` F0/SONG/SRC/END; everything is addressed in SOURCE seconds (`TimeCtx`), so retiming never moves a drawing off its word.

## 10. Covers (thumbnail) — APPROVED «a»
- Reel cover `mylife-thumb` (1080x1920, prop v a|b): his drawn `AlyFull` laughing with arms up on a HILL of chat bubbles, glowing PDF above
  him, 4 app tiles around (WhatsApp, Messenger, Instagram, Twitter), small bubbles flying, white Cairo line + big gold ArefRuqaa line
  (same glow as the captions), grain. YouTube `mylife-thumb-w` (1920x1080 → 1280x720): him on the hill LEFT, text RIGHT on two lines.
- Render: `node out/thumbstill.mjs <out.jpg> a|b|w` (copy in tools/recipes/mylife). FREE, no credits.
- Aly REJECTED the Higgsfield cover with his real face («وش كلي غريب») → in this style the cover is ALWAYS our drawing + icons.
- Numbers must be the real ones (he corrected 1.1M → 1.7M; filtered 700k).

## 11. Review lessons (62 notes, all in review_notes.md)
- Whole video, nothing cut from his edit. Each sentence its own visual; numbers/icons exactly on his words.
- Notes small and at the side, leaving with their scene. Faces never covered (raise people, desk at chest level not on necks).
- Labels: say WHAT each rank/number is based on. Nothing overlaps (8 PM label vs clock tick, icons vs text, handles vs title).
- No colour jump when people light up (start in their lit colour, fade in). No sub-second camera flashes. Stars/attention marks BEHIND text.
- A drawn vehicle/banner he did not like (paper plane pulling a banner) → a simple twinkling star does the job.
- Real logos only (RockMelt = his picture of the logo + browser), real page next to its motion.
