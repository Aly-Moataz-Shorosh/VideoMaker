# 42 — «Computer From Scratch» explainer video (Ramadan 2027 series), 2026-12-08

Aly: «بدل ال pdf اعملي فيديو يشرح الموضوع كله بانجليزي و ترجمة عربي و موشن جرافيك… دقيق و simulations و حلو».
He may cut its motion into the episodes or upload it whole. Voice choice (his pick): FREE voice now (edge-tts), not ElevenLabs.
Output: `projects/2026-12-07 youtube ramadanComputer/knowledge/video/output/computer_from_scratch_explainer_v1.mp4` (9:37, 1080p30, -16 LUFS) + .txt.
`_raw.mp4` (before level) kept — ask before deleting. Status: WAITING FOR HIS REVIEW (no notes yet).

## Pieces
- `knowledge/video/script.py` (copy in `tools/recipes/ramadanComputer/video/`): SCENES = (id, world, level, title, lines[(en, ar[, tts])]),
  ids intro, L0..L29, outro (100 lines). 3rd item = text for the voice only (L8 «seventy-four L S zero eight», L12 «five five five», L21 «L D A, add, jump»).
  L29 line «@ANSWER» is filled by build_voice with the real prediction + accuracy.
- `knowledge/video/build_voice.py`: edge-tts `en-US-AndrewMultilingualNeural` with WordBoundary -> per-line wav + word times (cache work/NN_MM.wav[.json];
  delete one to redo it), gaps (line 0.45, scene 1.1, lead 1.2, tail 2.5), mix -> `motion-library/public/projects/cfs/voice.wav` + `props.json`
  {duration, voice, scenes[t0,t1,lines[t0,t1,w[[word,t0,t1]]]], sim, pred, pct}.
  REAL sims in `ml()`: sklearn load_digits 8x8, MLPClassifier(32) -> 98.15% on 540 test digits, sample 7 read 1.000; Sobel-x 3x3 on that digit (fmap 6x6);
  gradient descent y = w·x (pts + steps). Run: `export PYTHONUTF8=1 PATH=$PATH:/c/_working pc/ffmpeg-master-latest-win64-gpl/bin; python build_voice.py`.
- edge-tts is FLAKY: NoAudioReceived on some text+rate combos and in bursts -> 14 retries rotating rate (-4%…+0%) with growing sleep; just rerun
  (cached lines skip). It is not the wording — the same sentence passes a minute later.
- Comp `cfs-explainer` (motion-library/src/cfs/): `kit.tsx` (world colours = catalog, T/Led/Wire/Flow/Battery/Resistor/Switch/Gate/BitRow/Chip/Box/Arrow/
  Bit mascot/Tag, stage = 1680x600 SVG), `scenesA.tsx` intro + L0–L14, `scenesB.tsx` L15–L29 + outro, `Explainer.tsx` = paper bg + grid, HUD (world chip +
  LEVEL N · title + 30 squares), stage at x120 y190, subtitles band y838 (EN line greys → ink word by word; AR line under it, RTL, Latin runs isolated +
  nowrap, ':' NOT inside Latin runs or «A: 28» flips), voice + calm music (claudeop/music.mp3 looped 0.055) + whoosh per scene + ticks on L12/L13 clock edges.
  Scene props SP = {t, L (line starts), E, d, wt(i, word) = time of that word in line i, sim, col, talk}. Animate on L[i]/wt, never fixed seconds.
- Machine scenes are exact SAP (Ben Eater) behaviour: program LDA 14 / ADD 15 / OUT / HLT with RAM[14]=28, RAM[15]=14 → 42; multiply loop traced
  instruction by instruction (3×4=12, JZ/JMP); L18 boss = 7 control switches SW AI AO BI EO SU OI over 4 ticks.
- Builders named (no nationality): Ben Eater eater.net/8bit, Mazen Gomaa hackaday.io/project/190760, Hussein Elsherbini github.com/husseinelsherbini.

## Render (light public = fast)
Make `out/cfs_pub` with only fonts/{Cairo,Montserrat,Amiri}.ttf, sfx/{whoosh_1..3,tick}.wav, projects/claudeop/music.mp3, projects/cfs/* ->
`npx remotion bundle --public-dir out/cfs_pub --out-dir out/cfs_bundle` -> stills `BUNDLE=out/cfs_bundle sh stills_cli.sh cfs-explainer <props> sheet.jpg <frames>`
(one frame per scene = 65% into its last line) -> `npx remotion render out/cfs_bundle cfs-explainer <out> --props=... --concurrency=6` (TEMP=out/tmp, ~25 min)
-> blackdetect/freezedetect -> +5 dB + alimiter = -16 LUFS. Delete out/cfs_pub, out/cfs_bundle, out/tmp after.

## Lessons from my own still-check (already fixed)
- A scene that fades a panel to 0.15–0.25 under a new panel = overlap → hide the old one fully (L19, L23, L25).
- Tag width estimate for bold UPPERCASE Montserrat = 0.74·size per char (0.62 cut «SLOWED DOWN…»).
- Negative index from floor((t-L-0.3)/x) crashed the render (L26) → clamp with Math.max(0, …).
- Parentheses and «−» belong inside the Latin run («7 + (−3)») or they mirror.

## Re-render after Aly's notes
Edit script.py (delete the changed lines' work/NN_MM.wav), rerun build_voice.py, edit scenes, re-bundle, still-check only the changed scenes, render.
Write his notes into `knowledge/video/review_explainer_v1_notes.md` as he says them (REVIEW NOTES LAW).
