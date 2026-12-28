# 49 — After an episode is uploaded: move it to his hard disk (Aly 2026-12-28, «هنعملها إن شاء الله بعد كل حلقة»)

Goal in his words: the drives go back to how they were, one transcript stays on the PC, and with the disk unplugged we can still edit the coming scripts (we know what was SAID and what was written) and make the next video without the old mistakes.
He makes the empty folder on the disk himself: `F:\_root\output\_claude\Aly Shorosh - Content Creator\automations\video-maker\projects\2026-12-07 youtube ramadanComputer` (F: is read-only for everything else). The exported video moves last, when he says the upload is finished (ep1: he then asked me to do it: copy to `output/epNN/`, compare, only then off D).

**Claude's own temp is not moved, it is DELETED** (Aly, the same evening: «اي ملفات كلود رام كاش مش مستخدمة مش مهمة و مش مهم ننقلها سواء تبع المشروع ده او القديم امسحها»): old renders of scenes, chunks, bundles, stills, trial pieces, browser profiles, `D:/Temp`. In the tool = `drop`. Before deleting: finished video of that job exists in its project, no Premiere file uses the folder, a bundle holds only copies, nothing in it is his. NOT temp: his recordings, finished or review videos, originals of clips and sounds (`KEEP_WORK`), small scripts.

## Order (never another one)
1. **Premiere closed, project saved** (look at the time of the .prproj). The upload may run: do not touch the video.
2. **Knowledge first, while the files are still here:**
   - transcript of the FINISHED video with its final times → `knowledge/transcripts/epNN/` (`tools/transcribe.py` on the sound of the export, correct what it misheard),
   - `00_اللي_اتقال_فعلا.md` = what the viewer now knows, what the script had and he did NOT say, lines of later episodes that lean on it (search all 30: `فاكرين`, `أول حلقة`, `الحلقة N`), as proposals only,
   - small lists (words by second, cut, markers, rows) into `transcripts/epNN/data/`, new shared things into `knowledge/shared_montage/`,
   - README 🚩, `montage_notes.md`, docs/47 + 48, the skill `ramadan-computer`, memory.
3. `python tools/recipes/ramadanComputer/archive_episode.py N plan` and READ it: does anything the next episode needs leave the PC? (`STAY`, `PRIVATE`, `KEEP_WORK`, `EXTRA` at the top of the file; temp folders of this episode go into `EXTRA[N]` = deleted.) Read the `drop` rows twice.
4. `… copy` in the background (episode 1 = 45 GB without the temp; can be stopped and started again). The slow part is READING the old disks (E 27 MB/s), not F: so run `copy E` and `copy GDC` at the same time (59 MB/s together, about 45 minutes instead of 75). At the very end a plain `copy` for the files that changed meanwhile.
5. `… verify` reads every copy back from the disk and compares fingerprints. Must end with `bad 0`.
6. `… clean` takes off the PC only files with an identical copy, then deletes the `drop` rows (only if nothing was left behind).
7. **Proof on the PC alone, BEFORE clean:** copy only what stays (`stays()` in the tool, 187 MB) into a trial `public`, bundle on it, render a separator, the episode title, the notebook, the thumbnail and outro frames and LOOK at them; run `new_episode.py N+1`; `helpers/say.py` for the old episode. Then the free space of every drive.
8. `اقرأني.txt` on the disk (what is where, how to open, how to bring it back), commit + push, tell him: free space before / after, what stayed, what he still has to move.

## The folder on the disk
| Folder | What |
| --- | --- |
| `input/epN/` | recording, his cuts, the montage project, `montage_media/`, films, family pictures: same places as on the PC, so Premiere opens the project from the disk (relative paths) |
| `output/epNN/` | titles, thumbnails, and the video he moves himself |
| `motion_public/ram/` | pictures and frames of that episode's scenes (back to `motion-library/public_ram/` to render one again) |
| `work/epNN_ram/` | originals of clips, sounds, films, speakers (back to `G:/Temp/ram/`) |
| `knowledge_نسخة_بعد_epNN/` | snapshot of all scripts and knowledge that day |
| `manifest_epNN.jsonl` | every file: from where, size, fingerprint |

## Learned the first time (ep1)
- Result: 26,270 files checked, 0 bad. Free space before → after (GB): C 9 → 21, D 15 → 41, E 4 → 61, G 2 → 44. Time: copy about 45 minutes, check 15, clean 12. The approved project was checked on the disk: all 194 media files are beside it.
- After clean look for clips kept twice on the disk (`work/epNN_ram` against `input/epN`, same fingerprint): 176 files, 15 GB, one kept, list in `work/ep01_ram/ملفات_كانت_مكررة.txt`.
- 70,000 tiny browser profiles of the renders (`puppeteer_dev_chrome_profile*`) are thrown away. `ram_bundle/public` is a LINK to `public_ram`: the tool never follows links (deleting through one would empty the library).
- Never delete temp while `copy` / `plan` is still listing files: it stops with «file not found».
- `clips/` in the temp folder is mostly the same files as `montage_media/` (88 of them, 14.7 GB): the tool finds the twins and keeps one.
- A flush after each small file makes the copy ten times slower.
- My own temp also hides in `C:/Users/alymo/AppData/Local/Temp/claude/s/<session>/scratchpad` and `D:/Temp`. Other sessions' folders there are not mine to move.
- The readable transcript: the program mishears a lot, so correct it by meaning and script (list of fixes in one go), leave out what it invents over the intro's music, print it as a PDF for him. Then compare every «he never said X» with it again (ep1: «Digits» was there once).
- To change episode N later: plug the disk in and work on the disk, or bring back `input/epN` + `motion_public/ram` + `work/epNN_ram`, then `RAM_EP=N`.
