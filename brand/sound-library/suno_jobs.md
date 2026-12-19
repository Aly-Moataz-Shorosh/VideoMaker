# Suno jobs — sound library (2026-12-19, Pro plan ended 2026-12-20 11:32 UTC)

Limits: 2,446 song credits but only 23 DOWNLOAD credits (1 download = 1 song + all its stems, stems free after).
The download credits were the real limit: all 23 used, 1,327 song credits left unused (nothing more could be saved).
Costs: song call 10 (2 takes), sound call 2 (2 takes ~2 s), twelve stems 50, two stems 10, full-song join free.
Download URLs (S3 signed, 1 h): one audio-download call at a time (2+ in parallel = rate_limited).

## What works (checked with audio-listen, free)
- ONE kind of sound per clip, short prompt «field recording, <sound>, realistic, no music» or «foley recording session,
  close microphone, <objects>», model v6.1-wild, controls weirdness 0.8 + style_influence 0.95,
  negative «music, melody, piano, synth, drums, beat, chords, singing, pads, bass, rhythm». About half the takes are real.
- Same-style extension keeps the sound (rain, typing, whoosh, paper, footsteps) -> join = a 2-4 min recording for ONE download.
- Natural textures work: rain, thunder, ocean (10/10), night insects, applause, laughter, stadium, kids, typing,
  paper, footsteps, swung objects (whoosh).
- Become MUSIC (never retry): restaurant/cafe walla, city traffic + horns, campfire, desert wind, theater audience,
  Cairo street, punches, camera shutter, page turns alone, kids playground, several sounds in one clip, words
  «sound effects library / transition / cinematic», extension to a NEW sound, reference concat, sounds-create loops.
- Music: words «news bed / jingle / tech explainer» give 8-22 s jingles -> add empty structure tags in lyrics
  ([Intro][Verse][Chorus][Verse 2][Bridge][Chorus][Outro][End]) + instrumental + duration 180 + duration_strict false.
  ALWAYS check the duration (audio-wait complete) before paying 50 for stems (lost 50 on a 21 s clip).
- Stems: an instrument that is not in the song still comes as a near-silent stem (small file, mean < -55 dB) -> delete.
  The FX stem of a trailer track = good impacts/risers (sfx/trailer_hits).
- Stems of an SFX recording: useful ONLY when a different layer hides under the sound (kids + bells, stadium + drums,
  whoosh + synth tones, paper + hum): two-stem vocals = people, twelve-stem fx = the sound. For a STEADY ambience
  (rain, rain street, night, ocean) or footsteps the separator moves the sound between parts over time (bass part 40 s,
  then silent, then drums) -> no part is usable; keep the original. Suno's listener answers about the SOURCE, not the stem.

## Downloaded (23 of 23)
Music: M01-M11 (ids + stem ids in suno_picks.json). SFX: typing, rain+thunder, rain street, applause, laughter, stadium,
night countryside, whoosh chain, paper chain, footsteps chain, ocean, kids.
