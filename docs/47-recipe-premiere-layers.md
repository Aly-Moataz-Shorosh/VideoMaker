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
- `tools/reference_look.py out.cube` = the teal-green reference he sent. The curves in it are set by hand for that picture and this room: new reference or new room = new numbers.
- Skin: split by redness (Lab a), it keeps its own hue. Measured on the 10 of 12 checked shots of ep1 where his face was found: hue moved 1 degree or less, 1–4 % of face pixels lean green.
- Curves must be smooth: the first look drew wavy contours on the bright wall (seen in Premiere). Judge a look on Premiere's own picture, also on the wall.
- Lumetri reads a custom look only when the project holds the full path twice (params 28 and 29, with and without `.cube`) and Look index 1. The tool does it.

## After Effects (planned, NOT tried)
- When he wants to edit the animation itself (text, colours, timing): Claude writes a `.jsx`, After Effects 2020 runs it and builds the `.aep`. Everything else = coded motion (Remotion / Python) as transparent clips.
- The render of that comp comes back as a PNG or ProRes 4444 `.mov` and is added by the same tool. First use = one small comp, checked on his PC, before promising more.

## Formats (Premiere 2020 on his PC)
- Transparent motion: PNG in `.mov` (`-c:v png -pix_fmt rgba`), about 10 MB for 2.5 s of text; or ProRes 4444 `.mov` (about 27 MB).
- NEVER Animation (qtrle) from ffmpeg: Premiere fails on every frame that is not a full frame = black + hundreds of "Error retrieving frame".
- Full-screen motion without transparency: normal h264 `.mp4` (not tried through the tool yet). Sound: 48 kHz stereo 24-bit wav, linked to its motion.
- Media stays in the episode's folder (`input/epN/assets/`), the project points to it: moving the folder breaks the links.

## State
- Trial 1 `input/ep1/claude_test/ep1 TEST layers.prproj` opened in his Premiere: layers on V3 / A3, transparent, picture + sound selected together. It holds the bad Animation clip on purpose.
- Trial 2 `ep1 TEST 2.prproj`: PNG clips only, starting on 3 of his markers (00:06:32, 17:07:37, 33:54:07). Seen in Premiere: plays, no error icon.
- Trial 3 `ep1 TEST 3.prproj`: V3 colour layer over the whole episode, V4 gear behind him, V5 card beside him (20:31–20:35), sounds on A3 / A4. Seen in Premiere: colour on his picture only, motion not tinted, all media loaded.
- Not tried: a second round of layers on a file that Premiere itself saved; replacing one clip with a corrected one; hearing the sound (only Aly can); playback speed with the colour layer on.
- He has not said yet: is the trial colour right, lighter or brighter? Settle it with the mood board.
- His real project (`ep1 edited.prproj`) holds none of the trials: they live only in `claude_test/`. Start from his LAST save, never from a TEST file.
- The real ep1 montage runs in ANOTHER chat; he gives the motion style there. Brief = the 77 markers + `input/ep1/instrustions.txt`.
