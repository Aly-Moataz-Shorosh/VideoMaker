# Video Maker — Aly Shorosh (read me first)

Goal: help Aly produce MANY high-quality YouTube videos (+ Shorts/Reels) with the least time, zero money,
and the fewest tokens. First deliverable: a reusable **Motion Graphics Library**.

## Who you work with
Aly Shorosh — Egyptian content creator (Cairo), CS graduate, software QC engineer, strong professional
background in graphics, media and video production. Topics: geography, history, religion, sports,
self-development, relationships, philosophy, general knowledge, explainers. New long video every Friday.
Full context: `docs/01-about-aly.md`.

## How to talk to Aly (important)
- Reply in **simple Egyptian Arabic**. Avoid mixing many English words into Arabic sentences — it confuses
  him. Use an English term only when it is a tool/button name, once, and explain it in Arabic.
- Short, practical, step by step. One question at a time at most.
- Code: clean and simple, no over-engineering. UIs: calm and descriptive.
- Free tools only. No paid services, no subscriptions beyond what he already has.
  EXCEPTION (Aly 2026-11-20): HeyGen, ElevenLabs, Higgsfield (he pays for them) — ONLY in `avatar` mode, rules in `docs/33`.

## Read order (load only what the task needs — saves tokens)
0. Skill `.claude/skills/aly-video-motion/SKILL.md` — what Aly loved (repeat) + his review mistakes (never repeat).
   Load it for every video job.
1. `docs/03-decisions.md` — what was decided and why (don't re-argue settled points).
2. `docs/05-motion-library-spec.md` — the library to build.
3. `docs/07-learn-from-codex.md` — review his earlier Codex attempt FIRST (incl. its Excel project catalog).
4. `docs/06-brand-and-setup.md` — DISCOVER brand/setup from his folders. Aly does NOT fill forms;
   ask him only what you truly can't find, in one short message.
5. Tutorial/UI shorts: `docs/16-recipe-tutorial-short.md` (proven recipe + review lessons).
6. AI avatar / AI voice / generated B-roll (Aly not on camera): `docs/33-ai-avatar-and-generative-services.md`
   (MCP servers heygen, elevenlabs, higgsfield in `.mcp.json`; first run `/mcp` → Authenticate each).
   Hybrid video (real-footage lipsync + generated Aly + B-roll + 3D + motion): `docs/34-recipe-hybrid-ai-reel.md`.
   A whole long video made with AI (twin explains, separators, boards per sentence): `docs/36-recipe-ai-world-explainer.md` (style 27).
   His AI PRESENTER + STUDIO kit (twin, voice, S4g studio + other looks, IDs, thumbnails) for ANY topic / ANY style: `docs/37-avatar-studio-kit.md`,
   files `brand/avatar-studio/` (kit.json).
6b. Writing a SCRIPT, cutting SHORTS from a long video, or scripting an AI video for REACH: skill `.claude/skills/aly-reach-method/`
   (Homus course method, his split 55% reach / 35% trust / 10% action; summary `docs/38-reach-method-homus.md`).
6e. RAMADAN 2027 series «كومبيوتر من الصفر» (maths by hand → electricity → transistor → gates → CPU → Python → CNN → LLM, 30 eps): `projects/2026-12-07 youtube ramadanComputer/knowledge/README.md`
   (NOT in git: Aly 2026-12-08, temporary project, goes to his hard disk after the series). Read its 🚩 section first = state, commands, his decisions, what is open.
   🚩 2026-12-26: ALL 30 word-for-word scripts written, reviewed 3 times, his notes 1–72 executed. Notes 51–72 = all on episode 1, now finished.
   🎬 2026-12-28: EPISODE 1 IS FINISHED (style 34, exported and uploaded by him that night) and ARCHIVED on his hard disk F: under the same project path (`اقرأني.txt` there). MONTAGE = inside Premiere for all 30.
   ⭐ Any job of the series starts with the skill `.claude/skills/ramadan-computer/` (order of work, gates, every mistake of episode 1 and its check); `new_episode.py N`, `RAM_EP=N` in front of the montage tools; after the upload `docs/49-recipe-episode-archive.md`.
   ⭐ What he SAID beats the script: `knowledge/transcripts/epNN/00_اللي_اتقال_فعلا.md` before touching any later script.
   Way of working from now: episode 1 alone until the montage (edit → «نفذ» → hand tests → record → edit), then groups 2–4, 5–8, 9–13, 14–19, 20–24, 25–30. A RECORDED episode is locked: check all 30 at every later edit and tell him first if one is touched.
   ✅ 2026-12-29: notes 73–126 EXECUTED («موافق و نفذ كل التعديلات»; 666 items, open 0, 49 only he can do by hand). His summary = `08_التعديلات/اللي_اتغير_29_ديسمبر.pdf`. NUMBERING CHANGED: old 20 + 21 = **20**, old 22–26 = **21–25**, old 27 = **26** (Loss) + **27** (Gradient Descent), 1–19 and 28–30 unchanged. Ep 3 says «شحنة» only, ep 4 proves the Electron with 4 experiments before naming it; every maths idea is explained where it is first needed (`09_خريطة_الرياضيات.pdf`), maths series AFTER Ramadan. Old version: `archive/before_notes_73_126/`. Safe editing tools: `record/ed.py`, `adddraw.py`, `see.py`, `changed.py` (every changed line against a backup, with its page).
   🧠 2026-12-29 (same day, later): note 127 EXECUTED in 3 rounds («و اعمل update للسكريبتات كلها و نفذ», ~50 messages): do we understand what electricity IS? 23 episodes changed (ep 1 untouched), ep 8 most (zipper game «وهم الفهم العميق», sealed box, existence / qualities / essence, how sure, what is open in Dec 2026, Dr. Mosharafa's own attempt refused by Dirac, his personal word on faith; ONE episode of ~45 min, his decision, never ask). His file = `08_التعديلات/اللي_اتغير_ملاحظة_127.pdf`; ALL knowledge kept apart from the scripts = `knowledge/10_المعرفة/` (body.md + build.py, books_map.py = «خريطة الكتب»: depth, trust, who else says it): read it before any physics or philosophy edit. Old versions: `archive/before_note_127*/`. Method lessons: docs/46 §10–11.
   🔁 2027-01-01: notes 128–159 EXECUTED (his PDF on episodes 2 and 3, «تفهم ال notes … و تصلح و السكريبتات كلها»). His rule for all 30: **nothing ready-made enters before its problem** («نفهم فا نخترع الاجهزة»); borrowed things are called «سلف» (charger 4 → 6, LED 5 → 7).
   3 and 4 SWAPPED, still 30: 2 = ruler in his own order · 3 = «الدنيا معمولة من إيه؟» (elements, Atoms, Electron, who moves, depth: sight, language, real debates) · 4 = «نخترع بطارية» (loop, Volt, meter as a balance, lamp, Resistor, Ohm). Old 3 / 4 in notes 1–127 = old order.
   His file = `08_التعديلات/السرد_واللي_اتغير_1_يناير.pdf`; old version `archive/before_note_128/`; method docs/46 §12. 13 experiments he must try by hand.
   🔀 2027-01-01 (night): notes 162–167 EXECUTED (HIS idea: people used electricity before they knew the atom). ORDER NOW, still 30: 2 ruler · 3 battery · 4 lamp with rules · 5 Relay · 6 atom + Electron · 7 Silicon · 8 Transistor.
   «Who walks in the wire?» stays a mystery from 2 to 6 (no Electron / Atom word or − sign before 6, `unk()`); a gear computer that reads a 7 = 15 machines, over 100 m, 113 days (hook of ep 2, returns in 5 8 11 13 19 29). All 30 read again in order.
   His file = `08_التعديلات/الترتيب_الجديد_1_يناير.pdf`; old version `archive/before_note_163/`; method docs/46 §13. Open: 161 (his stronger hook). 160 refused.
   🎬 2027-01-02: notes 168, 169, 170 EXECUTED («نفذ كل حاجة و خليك ماشي بطريقتي وفلسفتي»), 299 lines in 22 episodes. **NO experiment by his own hand**: every one is a clip `[▶name]` (100, with seconds, `record/instead.py`, PDF `11_الفيديوهات_اللي_هتشغّلها.pdf`), a drawing or the computer screen; clip speech OFF (one says «Electron» too early).
   His own failed try became the riddle of ep 2 (humidity). NEVER say the charge carries the energy (ep 3 against ep 5). New comparisons: yeast and parking, not salt and chairs. His file = `08_التعديلات/اللي_اتغير_2_يناير.pdf`; old version `archive/before_note_168/`; method docs/46 §15. 
   ✍️ 2027-01-02 (night): notes 161, 171, 172, 173 EXECUTED, open 0. HOOK RULE (173): every opening comes from the series' own story (ep 2 = 113 days with gears, ep 6 = «who is moving?»), never a spectacular experiment alone. Ep 2 compared again with HIS PDF (metal wire experiment back, years, «saw / concluded / not known»), useful points of his GPT summary checked at the original sources
   (ladder not two boxes in ep 3, spark doubling in ep 6), one promise line after the greeting in 3–8, 77 long lines split: he LOOKS at the script and says it his way = style of ep 1, no line above 40 words, no idea lost.
   His file = `08_التعديلات/اللي_اتغير_2_يناير_بالليل.pdf`; old version `archive/before_note_171/`; method docs/46 §16.
   🃏 2027-01-02 (late): notes 174–178 = his PDF «تعديلات 4» EXECUTED, open 0. **Scripts 2–30 are GLANCE CARDS now** (`record/card.py`, `CARDS` in `epNN.py`): one step = number + headline + max 4 short lines + picture; page 1 = ladder of headlines; quote in a box with its name; history one small line;
   no back references, no person stories, nothing that no later card is built on. Ep 3 rewritten: «نعمل كهربا كتير، ونخزّنها» (generator, battery as a closed box, circuit, measure; no chemistry). Essence talk and his mark **088111** = ep 8. His file = `08_التعديلات/اللي_اتغير_تعديلات_4.pdf`; old full scripts `archive/before_note_174/`; method docs/46 §17.
   → a new chat = his edits, from note **179** (next free source = E695; a video he sends = KNOWLEDGE for the scripts, never its clips, unless he asks): write each one at once, before answering, with `python record/edits.py add …`, propose the wording (`how`), send him `08_التعديلات/التعديلات_الجديدة.pdf` (`new`),
   execute NOTHING before «نفذ», then `go` → edit `record/epNN.py` → `build.py NN` → look at the page → `done`. Never read `review_scripts_notes.md` whole (300 KB): `edits.py show 22`.
   Settled, never ask again: 35.4 (the balloon, not the half ruler). NUMBERING also changed 2026-12-24 (old 1–20 = 2–21, old 21 + 22 = 22): numbers in `guide/` and older `archive/` = OLD.
   ⭐⭐ GOAL before examples: fun first, the viewer finds out late that they learned to think; examples may change, the goal not. He records from SMALL PDFs (`06_السكريبتات/`, `05`, `07`); the big guide v6 = our reference only.
   Holds for all 30: source small on screen for every fact, a simple cool proof on camera before building on it, a name only when we reach it, unit before number, length is not a measure, safe for kids,
   stands alone (no old video, no personal story), never say electricity brought the idea (gears had it).
   NEXT: he looks at the cards of 2 and 3, sends a photo of 10 digits + a house in his handwriting (ep 29), records episode 2 (`input/ep2/` is ready). Not reported by him yet: the handwriting reader (eps 1, 29) on his own writing (its Camo picture works since 2026-12-26: `ep29_reader/cameras.py`; Claude never turns his camera on).
   Experiment files = `knowledge/simulator/` (24 double-click .bat + the ep 20 translator page), all built and tested. Explainer VIDEO = `docs/42-recipe-cfs-explainer.md`.
6h. SCRIPT SERIES / any word-for-word explainer script in his voice: `docs/46-recipe-script-series.md` (method, the 10 questions from his criticism, numbered notes, deep review) + starter kit `tools/recipes/ramadanComputer/scripts/`.
6d. WEEKLY NEWS show (Aly says «عايز الحلقة»): `docs/40-show-weekly-news.md` + news db `tools/news/news_db.py` (no news twice; updates point back with thumb + date + QR).
6f. AI SHORT FILM / cinematic AI scene (one-shot generated film, Egyptian characters, VFX, dialogue): `docs/43-recipe-ai-short-film-prompt.md`
   (prompt skeleton + model weak spots + the two prompts Aly liked, Higgsfield Arena 2026-12-14).
6c. Vertical SHORTS from an AI long video with his talking twin (mind maps, circle/full-frame twin, CTA sync, face + name lessons): `docs/39-recipe-ai-shorts-v3.md`.
6g. MUSIC beds + SOUND EFFECTS for any job: his own library `brand/sound-library/` (Suno, 2026-12-19): `docs/45-sound-library.md`,
   pick from `index.json` (Aly's page `المكتبة.html`), copy only the needed files into public/.
7. Only if needed: `docs/02-current-workflow.md`, `docs/04-pipeline-plan.md`, `docs/08-token-rules.md`,
   `docs/09-chat-history.md`.

## Hard rules
- ASK EVERY JOB (Aly 2026-12-27): before starting any video, ask which way: inside Premiere (layers in a copy of his `.prproj`, After Effects when needed, `docs/47`)
  or the old way (full review render). Question + table: first section of `docs/14`. Ramadan series = inside Premiere, decided, don't ask.
- OVERLAP LAW (Aly 2026-11-23, «take care from overlaps, make sure it is general rule»): NOTHING on screen may overlap anything shown
  at the same moment, and everything stays inside the safe area — hand-placed cards included. Every props build runs a general
  resolver (aiworld: `work/scripts/v9_resolve.py`, moves the later card + its arrows to the nearest free spot) and an overlap check
  that must print 0 (`check_overlap_v9.py <props>`); in other compositions do the same check before rendering.
- REVIEW NOTES LAW (Aly 2026-11-23): every note he gives MUST be executed. Write each one into the project sheet `review_*_notes.md` as he says it.
  NO new version until every note is ✓ (still-checked). Blocked by credits, /mcp or a missing file -> ask him and hold the version; never drop a note silently.
- Never edit, move or delete anything in the Codex folder or in Aly's other automations
  (reels-publisher, instagram-comment-dm). Read only.
- Never open/read video files as frames to "look" at them (exception: ONE frame when 06 says so). Work from text (transcripts, JSON, code).
  To check a motion visually, render ONE still frame (PNG), not a video.
- Never put money-costing services in the flow — except HeyGen / ElevenLabs / Higgsfield in `avatar` mode (docs/33):
  say the credit cost before every generation, shortest test first, never auto-regenerate.
- NEVER delete OR OVERWRITE a video file (full videos, render chunks, reviews, mixes, a broken or short export too) without asking Aly first (2026-10-25, 2026-12-28). A new version gets a new name. If only the opening/ending changed, render those and splice the old middle.
- When a job is DONE, delete all TEMP files yourself (Aly 2026-10-28): render chunks/parts, PNG frame sequences, Blender frames already
  encoded, bundles, temp mixes, still checks. Keep final videos + .txt, review videos, public/ clips, inputs. Next smart redo = the delivered video as base.
- Keep `motion-library/catalog.json` as the single source of truth for templates (see spec).
- Git: repo https://github.com/Aly-Moataz-Shorosh/VideoMaker, branch `main` only. After EVERY code/docs change: commit + push right away (no asking). Never commit `projects/` (new jobs) or videos/audio — .gitignore handles it.

## Current state (update this section after each work session)
**Start every job with `docs/14-production-modes.md` (job types, density rule) + `docs/13-plan-rules.md`
+ `docs/15-style-library.md` (what Aly's work looks like; pick a color pack per video).**
Aly-facing guide: `ابدأ هنا.md`; new project = `new-project.bat` → `projects/<date> <type> <name>/`
(input/, assets/, notes.txt). Tests live in `projects/_tests/` (00-calibration input is a HARD LINK — never write).

Done (2026-10-06):
- Codex review `docs/10`; identity `docs/11` (Aly-approved colors/text; name = logo images, text "Aly Shorosh";
  Arabic spelling شرش); `brand/theme.json` v1; brand files in `brand/` (logo, sfx, logos-tools).
- Remotion lib (registry in `motion-library/src/registry.ts`): keyword_pop, side_picture, captions (always on,
  LTR groups for English), subscribe_press (youtube/instagram), portal_world (matte, wave world, alyX move),
  counter, bar_chart, steps_list, icon_pop, section_transition; `edit`/`edit-v` compositions with smart zoom
  cues (punch/push/out). 9:16 = centered crop; graphics zone 0.40–0.66, captions below.
- Tools: transcribe.py (large-v3-turbo + 2nd pass for weak parts), matte.py (RVM mobilenet r0.4, despill
  edges; resnet50 tested — not better), build_edit.py (plan → edit json, Premiere XML, SRT, review mp4,
  overlays; --plan/--name/--vertical; cut=false default), fetch.py (yt-dlp).
- Dry run: full auto-edit 440→198 s (Aly: "very nice", wants MORE motion; cutting is his job now).
  Test short `_tests/00-calibration/output/short_01.mp4` (16 cues / 39 s).
- Aly wants (not built yet): intro + transitions + outro for > 5 min videos (outro asset
  `_branding/outro_1.mov`; R01 originals on drive F:), faceless videos (full-screen scenes), maps,
  better roto (ask what looked bad), more infographic types.
- 2026-10-06 style study of ALL his folders (F: Youtube/180 Daraga/Work + archives) → `docs/15-style-library.md`,
  `brand/packs.json` (10 packs, `plan.pack`), evidence `references/style-sheets/` (3 MB). Identity = logo/
  signature + subscribe + intro/outro + Aly; colors free per video. New: `cta_endcard` (his reel end card + QR).
  Tools: `style_sheet.py` (local), `stream_sheet.py` (YouTube frames, no download).
- F: drive and all external folders are READ-ONLY. Copy small things only. Genjutsu clips copied to `brand/clips/` (cue brand_clip).
- 2026-10-06 first real job `projects/2026-10-06 shorts RippleCutToll` → ONE condensed 9:16 short (~75 s) +
  his CTA clip. New: templates `screen_ui` (crop of a real screen recording + highlight marks) and `comment_cta`;
  build_edit plan keys `video` (alt footage), `keep` (exact ranges), `append` (CTA clip, anchors "A1:S001"),
  cue `"src": <sec>`; `motion-library/stills.mjs` (N still frames → 1 sheet). His edit had overlays baked in →
  `work/mkclean.py` rebuilt clean V1 from his .prproj. (transcribe.py print crash on Windows fixed.)
- RippleCutToll DONE: Aly approved `output/short_02.mp4` (v2 after review). Full recipe + lessons: `docs/16-recipe-tutorial-short.md`.
- NEXT (Aly 2026-10-06): After Effects versions of `comment_cta` (YouTube/comment popups), `screen_ui` (video card)
  and `side_picture` (picture sliding in) — editable colors (Essential Graphics / controls) so he reuses them himself in AE.
- 2026-10-08 `projects/2026-10-07 youtube figmaMake` (his final 8:18 edit, motion only, nothing cut, his intro/outro
  untouched via `plan.quiet`) → `output/review_01.mp4`. Recipe + gotchas: `docs/17-recipe-youtube-motion-only.md`.
  New templates: egypt_crowd, judge_scene, logo_flow, same_word, credits_drain, green_clip (+ world map data).
  Aly reviewed v1 (scenes "ممتاز جدا"; 6 mistakes → checklist in docs/17 + memory) → `output/review_02.mp4`
  fixes all 6 (badge greeting, picture on the word, face pan via tools/face_pos.py, green clip native side,
  click marks in every tutorial recording, Claude Code/Codex/Copilot/Cursor logos). Aly approved v2 ("كدا احسن بكتير"). Lessons saved in skill `aly-video-motion`.
- 2026-10-08 figmaMake → 6 VERTICAL reels `output/reel_1..6.mp4` (ROTO MODE: he is cut out at the bottom over a
  grainy two-blue motion background, recordings big on top, his CTA clip + comment_cta at the end). Plans:
  `work/scripts/make_reels.py`; mattes `public/projects/<code>/roto_*.webm`; textures `tools/make_grain_bg.py`.
  Aly approved the reels ("زي الفل"). Project folders may be archived off-PC: reusable scripts in `tools/recipes/`,
  green-screen clips `public/brand/greenscreen/`, CTA clip `brand/clips/cta_comment_youtube_9x16.mp4`. Layout rules in skill `aly-video-motion`.
- 2026-10-08 `projects/2026-10-08 shorts theodesy` (17:18 "حكاية الفيلم") → 10 FACELESS-FIRST vertical shorts: full
  motion graphics (new composition `film-short`, kit `src/film/`, pack `darkroom`), his cut-out only start/middle/end
  (raw HDR clips, auto-graded car shots), CTA clip at the end. Recipe: `docs/18-recipe-faceless-film-shorts.md`.
  Old projects' public assets parked in `motion-library/_parked_public/` (move back if an old project is re-rendered).
  Aly: animation "ممتاز ممتاز ممتاز" (technique = default for coming projects). Audio was his only complaint → versions:
  v2 podcast-processed voice + 39 synthesized sfx (`tools/make_sfx.py`, sfx liked), v3 AI voice (Edge TTS + OpenVoice
  timbre, short re-timed to the voice), v4 (short 2 only) his cut-out the whole short + ORIGINAL voice + sfx. He closed the
  job after v4 ("كدا شكرا"). Exports: `output/sfx_only/` (sfx stems), `output/voice_original/`, Word script, and a
  `<video>.txt` (titles + description + pinned comment) beside EVERY video in all projects. Scripts archived in
  `tools/recipes/theodesy/`. Next time: suggest Adobe Podcast "Enhance Speech" (free tier) for his voice — none of my
  local voice cleanups satisfied him.
- 2026-10-09 `projects/2026-10-09 shorts vhstodigital` (his 2023 video "VHS لـ Digital", fetched from YouTube) → 4 shorts he
  picked from my list (1 his own way, 2 price 30→300, 4 EasyCap vs his way, 8 nostalgia) = `output/short_{1,2,4,8}.mp4`.
  New look `vhs` for `film-short` (prop `look`, kit `src/vhs/`: CRT, VCR, cassettes, RCA cables, OSD, scanlines, chain diagram);
  real footage = cropped clips of his screen captures (B&W EasyCap vs colour). Scripts `tools/recipes/vhstodigital/`.
  **Aly rule (2026-10-09): never clean/process his voice unless he asks — original audio + sfx only.**
  yt-dlp needs `--js-runtimes node` (else ~100 KB/s). v1 review → v2 (waveform edges `edges.py`, even voice level
  `level_voice.py`, short 1 = both ways from his summary). Aly approved v2 ("زي الفل"). Recipe: `docs/19-recipe-vhs-shorts.md`.
- 2026-10-09 **STYLES CATALOG** `styles/` (Aly: "لما اجي اعمل فيديو جديد احط بس انهي ستايل"): numbered folders 01–06, each
  `sample.mp4` + `cover.jpg` + `اقرأني.txt`; index `styles/الستايلات.md` (Aly) + `styles/styles.json` (Claude: recipe/scripts
  per number). `projects/_template/notes.txt` has a line `الستايل: ..` → read it first and build that style. Add a new
  numbered folder whenever a new look gets approved.
- 2026-10-09 `projects/2026-10-09 shorts cairohistory` (his "خريطة القاهرة", Google Earth) → 4 MAP shorts (1 summary build, 3 Port Said
  street was a canal, 2 Zamalek, 9 seat of power ×7). Map = HIS KMZ (`E:/root/output/GoogleEarth/*.kmz`) + OSM Nile → `src/cairo/` engine
  (3D tilted map, houses rise inside his polygons, years, countryball cities, crown hops). Recipe `docs/20-recipe-map-history-shorts.md`.
  Then all 9 shorts (4–8 too). APPROVED = v2 of 4/5/6 → **style 07 map-history** (big cut-out in the opening, small round webcam after,
  no roto). Outputs: `output/` (v1), `output/v2/`. Scripts `tools/recipes/cairohistory/`. Aly: "ممتاز… عاش اوي" (2026-10-10).
- 2026-10-10 `projects/2026-10-10 shorts historyOfGraphics` (his "تاريخ الجرافيكس", 12:25) → 9 ideas, best 5 first (3 death→writing,
  4 pyramids/dead sciences, 5 stone→paper→print, 7 main skill per era, 9 whole history), then the rest (1 weak human, 2 three criteria,
  6 picture = 1000 words, 8 82% video + teach kids) = `output/short_1..9.mp4` (first 5/7/9 kept in output/v1; v1 press was frozen + a Nazi poster
  in his propaganda insert — never use that clip). NEW look 'hist'
  (`src/hist/`): ONE continuous timeline world, old LEFT → new RIGHT, camera walks/stops/zooms per era, photo/clip circles, HUD era+year,
  3 criteria meters; his face = BIG circle opening that shrinks into a small circle to the end (NOT a cut-out). Music from Pixabay
  (only tracks WITHOUT Content ID), pictures Wikimedia Commons. Recipe `docs/21-recipe-timeline-history-shorts.md`, scripts
  `tools/recipes/historyOfGraphics/`. APPROVED ("الجودة حلوة اوي اوي اوي ممتاز") → **style 08 timeline-history**; job closed.
  Only note: short 1's music (curious_mind) too busy → calm music only from now on (don't re-edit the delivered ones). Cairohistory/vhstodigital public parked.
- 2026-10-10 NEW SHOW "انت بتشتغل ايه" (interview, guest per episode, depts حاسبات cs / فنون fnon): show bible
  `docs/22-show-enta-btshtghl-eh.md` (look = his intros + styles.png stickers + film grain/glitch; pacing ~1 change / 2 s).
  Episodes via `projects/انت بتشتغل ايه/new-episode.bat` → `<date> epNN <dept> <guest>/`; brand copies in `brand/enta/`.
  Nothing rendered yet — waiting for his first edited episode.
  2026-10-27: 3rd department رواد الأعمال (`biz`): new-episode.bat option 3 (epNN per dept), vector stickers bulb/coin/chart_up/
  briefcase/rocket/shop, his question sets بزنس + صاحب مشروعين (docs/22). Intro = `brand/enta/intro_biz.mp4` (1080p); no separate logo png.
- 2026-10-10 EP01 `projects/انت بتشتغل ايه/2026-10-10 ep01 fnon Ahmed Moataz Shorosh` (guest = BIM architect, Technical Design dept;
  ONE wide couch camera, Aly LEFT) → `output/review_01.mp4` (+ .xml/.srt/.txt). Virtual camera on the speaker (voice clustering),
  enta kit (`src/enta/`: stickers from his sheet, term cards, taped photos, 5 full-screen boards), sfx cue. Recipe in docs/22
  ("Episode 1 recipe"), scripts `tools/recipes/enta_ep01/`. Waiting for Aly's review.
- 2026-10-14 `projects/2026-10-14 shorts ffmpeg` (his 2021 FFmpeg lecture clip, no face, style "جديد" + 5 Behance links) → NEW look 'pop'
  (`src/pop/`: violet + neon lime, grid, pixel dissolves, Figma selection boxes, glossy smiley ball, cursor clicks, echo type, tickers,
  polaroids, lavender HUD) → 3 faceless shorts `output/short_1..3.mp4` (1 condensed tutorial, 2 why it opens & closes, 3 three ways to open CMD).
  Aly: animation liked a lot, but split shorts = incomplete info → v2 ONE full short `output/v2/short_full.mp4` (2:43). RULES: ask one or
  several shorts first; never ≥ 3:00. Recipe `docs/23-recipe-pop-studio-shorts.md`, scripts `tools/recipes/ffmpeg/`. v2 APPROVED ("تمام") → **style 09 pop-studio**.
- 2026-10-14 `projects/2026-10-14 shorts lighting` (his "lighting your setup", 12:41, style "new" + Behance ref S.r. Seth Portfolio 2026) →
  asked first → ONE full short `output/short_1.mp4` (2:49). NEW look 'glass' (`src/glass/`: frosted glass cards on charcoal-navy glows in HIS
  channel colours, typing words + gold pill, Light Studio toggles clicked on the moment each light turns on, sphere 2D→3D, vector bust lit
  from an angle, spill/foil/grid, phone Manual Focus) + `Cam` = his camera ALWAYS on screen (cam.mp4 of the kept pieces, modes full/low/
  wide/mini/hide; wide on every light reveal). Recipe `docs/24-recipe-glass-face-shorts.md`, scripts `tools/recipes/lighting/`.
  APPROVED ("الستايل حلو", 2026-10-15) → **style 10 glass-face**. Parked public: ep01 + historyOfGraphics → `_parked_public/` (move back to re-render).
- 2026-10-15 `projects/2026-10-15 shorts adobeaudition` (his Audition voice-fix video, style 10) → asked first → ONE full short
  `output/short_1.mp4` (2:02). Glass look + his face always on (talking head, then the webcam CORNER of his screen recording: Cam modes
  `corner`/`cmini`), his real Audition recording big in a glass card with gold boxes on every click (`Screen`), real voice bars before/after
  (`Sound`), scenes `src/glass/audition.tsx`. NEW TRIAL: QR of the full-video link in the CTA (`CommentCta` qr/qrAt; at the top, never on
  his face) + in the last scene. Scripts `tools/recipes/adobeaudition/`. Aly v1 review: needs a HOOK → `output/v2/short_1.mp4` (1:32): before→after hook, steps at once with zoom on every click, small round webcam, voice enhanced (not the demo). v2 review: hook must be the REAL demo he played (1:53 before / 1:59 after) → v3; Aly: use his OPENING demo (0:00 Before label / 0:10.8 After) → `output/v4/short_1.mp4` (1:31, his real clip big in the middle). APPROVED v4 ("تمام") → **style 11 tutorial-hook-glass**, recipe `docs/25-recipe-tutorial-hook-glass.md`.
- 2026-10-16 show intro video `projects/انت بتشتغل ايه/فيديو تعريفي` (Aly alone, 4:23, nothing cut, no intro/outro) → `output/review_01.mp4`:
  enta look, files screenshot 2023, muted intro teasers on the side, new boards enta_flavours + enta_drawer. Code `enta00`, recipe in docs/22. APPROVED v1 ("حلو جدا الفيديو").
- 2026-10-16 `projects/2026-10-15 shorts aftereffects to code` (his AE → Lottie/Bodymovin tutorial, style "2 and 6 and 10") → asked first → ONE
  full short `output/short_1.mp4` (2:51): NEW mixed look 'lottie' (`src/glass/lottie.tsx`: grainy two-blue bg + glass + light VHS OSD, his
  water-circle animation rebuilt in vector, code typed in a vector editor, real AE/browser screen with gold click boxes, round webcam).
  Aly: v1 "طويل على الفاضي" → v2 `output/v2/short_1.mp4` (1:01, his 8-part outline, one sentence each).
  Recipe `docs/26-recipe-lottie-mixed-short.md`, scripts `tools/recipes/aftereffects2code/`. v2 "احسن بكتير" + 4 notes → v3 `output/v3/short_1.mp4` (1:23). APPROVED v3 ("ده ممتاز حلو اوي") → **style 12 lottie-mix**.
- 2026-10-16/17 `projects/2026-10-16 youtube premiere pro course` (his 2018 Premiere course, 3 YouTube parts 2:55 h → ONE course video 2:58,
  nothing cut, no intro/outro): NEW composition `course` (25 fps, `src/course/`: screen ALWAYS visible full/side + click zooms, Kw pills,
  Def/Fig cards, keycaps, DaVinci names, ⚡ 2026 cards with best video + QR, concept animations, 47 chapter separators with music, opening =
  2018 proof + 3 coverage rings 100/81/71 + timestamps, last chapter = what to learn next). Ch1 review approved after 2 notes (music in the
  opening, no "الحلقة N"). Recipe `docs/27-recipe-course-video.md`, scripts `tools/recipes/premierecourse/`, sources `research/` (44 verified
  screenshots), Excel `output/تغطية_كورس_بريمير.xlsx`, description `output/premiere_course_full.txt`. Full render → `output/premiere_course_full.mp4`.
- 2026-10-18 premiere course → 44 SHORTS series (`output/shorts/NN_name.mp4` + `.txt`, posting order = file number, most impressive
  first). Composition `course-short` (series frame + band: title, REEL NN/44, chapter + minute; captions; QR + his whole CTA clip).
  Aly's review notes (whole words, whole sentences, show the changing panel, anim + real screen, correct drawings, self-contained,
  compress like `ffmpeg -i in out`) → docs/27 "Shorts series" + skill. All 44 rendered; 2nd review fixed 1/25/30/31/34 (click marks in
  dual cards + manual `clicks`, timeline on screen, fast start, his own rose+Save example drawn = anim `RoseKey`). Job DONE (Aly: "thank you").
  `_raw` deleted; `output/full` course chunks (1.5 GB) still kept — ask before deleting.
- 2026-10-18/19 `projects/2026-10-18 shorts newstage19shorts` (his 52-min New Stage 19 lecture "Digital Art") → 30 viral shorts
  (hook first + rewind, headline, 3D-emoji tray, side badge + QR, no CTA). v1 small card + v2 roto rejected → v3: he fills the
  9:16 frame cut from the RAW HLG file (`cam.py`), faces of others blurred, Fluent 3D emoji. Recipe `docs/28-recipe-lecture-stage-shorts.md`,
  scripts `work/scripts/` (build.sh N…). Output `output/v3/NN_slug.mp4` + .txt. Review 2026-10-19 ("حلو اوي اوي ممتاز") → 18 shorts redone (real material,
  three.js scenes, NO blur — he blurs himself; old in `output/v3/archive/`), then 28 v2 (lip-sync fix: separate audio/video concat;
  qc_sync.py + qc_cam.py). APPROVED → **style 13 lecture-stage**, scripts `tools/recipes/newstage19/`. Shorts built before the sync fix
  (all but 28) drift up to 0.28 s — rebuild only if Aly asks. 28 v3 fixes a stale reused camera (build.sh now checks camera timeline + length). Then 4 more shorts 31–34 from the
  unused lecture parts (`new_1019.py`, TOTAL 34). Job closed (Aly: "thank you").
- 2026-10-20 show "انت بتشتغل ايه" حاسبات EP01 `projects/انت بتشتغل ايه/2026-10-20 ep01 cs quality control` (guest Aiman Ismail, Senior QA;
  ONLINE = Google Meet screen recording 30:23). Aly rejected his OBS frames ("دوشة") -> simple: Meet UI hidden, webcam tiles on a calm
  dark bg, cadre switches instead of zoom, zoom only inside a tile ≤1.08 (`src/enta/Meet.tsx`, cue `shot`). 13 QA boards
  `src/enta/BoardQA.tsx`, vector stickers `src/enta/vstick.tsx`. Render = 5-min muted chunks + ffmpeg audio (`work/scripts/render.sh`),
  30 fps proxy `source30.mp4` + PNG grain (SVG noise made it 14 h). Recipe docs/22 "حاسبات ep01", scripts `tools/recipes/enta_cs01/`.
  Aly reviewed the review_01 chunks -> `output/review_02.mp4` (full, with sound) — APPROVED ("حلو جدا") -> **style 14 online-interview**.
  Rule: compress shorts always, LONG videos only after asking him.
- 2026-10-21 cs ep01 -> 4 vertical SHORTS Aly PICKED from my 17-idea list with motion % (14 API, 10 roadmap, 11 manual/automation, 4 production) `output/shorts/NN_slug.mp4` (+ .txt titles/description/pinned, link youtu.be/5xqomlWcKzE):
  NEW composition `meet-short` (`src/enta/MeetShort.tsx`): stacked Meet tiles / speaker big / approved long-edit board on top, hook +
  rewind, captions, end card = episode thumbnail + QR (no CTA clip). Recipe docs/22 "17 vertical SHORTS", scripts `tools/recipes/enta_cs01_shorts/`.
  v1 picture was 0.93 s off (empty rewind clip) -> fixed + picture-sync gate qc_av.py; whoosh only on cadre moves; level.py limiter = same -16 LUFS. Waiting for review. Long-episode public (source30.mp4) parked in `_parked_public/2026-10-20 ep01 cs quality control/`.
- 2026-10-21 `projects/2026-10-21 shorts graphictablet` (his 2022 "أهمية الجرافيك تابلت", style 10 + QR end like 11) → asked first, Aly picked
  6/3/5/2/7 of 8 ideas → `output/short_{6,3,5,2,7}.mp4` (0:52–1:38) + .txt, sfx_only, voice_original. Scenes `src/glass/tablet.tsx`
  (declarative `tb_free` items, his picture-in-picture inserts shown big `tb_clip`, checklist, tablet↔screen map, LaTeX vs pen, whiteboard
  story map, QR end). Camera = ONE decode + trim per piece + concat in order (select reorders!). Recipe `docs/29-recipe-glass-face-talk-shorts.md`,
  scripts `tools/recipes/graphictablet/`. APPROVED ("الفيديوهات ممتازة") → **style 15 glass-face-talk**. RULE: a YouTube QR NEVER without
  that video's thumbnail → v2 = thumbnail + QR end in `output/v2/` (v1 kept; only the end re-rendered + spliced, `v2_end.sh`). Job closed.
  Unsure: he says "14" buttons (Huion page: 12 hard + 16 soft) — hidden in captions.
- RULE 2026-10-21: the `<video>.txt` beside every video starts with the exact header `العناوين:` (his posting script reads it), then الوصف
  (free length) with ONE line of real #hashtags inside it (2026-10-30), then `الكومنت المثبت:` (exact: his reels-publisher bulk.py
  reads only العناوين/الوصف/الكومنت headings). NO YouTube link, NO posting-order line. Skill aly-video-motion + memory aly-notepad-format.
- ⚠ Remotion copies public/ (~2 GB) into Temp on EVERY bundle/still → C: hit 0 bytes twice. Use `stills_cli.sh`
  (one bundle in out/bundle), set TEMP/TMP to `motion-library/out/tmp` for renders and DELETE that folder after (one render left 13 GB).
- ⚠ C: fills during renders = Windows auto page file (19.4 GB) when RAM is full -> Remotion --concurrency=6 (not 10), temp never on C:, purge npm/pip caches after jobs (2026-10-29).
- ⚠ E: ~17 GB free. Premiere 2020 alpha format still untested by Aly (`_tests/premiere-test`).
- 2026-10-22 `projects/2026-10-22 shorts Journey to the center of computer graphics` (his whole playlist "رحلة إلى مركز الجرافيكس", 37 videos)
  → plan of 48 shorts (`خطة_الشورتس.md`), PILOT 3: `output/08_vectors.mp4`, `33_scarecrow.mp4`, `44_3d_programs.mp4` (+ .txt). New look 'journey'
  (`src/journey/`): series bar (3 stations = HIS logos), his channel logo + name at the bottom, end = playlist thumb + playlist QR + original
  video thumb (no QR), calm bg, Oz chapters DRAWN (no film), three.js scenes. HIS logo files + CLEAN voice files from
  `F:\_root\output\Youtube\Aly Shorosh NEW\` (copy only). Recipe `docs/30-recipe-journey-series-shorts.md`. v1 review (liked opening/end/colours) -> v2 `output/v2/` (v1 in output/v1): REAL
  example pictures (his work -> his video -> Commons) + be.net/shorosh tag, his matted face in a circle in Oz chapters, nothing clipped. v2 review -> v3 `output/v3/` (his own episode motion jy_clip, photo zoom to pixels, Behance QR, Oz face from his frame + whole-frame examples). v3 review -> v4 `output/v4/` (my motion back at 3 spots + word chips under his clips, pop-out scarecrow, bubble tails, clear 3D principles, name colour).
  v4 APPROVED ("حلو اوي انت كدا فهمت زوقي") -> WHOLE series in playlist order `output/series/NN_slug.mp4` + .txt
  (01 intro, 02–31 هو ايه, 32–40 Oz, 41–48 programs; 08/33/44 = v4 pilots). Data per section in project work/scripts (*_data.py, meta_all.py),
  archived `tools/recipes/journey/`; recipe docs/30 "The whole series". Aly's review 2026-10-23 (only named shorts redone, originals in
  `output/series/archive/`): outro text sizes, 10 = my photo-edit motion instead of a third-party clip, 11 = video audio, 31 = series-end
  text, 32 = opening sound + face track, 35 + 36 MERGED (2:54, no file 36), 37-40 = published audio with music + face 4:3 rectangle,
  37 = real LearnFree playlist screenshot. APPROVED as **style 16 journey-series** (styles/16). Job done ("thanks").
- 2026-10-24 `projects/2026-10-20 youtube audioproduction` (his 2021 ONLINE Zoom session "الصوت للفيديو", 2:03 h, students' voices) → ONE
  course video, composition `course` at 30 fps (`src/course/audio.tsx`: teaser "هتشوف في الكورس ده" from his own clips, 2021 proof from
  the taskbar date, Claude's opinion + counted stats (vector Claude spark), parts map + grouped timestamps, FilmTag). Aly rules: nothing
  cut / sped up, the session audio NEVER touched (mix_audio.py = pieces as-is, checked 0.01 dB / 0.7 ms), music only in opening/separators,
  31 chapters in 7 PARTS, motion only where it explains. Scripts `tools/recipes/audiocourse/`. `output/review1.mp4` = opening + part 1. Review 1 (2026-10-25): teaser smaller card + course minute, small proof frame (no zoom) + "still useful", 100% screen removed, Claude opinion = COVERAGE rings (`coverage.py` -> work/coverage.xlsx: fundamentals 71, mics 83, Premiere 55, Audition 53 = per TOOL; what was left out written on the card), opening ~48 s -> `output/review2.mp4`. Review 2: proof card smaller + zoom INTO the date, opening pages at 82 %, coverage rechecked vs transcript (same numbers), new 5 s screen ORecommend (Claude's reasons, each really in the session) -> `output/review3.mp4`. Review 3: Premiere course thumb + QR on the coverage card, card block centred. Review 4: teaser + films/terms/explosion demo, 'hide' screen key (no empty card behind opening pages), VCol centring, ONextVideos (4 of his videos, thumb + QR). FULL VIDEO `output/audio_course_full.mp4` (2:06:52, re-rendered 2026-10-25, 13 concept anims `src/course/audioAnims.tsx`, closing chapter ONextA; `render_full.sh` = 9000-frame chunks in output/_chunks, delete one to redo; audio QC 93 probes ≤0.05 dB / 0.7 ms) — sent, waiting for review. Not compressed (long video: ask first); _chunks kept until approval.
- 2026-10-26 audio course uploaded (youtu.be/2XVRSnTuZJQ, thumbnail in assets/) -> SHORTS series "أسرار الصوت": plan of 32 (`خطة_الشورتس.md`),
  composition `course-short` now generic (brand logo/name, src size, end card = thumbnail + QR, CTA word; look `sound` teal/violet). PILOT 4 in
  `output/shorts/`: 01 phone voice, 02 explosion, 03 noise removal, 04 sound = wave in REAL 3D (three.js `src/course/sound3d.tsx`) + 04b the same
  in BLENDER 5.2 (`tools/blender/sound_scenes.py` -> webm alpha clips `public/projects/audio/b3d/`, scene `BlenderClip`; Blender at
  `E:/root/_assets/programs/Blender Foundation/Blender 5.2`, GTX 1050 Ti, EEVEE ~1-3 s/frame). blender-skills repo in `tools/external/` (ignored).
  Scripts project work/scripts (archived `tools/recipes/audiocourse/shorts/`), level = -16 LUFS + peak limiter. Aly will record a NEW CTA for
  this course (Premiere CTA says "بريمير") -> add it to the end later. Review 1 (same day): Blender wins (04b), series numbered in
  COURSE order -> pilots are now 26 phone, 27 explosion (BoomScene idea scenes `src/course/shortScenes.tsx`), 29 noise (fast hook, word-size
  click boxes, mouse-follow zoom), 07 wave (= 04b, not remade); old pilots in output/shorts/archive/. Channel footer, Fluent label pictures.
  Next 3D: Blender at 1080x1920 full screen (sound_scenes.py default) — scenes must be RE-FRAMED for portrait (test: water edge, mic clipped),
  stone from far, complete mic/speaker.
  Reviews 2-4 (same day): only HIS voice (students cut), one continuous screen card (cin/cout), drag = view follows the mouse, NO two shorts
  with the same hook/content (check_overlap.py) -> 26+27 MERGED = `26_phone_explosion.mp4` (2:58, explosion heard), series = 31, noise = 28.
  07 v2 = full-screen Blender clips p_*.webm (sound_scenes.py portrait) + IdeaRows. Old versions in output/shorts/archive/. 
  2026-10-27 night (Aly 'كمل'): the rest of the series rendered = 29 shorts in output/shorts (all but 03/04 = film examples, held: Content ID)
  + .txt each. Data: project work/scripts series_data.py..series_data5.py + txt_series.py (archived tools/recipes/audiocourse/shorts/).
  Band title <= ~27 Arabic chars. No new 3D yet (theory = course anims + Fluent IdeaRows).
  2026-10-27 Aly: "اعمل 03 و 04 بمقاطع الأفلام زي الكورس" -> 03_film_music_comedy (1:44, Mickey + King of Comedy) and 04_sound_in_his_head
  (2:22, Wrestler hook + Raging Bull): films shown AND heard (raw pieces) + FilmTag cue (piece key `film`), series_data6.py.
  Review 2026-10-27 (big): "ال icons مش بتبقى كافية خالص" -> NO IdeaRows as explanation: series_data7.py replaces every icon-row piece with
  what he showed on screen (pinned `src` + zoom on what he names); 19-23 rebuilt in series_data8.py (sound examples HEARD as raw pieces,
  22 = his Single/Double drawing, 23 = camera vs mic + clap + SyncAnim); 12/13 pinned shotgun chart / event photo; 16 = Léon scene;
  27 frames him not the desk; 01 + camera example; labels/tags shrink to fit. 02 = Blender street scene (sound_scenes.py 'street',
  ~1600 frames, NOT rendered yet) + make_street_sfx.py. 07 v1 archived (07 = v2). OPEN: 05 (no useful info: drop?), 08/09 need real
  explaining animations. Almost every short must be RE-RENDERED (overnight, after his 'كمل'). Only 01 re-rendered (before the icon patch).
  08/09 = Blender explainers per sentence (series_data9.py, scenes hz_a-d / sr_a-d). Render started 12:05 after his 'كمل', STOPPED by Aly
  at 14:20 (PC off): done = p_street + hz_a-d + sr_a/b clips, raw 01 03 04 06 10-18 (not levelled). Old versions in output/shorts/archive/before_1027.
  2026-10-29 night ('كمل'): resume_1027.sh + fix_1029.sh -> ALL 31 shorts in output/shorts levelled -16 LUFS + .txt (05 kept, still
  waiting for his decision). Fixes: BlenderClip tag null out = NaN (sound3d.tsx), tags y 1190 (above captions), 08 first tag ends before the
  3D '3 Hz'. My own overlapping 08/09 renders kept in archive/before_1029_* (ask before deleting).
  Review 2026-10-29 (rest "حلوة اوي"): series_data10.py -> 01 = silence hook + whole sentences ("50% في الفيديو", "المهم الأوديو بقى"),
  19 = El Aar clip (FilmTag, no bars) + the no-music Istabraq video 40 s (gain 1), 171.8 s; 05 ARCHIVED (no useful info) -> 30 shorts,
  make_shorts: caption line ends with its piece. Aly: no renumbering -> NEW 05 `05_editing_and_sound.mp4` (series_data11.py, 2:19): the
  video he played at 7:54 "اللعبة مع المونتاج والصوت" heard as-is (511.7-629.8, crop below the Zoom bar) + tense-music clip as hook
  (636.6-649); out of course order on purpose. Series = 31 again. Intermediate renders in output/shorts/archive/before_1029_* (ask).
  2026-10-30 references (Aly: 'تديله ريفرينس'): FilmTag (above the card when bars are on) + description line: 05 = JR Alli
  'EGYPT- Like Never Before' (youtu.be/TvzWNwJ41_k, frame-matched); 19 = CINEMATOLOGY (العار talk) + Hazem El Seddiq (Stabraq video);
  exact videos for 19 and the 05 hook clip (hooded man) NOT found. Previous 05/19 in archive/before_1029_ref.
  All 31 txts regenerated with hashtags (make_txt.py) and checked with reels-publisher notes_for.
- 2026-10-27 show "انت بتشتغل ايه" رواد الأعمال EP01 `projects/انت بتشتغل ايه/2026-10-27 ep01 biz karim tamer` (guest Karim Tamer: Courzerve, Kiko's
  Snacks, FPL Champ; Meet recording 45:03, code `entabiz01`). Opening 0:17-2:04 (Aly's tiny self-view) = full board `biz_open` (Aly in an
  ON-AIR frame the whole time, Karim behind a curtain, Egypt->GUC map, 4 cinematic Blender clips `tools/blender/biz_scenes.py`, resume
  after EEVEE crashes with `render_resume.sh`); 28 `biz_free` boards + 117 cards; NO crop of tiles (Meet labels covered). Recipe docs/22.
  Opening reviewed 4x (2026-10-27/28; lessons in docs/22 "biz ep01 — Aly's opening reviews"): realistic v3 Blender (RWA studio
  replica inside a building -> city -> gold tower 'podcity', detailed store, chess board + gold queen, framed cards).
  2026-10-28 overnight: opening5 + stills of all 28 boards (4 overlap fixes) -> FULL `output/review_01.mp4` (45:03, 1.33 GB, not
  compressed) + `output/review_01.txt`; intro/outro frames + audio levels identical to the source. Waiting for Aly's review.
  E: was full (3 GB free): render chunks + mix in `D:/Temp/biz01_chunks` (render.sh CHUNKS/RTMP env) — ask before deleting.
  Aly's review of review_01 (31 notes, project work/review1_notes.md; lessons docs/22 "review of the FULL episode") -> `output/review_02.mp4`
  (+ .txt) made SMART: redo_parts.py diff -> only 20.2 of 45 min re-rendered + Edit layer 'fix' overlay (name tag "علي شُرُش", Meet
  speaking-dots patches) over the old chunks, compose_redo.py, sound re-mixed (levels = source). New items: planet / char (Karim
  Captain-Azouz style = his REAL head cut from the call with the headset on a cartoon body in black, approved after 6 tries) / cake / card;
  RTL titles; both speaker circles. Waiting for Aly's review. Temp: D:/Temp/biz01_chunks (review_01 chunks) + D:/Temp/biz_redo_review_02
  (parts, overlay PNGs) — ask before deleting. E: ~1.5 GB free. Audio-course public is parked again in `_parked_public/audio`
  (bundle was 3.5 GB with it) — move back before resume_1027.sh. No link for Karim's app (Aly: not needed).
- 2026-10-28 biz ep01 -> 5 meet-shorts `output/shorts/01..05` + .txt (Aly picked 3/5/7/18/1; end = input/e3.png + QR youtu.be/HCDZvW9lJtk;
  MeetShort masks = our name tags over Meet labels). Saved as **style 17 online-episode-3d** (the long episode) + **style 18 meet-shorts**.
  Episode .txt: chapters + titles 'ep3-entrepreneurs | <all-Arabic topic> | انت بتشتغل ايه؟'.
  2026-10-31: + short 06 Courzerve (real Courzerve work on top, MeetShort `work`). Aly: NO post number in enta shorts -> band
  'من الدقيقة m:ss في الحلقة' (YouTube copy has 231.2-269.2 cut = YT_CUT, length 44:25); all 6 re-rendered, old in output/shorts/archive_v2.
  2026-10-31 + short 06_courzerve (2:28): real Courzerve work (Behance campaign clips + posts) on top via MeetShort `work` (docs/22). Waiting for review.
- 2026-11-01 `projects/2026-11-01 reel-h livematchligo` (his 9:16 phone talk: Bayern–Dortmund 2-2 shown LIVE as Playmobil on MBC3, urgent, no notes)
  -> NEW composition `match-reel` (`src/match/`: face fills the frame + zoom, text behind him via whole-video matte, Vox-style paper cards
  with a net visual on every word, hook = 6 shots at once, real vs Playmobil same-moment splits, real 3D: 21-point skeleton, Playmobil body,
  Aly as a 3D Playmobil reporter with a voice-driven mouth; claim-safe clips = short, mirrored, smaller, muted, credited). v1 -> v2 -> v3
  (only changed parts re-rendered in parallel + spliced). APPROVED v3 ("ممتاز") -> **style 19 trend-reel-3d**. Recipe `docs/31-recipe-trend-reel-3d.md`,
  scripts `tools/recipes/livematch/`, assets `<project>/motion_public/livematch` (move back to public/projects/livematch to re-render).
- 2026-10-28 ASSETS LIVE IN THEIR PROJECT (Aly moves finished projects to his external disk, "انقلها لفولدراتها"): every project's
  public assets (old motion-library/_parked_public/* and public/projects/entabiz01) are now in `<project>/motion_public/<name>/`
  (projects already moved off the PC got a folder of the same name holding only motion_public, to merge with his copy). To re-render
  a project: move `motion_public/<name>` back to `motion-library/public/projects/<name>`. Audio course = `projects/2026-10-20 youtube
  audioproduction/motion_public/audio` (back to public/projects/audio before resume_1027.sh); biz ep01 = its motion_public/entabiz01
  (back to public/projects/entabiz01 before any review_03). biz ep01 3D scenes saved as .blend (textures packed) in `<project>/blender/`
  (`biz_scenes.py --save`; the per-frame animation is code, the .blend opens on frame 1). Temp files deleted after each job.
- 2026-11-06 `projects/2026-11-06 youtube sceneAnalysis ibrahimLabyad` (Ibrahim El Abyad sc 55/56, film analysis, no face) -> NEW composition
  `scene-analysis` (`src/scene/`): film RIGHT untouched, script LEFT (SOUND + PICTURE windows on the real V10 PDF pages, FILM ≠ SCRIPT chips),
  shot label = a drawing per term + full name under every abbreviation, under the film a TERMS panel (Arabic definitions) or a technique
  card + a 3D SET diorama (`set3d.tsx`: camera move, actors, lights, approx.), Premiere timeline (V1/A1/A2/A3, markers, lead-in spans).
  98 shots (the handed-over list of 88 missed 10 cuts). Review 1: camera moves re-measured on the BACKGROUND only (people masked,
  `bg_motion.py` + `onion.py` by eye), SFX from Demucs stems + AST labels. APPROVED review_02 ("thank you") -> **style 20 scene-analysis**.
  Recipe `docs/32-recipe-scene-analysis.md`, scripts `tools/recipes/ibrahimLabyad/`, assets `<project>/motion_public/ibrahim`
  (move back to public/projects/ibrahim to re-render). Still open from v1 list (rendered with my defaults): echo, unclear lines, shot 71.
- 2026-11-06 `projects/2026-11-06 youtube intro to film making course` (his film making intro course, recorded today from his 5-year-old files,
  1:22:57 1080p60, webcam corner) -> `output/film_making_course_full.mp4` (+ .txt, coverage Excel). v1 (in output/v1) had his intro sting +
  outro and no separators -> Aly: NO intro/outro (he meant our opening/ending pages), separators back, new teaser clips 4/5, icon cursor fix.
  v2 = teaser + Claude's coverage (Film Art 46 / UCLA 27 / Aberystwyth stages 56) + 6-part timestamps + 33 separators + course untouched +
  ending (missing topics, Premiere course, Ibrahim El Abyad video youtu.be/NWtPI7aiefw first). Only teaser/pages/seps/end rendered + one
  NVENC pass. Recipe docs/27 "FAST course", scripts `tools/recipes/filmcourse/`, evidence `research/shots/`. APPROVED v2 ("thank you", 2026-11-06). QC: concat drifts ~4 ms per piece (picture AND sound together,
  133 ms at the end) -> fine for timestamps. Temp deleted; assets in `<project>/motion_public/filmcourse` (back to public/projects/filmcourse to
  re-render). output/v1 (old full video) kept — ask before deleting. Thumbnail = Aly via GPT (prompt given).
- 2026-11-07 film course -> 20 SHORTS (`output/shorts/NN_slug.mp4` + .txt), Aly: each short standalone, posting order = most exciting first
  (01 power stairs, 02 chroma scarf, 03 camera angle Dahih vs Big Brother, 04-20 in fs_data2.py). His webcam square = round circle in its OWN strip
  top-right (stage prop top 545/h 760; "مش عايز overlap"). New scenes `src/course/filmShorts.tsx` + `filmShorts2.tsx` (AngleScene, PowerStairs,
  ToolsLadder, AngleVS, FocusScene, CutMeaning, MoveScene, TreeScene, Pipeline, LiteracyScene, AspectScene). Render bundle/temp on D:/Temp (E: ~6 GB free).
  Scripts `tools/recipes/filmcourse/shorts/`. v1 pilots in output/shorts/archive_v1. Rendered overnight after his 'كمل' — waiting for his review.
- 2026-11-20 NEW MODE `avatar` (Aly NOT on camera): his face/body = HeyGen avatar, his voice = ElevenLabs clone (Egyptian),
  B-roll = Higgsfield; MCP servers in `.mcp.json` (here + project root), OAuth via `/mcp`. Knowledge + rules + pipeline +
  studio options (Remotion / three.js / Blender) + HyperFrames note: `docs/33`. Test project `projects/2026-11-20 avatar avatarTest`
  (inputs prepared from `C:\_working pc\sample for ai`; steps in its `RUN.md`) — NOT generated yet (needs Aly's OAuth sign-in).
  new-project.bat option 6 = avatar. NOT committed yet (written from Cowork) -> commit + push at the start of the next session.
- 2026-11-20 avatar tests 01-04 done (photo avatar, black-shirt frame, real-footage lipsync, HeyGen voice clone) — results +
  Aly's review in docs/33 §7; recipe for mixed AI videos in docs/34. Next: Aly records a base take + HeyGen consent (digital twin),
  and decides on voice (own recording vs ElevenLabs PVC).
- 2026-11-20 RUN_v9 `projects/2026-11-20 avatar aiFullVideoCost` (YouTube 16:9 «عالم الـ AI كله», script v6 + narration_v1 ≈ 21:45,
  227-shot shotlist, sources_v5 + 30 marked evidence shots, alpha HUD layers, Blender blockouts jet/lab/bridge, rough_cut_v1 720p
  placeholders, cost_plan_v1 with 3 bundles). NO paid generation yet — waiting for Aly to pick a bundle (HeyGen 10 s test first).
  Draft styles 21-25 (not approved). Logos library brand/logos-tools/index.md.
- 2026-11-21 aiFullVideoCost rough cut v3 `output/rough_cut_v3.mp4` (21:05) after Aly's 22 notes on v2 (`review_rough_v2_notes.md`): NO cards/captions,
  one visual per SENTENCE (`work/scripts/plan_v3_data.py` -> plan_v3.md; on-screen content hand-written in plan_v3_content*.py, every item on its WORD),
  composition `ai-world-v3` (src/aiworld/V3.tsx). Studio = GENERATED S4g (Nefertari stars + Cairo mashrabiya); Aly's face: image models redraw him
  (rejected) -> HeyGen look from S4g inside his twin (22 shots) + RVM cut-out of his real avatar (11 shots); opening 0 real room -> 2 -> 1 with glitch.
  «نص» -> «كلام مكتوب» (2 sentences re-voiced). QA gates: blackdetect + freezedetect + lip-sync 0-5 ms; only changed scenes re-rendered + spliced.
  Temp videos listed in errors_log #26 (ask before deleting).
- 2026-11-22 aiFullVideoCost rough cut v4 `output/rough_cut_v4.mp4` (21:03) after Aly's 16 notes on v3 (`review_rough_v3_notes.md`): composition
  `ai-world-v4` (src/aiworld/V4.tsx) = the «انت بتشتغل ايه» kit (enta `Item`: taped photos, Fluent chips, paper text, logos, counters) entering on
  their WORD and fading out; only the bg moves; opening glitch = the show's EntaGlitch; captions = the SCRIPT on word times (not over the song).
  Timeline `make_timeline_v4.py` (Magnific sentence re-voiced, «عايز تبدأ…» removed, English names re-timed by Whisper), props `make_props_v4.py`
  + `plan_v4_content.py`: plan rows are avatar SHOT windows, not sentences -> an item moves to the scene where its word is said; a pause > 2.5 s
  starts a new item group; min hold 1.5 s; real PDF proof pages + Higgsfield page; browser pages scroll slowly (a still page = freeze).
  Render `work/scripts/render_v4.sh` (4 chunks on D:/Temp/aiw4_chunks), QA `qa_v4.py`.
- 2026-11-22 aiFullVideoCost rough cut v5 `output/rough_cut_v5.mp4` after Aly's 33 notes on v4 (`review_rough_v4_notes.md`, he stopped at 8:10:
  «صلحها في كله»). Composition `ai-world-v5` (src/aiworld/V5.tsx): ONE star background on video time, full-frame glitch + sfx, safe area
  (x 96–1824, y 110–925) + 20% smaller, breadcrumb «family › sub» + separator card per sub-category, EXPLAINING diagrams (Node = picture/
  looping clip/logo + label, Edge draws itself, live voice Wave from the voice envelope, green PriceBar + cash sfx, Scan = OCR/boxes, Typed).
  Content = `work/scripts/v5_specs.py` (each spec replaces [a,b] with one diagram board, items on their words) applied by `v5_apply.py`
  (trim/insert, fix_short ≥3 s, overlap resolver) inside `make_props_v5.py`; checks `check_overlap_v5.py`; audio `make_timeline_v5.py`
  (cuts snapped to silence + 10 ms fades), `make_sfx_v5.py` (sfx stem + mix); render `render_v5.sh` (D:/Temp/aiw5_chunks), QA `qa_v5.py`.
  Pending (needs /mcp auth or Aly): «3D» re-voices (5 sentences), text→video example, face circle in the HeyGen part, old HeyGen tests,
  «لغة السينما» link, magnific.com screenshot, the Genjutsu reel file.
- 2026-11-22 aiFullVideoCost rough cut v6 `output/rough_cut_v6.mp4` after Aly's 50 notes on v5 (`review_rough_v5_notes.md`, «نفذ كله»; status table at its end):
  composition `ai-world-v6` (src/aiworld/V6.tsx) = v5 + TreeMap separators (scene `SEP`, 1.6 s, whole-video tree, done ✓ dimmed, next lit) + SongBrand
  (his logo face top-right / name bottom-left, subscribe + platforms on the last line). New ORDER + 3 new narrations (N1 LLM/agent, N2 MCP, N3 skills) in
  `make_timeline_v6.py`; avatar sync in any order (skip = source second − clip start). Scenes: v5 specs moved to v6 time (`v6_specs.py` C()) + new
  scenes in v6 time `v6_new.py` (clamped inside their section); props `make_props_v6.py` (song = 42 unique shots); sfx `make_sfx_v6.py`; render
  `render_v6.sh` (bundle D:/Temp/bundle_aiw6, chunks D:/Temp/aiw6_chunks). PDF pictures extracted to work/pdf_imgs (motion, not page shots).
  Open: looks jungle + galabeya/Burj (HeyGen card waits for Aly), his Genjutsu FB reel file, Cowork screenshot.
- 2026-11-23 aiFullVideoCost rough cut v7 `output/rough_cut_v7.mp4` after Aly's 21 notes on v6 (`review_rough_v6_notes.md`, «نفذ»; he was upset: v5 notes
  marked ✓ but not in the video). Composition `ai-world-v7` (src/aiworld/V7.tsx). Specs stay in v6 time (`v7_new.py` patches + M67 = v6→v7 map through the
  SOURCE second); timeline `make_timeline_v7.py` (حربية whole, «ست» once = 2nd «ت» cut from the HeyGen file, first tree 4.43 s on HIS «This is the Aly Show»
  sting `genjutsu_intro_sting`, other separators 2.6 s + his transition_a, silent HOLDS after S009.2/.3/.5). Props `make_props_v7.py`: MAP6 runs merged
  (numbers on واحد…وستة), boards never start/stay blank, FACES layer = his lip-synced avatar 3.5 s inside the 34 avatar windows where it hides nothing
  (face time 44 s in v6 -> ~98 s), song = one shot per line (SONGPLAN, playbackRate if the line is longer), whole face logo + his calligraphy signature +
  our SubscribePress + handles. Audit sheets of v6 per v5 note: `work/audit_v6/`. RULE: still-check every note at its time before writing ✓.
  Aly reviewed v7 (2026-11-23): 50 notes in `review_rough_v7_notes.md` (not executed yet) -> next chat builds v8 from the handoff `RUN_v10.md`
  (pipeline, order decisions to ask, credit items needing /mcp, his new input recordings, 1920x1080, face = circle over boards, no code/PowerShell for beginners).
- 2026-11-23 aiFullVideoCost rough cut v8 (Aly «نفذ» on the 55 v7 notes): `output/rough_cut_v8.mp4` (1920x1080, handles burned) + `rough_cut_v8_clean.mp4`
  + `output/premiere_v8/` (XML: V1 clean video, V2 handles_layer.png, A1 voice / A2 song / A3 sfx). Composition `ai-world-v8` (+ `ai-world-v8-handles`).
  Pipeline v8: make_timeline_v8 (KEEP/EXACT hand-measured cuts, TAIL piece S009.2b, HOLD_AFTER incl. N1 6 s, order moves: Blender-by-code + «made with»
  -> MCP section, three.js clause cut, N2 without mcp.json, «ستة عيلات» spliced from the source) -> words_v8_files -> make_props_v8 (FACES = circles in a free
  spot via v5_boxes, full frame only over plain clips or window 12; SPLIT merge; tree children of «مواقع التوليد») -> make_sfx_v8 -> render_v8.sh -> qa_v8.
  Scenes: `v8_new.py` is GENERATED by `work/scripts/v8_parts/build_v8_new.py` (= v7_new + v8_patch_a in v6 time + v8_patch_b/c in v8 time) — edit the parts,
  then rebuild. Blender `aiworld_blockouts.py jetfly|jetsun` (EEVEE; give an ABSOLUTE out dir, a relative one lands on C:\). Pending paid items (kids voices,
  new twin lines, looks, Video Agent, v2v) listed at the end of review_rough_v7_notes.md.
- 2026-11-23 aiFullVideoCost rough cut v9 (Aly: «عايز الفيديو بالتعديلات», all v8 notes + every open v7 paid item): `output/rough_cut_v9.mp4` (24:23) + clean + `premiere_v9/`.
  Composition `ai-world-v9` (V9.tsx: handles bottom-LEFT, static song watermark, OPEN tree). Pipeline v9 = make_timeline_v9 (S003.3 re-voiced, new twin lines
  N25/N38/N43/N55a/b, OPEN gap before S003.1, separator length = kids shout + cheer) -> words_v9_files -> make_props_v9 (v9_new.py = all v8 specs moved by M89
  through the source + new boards; note 3 rule: a board never starts under a full-frame face; v9_resolve.py = GENERAL OVERLAP LAW) -> make_sfx_v9 (kids9_NN
  in motion-library/public/sfx) -> render_v9.sh -> qa_v9. Generated assets: assets/ai/heygen/v9 (jobs_v9.md has every id), assets/ai/elevenlabs/kids_v9,
  assets/ai/higgsfield/v9. Sheet `review_rough_v8_notes.md` (all ✓). Aly reviewed v9: 56 notes in `review_rough_v9_notes.md`.
- 2026-11-24 aiFullVideoCost rough cut v10 (Aly «متنساش اي حاجة بقى و نفذ يلا»): `output/rough_cut_v10.mp4` (25:33.8, ONE file, handles burned, no clean/Premiere).
  Composition `ai-world-v10` (V10.tsx: TreeMap by sep name, 5 static faint watermarks, Puppet, FaceRing centring, palette colour names in arrows).
  Pipeline v10 = make_timeline_v10 -> words_v10_files -> make_props_v10 (v10_new.py specs; HeyGen batch `assets/ai/heygen/v10/avatar_batch_v10.mp4`
  placed by SENTENCE IDS; blank-fill rule; filler wall pictures; Arabic «و»/RTL rule; v10_resolve + check_overlap_v10 = 0) -> make_sfx_v10 (kids10_NN groups)
  -> render_v10.sh -> qa_v10.py (black/freeze + lip gate on the final file) + qa_audio_v10.py (Whisper hear-check). Bill = make_bill_v10.py (account numbers).
  Sheet `review_rough_v9_notes.md` 56/56 ✓ with evidence. Chunks D:/Temp/aiw10_chunks kept (ask). Aly reviewed v10: 16 notes in `review_rough_v10_notes.md`.
- 2026-11-24 aiFullVideoCost rough cut v11 (Aly «دي تكون النسخة الاخيرة متغلطش و نفذ»): `output/rough_cut_v11.mp4` (27:24.7). Composition `ai-world-v11`
  (V11.tsx = V10 + Txt: English-only lines drawn LTR, centre watermark .012). New twin lines (HeyGen batch v11, 39 credits): N1b_a..i (libraries ->
  concepts -> the audiobook example -> «تعالوا نسمع النتيجة» -> result in an 11 s hold), N25c2 (understand/order/wait loop), N25e2, N37a..d (Playmobil script).
  Pipeline v11 = make_timeline_v11 -> words_v11_files -> whisper_words_v11 + words_real_v11 (REAL word times, logos snap to the heard name) ->
  make_props_v11 (v11_new.py = v10_new run in v11 time via AIW_TIMELINE + patches; lipfix_v11 = clip sound vs voice; one face at a time;
  v11_resolve = MEASURED pill sizes + grids as one block; check_overlap_v11 = 0) -> make_sfx_v11 -> redo_v11.py (reuse v10 frames only where the
  seconds are identical) -> render_v11.sh (pieces + frame-count check + concat filter) -> qa_v11.py / qa_audio_v11.py.
  «تجربة حقيقية» rebuilt (one idea per sentence, PDF pictures deduped work/pdf13/unique_v11.json).
  APPROVED v11 (Aly «دي تكون النسخة الاخيرة» + «save knowledge and the new style», 2026-11-24) -> **style 27 ai-world-explainer** (styles/27, recipe
  `docs/36-recipe-ai-world-explainer.md`, scripts `tools/recipes/aiworld/`). Deliverables: `output/rough_cut_v11.txt` (titles, description with
  chapters + sources, pinned comment), thumbnails `output/thumbnail_v11_hf_1.jpg` / `_2.jpg` (Higgsfield gpt_image_2_6 from the local draft `thumbnail_v11_A.jpg` + his real cut-out face — Aly prefers Higgsfield for thumbnails). Render parts deleted with his OK (2026-11-24).
- 2026-11-22 `projects/2026-11-22 reel-h garrett warren short video` (his 9:16 phone recording: Garrett Warren, Avatar stunt coordinator, Q&A at
  UTH Festival 2026, GEM, style 13) -> `output/garrett_warren_uth.mp4` (2:05) + .txt. NEW composition `uth-reel` (src/uth/UthReel.tsx): phone footage
  full frame + calm zoom, hook ("if your pre-vis is good, I'll hire you") + rewind + answer from "Hit me", EN captions from ElevenLabs Scribe (Aly asked;
  981 credits — the estimate said 54) fixed by ear (Jon Landau, rookery) + Egyptian Arabic line under each, tray of REAL stills (official Avatar
  featurette/trailer frames via yt_frames.py, Commons portraits CC BY 2.0) on every word, footer = channel face + name + YT/TikTok/IG @alyshorosh +
  FB aly.shorosh (Aly: no LinkedIn/Behance). Avoid "و" between two English words in Arabic text (rendered like "g"). Scripts tools/recipes/uthgarrett/.
  APPROVED v2 = **style 26 event-talk-reel** (styles/26, recipe docs/35). v2 `output/v2/` = English title + Arabic under it, footer face + handles on one line (no name image), .txt in English
  ("I attended … and recorded this moment myself"). Temp renders in work/tmp (raw*.mp4 + pieces) kept until Aly says delete.
- 2026-11-24 REACH METHOD: Aly's Homus course (`references/Homus/`, not in git — course material) studied in full -> skill
  `aly-reach-method` (funnel A/B/C + his split 55/35/10, formats + series, hook ladder + visual first frame, keep/one-up/new promise,
  22 techniques, score /50, shorts-from-long method, AI-video script order, optimization loop + `scripts/reach_batch.py`). Summary docs/38.
  Copies: Content Creator `.claude/skills/` + `claude-code-setup/skills/` + `claude-code-setup/aly-reach-method.zip` (claude.ai upload).
- 2026-11-25 aiFullVideoCost -> 14 VERTICAL SHORTS `output/shorts/NN_slug.mp4` + .txt (posting order, reach method: 8 A / 5 B / 1 C). Aly: no 16:9 frame
  inside 9:16 -> comp `ai-world-vshort` (VShort11.tsx) with boards RE-LAID OUT by `shorts_vprops.py` (vertical packer, picture matrix, big
  cards, short two-line bill cards, cards under his face in twin scenes, overlap 0); full-frame generated clips made 9:16: twin lines on HeyGen
  (new PORTRAIT look d16362fc… in his group, ~5 credits), jet/song/real-room shots = Higgsfield REFRAME 720p (5.25 credits/s, needs >= ~5 s
  clips, 24 fps output -> rate factor k), ids in assets/ai/*/jobs*.md. Scripts tools/recipes/aiworld/shorts/. Recipe in skill aly-reach-method
  references/shorts-from-long.md §7. Short 7 end card = thumbnail only: add the QR when the long video's link exists.
- 2026-11-27 aiFullVideoCost reels OUTRO CTA (skydive over Giza) APPROVED v4 ("تمام") = `output/cta_skydive_v4.mp4` (8.6 s, 1080x1920): Soul ID face
  (soul_id 3ded5063…, 11 real frames), thumbnail held, banner logo + YouTube icon, REAL aerial Giza photo in the keyframe (Commons, Raimond Spekking,
  CC BY-SA 4.0 -> credit line in every reel description that uses it), Grok Video 1.5 motion (Seedance = head-only, rejected), sync_so lip-sync
  (its audio is +0.13 s -> mux its own track), QR top-right (youtu.be/4HLjkQdDnDE) + footer + Follow + clean wind, cut after the last word.
  Notes sheet `assets/ai/cta_skydive/review_cta_notes.md` (27 notes ✓), jobs `v3/jobs_v3.md`, recipe `tools/recipes/aiworld/cta_skydive/`.
  Aly: never paste the thumbnail over the clip a second time. NEXT (another chat): his edits on the 14 reels, then append this CTA to them.
  Long video link known now -> short 07 end card can get the QR (VShort11 EndCard has optional `qr`; nothing re-rendered yet, Aly said wait).
- 2026-11-28 aiFullVideoCost WHOLE SONG as a vertical reel `output/shorts/song_full_vertical.mp4` (+ .txt; 3:10 song + 8 s end card): comp `ai-world-vsong`
  (src/aiworld/VSong11.tsx): every song shot full frame in 9:16 (14 reused from the shorts + 28 new Higgsfield reframes 720p = 771 credits,
  assets/ai/higgsfield/reframe_song, jobs.json/urls.json), lyrics = ONE WHOLE LINE at a time (Aly: not word by word), v11 song watermarks re-placed
  for 9:16, English words gold + an Arabic prefix («و»/«الـ»/«للـ»/«بالـ») glued to them in one no-wrap block (else «و» looks like «g»), end card =
  thumbnail + «مدة الفيديو: 27:24» + QR. Props `song_vreel_props.py`, render `render_vsong.sh` (tools/recipes/aiworld/shorts/). Notes `review_song_reel_notes.md`.
  Reviews (same day): title only the first 4 s; lyric line raised a little; my beat/float/tilt motion = «over» -> lyrics EXACTLY like the original v11 Lyr
  (whole line dim, each word rises + turns gold on its time). APPROVED ("thanks"). Older versions in output/shorts/archive_song_v1 + v2 (ask before deleting).
  Lessons in skill aly-video-motion «Whole SONG as a vertical reel» + memory aly-lyrics-whole-line.
- 2026-11-28/29 aiFullVideoCost SHORTS v2 → v3 (24 reels, CTA on all): round 1 = 31 notes (review_shorts_notes.md → output/shorts/v2), round 2 = 70 notes
  + 71–74 (review_shorts_v2_notes.md → output/shorts/v3). Comp `ai-world-vshort2` (VShort12.tsx): growing mind maps + camera walking down (short 04 LOVED),
  talking circle r150 the whole short or full-frame twin under a dark layer (face keep-out), silhouettes that light up, book page / typed prompt /
  phone reel / stamps with thud, captions & labels RTL-safe. Audio padded to the picture → CTA 0 ms. **Full recipe + every lesson: `docs/39-recipe-ai-shorts-v3.md`.** Saved as **style 28 ai-shorts-mindmap** (styles/28, sample = short 04).
  Face lesson: ONLY HeyGen's twin render looks natural (ElevenLabs Sync = mouth too fast; image avatars redraw his face; ElevenLabs has no video twin).
  His name «علي شُرُش»: ElevenLabs right but other timbre; HeyGen voice says «شورش» (IPA ignored for Arabic) — open. Open: CTA pick (cta_sync_test.mp4),
  re-render 03 (new HeyGen twin ready). 
- 2026-11-29 aiFullVideoCost shorts round 4 (sheet `review_shorts_v3_notes.md`, 10 notes ✓): 01 name «علي شُرُشْ» in HeyGen's own voice (whole sentence TTS +
  new twin, SOLVED — kit.json + docs/39 §9), 04 face hidden while silent + frame-exact face windows (flicker fix, also 05/06/24), 21 voice stem + no dim,
  22 real tool logos with sites. Old versions in output/shorts/v3/archive_before_1129. HeyGen 589 credits. Aly moved the project OFF the PC:
  its public assets are in `<project>/motion_public/aiworld` (move back to motion-library/public/projects/aiworld to re-render). Open: CTA pick, 03 render.
- 2026-11-29 NEW SHOW weekly news «النشرة الأسبوعية» (working name; Aly picks the name + gives the STYLE later — nothing rendered yet):
  last week's news in graphics/art/video/film/industry/AI/models/Higgsfield/CS/tech/digital/products/YouTubers, made with his AI twin,
  fast + light + a few jokes, quick intro, picture+sound transition between items, sources on screen + in the description.
  Show bible `docs/40-show-weekly-news.md`; news db `tools/news/news_db.py` (SQLite `projects/النشرة الأسبوعية/news.db`, text backup
  `data/weekly-news/news.json` in git): DUPLICATE skipped, UPDATE = new part only + «زي ما قلنا في حلقة N» with thumb + date + QR to the
  minute. Episodes via `projects/النشرة الأسبوعية/new-episode.bat` -> `<date> epNN/`. Platforms (Aly): full 16:9 on all four + vertical
  reels only for the very big news (1-2 per episode).
- 2026-11-29 «فاتك إيه؟» (weekly news show, docs/40): intro v13 + sting v12 APPROVED, outro + handles ticker + ad strip/studio ad screen built,
  show day = Saturday 7 PM Cairo (his audience data). News research = `tools/news/sweep.py` (every source in sources.json) + evidence.py +
  news.db. EP01 (15-28 Nov, 19 items) script ready: `projects/النشرة الأسبوعية/2026-11-29 ep01/script_v1.md` — production in the next chat.
- 2026-12-04 `projects/2026-10-20 youtube motionGraphics course` (MP3 only, 9:58:44; transcript by ChatGPT in `C:\_working pc\motion-course-transcript`) ->
  my analysis `تحليل_الكورس.md`: the file mixes 2021 live session 1 (0:00-2:24:13), 2021 solo re-record of session 2 (Zoom lost his voice,
  disk full cut at 4:25), NEW 2026 recordings (from 4:27:23; old session 5:18:40-5:55:15) and old trailer clips + new voice-over (9:42-end,
  ends mid-sentence). Plan v2 (Aly: «not bound by ChatGPT») = v3 (Aly: people need LONGER videos) 3 PARTS 3:45/3:21/2:52 cut at 3:45 + 7:06, 11 courses/schools compared (Egypt/Arab/abroad), expressions question, report `تحليل_الكورس.html` (scripts tools/recipes/motioncourse), coverage 83% Adobe exam /
  80% Domestika / 5 of 5 SoM Kickstart weeks, hook ladder per part. Waiting for Aly's pick + the video.
  2026-12-04 Aly: «فيديو فيه claude character بيتكلم + صوت eleven labs + رأيك + مقارنة أدق بجرافات» → TEASER (standalone, after his announcement video;
  a ~24 s cut of it goes inside the announcement) `output/claude_opinion_teaser_v1.mp4` (92 s, 16:9) + .txt. Comp `claude-opinion` (src/claude/ClaudeOpinion.tsx):
  Claude spark WITH A FACE on the left (mouth = voice RMS per frame), one data board per sentence on the right (hours bars, Adobe 83% / Domestika 80% rings,
  18x12 topic matrix, bee->flower, Graph Editor linear vs ease, prep-files 7 of 11, minutes per topic, layer explode, 2026 = 46%, honest gaps, 3 parts).
  Voice = ElevenLabs Sattar (Y65Dz2XsznJl6gZHkXPi) eleven_v4, 1166 credits (Flash = SAME price in the connector); account had 1,898 left (resets 28 Dec).
  Props `tools/recipes/motioncourse/claude_teaser_props.py`; word times = tools/transcribe.py on the voice. Correction: Aly's course = 14 full + 4 partial of 18 (score 16).
  Review v1 (6 notes, `review_claude_teaser_v1_notes.md`): not «the longest Arabic course» (free YouTube courses), old parts = 2019 + 2021, stamp «برشّحلك»,
  more numbers (stats board 56 topics / 16 fields / tools), topic-by-topic split = 22 videos (`تقسيم_الموضوعات.md`, tools/recipes/motioncourse/topic_split.py)
  -> v2 `output/claude_opinion_teaser_v2.mp4` (100.5 s): only 3 lines re-voiced (243 credits) and spliced in silences; props `warp` maps video time to board
  time (v1 voice time, 200+/300+ = new boards). Arabic text with English: «و» between English words -> «+», every Latin run isolated (mx()).
  2026-12-04 (v2 notes 7-10 + new asks): Mocha only mentioned / DUIK shown not used -> tools AE+PS+Ai; ONE long video only (no announcement cut).
  Split v2 = 25 videos with exact cut seconds + first words (topic_split.py -> `تقسيم_الموضوعات.md`); 56 topics = one sentence + one motion each
  (topics56.py -> `الـ56_موضوع.md`, 2,944 chars ≈ credits, ElevenLabs has 398 left -> waiting for Aly); comparison with Motion Camp Plus
  (Aly: well known in Egypt, strong graduates; evidence research/shots/mc_*.png) + 4 Udemy Arabic courses + Russian centre (weak source) in
  `مقارنة_الكورسات_المصرية.md`. Udemy blocks Playwright shots (bot check) -> screenshots by hand.
  Teaser v3 `output/claude_opinion_teaser_v3.mp4` (3:08) APPROVED («خلاص تمام», 2026-12-04) -> **style 30 claude-opinion**: one sentence (54 credits)
  then the 56 topics ONE BY ONE (Topics56.tsx: motion per topic + label + 25-video strip, 1.45 s each), each topic's ENGLISH NAME said by a
  FREE voice-generation library (Aly: «مكتبة لتوليد الاصوات مجانية… بديل لـ eleven labs», NOT recordings of people) = edge-tts Ava on its own
  track (`topic_voice.py`; «3D» read as French -> «Three D»; Whisper hear-check every name). Labels: no Arabic -> LTR, «/» inside Latin runs.
  Sheet `review_claude_teaser_v1_notes.md` 16/16 ✓; v1/v2 in output/archive_v1; `claude_opinion_teaser_v3_raw.mp4` (before loudnorm) kept (ask).
- 2026-12-04/05 motion course THUMBNAILS + txt for all 25 videos (`output/episodes/video_NN.jpg/.txt`, template = video 10 v7 left1: his selfie LEFT calm, Higgsfield draws text + logos + 25-diamond strip, NO frame around him; drafts `ep_drafts.py`, txt `make_ep_txt.py`, timestamps HTML `توقيتات_الفيديوهات.html`). CLOSING video (6:54, groups + Behance + quick 3D/tracking demo) -> `video_26_closing.jpg/.txt`: strip = 25 done diamonds + big ✓ keyframe (`closing_draft.py`); Aly: «مكس بين الاتنين» = his smile from version a + right side of b, done LOCALLY with `mix_thumbs.py` (no credits). Notes `review_thumb_notes.md` (28 rows ✓), job ids `assets/ai/higgsfield/thumb/jobs.md`. Done («thanks»).
- 2026-12-05 motion course -> 56 SHORTS (Aly: all of the plan incl. the 4 he unticked 02/05/06/12, «عايز ابداع… مش عايز Overlap… فيديو الكورس في frame فني»,
  made while he was out) in NEW style 32 keyframe-studio (DRAFT, waiting for his review): comp `mc-short` (src/mcshort/: kit = band + gold Safaa title, course
  window with neon frame / Ae bar + episode timecode / paper card + sketch outline / bezier handles / motion path, diamond-iris ARTBOARD with one drawn
  explainer per short in scenes1-3.tsx, bee on the mini timeline, pills, captions, 25-diamond strip, footer, end = thumbnail + QR). Pipeline
  tools/recipes/motioncourse/shorts (ep_offsets -> mc_plan -> make_mc -> mcpub.sh + bundle out/mcbundle -> render_mc -> make_mc_txt), recipe docs/41.
  Output `projects/2026-10-20 youtube motionGraphics course/output/shorts/NN_slug.mp4` + .txt: ALL 56 rendered (30–94 s, 72 min, −16 LUFS)
  Review 1 (2026-12-06, sheet `review_shorts_v1_notes.md`): course screen NEVER hidden (split: 16:9 frame top-left + artboard under it),
  hook B&W -> neon glitch -> «بدون hook احسن» = NO hook (make_mc NOHOOK, nohook.py); only the BEST 16 -> `output/shorts/أفضل الشورتس/` 01–16 (render_mc.py --best). Waiting for review.
  Review 2 (2026-12-06, B1–B29, «نفذ… كل فيديو قائم بذاته»): HAND scripts per short (`script_v2.py` PIECES2/TITLE2/PILLS2/LIST2, cut on whole
  sentences, every example to its result), 01 + 56 out (archive/أفضل الشورتس_v1_16), 16+17 merged, 46 = rotoscoping + 57 = Roto Brush alone, 53 = numbered
  plugin list with highlight (scene 53L), plain hooks only 28/32/36 -> `output/shorts/أفضل الشورتس/` 01–42 + .txt (course order). Sheet 28/29 ✓;
  B7 (square→circle = Morph ep15, also in Repeater?) asked. Waiting for review.
  Review 3 (2026-12-06/07, C1–C14, sheet `review_shorts_v2_notes.md`, «متجيش جمب اي ريل مقولتلكش»): zoom FOLLOWS THE MOUSE (`cursor_zoom.py`:
  OpenCV arrow tracking + hold-style boxes + click rings + gold halo; ZMODE cursor/still, FOCUS2 hand windows, KEEP2 viewport always in), no
  explainer over screen action (03), 12 still screen, 10 new title, 20/27 new hooks (HOOK2 list), 34 = Roto Brush application first + rotoscope
  talk (old 35 archived), 39 Animation Composer demo big (LISTEND2), NEW 42_stabilize (id 58). Old 36–42 renumbered 35–41 (content untouched).
  Captions: hook + body transcribed apart (one pass hallucinated). Old versions in output/shorts/archive/أفضل الشورتس_v2_قبل_مراجعة3/.
  APPROVED («thanks and save knowledge and style», 2026-12-07) -> **style 32 keyframe-studio** (styles/32, sample = reel 20, recipe docs/41 «Review 3»).
  Clips in public/projects/mcshorts (move to the project's motion_public when the job closes). Raw renders D:/Temp/mc_raw (ask before deleting).
- 2026-12-05 «فاتك إيه؟» EP02 published (youtu.be/0cpk5annqXw, `projects/النشرة الأسبوعية/2026-12-04 ep02/output/ep02_review_04.mp4`): review 1 = two spoken
  phrases cut WITHOUT a full render (`tools/recipes/fatek/cut_episode_ep02.py`), review 2 = a NEW spoken line inside the Nosohy item (HeyGen TTS + ~4-credit
  render of only that line, spliced at a 0.2 s multiple, `replace_item_ep02.py` renders only that item) + thumbnail v2 (Nosohy + Claude logo «?»).
  2 reels `output/reels/` (Nosohy with a side paper note 😉, colour of the year) APPROVED -> **style 31 weekly-news-reel** (comp `fatek-reel`, notes[]).
  Recipe docs/40 «EP02 REVIEW 1/2» + «EP02 REELS». news.db: ep02 published with item start seconds. Old episode versions + D:/Temp/nos_dl kept (ask).
- 2026-12-07/08 Ramadan 2027 series started: plans v1 + v2, parts list, build CATALOG PDF (42 pages; before selling it needs real builds photographed + sourced word origins) and an
  EXPLAINER VIDEO `knowledge/video/output/computer_from_scratch_explainer_v1.mp4` (9:37, comp `cfs-explainer`, docs/42; Aly has not reviewed it). The scripts and everything after = 6e above.
- 2026-12-17/18 `projects/2026-12-17 reel-h mylifemesseges` (his 9:16 talk about his private project «My life in messages», nothing cut, 4:52) ->
  `output/mylife_full_v4.mp4` (+ .txt) after 4 versions / 62 notes (`review_notes.md`, all ✓). NEW look `src/story/` (comp `mylife`): drawn scenes
  opening out of circles / bubbles / pixel squares in his shot, stippled spray shading + grain, his drawn character traced from landmarks,
  Kreel captions, side notes, real PDF page beside its motion, Suno bed + Mekky song + sfx, end card «تابعني». Covers drawn in the same look
  (`mylife-thumb` a = chosen, `mylife-thumb-w` YouTube); Higgsfield cover with his real face rejected. Count = 1.7M messages (700k filtered).
  APPROVED -> **style 33 drawn-story-reel** (styles/33, recipe `docs/44-recipe-drawn-story-reel.md`, scripts `tools/recipes/mylife/`, sound `brand/story/`).
  Render parts D:/Temp/ml_chunks_v1/_v2/_v3 + ml_chunks (v4) kept (ask before deleting). His project folder `E:/root/output/_claude/Aly/My life in messages` = READ ONLY.

- 2026-12-19 SOUND LIBRARY from Suno (Aly: spend the last Suno credits on a stored sfx library + unique reel music, Pro plan ended 2026-12-20):
  `brand/sound-library/` = 11 music tracks M01–M11 (full wav + 30/60 s reel cuts + instrument stems mp3, `music/music.json`) and sfx
  categories (typing, rain/thunder, rain street, applause, laughter, stadium crowd + stadium drums, night countryside, whoosh, paper, footsteps, ocean, kids,
  trailer hits + short fx cut from the music FX stems): loops + one-shots + AudioSet labels. Aly's page `المكتبة.html`, data `index.json`.
  Tools `tools/sound_library.py` (hits/beds/peaks/label/index) + `tools/recipes/soundlib/build_music.py`; recipe docs/45; Suno lessons +
  every id in `suno_jobs.md` / `suno_picks.json`. Limit was 23 DOWNLOAD credits (all used); 1,327 song credits could not be saved.

- 2026-12-22 GAME «من صفر لـ AI» / From Zero to AI (from the Ramadan series; general name «من الصفر», one world per subject): v2 DONE = all 34 of Aly's notes
  («نفذ و بلاش اعلانات دلوقتي»): 163 levels in 6 fields (electricity, electronics, chemistry, maths, coding, AI) on one 3D map, every level open from its field sheet,
  11 quick games (question cards for up to 10 names, 2048 squares, draw + the real network reads it…), daily challenge, 8 languages (eg ar en es pt id hi tr), no ads.
  `projects/2026-12-22 game men elSefr/` (NOT in git) -> a new chat reads `اقرأني_للشات_الجديد.md` there FIRST (files, language build, bot tests, how to update the link, what is open);
  his notes + evidence `review_v1_notes.md`. Private link (only he opens it) = claude.ai artifact slug 7616cbc1-a12b-4e06-a5a5-23ff236a6ee6.
  Open: his test on a real phone; native readers for es/pt/id/hi/tr before a public release; friends ranking online + public link need accounts he opens; ads and Play Store later.
  8 of the 30 Ramadan scripts mention the game -> it needs a PUBLIC link before they go out. ⚠ IDM on his PC steals every .mp3 request -> music ships as base64 json.

- 2026-12-27 LAYERS INSIDE HIS PREMIERE PROJECT (Aly: no more importing new timelines): `tools/premiere_layers.py` writes a COPY of his last saved .prproj (Premiere 2020)
  with a new top video track + a new bottom sound track, each sound linked to its motion clip; his own tracks and markers stay identical, his file is never written.
  Trial on Ramadan ep1 opened in his Premiere. Transparent clips = PNG .mov or ProRes 4444 .mov (Animation .mov = black in Premiere 2020).
  He wants it INSTEAD of full-episode review renders; steps, formats and what is still untested: `docs/47-recipe-premiere-layers.md`.
  Trial 3 APPROVED as a way of working («save knowledge»): colour adjustment layer (his teal reference, skin protected: `tools/reference_look.py`), a card beside him and a gear BEHIND him
  (`tools/body_on_timeline.py`). From now ASK every job which way (docs/14). Still untried: After Effects by `.jsx`, a second round on a file Premiere saved.
- 2026-12-27 (night) RAMADAN EP1 STYLES: TEN examples on his real shots (intro, camera leaves the room, definitions, correction card, 3D things in his room, separator, drawn story, 3D gear, notebook question, outro) = film + PDF in
  `input/ep1/assets/style_tests/` and as layers in the ONE montage file `input/ep1/ep1 montage.prproj`. He sends his EDITS on them in a NEW chat (2026-12-27): first answer «جاهز، ابعت التعديلات», every note into `knowledge/montage_notes.md` (S1, S2 …), then `montage/redo.sh r-vox …` remakes only those + film + Premiere file (~1.5 min each). NO other marker before he settles the style. His rules, table and references: `knowledge/montage_styles.md`. Footage colour CHOSEN
  (`colour_series.cube` + `depth.png`, docs/47 Colour). Code `motion-library/src/ram/`, `tools/recipes/ramadanComputer/montage/`, `tools/blender/ram_scenes.py`, `tools/after-effects/`. Every Behance link = study its VIDEO, not the pictures.
- 2026-12-28 RAMADAN EP1 MONTAGE BUILT IN ONE FILE `input/ep1/ep1 montage.prproj` (his notes S0–S110 in `knowledge/montage_notes.md`): intro with real speakers printed in two inks (their own voices), 7 separators, every one of his 77 markers, Claude's ideas on their own track (`idea_*`), outro of six screens.
  Gaps opened like Track Select Forward (`montage/ripple.py`, proved frame by frame), layers by `montage/build_ep1.py` from `plan_ep1.py`; every sound from our own library (`sounds_ep1.py`, `sound_intro.py`; 110 foley + 14 ElevenLabs sounds added). Scenes `motion-library/src/ram/` + `tools/blender/ep1_scenes.py`. Recipe `docs/47` «A whole episode in one file».
  One scene changed: edit it → render that clip → its sound → `build_ep1.py`. Picture sheet for him: `review_sheet.py`. ROUND 2 (S112–S143, «نفذ كله بقى») DONE 2026-12-28 evening: `ep1 montage NEW.prproj`, made by editing HIS saved file in place (`montage/edit_ep1.py` + `round2.py`, new clips in `montage_media/r2`; he had cut and moved things himself).
  New: his own iron-rod drawing in 3D (`rods2`), card after card draws the loom's tree, Egyptian loom, crank machine 3 × 5, table of the script twice, small line of machines + punched card journey + flag film beside him, no buzz in any sound (−3 dB). APPROVED 2026-12-28 («تحفا عاش شكرا») -> **style 34 printed-studio-explainer** (styles/34, look `docs/48-recipe-printed-studio-style.md`, export settings + sound check in docs/47 «Export»). Exported (v2, 5.6 GB) and uploaded by him the same evening; thumbnail with Higgsfield in the show's look; whole episode + temp moved to F: (`docs/49`), transcript and shared montage files stay in `knowledge/`. RULES of this round: memory aly-ramadan-montage-rules.
