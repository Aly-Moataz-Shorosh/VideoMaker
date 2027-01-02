---
name: ramadan-computer
description: Everything for Aly's 30-episode Ramadan 2027 series «كومبيوتر من الصفر» — editing the scripts of the coming episodes, making an episode's montage inside Premiere in the approved printed style (style 34), thumbnail, title, description, export, and moving a finished episode to his hard disk. Use whenever he mentions كومبيوتر من الصفر, رمضان, الحلقة N of the series, سكريبت الحلقة, مونتاج الحلقة, markers, ثمبنيل الحلقة, or asks to start / finish / archive an episode.
---

# برنامج «كومبيوتر من الصفر» — one skill for the whole series

Aly Shorosh teaches how a computer is built, from counting with stones to an LLM, 30 episodes, Ramadan 2027. He records, cuts and moves things himself; Claude writes, checks, makes the motion, the sound, the thumbnail, the texts and the archive. Talk to him in simple Egyptian Arabic, short. What he reads is a PDF or a picture, never an .md.

**Root** `projects/2026-12-07 youtube ramadanComputer/` (not in git). **Read in this order, only what the job needs:**
1. `knowledge/README.md` 🚩 = where we are, open things, his decisions.
2. Scripts → README part «السكريبتات» + `knowledge/transcripts/epNN/00_اللي_اتقال_فعلا.md` of every episode already filmed (what he REALLY said beats the script).
   Physics, philosophy or faith in a script → `knowledge/10_المعرفة/body.md` first (what is certain, what is open, sentences we never say).
3. Montage → this file, then `docs/48` (look) and `docs/47` (Premiere, export). His rules word by word: memory `aly-ramadan-montage-rules`.
4. Thumbnail → `docs/48` «Thumbnail». After the upload → `docs/49`.

## Never, in any job of the series
- Execute script or montage notes before «نفذ». Write every note at once, numbered, in his words (scripts: `record/edits.py add`; montage: `knowledge/montage_notes.md`, one block per episode).
- Write over, rename or delete a file of his, or ANY video, without asking. A new version = a new name. He was watching a file while I wrote over it (2026-12-28): the worst moment of episode 1.
- Say «done», «clean» or ✓ without looking at the FULL-SIZE frame or hearing the second. A small sheet hid black blocks in 3 of 12 frames.
- Clean his voice, stock sound effects, blur, cream colours, a fact without a source, a joke or word not safe for kids, «الكهربا جابت الفكرة».

## Script FORM since 2 Jan 2027 (notes 174–178), read first
- **Episodes 2–30 are glance cards**, edited in `CARDS` inside `record/epNN.py` (`record/card.py`: `K("headline", "line"…, f=drawing, p="[▶clip] [E12]", h="1729: …", q=("quote","name","year"), w="warning", no="+")`). Max 10 words in a headline, 4 lines, a picture on every card. Then `build.py NN` → look at the pages.
- Never: «فاكر / خليك فاكر», a story about a person, a detail nothing is built on, a card without a picture. Every card builds the computer, closes a jump, or teaches how we know.
- Episode 3 = «نعمل كهربا كتير، ونخزّنها» (make, store, move, measure; battery = closed box, no chemistry; generator and AC live here). «088111» = his mark for Faraday / Feynman / «مش عيب» / last notebook page = episode 8 pages 8–9.
- Old full texts: `archive/before_note_174/`. Next note = **179**, next source = **E695**. Method: `docs/46` §17.

## Script rule of 1 Jan 2027 (notes 128–159), before any script edit
- **Problem → idea → invention → name.** No device enters before the problem it solves; if it must, it is «سلف» and we say where it is opened (charger 4 → 6, LED 5 → 7). A comparison is never the proof.
- Order since 1 Jan 2027 (night), still 30: 2 = ruler · **3 = make much electricity and store it** · **4 = lamp that listens to rules** · **5 = Relay** · **6 = what the world is made of (atom, Electron)** · 7 = Silicon · 8 = Transistor. Older numbers in notes 1–162 = older orders (README).
- From 2 to 5 nobody knows who moves: no word Electron / Atom, no − on a moving dot in any drawing (`unk()`), the arrow + → − is «اتفاق». Episode 6 answers and returns to every «لسه». The gear row (15 machines, 100 m, 113 days to read a 7) starts in 2 and returns in 5, 8, 11, 13, 19, 29.
- Episode 2 never says WHO moves (not in a drawing either); 6 proves it (zinc, electroscope, UV). «More charge = more push» only «على نفس الحاجة».
- Method: `docs/46` §12. Never run `gen_ep0N.py` again.

## An episode from start to end
| # | Step | Who | How / gate |
| --- | --- | --- | --- |
| 1 | Script edits | he sends, I write | against the «اللي اتقال فعلا» files: no «فاكرين؟» on something he never said |
| 2 | Opens the clip links once, recording, cut | he | he puts markers (name + comment) = the motion brief |
| 3 | `python tools/recipes/ramadanComputer/new_episode.py N` | me | makes `input/epN`, brings colour, depth picture, templates; prints the next commands |
| 4 | Read ALL markers and his notes file, list them as numbered rows | me | nothing starts before the list is complete |
| 5 | Words by second (`tools/transcribe.py`), cut list (`timeline.py`), free side (`side.py`) | me | every item is tied to ITS word |
| 6 | Stills on his real frames (`shot.py`, `helpers/look.sh`) → he looks → clips | me | 16-bit alpha, see below |
| 7 | Sounds from `brand/sound-library` (foley), new ones only for a movement we do not have | me | before the build: `silent_picture.py`, `early.py`, `stale.py` |
| 8 | One montage file (`build_epN.py` from `plan_epN.py`) | me | his tracks identical, broken references 0, missing files 0 |
| 9 | His notes → `edit_epN.py` on HIS last save | both | he cuts too: read `his_changes.py` first |
| 10 | Loudness, 5-second test export, export | he presses, I set | list «Before the export» |
| 11 | Titles, description, sources, pinned comment, thumbnail | me | `output/epNN/` |
| 12 | Transcript + «اللي اتقال فعلا», then archive to the hard disk | me | `docs/49` |

All montage tools take the episode from **`RAM_EP`** (`RAM_EP=2 python …`, default 2): `montage/ep.py`. New scenes of episode N live in their own files and ids (`e2-m01 …`) so nothing of episode 1 is overwritten.

## Script edits after note 127 (2026-12-29)
- Knowledge first: `knowledge/10_المعرفة/` (body.md, خريطة_الكتب) and `research/reading_science/` (mosharafa.md, notes.md). Never search again for what is there.
- A new fact answers 4 questions: who else says it, how deep, how trusted, still true this year. Exact sentence + picture in `research/shoot.py` → next number in the README.
- Quote = the author's own words + the situation before it + its meaning for us + `{القائل: …}`. Settled words: switch = موصّل / قاطع, door = مفتوح / مقفول.
- Episode 8 is ONE episode (about 45 minutes at his speed), his decision, never ask. The line of his own story in it is optional, his choice.
- Before recording 21 and 30: check the late 2026 news lines again (E582, E583, E592, E593).
- **He does NO experiment by hand (note 168, 2027-01-01): every one is shown from a real video**, his role = play, stop before the result, ask. List with seconds: `record/instead.py` → `08_التعديلات/فيديوهات_بدل_التجارب.pdf`; a new experiment in a script gets its clip first (docs/46 §14).
- Experiments (2027-01-02): NONE by his own hand. A clip is written `[▶name]` in the picture column and lives in `record/instead.py` (V rows: id, from, to, second of the result); `build.py` makes the links and the clip table of page 1; `python record/instead.py check` must say 0 problems. Clip speech is OFF. A drawing = «رسمة: …». New experiment = find the clip first, then write the lines in its order and with ITS numbers. `risk.py` only covers the computer screen now. Method: `docs/46` §14–15.
- After every edit: `build.py N` → look at the page → `check_all.py`, `edits.py check`, `record/review/check_numbers.py`; one-page guide `pages.py` and map `map30.py` follow the script. Method: `docs/46` §10–11.

## The look in ten lines (full: docs/48)
1. Four worlds, never two in one scene: printed paper (intro, separators, outro) · night / drawn (an idea) · white 3D studio (a mechanism) · beside him in his room (most of it).
2. Ink black, vermilion `#A82C1B`, bone `#D2B596`, amber beside him. Safaa titles, Cairo lines, Montserrat English. Arabic and English of every term together.
3. Text ≤ 60 % of the width, air above and below, every word readable small. No label for what the drawing says.
4. A thing appears WITH its word and leaves when its job ends. It never stands early, never waits empty.
5. Beside or behind him, never on him or on what he holds. Full screen only when the detail needs it.
6. A film shows exactly the named thing, moving (Egyptian loom for «النول», a crank for «الضرب»).
7. A mechanism follows HIS drawing, few parts, computed from the contact point, every frame checked where two moves meet.
8. A table is the script's table; numbers visible; a label keeps one colour.
9. Correction = the one fixed correction card. New: he likes a card that says how SURE a fact is.
10. Intro = new sayings of people of the work, their own voices, music hits right after the first pair; outro = the same six screens and games.

## Mistakes of episode 1 → the check that stops them
| Went wrong | Do this |
| --- | --- |
| Black striped blocks beside 21 graphics in the export | transparent clips ALWAYS `-alpha_bits 16`; Render at Maximum Depth OFF; `export_blocks.py <video>` after |
| Export stopped at 100 % and left half a file, no message | free space on the target = 3 × the estimated size (17 GB for 5.6) |
| Intro 7 dB, outro 4 dB quieter than his voice (he had to raise them by hand: voices +6, music +5, outro +3) | measure intro, outro and voice apart BEFORE the export, within 2 dB of his voice (published: voice −14.7 LUFS, intro −16.8, outro −17.7); the first speakers of the intro most of all |
| Master at +4 = distortion | Master −1 at most, peak below 0 |
| 8.4 GB file, «ملف كبير اونطة» | H.264, 1080p60, software, High 5.1, VBR 1 pass 20 / 30, AAC 320 = 5.6 GB, about 45 minutes |
| Sound with no movement, picture before its word | `silent_picture.py`, `early.py` before every build |
| ✓ on a note while the old clip stayed in the montage | `stale.py`, then look at the clip INSIDE the project |
| His hand edits lost by a rebuild | never rebuild after he touched the file: `edit_epN.py` on his save |
| Quotes too fast, wrong «دش» | 3 s per quote; when he names a sound send a 9-second clip of that place |
| Thumbnail: collage not liked, strange neck, big head, unclear words | Higgsfield with the show's own style sheet; his REAL cut-out at true size in the layout first; a frame where neck, collar and hands are seen; words understood without the title |
| Disks full | temp on G, work in `G:/Temp/ram`; after his OK on a round delete the old renders of that round (ask once, name them); archive right after the upload, Claude's temp is deleted, not moved |

## Before the export (say the result of each line)
`mixcheck.py <prproj>` · intro / voice / outro loudness apart · Master ≤ −1 · 3 × space on the drive · Source Range = Entire Sequence · Maximum Depth off, Maximum Quality off, Previews off · 5 seconds of a transparent clip as a test · new file name. After it: size against the estimate, `check_export.py picture|sound|sheet`, `export_blocks.py`, full-size frames. If he says he reviews it himself, stay away from the file.

## What stays on the PC between episodes
`knowledge/` (30 scripts, transcripts, shared_montage: colour, depth, thumbnail style sheet) · `motion-library/src/ram` + the shared part of `public_ram` (fonts, print, tex, stones, wheel, outro games, sample separator) · `tools/recipes/ramadanComputer` · `tools/blender/ram_*.py`, `ep1_scenes.py` · `brand/sound-library`. Everything of a finished episode is on the hard disk under the same path, with `اقرأني.txt` and a manifest.
