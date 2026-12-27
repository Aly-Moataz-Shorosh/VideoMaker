# 47 — Motion as layers inside his Premiere project (no full render, no XML import)

Aly 2026-12-27: he wants this INSTEAD of rendering the whole video for review: he opens his own timeline, sees each motion on its second,
moves / trims / deletes it himself, and only the wrong clip is made again. Tool: `tools/premiere_layers.py` (read its docstring).

## Steps
1. He finishes the cut and saves. Read his LAST `.prproj` (gzip XML): cuts, and every marker = name + comment (`DVAMarker` json, ticks / 254016000000 = seconds).
2. Make each motion as its own clip. Stills to check, never the whole episode.
3. When all clips are ready: ask him to save, then `build(src, dst, sequence, layers)` writes a NEW project file with a top video track and a bottom sound track.
   He goes on working in the new file; anything he edits in the old one after that save is not in it.
4. Print the tool's checks: his tracks identical, markers identical, no broken references, his files' sha256 unchanged.

## Formats (Premiere 2020 on his PC)
- Transparent motion: PNG in `.mov` (`-c:v png -pix_fmt rgba`), about 10 MB for 2.5 s of text; or ProRes 4444 `.mov` (about 27 MB).
- NEVER Animation (qtrle) from ffmpeg: Premiere fails on every frame that is not a full frame = black + hundreds of "Error retrieving frame".
- Full-screen motion without transparency: normal h264 `.mp4` (not tried through the tool yet). Sound: 48 kHz stereo 24-bit wav, linked to its motion.
- Media stays in the episode's folder (`input/epN/assets/`), the project points to it: moving the folder breaks the links.

## State
- Trial 1 `input/ep1/claude_test/ep1 TEST layers.prproj` opened in his Premiere: layers on V3 / A3, transparent, picture + sound selected together. It holds the bad Animation clip on purpose.
- Trial 2 `ep1 TEST 2.prproj`: PNG clips only, starting on 3 of his markers (00:06:32, 17:07:37, 33:54:07). Waiting for him: errors? sound? save + reopen?
- Not tried: a second round of layers on a file that Premiere itself saved; replacing one clip with a corrected one; more than one new track per call.
- The real ep1 montage runs in ANOTHER chat; he gives the motion style there. Brief = the 77 markers + `input/ep1/instrustions.txt`.
