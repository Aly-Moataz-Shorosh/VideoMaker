# 41 — Recipe: motion-course shorts, style 32 «keyframe-studio» (2026-12-05)

Job: `projects/2026-10-20 youtube motionGraphics course` → 56 vertical shorts from his 25-episode After Effects course + the closing video
(plan = `خطة_الشورتس.md`, page `خطة_الشورتس.html`). Aly unticked 02/05/06/12 but asked for ALL of them in the new style «عايز اشوفهم».

## Aly's brief
- Style from his course THUMBNAILS + everything we learned in the earlier styles + his art-direction refs (Behance Tabbbb, GiriBardo,
  Sendlane, EQUIPT 3D, Bartrr, Keyframe sketches, Italian coffee-maker explainer, YouTube GNEZZbOwfgY). «عايزك تبدع».
- NO overlap. The course recording goes in an ARTISTIC wide frame with nice things around it, never edge to edge.

## The look (composition `mc-short`, `motion-library/src/mcshort/`)
- `kit.tsx`: navy-violet bg + faint comp grid + 2 neon glows + grain; band = Ae tile + «كورس الموشن جرافيك» + episode pill, then the
  GOLD 3D title (Safaa, gradient + stacked shadow, 1 or 2 lines measured to fit); during the hook the band shows the hook sentence.
- Course window (x 40, y 370, 1000 wide, content 1000×780): neon glow frame, title bar with 3 dots (magenta/gold/cyan) +
  `Ae · EP NN · timecode of the episode`, violet paper card rotated behind, dashed sketch outline, gold bezier handles on the corners,
  dotted motion path with a travelling gold keyframe. Smart zoom = crop keys from where the screen changes (make_mc zoom_keys) + slow push.
- Explainer = cream ARTBOARD inside the same window, opened by a DIAMOND IRIS (gold edge); the bar says `Artboard · <name>`.
  One drawn idea per short (`scenes1-3.tsx`, toolkit `sk.tsx`): sketch line first, colour after, bold flat shapes, magenta/gold/cyan
  balls like the thumbnails. Phase 9 = the hook (result state), 1/2 = inserts (7 s / 6.5 s) while his voice keeps going.
- Mini timeline under the window: playhead ridden by the BEE, a gold keyframe for every keyword pill; pill (magenta→violet) one at a time;
  captions max 4 words, current word gold, Latin runs isolated; 25-diamond strip with the episode lit; footer face + handles.
- Hook (a sentence from later in the short) → rewind swoop → body. End card in the window = episode thumbnail + QR + «الحلقة N كاملة».
- Zones never share pixels: band 64–330, window 352–1232, timeline 1222–1290, pill 1300–1384, captions 1400–1540, strip 1578–1650,
  footer 1684–1764 (checked on still sheets of all 56 scenes; rebuild them with stills to re-check).

## Pipeline (`tools/recipes/motioncourse/shorts/`)
1. `ep_offsets.py` → `work/shorts/ep_offsets.json` (MP3 second = episode second + OFF, cross-correlation).
2. `mc_plan.py` = PLAN (range in MP3 seconds, type, topic words), PIECES (hand fixes: no propaganda clip in 01, no English promo
   audio in 48/49/53), HOOK texts, KWMAP (keyword → English pill).
3. `make_mc.py [ids] --words` → clips cut from the PUBLISHED episode (picture + sound in one file = in sync), filler/student
   confirmation lines dropped, edges in the quiet valley, hook, zoom keys, Whisper captions on the assembled voice, pills, scene windows,
   QR, `work/shorts/props_NN.json`. Closing (56): `closing_words.py` + `work/shorts/closing_pieces.json` (closing video seconds).
4. `sh mcpub.sh <ids>` (slim public of hardlinks) → `npx remotion bundle --public-dir out/mcpub --out-dir out/mcbundle`.
5. `render_mc.py` → D:/Temp/mc_raw → two-pass loudnorm −16 LUFS + CRF 23 → `output/shorts/NN_slug.mp4`.
6. `make_mc_txt.py` → `.txt` beside each (العناوين / الوصف with one hashtag line / الكومنت المثبت, no YouTube link).

## Gotchas
- Arabic on an SVG `textPath` breaks letters → English on paths only. Mixed Arabic+English in one SVG `<text>` can flip → keep SVG
  labels one language each (HTML captions/band use `bi()`).
- An SVG filter chain that starts from `SourceAlpha` turns the shape black — draw glow/shadow as separate blurred copies.
- The first frame is the cover: band + window are fully visible at frame 0 (no fade-in).

## Review 1 (Aly 2026-12-06) — sheet `review_shorts_v1_notes.md` in the project
- «ال hook مش مفهوم انه hook» → the WHOLE frame is grayscale during the hook (McShort root filter), ◀◀ rewind, colour back with the start.
  Every short has a SPOKEN hook: when the transcript sentences are too long, `hook_from_words()` cuts a 2.2–6.5 s phrase between two
  pauses (≥ 0.28 s) from the Whisper words of the no-hook layout, in the last 60 %, most keywords (cached `work/shorts/hookw_NN.json`).
- «خلي دايما الشاشة … في فريم عرض … متختفيش خالص» → SPLIT layout while an explainer is open: timeline + pill row fade (0.12 s), the window
  grows to content 936 (`L.cH2`), the course screen shrinks to a 16:9 frame 448×252 top-left (`L.mini*`, ShotView takes any box), the
  artboard opens under it scaled 0.854 (`L.artY/artS`). Never hide the course screen again.
- «متوهاني» → `SplitInfo` beside the small screen says where you are: «لقطة من قدّام في الفيديو» (gold, hook) or «◀ شاشة الكورس», episode
  timecode, the keyword pill, «▼ Artboard · name».
- Hook rounds (same day): B&W → «مش اللذ حاجة» → 3 looks (violet/gold duotone, neon VHS, faded film) → he picked the neon VHS + glitch + tape
  rewind sfx (`make_rewind_sfx.py`, hand hooks `pick_hooks.py`) → «الجليتش شكله مش مريح. خلاص شغل ال video بدون hook احسن».
  FINAL: NO hook in these course shorts (`make_mc.NOHOOK = True`, `nohook.py` strips existing props without re-transcribing). The short
  starts from its own beginning, gold title visible from frame 0, first explainer ≥ 8 s. The hook-look code stays (prop `hookLook`) unused.
- «اعمل افضل فيديوهات بس مش كله و حطهملي في فولدر خاص» → `render_mc.py --best` / `make_mc_txt.py --best`: 16 best (type A, highest motion %,
  clear before/after, one idea anyone gets, + the closing C) renumbered 01–16 in course order in `output/shorts/أفضل الشورتس/`.
- RULE (Aly 2026-12-06): every short with an example ends on its final result — check the last seconds of every short before rendering.

## Review 2 (Aly 2026-12-06, notes B1–B29) — 42 self-contained shorts
- «كل فيديو قائم بذاته مفيد بذاته … شيل المش مفيد و حط المفيد» → the automatic sentence picker is NOT enough for the best folder: every
  short gets a HAND script in `script_v2.py` (`PIECES2[id]` = MP3-second ranges, cut on whole words with `S(first, last, near)`; Whisper
  spelling must match exactly, print `_WN` to see it). `R(a, b)` = a 'raw' piece kept whole (a result playing in silence, a quiet click
  path) — pick() would drop it. `TITLE2` (band title + txt), `PILLS2` (pills on HIS second), `NOTES` (what the script does), `LIST2`.
  `show.py a b` prints the transcript sentences of a range.
- Hooks: none, except the plain spoken hooks Aly liked: 28 + 32 (v1 hooks, recomputed) and 36 Repeater («انا كنت في 180 درجة…», ep16)
  — `make_mc.HOOKR`.
- Never a second explainer (`NO_SECOND`); the zoom never goes to his webcam corner (`zoom_keys` masks it) — on his drawing instead.
- Every example plays to its RESULT (B14 rule): 13 bee turning on the path, 22 last graph applied, 30 word-by-word result, 38 + Luma Matte,
  49 the ad where the mouth moves with the sound, 54 Content-Aware done right (keyframed mask + Subtract) to the empty stone spot,
  55 the picture on ANOTHER building at the end.
- 46 starts with a quick ROTOSCOPING explainer (`scene '46r'`, film strip traced frame by frame, `SCENE_KEY/SCENE_T`), Roto Brush = own short 57.
- 16 + 17 merged (Photoshop layers → After Effects → moving).
- 53 = numbered list `scene '53L'` the WHOLE short: «N PLUGINS», the one he names lit gold, done ones ✓ (`LIST2` times on his words).
- Promo audio of third-party plugins (Animation Composer, Red Giant) is never used (Content ID).
- Old best folder → `output/shorts/archive/أفضل الشورتس_v1_16` (kept). New BEST in `render_mc.py` (42, course order, 57 after 46).

## Review 3 (Aly 2026-12-06/07, notes C1–C14) — APPROVED («thanks and save knowledge and style») = style 32
Sheet `review_shorts_v2_notes.md` in the project (14/14 ✓). Only the reels he named were touched (03 04 10 11 12 20 27 34 39 + new 42).
- **Mouse-driven zoom** (`cursor_zoom.py`, OpenCV): arrow template `cursor_arrow.png` matched at 4 scales, static UI icons rejected
  (pixels unchanged vs the clip median), webcam corner ignored; `track()` cached in `work/shorts/cursor/`. `keys()` = HOLD style: CLOSE
  box 1040 px when the work is small, WIDE 1385 (full height) otherwise; glide 0.6 s only when the mouse ROI (+ the area it changes)
  leaves the box; level change ≥ 2 s apart. `clicks()` = still cursor then a local change → ring. Kit `ShotView`: halo + click rings +
  gold `boxes` + anchor `rings` (source px).
- `script_v2.py` knobs: `ZMODE` ('cursor' / 'still'), `FOCUS2` (fixed box + gold boxes + anchor ring in SHORT seconds), `KEEP2`
  (region always inside the box, e.g. the viewport), `NO_SCENE` (no explainer over screen action), `HOOK2` (list of MP3 ranges = hook made
  of several pieces), `HOOK_NOART` (hook without the artboard result), `MUTE2` (picture-only promo piece), `LISTEND2` (list scene ends →
  the screen goes big for the demo), `CAPFIX2` (misheard caption words).
- Captions: hook and body are transcribed SEPARATELY, the body from its own 0 s (one pass over hook + body made Whisper hallucinate
  «نحن نقوم بتقديمه»). English caption words get wider gaps.
- Band: one-line titles sized by 0.78 em per letter (the gold font is wide; «فيكتور بيفضل حاد» overflowed).
- New reel 42_stabilize (id 58, ep 25 9:55:48): hook = the result (earbud steady, camera shaking), Track Motion → Stabilize → Warp
  Stabilizer → Apply → Scale, ends on the result.
- Old 35 (Roto Brush) archived; its application (0:37→end) opens 34. Old 36–42 renumbered 35–41 unchanged. Previous files in
  `output/shorts/archive/أفضل الشورتس_v2_قبل_مراجعة3/`.

