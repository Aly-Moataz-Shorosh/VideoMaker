# 47 — Motion as layers inside his Premiere project (no full render, no XML import)

Aly 2026-12-27: he wants this INSTEAD of rendering the whole video for review: he opens his own timeline, sees each motion on its second,
moves / trims / deletes it himself, and only the wrong clip is made again. Tool: `tools/premiere_layers.py` (read its docstring).

Aly approved the idea after trial 3 (2026-12-27, «save knowledge»). It is one of TWO ways: ask him at the start of every job which one (`docs/14`, first section).
Ramadan series = always this way.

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
