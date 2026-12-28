# 47 — Motion as layers inside his Premiere project (no full render, no XML import)

Aly 2026-12-27: he wants this INSTEAD of rendering the whole video for review: he opens his own timeline, sees each motion on its second,
moves / trims / deletes it himself, and only the wrong clip is made again. Tool: `tools/premiere_layers.py` (read its docstring).

Aly approved the idea after trial 3 (2026-12-27, «save knowledge»). It is one of TWO ways: ask him at the start of every job which one (`docs/14`, first section).
Ramadan series = always this way: start with the skill `ramadan-computer` (order of work, gates, mistakes of episode 1), `new_episode.py N`, and `RAM_EP=N` in front of every tool (`montage/ep.py`). Episode 1 itself is on his hard disk (`docs/49`): paths `input/ep1/…` below are there now.

## Steps
0. Style first: he names the style, and a mood board comes before any motion (he says how he wants it). Claude's proposal: stills on his REAL frames, he picks, one marker made completely and opened in Premiere, then the rest.
1. He finishes the cut and saves. Read his LAST `.prproj` (gzip XML): cuts, and every marker = name + comment (`DVAMarker` json, ticks / 254016000000 = seconds).
2. Make each motion as its own clip. Stills to check, never the whole episode.
3. When all clips are ready: ask him to save, then `build(src, dst, sequence, layers)` writes a NEW project file with a top video track and a bottom sound track.
   He goes on working in the new file; anything he edits in the old one after that save is not in it.
4. Print the tool's checks: his tracks identical, markers identical, no broken references, his files' sha256 unchanged.

## Where things go in the picture (Aly 2026-12-27: «مش عليا… ولو حاجة عايزنها تظهر ورايا»)
Not from the sound only. `tools/body_on_timeline.py <prproj> <recording> <f0> <f1> out.npz` gives his body mask for each timeline frame (80 frames = 21 s of work, so about a minute for a 4 s item: only for the seconds that need it, never the whole episode).
- Beside him: put the card where `touch()` = 0 over the WHOLE stretch, not on one frame.
- Behind him: cut his body out of the clip's alpha with `behind()`. Such a clip belongs to its exact second: moving it in Premiere shows the hole in the wrong place, so make it again.
- Holds while his V1 clips have no zoom / crop / speed (true in ep1). Look at a still composite of clip + his picture before adding the layer.

## Colour (Aly: «adjustment layer فوق الفيديوهات بس تحت الموشن… تراعي ال skin tones اوي»)
- Layer type `adjust` in `tools/premiere_layers.py` = one adjustment layer with Lumetri + a `.cube` look: track 0 (lowest new track), motion from track 1 up. Its eye icon switches the colour off.
- **Ramadan series colour, chosen by him 2026-12-27** (first «دي احسن», then «بين الاتنين دول»): `montage/natural.py` look «deeper» → `montage/skin_hold.py deeper.cube series.cube .5` (room keeps the whole
  strength, skin goes half-way back to the hue the phone recorded) + `depth.png` (soft dark corners) as a `still` layer above it. File: `input/ep1/montage_media/colour_series.cube`. No cut-out, no relight, no strong teal: tried, rejected.
- **His phone writes HLG / BT.2020.** Premiere 2020 turns those wide colours into Rec.709 (gamma 2.2) BEFORE the look and blends the depth picture in linear light, so a preview that reads the file as plain Rec.709 looks PALER than Premiere
  (mean error 5.8 of 255). `montage/shot.py` does it like Premiere (error 1.0): use it for every still, preview or scene that holds his picture, or the colour jumps where such a scene begins. New phone or new settings = measure again:
  one frame from Premiere's program monitor against the same frame from `shot.py`.
- Show him two versions on HIS OWN frames side by side; he answers in one word. Numbers and names of looks mean nothing to him.
- `tools/reference_look.py out.cube` = the first teal-green trial (not used in the series). The curves in it are set by hand for that picture and this room: new reference or new room = new numbers.
- Skin: split by redness (Lab a), it keeps its own hue. Measured on the 10 of 12 checked shots of ep1 where his face was found: hue moved 1 degree or less, 1–4 % of face pixels lean green.
- Curves must be smooth: the first look drew wavy contours on the bright wall (seen in Premiere). Judge a look on Premiere's own picture, also on the wall.
- Lumetri reads a custom look only when the project holds the full path twice (params 28 and 29, with and without `.cube`) and Look index 1. The tool does it.

## After Effects (works, 2026-12-27)
- When he wants to edit the animation itself (text, colours, timing): Claude writes a `.jsx`, After Effects 2020 runs it and builds the `.aep`. First one = `tools/after-effects/correction_card.jsx` → `input/ep1/assets/templates/correction_card.aep`
  (texts and colours on one control layer). Everything else = coded motion (Remotion / Python / Blender).
- Running it: the script must lie in a SHORT path without spaces and start with a UTF-8 BOM, else exit 1 or broken Arabic; the output folder comes from `RAM_AE_OUT`:
  `(printf '\xEF\xBB\xBF'; cat tools/after-effects/correction_card.jsx) > G:/Temp/ram/ae/card.jsx; timeout 100 ".../Adobe After Effects 2020/Support Files/AfterFX.exe" -noui -r 'G:\Temp\ram\ae\card.jsx'`
- `.mogrt` export from a script answers `true` but writes no file: he exports it by hand (Essential Graphics) if he wants it in Premiere.

## Formats (Premiere 2020 on his PC)
- Transparent motion: PNG in `.mov` (`-c:v png -pix_fmt rgba`), about 10 MB for 2.5 s of text; or ProRes 4444 `.mov` (about 27 MB).
- NEVER Animation (qtrle) from ffmpeg: Premiere fails on every frame that is not a full frame = black + hundreds of "Error retrieving frame".
- Full-screen motion without transparency: ProRes 422 `.mov` (`prores_ks -profile:v 2`, bt709 tags): opened in his Premiere, colours equal to the source within 2 of 255. Sound: 48 kHz stereo 24-bit wav, linked to its motion.
- Layer type `still` (`{'still': png, 'v': {'w','h'}, 'frames': n}`) = one picture held as long as you want (depth.png over the whole episode): works.
- Media stays in the episode's folder (`input/epN/assets/`), the project points to it: moving the folder breaks the links.

## State
- Trial 1 `input/ep1/claude_test/ep1 TEST layers.prproj` opened in his Premiere: layers on V3 / A3, transparent, picture + sound selected together. It holds the bad Animation clip on purpose.
- Trial 2 `ep1 TEST 2.prproj`: PNG clips only, starting on 3 of his markers (00:06:32, 17:07:37, 33:54:07). Seen in Premiere: plays, no error icon.
- Trial 3 `ep1 TEST 3.prproj`: V3 colour layer over the whole episode, V4 gear behind him, V5 card beside him (20:31–20:35), sounds on A3 / A4. Seen in Premiere: colour on his picture only, motion not tinted, all media loaded.
- Not tried: a second round of layers on a file that Premiere itself saved; replacing one clip with a corrected one; hearing the sound (only Aly can); playback speed with the colour layer on.
- He has not said yet: is the trial colour right, lighter or brighter? Settle it with the mood board.
- His real project (`ep1 edited.prproj`) holds none of the trials: they live only in `claude_test/`. Start from his LAST save, never from a TEST file.
- The real ep1 montage runs in ANOTHER chat; he gives the motion style there. Brief = the 77 markers + `input/ep1/instrustions.txt`.
- 2026-12-27 `input/ep1/ep1 montage.prproj` = the ONE montage file of ep1 (his words: no other copies until a style is settled), written by `tools/recipes/ramadanComputer/montage/bench.py` from his last save: colour + depth over the whole
  episode, ten style examples on their real seconds, intro / separator / outro after the end. A new version of one example = `montage/redo.sh <example …>` (scene → clip → sound → preview → review film → new project file; tested 2026-12-27, 2 examples in 3 min). It needs `input/ep1/montage_work/` and `motion-library/public_ram/`. While Premiere has the file open: close the project there first.

## Body cut out of a fast shot
`montage/timeline.py` (his cuts + markers as json) → `tools/body_on_timeline.py` (mask) → `montage/cut_out.py` (his shot as frames + him alone) → `montage/empty_room.py` (the room without him) → `montage/clean_cut.py` ALWAYS after it: the mask takes pieces of the frame / screen behind a fast hand; it removes only what equals the empty room and opens to the outside, his head box is never touched.

## A whole episode in one file (ep1, 2026-12-28)
- `montage/plan_ep1.py` = the table of clips in HIS seconds. `montage/ripple.py` opens gaps like Track Select Forward (all tracks + markers move right, a clip under the point is split, linked halves stay linked) and `prove()` shows that every frame of his is still there.
  Split points must fall in silence: print the level of his voice ±0.4 s around each one first.
- `premiere_layers.build` also takes a sound alone (`{'track','at','sound','a'}`): intro voices, Chahine, music = own tracks, so he can turn one down without touching the rest.
- Full-screen transparent ProRes 4444 from Remotion is huge (25 s = 2.3 GB because of the grain): re-encode with `prores_ks -profile:v 4 -q:v 13 -alpha_bits 16` = much smaller, no visible difference (mean 1.2 of 255). **NEVER `-alpha_bits 8`** (used on 32 ep1 clips): Premiere 2020 showed them clean while playing, but the export with «Render at Maximum Depth» had black striped blocks from the left edge to the drawing in 21 of the 32, and in 0 of the 45 clips with 16-bit transparency. Clips that are mostly empty stay as they are.
- Rendering: three workers of `rq.sh` with CONC 5 each = about 15 frames per second in total for 40,000 frames. Bundle once with the public folder LINKED (junction): `render.mjs bundle` takes the link off before it cleans, never the real files. Every render batch gets its own copy of the bundle,
  so scenes can be edited while it runs.
- A long job dies when the PC goes off (it did at 02:26): every step must skip what is already done.

## Famous people cut out and printed (intro)
- `montage/people.py`: RVM matte of a real film → two inks + dots + paper edge, 30 fps, lips in sync. White clothes make the face too dark: lower the gamma for that person. A film that cuts the person at its edge: put that edge on the edge of the screen.
- Only scientists or people of the work itself; a new speaker is shown to Aly before it goes in. BBC lecture films get claimed (Feynman's Messenger lectures were removed from YouTube): do not build on them.
- `montage/robe.py`: his own shirt becomes a plain wool robe, folds from the real frame, face and hands never touched. One plain colour: stripes and a belt slide on him when he turns.
- `montage/hands.py`: where his hands are on every frame; the thread of the loom and the thrown stones start from there.
- A scene that starts small beside him and grows to the whole screen must be rendered as ALPHA (`plan_ep1.py`), else it opens on black. Look at the CLIP on his picture (first 10 %), not only at the Remotion still (9 scenes had it, 2026-12-28).
- `premiere_layers.build` needs its base file on the same drive as the new project (relative paths): `build_ep1.py` keeps `_rippled_tmp.prproj` beside his file and removes it.
- Check in Premiere: open the file with `explorer.exe <file>`; Premiere started with the path as an argument says the path does not exist.

## The intro: one long clip, changed shot by shot (2026-12-28)
- Order and lengths = `INTRO` in `ram/Intro.tsx`; `montage/intro_splice.py <bundle> <order.json> <clip> shot …` renders only the changed shots (`shot:a-b` = only its frames a to b−1; `shot:a-b+c` = then the old clip goes on from its frame c, for a shot that gets shorter) and splices the rest without encoding twice (a 1,300-frame intro: 1–3 minutes instead of 17).
- Music lock: from the first drawn beat (`b0`) to the series name = 21.01 + k × 2.6667 s, else the drop misses the title. `sound_intro.py` prints both. The music ends on the track's own composed ending: one line of the episode name on each of its last hits.
- `montage/sound_intro.py`: `steps()` = one speaker at different loudness and side (faint → a little louder → both clear on the same word); `tail()` = a sentence that goes on in the film is let go softly.
- A sentence has to be READ: about 3 seconds per sheet, the sentence, then «يعني: …» in plain words, then the source. Every quote is checked in the book itself (archive.org full text, Wikisource), a voice in a real recording.
- Is it really that person's voice? `wespeaker-voxceleb-resnet34-LM` (onnx, Hugging Face) against an official recording: same person ≥ 0.5, others ≤ 0.27. OpenVoice's tone embedding is NOT good for this (it hears the recording, not the man).
- Pictures between his hands: MediaPipe hand landmarker on every frame → `hands76.ts`; behind him = his cut-out (`roto.py`) drawn over the picture (scene m76).
- Sound of a line that joins dots = plucked strings in the key of the music (`foley.py` `string`), quiet (−18 dB). Pencil scratching for writing: rejected; paper sliding + a wooden stamp: used.
- Title hit: «الدش» he means = the CYMBAL CRASH of the music right after the words land (M05: +0.64 s after the drop point), not a low boom and not the drum one second later (two wrong tries, 2026-12-28). Make it louder from the drums STEM, mostly above 1.8 kHz (`sound_intro.py`), the page shakes with it. When he names a sound by its sound («دش» bright, «طخ» low, «تك»), look for it by band in every stem and send him a 9-second clip of only that place. Check the three stems ADDED TOGETHER stay under 0 dB: in Premiere they lie on three tracks.
- A page that refuses the automated browser (Cloudflare): open it in his Chrome, enlarge with `document.body.style.zoom`, take the picture with the zoom action, close the tab. The mark on the text is drawn in Remotion under the picture (`mixBlendMode: multiply`).
- A yellow marker over a proof runs in about half a second: the time is for reading.
- Fewer words on a drawing: if the lamp says it, no label.

## Working through his notes (ep1, 107 notes in two days: what made it fast)
- His minute → the scene: `montage/helpers/where.py 35:45`. The other helpers beside it: `look.sh` (frames on his real picture), `rq.sh` (render queue, skips what is there), `shrink.sh`, `say.py` (his words by second), `crash.py` (sound before / now, sum of the tracks), `whose_voice.py` (speaker check), `gpu.py` (CUDA libraries for faster-whisper).
- He sends notes while work runs: write each one down first, change the code at once, render only the frames that changed, send ONE file with the exact second in its caption.
- A note about a sound: ask which second, look for it by band in the stems, send a 9-second clip of that place. A note about a picture: a still of that second before any render.
- `build_ep1.py` always starts from `ep1 edited.prproj`. When he has worked inside `ep1 montage.prproj` himself, compare first and carry his changes over; never write over a file he saved later than the last build.
- Before closing a mechanical scene look at EVERY frame where one move starts before the last one ends: in the ep1 gear the digit jumped to 2 and back for three frames there (the return of press 1 overlapped press 2), and no automatic check saw it.
- No sound without a movement you can SEE at the same moment (ep1 m20: a pencil sound at 0.2 s while the picture stayed empty for 5 s; he cut it himself). Before a build check every sound event against the clip's own frame differences, ±0.15 s.
- What he fixes by hand in Premiere goes into the plan / sounds code at once, otherwise the next build brings the mistake back.
- After every code change the clip has to be rendered again BEFORE a note gets its ✓ (ep1 m40: code changed at 13:21, clip from 11:32 stayed in the montage, four notes ticked, he had to ask again). `montage/helpers/stale.py` compares every scene of the present code with its clip: run it before each build.

## Second round on a file he edited himself (ep1, S112–S143, 2026-12-28)
- He cuts, trims and moves in Premiere while he sends notes. NEVER rebuild from `ep1 edited.prproj` then: `montage/helpers/his_changes.py` shows what he changed, `montage/edit_ep1.py <his save> <new file>` changes only our clips in HIS file (`round2.py`: OUT_ = clips that leave, IN_ = clips that come, everything else that was rendered again only gets a new file behind it). New files live in `montage_media/r2` under new paths: Premiere never plays an old cached sound and his old file still opens as it was. Proof = compare the two files: his camera tracks (V1, A1, A2) must show no difference.
- His cut second → second in his file goes through the source second of his own camera clip (`where()`), because he may have removed words.
- A screen recording beside him is cut like he cut the camera (`cut_films.py reader()`): one offset between the two files, measured on the real monitor in his shot, then the same cuts.
- Real pages: let the browser lay the page out narrow and take the paragraph alone (`source_pages.py`), so every line is whole and big. Never crop a wide page.
- Clothes mask over a beard: the shaded beard under the chin is dark like the cloth; `beard.py` takes out the cloth that lies between the face and the skin of the neck.
- A mechanism: his own drawing first, then a 2D moving sketch in his colours, then 3D. The rope keeps its length (lift = distance knot–ring minus the first distance).
- Before a build: `silent_picture.py` (sound without movement), `early.py` (label before its word), `stale.py` (clip older than its code).
- Disk: long alpha scenes in pieces of ~230–400 frames, each made small at once (`-q:v 12`), then joined without encoding; a full 60 s scene needs 3 GB at once otherwise and Remotion stops with exit 4294967268 (= no space).

## Export of the finished episode (asked 2026-12-28: «ميديا انكودر ولا بريمير وبأنهي صيغة؟»)
- Straight from Premiere (Ctrl+M), not Media Encoder: ONE heavy project on a 32 GB PC; Media Encoder loads it a second time and the page file grows on C: (9 GB free that day). Media Encoder only when several files wait in a row or he has to go on editing.
- «افضل صيغة… افضل اعدادات» (used for ep1, 2026-12-28): H.264, 1920x1080, 60 fps, SOFTWARE encoding, Profile High, **Level 5.1**, Render at Maximum Depth on, VBR 2 pass, target 30 / maximum 50 Mbps, AAC 48 kHz stereo 320 kbps, Rec.709. 36:57 = 8.4 GB, encoded in 90 minutes. «Maximum Render Quality» and «Use Previews» off (his footage is 1080p, nothing is scaled). In a hurry: hardware encoding, 1 pass, 20 / 30 Mbps (5.6 GB).
- **BEST SIMPLE SETTINGS (Aly, 2026-12-28: «البسيطة الكويسة اللي تجيب اعلى كواليتي من غير ما تبوظ حاجة»):** the line above but **Render at Maximum Depth OFF** (tested on 21:38–21:43: with it the black block, without it clean, same picture otherwise, 43 dB), VBR 1 pass 20 / 30 Mbps = 5.6 GB for 37 minutes, Source Range = Entire Sequence. Try 5 seconds of a transparent clip (Source Range = Custom) before any long export.
- Real loudness of the export: Master -3 gave -13.9 LUFS and a peak of -2.7 dB (`mixcheck.py` reads his mono voice about 3 dB too loud). So Master -1 is the highest that never touches 0; he had tried +4 = about 4 dB over.
- «Error compiling movie… Failed to create encoder… -1610153423» = the Level is too low for the bitrate: untick «match source» at Level and pick 5.1.
- **FREE SPACE = 3 TIMES THE ESTIMATED FILE.** Premiere writes the picture + sound as temp files (8.4), assembles them in `soNN.tmp` (8.4 more), then copies that into the .mp4 (8.4 more). ep1 needed 25 GB, D: had 20.8: at «100 %» the drive filled up and Premiere closed the window with NO message, left an .mp4 of 4 GB that opens, shows the full length and stops about half way, and deleted its temp files. Never trust the length: compare the size with the estimate, or run `montage/check_export.py`.
- Drive filling up at the end: BEFORE Premiere gives up, `mklink /H` a second name for its `.m4v` and `.aac` (costs no space, survives its clean-up), then `montage/finish_export.py` puts the full .mp4 together by the index of the short one, no second render. Do not write over the short file without telling Aly: he had it open and was watching it.
- BEFORE the export: `montage/mixcheck.py <.prproj>` adds all sound tracks like Premiere's master. ep1: peak +1.6 dB, -7.9 LUFS, his voice alone reaches +0.4 dB (the phone records that loud). Remedy = Master fader -3 dB: nothing is cut flat, his voice is not processed, and YouTube turns such a loud video down anyway.
- AFTER the export: `montage/check_export.py picture|sound|sheet`, then `montage/export_blocks.py` (black striped blocks beside every graphic, see `-alpha_bits` above), and look at full-size frames, not only a small sheet: on 2026-12-28 I told Aly the frames were clean while three of the twelve had the block.
- Intro and outro sounds must sit at his voice's loudness (within 2 dB): in the first export the intro was 7 dB and the outro 4 dB under it. He raised them himself in Premiere: intro voices +6 dB, intro music +5, outro effects +3, Master -1 → published file: voice -14.7 LUFS, intro -16.8, its first 9 s -18.2, outro -17.7. Build the next episode at that level from the start. `mixcheck.py` gives only the total, so measure them apart.
- Other tools: `montage/tracks.py` (every clip with its file), `montage/sample.py` (a film of any seconds of the real timeline, 71 s in about 5 minutes).
