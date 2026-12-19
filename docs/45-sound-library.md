# 45 — Sound library (Suno, 2026-12-19)

Aly (2026-12-19): «اشتراك suno هيخلص بكرة… اعملي sound effects library كاملة نخزنها عندنا… وشوية موسيقى للريلز فريدة من نوعها».
Made on his Suno Pro plan the day before it ended. Everything is his (paid plan = commercial use), no Content ID claims expected.

## Where
`brand/sound-library/` (media is git-ignored; only .md/.json/.html are in git)
- `المكتبة.html` — Aly's page: every file with a player (RTL, grouped). `index.json` = the same for scripts.
- `music/<code>_<slug>/` — `<slug>_full.wav`, `<slug>_reel30.wav` / `_reel60.wav` (first 30/60 s + 2.5 s fade-out),
  `stems/<slug>_<instrument>.mp3` (only stems that have sound). `music/music.json` = title, Arabic name, use, length.
- `sfx/<category>/` — `<name>_full.wav` (normalised -20 dB RMS) + `<name>_loopNN.wav` (seamless loops) and subfolders:
  `bursts/` `shots/` `steps/` `thunder/` (one-shots, peak -1 dBFS, fades) with `labels.json` (AudioSet labels).
- `_raw/` — the SFX recordings as Suno gave them + `_raw/clean/` (stems without the music layer: kids, stadium crowd/drums, paper, whoosh)
  = the source for re-slicing (music raws were deleted: the files in music/ are the same bytes). `suno_picks.json` = every Suno id.

## Music (11)
| code | name | use |
| --- | --- | --- |
| M01 | Cairo Rooftop Lo-fi | explainers, tutorials, calm talk |
| M02 | Nile Documentary | history / geography / documentary |
| M03 | Curious Machines | tech, AI, coding explainers |
| M04 | Drawn Memories | stories, memories (style 33) |
| M05 | Hijaz Mystery | history, religion, mystery |
| M06 | Electro Chaabi Fun | fun reels, trends, sports |
| M07 | VHS Dreams | retro tech, nostalgia |
| M08 | Weekly Pulse (64 s) | news show «فاتك إيه؟», lists |
| M09 | Rise of Legends | strong hook, opening, announcement |
| M10 | Pizzicato Mischief | funny moments |
| M11 | Deep Thoughts | philosophy, self-development, relationships |
Under his voice: -20 to -24 dB below the voice like the Suno bed in docs/44 (-13 dB gain there); a stem (keys/strings only)
is calmer under speech than the full mix.

## SFX categories
typing_keyboard, rain_thunder (+ thunder one-shots), rain_city_street, applause, laughter, stadium_crowd (cheering only), stadium_drums
(ultras drums), night_countryside,
whoosh, paper, footsteps (+ single steps), ocean_waves, kids_cheering, trailer_hits (impacts/risers from the M09 FX stem),
tech_blips / hijaz_fx / doc_fx / cartoon_fx (short hits cut from the music FX stems).
NOT in the library (Suno turns them into music): cafe/restaurant walla, traffic + horns, fire, wind, punches, camera shutter.
For those keep using `tools/make_sfx.py` (synth) or the old `brand/sfx/`.

## Check for hidden music
Suno sometimes hides a music layer under a real sound (kids had a glockenspiel, stadium a drum beat). Check: AST labels in
10 s windows (Music > 0.5) + Suno audio-listen with a direct question; fix = stems (two: vocals = the people; twelve: fx = the sound).
Steady ambiences (rain, ocean, night) and footsteps do NOT split well (the sound jumps between parts): keep the originals.

## Rebuild / add
- Slice: `python tools/sound_library.py hits|beds|peaks <raw> <out> <name>` (see the docstring), then `label <dir>`.
- Music folders: `python tools/recipes/soundlib/build_music.py`. Page: `python tools/sound_library.py index brand/sound-library`.
- Suno recipe + what fails: `brand/sound-library/suno_jobs.md`.
- Remotion: copy only the files a job needs into `public/` (never the whole library: public/ is copied on every bundle).
