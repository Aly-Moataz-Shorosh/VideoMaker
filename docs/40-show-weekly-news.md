# 40 — Weekly news show «النشرة الأسبوعية» (Aly 2026-11-29)

Working name (Aly picks the final one). One episode a week about the last week's news in: graphics, art (all kinds),
video + film, the industry, AI + models (Higgsfield, HeyGen, ElevenLabs, Kling, Veo, ...), computer science, tech, digital,
products, YouTubers. Made with his AI presenter (twin + voice, `docs/37`, `brand/avatar-studio/kit.json`).
Aly only says «عايز الحلقة» every week; Claude does the rest.

Visual STYLE: not decided yet — Aly will give it. Until then nothing is rendered.

## What Aly asked for (fixed)
- No news told twice. An UPDATE of an old story = say the new part only + point back:
  «زي ما قلنا في حلقة <N> (<date>)» + that episode's thumbnail + date + QR to the exact minute (youtu.be/ID?t=sec).
- A short, nice INTRO that tells new viewers what the show is.
- Between every two news items: a smart TRANSITION, picture AND sound (one sting, the same every week = show identity).
- Fast, light tone, some jokes (افيهات) — jokes never on the facts, and never a joke that makes a fact wrong.
- Sources on screen for every item, and at the end: «المصادر كلها في الوصف». Description lists every source per item.
- Platforms: YouTube 16:9 full episode. IG / TikTok / FB: see «Platforms» below (Claude's opinion, waiting for Aly).

## Sourcing (project rules, CLAUDE.md of Content Creator)
- Every item needs at least ONE primary source (the company's own blog / changelog / release notes / official account /
  paper), checked with `tools/evidence.py` (quote verbatim + marked screenshot). News sites = second source.
- Rumours / leaks / one tweet only -> «لسه إشاعة» label, or drop. Weak only source -> «معلومة ضعيفة المصدر».
- Sources disagree -> say they disagree.
- Wikipedia = never a source.
- Modern politics: avoid; only dates + facts if a tech story touches it (rule of 30 June 2013 applies).

## The news database (`tools/news/news_db.py`)
SQLite `projects/النشرة الأسبوعية/news.db` (+ text backup `data/weekly-news/news.json`, in git, written on every publish
and by `backup`). NEVER move the show root folder off the PC (episode folders may move, the db must stay).
- `stories` = one topic thread across weeks; `items` = one news item in one week (new / update);
  `sources` = url, publisher, date, exact quote, marked screenshot, checked.
- Matching: same source url (normalised) or near-identical title = DUPLICATE (skipped). Title + shared names = SAME STORY
  -> stored as UPDATE pointing at the last aired item of that thread. A shared company name alone is not a story:
  such a match is flagged `needs_review`; fix with `link <id> --new` or `--story ID --changed "..."`.
- An update without `what_changed` is not news: say exactly what changed, or drop it.

## Weekly pipeline (Claude, after Aly says «عايز الحلقة»)
1. `new-episode.bat` in the show folder (or the same by hand) -> `projects/النشرة الأسبوعية/<date> epNN/`.
   Week window = day after the last episode's `week_to` -> yesterday (nothing missed, nothing twice).
2. Research: WebSearch over the week window, every field in the list above; official sources first.
   Write `research/candidates.json` (format in the tool's docstring), 15-30 candidates.
3. `news_db.py add research/candidates.json` -> NEW / UPDATE / DUPLICATE report; fix flagged matches.
4. Pick ~8-12 items (importance + variety + what Aly's audience cares about). Show Aly the list ONLY if he asked to choose;
   otherwise go on. `pick N <ids in order>` — order: strongest first (hook), mix fields, lighter item last.
5. Evidence: `tools/evidence.py` for every picked item (quote + marked screenshot) -> set `checked`.
   `export N` must print no WARNING.
6. Script (skill `aly-reach-method` + `aly-content-assistant`): hook = the biggest news of the week in one sentence,
   intro (~8 s, who we are + what the show is, shorter for returning viewers), items (each ~30-60 s: what happened, why it
   matters for a designer / video maker / developer, one joke max), callbacks for updates, ending = sources in the
   description + subscribe + «نتقابل الجمعة الجاية».
7. Voice + twin (HeyGen, credits — say the cost first, shortest test first), motion in the style Aly gives, render.
8. Deliver: `output/epNN.mp4` + `epNN.txt` (العناوين: / الوصف with chapters + `news_db.py sources N` + one #hashtag line /
   الكومنت المثبت:) + vertical cuts (see Platforms).
9. After Aly uploads: `publish N --url https://youtu.be/ID --thumb <thumb> --starts starts.json` (item -> start second
   = the chapter times), so later callbacks get the right minute. Then commit the backup json.

## Platforms (Aly 2026-11-29)
- The full episode 16:9 on ALL FOUR (YouTube with chapters; TikTok and Instagram now support long horizontal video with a
  full-screen view, Aly). First 3 s = big readable text in the middle (in the feed it shows small until tapped).
- Vertical reels: NOT one per item (too many = crowded, they compete with each other and with his other content).
  Only the VERY big news: 1-2 per episode, sometimes 0. A reel-worthy item = at least one of: huge launch everyone talks
  about, something the viewer can try today, a surprise / strong reaction, directly about his audience's tools
  (Adobe, Blender, Higgsfield, Premiere, ...). Native 9:16 relayout (`aly-vertical-native`), 30-60 s, end card =
  episode thumbnail + QR. Same reel on IG / TikTok / FB Reels / YouTube Shorts.
- After 4 episodes: compare reach + full-watch of the horizontal episode vs the reels per platform (reach method loop)
  and adjust.

## Look proposal v1 (2026-11-29, waiting for Aly) — mix of his 4 Behance refs
Refs studied frame by frame (sheets in `references/style-sheets/weekly-news/`, local only, made with `tools/frame_sheets.py`
= ffmpeg reads the stream, no video saved): US Open 2026 promo + brand film (GB Studios), Josephine Baker tribute (NBC Sports),
R6 Six Invitational 2027, The Football Show (Sky Sports News).
What each gives us:
- US Open: cuts every 6-18 frames; PHOTO-MOTION (a still + 2-3 echo copies trailing it, slow push); photo CARDS slamming in
  one by one (each new card on top, small tilt, every ~6 frames); zoom-out reveals the picture is on a stadium screen, then a
  defocus blur (4 frames) into the next screen; light-energy ribbons around the subject; whip-streak cut; end card = bokeh +
  glowing bold wide title.
- Josephine: paper collage 2.5D (B&W cut-outs on coloured paper), HUGE serif word behind the person, spotlight cones,
  FOREGROUND WIPE (a dark blurred shape crosses the lens in ~10 frames and the next scene is behind it), RADIAL BURST of
  paper strips (strips shoot from the centre in 8 frames, fill the frame, new subject pops in the middle), gold frames on a
  wall, film-burn flashes. Palette: coral, navy, mint, mustard, cream.
- R6: NEON OUTLINES drawn around people (grey pixel mask first, then the glowing line), echo outlines, 2-frame colour-INVERT
  flashes (blue / magenta), dither-pixel fill, AI TRACKING BOXES with tiny data labels, threshold B&W crowds, torn strips,
  liquid blue + lime background.
- Sky: broadcast package: logo sting (logo shrinks to a point -> red streak -> title slams huge then settles), boxed title
  bars, diagonal glass BLADES as wipes, line-up of cut-outs with rack focus.
Mix = «paper + neon newsroom»: newspaper paper (news) + R6 neon/AI boxes (tech) + US Open photo-motion/cards (energy) +
Sky structure (sting, lower third, blades) + Josephine warmth ONLY for the past (callbacks).
- Palette: ink navy #0B1026 (bg), electric blue #2B4BFF (bars, blades), neon lime #C8FF2E (signature: outlines, numbers,
  boxes), magenta #FF2E9A (flashes/echo only), paper #EFE6D2, mustard #F2B33D + gold frames = OLD episodes only.
- Type: TS Safaa Bold (logo, headlines), Cairo (body, chips), Montserrat 900 (numbers, English), Consolas (data labels).
- Name proposal: «فاتك إيه؟» (logo = torn paper strip + lime ؟ + echo outlines + tracking box). Others offered: «آخر تحديث»,
  «ريفرش», «حصاد الأسبوع», «7 أيام».
- Beats: intro sting (Sky logic, ~6 s) -> host + item (cards + photo-motion, lower third: number chip + blue bar + source
  strip) -> TRANSITION between items (~1.2 s: neon outline traces the host, 2-frame invert flash, radial paper-strip burst
  reveals the next number «02», blades wipe into the item; sound = whoosh + paper rip + digital blip + bass hit) ->
  callback (Josephine wall: gold frame with the old thumbnail, spotlight, «زي ما قلنا في حلقة N», date + minute, QR) ->
  end (sources list, «المصادر كلها في الوصف», next Friday, subscribe, handles).
- Style frames: `projects/النشرة الأسبوعية/design/` (HTML -> PNG with `tools/news/shot.py`; board style_board_v1.jpg).

## Aly's notes on look v1 (2026-11-29)
- Name «فاتك إيه؟» + the whole look APPROVED.
- Add a STUDIO where he sits for the talking parts (variety vs the blue collage boards): plate via Higgsfield (no face) ->
  new HeyGen look inside his twin; the big screen behind him = one flat colour so our news graphics go on it.
- Separator between items = NOT a number: the show name «فاتك إيه؟» animated creatively, ~1 s, + creative show MUSIC.
  Made ONCE and reused every episode (saves time/tokens). The item number stays only small in the lower-third chip.
- Show music: one theme (ElevenLabs Music via Higgsfield) cut into: intro, 1 s sting motif, ending.
- (same day, more notes) Radial paper LINES around the name rejected («مش لايقة الخطوط مع الاسم»). Intro + transition made on
  Higgsfield (seedance_2_5 t2v, 480p DRAFTS first, finalize with draft_job_id), logo overlaid in Remotion (video models break Arabic).
  Comps `fatek-hf-intro` (8 s: tunnel of paper + neon pyramids / Cairo Tower / lotus / eye, logo born from the lime flare) and
  `fatek-hf-sting` (34 f: paper storm ramped 4x, logo slams, squashes into the lime line), `src/fatek/Show.tsx` (Logo reusable).
  Clips/music in motion-library/public/projects/fatek (move to the show folder's motion_public when idle).
- Studio = studio_a (Aly liked) + Egyptian-tech side panels (pyramids, Cairo Tower, eye of Horus, lotus, ankh, mashrabiya +
  circuit lines) + a white MUG with his channel cartoon face (pp 2.png) on the desk right: `assets/ai/studio_eg1/2.png`.
  Next: HeyGen look inside his twin from this plate; the green wall = our news screen (mask by rectangle + twin matte, NOT a
  colour key: the lime LEDs are green too).
- Handles ticker: a strip with his handles passing, SOMETIMES (not all the time), in studio shots.
- Costs so far (Higgsfield): music 8.7 + studio 1.5 + studio edit 4 + 2 video drafts ~30.
- Review 2 (same day): studio art was too Pharaonic -> v2 panels = world tech + art news objects (AI chip, robot hand, VR,
  cinema camera, film, drawing tablet, 3D, phone, controller, paint, satellite) + LIGHT Egyptian identity (Islamic mashrabiya/
  arabesque, one small pyramid) + a lime neon «؟» sign (v2b drew the Arabic ؟ correctly). Mug = his EXACT channel logo pasted by
  code (cylinder warp + new reflection) — never let an image model redraw the logo. File `assets/ai/studio_v2_final.png`.
- Intro must show floating objects that tell the news types -> intro v2 drafts A (lime/blue palette) / B (teal).
- Music must be more distinctive; Aly's references (inspiration only, never copied): Hadota Main Theme 0:20-0:33 + 1:25-1:35
  (≈84 BPM heavy drums+bass ~75 % of the energy, D Hijaz, dark/warm) and El Sett OST by Hesham Nazih first 20 s (quiet start that
  grows, oriental orchestra, heavy low strings, ≈112 BPM). -> theme_v3a (oud/qanun Hijaz + heavy slow groove + synth ticks) and
  theme_v3b (epic orchestral + tabla + synth bass). Intro prop musicFrom = the big hit lands on the logo.
- Demos: design/preview/fatek_demo_v2_A.mp4 (intro A + v3a), _B (intro B + v3b).
- Review 3: music v3 was slow / not news-like. What he liked in his refs: Hadota = a wordless human shout drenched in reverb that
  comes TWICE (measured: ~2 s each, at 0:24-0:26/0:30-0:32 and 1:27-1:29/1:33-1:35); El Sett = its SPEED (≈144 BPM, 5.5 onsets/s).
  -> theme_v4a (144 BPM strings ostinato + news beat) / theme_v4b (152 BPM, reverb vocal call around 18.5-22 s; intro starts the
  track at 12 s so the call lands on the logo). Intro = MIX cut on a 0.4 s beat grid: v1 paper vortex + objects A + objects B +
  vortex again + flare (`public/projects/fatek/intro_mix.mp4`, flare 6.35 s, comp 270 f).
- Studio must NOT be eye-catching (news on the screen behind him) and NO green screen (keying would eat the green lights):
  studio v3 = dark matte navy screen, calm muted panels, gold trims, Arabic ؟ (mirrored by code), mug re-pasted by code:
  `assets/ai/studio_v3_final.png`. News go on the screen by its rectangle + the twin's matte.
- Demos v3: design/preview/fatek_demo_v3_A.mp4 (v4a) / _B.mp4 (v4b).
- Review 4: music A (theme_v4a) chosen, but the picture didn't follow it and the ending was off -> intro = the LAST 9.28 s of
  theme_v4a (musicFrom 20.76, natural ending), picture cut on its real beats (librosa beat times: 20.76 21.59 22.41 23.24 24.06
  24.89 25.31 25.73 26.56 27.38 27.80), logo born on the final hit 28.0 (flare 7.18), comp 280 f, `public/projects/fatek/intro_mix2.mp4`.
  Sting music from 11.28 so the 11.45 hit lands on the logo slam (frame 5).
- BED for under his talk = the same theme_v4a without vocals: demucs other 0.65 + bass 0.6 + drums (HP 180 Hz) 0.3, low-pass 4.5 kHz,
  bars 3.81-27.21 looped with 0.35 s crossfades to 120 s, -30 LUFS: `assets/ai/bed_music_A_-30LUFS.wav` (public: fatek/bed_A.wav).
- Mug: badly cut when pasted from another render -> ask the image model for a PLAIN white mug inside the final plate (native
  light + edges), then print his logo by code (cylinder warp, shading, faint reflection), keep the print BELOW the rim (W 64 px).
  Plate = `assets/ai/studio_v3_final.png` (؟ mirrored by code again). Demo v4: design/preview/fatek_demo_v4.mp4.
- Review 5 (logo «ممتاز حلو اوي اوي اوي»): the ف dot stuck out of the paper -> strip taller (top 268, h 345) + AI box taller.
  Intro: add his cartoon (mascot sheet brand/logo/mascot-sheet-2026.png) + REAL him (Soul ID 3ded5063-e8ff-4c86-93a1-0d7962dce0fb)
  flying in the vortex, gathering newspaper pages, stretched by the swirl, quick, keep his features. Notes while building:
  characters must be IN the same world (on the side of the vortex, the camera zooms through), the cartoon's face changed after
  ~1.5 s (use only the first 1.5 s), the whole intro must feel CONNECTED (no cut feeling), he loves the reverb shout of theme B's
  start (Hadota-like) -> shout.wav (demucs vocals of theme_v4b 18.6-21.8 s) placed twice over theme A.
  Built: comp `fatek-intro-flow` (zoom-through joins + keyed flyers fly past across the joins + shouts), keys: real = code key
  (green dominance, keeps the black clothes), toon = ffmpeg chromakey; props design/flow_props_G.json.
  Then Aly: «حاسس انها كلها تتولد ب higgsfield فيديو واقعي افضل» -> one continuous 10 s generation tested: Grok 1.5 720p with 4
  image refs (45 cr) + Seedance 2.5 omni_reference draft with the approved intro clips as video refs (30 cr).
- Review 6: of the 3 intros only A (one Grok shot) is good; B (Seedance) and C (montage) rejected. Wanted: he appears like the
  floating CAMERA object did (appears, rotates, leaves the frame with the vortex), about the camera's size or bigger, leaning/sitting
  on it, gathering pages, then THROWS them to the cartoon who appears in the next beat and catches them. -> Grok 1.5 10 s x2
  (90 cr) with 5 refs (vortex frame, objects frame, camera frame, real-Aly green keyframe, cartoon green keyframe) and a
  timed choreography in the prompt (0-2 gadgets, 2-5 him on the camera, 5-7 cartoon catches, 7-10 clear navy + flare).
- Review 7: both «ride» versions rejected. Wanted: the LIKED intro (intro_mix2, the beat-cut vortex + objects) EXACTLY as it is,
  plus the two characters flying inside it like the papers, drawn like the world (realistic + creative), not pasted.
  -> Seedance 2.5 mode video_edit on intro_mix2 (media 181a1f04-7760-45ef-ad6e-4ca0b82f63aa) + the two green keyframes as refs,
  480p draft 33 cr first. Logo: the ف + its dot were outside the paper on the RIGHT -> strip left 330 w 1390, AI box left 270 w 1510.
- Logo again: «مش اوي كدا» -> only a little wider on the RIGHT (strip left 420 w 1235, box left 330 w 1375); the ؟ stays OUTSIDE the
  paper on the left like the original.
- Seedance video_edit draft 1 kept the intro exactly and put HIM in (robot-hand shot) with the scene's light, but the cartoon was
  missing and Aly: his character must NOT be huge or centered -> both characters SMALL (~1/4 frame height) on the EDGES (him right,
  cartoon left), gadgets stay in the center -> video_edit draft 2. NB: video_edit output is 9.04 s for a 9.27 s input (24 fps) ->
  stretch back by 9.27/9.04 before laying the music/logo.
- Review 8: composited characters rejected for good («كل مشاكلي بسبب انه بيتحط اكنه فوق الحاجة و كبير») -> characters must be
  GENERATED inside the 3D world, small, among the objects. Seedance video_edit draft 2 added nobody (unreliable). WORKING METHOD:
  take the FIRST FRAME of a shot of the liked intro -> gpt_image_2_6 edit adds the character small inside the scene (scene light,
  partly behind objects) -> Grok 1.5 i2v 3 s from that frame (start_image cannot be combined with image refs in Grok) -> replace
  that shot in the beat cut. Real him = robot-hand shot (seg 3), cartoon = phone/controller shot (seg 8, use 0.4-1.23 s before the
  face drifts). Intro = `public/projects/fatek/intro_mix4.mp4`, props design/intro_props_v7.json, demo preview/fatek_demo_v7.mp4.
- Review 9 («كدا احسن بكتير»): do NOT replace shots - keep the original shots with the SAME camera motion and speed, the
  characters only added inside them -> Seedance video_edit per SHOT (2 s source pieces of intro_v2b 0.3-2.3 / intro_v2a 3.6-5.6,
  480p drafts) with the integrated first frame (gpt edit) as the placement/size reference. Logo: extra paper on the right after
  the ف -> strip width 1165, box width 1300.
- Per-shot video_edit WORKED: the original camera motion/speed kept, characters added (him under the robot hand, cartoon left of
  the controller). Output 4.04 s for a 2 s input (the first 2 s follow the source timing) -> take from 0.2 s. Intro =
  `public/projects/fatek/intro_mix5.mp4`, props design/intro_props_v8.json, demo preview/fatek_demo_v8.mp4. Recipe for any new
  shot: integrated first frame (gpt_image_2_6 edit) + Seedance video_edit of the 2 s source piece with that frame as reference.
- Review 10: character shots looked slower + pixelated; intro must look like ONE piece; sting word looked broken; intro logo still
  had space after the ف. Found: Seedance video_edit returns the shot at HALF speed (source t = output 2t) -> play edA/edB at 2x
  from 0.4 s (intro_mix6.mp4). Logo measured in Chrome (ink x 370-1546, ؟ 370-479): strip left 420 w 1148, box w 1282. Sting: name
  builds in frames 3-11 (؟ fills from t .45) and holds to 25. Unified quality = finalize ALL 480p drafts at the same resolution
  (Seedance draft_job_id): v1 f6f6eea5, v2a 290ab25f, v2b 437a6dc4 (6 s ~96 cr each), edits 998dcfd0 / e05c8b3d (~80 each),
  sting trans 807eda6f -> ~510 cr, waiting for Aly. Demo v9 = preview/fatek_demo_v9.mp4.
- Review 11: him further LEFT with his legs half BEHIND the floating camera so his arm + newspaper read -> new reference frame
  from the camera moment (sf_cam_real.png) + Seedance video_edit of the same 2 s piece. Logo: strip tighter top/bottom too
  (top 322 h 306, box top 290 h 372); sting: magenta/white flash frames removed (read as a glitch).
- Review 12: legs must not stick out left of the camera («الرجل طويلة اوي», he is at an angle) -> sf_cam_real2 (legs end behind the
  camera); edit on the CAMERA part of the shot (i2b 0.9-2.9, edA3, used from 0.3 at 2x). Then: he moves like a scaled picture ->
  he must be ALIVE: whole body moving, newspaper fluttering, hands moving, slight 3D roll/pitch/yaw -> two tries: video_edit with a
  motion description, and omni_reference (start = sf_cam_real2, video ref = the original piece for the camera motion).
- Best for a LIVING character (natural whole-body motion at the right speed): Seedance omni_reference, start_image = the
  approved integrated frame + video_references = the original 2 s piece (camera motion) + face ref; 4 s 480p draft. video_edit
  keeps him stiff (moves like a scaled picture) and returns half speed. Intro v11 = intro_mix8.mp4 (seg 3 = omniA_alive from 0 at 1x),
  demo preview/fatek_demo_v11.mp4.
- Review 13 («خليت الفيديو مبكسل اكتر … عايز الفيديو اللي جي يطلع perfect»). ROOT CAUSES measured (Laplacian sharpness per shot):
  (1) every piece was a 480p Seedance DRAFT upscaled (sharpness 1.3-2.0); (2) mixed speeds (video_edit pieces at 2x) = shots
  with different motion feel; (3) `fatek-intro-flow` zoomed the whole clip 1.0 -> 1.1 (`push`) = softer + a camera move the
  liked intro never had; (4) the sting's ؟ showed as an EMPTY outline for a few frames (echo outlines came before the solid word).
  FIX: cartoon remade the living way (omni_reference: start = sf_phone_toon, video ref = original i2a 3.8-5.8, sheet ref) ->
  ALL pieces finalized at 1080p via draft_job_id (him, toon, v1, v2a, v2b, sting trans: 6 x 64-96 cr), every shot at 1x (24 fps
  sources -> 30 fps, same for all), intro_mix9 (crf 8) -> render crf 12, `push: 0` (new flow prop), sting: ؟ born with the word,
  echo outlines fade in after (`eo`). Sharpness now 2.0-3.7 (= the source clips). Files: public/projects/fatek/hq_*.mp4,
  intro_mix9.mp4, trans_ramp.mp4 (old draft kept as trans_ramp_draft.mp4); demo preview/fatek_demo_v12.mp4, intro_props_v12.json.
  RULE: never show Aly a 480p draft inside an assembled video - finalize first; render with no extra zoom on generated clips.
- Review 14 (v12 «كدا افضل»): (1) he is completely STILL in his 0.83 s slot -> must blink, arm + body + newspaper move, even a
  little; same for the cartoon. (2) the cartoon is covered by the colour swirl/phone and then REAPPEARS -> reads as a glitch/flicker:
  once a character is covered it must not come back. -> new omni drafts with motion from FRAME 1 (no «slowly») + the cartoon flies
  out left when the phone passes; safety net: cut from hq_toon to hq_v2a at the frame where the phone covers the whole picture.
  DONE (v13): cartoon = omni with the original piece SLOWED 2x as video ref (camera stays exact), played back 2x (his motion
  doubles inside the 0.83 s slot) -> hq_toon2.mp4; cover-cut at frame 14 (phone fills the frame) to hq_v2a 4.4167 so he never
  reappears (toon_slot.mp4). Him = omni with START frame (hq_him f0) + END frame (same frame 0.83 s later, pose changed by
  gpt_image_2_6: head toward viewer, smile, arm up, newspaper flapping) + the original 0.83 s piece slowed 4.8x by FRAME
  DUPLICATION (minterpolate made blocky frames that the model copied) -> hq_him3.mp4 played 4.8x, NO frame blend (tmix = ghosts)
  -> him_slot.mp4. Omni without an end frame dropped him 6 of 8 times (it copies the reference video instead).
  Intro = intro_mix10.mp4, props design/intro_props_v13.json, demo preview/fatek_demo_v13.mp4.
- INTRO APPROVED (Aly «Good, continue», 2026-11-29) = intro v13 (`motion-library/out/intro_v13.mp4`, props design/intro_props_v13.json,
  comp `fatek-intro-flow`) + sting v12 (`out/sting_v12.mp4`, comp `fatek-hf-sting`, music theme_v4a from 11.35). Reuse as-is every week.
- HANDLES TICKER (2026-11-29): comp `fatek-ticker` (7 s, `FatekTicker` in src/fatek/Show.tsx): blue strip + lime line wipes in
  from the right at the bottom (y 960, h 74), torn-paper tag «تابعنا» + his channel face on the right, YouTube @AlyShorosh /
  TikTok @alyshorosh / Instagram @alyshorosh (vector icon - the .ico is 32 px) / Facebook aly.shorosh, slow drift, wipes out left.
  Alpha file: design/fatek_ticker_alpha.mov (ProRes 4444); preview on the studio: design/preview/fatek_ticker_on_studio.mp4.
  Use it SOMETIMES (Aly): ~once every 3-4 minutes in studio shots, never over a lower third.
- OUTRO v1 (2026-11-29): comp `fatek-outro` (9 s, `FatekOutro`): calm blurred vortex (hq_v1 at 0.5x), small logo on top,
  torn-paper line «المصادر كلها في الوصف» + lime arrow down -> «نتقابل الجمعة الجاية» (change the day word if the show day
  changes), our SubscribePress + bell, handles ticker at the bottom, music = theme_v4a ending (from 21.04). Preview:
  design/preview/fatek_outro_v1.mp4 (waiting for Aly).
- Ticker note (Aly): the «تابعنا» part must fill the strip's whole height, NOT look like paper -> solid lime block to the right
  end, skewed like the strip (design/fatek_ticker_alpha_v2.mov).
- AD SPACE (Aly 2026-11-29): (1) strip «مساحة إعلانية» = comp `fatek-adstrip` (same ticker, prop ad: lime block «AD إعلان»,
  middle «AD SPACE | مساحة إعلانية») -> design/fatek_adstrip_alpha.mov; (2) the studio's big screen shows «مساحة إعلانية»
  (lime box + AD_SLOT label + YOUR BRAND HERE, in the TOP part of the glass, clear of the host's head) = comp `fatek-studio`
  (screen 'ad'; glass measured x 370-1549, y 67-532 @1920x1080) -> still assets/ai/studio_v3_ad.png, preview
  design/preview/fatek_studio_ad.mp4. When a real sponsor comes: their logo/offer replaces the text in the same spots.
- SHOW DAY (Aly 2026-11-29, from his YouTube «When your viewers are on YouTube», GMT+2, last 28 days: peak every day 8-11 PM,
  Fri + Sat evenings strongest): episode = SATURDAY, publish 7 PM Cairo (1 h before the peak). Not Friday (his main long video
  day; US Friday news arrives Friday night). Week window = Saturday -> Friday (yesterday). Outro line = «نتقابل السبت الجاي».
  Ep01 (made now) covers Sat 2026-11-22 -> Sat 2026-11-28; from ep02 every Saturday, window Sun -> Fri continuing ep01's end.
- RESEARCH LESSON (Aly 2026-11-29, ep01: «شوف ايه سبب انك مش بتعرف تجيب الاخبار القوية»): plain web search missed WhatsApp
  scheduled messages (I even called it «beta only» from old reports - the official blog had it on Nov 25), Instinct + its terms
  backlash, Higgsfield contest status, Instagram story edit + 90-min Features, Nikocado, MrBeast Hunger Games + its BTS video,
  Claude Meetings, uth (an event Aly attended). Causes: search returns summaries, not every source; no fixed list of his tools;
  people's talk (controversies) is not in official blogs; my knowledge ends mid-2026 so I can't search new names.
  FIX = step 2 of the pipeline is now: `python tools/news/sweep.py <from> <to> research/sweep.md` (opens EVERY page in
  `tools/news/sources.json` with real Chrome, lists what is dated in the window) + the talk pages (Techmeme, HN, Verge,
  TechCrunch, aitnews; Reddit/ProductHunt refuse bots = skipped) + YouTube big creators' channels + ALY'S OWN INSTAGRAM STORIES /
  highlights (events he attends = an item, «علي حضر بنفسه») -> then web search only to fill gaps -> evidence.py on every item.
  A beta/test is news if the platform itself announced it; say «لسه تجربة». Add every source Aly names to sources.json.
  Not news: small number changes (MrBeast +4M subs). Big creator video + its BTS = news (how it was made = his audience).
- Ep01 window = 2026-11-15 -> 2026-11-28 (first episode covers two weeks, Aly). 15 candidates in news.db (episode 1).
- EP01 STATUS (2026-11-29 night): Aly added items (WhatsApp scheduling, Instinct + terms, Instagram story edit + 90-min Features,
  Nikocado explained, MrBeast Hunger Games + BTS features, Claude Meetings, Claude «Install as app», uth (he attended day 1,
  highlight «UTH 2026» on his IG needs an Instagram login), «حدوتة» + «follow me on Instagram for my film opinions», Andrew Ng's
  letters (The Batch 379/380/381), Dr. Waleed Yousef's genealogy map (Arabsera), LearnHarness (Hicham Taleb post), and his own new
  video youtu.be/4HLjkQdDnDE last). Removed: Disney Hexed, MrBeast sub count, matmul. 19 items picked in news.db (episode 1).
  Facebook pages he follows (Andrew Ng, ArabseraOfficial, DrWaleedAYousef, geekhicham1) = sources: useful news only, no ads,
  no personal posts; read logged-out in the browser pane (posts readable, profile feeds show little -> also read The Batch).
  SCRIPT = `projects/النشرة الأسبوعية/2026-11-29 ep01/script_v1.md` (hook + first-episode intro line Aly asked for: «أول
  حلقة… آخر كام أسبوع… إن شاء الله كل سبت بالليل، تشوفها بالليل أو وانت رايح الشغل الحد الصبح»).
  NEXT CHAT (Aly says «اعمل حلقة الأخبار الأولى»): Aly reviews script -> HeyGen twin in studio_v3 look (say the cost first,
  shortest test first) -> boards per item in the show look -> intro v13 + sting v12 between groups + outro -> render ->
  epNN.txt (sources from `news_db.py sources 1`) -> deliver for Monday 7 PM (exception), then every Saturday 7 PM.
- EP01 SCRIPT v2 (2026-11-29, production chat): every sentence checked against the cached page text -> `script_v2.md` +
  `research/factcheck_v2.md`. Fixed: Final Cut 13 MotionVFX/AI roto/3D tracking = Creator Studio ONLY; Riemann = no readable
  source says «Anthropic / Claude» (only Lean FRO + Andrew Ng «AI solved») -> removed; Hadouta 145.6M not found -> elCinema 116M;
  Instinct billing line + Nikocado «experiment» removed; PetaPixel blocks bots -> 9to5Mac. Out of window (Aly decides): Instinct
  (Aug), Instagram Features (26 Oct), Claude Meetings (10 Nov) -> Aly: KEEP them (2026-11-29). Talk ≈ 1163 words ≈ 530 s -> HeyGen twin ≈ 185 credits.
  LESSON: run the sentence-by-sentence check BEFORE showing a script; a blocked page (403/Cloudflare) is not a source.
- PRESENTER APPROVED (Aly 2026-11-29 «الكرتوني حلو اوي ثبت ده»): his CARTOON mascot at the news desk of studio v3 = HeyGen photo look
  73989837371404bc11e84c17899bb7cf (own group), picture `brand/avatar-studio/fatek_cartoon_presenter_desk.png`, his HeyGen voice speed 1.12,
  no «...», 0.2 s gaps (fast news). Details in kit.json `fatek_cartoon_presenter`. Real-face looks (Higgsfield / HeyGen prompt looks) all drifted
  from his face -> a REAL presenter later needs a NEW twin trained on more footage (he records + HeyGen consent). Ep01 jobs: ep01/assets/jobs_ep01.md.
- EP01 PRODUCTION (2026-11-29 evening): fixed OPENING line every week (Aly «دباجة ثابتة») = «أهلًا بيكم في «فاتك إيه؟»، وإليكم موجز أخبار
  التقنية والفنون واليوتيوب في آخر أسبوع.» (TTS d6f65141…, cut the rendered clip from ep01 and reuse it). Voice = 19 HeyGen TTS pieces
  (speed 1.12, numbers as Egyptian words, Whisper hear-check) joined -> one HeyGen cartoon render 64dabcba… (433 s). Comp `fatek-episode`
  (src/fatek/Episode.tsx): hook (torn-paper lines) -> intro v13 -> studio -> [sting -> item = studio head (title on the big screen + lower
  third) + board (real source page with the marked quote, fact cards on their WORD max 3, cartoon circle)] -> studio S99 -> outro.
  Props: ep01/work/make_props_ep01.py + ep01_data.py (copies in tools/recipes/fatek/). news.db: all ep01 sources checked (export = no WARNING),
  headline of item 1 fixed (no «Claude» claim). Deliverable text: ep01/output/ep01.txt. NEXT: download the presenter -> public/projects/fatek/ep01/
  presenter.mp4 -> render fatek-episode (props ep01/work/props_ep01.json) on D:/Temp -> QA (black/freeze, lip sync, levels) -> deliver.
- EP01 review notes (sheet ep01/review_ep01_notes.md, 5/5 ✓): (1) a video item shows REAL frames of that video on the second it talks
  about (tools/recipes/uthgarrett/yt_frames.py + the video's subtitles for the times), never its thumbnail as content («متتأثرش بال
  thumbnail»); (2) overlap check `tools/recipes/fatek/check_overlap_fatek.py <props>` must print 0 + stills; (3) presenter circle r125 =
  head + shoulders; (4) studio title ONLY at the bottom, centred on the desk front, clear of hands + mug; (5) every picture WHOLE
  (contain, no zoom). Render: `sh ../tools/recipes/fatek/render_episode.sh <props> <out>` (from motion-library, bundle/TEMP on D:).
  HeyGen render audio = our joined voice +23 ms (corr 1.0) -> fine.
- EP01 DELIVERED for review (2026-11-30): `ep01/output/ep01_review_02.mp4` (7:52, leveled -16 LUFS by tools/recipes/fatek/level_episode.py)
  + ep01_review_02.txt. QA (tools/recipes/fatek/qa_episode.py): black 0, freeze 0 (boards = whole card floats), voice sync 0.4 ms.
  Kept (ask before deleting): ep01_review_01.mp4 (first render, centred title, frozen boards) + ep01_review_02_raw.mp4 (before leveling).
  Fixed opening clip for every episode: brand/avatar-studio/fatek_open_line.mp4. After Aly uploads: news_db.py publish 1 --url … --starts.
- VOICE TEXT RULES (Aly ep01 review, 2026-11-30 — every episode, any AI voice):
  1. «نزّل / نزّلت» WITH the shadda written when someone RELEASES / uploads something (WhatsApp نزّل، Higgsfield نزّلت أداة، نزّلت فيديو);
     plain «نزل» only when the thing itself comes out (الفيلم نزل). Without the shadda it sounds like «WhatsApp went down». Recurring mistake.
  2. Every English word in LATIN letters (thumbnail, story, drone, models…), never Arabized spelling; drop Arabic plural endings («الـ models»).
  3. Names as said in English: MrBeast = «beast» (long ii), not «best».
  4. Numbers as spoken Egyptian words WITH «و» between parts («مية وتلاتاشر»، «ألف وتمنمية وتسعة وخمسين»), ear-checked («مية» not «مياة»).
  5. No «...» (long pauses); a question that ends a line («فاتك إيه؟») must end closed, and cut right after it (no breath / half word).
- VISUAL RULE (Aly 2026-11-30): for EVERY news item look first for the OFFICIAL video (company YouTube / blog embed / X / newsroom) and show
  real short pieces of it on the words they explain (muted, credited, frames via yt_frames.py or a short cut). The marked source page stays
  as proof but is not the only picture. If no official video exists, say so in the notes. Same for any explainer video, not only the news show.
- SOURCE SHOTS (Aly 2026-11-30): a shot must show the page as a reader sees it — images LOADED (evidence.py used to block images = empty
  grey boxes; wait for network idle + scroll + every visible img loaded) and NO cookie / consent popup (click Reject All / Reject Optional /
  Decline, never Accept; else hide the overlay), login walls closed (✕ / Escape; Facebook «See more» dialog), NO random shot:
  look at every shot before it goes in the video; a page that stays walled = use another source page or a clean crop of the post.
- EP01 review_03 (2026-11-30, Aly's 24 notes on review_02, sheet ep01/review_ep01_notes.md all ✓): `ep01/output/ep01_review_03.mp4` (7:59) + .txt + .srt.
  New: voice v3 (rules), Higgsfield hook clips (seedance 480p draft + bytedance aigc upscale 1080p — finalize-by-draft_job_id only works for drafts made in
  draft mode), official clips/images first (Claude videos; WhatsApp/Instagram have none on YouTube), real frames per sentence, logos/badges/QRs on their
  words, ad sign + strip once, script captions (+ .srt), outro «إن شاء الله». Props work/make_props_ep01_v3.py + ep01_data_v3.py (copies in tools/recipes/fatek).
  QA: black 0, freeze 0, -16.2 LUFS, sync 0.4 ms. His film = youtu.be/PJTcdeSiDUI («THE INCOMPLETE TRUTH»), Garrett reel = youtube.com/shorts/QRPskvEuXrM.
  Kept (ask before deleting): review_01/02 + raw files.
- THUMBNAIL (Aly 2026-11-30: catchy from the biggest things + a fixed show theme so people recognise the show): layout draft from comp
  `fatek-thumb` (src/fatek/Thumb.tsx: EP chip top-left, logo top-right, torn-paper headline bottom-right, photo cards with lime borders, his cartoon
  pointing) -> Higgsfield gpt_image_2_6 2k (refs = draft + mascot sheet, «keep Arabic text exactly») -> ep01/output/ep01_thumbnail_A/B.jpg (1280x720).
- EP01 PUBLISHED (Aly uploaded review_04 on 2026-11-30): review_04 = review_03 with 8:11–8:26 cut (Premiere frames @30 fps, 0.5 s) so the
  intro starts right after the hook's last word (the hook audio problem). Chapters + .srt shifted. APPROVED = **style 29 weekly-news-fatek**
  (styles/29, sample + cover). TODO when Aly gives the YouTube link: `news_db.py publish 1 --url … --starts` (chapters - 0.5 s after 0:08).
- NEXT EPISODE CHECKLIST (Aly: «في الحلقة اللي جاية ابقى اقولك تاخد بالك منها» -> apply all of these WITHOUT being told):
  1. Voice text rules (above): «نزّل» shadda, English words in Latin, names as in English, numbers with «و» as Egyptian words, no «...»,
     closing questions closed + cut after the word, «إن شاء الله» in the closing line; send Aly 2 short test clips of tricky words first.
  2. Hook = Higgsfield generated clips per line (480p draft -> upscale_video bytedance preset aigc 1080p 24 fps = ~0.8 credit per 4 s clip;
     NOT a 1080p re-generation/finalize = 64 credits — ep03 I quoted 64 by mistake, Aly: «زي كل مرة»), small title at top; the intro starts
     RIGHT after the hook's last word (no tail / breath before the intro).
  3. Fixed opening clip brand/avatar-studio/fatek_open_line.mp4 (no new generation). Presenter = cartoon look 7398…, one HeyGen render.
  4. Pictures: official video of each news first (company YouTube / blog embed), else official page images; real frames on the spoken
     second for any video story; NEVER a thumbnail as content; all pictures whole (contain, no zoom); find Aly's own links/files yourself
     (his channel, his Higgsfield project) before asking him.
  5. Source shots with tools/evidence.py (images loaded, cookies rejected, login walls closed, broken images = 0) and LOOK at every shot.
  6. Logo on the word, «من N أيام» badges (count to the publish day), QR on the word for every link said, ad sign + ad strip once,
     handles ticker once, captions from the script + .srt, outro «إن شاء الله».
  7. check_overlap_fatek.py = 0, stills of every change, qa_episode.py (black/freeze/sync), level_episode.py -16 LUFS.
  8. Thumbnail: fatek-thumb template (EP chip, logo, torn-paper headline, his cartoon) + Higgsfield with REAL photos of the famous people /
     things of the week (not frames from the episode).
  9. WEEK DATE (Aly 2026-12-04, «دي قاعدة مهمة»): the episode's week dates are WRITTEN only (date chip, description, thumbnail),
     NEVER SAID by the presenter. No «أخبار الأسبوع من … لـ …» in the voice script. (Dates of single news inside items stay.)
     Same for the EPISODE NUMBER (Aly 2026-12-05, «متقولش ده عدد كام بعد كدا»): never said («ده عدد اتنين» = no); it is written only
     (EP chip, date chip, thumbnail, titles). S01 opens straight with the first line / «خلينا نبسطها»-style lead into the news.
  10. NO STALE LISTS + NO SILENT LONG TASKS (Aly 2026-12-12, ep03: «متغلطش الغلطات دي تاني ابدا»): the source shots ran from the OLD
     evidence.json (before he removed 7 news), hung 4 h on a removed item's page (Variety / GTA) and nobody noticed. RULES:
     (a) the moment a news is removed, remove its rows from evidence.json / props / news.db picks too; before ANY batch (shots, clips,
     voice, render) build its list FROM THE CURRENT script_vN.md, never from an older file;
     (b) every background job has a time limit per item (evidence.py ROW_LIMIT 150 s, curl --max-time, timeout N) and I check it at every
     turn; a job longer than its expected time = look at its log at once, stop it and say so — never let it run unwatched.
- RESEARCH LESSON 2 (Aly 2026-12-04, ep02: «واضح ان في حاجات بتفوتك»; the US Chinese-car ban vote was missed): sweep.py reads every page as it
  is TODAY, and Techmeme / Verge / HN only hold ~24 h, so Mon-Tue stories had scrolled off (Buffett's death, YouTube Oscars rights, Fincher's AI
  doubles, Pantone 2027 were all missed). FIX = step 2b: `python tools/news/daily.py <from> <to> research/daily.md` = each DAY of the window as
  Techmeme + Mediagazer + HN front + Wikipedia Current events showed it (pointer lists only, never sources). Techmeme does not cover cars,
  games, Egypt/Arab, YouTubers -> one targeted search per such field. sweep.py: a failed page no longer breaks the next ones (fresh tab).
- RESEARCH TOOLS v3 (2026-12-04): step 2 = sweep.py (official pages; now also cars = Electrek, arab_egypt = Youm7 tech / Wamda / Enterprise;
  Arabic dates parsed) + daily.py (each day's Techmeme / Mediagazer / HN / Wikipedia) + `python tools/news/creators.py <from> <to> research/creators.md`
  (latest uploads of creators.json: Aly's YouTube Recap channels + big Arab/global creators; flags COMEBACK > 45 days, e.g. Nosohy 121 days) + YouTube TRENDING per country (Egypt / Saudi / US) from kworb.net (YouTube removed its
  Trending page; songs filtered out). Trending is a SNAPSHOT: run creators.py mid-week too, not only on the last day (Aly 2026-12-04 «شوف ال trending»).
- EDITORIAL (Aly ep02, 2026-12-04): a personal angle makes the news his (YouTube Recap item = HIS own recap screens, explain what Recap / Wrapped
  are first); Aly's OPINION items are said as «رأي علي، مفيش دليل، وهما ماقالوش كده» and never as fact; hard tech (post-quantum) explained
  simply; a death = say who inherits; his own new upload of the week (course trailer) = an item.
- REELS CTA (Aly 2026-12-04): every reel cut from an episode ends with «لو عايز تشوف النشرة بتاعت الأسبوع كاملة، خش على الحلقة من الـ QR ده»
  + THAT episode's thumbnail + name + QR to its link + HOW MANY news items the episode has («فيها N خبر») — a different CTA per episode (never a generic one).
- EP02 LESSONS (2026-12-04): (a) Aly's opinion inside an item gets its own sentence «ورأيي أنا: …» + a «رأي علي» card on that sentence
  (Recap: he liked last year's Recap more = more numbers; this year feels AI-made and pulled by outliers). (b) count the signers of a joint
  statement on the page itself (the PQC statement = 9 companies incl. Meta, not 8). (c) a promise made in an episode («هنقولكم مين كسب»)
  must be answered in the next one, even if the answer is «لسه ماتعلنش». (d) update items show the old episode's YouTube thumbnail + date + QR
  to the minute (news_db.py publish fills start seconds; ep01 = youtu.be/u7OSRvA_aMY). (e) real upload dates via yt-dlp per video, never the
  channel list's approximate dates.
- REELS = ZERO EXTRA HEYGEN CREDITS (Aly 2026-12-04: «الريلز متستهلكش فيها اي Credit زيادة من heygen و تشوف حلول بديلة»): a reel is cut from the
  episode's ONE presenter render (same voice + mouth, re-laid out 9:16: circle / full frame / boards); the CTA = on-screen card (episode thumb +
  name + QR + «فيها N خبر») over music/sfx, or a line the presenter already says in the episode (e.g. «الـ link في الوصف»), or a FREE voice
  (edge-tts, own track) only if Aly agrees. Never a new HeyGen render or TTS for a reel. Anything the reel needs that the episode lacks =
  write it in the episode script BEFORE the one render (e.g. a reel-ready closing line).

- EP02 PRODUCTION (2026-12-04): voice = 18 HeyGen TTS pieces + S99 reused from ep01, joined by `tools/recipes/fatek/join_voice_ep02.py`
  (390 s) -> ONE cartoon render 3cf326a0… (~135 cr). Whisper hear-check caught «تضعّف» heard as «تضاعف» (meaning flips) -> re-voiced as
  «تخلّي … أضعف»; names in Latin («عَرّاف Omaha»). Props `make_props_ep02.py` + `ep02_data.py`: segment `open` = the fixed opening clip with its own
  sound; hook ends EXACTLY on the trimmed end of S00 (no 0.35 s tail -> no next-piece sound before the intro); captions asserted never over
  intro/open/sting/outro; week DATE chip on every studio shot + open (`date`); ad strip at EPISODE level (`adStrip`, starts on the open clip,
  210 frames) because S01 is short now; caption goes to the top only in the frames a strip is really on; anchors '=word' = exact word
  (substring 'دي' also hit «أندية» / «عندي»); «و/ب/ل» glued to an English word gets a space in captions (bidi showed «Brad Pittg»).
  Higgsfield: a hook prompt with a man's face ("handsome middle-aged man…") came back NSFW-flagged -> same idea seen FROM BEHIND passed.
- EP02 REVIEW 1 (2026-12-05): Aly asked only to remove two spoken phrases (the week date in S01, «عرّاف Omaha») and «متعيدش ريندر الفيديو كله».
  `tools/recipes/fatek/cut_episode_ep02.py` = cut [a,b) frames from the delivered video + audio on silence (cut 1 ends ON the sting -> no
  visual jump), re-render ONLY the frames next to each cut with edited caption blocks (captions lead the voice ~0.2 s, so the removed words
  would flash), concat. 172 frames removed, 63 frames rendered. Shift the .srt and the chapters in the .txt by the same map.
- EP02 REVIEW 2 (2026-12-05) ADD a spoken line inside one item (Aly: in Nosohy's item say «if they really use Claude, that counts FOR them:
  the biggest YouTubers use it, so you should learn it too» — said kindly, «علشان انا عايزه يتفرج و يحب الفيديو»; never sound like we attack AI use).
  Steps: HeyGen TTS of the new sentence (same voice, speed 1.12) -> pad to whole frames -> HeyGen cartoon render of ONLY that audio (~4 credits)
  -> splice into the item's voice piece (S06.wav) AND presenter.mp4 at the same second, chosen in a silence and a multiple of 0.2 s (presenter
  = 25 fps, comp = 30 fps), insert length also a multiple of 0.2 s (pad the clip's last frame) -> words_check (shift + Whisper words of the
  insert; a word whose END is after the cut belongs AFTER the insert) + tts_sections text -> join_voice + make_props -> 
  `tools/recipes/fatek/replace_item_ep02.py` renders ONLY that item with sound, matches its loudness to the leveled episode on the unchanged
  frames and swaps it in. Chapters after the item + srt move by the insert. Reels wait until the episode link exists (Aly).
  Thumbnail tip from the same review: the famous person of a story (real frame) + the tool logo + «?» = curiosity («ايه علاقتهم ببعض»).
- EP02 REELS (2026-12-05, APPROVED = **style 31 weekly-news-reel**, Aly «thanks save knowledge and style»): 2 reels after the upload
  (youtu.be/0cpk5annqXw): Nosohy (43.7 s) + Pantone colour of the year (14.5 s). Comp `fatek-reel` (src/fatek/Reel.tsx). Steps:
  `python tools/recipes/fatek/make_reel_ep02.py <episode props> <item n> <out props> <qr png in public>` (first picture from frame 0, the item's
  first words captioned from frame 0, a caption starting in the item's last 0.5 s = next item -> dropped; end card = `projects/fatek/epNN/epNN_thumb.jpg`
  + «فاتك إيه؟ · الحلقة N» + «فيها N خبر» + QR) -> add `notes` by hand when Aly wants an aside: `{at, to, big, small, emoji}` = side paper note
  (tilted paper + lime tape, big Safaa line nowrap, small Cairo line, wobbling emoji top-left) shown INSTEAD of the fact cards on the word he
  says (ep02: «حلوة» -> «YouTubers», «بس الألوان محتاجة تتظبط 😉 / تبعد شوية عن ألوان Claude المشهورة، وتقرب من ألوان البرنامج الجديد») ->
  render -> level -16 LUFS -> CRF 23 -> .txt (titles / description with the source link + hashtags / pinned question). Then
  `python tools/news/news_db.py publish N --url <link> --thumb <thumb> --starts starts.json` ({item_id: start second in the PUBLISHED episode}).
  Kind-to-creators rule for opinions about named creators: praise first, AI use counts FOR them, the critique = a side note with 😉.
- EP03 REVIEW 1 (2026-12-12, sheet `review_ep03_notes.md`):
  - PRODUCT ITEMS: show the company's OFFICIAL video, not a stack of screenshots: full frame on its word (credit «الفيديو: …» top-left + the
    latest fact card top-right); clips with their own lower third (news bar, name plate) = `inset` (framed, smaller) so captions never cover it.
    Then a HOLD (segment 'hold': the product video with ITS OWN sound for 4-8 s, credit top-right, optional Arabic translation line) = time to
    really SEE the product («حاسس ان الدنيا اتكروتت»). Videos: yt-dlp from the official channel -> `prep_media_ep03.py` (H.264 30 fps, padded 1080p).
  - VOICE OVER on holds: one presenter line per hold, all lines in ONE TTS call (1 credit), cut on the pauses (silencedetect), hold = `vo`/`voAt`/`voDur`,
    the product sound ducks to 0.22 under it. Each line must describe what is ON SCREEN at that second (check one still per hold).
  - NUMBERS in the HeyGen voice (Arabic): 200 = «مِتين», 100 = `<pron ipa="/mit/">ميت</pron> ألف`, 150 = «مِيّة وخمسين», 500 = «نُص مليون»;
    «خَد» breaks even with the fatha -> use «كسب». Captions map them back to digits (SHOW list). Test spellings in ONE short TTS (numbered options) and let Aly pick by ear.
  - CONTESTS: name the exact contest on screen and in the voice. A platform can run two $1M contests (Higgsfield Talent Contest = ep01/ep02,
    Global Film Festival = winners Oct 2026); when in doubt announce both with a films board each (`contest_clips.py` takes a full m3u8 URL too).
  - Replacing ONE item's spoken piece: `splice_s04_ep03.py` (cut points in the silences, multiples of 0.2 s; old files kept *_v1) -> prep_ep03 -> props.
  - Never ask Aly to /mcp Authenticate before calling the tool: the connectors are usually connected (the notice is stale).
- EP03 REVIEW 2 (Aly 2026-12-12, notes 8-13 -> output/ep03_review_03.mp4 + thumbnail A/B):
  - SILENT contest films: some Higgsfield masters (index_tracks_r1.m3u8) keep the ORIGINAL sound in a separate `#EXT-X-MEDIA:TYPE=AUDIO DEFAULT=YES`
    rendition (others are dubs) -> contest_clips.py add_audio / --audio-only. Check every clip with volumedetect, never assume.
  - Chapters: ONE chapter per contest (no chapter per film / per board). Aly's own film = last card of its board, `not_winner` -> «مكسبش 🙂» red (films[].lost).
  - FLICKER = a full-frame shot / hold fading in from opacity 0 shows the empty board for a few frames -> hard cut in, fade out only
    (Episode.tsx). Flash detector: 9x16 grid, cell jumps up and back in 3 frames, >= 8 cells, at shot starts.
  - Fix WITHOUT a full render (Aly: «صلح من غير ما تعيد الفيديو من الاول»): render only the changed frame ranges (render_ranges.sh, --frames=a-b),
    then one ffmpeg concat of old raw pieces + new parts (trim by frame / audio by sample, re-encode once) -> qa_episode + level_episode.
  - Thumbnail: fatek-thumb draft (thumb_ep03.json) -> Higgsfield gpt_image_2_6 2k (1.75 cr each). Ask for «no statue / no Oscar-like award» in the prompt.
- EP03 REELS (Aly 2026-12-12: reel per news 1/4/5/6/7, the contest news as TWO silent «films» reels):
  - News reels = `fatek-reel` (Reel.tsx) from `make_reels_ep03.py`: episode presenter + voice (zero credits), then the item's HOLDS (product video with
    its own sound + the presenter's voice-over line, captioned from the TTS text on Whisper times). An UPDATE reel gets `pre` = the same story from the
    previous episode: find its second by matching the published audio (yt-dlp section) against that episode's voice.wav (envelope correlation), cut on
    silences, Whisper words; chip `tag` «من الحلقة اللي فاتت · date» then «الجديد · date». Short reel titles, never «و» between English words (use +).
  - Films reels = `fatek-films-reel` (FilmsReel.tsx) from `make_films_reel_ep03.py`: banner = contest page screenshot + names EN/AR + $ + films entered;
    hook (#1 cost vs prize), countdown cards (clip + QR + place), Aly's own film first as «MY FILM / مكسبش 🙂», summary, end card. Everything EN + AR.
    COST = credits spent on the film's Higgsfield project page (SSR payload `Credits spent`, fetched in the browser pane) × the cheapest credit
    (Ultra $150 / 9,000, higgsfield.ai/pricing.md) = an ESTIMATE, written on screen + in the .txt.
  - Aly on v1 card «الدنيا دوشة… اهدى وفني اكتر… stack فلوس بتتحط فوق بعض»: no neon bars/chips; two 3D PILES of bills that drop one by one
    (CSS preserve-3d, bills = amount^(1/4) capped 24, exact number under each), soft colours, thin meter. Clips 8.5-9 s (contest_clips.py --len).
  - Render `render_reels_ep03.sh` (raw -> loudnorm -16 + CRF 23 -> output/reels), txt `make_reels_txt_ep03.py`.
  - Aly v2 on the films reels: hook = pictures + numbers only (money_with_wings −$X → trophy +$Y, clapper ×N); SPENT vs WON must read at a glance:
    SPENT = card taps a POS (beep), receipt prints credits × price = −$X, money flies away; WON = bills rain onto the pile (bounce), trophy lands, coins
    burst. Aly then: NO sfx at all for the money / machine / receipt (only the films' own sound + music); make_money_sfx.py kept, unused. Summary «أقل فيلم تكلفة» (not «أرخص فيلم كسب»),
    most credits shows credits ≈ $. PRICE = AVERAGE credit price of all current individual plans, monthly + annual ($0.04; the cheapest Ultra price
    made his own film look far too cheap: he paid ~$440 for 9,251 credits). Pack prices are not public. His film carries a paper note (first AI film,
    one week of learning). Reel 1 hook = the product's own video FULL frame (blurred copy behind) + one big line, ~3 s.
