# 48 — Style 34 printed-studio-explainer (Ramadan 2027 «كومبيوتر من الصفر», ep1)

APPROVED 2026-12-28 («تحفا عاش شكرا»), after S0–S143. Long 16:9 explainer: Aly talks in his studio, uncut by us; every idea becomes a thing you can see at the second he says it.
How the clips get INTO his Premiere file = `docs/47`. This file = how it LOOKS and what to reuse. Sample: `styles/34 printed-studio-explainer/sample.mp4` (71 s of the real timeline).

## The four worlds (never mix two in one scene)
| World | Used for | Look | Code (`motion-library/src/ram/`) |
|---|---|---|---|
| **Printed paper** = the identity of the series | intro, series + episode title, 7 separators, outro | grey fibre paper or red print ground `#A82C1B`, black ground, worn bone letters `#D2B596`, torn strips, orange brush, two-ink people with dots, drawings on twos | `print.tsx`, `Intro.tsx`, `Full.tsx` (Sep), `Outro.tsx` |
| **Night / drawn** | an idea or a story: abstraction, encapsulation, Khedive, complex = composed | flat shapes with stippled spray, navy + amber sun, purple rooms, big term in Arabic + small English | `Abstract.tsx`, `Think.tsx`, `Khedive.tsx`, `Story.tsx` |
| **White 3D studio** | how a machine works: gear, 2 and 3 gears, stencil press, iron rods + cards | Blender, pale blue-white ground, few parts, one colour per part, one short label with a line to the part | `Three.tsx` + `tools/blender/ram_scenes.py`, `ep1_scenes.py` |
| **Beside him in his room** | most of the episode | his real picture with the series colour; stones, board, scale, ruler, film strip, photo, torn labels standing in the free side | `Shelf`, `Slate`, `Wall`, `Units`, `Films`, `Big`, `Weave`, `Extra` |

A 3D scene opens SMALL beside him, grows to the full screen, and goes back to him (rendered as alpha, or it opens on black).

## Type and colour (`kit.tsx`, `print.tsx`)
- Safaa bold for titles, Cairo for lines, Montserrat for English and digits. English term under every Arabic term.
- Ink `#0A1316`, paper `#EEF3F3`, red `#C4141C`, gold `#E0AC4A`, petrol wall `#395860`. Beside him: amber, never strong orange. No cream.
- A full-screen title ≤ 60 % of the width. Labels = torn dark strip (name), amber strip (English / year), small dark strip (film credit).
- His footage: `colour_series.cube` + `depth.png` as adjustment layers, chosen by him for all 30.

## Rules he gave on this style (each one was a correction)
1. A thing appears WITH its word, not when the scene starts, and leaves when its job is over.
2. The film or drawing shows exactly that word: «النول» = an Egyptian loom at work, «الضرب» = a machine whose crank turns, a flag = the whole flag at the end.
3. Films and timelines stay beside / under him while he talks; full screen only when the detail needs it.
4. A mechanism follows HIS drawing. Few parts. If he says «كارت ورا كارت», several cards really pass and the result grows.
5. A table is the table of the script, word for word; it comes back when the next line is earned.
6. Every number visible (white on dark, dark on light), colours of a label never flash and change back.
7. Source page: whole lines, the marked sentence, the book's name and page. Real photo beside a drawing when one exists.
8. A person: first the written name and who they are, then ONE picture place where the pictures change; red circle around them in group photos.
9. Sound: a specific sound per movement, 3 dB lower than the first try, nothing that buzzes unless he talks about electricity, never a sound without a movement you can see.
10. His beard, skin and hands keep their own colour in any costume.

## Episode N: what is ready, what is made again
- Ready as it is: palette, fonts, print textures, labels, film strip, slate, gears, desk separators (new words + new pictures only), outro (same six screens and the same game recordings, only the look around them), foley library `brand/sound-library/sfx/foley`, all checks.
- Start: skill `ramadan-computer`, `new_episode.py N`, `RAM_EP=N`; scenes get ids `eN-m01`. Kept on the PC: `knowledge/shared_montage/` and the shared part of `public_ram`; episode 1's own pictures are on the hard disk (`docs/49`).
- Made again: intro (new quotes, list of rules in memory aly-ramadan-montage-rules), scenes of that episode's markers, `plan_epN.py`, `sounds_epN.py` (copy ep1's).
- Order: his cut + markers → `timeline.py` → every marker as a numbered row → stills on HIS frames → clips → sounds → `silent_picture.py`, `early.py`, `stale.py` → one montage file → his notes → `edit_ep1.py` way on HIS saved file → `mixcheck.py` → he exports.

## Export (he does it, Premiere 14.3.2, GTX 1050 Ti)
See `docs/47` «Export».

## Thumbnail (2026-12-28, ep1)
- First try = my own collage in Remotion (`motion-library/src/ram/Thumb.tsx`): Aly «الصورتين مش حلوين جرب استخدم higgsfield», then «اعمله متأثر بستايل الحلقات و حاول تعمل ستايل مميز». So thumbnails of the series = Higgsfield, in the PRINTED look of the intro and outro.
- Way that worked first time (gpt_image_2_6, 16:9, 2k, high, 2 pictures = 4 credits): references = my layout draft with the exact words in Safaa on torn strips + his real frame + a face close-up + a style sheet of four episode frames WITHOUT any letters (two-ink people on red discs, the stone and gear of the outro, the brass gear). Prompt: «vintage lithograph that came alive, mixed-media paper collage: flat printed ink + ONE real photographed man + real brass», black gear halo, halftone fade at his sleeves, torn paper with thickness, words quoted exactly, «no neon, no blue or purple glow». Files, drafts and scripts: `input/ep1/assets/thumbnail/`.
- Check every time: his face beside the real frame, every Arabic letter, digits on dials (small dials came out wrong: pasted from the good picture with `fixdial.py`, no credits).
- Two versions sent: `output/ep01/thumbnail_ep01_hf_1.jpg` («من غير كهربا!») and `_hf_2.jpg` («من حجر لكومبيوتر!», staircase with the stone and the gear). His choice not known yet.
- Aly's review (same evening): an arrow at the neck of the second one («ليه في حاجة غريبة هنا»): the abacus hid his neck in the frame, so the model invented a hood-like collar and no neck. Rule: the reference frame must SHOW neck, collar and both hands whole; add a close-up of the neck. Fixed as an EDIT of the liked picture (its job id as the first reference + «make only this change» + real frame 12:40.6), 4 credits.
- «من غير كهربا دي روشة اوي بس التاني معناه اوضح»: the words on the picture must be understood without the title, so the first became «كومبيوتر من غير كهربا!». Files `thumbnail_ep01_hf_1b.jpg`, `_hf_2b.jpg`.
- «راسي اكبر من جسمي»: the generator enlarges the head (face box 234 px instead of 197 at 1280 wide). Fix = paste his REAL cut-out (`tools/matte.py --png`) at its true proportions into the layout, send that as the first reference with «trace the man, do NOT enlarge the head», then MEASURE the face box against the paste-up (179 = fine). Do this from the first draft on.
- He asked for the staircase design only, with «كومبيوتر من غير كهربا!» -> `output/ep01/thumbnail_ep01_final.jpg` (sent 2026-12-28; he went on to the upload with no further note).
- Words on the picture never repeat the title. Text + files: `output/ep01/` (titles, description, 16 chapters, sources, pinned comment). Chapter times = his words through `ep_words.json` + 80.5 s intro + 3 s per separator.
