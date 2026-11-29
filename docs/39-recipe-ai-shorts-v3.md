# 39 — Recipe: vertical shorts from an AI long video, with his talking twin (aiFullVideoCost shorts v2 → v3, 2026-11-28/29)

Job: `projects/2026-11-20 avatar aiFullVideoCost` — 24 vertical reels cut from the 27-min «عالم الـ AI كله» (style 27).
Aly reviewed in 3 rounds. Round 1 = 31 notes (`review_shorts_notes.md` → shorts v2). Round 2 = 70 notes (`review_shorts_v2_notes.md` → shorts v3).
Round 3 = notes 71–74 on v3 (same sheet, end). Output: `output/shorts/v3/NN_slug.mp4` + `.txt`. v2 kept in `output/shorts/v2/`.
Scripts: project `work/scripts/` (archived in `tools/recipes/aiworld/shorts2/`). Composition `ai-world-vshort2` (`motion-library/src/aiworld/VShort12.tsx`).

## 1. How Aly reviews (process — do exactly this)
- «هقولك تعديلاتي، احفظها في فايل، ولما أقولك نفذ نفذهم كلهم». Record each note in the sheet AS HE SAYS IT (his words in «»), plus what it means.
  Save his screenshots to `review_shorts_refs/vN_sNN_*`. Execute NOTHING until «نفذ».
- While executing he sends more notes → add them as new numbered rows (66, 67…) and do them in the same run.
- A row gets ✓ only after checking it on a frame / the sound of the FINAL file. Sheet ends with an «التنفيذ» + «للشات الجاي» section.
- Per-short words: «فيديو N» = short N. If the words he quotes belong to another short, write the row on the right short and say so.
- «متعيدش حاجة» = don't regenerate anything paid; «ريل 1 بس دلوقتي» = render ONLY that one.

## 2. Look rules he set (general — apply to every short)
- **Little text** («مش عايزين text كتير، دي قاعدة عامة») and **show better than text**: icons / drawings / real pictures with a SMALL label under them.
- **ONE mind map that grows** and stays; the camera walks DOWN a tall canvas (`cam` [[t, y]]). LOVED = short 04 (book → him in a plane window
  → folder → Claude Code → OCR/TTS → chapters). Nothing pops in and out at random.
- Numbers and titles small; a step counter = ONE row of small numbers, CENTRED on screen (note 68).
- Full-frame twin under a dark layer (dim .5) = loved (short 12). Then used for 19–23. NOTHING may sit on his face: keep-out box
  `BGFACE_BOX = (370, 360, 710, 800)` in the overlap check. Layout zones then: bottom band y 820–1460 full width + side columns x<370 / x>710.
- The talking circle never pops in/out; it stays the whole short. Size/framing he approved:
  r = 150 at (890, 210). Portrait twin: zoom 1.75, fy .315. 16:9 batch footage (v11 twin windows): bz 1.95, fy .505.
  «وشي في النص»: face centred, shoulders visible. The v11 batch footage has NO hands in frame (can't show «لحد إيدي»).
- Links/arrows are drawn UNDER the boxes (render links first) and start under the hub.
- Silhouettes: a set of parts shown dark from the start, each lights up with its label on its word (07 «الطيارة = 6 قطع», 11 loop) + the dashed jet outline.
- Real pictures of HIM where he talks about himself (PaySky = software tester, lecture photo); real style covers at their real shape (never a squeezed strip).
- A real 5 s reel inside a phone frame (09 step 11), a typed prompt box (09 step 8), a book page with the line being read marked (04), grey list lines (05).
- Red stamp + stamp thud sfx (`sfx/stamp.wav`, added automatically for every stamp). Arabic stamp = 2 lines in Cairo («ده كله AI» / «صوت وصورة»), nowrap.
- Full tree of the long video when the kids shout a separator (20).
- Thumbnail of the long video WITH its length «27:24» on the side the whole short (24).
- A YouTube QR only together with that video's thumbnail. Two videos named = two thumbs + two QRs (16: Genjutsu + the short film PJTcdeSiDUI).
- CTA = `output/cta_skydive_v4.mp4` appended to EVERY reel; no old «full video» end card before it.

## 3. Arabic / English text (recurring mistake — «دي غلطة متكررة»)
- Every container that holds Arabic gets `direction: rtl` + `unicode-bidi: isolate` (labels too, even when they START with an English word:
  «look جوه الستوديو نفسه»).
- Captions: English runs stay ONE left-to-right run even with Arabic punctuation at the end («Adobe Firefly،») or a lone «و» before the
  English word («وDeepSeek V4.1» — the «و» is dropped on screen, it reads like «g»). Prefix + English («بـHeyGen») = one glued word.
- Transcript mistakes: fix the caption words to the spoken order (21: «After … Effects»), drop doubled words.
- Still-check EVERY mixed text before rendering.

## 4. Audio rules
- Cut pieces on the voice waveform (energy gaps), never mid-word. Watch pieces that TOUCH (707.45–713.40 then 713.42): `Short.t()` must
  look for the exact piece first (fixed) — otherwise the camera moved 20 s early in 11.
- A short can start with the voice stem only (`(a, b, 'voice')`) to drop an sfx/glitch from the mix (01, 12).
- Pauses: cut the one he names, keep the others (16). Kids separator shouts: keep only what he asks (10 = «مواقع التوليد» removed completely).
- **CTA lip sync**: the short's audio must be EXACTLY the picture length (pad/trim to frames/25) before concatenating the CTA — in v2 the
  audio was 46–66 ms short and the CTA voice came early. `qa_shorts3.py` checks every file (diff 0 ms, CTA sound vs its own track 0 ms).
  Aly still hears the CTA voice early inside the CTA file itself → test file `review_shorts_refs/cta_sync_test.mp4` (+0.1/0.2/0.3 s), waiting for his pick.
- Chorus of 6 voices on the 6 looks = rejected («الصوت عادي مش كذا صوت»).

## 5. His talking face — what works (most important lesson)
- **HeyGen digital twin render** (his trained twin, portrait look d16362fc…, Avatar 6 Turbo, ref twin c7e371d6…, motion less, 9:16 1080p,
  audio = the v11 VOICE stem cut on the short's pieces) = natural mouth, 0 ms. ≈ 0.36 credit per second. Plan resets on the 20th.
  Aly: «حركة البوق في 4 حلوة» (04 = HeyGen footage).
- **ElevenLabs Sync 2 Pro / Sync 3 on the HeyGen twin clip** = «بوقي بيتحرك بسرعة كتير مش طبيعي» → never for him.
- **Image-based avatars** (ElevenLabs HeyGen Avatar 6/Turbo from one still, OmniHuman, Aurora) = the face is redrawn
  («ملامح وشي بتلمع ومختلفة، عرض كتفي مختلف، الخلفية مبكسلة»). ElevenLabs «Avatars» are built from images/prompt only — no video-trained twin
  (checked 2026-11-28). His ranking of the ElevenLabs tests: 1 heygen-avatar6 (Pro, ~630 credits/s), 2 creatify-aurora-2, 3 omnihuman-v1.5, 4 veed-lipsync-v2.
- Higgsfield has no HeyGen twin either (Soul ID = from photos; sync_so = mouth only).
- **So:** count HeyGen credits BEFORE the job; if short, tell Aly the gap (top up / wait for the reset / reuse v11 twin footage) — don't fill it with
  lip-sync models. Always say which tool made each face. Uploads for ElevenLabs = HeyGen assets (public URL) → `creative_attach_reference_file`.
- Checks: `av_offset.py gen.mp4 voice.mp3` (sound of the generated clip vs our voice, must be 0 ms). `lip_lag.py` (mouth vs sound) was NOT reliable.

## 6. His name (SOLVED 2026-11-29: HeyGen TTS «علي شُرُشْ» with sukun, whole sentence + new twin — see brand/avatar-studio/kit.json)
- «علي شُرُش»: short damma on ش and ر (Shorosh, not «شوروش»). His recording: `input/alyshorosh.mp4`.
- ElevenLabs «Aly Shorosh - Hakayetna» (eXI6Aav1MNPeoXcPWDTH, eleven_v4) says it right with the text «علي شُرُش» — but its timbre differs from
  the HeyGen voice of the video → Aly wants it in HeyGen's voice.
- HeyGen voice 68fd7b29… says «شورش»; IPA `<pron>` tags seem ignored for Arabic. Not solved yet (HeyGen credits 0).
- NEVER time-stretch the name: sped up it sounds «شورش» again → slow the picture instead (01 v3: twin slowed in 2 windows).

## 7. Pipeline (commands, from the project `work/`)
1. Specs: `scripts/shorts2_props.py` (01–02 + build) + `shorts2_specs_a.py` (03–07), `_b.py` (08–13), `_c.py` (15–24); helpers `shorts2_lib.py`
   (Short pieces with optional source, word lookup, item makers, overlap/safe/face check, `twin_face`, `batch_face(fill=still)`).
   `python -X utf8 scripts/shorts2_props.py [N…]` → `shorts2/props_NN.json` + `vprops_NN.json`, prints problems (must be 0).
2. Bundle once: `npx remotion bundle --out-dir D:/Temp/bundle_s3b` (E: is full — temp/bundle on D:). After adding a public file, copy it into
   the bundle's `public/` too. A TSX change = re-bundle (and re-render everything it touches).
3. Render: `sh scripts/render_shorts3.sh N…` → audio (`shorts3_audio.py`: mix/voice/file pieces + sfx + loudnorm, padded to the picture) +
   picture (comp `ai-world-vshort2`) + CTA → `output/shorts/v3/NN_slug.mp4`. 14 = the song file + CTA only.
4. QA: `python -X utf8 scripts/qa_shorts3.py` (lengths + CTA). Frames: ffmpeg select sheets per note; sound at every cut: faster-whisper
   (CPU int8; CUDA dll missing) on the final file.
5. `.txt` beside every video (copied from v2; edit lines that changed).

## 8. Costs of this job
HeyGen: 124 → 0 (v2 twins 01/08/11/12, v3 twins 19–23 + 02 line + 03). ElevenLabs: ~163k of 174k (Sync tests/twins, 6 looks, face tests, name TTS).

## 9. Open (next chat)
CTA pick (1/2/3) → apply to all 24 · re-render 03 with the new HeyGen twin · his name in HeyGen's own voice · delete D:/Temp/bundle_s3b, s3, n01 when done.
